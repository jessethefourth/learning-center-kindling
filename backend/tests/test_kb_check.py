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
