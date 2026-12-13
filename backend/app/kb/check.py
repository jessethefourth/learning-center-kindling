"""`make kb-check`: validate the knowledge base and print a readable report.

Usage: python -m app.kb.check [path/to/kb]   (defaults to the repo's kb/ folder)
Exit code 0 = valid, 1 = problems found.
"""

import sys
from pathlib import Path

from app.config import KB_DIR
from app.kb.loader import KBLoadError, load_kb
from app.kb.validate import validate_kb


def run(kb_dir: Path) -> tuple[bool, list[str]]:
    """Return (ok, lines to print)."""
    try:
        kb = load_kb(kb_dir)
    except KBLoadError as exc:
        return False, exc.errors
    errors = validate_kb(kb)
    if errors:
        return False, errors
    lessons = len(kb.topic_lessons) + len(kb.build_lessons)
    summary = (
        f"{len(kb.domains)} fields, {len(kb.topics)} topics, {len(kb.bridges)} bridges, "
        f"{len(kb.careers)} careers, {len(kb.certifications)} certifications, "
        f"{len(kb.quizzes)} quizzes, {lessons} lessons"
    )
    return True, [summary, _completeness_line(kb), *_coverage_lines(kb_dir)]


def _completeness_line(kb) -> str:  # noqa: ANN001 - a KnowledgeBase
    """How many topics have a lesson and a quiz (a report, not an error: new topics can wait)."""
    topics = {t.id for t in kb.topics}
    with_lesson = topics & {m.topic for m in kb.topic_lessons.values()}
    with_quiz = topics & {q.topic for q in kb.quizzes.values()}
    n = len(topics)
    line = f"Lessons: {len(with_lesson)}/{n} topics · Quizzes: {len(with_quiz)}/{n}"
    missing = sorted(topics - (with_lesson & with_quiz))
    if missing and len(missing) <= 10:
        line += " (missing: " + ", ".join(missing) + ")"
    return line


def _coverage_lines(kb_dir: Path) -> list[str]:
    """One line per cert with an exam outline: how many objectives have a lesson and a quiz."""
    from app.kb.store import build_store  # local import: store builds on this module's checks
    from app.services.objectives import cert_label, uncovered

    store = build_store(kb_dir)
    lines = []
    for cert in store.kb.certifications:
        if not cert.objectives:
            continue
        missing = uncovered(store, cert)
        covered = len(cert.objectives) - len(missing)
        total = len(cert.objectives)
        line = f"{cert_label(cert)}: {covered}/{total} objectives have a lesson and a quiz"
        if missing:
            line += " (missing: " + ", ".join(missing) + ")"
        lines.append(line)
    return lines


def main(argv: list[str]) -> int:
    kb_dir = Path(argv[1]) if len(argv) > 1 else KB_DIR
    ok, lines = run(kb_dir)
    if ok:
        print(f"kb-check: OK ({lines[0]})")
        for line in lines[1:]:
            print(f"  {line}")
        return 0
    print(f"kb-check: {len(lines)} problem(s) in {kb_dir}:")
    for line in lines:
        print(f"  - {line}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
