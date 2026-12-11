import pytest
from fastapi.testclient import TestClient

from app.config import KB_DIR
from app.kb.graph import build_graph
from app.kb.models import Career, CareerUtility, Topic, TopicUtility
from app.kb.store import build_store
from app.main import create_app
from app.services.careers import cert_is_verified, readiness


def topic(tid, prereqs=(), hours=2):
    return Topic(
        id=tid,
        title=tid,
        field=tid.split(".")[0],
        summary="s",
        prereqs=list(prereqs),
        difficulty=1,
        est_hours=hours,
        utility=TopicUtility(everyday=1, civic=1, demand=1),
        keywords=[],
    )


TOPICS = {
    t.id: t
    for t in [
        topic("net.osi", hours=4),
        topic("net.subnet", ["net.osi"], hours=6),
        topic("net.dns", ["net.subnet"], hours=2),
    ]
}
GRAPH = build_graph({t.id: list(t.prereqs) for t in TOPICS.values()})
CAREER = Career(
    id="career.x",
    title="X",
    fields=["net"],
    barrier_tier=2,
    required_topics=["net.subnet", "net.dns"],
    utility=CareerUtility(civic=3, demand=3),
)


def test_readiness_is_weighted_by_hours_and_includes_prerequisites():
    r = readiness(CAREER, TOPICS, GRAPH, {"net.osi": "tested_out"})
    assert (r.hours_done, r.hours_total) == (4, 12)  # osi (a prerequisite) counts
    assert r.percent == pytest.approx(33.3)
    assert r.next_topics[0] == ("net.subnet", True)  # ready now
    assert ("net.dns", False) in r.next_topics


def test_learning_does_not_count_as_done():
    assert readiness(CAREER, TOPICS, GRAPH, {"net.osi": "learning"}).percent == 0


def test_everything_done_is_100():
    done = {t: "mastered" for t in TOPICS}
    assert readiness(CAREER, TOPICS, GRAPH, done).percent == 100


@pytest.fixture
def client(tmp_path):
    return TestClient(create_app(db_path=tmp_path / "k.sqlite"), base_url="http://127.0.0.1:8000")


def test_every_certification_fact_on_screen_has_a_date_and_source(client):
    """SPEC Phase 6 acceptance: no exam code, date or domain without verified_on and a source."""
    careers = client.get("/api/careers/progress").json()
    certs = [c for k in careers for c in k["certs"]] + [
        c for k in careers for s in k["stages"] for c in s["certs"]
    ]
    assert certs
    for c in certs:
        has_facts = c["exams"] or c["domains"] or c["notes"] or c["status"]
        if has_facts:
            assert c["verified"] and c["verified_on"] and c["sources"], c["id"]
        if not c["verified"]:
            assert not has_facts and not c["sources"], c["id"]
    sec_plus = next(c for c in certs if c["id"] == "cert.comptia_security_plus")
    assert [e["code"] for e in sec_plus["exams"]] == ["SY0-801", "SY0-701"]


def test_unverified_careers_hide_sources_and_dates(client):
    for c in client.get("/api/careers/progress").json():
        if not c["verified"]:
            assert c["verified_on"] is None and c["sources"] == []


def test_careers_are_sorted_by_priority_with_readiness(client):
    careers = client.get("/api/careers/progress").json()
    assert careers[0]["priority"] == 1.0  # IT/security and FinTech security are both 5/5
    it = next(c for c in careers if c["id"] == "career.it_network_security_path")
    assert 0 < it["readiness_percent"] < 100  # placement gave a head start, not the finish
    assert it["next_topics"]


def test_overlap_view_includes_it_and_electrical_careers(client):
    overlap = {c["id"] for c in client.get("/api/careers/progress").json() if c["overlap"]}
    assert "career.overlap_low_voltage" in overlap
    assert "career.it_network_security_path" not in overlap


def test_real_kb_verified_certs_have_sources():
    store = build_store(KB_DIR)
    for c in store.kb.certifications:
        if cert_is_verified(c):
            assert c.sources and c.verified_on
