"""A copy of the real KB plus fixture lessons and quizzes, for content tests."""

import shutil
from pathlib import Path

from app.config import KB_DIR

FIXTURES = Path(__file__).parent / "fixtures" / "content"


def make_content_kb(tmp_path: Path) -> Path:
    kb = tmp_path / "kb"
    shutil.copytree(KB_DIR, kb)
    for f in FIXTURES.iterdir():
        dest = kb / ("lessons" if f.suffix == ".md" else "quizzes") / f.name
        if not dest.exists():  # real content wins once it's written
            shutil.copy(f, dest)
    return kb
