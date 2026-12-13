"""The loaded knowledge base, ready for the API to read.

Built once at startup: load + validate the files, build the graph, and pre-compute lookups (which
bridges mention each topic, which careers and certs need it). After that it's read-only.
"""

from dataclasses import dataclass, field
from pathlib import Path

from app.kb.graph import TopicGraph, build_graph
from app.kb.loader import KBLoadError, KnowledgeBase, load_kb
from app.kb.models import (
    Bridge,
    BuildLessonMeta,
    Career,
    Certification,
    Quiz,
    Topic,
    TopicLessonMeta,
)
from app.kb.validate import validate_kb


@dataclass
class KBStore:
    kb: KnowledgeBase
    graph: TopicGraph
    topics: dict[str, Topic]
    bridges_by_topic: dict[str, list[Bridge]] = field(default_factory=dict)
    careers_by_topic: dict[str, list[Career]] = field(default_factory=dict)
    certs_by_topic: dict[str, list[Certification]] = field(default_factory=dict)
    kb_dir: Path | None = None
    # Content lookups: id -> (file path relative to the repo root, metadata).
    # A topic's lesson is a list of parts in order; a single-file lesson is a list of one.
    topic_lessons: dict[str, list[tuple[str, TopicLessonMeta]]] = field(default_factory=dict)
    build_lessons: dict[str, tuple[str, BuildLessonMeta]] = field(default_factory=dict)
    quizzes: dict[str, Quiz] = field(default_factory=dict)  # topic or build-lesson id -> quiz


def build_store(kb_dir: Path) -> KBStore:
    """Load, validate and index the KB. Raises KBLoadError if anything is wrong.

    The server refuses to start on a broken KB rather than serving half-correct data.
    """
    kb = load_kb(kb_dir)
    errors = validate_kb(kb)
    if errors:
        raise KBLoadError(errors)

    topics = {t.id: t for t in kb.topics}
    store = KBStore(
        kb=kb,
        graph=build_graph({t.id: list(t.prereqs) for t in kb.topics}),
        topics=topics,
        bridges_by_topic={t: [] for t in topics},
        careers_by_topic={t: [] for t in topics},
        certs_by_topic={t: [] for t in topics},
        kb_dir=kb_dir,
        topic_lessons=_lessons_by_topic(kb.topic_lessons),
        build_lessons={m.id: (path, m) for path, m in kb.build_lessons.items()},
        quizzes={q.topic: q for q in kb.quizzes.values()},
    )
    for b in kb.bridges:
        for t in dict.fromkeys([*b.connects, *([b.topic] if b.topic else [])]):
            store.bridges_by_topic[t].append(b)
    for c in kb.careers:
        for t in c.required_topics:
            store.careers_by_topic[t].append(c)
    # A topic carries a cert's label if the cert lists it or the topic lists the cert.
    for cert in kb.certifications:
        for t in topics:
            if t in cert.topics or cert.id in topics[t].certs:
                store.certs_by_topic[t].append(cert)
    return store


def _lessons_by_topic(
    lessons: dict[str, TopicLessonMeta],
) -> dict[str, list[tuple[str, TopicLessonMeta]]]:
    out: dict[str, list[tuple[str, TopicLessonMeta]]] = {}
    for path, meta in lessons.items():
        out.setdefault(meta.topic, []).append((path, meta))
    for parts in out.values():
        parts.sort(key=lambda pm: pm[1].part or 0)
    return out
