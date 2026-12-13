from datetime import datetime, timedelta
from html.parser import HTMLParser

import pytest
from fastapi.testclient import TestClient

from app.db.models import ReviewCard, utcnow
from app.main import create_app
from app.services import srs
from app.services.content import ALLOWED_TAGS, render_markdown
from tests.content_kb import make_content_kb


@pytest.fixture
def app(tmp_path):
    return create_app(kb_dir=make_content_kb(tmp_path), db_path=tmp_path / "k.sqlite")


@pytest.fixture
def client(app):
    return TestClient(app, base_url="http://127.0.0.1:8000")


# ---------- rendering (XSS) ----------


def _elements(html):
    found = []

    class Collect(HTMLParser):
        def handle_starttag(self, tag, attrs):
            found.append((tag, attrs))

    Collect().feed(html)
    return found


@pytest.mark.parametrize(
    "markdown",
    [
        "<script>alert(1)</script>",
        '<img src=x onerror="alert(1)">',
        "[x](javascript:alert(1))",
        "[x](JaVaScRiPt:alert(1))",
        '<a href="javascript:alert(1)">x</a>',
        "<iframe src=https://evil.example></iframe>",
        "[x](data:text/html;base64,PHNjcmlwdD5hbGVydCgxKTwvc2NyaXB0Pg==)",
        '<svg onload="alert(1)">',
        "<style>body{display:none}</style>",
    ],
)
def test_rendered_markdown_is_inert(markdown):
    # Parse the output like a browser would and inspect the real elements. Escaped text such as
    # "&lt;img onerror=...&gt;" is harmless: it's shown as characters, never run.
    tags = _elements(render_markdown(markdown))
    for tag, attrs in tags:
        assert tag in ALLOWED_TAGS, tag
        for name, value in attrs:
            assert not name.startswith("on"), name
            if name == "href":
                assert (
                    value.split(":", 1)[0].lower() in ("http", "https", "mailto")
                    or ":" not in value
                )


def test_rendered_markdown_keeps_safe_formatting():
    html = render_markdown("**bold** [rfc](https://www.rfc-editor.org/)\n\n| a |\n| - |\n| 1 |")
    assert "<strong>bold</strong>" in html
    assert 'href="https://www.rfc-editor.org/"' in html and 'rel="noopener noreferrer"' in html
    assert "<table>" in html


def test_topic_lesson_endpoint_serves_sanitized_html(client):
    data = client.get("/api/lessons/topic/net.osi_tcpip").json()
    assert "<table>" in data["html"]
    tags = _elements(data["html"])
    assert all(t in ALLOWED_TAGS for t, _ in tags)
    assert all(v.startswith("https://") for _, attrs in tags for n, v in attrs if n == "href")
    assert client.get("/api/lessons/topic/net.subnetting").status_code in (200, 404)


def test_content_index_lists_build_lessons_in_phase_order(client):
    idx = client.get("/api/content").json()
    phases = [b["phase"] for b in idx["build_lessons"]]
    assert phases == sorted(phases) and phases[0] == 0
    assert "net.osi_tcpip" in idx["quizzes"]
    lesson = client.get(f"/api/lessons/build/{idx['build_lessons'][0]['id']}").json()
    assert lesson["html"]


# ---------- quizzes ----------


def test_quiz_questions_never_include_answers(client):
    data = client.get("/api/quizzes/net.osi_tcpip").json()
    for q in data["questions"]:
        assert set(q) == {"id", "kind", "difficulty", "prompt", "choices", "objective"}
    order_q = next(q for q in data["questions"] if q["kind"] == "order")
    assert order_q["choices"] != ["Physical", "Data link", "Network"]  # not given away


ALL_RIGHT = {
    "q1": "Network",
    "q2": "  transport ",
    "q3": ["Physical", "Data link", "Network"],
    "q4": "Frame",
    "q5": "Physical",
}


def test_test_out_at_80_percent_marks_tested_out(client):
    answers = dict(ALL_RIGHT, q5="Session")  # 4/5 = 80%
    r = client.post(
        "/api/quizzes/net.osi_tcpip/submit", json={"answers": answers, "test_out": True}
    )
    body = r.json()
    assert body["score"] == pytest.approx(0.8) and body["passed"] and body["tested_out"]
    assert body["new_review_cards"] == 1  # the miss becomes a card
    m = client.get("/api/progress/net.osi_tcpip").json()["mastery"]
    assert (m["state"], m["source"]) == ("tested_out", "quiz")


def test_practice_quiz_does_not_change_mastery(client):
    client.post("/api/quizzes/net.osi_tcpip/submit", json={"answers": ALL_RIGHT})
    assert client.get("/api/progress/net.osi_tcpip").json()["mastery"]["state"] == "learning"


def test_failing_test_out_keeps_state(client):
    r = client.post(
        "/api/quizzes/net.osi_tcpip/submit", json={"answers": {"q1": "Network"}, "test_out": True}
    ).json()
    assert not r["passed"] and not r["tested_out"]
    assert r["new_review_cards"] == 4


@pytest.mark.parametrize(
    "body",
    [
        {"answers": {"q99": "x"}},
        {"answers": {"q1": "x" * 501}},
        {"answers": {}, "flagged": ["nope"]},
        {"answers": {}, "score": 1.0},
    ],
)
def test_bad_submissions_are_refused(client, body):
    assert client.post("/api/quizzes/net.osi_tcpip/submit", json=body).status_code == 422


# ---------- reviews ----------


def test_missed_question_becomes_a_due_review(app, client):
    client.post("/api/quizzes/net.osi_tcpip/submit", json={"answers": dict(ALL_RIGHT, q4="Packet")})
    with app.state.db() as s:
        card = s.query(ReviewCard).one()  # only the miss
        assert card.question_id == "q4"
        assert card.due_at - utcnow() < timedelta(minutes=15)  # FSRS: see it again today
        card.due_at = utcnow() - timedelta(seconds=1)  # skip ahead to when it's due
        s.commit()
    due = client.get("/api/reviews/due").json()
    assert [d["question"]["id"] for d in due] == ["q4"]
    assert set(due[0]["question"]) == {"id", "kind", "difficulty", "prompt", "choices", "objective"}


def test_review_flow(app, client):
    client.post("/api/quizzes/net.osi_tcpip/submit", json={"answers": {}, "flagged": []})
    with app.state.db() as s:
        card = s.query(ReviewCard).filter_by(question_id="q1").one()
        card_id, first_due = card.id, card.due_at
    assert first_due - utcnow() < timedelta(minutes=15)  # due today
    revealed = client.post(f"/api/reviews/{card_id}/reveal", json={"given": "Network"}).json()
    assert revealed["correct"] is True and revealed["answer"] == "Network"
    graded = client.post(f"/api/reviews/{card_id}", json={"grade": "good"})
    assert graded.status_code == 200
    assert client.post(f"/api/reviews/{card_id}", json={"grade": "perfect"}).status_code == 422
    assert client.post("/api/reviews/99999", json={"grade": "good"}).status_code == 404


def test_srs_intervals_grow_with_good_reviews():
    now = datetime(2026, 12, 10, 9, 0)
    state, due = srs.new_card_state(now)
    state, due1 = srs.review(state, "again", now)
    assert due1 - now < timedelta(hours=1)  # missed: see it again today
    t = due1
    gaps = []
    for _ in range(4):
        state, nxt = srs.review(state, "good", t)
        gaps.append(nxt - t)
        t = nxt
    assert gaps[-1] > timedelta(days=3)  # later reviews are days apart
    assert gaps[-1] > gaps[0]


def test_today_includes_due_reviews(app, client):
    client.post("/api/quizzes/net.osi_tcpip/submit", json={"answers": {}})
    with app.state.db() as s:  # pretend the cards came due yesterday
        for c in s.query(ReviewCard).all():
            c.due_at = utcnow() - timedelta(days=1)
        s.commit()
    plan = client.get("/api/today?minutes=30").json()
    assert [i["kind"] for i in plan["items"]].count("review") == 5


# ---------- placement walk ----------


def test_placement_walk_goes_harder_after_two_right(app, client):
    store = app.state.kb
    assert client.get("/api/placement/fields").json().get("net", 0) >= 2
    w = client.post("/api/placement/walk/start", json={"fields": ["net"]}).json()
    assert store.topics[w["topic_id"]].difficulty == 3  # closest to 3 goes first
    seen = []
    while not w["done"]:
        topic, qid = w["topic_id"], w["question"]["id"]
        if not seen or seen[-1] != topic:
            seen.append(topic)
        right = next(q.answer for q in store.quizzes[topic].questions if q.id == qid)
        r = client.post("/api/placement/walk/answer", json={"question_id": qid, "answer": right})
        assert r.status_code == 200, r.text
        assert r.json()["correct"]
        w = r.json()["next"]
    for a, b in zip(seen, seen[1:], strict=False):
        assert b in store.graph.unlocks[a]  # all right -> a harder topic it unlocks
    assert all(w["results"][t] == "tested_out" for t in seen)
    upstream = set(store.graph.prereqs[seen[0]])
    assert upstream and all(w["results"][u] in ("practiced", "tested_out") for u in upstream)
    assert client.post("/api/placement/walk/finish", json={"confirm": True}).json()["saved"] >= 2
    assert client.get(f"/api/progress/{seen[0]}").json()["mastery"]["state"] == "tested_out"
    assert client.get("/api/placement/walk").json()["active"] is False


def test_placement_walk_goes_easier_after_two_wrong(app, client):
    store = app.state.kb
    w = client.post("/api/placement/walk/start", json={"fields": ["net"]}).json()
    first = w["topic_id"]
    for _ in range(2):
        r = client.post(
            "/api/placement/walk/answer", json={"question_id": w["question"]["id"], "answer": "zzz"}
        ).json()
        w = r["next"]
    if not w["done"]:
        assert w["topic_id"] in store.graph.prereqs[first]  # moved to an easier prerequisite


def test_placement_walk_rejects_out_of_turn_answers(client):
    client.post("/api/placement/walk/start", json={"fields": ["net"]})
    r = client.post("/api/placement/walk/answer", json={"question_id": "q9", "answer": "x"})
    assert r.status_code == 409
    assert client.post("/api/placement/walk/finish", json={"confirm": True}).status_code == 409


@pytest.mark.parametrize("card_id", ["0", "-1", str(2**70), "abc"])
def test_odd_card_ids_are_refused_cleanly(client, card_id):
    assert client.post(f"/api/reviews/{card_id}", json={"grade": "good"}).status_code == 422
    assert client.post(f"/api/reviews/{card_id}/reveal", json={}).status_code == 422


# ---------- multi-part lessons and objective labels ----------


def test_lesson_parts_default_to_part_one_and_list_every_part(client):
    data = client.get("/api/lessons/topic/net.subnetting").json()
    assert data["part"] == 1 and data["title"] == "Fixture part 1"
    assert [p["part"] for p in data["parts"]] == [1, 2]
    assert data["objectives"] == [
        {
            "ref": "cert.comptia_network_plus:1.7",
            "cert_id": "cert.comptia_network_plus",
            "label": "Network+ 1.7",
            "title": "Given a scenario, use appropriate IPv4 network addressing.",
        }
    ]
    second = client.get("/api/lessons/topic/net.subnetting?part=2").json()
    assert second["part"] == 2 and "Part 2 text" in second["html"]


def test_single_file_lesson_has_no_parts(client):
    data = client.get("/api/lessons/topic/net.osi_tcpip").json()
    assert data["part"] is None and data["parts"] == []


@pytest.mark.parametrize(("part", "status"), [("3", 404), ("0", 422), ("51", 422), ("x", 422)])
def test_bad_part_numbers_are_refused(client, part, status):
    assert client.get(f"/api/lessons/topic/net.subnetting?part={part}").status_code == status
