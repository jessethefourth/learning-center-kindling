"""Phase 10: outside courses (Assimil) and your own phrase cards."""

import copy

import pytest
from fastapi.testclient import TestClient

from app.kb.models import Course
from app.main import create_app
from app.services import courses as svc
from app.services.today import plan_today
from tests.content_kb import make_content_kb

CID = "course.assimil_spanish_en"


@pytest.fixture
def client(tmp_path):
    app = create_app(
        kb_dir=make_content_kb(tmp_path), db_path=tmp_path / "k.sqlite", news_auto=False
    )
    return TestClient(app, base_url="http://127.0.0.1:8000")


def course(**kw) -> Course:
    base = {
        "id": "course.test",
        "title": "Test course (edition)",
        "publisher": "Test",
        "lessons": 100,
        "active_wave_from": 50,
        "main_topic": "es.conversation",
        "status": "unverified",
        "sources": ["https://example.org/x"],
        "verified_on": "2026-12-13",
    }
    return Course.model_validate(base | kw)


# ---------- the wave math (pure functions) ----------


def test_passive_wave_runs_in_order():
    st = svc.state(course(), {1, 2, 3, 5}, set())
    assert st.next_passive == 4 and st.passive_done == 4
    assert not st.active_open and st.next_active is None


def test_active_wave_opens_at_lesson_50_and_trails_by_49():
    c = course()
    st = svc.state(c, set(range(1, 50)), set())
    assert not st.active_open  # lesson 50 not done yet
    st = svc.state(c, set(range(1, 51)), set())
    assert st.active_open and st.active_limit == 1 and st.next_active == 1
    st = svc.state(c, set(range(1, 56)), set())
    assert st.active_limit == 6 and st.next_active == 1
    st = svc.state(c, set(range(1, 56)), set(range(1, 7)))
    assert st.next_active is None  # caught up: nothing until passive lesson 56


def test_active_wave_catches_up_after_the_last_passive_lesson():
    st = svc.state(course(), set(range(1, 101)), set(range(1, 52)))
    assert st.next_passive is None and st.active_limit == 100 and st.next_active == 52


def test_single_wave_course_never_opens_an_active_wave():
    st = svc.state(course(active_wave_from=None), set(range(1, 100)), set())
    assert not st.active_open and st.next_active is None


def test_today_slot_minutes_and_one_lesson_a_day():
    c = course()
    st = svc.state(c, set(range(1, 56)), set())
    slot = svc.today_slot(c, st, ticked_today=False)
    assert slot and slot.passive == 56 and slot.active == 1 and slot.minutes == 30
    assert svc.slot_title(c, slot) == "Test course: lesson 56 + active review of lesson 1"
    assert svc.today_slot(c, st, ticked_today=True) is None


# ---------- the Today plan ----------


def test_today_course_slot_needs_30_minutes():
    course_due = [(CID, 20, "Assimil Spanish: lesson 1", "es.conversation")]
    assert "course" not in [i.kind for i in plan_today(15, [], [], [], None, course_due).items]
    plan = plan_today(30, [], [], [], None, course_due)
    item = next(i for i in plan.items if i.kind == "course")
    assert item.minutes == 20 and item.ref == CID and plan.planned <= 30


def test_today_phrases_share_the_review_budget():
    reviews = [(i, "net.osi", f"card {i}") for i in range(4)]
    phrases = [(i, f"phrase {i}") for i in range(30)]
    kinds = [i.kind for i in plan_today(30, [], reviews, [], phrases).items]
    assert kinds.count("review") == 4 and kinds.count("phrase") == 6  # 10 slots in all


# ---------- course API ----------


def test_course_detail_and_ticking(client):
    r = client.get(f"/api/courses/{CID}")
    assert r.status_code == 200
    c = r.json()
    assert c["lessons"] == 100 and c["next_passive"] == 1 and c["today"]["passive"] == 1
    assert c["status"] in ("active", "unverified") and c["sources"]

    r = client.post(f"/api/courses/{CID}/lessons", json={"lesson": 1, "wave": "passive"})
    assert r.status_code == 201
    c = r.json()
    assert c["passive_lessons"] == [1] and c["ticked_today"] and c["today"] is None
    # Ticking again changes nothing and logs no extra time.
    client.post(f"/api/courses/{CID}/lessons", json={"lesson": 1, "wave": "passive"})
    activity = client.get("/api/progress/es.conversation").json()["activity"]
    logged = [a for a in activity if "lesson 1 " in (a["note"] or "")]
    assert len(logged) == 1 and logged[0]["minutes"] == 20

    r = client.request("DELETE", f"/api/courses/{CID}/lessons/passive/1", json={})
    assert r.status_code == 200 and r.json()["passive_lessons"] == []


def test_mark_through_opens_the_active_wave_without_counting_as_today(client):
    c = client.post(f"/api/courses/{CID}/mark-through", json={"through": 55}).json()
    assert c["passive_done"] == 55 and c["next_passive"] == 56
    assert c["active_open"] and c["active_limit"] == 6 and c["next_active"] == 1
    assert not c["ticked_today"] and c["today"]["minutes"] == 30


def test_course_shows_on_today_and_can_be_hidden(client):
    items = client.get("/api/today?minutes=60").json()["items"]
    assert any(i["kind"] == "course" and i["ref"] == CID for i in items)
    assert client.put(f"/api/courses/{CID}/today", json={"on": False}).json()["on_today"] is False
    items = client.get("/api/today?minutes=60").json()["items"]
    assert not any(i["kind"] == "course" for i in items)
    assert client.get("/api/courses").json()[0]["on_today"] is False


@pytest.mark.parametrize(
    ("method", "url", "body", "code"),
    [
        ("get", "/api/courses/course.nope", None, 404),
        ("get", "/api/courses/..%2Fsecrets", None, 404),
        ("get", "/api/courses/COURSE.X", None, 422),
        ("post", f"/api/courses/{CID}/lessons", {"lesson": 101, "wave": "passive"}, 422),
        ("post", f"/api/courses/{CID}/lessons", {"lesson": 0, "wave": "passive"}, 422),
        ("post", f"/api/courses/{CID}/lessons", {"lesson": 1, "wave": "third"}, 422),
        ("post", f"/api/courses/{CID}/lessons", {"lesson": 1, "wave": "passive", "x": 1}, 422),
        ("post", f"/api/courses/{CID}/mark-through", {"through": 501}, 422),
        ("delete", f"/api/courses/{CID}/lessons/passive/abc", None, 422),
        ("delete", f"/api/courses/{CID}/lessons/sideways/1", None, 422),
    ],
)
def test_course_inputs_are_checked(client, method, url, body, code):
    kwargs = {"json": body if body is not None else {}} if method != "get" else {}
    assert client.request(method.upper(), url, **kwargs).status_code == code


# ---------- phrase API ----------


def test_phrase_lifecycle(client):
    r = client.post(
        "/api/phrases",
        json={"front": "  The bill, please  ", "back": "La cuenta, por favor", "source": "lesson"},
    )
    assert r.status_code == 201
    p = r.json()
    assert p["front"] == "The bill, please" and p["note"] is None
    assert (
        client.post(
            "/api/phrases", json={"front": "The bill, please", "back": "La cuenta, por favor"}
        ).status_code
        == 409
    )
    assert [d["id"] for d in client.get("/api/phrases/due").json()] == [p["id"]]

    items = client.get("/api/today?minutes=30").json()["items"]
    assert any(i["kind"] == "phrase" and i["ref"] == p["id"] for i in items)

    g = client.post(f"/api/phrases/{p['id']}/grade", json={"grade": "good"})
    assert g.status_code == 200 and g.json()["due_at"] > p["due_at"]
    assert client.get("/api/phrases/due").json() == []

    e = client.put(f"/api/phrases/{p['id']}", json={"front": "Bill?", "back": "¿La cuenta?"})
    assert e.json()["back"] == "¿La cuenta?" and e.json()["due_at"] == g.json()["due_at"]

    listing = client.get("/api/phrases", params={"q": "cuenta"}).json()
    assert listing["total"] == 1
    assert client.get("/api/phrases", params={"q": "%"}).json()["total"] == 0  # literal %

    assert client.request("DELETE", f"/api/phrases/{p['id']}", json={}).status_code == 204
    assert client.request("DELETE", f"/api/phrases/{p['id']}", json={}).status_code == 404


@pytest.mark.parametrize(
    "body",
    [
        {"front": "", "back": "x"},
        {"front": "   ", "back": "x"},
        {"front": "x" * 201, "back": "x"},
        {"front": "a\x00b", "back": "x"},
        {"front": "a\nb", "back": "x"},
        {"front": "x", "back": "y", "note": "n" * 501},
        {"front": "x", "back": "y", "extra": 1},
        {"front": "x"},
    ],
)
def test_phrase_bad_input_is_refused(client, body):
    assert client.post("/api/phrases", json=body).status_code == 422


def test_phrase_text_is_stored_as_plain_text(client):
    p = client.post("/api/phrases", json={"front": "<script>alert(1)</script>", "back": "ñ ¿¡"})
    assert p.status_code == 201 and p.json()["front"] == "<script>alert(1)</script>"


def test_phrase_ids_and_grades_are_checked(client):
    assert client.post("/api/phrases/0/grade", json={"grade": "good"}).status_code == 422
    assert client.post("/api/phrases/99/grade", json={"grade": "good"}).status_code == 404
    pid = client.post("/api/phrases", json={"front": "a", "back": "b"}).json()["id"]
    assert client.post(f"/api/phrases/{pid}/grade", json={"grade": "perfect"}).status_code == 422


# ---------- backup ----------


def test_backup_includes_phrases_and_course_ticks(client):
    client.post("/api/phrases", json={"front": "Hello", "back": "Hola"})
    client.post(f"/api/courses/{CID}/mark-through", json={"through": 3})
    backup = client.post("/api/export", json={}).json()
    assert len(backup["tables"]["phrase_card"]) == 1
    assert len(backup["tables"]["course_lesson"]) == 3

    old = copy.deepcopy(backup)  # a backup from before Phase 10 has no such tables
    del old["tables"]["phrase_card"], old["tables"]["course_lesson"]
    r = client.post("/api/import", json={"backup": old, "confirm": True})
    assert r.status_code == 200 and r.json()["phrase_card"] == 0
    assert client.get("/api/phrases").json()["total"] == 0

    r = client.post("/api/import", json={"backup": backup, "confirm": True})
    assert r.json()["phrase_card"] == 1 and r.json()["course_lesson"] == 3
    assert client.get(f"/api/courses/{CID}").json()["passive_done"] == 3
