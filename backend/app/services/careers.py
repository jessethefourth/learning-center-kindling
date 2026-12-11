"""Career readiness and certification roadmaps (docs/SPEC.md Phase 6).

Readiness % = hours of the career's topics you've completed / total hours of those topics.
"The career's topics" are its `required_topics` plus their prerequisite chains, the same rule the
recommender uses: you can't reach subnetting without OSI, so OSI's hours count toward the career.
A topic counts as completed when it's practiced, mastered or tested out.

Certification facts (exam codes, dates, domains) are shown only for records that carry sources and a
verified_on date. Anything else is labeled unverified with its details hidden. That's the KB rule:
never present an unchecked fact as true.
"""

from dataclasses import dataclass, field

from app.kb.graph import TopicGraph, with_prerequisites
from app.kb.models import Career, Certification, Topic

DONE = frozenset({"practiced", "mastered", "tested_out"})
IT_FIELDS = frozenset({"it", "net", "sec", "linux", "web"})


def cert_is_verified(c: Certification) -> bool:
    return c.status != "unverified" and c.verified_on is not None and bool(c.sources)


def career_is_verified(c: Career) -> bool:
    return c.status != "unverified" and c.verified_on is not None and bool(c.sources)


def is_it_electrical_overlap(c: Career) -> bool:
    return c.overlap or ("elec" in c.fields and bool(IT_FIELDS & set(c.fields)))


@dataclass
class Readiness:
    percent: float
    hours_done: float
    hours_total: float
    topics_done: int
    topics_total: int
    next_topics: list[tuple[str, bool]] = field(default_factory=list)  # (topic id, ready now)


def readiness(
    career: Career,
    topics: dict[str, Topic],
    graph: TopicGraph,
    mastery: dict[str, str],
    top: int = 5,
) -> Readiness:
    needed = [
        t
        for t in graph.order
        if t in with_prerequisites(graph, career.required_topics) and t in topics
    ]
    done = [t for t in needed if mastery.get(t, "unknown") in DONE]
    hours_total = sum(topics[t].est_hours for t in needed)
    hours_done = sum(topics[t].est_hours for t in done)
    missing = [t for t in needed if t not in done]

    def ready(t: str) -> bool:
        return all(mastery.get(p, "unknown") in DONE for p in graph.prereqs.get(t, ()))

    # Ready-to-start topics first, then the rest in prerequisite order.
    ordered = [t for t in missing if ready(t)] + [t for t in missing if not ready(t)]
    return Readiness(
        percent=round(100 * hours_done / hours_total, 1) if hours_total else 0.0,
        hours_done=hours_done,
        hours_total=hours_total,
        topics_done=len(done),
        topics_total=len(needed),
        next_topics=[(t, ready(t)) for t in ordered[:top]],
    )
