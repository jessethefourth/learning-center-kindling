import copy

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.security import SECURITY_HEADERS
from tests.content_kb import make_content_kb

STRONG = "correct horse battery staple"


@pytest.fixture
def client(tmp_path):
    app = create_app(
        kb_dir=make_content_kb(tmp_path), db_path=tmp_path / "k.sqlite", news_auto=False
    )
    return TestClient(app, base_url="http://127.0.0.1:8000")


def _make_progress(client):
    client.put("/api/progress/net.subnetting", json={"state": "mastered"})
    client.post(
        "/api/activity",
        json={"topic_id": "net.subnetting", "minutes": 25, "rating": 4, "note": "drills"},
    )
    client.post("/api/quizzes/net.osi_tcpip/submit", json={"answers": {}})  # makes review cards
    client.put("/api/settings", json={"weights": {"leverage": 0.9}})


def _snapshot(client):
    return {
        "progress": client.get("/api/progress").json(),
        "settings": client.get("/api/settings").json(),
        "subnet": client.get("/api/progress/net.subnetting").json(),
    }


# ---------- backup ----------


def test_plain_backup_round_trip(client, tmp_path):
    _make_progress(client)
    before = _snapshot(client)
    backup = client.post("/api/export", json={}).json()
    assert backup["format"] == "kindling-backup"
    assert len(backup["tables"]["review_card"]) == 5

    # Wipe by restoring an empty backup, then restore the real one.
    empty = copy.deepcopy(backup)
    empty["tables"] = {"mastery": [], "activity": [], "review_card": [], "settings": []}
    assert client.post("/api/import", json={"backup": empty, "confirm": True}).status_code == 200
    assert client.get("/api/progress").json() == {}

    r = client.post("/api/import", json={"backup": backup, "confirm": True})
    assert r.status_code == 200 and r.json()["review_card"] == 5
    assert _snapshot(client) == before


def test_encrypted_backup_round_trip_and_wrong_passphrase(client):
    _make_progress(client)
    before = _snapshot(client)
    enc = client.post("/api/export", json={"passphrase": STRONG}).json()
    assert enc["format"] == "kindling-backup-encrypted"
    assert "net.subnetting" not in str(enc)  # nothing readable without the passphrase

    wrong = client.post(
        "/api/import", json={"backup": enc, "passphrase": "wrong passphrase!!", "confirm": True}
    )
    assert wrong.status_code == 422 and "passphrase" in wrong.json()["detail"]
    missing = client.post("/api/import", json={"backup": enc, "confirm": True})
    assert missing.status_code == 422
    ok = client.post("/api/import", json={"backup": enc, "passphrase": STRONG, "confirm": True})
    assert ok.status_code == 200
    assert _snapshot(client) == before


def test_tampered_encrypted_backup_is_refused(client):
    enc = client.post("/api/export", json={"passphrase": STRONG}).json()
    token = enc["token"]
    flipped = token[:-10] + ("A" if token[-10] != "A" else "B") + token[-9:]
    r = client.post(
        "/api/import",
        json={"backup": {**enc, "token": flipped}, "passphrase": STRONG, "confirm": True},
    )
    assert r.status_code == 422


def test_short_passphrase_is_refused(client):
    assert client.post("/api/export", json={"passphrase": "short"}).status_code == 422


@pytest.mark.parametrize(
    "mutate",
    [
        lambda b: b["tables"]["mastery"].append(
            {
                "topic_id": "net.x",
                "state": "genius",
                "confidence": 0.5,
                "source": "manual",
                "updated_at": "2026-12-10T00:00:00",
            }
        ),
        lambda b: b["tables"]["activity"].append(
            {"id": 1, "topic_id": "../etc", "kind": "session"}
        ),
        lambda b: b.update(format="something-else"),
        lambda b: b["tables"].update(extra=[]),
    ],
)
def test_invalid_backup_changes_nothing(client, mutate):
    _make_progress(client)
    before = _snapshot(client)
    bad = client.post("/api/export", json={}).json()
    mutate(bad)
    r = client.post("/api/import", json={"backup": bad, "confirm": True})
    assert r.status_code == 422
    assert "Traceback" not in r.text
    assert _snapshot(client) == before


def test_import_needs_confirm(client):
    backup = client.post("/api/export", json={}).json()
    assert client.post("/api/import", json={"backup": backup}).status_code == 422


# ---------- request size ----------


def test_oversized_bodies_are_refused(client):
    big_note = "x" * 1_100_000
    r = client.post(
        "/api/activity",
        content='{"note": "' + big_note + '"}',
        headers={"Content-Type": "application/json"},
    )
    assert r.status_code == 413
    assert "Content-Security-Policy" in r.headers


def test_oversized_body_without_content_length_is_refused(client):
    def chunks():
        for _ in range(20):
            yield b"x" * 100_000

    r = client.post("/api/activity", content=chunks(), headers={"Content-Type": "application/json"})
    assert r.status_code == 413


def test_backup_import_allows_larger_bodies(client):
    backup = client.post("/api/export", json={}).json()
    backup["tables"]["activity"] = [
        {
            "id": i,
            "topic_id": "net.subnetting",
            "kind": "session",
            "minutes": 30,
            "score": None,
            "rating": 3,
            "note": "n" * 300,
            "created_at": "2026-12-10T00:00:00",
        }
        for i in range(1, 4000)
    ]  # well over 1 MB
    assert client.post("/api/import", json={"backup": backup, "confirm": True}).status_code == 200


# ---------- production mode: serving the built frontend ----------


@pytest.fixture
def served(tmp_path):
    dist = tmp_path / "dist"
    (dist / "assets").mkdir(parents=True)
    (dist / "index.html").write_text("<!doctype html><div id=root></div>")
    (dist / "assets" / "app.js").write_text("console.log('hi')")
    (tmp_path / "secret.txt").write_text("do not serve")
    app = create_app(db_path=tmp_path / "k.sqlite", news_auto=False, frontend_dist=dist)
    return TestClient(app, base_url="http://127.0.0.1:8000")


def test_built_frontend_is_served_with_security_headers(served):
    r = served.get("/assets/app.js")
    assert r.status_code == 200 and "console.log" in r.text
    for name in SECURITY_HEADERS:
        assert name in r.headers
    page = served.get("/careers")  # client-side route -> index.html
    assert page.status_code == 200 and "id=root" in page.text


@pytest.mark.parametrize(
    "path", ["/../secret.txt", "/%2e%2e/secret.txt", "/assets/../../secret.txt", "/..%2fsecret.txt"]
)
def test_path_traversal_never_escapes_dist(served, path):
    assert "do not serve" not in served.get(path).text


def test_unknown_api_paths_are_404_not_the_page(served):
    assert served.get("/api/nope").status_code == 404
    assert served.get("/api/health").json() == {"status": "ok"}


def test_cli_backup_file_is_owner_only(tmp_path, monkeypatch):
    import stat

    from app import backup_cli

    monkeypatch.setattr(backup_cli, "DATA_DIR", tmp_path / "data")
    monkeypatch.setattr(backup_cli, "DB_PATH", tmp_path / "data" / "k.sqlite")
    backup_cli.do_export(encrypted=False)
    files = list((tmp_path / "data" / "backups").glob("kindling-*.json"))
    assert len(files) == 1
    assert stat.S_IMODE(files[0].stat().st_mode) == 0o600
    assert stat.S_IMODE(files[0].parent.stat().st_mode) == 0o700


def test_serve_switch_is_read_when_the_app_is_created(monkeypatch):
    # Regression: `python -m app --serve` sets the variable after app.config was imported.
    from app import config

    monkeypatch.setenv("KINDLING_SERVE_FRONTEND", "1")
    assert config.frontend_dist_from_env() == config.FRONTEND_DIST
    monkeypatch.setenv("KINDLING_SERVE_FRONTEND", "0")
    assert config.frontend_dist_from_env() is None
