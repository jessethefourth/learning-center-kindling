"""Turn the placement results into starting mastery (docs/SPEC.md Phase 2, kb/README.md).

Three layers, each one overriding the one before it:
1. A+ baseline: topics marked `baseline: aplus` start as `practiced` (the owner holds A+).
2. Placement:   `suggested_mastery` from kb/placement_results.yaml. A real answer beats the
                A+ assumption (e.g. net.osi_tcpip is A+ material, but it was missed).
3. Overrides:   kb/placement_overrides.yaml, the corrections agreed at kickoff, applied only if
                they were written for this exact assessment date.

`compute_starting_mastery` is a "pure function": it only looks at its inputs and returns a
result, with no database and no files. That makes every rule easy to test on its own.
`import_placement` then writes that result to the database in one transaction.
"""

import logging
from dataclasses import dataclass
from datetime import date

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.db.models import Activity, Mastery, Setting, utcnow
from app.kb.models import PlacementOverrides, PlacementResults, Profile, Topic

logger = logging.getLogger("kindling")

# One question per topic, so "tested out" means likely, not certain (CLAUDE.md).
STARTING_CONFIDENCE = {
    "tested_out": 0.7,
    "mastered": 0.9,
    "practiced": 0.5,
    "learning": 0.2,
    "unknown": 0.0,
}
# Rows the import owns. A re-import replaces these and never touches `manual` rows.
IMPORT_SOURCES = ("aplus_baseline", "placement", "override")


@dataclass(frozen=True)
class StartingState:
    state: str
    source: str

    @property
    def confidence(self) -> float:
        return STARTING_CONFIDENCE[self.state]


def compute_starting_mastery(
    topics: list[Topic],
    results: PlacementResults | None,
    overrides: PlacementOverrides | None,
) -> dict[str, StartingState]:
    known = {t.id for t in topics if not t.retired}
    out: dict[str, StartingState] = {}

    for t in topics:
        if t.id in known and t.baseline == "aplus":
            out[t.id] = StartingState("practiced", "aplus_baseline")

    if results is not None:
        for topic_id, state in results.suggested_mastery.items():
            if topic_id in known:
                out[topic_id] = StartingState(state, "placement")

    if overrides is not None:
        if results is None or overrides.applies_to_assessed_on != results.assessed_on:
            logger.warning(
                "placement overrides were written for %s, not this assessment; skipping them",
                overrides.applies_to_assessed_on,
            )
        else:
            for topic_id, o in overrides.overrides.items():
                if topic_id in known:
                    out[topic_id] = StartingState(o.state, "override")

    return out


def starting_settings(profile: Profile | None, results: PlacementResults | None) -> dict:
    """Settings from profile.yaml, then the placement interview on top (it's newer)."""
    s: dict = {}
    if profile is not None:
        s["weekly_hours"] = profile.weekly_hours
        s["career_priority"] = {g.id: g.priority for g in profile.career_goals}
        i = profile.interests
        # high/medium/low mapped onto the interview's 1-5 scale
        s["field_interest"] = {
            **{f: 2 for f in i.low},
            **{f: 3 for f in i.medium},
            **{f: 4 for f in i.high},
        }
    if results is not None:
        iv = results.interview
        s.update(
            weekly_hours=iv.weekly_hours,
            max_weekly_hours=iv.max_weekly_hours,
            session_minutes=iv.session_minutes,
            learning_styles=list(iv.learning_styles),
            spanish_level=iv.spanish_level,
            coding_comfort=iv.coding_comfort,
            field_interest=dict(iv.field_interest),
            # The recommender wants 0-1; the interview asked 0-5.
            career_priority={c: p / 5 for c, p in iv.career_priority.items()},
        )
    return s


def imported_on(session: Session) -> date | None:
    row = session.get(Setting, "placement_imported_on")
    return date.fromisoformat(row.value) if row else None


def import_placement(
    session: Session,
    topics: list[Topic],
    profile: Profile | None,
    results: PlacementResults | None,
    overrides: PlacementOverrides | None,
) -> int:
    """Write starting mastery and settings. Call inside `transaction(...)`: all or nothing.

    Returns how many topics got a state. Rows the owner set by hand are kept.
    """
    starting = compute_starting_mastery(topics, results, overrides)
    manual = set(session.scalars(select(Mastery.topic_id).where(Mastery.source == "manual")))

    session.execute(delete(Mastery).where(Mastery.source.in_(IMPORT_SOURCES)))
    now = utcnow()
    written = 0
    for topic_id, st in sorted(starting.items()):
        if topic_id in manual:
            continue
        session.add(
            Mastery(
                topic_id=topic_id,
                state=st.state,
                confidence=st.confidence,
                source=st.source,
                updated_at=now,
            )
        )
        session.add(Activity(topic_id=topic_id, kind="placement", note=f"{st.source}: {st.state}"))
        written += 1

    settings = starting_settings(profile, results)
    if results is not None:
        settings["placement_imported_on"] = results.assessed_on.isoformat()
    for key, value in settings.items():
        session.merge(Setting(key=key, value=value))
    return written
