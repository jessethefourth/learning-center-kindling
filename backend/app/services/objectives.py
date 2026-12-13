"""Certification objectives: labels like "Network+ 1.4" and the per-objective coverage map.

An objective reference is a string "cert.comptia_network_plus:1.4" (see app/kb/models.py). Lesson
parts and quiz questions carry these, and the KB validator has already checked that every one
points at a real objective. Everything here is a pure function of the KB plus your mastery.
"""

from dataclasses import dataclass, field

from app.kb.models import Certification
from app.kb.store import KBStore
from app.services.careers import DONE  # same meaning as cert readiness


def cert_label(c: Certification) -> str:
    return c.short_title or c.title


@dataclass(frozen=True)
class ObjectiveLabel:
    ref: str  # "cert.comptia_network_plus:1.4"
    cert_id: str
    label: str  # "Network+ 1.4"
    title: str  # the official objective title


def objective_label(store: KBStore, ref: str) -> ObjectiveLabel | None:
    """Turn a reference into its display label. None if it no longer resolves."""
    cert_id, num = ref.split(":", 1)
    cert = next((c for c in store.kb.certifications if c.id == cert_id), None)
    if cert is None:
        return None
    obj = next((o for o in cert.objectives if o.id == num), None)
    if obj is None:
        return None
    return ObjectiveLabel(
        ref=ref, cert_id=cert_id, label=f"{cert_label(cert)} {num}", title=obj.title
    )


@dataclass(frozen=True)
class PartRef:
    topic_id: str
    topic_title: str
    part: int | None  # None for a single-file lesson
    title: str


@dataclass
class ObjectiveCoverage:
    id: str
    title: str
    parts: list[PartRef] = field(default_factory=list)
    quiz_questions: int = 0
    topics: list[str] = field(default_factory=list)  # topic ids that teach it
    done: bool = False  # every teaching topic is practiced or better


@dataclass
class DomainCoverage:
    id: str
    title: str
    weight: int
    objectives: list[ObjectiveCoverage]


def coverage(store: KBStore, cert: Certification, mastery: dict[str, str]) -> list[DomainCoverage]:
    """Which lesson parts and quiz questions teach each objective, and whether you're done."""
    by_obj: dict[str, ObjectiveCoverage] = {
        o.id: ObjectiveCoverage(id=o.id, title=o.title) for o in cert.objectives
    }
    prefix = f"{cert.id}:"
    for topic_id, parts in sorted(store.topic_lessons.items()):
        topic = store.topics[topic_id]
        for _, meta in parts:
            for ref in meta.objectives:
                if ref.startswith(prefix) and ref[len(prefix) :] in by_obj:
                    oc = by_obj[ref[len(prefix) :]]
                    oc.parts.append(PartRef(topic_id, topic.title, meta.part, meta.title))
                    if topic_id not in oc.topics:
                        oc.topics.append(topic_id)
    for quiz in store.quizzes.values():
        for q in quiz.questions:
            if q.objective and q.objective.startswith(prefix):
                num = q.objective[len(prefix) :]
                if num in by_obj:
                    by_obj[num].quiz_questions += 1
    for oc in by_obj.values():
        oc.done = bool(oc.topics) and all(mastery.get(t, "unknown") in DONE for t in oc.topics)
    return [
        DomainCoverage(
            id=d.id,
            title=d.title,
            weight=d.weight,
            objectives=[by_obj[o.id] for o in cert.objectives if o.domain == d.id],
        )
        for d in cert.exam_domains
    ]


def uncovered(store: KBStore, cert: Certification) -> list[str]:
    """Objective ids with no lesson part or no quiz question (for `make kb-check`)."""
    missing = []
    for d in coverage(store, cert, {}):
        for o in d.objectives:
            if not o.parts or o.quiz_questions == 0:
                what = "lesson" if not o.parts else "quiz question"
                missing.append(f"{o.id} (no {what})")
    return missing
