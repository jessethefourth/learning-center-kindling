"""Cross-file checks for the knowledge base.

loader.py checks each file's shape on its own. This module checks that the files agree with
each other: every id that's mentioned exists, there are no prerequisite cycles, and factual
records carry their sources.
"""

from collections import Counter

from app.kb.graph import find_cycle
from app.kb.loader import KnowledgeBase


def _dupes(ids: list[str]) -> list[str]:
    return sorted(i for i, n in Counter(ids).items() if n > 1)


def validate_kb(kb: KnowledgeBase) -> list[str]:
    """Return a list of human-readable problems. An empty list means the KB is consistent."""
    errors: list[str] = []
    err = errors.append

    fields = {d.id for d in kb.domains}
    tiers = {t.tier for t in kb.barrier_tiers}
    topics = {t.id: t for t in kb.topics}
    careers = {c.id for c in kb.careers}
    certs = {c.id for c in kb.certifications}
    build_lessons = {m.id for m in kb.build_lessons.values()}

    # ---- unique ids ----
    for label, ids in [
        ("domain", [d.id for d in kb.domains]),
        ("barrier tier", [str(t.tier) for t in kb.barrier_tiers]),
        ("topic", [t.id for t in kb.topics]),
        ("bridge", [b.id for b in kb.bridges]),
        ("career", [c.id for c in kb.careers]),
        ("certification", [c.id for c in kb.certifications]),
        ("news source", [n.id for n in kb.news_sources]),
        ("build lesson", [m.id for m in kb.build_lessons.values()]),
    ]:
        for dup in _dupes(ids):
            err(f"duplicate {label} id: {dup}")

    # ---- topics ----
    for t in kb.topics:
        where = f"{kb.topic_files.get(t.id, 'topics')}: {t.id}"
        prefix = t.id.split(".", 1)[0]
        if t.field not in fields:
            err(f"{where}: field '{t.field}' is not in domains.yaml")
        if prefix != t.field:
            err(f"{where}: id prefix '{prefix}' does not match field '{t.field}'")
        if t.barrier_tier not in tiers:
            err(f"{where}: barrier_tier {t.barrier_tier} is not in barrier_tiers.yaml")
        for p in t.prereqs:
            if p == t.id:
                err(f"{where}: lists itself as a prerequisite")
            elif p not in topics:
                err(f"{where}: prerequisite '{p}' does not exist")
        for c in t.careers:
            if c not in careers:
                err(f"{where}: career '{c}' does not exist")
        for c in t.certs:
            if c not in certs:
                err(f"{where}: certification '{c}' does not exist")

    cycle = find_cycle({t.id: tuple(p for p in t.prereqs if p in topics) for t in kb.topics})
    if cycle:
        err("prerequisite cycle: " + " -> ".join(cycle))

    # ---- bridges ----
    for b in kb.bridges:
        where = f"bridges.yaml: {b.id}"
        missing = [c for c in b.connects if c not in topics]
        for c in missing:
            err(f"{where}: connects unknown topic '{c}'")
        if not missing and len({topics[c].field for c in b.connects}) < 2:
            err(f"{where}: must connect topics from at least 2 different fields")
        if b.topic and b.topic not in topics:
            err(f"{where}: topic '{b.topic}' does not exist")

    # ---- careers ----
    for c in kb.careers:
        where = f"careers.yaml: {c.id}"
        for f in c.fields:
            if f not in fields:
                err(f"{where}: field '{f}' is not in domains.yaml")
        for t in c.required_topics:
            if t not in topics:
                err(f"{where}: required topic '{t}' does not exist")
        for cert in [*c.certs, *(x for s in c.stages for x in s.certs)]:
            if cert not in certs:
                err(f"{where}: certification '{cert}' does not exist")
        if c.barrier_tier not in tiers:
            err(f"{where}: barrier_tier {c.barrier_tier} is not in barrier_tiers.yaml")
        if c.status != "unverified" and not (c.sources and c.verified_on):
            err(f"{where}: needs sources and verified_on, or status: unverified")

    # ---- certifications ----
    for c in kb.certifications:
        where = f"certifications.yaml: {c.id}"
        for t in c.topics:
            if t not in topics:
                err(f"{where}: topic '{t}' does not exist")
        if c.barrier_tier not in tiers:
            err(f"{where}: barrier_tier {c.barrier_tier} is not in barrier_tiers.yaml")
        if c.status != "unverified" and not (c.sources and c.verified_on):
            err(f"{where}: needs sources and verified_on, or status: unverified")

    # ---- news sources ----
    for n in kb.news_sources:
        for f in n.fields:
            if f not in fields:
                err(f"news_sources.yaml: {n.id}: field '{f}' is not in domains.yaml")

    # ---- profile ----
    if kb.profile:
        for cred in kb.profile.credentials:
            if cred.id not in certs:
                err(f"profile.yaml: credential '{cred.id}' does not exist")
        for goal in kb.profile.career_goals:
            if goal.id not in careers:
                err(f"profile.yaml: career goal '{goal.id}' does not exist")
        i = kb.profile.interests
        for f in [*i.high, *i.medium, *i.low]:
            if f not in fields:
                err(f"profile.yaml: interest field '{f}' is not in domains.yaml")

    # ---- placement results ----
    pr = kb.placement_results
    if pr:
        where = "placement_results.yaml"
        for f in [*pr.fields, *pr.interview.field_interest]:
            if f not in fields:
                err(f"{where}: field '{f}' is not in domains.yaml")
        for c in pr.interview.career_priority:
            if c not in careers:
                err(f"{where}: career '{c}' does not exist")
        for a in pr.answers:
            if a.topic not in topics:
                err(f"{where}: answer for unknown topic '{a.topic}'")
        for t in pr.suggested_mastery:
            if t not in topics:
                err(f"{where}: suggested_mastery has unknown topic '{t}'")

    # ---- placement overrides ----
    po = kb.placement_overrides
    if po:
        where = "placement_overrides.yaml"
        for t in po.overrides:
            if t not in topics:
                err(f"{where}: override for unknown topic '{t}'")
        if pr is None:
            err(f"{where}: exists but placement_results.yaml does not")
        elif po.applies_to_assessed_on != pr.assessed_on:
            err(
                f"{where}: written for the {po.applies_to_assessed_on} assessment but "
                f"placement_results.yaml is from {pr.assessed_on}; review the overrides"
            )

    # ---- quizzes ----
    for path, quiz in kb.quizzes.items():
        if quiz.topic not in topics and quiz.topic not in build_lessons:
            err(f"{path}: topic '{quiz.topic}' does not exist")
        for dup in _dupes([q.id for q in quiz.questions]):
            err(f"{path}: duplicate question id '{dup}'")
        for q in quiz.questions:
            if q.kind == "multiple_choice":
                if len(q.choices) < 2:
                    err(f"{path}: {q.id}: multiple_choice needs at least 2 choices")
                elif q.answer not in q.choices:
                    err(f"{path}: {q.id}: answer is not one of the choices")
            if q.kind == "order" and not isinstance(q.answer, list):
                err(f"{path}: {q.id}: an order question's answer must be a list")

    for label, ids in [
        ("quiz for", [q.topic for q in kb.quizzes.values()]),
        ("lesson for topic", [m.topic for m in kb.topic_lessons.values()]),
    ]:
        for dup in _dupes(ids):
            err(f"more than one {label} '{dup}' (one file per topic)")
    for path, quiz in kb.quizzes.items():
        for q in quiz.questions:
            if q.kind == "short_answer" and not isinstance(q.answer, str):
                err(f"{path}: {q.id}: a short_answer question's answer must be text")
            if (
                q.kind == "order"
                and isinstance(q.answer, list)
                and sorted(q.answer) != sorted(q.choices)
            ):
                err(f"{path}: {q.id}: an order question's answer must use exactly its choices")

    # ---- lessons ----
    for path, meta in kb.topic_lessons.items():
        if meta.topic not in topics:
            err(f"{path}: topic '{meta.topic}' does not exist")
    for path, meta in kb.build_lessons.items():
        for t in meta.teaches:
            if t not in topics:
                err(f"{path}: teaches unknown topic '{t}'")

    return errors
