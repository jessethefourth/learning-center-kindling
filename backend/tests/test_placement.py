from datetime import date

from app.config import KB_DIR
from app.db.models import Mastery, Setting
from app.db.session import init_db, transaction
from app.kb.loader import load_kb
from app.kb.models import (
    Interview,
    PlacementOverride,
    PlacementOverrides,
    PlacementResults,
    Topic,
    TopicUtility,
)
from app.services.placement import compute_starting_mastery, import_placement


def topic(tid, baseline=None):
    return Topic(
        id=tid,
        title=tid,
        field=tid.split(".")[0],
        summary="s",
        prereqs=[],
        difficulty=1,
        est_hours=1,
        utility=TopicUtility(everyday=1, civic=1, demand=1),
        keywords=[],
        baseline=baseline,
    )


def results(mastery, on=date(2026, 12, 10)):
    iv = Interview(
        weekly_hours=8,
        max_weekly_hours=12,
        session_minutes=30,
        learning_styles=["reading"],
        spanish_level="intermediate",
        coding_comfort=1,
        field_interest={"net": 2},
        career_priority={"career.x": 5},
    )
    return PlacementResults(
        version=1, assessed_on=on, interview=iv, fields={}, answers=[], suggested_mastery=mastery
    )


def overrides(o, on=date(2026, 12, 10)):
    return PlacementOverrides(
        version=1,
        applies_to_assessed_on=on,
        overrides={k: PlacementOverride(state=v, reason="prereq_missed") for k, v in o.items()},
    )


TOPICS = [topic("net.osi", "aplus"), topic("net.ports", "aplus"), topic("web.react")]


def states(result):
    return {k: (v.state, v.source) for k, v in result.items()}


def test_aplus_baseline_alone():
    assert states(compute_starting_mastery(TOPICS, None, None)) == {
        "net.osi": ("practiced", "aplus_baseline"),
        "net.ports": ("practiced", "aplus_baseline"),
    }


def test_placement_beats_baseline():
    got = states(compute_starting_mastery(TOPICS, results({"net.osi": "learning"}), None))
    assert got["net.osi"] == ("learning", "placement")
    assert got["net.ports"] == ("practiced", "aplus_baseline")


def test_override_beats_placement():
    r = results({"web.react": "tested_out"})
    got = states(compute_starting_mastery(TOPICS, r, overrides({"web.react": "learning"})))
    assert got["web.react"] == ("learning", "override")


def test_overrides_for_another_assessment_are_skipped():
    r = results({"web.react": "tested_out"}, on=date(2027, 1, 5))
    got = states(compute_starting_mastery(TOPICS, r, overrides({"web.react": "learning"})))
    assert got["web.react"] == ("tested_out", "placement")


def test_unknown_topics_are_ignored():
    got = compute_starting_mastery(TOPICS, results({"net.gone": "learning"}), None)
    assert "net.gone" not in got


def test_tested_out_is_likely_not_certain():
    got = compute_starting_mastery(TOPICS, results({"web.react": "tested_out"}), None)
    assert 0 < got["web.react"].confidence < 1


def test_reimport_keeps_manual_rows(tmp_path):
    factory = init_db(tmp_path / "k.sqlite")
    r = results({"web.react": "tested_out", "net.osi": "learning"})
    with transaction(factory) as s:
        import_placement(s, TOPICS, None, r, None)
    with transaction(factory) as s:
        row = s.get(Mastery, "web.react")
        row.state, row.source = "mastered", "manual"
    with transaction(factory) as s:
        import_placement(s, TOPICS, None, results({"web.react": "learning"}), None)
    with factory() as s:
        assert (s.get(Mastery, "web.react").state, s.get(Mastery, "web.react").source) == (
            "mastered",
            "manual",
        )
        # net.osi's placement row was replaced: the new results don't mention it, so baseline wins
        assert s.get(Mastery, "net.osi").source == "aplus_baseline"
        assert s.get(Setting, "career_priority").value == {"career.x": 1.0}
        assert s.get(Setting, "placement_imported_on").value == "2026-12-10"


def test_failed_import_writes_nothing(tmp_path):
    factory = init_db(tmp_path / "k.sqlite")
    try:
        with transaction(factory) as s:
            import_placement(s, TOPICS, None, results({"net.osi": "learning"}), None)
            raise RuntimeError("crash halfway")
    except RuntimeError:
        pass
    with factory() as s:
        assert s.query(Mastery).count() == 0


def test_real_kb_starting_states():
    kb = load_kb(KB_DIR)
    got = compute_starting_mastery(kb.topics, kb.placement_results, kb.placement_overrides)
    assert got["web.react"].state == "learning"  # kickoff override: prereq missed
    assert got["web.typescript"].state == "learning"
    assert got["net.ports_protocols"].state == "learning"
    assert got["sec.crypto_basics"].state == "tested_out"  # deliberately kept
    assert got["net.osi_tcpip"].state == "learning"  # missed, despite being A+ material
    for t in ["elec.ac_theory", "elec.circuits", "math.statistics", "net.routing_switching"]:
        assert got[t].state == "unknown", t  # CLAUDE.md correction
    assert got["it.hardware"].state == "tested_out"
