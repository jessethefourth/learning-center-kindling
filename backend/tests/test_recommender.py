"""One test (or a few) per recommender rule, using a tiny hand-made graph."""

from datetime import date, datetime, timedelta

import pytest

from app.config import KB_DIR
from app.kb.graph import build_graph
from app.kb.models import Bridge, Career, CareerUtility, Domain, Topic, TopicUtility
from app.kb.store import build_store
from app.services import recommender as R
from app.services.today import plan_today

NOW = datetime(2026, 12, 10, 12, 0)


def topic(tid, prereqs=(), hours=2, util=(3, 3, 3), tier=0):
    return Topic(
        id=tid,
        title=tid,
        field=tid.split(".")[0],
        summary="s",
        prereqs=list(prereqs),
        difficulty=2,
        est_hours=hours,
        utility=TopicUtility(everyday=util[0], civic=util[1], demand=util[2]),
        keywords=[],
        barrier_tier=tier,
    )


TOPICS = [
    topic("net.osi"),
    topic("net.ports", ["net.osi"]),
    topic("net.subnet", ["net.osi", "math.binary"], hours=6),
    topic("net.dns", ["net.subnet"]),
    topic("math.binary"),
    topic("elec.ohms", util=(5, 5, 5)),
    topic("elec.circuits", ["elec.ohms"]),
    topic("cul.knife"),
]
CAREER = Career(
    id="career.net",
    title="Network tech",
    fields=["net"],
    barrier_tier=2,
    required_topics=["net.osi", "net.subnet", "net.dns"],
    utility=CareerUtility(civic=3, demand=4),
)
BRIDGE = Bridge(id="bridge.binary", title="Binary", connects=["math.binary", "elec.ohms"], why="w")


def make(mastery=None, activity=(), weights=None, career_priority=None, field_interest=None):
    ts = {t.id: t for t in TOPICS}
    return R.Inputs(
        topics=ts,
        graph=build_graph({t.id: list(t.prereqs) for t in TOPICS}),
        domains={
            f: Domain(id=f, title=f.upper(), color="blue") for f in ["net", "math", "elec", "cul"]
        },
        careers=[CAREER],
        bridges=[BRIDGE],
        tier_multiplier={0: 1.0, 2: 1.8},
        mastery=mastery or {},
        activity=list(activity),
        field_interest=field_interest or {},
        career_priority=career_priority if career_priority is not None else {"career.net": 1.0},
        weights=weights or {},
        today=NOW.date(),
        now=NOW,
    )


# ---------- readiness ----------


def test_candidates_need_every_prereq_done():
    inp = make({"net.osi": "tested_out"})
    c = R.candidates(inp)
    assert "net.ports" in c  # its only prereq is done
    assert "net.subnet" not in c  # math.binary still missing
    assert "net.osi" not in c  # already done


def test_practiced_counts_as_done_but_learning_does_not():
    assert "net.ports" in R.candidates(make({"net.osi": "practiced"}))
    assert "net.ports" not in R.candidates(make({"net.osi": "learning"}))


def test_almost_unlocked_lists_the_one_missing_prereq():
    inp = make({"net.osi": "mastered"})
    assert ("net.subnet", "math.binary") in R.almost_unlocked(inp)


# ---------- factors ----------


def test_career_pull_is_hours_share_times_priority():
    inp = make({"net.osi": "mastered", "math.binary": "mastered"})
    value, career = R.career_pull_raw(inp, "net.subnet")
    assert career == "career.net"
    # required: osi, subnet, dns; plus subnet's prerequisite math.binary -> 2 + 6 + 2 + 2 hours
    assert value == pytest.approx(6 / (2 + 6 + 2 + 2) * 1.0)


def test_career_pull_includes_prerequisites_of_required_topics():
    value, career = R.career_pull_raw(make(), "math.binary")  # needed for net.subnet
    assert career == "career.net" and value == pytest.approx(2 / 12)
    assert R.career_pull_raw(make(career_priority={"career.net": 0.0}), "net.osi")[0] == 0


def test_value_per_effort_uses_utility_and_barrier():
    inp = make()
    assert R.value_per_effort_raw(inp, "elec.ohms") > R.value_per_effort_raw(inp, "cul.knife")
    assert R.value_per_effort_raw(inp, "elec.ohms") == pytest.approx((15 / 15) / 2)


def test_bridge_bonus_strong_field_beats_untouched_field():
    untouched = make()
    assert R.bridge_bonus(untouched, "math.binary")[0] == 0.5  # elec untouched
    strong = make({"elec.ohms": "mastered", "elec.circuits": "tested_out"})
    assert R.bridge_bonus(strong, "math.binary") == (1.0, "bridge.binary")
    assert R.bridge_bonus(strong, "cul.knife")[0] == 0.0  # not in any bridge


def test_interest_starts_from_interview_then_mixes_in_ratings():
    assert R.interest(make(field_interest={"net": 5}), "net.osi") == 1.0
    assert R.interest(make(field_interest={"net": 1}), "net.osi") == 0.0
    acts = [R.ActivityLite("net.osi", "session", NOW, 30, 5)]
    mixed = R.interest(make(field_interest={"net": 1}, activity=acts), "net.osi")
    assert 0 < mixed < 1


def test_leverage_counts_unlearned_downstream_topics():
    assert R.leverage_raw(make(), "net.osi") == 3  # ports, subnet, dns
    assert R.leverage_raw(make({"net.dns": "mastered"}), "net.osi") == 2


def test_balance_prefers_fields_not_studied_this_week():
    recent = [R.ActivityLite("net.osi", "session", NOW - timedelta(days=1), 30)] * 3
    old = [R.ActivityLite("cul.knife", "session", NOW - timedelta(days=9), 30)]
    inp = make(activity=recent + old)
    assert R.balance(inp, "cul.knife") == 1.0  # only touched 9 days ago
    assert R.balance(inp, "net.ports") == pytest.approx(0.1)  # the most-used field
    placement_only = make(activity=[R.ActivityLite("net.osi", "placement", NOW)])
    assert R.balance(placement_only, "net.ports") == 1.0  # admin rows don't count


def test_freshness_is_stable_within_a_day_and_changes_across_days():
    a = R.freshness(make(), "net.osi")
    assert a == R.freshness(make(), "net.osi")
    tomorrow = make()
    tomorrow = R.Inputs(**{**vars(tomorrow), "today": date(2026, 12, 11)})
    assert a != R.freshness(tomorrow, "net.osi")
    assert 0 <= a < 1


# ---------- scoring ----------


def test_scores_are_weighted_sums_and_sorted():
    recs = R.score_all(make())
    assert recs == sorted(recs, key=lambda r: -r.score)
    for r in recs:
        assert r.score == pytest.approx(sum(r.contributions.values()), abs=1e-3)
        assert all(0 <= v <= 1 for v in r.factors.values())


def test_changing_weights_changes_the_order():
    career_only = {f: 0.0 for f in R.FACTORS} | {"career_pull": 1.0}
    value_only = {f: 0.0 for f in R.FACTORS} | {"value_per_effort": 1.0}
    by_career = R.score_all(make(weights=career_only))
    assert by_career[0].topic_id in {"net.osi", "math.binary"}  # both on the career path
    assert next(r for r in by_career if r.topic_id == "elec.ohms").score == 0
    assert R.score_all(make(weights=value_only))[0].topic_id == "elec.ohms"


def test_why_text_names_the_top_two_contributions():
    only_leverage = {f: 0.0 for f in R.FACTORS} | {"leverage": 1.0, "career_pull": 0.5}
    rec = next(r for r in R.score_all(make(weights=only_leverage)) if r.topic_id == "net.osi")
    assert rec.why == "Unlocks 3 topics. Sits on your Network tech path."


# ---------- today ----------


def test_today_budget_split_and_long_sessions_get_an_apply_task():
    recs = R.score_all(make({"net.osi": "learning"}))
    reviews = [(i, "net.osi", f"card {i}") for i in range(30)]
    short = plan_today(30, recs, reviews, [])
    kinds = [i.kind for i in short.items]
    assert kinds.count("review") == 10  # 35% of 30, rounded down
    assert "continue" in kinds and "apply" not in kinds
    assert short.planned <= 30
    long = plan_today(120, recs, reviews, [(1, "story", "why")])
    assert "apply" in [i.kind for i in long.items]
    assert long.planned <= 120


def test_today_bridge_only_from_30_minutes():
    recs = R.score_all(make())
    assert "bridge" not in [i.kind for i in plan_today(15, recs, [], []).items]
    assert "bridge" in [i.kind for i in plan_today(30, recs, [], []).items]


def test_real_kb_recommends_something_ready():
    store = build_store(KB_DIR)
    inp = R.Inputs(
        topics=store.topics,
        graph=store.graph,
        domains={d.id: d for d in store.kb.domains},
        careers=store.kb.careers,
        bridges=store.kb.bridges,
        tier_multiplier={t.tier: t.multiplier for t in store.kb.barrier_tiers},
        mastery={},
        activity=[],
        field_interest={},
        career_priority={},
        weights={},
        today=NOW.date(),
        now=NOW,
    )
    recs = R.score_all(inp)
    assert recs and all(not store.graph.prereqs[r.topic_id] for r in recs)  # only roots are ready


def test_today_uses_nearly_all_the_time():
    recs = R.score_all(make({"net.osi": "learning"}))
    for m in (15, 30, 60, 120):  # (the toy graph runs out of ready topics beyond this)
        assert m - plan_today(m, recs, [], []).planned < 5
