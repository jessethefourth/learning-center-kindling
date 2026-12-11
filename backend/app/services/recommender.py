"""The recommender: "what should I learn next?" (docs/RECOMMENDER.md).

Everything here is a pure function: it takes plain data in (topics, your mastery, your recent
activity, your settings) and returns scores out. Nothing reads the database or the clock directly,
so each rule can be tested with small hand-made examples, and the same inputs always give the
same answer.

How a topic is scored:
1. It must be a *candidate*: not started or learning, with every prerequisite done.
2. Seven factors each give a number from 0 to 1 (see the FACTORS table below).
3. Each factor is multiplied by its weight (from settings; the sliders change these) and summed.
4. The two biggest contributions become the "why" sentence.
"""

import random
from collections import Counter
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta

from app.kb.graph import TopicGraph, downstream, with_prerequisites
from app.kb.models import Bridge, Career, Domain, Topic

DONE = frozenset({"practiced", "mastered", "tested_out"})  # counts as "learned" for readiness
STRONG = frozenset({"mastered", "tested_out"})  # counts as "mastered" for the bridge bonus
OPEN = frozenset({"unknown", "learning"})  # still to learn
STUDY_KINDS = frozenset({"session", "lesson", "quiz", "review", "apply"})  # real study, not admin

DEFAULT_WEIGHTS: dict[str, float] = {
    "career_pull": 0.25,
    "value_per_effort": 0.20,
    "bridge_bonus": 0.15,
    "interest": 0.15,
    "leverage": 0.10,
    "balance": 0.10,
    "freshness": 0.05,
}
FACTORS = tuple(DEFAULT_WEIGHTS)


@dataclass(frozen=True)
class ActivityLite:
    """The parts of an activity row the recommender needs."""

    topic_id: str
    kind: str
    created_at: datetime
    minutes: int | None = None
    rating: int | None = None


@dataclass(frozen=True)
class Inputs:
    topics: dict[str, Topic]
    graph: TopicGraph
    domains: dict[str, Domain]
    careers: list[Career]
    bridges: list[Bridge]
    tier_multiplier: dict[int, float]
    mastery: dict[str, str]  # topic id -> state; missing = unknown
    activity: list[ActivityLite]
    field_interest: dict[str, int]  # 1-5 from the placement interview
    career_priority: dict[str, float]  # 0-1
    weights: dict[str, float]
    today: date
    now: datetime


@dataclass
class Recommendation:
    topic_id: str
    title: str
    field: str
    state: str
    score: float
    factors: dict[str, float]  # raw 0-1 value of each factor
    contributions: dict[str, float]  # value x weight
    why: str = ""
    details: dict[str, str] = field(default_factory=dict)  # words for the "why" sentence


# ---------- readiness ----------


def state_of(inp: Inputs, topic_id: str) -> str:
    return inp.mastery.get(topic_id, "unknown")


def missing_prereqs(inp: Inputs, topic_id: str) -> list[str]:
    return [p for p in inp.graph.prereqs.get(topic_id, ()) if state_of(inp, p) not in DONE]


def candidates(inp: Inputs) -> list[str]:
    """Topics still to learn whose prerequisites are all done."""
    return [
        t
        for t in inp.graph.order
        if not inp.topics[t].retired and state_of(inp, t) in OPEN and not missing_prereqs(inp, t)
    ]


def almost_unlocked(inp: Inputs) -> list[tuple[str, str]]:
    """(topic, its one missing prerequisite) for topics that are one step away."""
    out = []
    for t in inp.graph.order:
        if inp.topics[t].retired or state_of(inp, t) not in OPEN:
            continue
        missing = missing_prereqs(inp, t)
        if len(missing) == 1:
            out.append((t, missing[0]))
    return out


# ---------- the factors (each returns 0-1, or a raw value that score_all scales) ----------


def career_topics(inp: Inputs, career: Career) -> set[str]:
    """A career's required topics plus their prerequisite chains.

    `kb/careers.yaml` lists the milestones (e.g. net.subnetting), but you can't reach them without
    their foundations (net.osi_tcpip), so those hours count toward the career too.
    """
    return {t for t in with_prerequisites(inp.graph, career.required_topics) if t in inp.topics}


def career_pull_raw(inp: Inputs, topic_id: str) -> tuple[float, str | None]:
    """Best (share of a career's required hours this topic covers) x (that career's priority)."""
    best, best_career = 0.0, None
    for c in inp.careers:
        priority = inp.career_priority.get(c.id, 0.0)
        needed = career_topics(inp, c)
        if priority <= 0 or topic_id not in needed:
            continue
        total = sum(inp.topics[r].est_hours for r in needed)
        share = inp.topics[topic_id].est_hours / total if total else 0.0
        if share * priority > best:
            best, best_career = share * priority, c.id
    return best, best_career


def utility(t: Topic) -> float:
    return (t.utility.everyday + t.utility.civic + t.utility.demand) / 15


def effort(inp: Inputs, t: Topic) -> float:
    return t.est_hours * inp.tier_multiplier.get(t.barrier_tier, 1.0)


def value_per_effort_raw(inp: Inputs, topic_id: str) -> float:
    t = inp.topics[topic_id]
    return utility(t) / effort(inp, t)


def _field_counts(inp: Inputs, states: frozenset[str]) -> Counter[str]:
    return Counter(
        inp.topics[t].field for t, s in inp.mastery.items() if s in states and t in inp.topics
    )


def bridge_bonus(inp: Inputs, topic_id: str) -> tuple[float, str | None]:
    """1.0 for a bridge into a field you're strong in (2+ mastered); 0.5 into an untouched field."""
    own = inp.topics[topic_id].field
    strong = _field_counts(inp, STRONG)
    touched = _field_counts(inp, frozenset({"learning", *DONE}))
    best, best_bridge = 0.0, None
    for b in inp.bridges:
        ends = [*b.connects, *([b.topic] if b.topic else [])]
        if topic_id not in ends:
            continue
        others = {inp.topics[e].field for e in ends if e in inp.topics} - {own}
        if any(strong[f] >= 2 for f in others):
            value = 1.0
        elif any(touched[f] == 0 for f in others):
            value = 0.5
        else:
            value = 0.0
        if value > best:
            best, best_bridge = value, b.id
    return best, best_bridge


def interest(inp: Inputs, topic_id: str) -> float:
    """Your interview answer for the field, mixed with how study in that field has gone."""
    fld = inp.topics[topic_id].field
    interview = (inp.field_interest.get(fld, 3) - 1) / 4
    in_field = [
        a
        for a in inp.activity
        if a.kind in STUDY_KINDS
        and a.topic_id in inp.topics
        and inp.topics[a.topic_id].field == fld
    ]
    if not in_field:
        return interview  # new users start from the interview only
    ratings = [(a.rating - 1) / 4 for a in in_field if a.rating is not None]
    field_topics = [t for t in inp.topics.values() if t.field == fld and not t.retired]
    completion = sum(state_of(inp, t.id) in DONE for t in field_topics) / max(len(field_topics), 1)
    if ratings:
        return 0.5 * interview + 0.25 * (sum(ratings) / len(ratings)) + 0.25 * completion
    return 0.75 * interview + 0.25 * completion


def leverage_raw(inp: Inputs, topic_id: str) -> int:
    """How many not-yet-learned topics this one unlocks, directly or indirectly."""
    return sum(state_of(inp, d) not in DONE for d in downstream(inp.graph, topic_id))


def balance(inp: Inputs, topic_id: str) -> float:
    """1.0 for a field untouched in the last 7 days; lowest for the field you used most."""
    since = inp.now - timedelta(days=7)
    week = Counter(
        inp.topics[a.topic_id].field
        for a in inp.activity
        if a.kind in STUDY_KINDS and a.created_at >= since and a.topic_id in inp.topics
    )
    used = week.get(inp.topics[topic_id].field, 0)
    if used == 0:
        return 1.0
    return 1.0 - 0.9 * used / max(week.values())


def freshness(inp: Inputs, topic_id: str) -> float:
    """A small random nudge: the same all day, different tomorrow, so the list doesn't go stale."""
    # Not for security: a predictable, seeded shuffle is exactly what we want here.
    return random.Random(f"{inp.today.isoformat()}:{topic_id}").random()  # noqa: S311


# ---------- putting it together ----------


def _scaled(raw: dict[str, float]) -> dict[str, float]:
    """Divide by the largest value, so the best candidate gets 1.0 and the rest fall below it."""
    top = max(raw.values(), default=0.0)
    return {k: (v / top if top > 0 else 0.0) for k, v in raw.items()}


def effective_weights(saved: dict[str, float] | None) -> dict[str, float]:
    w = dict(DEFAULT_WEIGHTS)
    for k, v in (saved or {}).items():
        if k in w:
            w[k] = float(v)
    return w


def score_all(inp: Inputs) -> list[Recommendation]:
    """Score every candidate, highest first."""
    cands = candidates(inp)
    if not cands:
        return []
    weights = effective_weights(inp.weights)

    career = {t: career_pull_raw(inp, t) for t in cands}
    bridge = {t: bridge_bonus(inp, t) for t in cands}
    lev_raw = {t: float(leverage_raw(inp, t)) for t in cands}
    values = {
        "career_pull": _scaled({t: career[t][0] for t in cands}),
        "value_per_effort": _scaled({t: value_per_effort_raw(inp, t) for t in cands}),
        "bridge_bonus": {t: bridge[t][0] for t in cands},
        "interest": {t: interest(inp, t) for t in cands},
        "leverage": _scaled(lev_raw),
        "balance": {t: balance(inp, t) for t in cands},
        "freshness": {t: freshness(inp, t) for t in cands},
    }

    recs = []
    for t in cands:
        topic = inp.topics[t]
        factors = {f: round(values[f][t], 4) for f in FACTORS}
        contributions = {f: round(factors[f] * weights[f], 4) for f in FACTORS}
        rec = Recommendation(
            topic_id=t,
            title=topic.title,
            field=topic.field,
            state=state_of(inp, t),
            score=round(sum(contributions.values()), 4),
            factors=factors,
            contributions=contributions,
            details={
                "career": career[t][1] or "",
                "bridge": bridge[t][1] or "",
                "unlocks": str(int(lev_raw[t])),
            },
        )
        rec.why = why_text(inp, rec)
        recs.append(rec)
    recs.sort(key=lambda r: (-r.score, r.topic_id))
    return recs


# ---------- the "why" sentence ----------


def _field_title(inp: Inputs, field_id: str) -> str:
    d = inp.domains.get(field_id)
    return d.title if d else field_id


def _phrase(inp: Inputs, rec: Recommendation, factor: str) -> str:
    if factor == "career_pull":
        c = next((c for c in inp.careers if c.id == rec.details.get("career")), None)
        return f"Sits on your {c.title} path" if c else "Sits on one of your career paths"
    if factor == "value_per_effort":
        return "Very useful for the time it takes"
    if factor == "bridge_bonus":
        b = next((b for b in inp.bridges if b.id == rec.details.get("bridge")), None)
        return f"Part of the bridge “{b.title}”" if b else "Bridges two of your fields"
    if factor == "interest":
        return f"In a field you enjoy ({_field_title(inp, rec.field)})"
    if factor == "leverage":
        n = int(rec.details.get("unlocks", "0"))
        return f"Unlocks {n} topic{'s' if n != 1 else ''}"
    if factor == "balance":
        return f"You haven't studied {_field_title(inp, rec.field)} this week"
    return "A fresh pick for today"


def why_text(inp: Inputs, rec: Recommendation) -> str:
    """Built from the two largest weighted contributions (RECOMMENDER.md, "Why" text)."""
    top = sorted(FACTORS, key=lambda f: (-rec.contributions[f], FACTORS.index(f)))[:2]
    top = [f for f in top if rec.contributions[f] > 0] or ["freshness"]
    return ". ".join(_phrase(inp, rec, f) for f in top) + "."
