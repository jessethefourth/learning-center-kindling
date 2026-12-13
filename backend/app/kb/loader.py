"""Read the knowledge base from disk into validated Python objects.

Safety rules for reading YAML (docs/SECURITY.md, "Bad KB file content"):
- Only `yaml.SafeLoader` is used. The full loader can build arbitrary Python objects from tags
  like `!!python/object`, which means a malicious file could run code. SafeLoader only builds
  plain data: text, numbers, lists and mappings.
- Files over MAX_FILE_BYTES are refused, and so are symbolic links (they could point outside kb/).
- YAML "aliases" (`*name` references) are refused. The KB never needs them, and nested aliases
  can blow up into billions of items in memory (the "billion laughs" attack).
- Duplicate keys in a mapping are errors. Plain YAML silently keeps the last one, which hides typos.

Problems are collected into a list rather than stopping at the first one, so one run of
`make kb-check` shows everything that needs fixing.
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, TypeVar

import yaml
from pydantic import BaseModel, TypeAdapter, ValidationError

from app.kb.models import (
    BarrierTier,
    Bridge,
    BuildLessonMeta,
    Career,
    Certification,
    Course,
    Domain,
    NewsSource,
    PlacementOverrides,
    PlacementResults,
    Profile,
    Quiz,
    Topic,
    TopicLessonMeta,
)

MAX_FILE_BYTES = 1_000_000

T = TypeVar("T")


class KBLoadError(Exception):
    """Raised when the KB can't be loaded; `errors` lists every problem found."""

    def __init__(self, errors: list[str]) -> None:
        super().__init__(f"{len(errors)} knowledge base error(s)")
        self.errors = errors


class _UniqueKeySafeLoader(yaml.SafeLoader):
    """SafeLoader that also rejects duplicate keys in a mapping."""

    def construct_mapping(self, node: yaml.MappingNode, deep: bool = False) -> dict[Any, Any]:
        seen: set[Any] = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    None, None, f"duplicate key {key!r}", key_node.start_mark
                )
            seen.add(key)
        return super().construct_mapping(node, deep=deep)


def parse_yaml_text(text: str) -> Any:
    """Parse YAML text with the safety rules above. Raises ValueError with a readable message."""
    try:
        for event in yaml.parse(text, Loader=yaml.SafeLoader):
            if isinstance(event, yaml.AliasEvent):
                mark = event.start_mark
                raise ValueError(f"line {mark.line + 1}: YAML aliases (*name) are not allowed")
        return yaml.load(text, Loader=_UniqueKeySafeLoader)  # noqa: S506 - this IS a SafeLoader
    except yaml.YAMLError as exc:
        raise ValueError(str(exc).replace("\n", " ")) from exc


def _read_text(path: Path) -> str:
    # A symlink could point outside kb/ (e.g. at a private file). KB files must be real files.
    if path.is_symlink():
        raise ValueError("symbolic links are not allowed in the knowledge base")
    size = path.stat().st_size
    if size > MAX_FILE_BYTES:
        raise ValueError(f"file is {size} bytes; the limit is {MAX_FILE_BYTES}")
    return path.read_text(encoding="utf-8")


def split_frontmatter(text: str) -> tuple[str, str]:
    """Split a markdown file into (frontmatter YAML, body). Frontmatter is required."""
    if not text.startswith("---\n"):
        raise ValueError("markdown file must start with a '---' frontmatter block")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("frontmatter block is not closed with '---'")
    return text[4:end], text[end + 5 :]


def _format_validation_error(exc: ValidationError, data: Any) -> list[str]:
    messages = []
    for err in exc.errors():
        loc = list(err["loc"])
        # In a list of records, name the record by its id ("net.wireless") instead of "item 9".
        if loc and isinstance(loc[0], int) and isinstance(data, list):
            record = data[loc[0]] if loc[0] < len(data) else None
            if isinstance(record, dict) and isinstance(record.get("id"), str):
                loc[0] = record["id"]
            else:
                loc[0] = f"item {loc[0] + 1}"
        where = ".".join(str(part) for part in loc) or "(top level)"
        bad = err.get("input")
        shown = f" (got {bad!r})" if isinstance(bad, (str, int, float, bool)) else ""
        messages.append(f"{where}: {err['msg']}{shown}")
    return messages


@dataclass
class KnowledgeBase:
    domains: list[Domain] = field(default_factory=list)
    barrier_tiers: list[BarrierTier] = field(default_factory=list)
    topics: list[Topic] = field(default_factory=list)
    bridges: list[Bridge] = field(default_factory=list)
    careers: list[Career] = field(default_factory=list)
    certifications: list[Certification] = field(default_factory=list)
    courses: list[Course] = field(default_factory=list)
    news_sources: list[NewsSource] = field(default_factory=list)
    profile: Profile | None = None
    placement_results: PlacementResults | None = None
    placement_overrides: PlacementOverrides | None = None
    quizzes: dict[str, Quiz] = field(default_factory=dict)  # file name -> quiz
    topic_lessons: dict[str, TopicLessonMeta] = field(default_factory=dict)
    build_lessons: dict[str, BuildLessonMeta] = field(default_factory=dict)
    # Each topic lesson's "## " sections as (heading, text), in order (for the structure checks).
    lesson_sections: dict[str, list[tuple[str, str]]] = field(default_factory=dict)
    # Which file each topic came from, for error messages.
    topic_files: dict[str, str] = field(default_factory=dict)


class _Reader:
    """Loads files one by one, recording errors instead of raising."""

    def __init__(self, kb_dir: Path) -> None:
        self.kb_dir = kb_dir
        self.errors: list[str] = []

    def rel(self, path: Path) -> str:
        try:
            return str(path.relative_to(self.kb_dir.parent))
        except ValueError:
            return str(path)

    def data(self, path: Path, *, required: bool = True) -> Any:
        if not path.exists():
            if required:
                self.errors.append(f"{self.rel(path)}: required file is missing")
            return None
        try:
            return parse_yaml_text(_read_text(path))
        except (ValueError, UnicodeDecodeError) as exc:
            self.errors.append(f"{self.rel(path)}: {exc}")
            return None

    def validate(self, path: Path, data: Any, model: Any) -> Any:
        """Validate `data` against `model` (a model class or a list[...] type)."""
        try:
            if isinstance(model, type) and issubclass(model, BaseModel):
                return model.model_validate(data)
            return TypeAdapter(model).validate_python(data)
        except ValidationError as exc:
            for msg in _format_validation_error(exc, data):
                self.errors.append(f"{self.rel(path)}: {msg}")
            return None

    def load_list(self, path: Path, model: type[T]) -> list[T]:
        data = self.data(path)
        if data is None:
            return []
        return self.validate(path, data, list[model]) or []  # type: ignore[valid-type]

    def load_one(self, path: Path, model: type[T], *, required: bool) -> T | None:
        data = self.data(path, required=required)
        if data is None:
            return None
        return self.validate(path, data, model)


def _sections(body: str) -> list[tuple[str, str]]:
    """(heading, text) for each level-2 section ("## Learn") of a markdown body.

    Headings inside fenced code blocks don't count.
    """
    out: list[tuple[str, list[str]]] = []
    fenced = False
    for line in body.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            out.append((line[3:].strip(), []))
        elif out:
            out[-1][1].append(line)
    return [(h, "\n".join(lines)) for h, lines in out]


def load_kb(kb_dir: Path) -> KnowledgeBase:
    """Load and validate every KB file's shape. Raises KBLoadError if any file is invalid.

    This checks each file on its own. Cross-file checks (does every prerequisite exist? any
    cycles?) happen in app.kb.validate.
    """
    r = _Reader(kb_dir)
    kb = KnowledgeBase()

    if not kb_dir.is_dir():
        raise KBLoadError([f"{kb_dir}: knowledge base folder not found"])

    kb.domains = r.load_list(kb_dir / "domains.yaml", Domain)
    kb.barrier_tiers = r.load_list(kb_dir / "barrier_tiers.yaml", BarrierTier)
    kb.bridges = r.load_list(kb_dir / "bridges.yaml", Bridge)
    kb.careers = r.load_list(kb_dir / "careers.yaml", Career)
    kb.certifications = r.load_list(kb_dir / "certifications.yaml", Certification)
    kb.news_sources = r.load_list(kb_dir / "news_sources.yaml", NewsSource)
    if (kb_dir / "courses.yaml").exists():  # optional: not every KB tracks outside courses
        kb.courses = r.load_list(kb_dir / "courses.yaml", Course)
    kb.profile = r.load_one(kb_dir / "profile.yaml", Profile, required=False)
    kb.placement_results = r.load_one(
        kb_dir / "placement_results.yaml", PlacementResults, required=False
    )
    kb.placement_overrides = r.load_one(
        kb_dir / "placement_overrides.yaml", PlacementOverrides, required=False
    )

    topic_files = sorted((kb_dir / "topics").glob("*.yaml"))
    if not topic_files:
        r.errors.append(f"{r.rel(kb_dir / 'topics')}: no topic files found")
    for path in topic_files:
        for topic in r.load_list(path, Topic):
            kb.topics.append(topic)
            kb.topic_files.setdefault(topic.id, r.rel(path))

    for path in sorted((kb_dir / "quizzes").glob("*.yaml")):
        quiz = r.load_one(path, Quiz, required=True)
        if quiz is not None:
            kb.quizzes[r.rel(path)] = quiz

    lessons_dir = kb_dir / "lessons"
    for path in sorted(lessons_dir.glob("*.md")) + sorted((lessons_dir / "build").glob("*.md")):
        try:
            front, body = split_frontmatter(_read_text(path))
            data = parse_yaml_text(front)
        except (ValueError, UnicodeDecodeError) as exc:
            r.errors.append(f"{r.rel(path)}: {exc}")
            continue
        is_build = path.parent.name == "build"
        meta = r.validate(path, data, BuildLessonMeta if is_build else TopicLessonMeta)
        if meta is not None:
            target = kb.build_lessons if is_build else kb.topic_lessons
            target[r.rel(path)] = meta
            if not is_build:
                kb.lesson_sections[r.rel(path)] = _sections(body)

    if r.errors:
        raise KBLoadError(r.errors)
    return kb
