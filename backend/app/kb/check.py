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
    return True, [summary]


def main(argv: list[str]) -> int:
    kb_dir = Path(argv[1]) if len(argv) > 1 else KB_DIR
    ok, lines = run(kb_dir)
    if ok:
        print(f"kb-check: OK ({lines[0]})")
        return 0
    print(f"kb-check: {len(lines)} problem(s) in {kb_dir}:")
    for line in lines:
        print(f"  - {line}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
