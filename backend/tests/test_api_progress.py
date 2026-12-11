import pytest
from fastapi.testclient import TestClient

from app.main import create_app

JSON = {"Content-Type": "application/json"}


@pytest.fixture
def client(tmp_path):
    # A fresh app and empty database for each test, so tests can't affect each other.
    return TestClient(create_app(db_path=tmp_path / "k.sqlite"), base_url="http://127.0.0.1:8000")


def test_progress_shows_imported_placement(client):
    data = client.get("/api/progress").json()
    assert data["web.react"]["state"] == "learning"
    assert data["web.react"]["source"] == "override"
    assert data["sec.crypto_basics"]["state"] == "tested_out"
    assert data["it.hardware"]["source"] == "placement"


def test_topic_progress_without_a_record_is_unknown(client):
    data = client.get("/api/progress/lit.russian_novels").json()
    assert data["mastery"] == {
        "state": "unknown",
        "confidence": 0.0,
        "source": None,
        "updated_at": None,
    }


def test_set_state_by_hand(client):
    r = client.put("/api/progress/net.subnetting", json={"state": "practiced"})
    assert r.status_code == 200
    body = r.json()
    assert body["mastery"]["state"] == "practiced"
    assert body["mastery"]["source"] == "manual"
    assert body["activity"][0]["kind"] == "manual"
    assert client.get("/api/progress").json()["net.subnetting"]["state"] == "practiced"


def test_tested_out_cannot_be_picked_by_hand(client):
    r = client.put("/api/progress/net.subnetting", json={"state": "tested_out"})
    assert r.status_code == 422


def test_unknown_fields_are_refused(client):
    r = client.put(
        "/api/progress/net.subnetting", json={"state": "learning", "source": "placement"}
    )
    assert r.status_code == 422


def test_unknown_topic_is_404(client):
    assert client.put("/api/progress/net.nope", json={"state": "learning"}).status_code == 404
    assert client.get("/api/progress/net.nope").status_code == 404


def test_sql_injection_attempt_in_topic_id_is_refused(client):
    r = client.get("/api/progress/net.x';DROP TABLE mastery;--")
    assert r.status_code in (404, 422)
    assert client.get("/api/progress").json()  # table still there


def test_log_a_session(client):
    r = client.post(
        "/api/activity",
        json={"topic_id": "net.subnetting", "minutes": 30, "rating": 4, "note": "did /26 drills"},
    )
    assert r.status_code == 201
    assert r.json()["kind"] == "session"
    acts = client.get("/api/progress/net.subnetting").json()["activity"]
    assert acts[0]["note"] == "did /26 drills"


@pytest.mark.parametrize(
    "body",
    [
        {"topic_id": "net.subnetting", "minutes": 0},
        {"topic_id": "net.subnetting", "minutes": 601},
        {"topic_id": "net.subnetting", "minutes": 30, "rating": 6},
        {"topic_id": "net.subnetting", "minutes": 30, "note": "x" * 501},
        {"topic_id": "NET.SUBNETTING", "minutes": 30},
        {"topic_id": "net.subnetting", "minutes": 30, "kind": "placement"},
    ],
)
def test_bad_activity_is_refused(client, body):
    assert client.post("/api/activity", json=body).status_code == 422


def test_settings_come_from_interview(client):
    s = client.get("/api/settings").json()
    assert s["weekly_hours"] == 8
    assert s["session_minutes"] == 30
    assert s["career_priority"]["career.it_network_security_path"] == 1.0
    assert s["placement_imported_on"] == "2026-12-10"


def test_placement_status(client):
    s = client.get("/api/placement/status").json()
    assert s == {
        "imported_on": "2026-12-10",
        "results_assessed_on": "2026-12-10",
        "newer_available": False,
    }


def test_reimport_needs_explicit_confirm_and_keeps_manual(client):
    client.put("/api/progress/web.react", json={"state": "mastered"})
    assert client.post("/api/placement/import", json={}).status_code == 422
    assert client.post("/api/placement/import", json={"confirm": False}).status_code == 422
    r = client.post("/api/placement/import", json={"confirm": True})
    assert r.status_code == 200
    assert client.get("/api/progress").json()["web.react"]["state"] == "mastered"


# ---------- CSRF: writes from another website ----------


def test_form_post_is_refused(client):
    # What a hidden <form method=post> on a malicious page would send.
    r = client.post(
        "/api/activity",
        content="topic_id=net.subnetting&minutes=30",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    assert r.status_code == 415
    assert "Content-Security-Policy" in r.headers


def test_text_plain_post_is_refused(client):
    # text/plain is the other "simple" type a page can send without asking permission first.
    r = client.post(
        "/api/placement/import", content='{"confirm": true}', headers={"Content-Type": "text/plain"}
    )
    assert r.status_code == 415


def test_foreign_origin_is_refused(client):
    r = client.put(
        "/api/progress/net.subnetting",
        json={"state": "mastered"},
        headers={"Origin": "https://evil.example"},
    )
    assert r.status_code == 403
    assert client.get("/api/progress").json().get("net.subnetting", {}).get("state") != "mastered"


@pytest.mark.parametrize("origin", ["http://127.0.0.1:5173", "http://localhost:8000"])
def test_own_origins_are_allowed(client, origin):
    r = client.put(
        "/api/progress/net.subnetting", json={"state": "learning"}, headers={"Origin": origin}
    )
    assert r.status_code == 200


def test_no_cors_headers_are_sent(client):
    r = client.options(
        "/api/activity",
        headers={"Origin": "https://evil.example", "Access-Control-Request-Method": "POST"},
    )
    assert "access-control-allow-origin" not in {k.lower() for k in r.headers}


def test_timestamps_are_labelled_utc(client):
    body = client.put("/api/progress/net.subnetting", json={"state": "learning"}).json()
    assert body["mastery"]["updated_at"].endswith("Z") or "+00:00" in body["mastery"]["updated_at"]


def test_null_origin_is_refused(client):
    # Sandboxed iframes and file:// pages send "Origin: null".
    r = client.put(
        "/api/progress/net.subnetting", json={"state": "mastered"}, headers={"Origin": "null"}
    )
    assert r.status_code == 403
    assert "Content-Security-Policy" in r.headers


@pytest.mark.parametrize("ctype", ["application/json-patch+json", "text/json", "application/jsonx"])
def test_lookalike_content_types_are_refused(client, ctype):
    r = client.post(
        "/api/placement/import", content='{"confirm": true}', headers={"Content-Type": ctype}
    )
    assert r.status_code == 415


def test_json_with_charset_is_accepted(client):
    r = client.put(
        "/api/progress/net.subnetting",
        content='{"state": "learning"}',
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    assert r.status_code == 200


def test_malformed_json_is_a_clean_422(client):
    r = client.post("/api/activity", content="{not json", headers=JSON)
    assert r.status_code == 422
    assert "{not json" not in r.text  # the bad input is not echoed back
