"""A copy of the real KB with fixture lessons and quizzes swapped in, for content tests.

The fixtures replace any real content for the same topic, so these tests don't change when
the real lessons are edited.
"""

import shutil
from pathlib import Path

from app.config import KB_DIR

FIXTURES = Path(__file__).parent / "fixtures" / "content"


def make_content_kb(tmp_path: Path) -> Path:
    kb = tmp_path / "kb"
    shutil.copytree(KB_DIR, kb)
    for f in FIXTURES.iterdir():
        if f.suffix == ".md":
            # Drop the real lesson (single file or numbered parts) for the fixture's topic.
            topic = f.name.split(".part")[0].removesuffix(".md")
            for real in [
                kb / "lessons" / f"{topic}.md",
                *(kb / "lessons").glob(f"{topic}.part*.md"),
            ]:
                real.unlink(missing_ok=True)
    for f in FIXTURES.iterdir():
        dest = kb / ("lessons" if f.suffix == ".md" else "quizzes") / f.name
        shutil.copy(f, dest)
    return kb
