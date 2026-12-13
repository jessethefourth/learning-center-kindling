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

    for dup in _dupes([q.topic for q in kb.quizzes.values()]):
        err(f"more than one quiz for '{dup}' (one file per topic)")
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
    errors.extend(_lesson_part_errors(kb))

    # ---- certification objectives ----
    errors.extend(_objective_errors(kb, topics))

    # ---- lesson structure ----
    errors.extend(_structure_errors(kb))

    # ---- outside courses ----
    for d in _dupes([c.id for c in kb.courses]):
        err(f"courses.yaml: duplicate course id '{d}'")
    for c in kb.courses:
        if c.active_wave_from is not None and c.active_wave_from > c.lessons:
            err(
                f"courses.yaml: {c.id}: active_wave_from {c.active_wave_from} "
                f"is past its {c.lessons} lessons"
            )
        for t in [c.main_topic, *c.topics]:
            if t not in topics:
                err(f"courses.yaml: {c.id}: unknown topic '{t}'")
    for path, meta in kb.build_lessons.items():
        for t in meta.teaches:
            if t not in topics:
                err(f"{path}: teaches unknown topic '{t}'")

    return errors


def _lesson_part_errors(kb: KnowledgeBase) -> list[str]:
    """A topic has either one lesson file without `part`, or parts numbered 1..N with no gaps."""
    errors: list[str] = []
    by_topic: dict[str, list[tuple[str, int | None]]] = {}
    for path, meta in kb.topic_lessons.items():
        by_topic.setdefault(meta.topic, []).append((path, meta.part))
    for topic, files in sorted(by_topic.items()):
        parts = [p for _, p in files]
        if None in parts:
            if len(files) > 1:
                paths = ", ".join(sorted(f for f, _ in files))
                errors.append(
                    f"topic '{topic}' has a lesson without `part` and other lesson files ({paths}):"
                    " use one file, or number every file with `part`"
                )
            continue
        for dup in _dupes([str(p) for p in parts]):
            errors.append(f"topic '{topic}' has more than one lesson part {dup}")
        expected = list(range(1, len(parts) + 1))
        if sorted(set(parts)) != expected and not _dupes([str(p) for p in parts]):
            errors.append(
                f"topic '{topic}' lesson parts are {sorted(parts)}; they must run 1..{len(parts)}"
                " with no gaps"
            )
        for path, part in files:
            if not path.endswith(f"{topic}.part{part}.md"):
                errors.append(f"{path}: a part {part} lesson must be named {topic}.part{part}.md")
    return errors


def _objective_errors(kb: KnowledgeBase, topics: dict) -> list[str]:  # noqa: C901 - one check list
    """Cert outlines are consistent, and every objective reference points at a real objective
    of a cert that lists the topic (so a topic's cert label and its objective tags agree)."""
    errors: list[str] = []
    certs = {c.id: c for c in kb.certifications}
    objectives: dict[str, set[str]] = {}
    for c in kb.certifications:
        domain_ids = [d.id for d in c.exam_domains]
        obj_ids = [o.id for o in c.objectives]
        for dup in _dupes(domain_ids):
            errors.append(f"{c.id}: duplicate exam domain {dup}")
        for dup in _dupes(obj_ids):
            errors.append(f"{c.id}: duplicate objective {dup}")
        if c.exam_domains and sum(d.weight for d in c.exam_domains) != 100:
            errors.append(
                f"{c.id}: exam domain weights add up to "
                f"{sum(d.weight for d in c.exam_domains)}, not 100"
            )
        for o in c.objectives:
            if o.domain not in domain_ids:
                errors.append(f"{c.id}: objective {o.id} is in unknown domain {o.domain}")
            elif o.id.split(".")[0] != o.domain.split(".")[0]:
                errors.append(f"{c.id}: objective {o.id} does not belong to domain {o.domain}")
        objectives[c.id] = set(obj_ids)

    # Topic -> certs it is labelled with, from either side (cert.topics or topic.certs).
    labelled: dict[str, set[str]] = {t: set(topics[t].certs) for t in topics}
    for c in kb.certifications:
        for t in c.topics:
            labelled.setdefault(t, set()).add(c.id)
    for t in topics.values():
        for cid in t.certs:
            if cid not in certs:
                errors.append(f"{t.id}: certs lists unknown certification '{cid}'")

    def check(where: str, ref: str, topic: str | None) -> None:
        cid, num = ref.split(":", 1)
        if cid not in certs:
            errors.append(f"{where}: objective '{ref}' names unknown certification '{cid}'")
        elif num not in objectives[cid]:
            errors.append(f"{where}: {cid} has no objective {num}")
        elif topic is not None and cid not in labelled.get(topic, set()):
            errors.append(
                f"{where}: tags {ref} but topic '{topic}' is not listed for {cid}"
                f" (add it to the cert's topics or the topic's certs)"
            )

    for path, meta in kb.topic_lessons.items():
        for ref in meta.objectives:
            check(path, ref, meta.topic)
    for path, quiz in kb.quizzes.items():
        topic = quiz.topic if quiz.topic in topics else None  # build quizzes: ref check only
        for q in quiz.questions:
            if q.objective:
                check(f"{path}: {q.id}", q.objective, topic)
    return errors


# Every topic lesson (or lesson part) has these sections, in this order. A heading may add a
# subtitle ("Example: a travel day") or repeat ("Example 1", "Example 2"); other headings may sit
# between them.
LESSON_SECTIONS = ("Learn", "Example", "Practice", "Apply it", "Bridges", "Summary")

# Words that signal an electrical task on live mains wiring. `elec.*` lessons may describe such
# work but never assign it, so their "Apply it" sections must not contain these (CLAUDE.md).
MAINS_TASK_WORDS = (
    "breaker panel",
    "service panel",
    "panel cover",
    "load center",
    "120 v",
    "120v",
    "120-volt",
    "240 v",
    "240v",
    "240-volt",
    "mains wiring",
    "live circuit",
    "replace an outlet",
    "replace a receptacle",
    "install an outlet",
    "install a receptacle",
    "wire a switch",
    "replace a switch",
)


def _section_name(heading: str) -> str | None:
    for name in LESSON_SECTIONS:
        if heading == name or heading.startswith((f"{name}:", f"{name} ")):
            return name
    return None


def _structure_errors(kb: KnowledgeBase) -> list[str]:
    errors = []
    for path, sections in sorted(kb.lesson_sections.items()):
        topic = kb.topic_lessons[path].topic
        found: list[str] = []
        for h, text in sections:
            if topic.startswith("elec.") and _section_name(h) == "Apply it":
                hits = [w for w in MAINS_TASK_WORDS if w in text.lower()]
                if hits:
                    errors.append(
                        f"{path}: an electrical Apply it task must be low-voltage, battery or "
                        f"simulator work (found: {', '.join(hits)})"
                    )
            name = _section_name(h)
            if name and (not found or found[-1] != name):
                found.append(name)
        if tuple(found) != LESSON_SECTIONS:
            errors.append(
                f"{path}: sections must be {', '.join(LESSON_SECTIONS)} in that order; "
                f"found {', '.join(found) or 'none'}"
            )
    return errors
