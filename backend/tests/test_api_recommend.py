import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client(tmp_path):
    return TestClient(create_app(db_path=tmp_path / "k.sqlite"), base_url="http://127.0.0.1:8000")


def test_recommendations_have_factor_breakdowns(client):
    data = client.get("/api/recommendations?limit=5").json()
    assert len(data["items"]) == 5
    item = data["items"][0]
    assert set(item["factors"]) == {
        "career_pull",
        "value_per_effort",
        "bridge_bonus",
        "interest",
        "leverage",
        "balance",
        "freshness",
    }
    assert item["why"].endswith(".")
    assert sum(f["contribution"] for f in item["factors"].values()) == pytest.approx(
        item["score"], abs=1e-3
    )


def test_placement_gaps_lead_the_list(client):
    # net.osi_tcpip was missed and unlocks most of networking: it should rank near the top.
    ids = [i["topic_id"] for i in client.get("/api/recommendations?limit=10").json()["items"]]
    assert "net.osi_tcpip" in ids


def test_weights_save_and_change_scores(client):
    before = client.get("/api/recommendations?limit=50").json()["items"]
    r = client.put("/api/settings", json={"weights": {"career_pull": 0, "leverage": 1}})
    assert r.status_code == 200
    assert r.json()["weights"]["leverage"] == 1
    after = client.get("/api/recommendations?limit=50").json()
    assert after["weights"]["career_pull"] == 0
    assert [i["topic_id"] for i in after["items"]] != [i["topic_id"] for i in before]
    reset = client.put("/api/settings", json={"reset_weights": True}).json()
    assert reset["weights"]["career_pull"] == 0.25


@pytest.mark.parametrize(
    "body",
    [
        {"weights": {"career_pull": 1.5}},
        {"weights": {"made_up": 0.5}},
        {"placement_imported_on": "2030-01-01"},
        {"weekly_hours": 0},
        {"session_minutes": 10000},
    ],
)
def test_settings_refuse_bad_or_read_only_keys(client, body):
    assert client.put("/api/settings", json=body).status_code == 422


def test_today_fits_the_budget(client):
    for minutes in (15, 30, 60, 120):
        plan = client.get(f"/api/today?minutes={minutes}").json()
        assert plan["planned"] <= minutes
        assert plan["items"]
    long = client.get("/api/today?minutes=120").json()
    assert "apply" in [i["kind"] for i in long["items"]]
    assert len(long["items"]) > len(client.get("/api/today?minutes=15").json()["items"])


@pytest.mark.parametrize("minutes", [0, 14, 481, "abc"])
def test_today_refuses_odd_budgets(client, minutes):
    assert client.get(f"/api/today?minutes={minutes}").status_code == 422


def test_recommendations_and_today_say_whether_a_lesson_exists(client):
    items = client.get("/api/recommendations?limit=100").json()["items"]
    by_id = {i["topic_id"]: i["has_lesson"] for i in items}
    assert by_id["net.osi_tcpip"] is True
    assert all(isinstance(v, bool) for v in by_id.values())
    plan = client.get("/api/today?minutes=60").json()["items"]
    assert all("has_lesson" in i for i in plan)
