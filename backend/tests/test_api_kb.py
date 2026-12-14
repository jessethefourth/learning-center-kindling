from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config import KB_DIR
from app.kb.loader import KBLoadError, load_kb
from app.main import app, create_app
from app.security import SECURITY_HEADERS

client = TestClient(app, base_url="http://127.0.0.1:8000")
KB = load_kb(KB_DIR)


def test_topics_lists_every_topic():
    data = client.get("/api/topics").json()
    assert len(data) == len([t for t in KB.topics if not t.retired])
    assert {"id", "title", "field", "prereqs", "is_bridge"} <= set(data[0])


def test_bridge_topics_are_flagged():
    data = {t["id"]: t for t in client.get("/api/topics").json()}
    assert data["elec.ohms_law"]["is_bridge"] is True  # in bridge.poe_power


def test_topic_detail():
    data = client.get("/api/topics/net.subnetting").json()
    assert data["topic"]["title"].startswith("IP addressing")
    assert [p["id"] for p in data["prereqs"]] == ["net.osi_tcpip"]
    assert any(b["id"] == "bridge.binary_everywhere" for b in data["bridges"])
    assert any(c["id"] == "career.it_network_security_path" for c in data["careers"])
    assert any(c["id"] == "cert.comptia_network_plus" for c in data["certifications"])
    assert data["unlocks_total"] >= len(data["unlocks"])


def test_topic_detail_unlocks():
    data = client.get("/api/topics/net.osi_tcpip").json()
    assert "net.subnetting" in [u["id"] for u in data["unlocks"]]


def test_unknown_topic_is_404():
    response = client.get("/api/topics/net.nope")
    assert response.status_code == 404
    assert response.json() == {"detail": "Topic not found"}


@pytest.mark.parametrize(
    "bad_id",
    ["NET.osi", "net", "net.osi;rm", "..%2F..%2Fetc%2Fpasswd", "net." + "a" * 80, "%3Cscript%3E"],
)
def test_malformed_topic_id_is_rejected(bad_id: str):
    response = client.get(f"/api/topics/{bad_id}")
    assert response.status_code in (404, 422)
    assert "Content-Security-Policy" in response.headers


@pytest.mark.parametrize(
    "path", ["/api/domains", "/api/bridges", "/api/careers", "/api/certifications"]
)
def test_list_endpoints(path: str):
    response = client.get(path)
    assert response.status_code == 200
    assert len(response.json()) > 0
    for name in SECURITY_HEADERS:
        assert name in response.headers


def test_certifications_keep_sources_and_dates():
    certs = {c["id"]: c for c in client.get("/api/certifications").json()}
    sec = certs["cert.comptia_security_plus"]
    assert sec["verified_on"] >= "2026-12-10"  # an ISO date, rechecked by /refresh-certs
    assert sec["sources"]


def test_endpoints_are_read_only():
    # Send JSON so the request gets past the write guard and reaches the router, which has no
    # write route here. (Without JSON the guard refuses it first, with 415.)
    assert client.post("/api/topics", json={}).status_code == 405
    assert client.request("DELETE", "/api/topics/net.subnetting", json={}).status_code == 405


def test_server_refuses_to_start_on_broken_kb():
    broken = Path(__file__).parent / "fixtures" / "kb_broken_ref"
    with pytest.raises(KBLoadError):
        create_app(broken)


def test_validation_errors_do_not_echo_input():
    response = client.get("/api/topics/%3Cscript%3Ealert(1)")
    assert response.status_code == 422
    assert response.json()["detail"] == "Invalid request"
    assert "<script>" not in response.text
