"""Tests for the knowledge-base loader and validator (`make kb-check`)."""

import shutil
from pathlib import Path

import pytest

from app.config import KB_DIR
from app.kb.check import main as check_main
from app.kb.check import run
from app.kb.loader import KBLoadError, load_kb, parse_yaml_text
from app.kb.validate import validate_kb

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def kb_copy(tmp_path: Path) -> Path:
    """A writable copy of the small valid fixture KB, for breaking on purpose."""
    dest = tmp_path / "kb"
    shutil.copytree(FIXTURES / "kb_valid", dest)
    return dest


def problems(kb_dir: Path) -> list[str]:
    ok, lines = run(kb_dir)
    return [] if ok else lines


# ---------- the real knowledge base ----------


def test_real_kb_is_valid():
    assert problems(KB_DIR) == []


def test_real_kb_includes_literature_and_all_placement_topics():
    kb = load_kb(KB_DIR)
    ids = {t.id for t in kb.topics}
    assert "lit" in {d.id for d in kb.domains}
    assert {"lit.close_reading", "lit.spanish_reading"} <= ids
    assert kb.placement_results is not None
    assert set(kb.placement_results.suggested_mastery) <= ids


# ---------- fixtures ----------


def test_valid_fixture_passes():
    assert problems(FIXTURES / "kb_valid") == []


def test_broken_reference_fixture_is_caught(capsys):
    # Phase 1 acceptance: kb-check catches a broken reference in a test fixture.
    assert check_main(["check", str(FIXTURES / "kb_broken_ref")]) == 1
    out = capsys.readouterr().out
    assert "net.subnetting: prerequisite 'net.osi_typo' does not exist" in out


# ---------- cross-file checks ----------


def test_prerequisite_cycle_is_caught(kb_copy: Path):
    path = kb_copy / "topics" / "sample.yaml"
    text = path.read_text().replace(
        "summary: Layers.\n  prereqs: []", "summary: Layers.\n  prereqs: [net.subnetting]"
    )
    path.write_text(text)
    found = problems(kb_copy)
    assert any("cycle" in p and "net.osi" in p and "net.subnetting" in p for p in found)


def test_bridge_within_one_field_is_caught(kb_copy: Path):
    (kb_copy / "bridges.yaml").write_text(
        "- {id: bridge.x, title: X, connects: [net.osi, net.subnetting], why: Same field.}\n"
    )
    assert any("2 different fields" in p for p in problems(kb_copy))


def test_topic_id_must_match_field(kb_copy: Path):
    path = kb_copy / "topics" / "sample.yaml"
    path.write_text(path.read_text().replace("field: elec", "field: net"))
    assert any("does not match field" in p for p in problems(kb_copy))


def test_unsourced_fact_is_caught(kb_copy: Path):
    (kb_copy / "certifications.yaml").write_text(
        "- {id: cert.x, title: X, issuer: Y, barrier_tier: 0, status: active}\n"
    )
    assert any("needs sources and verified_on" in p for p in problems(kb_copy))


def test_unverified_fact_without_sources_is_allowed(kb_copy: Path):
    (kb_copy / "certifications.yaml").write_text(
        "- {id: cert.x, title: X, issuer: Y, barrier_tier: 0, status: unverified}\n"
    )
    assert problems(kb_copy) == []


def test_placement_with_unknown_topic_is_caught(kb_copy: Path):
    (kb_copy / "placement_results.yaml").write_text(
        """version: 1
assessed_on: 2026-12-10
interview:
  weekly_hours: 8
  max_weekly_hours: 12
  session_minutes: 30
  learning_styles: [hands_on]
  spanish_level: intermediate
  coding_comfort: 1
  field_interest: {net: 3}
  career_priority: {}
fields: {}
answers:
  - {topic: net.osi, difficulty: 2, result: correct}
suggested_mastery:
  net.osi: tested_out
  net.made_up: learning
"""
    )
    assert any("unknown topic 'net.made_up'" in p for p in problems(kb_copy))


def test_overrides_for_a_different_assessment_are_caught(kb_copy: Path):
    shutil.copy(KB_DIR / "placement_results.yaml", kb_copy / "placement_results.yaml")
    (kb_copy / "placement_overrides.yaml").write_text(
        "version: 1\napplies_to_assessed_on: 2025-01-01\noverrides: {}\n"
    )
    # The real placement file mentions topics the tiny fixture lacks; only the date check matters.
    assert any("review the overrides" in p for p in validate_kb(load_kb(kb_copy)))


# ---------- file-level safety and shape ----------


def test_typo_field_is_rejected(kb_copy: Path):
    path = kb_copy / "topics" / "sample.yaml"
    path.write_text(path.read_text().replace("prereqs: [net.osi]", "prereq: [net.osi]"))
    with pytest.raises(KBLoadError) as exc:
        load_kb(kb_copy)
    joined = "\n".join(exc.value.errors)
    assert "net.subnetting.prereq: Extra inputs are not permitted" in joined
    assert "net.subnetting.prereqs: Field required" in joined


def test_unquoted_number_keyword_is_rejected(kb_copy: Path):
    path = kb_copy / "topics" / "sample.yaml"
    path.write_text(path.read_text().replace("keywords: [osi]", "keywords: [osi, 802.11]"))
    with pytest.raises(KBLoadError) as exc:
        load_kb(kb_copy)
    assert "net.osi.keywords.1" in exc.value.errors[0]


def test_missing_required_file_is_reported(kb_copy: Path):
    (kb_copy / "bridges.yaml").unlink()
    with pytest.raises(KBLoadError) as exc:
        load_kb(kb_copy)
    assert any("bridges.yaml: required file is missing" in e for e in exc.value.errors)


def test_python_object_tags_are_refused():
    # The classic YAML code-execution trick. SafeLoader must refuse to build it.
    with pytest.raises(ValueError):
        parse_yaml_text("!!python/object/apply:os.system ['echo pwned']")


def test_aliases_are_refused():
    with pytest.raises(ValueError, match="aliases"):
        parse_yaml_text("a: &x [1, 2]\nb: *x\n")


def test_duplicate_keys_are_refused():
    with pytest.raises(ValueError, match="duplicate key"):
        parse_yaml_text("id: net.osi\nid: net.other\n")


def test_oversized_file_is_refused(kb_copy: Path):
    (kb_copy / "news_sources.yaml").write_text("[]\n" + "#" * 1_000_001)
    with pytest.raises(KBLoadError) as exc:
        load_kb(kb_copy)
    assert any("limit" in e for e in exc.value.errors)


def test_symlinks_are_refused(kb_copy: Path, tmp_path: Path):
    outside = tmp_path / "private.yaml"
    outside.write_text("[]\n")
    (kb_copy / "news_sources.yaml").unlink()
    (kb_copy / "news_sources.yaml").symlink_to(outside)
    with pytest.raises(KBLoadError) as exc:
        load_kb(kb_copy)
    assert any("symbolic links" in e for e in exc.value.errors)


# ---------- lesson parts and certification objectives ----------

CERT_WITH_OUTLINE = """
- id: cert.demo
  title: Demo cert
  short_title: Demo+
  issuer: Demo
  barrier_tier: 0
  status: unverified
  exam_domains:
    - {id: "1.0", title: Concepts, weight: 60}
    - {id: "2.0", title: Practice, weight: 40}
  objectives:
    - {id: "1.1", domain: "1.0", title: First objective}
    - {id: "2.1", domain: "2.0", title: Second objective}
  topics: [net.osi]
"""


REST = (
    "\n## Example\nE.\n\n## Practice\nP.\n\n## Apply it\nA.\n\n## Bridges\nB.\n\n## Summary\n- S.\n"
)


def lesson(kb: Path, name: str, topic: str, part: int | None = None, objectives=()) -> None:
    (kb / "lessons").mkdir(exist_ok=True)
    lines = [f"id: lesson.{name}", f"topic: {topic}", "title: A part", "est_minutes: 30"]
    if part is not None:
        lines.append(f"part: {part}")
    if objectives:
        lines.append("objectives: [" + ", ".join(objectives) + "]")
    (kb / "lessons" / name).write_text(
        "---\n" + "\n".join(lines) + "\n---\n\n## Learn\nText.\n" + REST
    )


@pytest.fixture
def outline_kb(kb_copy: Path) -> Path:
    (kb_copy / "certifications.yaml").write_text(CERT_WITH_OUTLINE)
    return kb_copy


def test_numbered_parts_and_objective_tags_pass(outline_kb: Path):
    lesson(outline_kb, "net.osi.part1.md", "net.osi", 1, ["cert.demo:1.1"])
    lesson(outline_kb, "net.osi.part2.md", "net.osi", 2, ["cert.demo:2.1"])
    assert problems(outline_kb) == []


def test_gap_in_parts_is_caught(outline_kb: Path):
    lesson(outline_kb, "net.osi.part1.md", "net.osi", 1)
    lesson(outline_kb, "net.osi.part3.md", "net.osi", 3)
    assert any("must run 1..2" in p for p in problems(outline_kb))


def test_mixing_single_lesson_and_parts_is_caught(outline_kb: Path):
    lesson(outline_kb, "net.osi.md", "net.osi")
    lesson(outline_kb, "net.osi.part1.md", "net.osi", 1)
    assert any("without `part`" in p for p in problems(outline_kb))


def test_part_file_name_must_match_its_number(outline_kb: Path):
    lesson(outline_kb, "net.osi.part2.md", "net.osi", 1)
    assert any("must be named net.osi.part1.md" in p for p in problems(outline_kb))


@pytest.mark.parametrize(
    ("ref", "expected"),
    [
        ("cert.nope:1.1", "unknown certification"),
        ("cert.demo:9.9", "has no objective 9.9"),
    ],
)
def test_bad_objective_refs_are_caught(outline_kb: Path, ref: str, expected: str):
    lesson(outline_kb, "net.osi.md", "net.osi", objectives=[ref])
    assert any(expected in p for p in problems(outline_kb))


def test_objective_tag_needs_the_topic_to_carry_the_cert_label(outline_kb: Path):
    lesson(outline_kb, "net.subnetting.md", "net.subnetting", objectives=["cert.demo:1.1"])
    assert any("is not listed for cert.demo" in p for p in problems(outline_kb))


def test_topic_can_label_itself_with_a_cert(outline_kb: Path):
    topics = outline_kb / "topics" / "sample.yaml"
    text = topics.read_text().replace(
        "- id: net.subnetting\n", "- id: net.subnetting\n  certs: [cert.demo]\n", 1
    )
    topics.write_text(text)
    lesson(outline_kb, "net.subnetting.md", "net.subnetting", objectives=["cert.demo:1.1"])
    assert problems(outline_kb) == []


def test_quiz_objective_is_checked(outline_kb: Path):
    (outline_kb / "quizzes").mkdir(exist_ok=True)
    (outline_kb / "quizzes" / "net.osi.yaml").write_text(
        "topic: net.osi\nquestions:\n"
        "  - {id: q1, kind: short_answer, difficulty: 1, objective: 'cert.demo:3.1',\n"
        "     prompt: How many layers, answer: '7', explanation: Seven.}\n"
    )
    assert any("has no objective 3.1" in p for p in problems(outline_kb))


def test_domain_weights_must_add_to_100(outline_kb: Path):
    path = outline_kb / "certifications.yaml"
    path.write_text(path.read_text().replace("weight: 40", "weight: 30"))
    assert any("add up to 90" in p for p in problems(outline_kb))


def test_kb_check_reports_objective_coverage(outline_kb: Path):
    lesson(outline_kb, "net.osi.md", "net.osi", objectives=["cert.demo:1.1"])
    ok, lines = run(outline_kb)
    assert ok
    assert any(
        "Demo+: 0/2 objectives" in line and "1.1 (no quiz question)" in line for line in lines
    )


# ---------- lesson structure and the electrical safety rule (Phase 11) ----------


def write_lesson(kb: Path, name: str, topic: str, body: str) -> None:
    front = f"---\nid: lesson.{name}\ntopic: {topic}\ntitle: A lesson\nest_minutes: 30\n---\n\n"
    (kb / "lessons").mkdir(exist_ok=True)
    (kb / "lessons" / name).write_text(front + body)


FULL = (
    "## Learn\nL.\n\n## Example: one\nE.\n\n## Example 2\nE.\n\n## Practice\nP.\n\n"
    "## Apply it\n{apply}\n\n## Bridges\nB.\n\n## Summary\n- S.\n"
)


def test_lesson_with_all_sections_passes(kb_copy: Path):
    write_lesson(kb_copy, "net.osi.md", "net.osi", FULL.format(apply="Make a repo."))
    assert problems(kb_copy) == []


@pytest.mark.parametrize(
    "body",
    [
        "## Learn\nL.\n\n## Practice\nP.\n",  # sections missing
        FULL.format(apply="x").replace("## Bridges", "## Links"),  # one renamed
        "## Summary\nS.\n\n" + FULL.format(apply="x").replace("## Summary\n- S.\n", ""),  # order
    ],
)
def test_lesson_structure_is_checked(kb_copy: Path, body: str):
    write_lesson(kb_copy, "net.osi.md", "net.osi", body)
    assert any("sections must be" in p for p in problems(kb_copy))


def test_headings_inside_code_blocks_do_not_count(kb_copy: Path):
    body = FULL.format(apply="x").replace(
        "## Practice\nP.", "```\n## Summary\n```\n\n## Practice\nP."
    )
    write_lesson(kb_copy, "net.osi.md", "net.osi", body)
    assert problems(kb_copy) == []


def test_electrical_apply_it_must_not_assign_mains_work(kb_copy: Path):
    (kb_copy / "lessons" / "elec.ohms_law.part1.md").unlink(missing_ok=True)
    write_lesson(
        kb_copy,
        "elec.ohms_law.md",
        "elec.ohms_law",
        FULL.format(apply="Open the breaker panel and test a 120 V circuit."),
    )
    found = problems(kb_copy)
    assert any("low-voltage" in p and "breaker panel" in p for p in found)
    write_lesson(
        kb_copy,
        "elec.ohms_law.md",
        "elec.ohms_law",
        FULL.format(apply="Build a 9 V battery circuit on a breadboard."),
    )
    assert problems(kb_copy) == []


def test_completeness_line_is_reported():
    ok, lines = run(KB_DIR)
    assert ok and lines[1].startswith("Lessons: ")
