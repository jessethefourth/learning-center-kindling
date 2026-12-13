"""Lessons, quizzes, review cards and the in-app placement walk.

- Lessons are rendered and sanitized on the server (app/services/content.py).
- Quizzes are graded on the server; answers are sent only after you submit.
- Missed or flagged questions become review cards, scheduled by FSRS (app/services/srs.py).
"""

from datetime import UTC, datetime
from pathlib import Path as FsPath
from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, Path, Query, Request
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select

from app.api.kb import TopicIdParam
from app.db.models import Activity, Mastery, ReviewCard, Setting, utcnow
from app.db.session import transaction
from app.kb.models import Quiz
from app.kb.store import KBStore
from app.services import placement_walk as walk_svc
from app.services import srs
from app.services.content import render_file
from app.services.objectives import objective_label
from app.services.placement import STARTING_CONFIDENCE
from app.services.quizzes import grade, is_correct, public_question
from app.services.reviews import card_question, due_cards

router = APIRouter(prefix="/api", tags=["learning"])

# Database ids are positive and fit SQLite's 64-bit integers; anything else is refused (422)
# instead of overflowing inside the database driver.
CardId = Annotated[int, Path(ge=1, le=2**62)]
QuestionId = Annotated[str, Field(pattern=r"^[a-z0-9_]{1,40}$")]
AnswerIn = (
    Annotated[str, Field(max_length=500)]
    | Annotated[list[Annotated[str, Field(max_length=200)]], Field(max_length=30)]
)


class StrictIn(BaseModel):
    model_config = ConfigDict(extra="forbid")


def _store(request: Request) -> KBStore:
    return request.app.state.kb


def _now() -> datetime:
    return datetime.now(UTC).replace(tzinfo=None)


def _quiz(request: Request, quiz_id: str) -> Quiz:
    quiz = _store(request).quizzes.get(quiz_id)
    if quiz is None:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quiz


def _repo_path(store: KBStore, rel: str) -> FsPath:
    assert store.kb_dir is not None  # noqa: S101 - set by build_store
    return store.kb_dir.parent / rel


# ---------- content index and lessons ----------


class BuildLessonOut(BaseModel):
    id: str
    title: str
    phase: int
    est_minutes: int
    teaches: list[str]
    has_quiz: bool


class ContentIndex(BaseModel):
    topic_lessons: list[str]
    quizzes: list[str]
    build_lessons: list[BuildLessonOut]


@router.get("/content")
def content_index(request: Request) -> ContentIndex:
    store = _store(request)
    return ContentIndex(
        topic_lessons=sorted(store.topic_lessons),
        quizzes=sorted(store.quizzes),
        build_lessons=[
            BuildLessonOut(
                id=m.id,
                title=m.title,
                phase=m.phase,
                est_minutes=m.est_minutes,
                teaches=list(m.teaches),
                has_quiz=m.id in store.quizzes,
            )
            for _, m in sorted(store.build_lessons.values(), key=lambda pm: pm[1].phase)
        ],
    )


class LessonPartOut(BaseModel):
    part: int
    title: str
    est_minutes: int


class ObjectiveLabelOut(BaseModel):
    ref: str  # "cert.comptia_network_plus:1.4"
    cert_id: str
    label: str  # "Network+ 1.4"
    title: str  # the official objective title


class SuggestedPhraseOut(BaseModel):
    front: str
    back: str


class LessonOut(BaseModel):
    id: str
    title: str
    est_minutes: int
    sources: list[str] = []
    html: str  # sanitized on the server; see app/services/content.py
    part: int | None = None  # which part this is; None for a single-file lesson
    parts: list[LessonPartOut] = []  # every part of the topic's lesson, in order
    objectives: list[ObjectiveLabelOut] = []
    phrases: list[SuggestedPhraseOut] = []  # the lesson's suggested phrase cards


def _objective_labels(store: KBStore, refs: list[str]) -> list[ObjectiveLabelOut]:
    labels = (objective_label(store, r) for r in refs)
    return [ObjectiveLabelOut(**vars(lbl)) for lbl in labels if lbl is not None]


# Part numbers are small positive integers; anything else is refused (422) before any lookup.
PartParam = Annotated[int, Query(ge=1, le=50)]


@router.get("/lessons/topic/{topic_id}")
def topic_lesson(request: Request, topic_id: TopicIdParam, part: PartParam = 1) -> LessonOut:
    store = _store(request)
    parts = store.topic_lessons.get(topic_id)
    if not parts:
        raise HTTPException(status_code=404, detail="No lesson for this topic yet")
    if part > len(parts):
        raise HTTPException(status_code=404, detail="This lesson has no such part")
    path, meta = parts[part - 1]
    return LessonOut(
        id=meta.id,
        title=meta.title,
        est_minutes=meta.est_minutes,
        sources=list(meta.sources),
        html=render_file(_repo_path(store, path)),
        part=meta.part,
        parts=[
            LessonPartOut(part=m.part, title=m.title, est_minutes=m.est_minutes)
            for _, m in parts
            if m.part is not None
        ],
        objectives=_objective_labels(store, list(meta.objectives)),
        phrases=[SuggestedPhraseOut(front=p.front, back=p.back) for p in meta.phrases],
    )


@router.get("/lessons/build/{lesson_id}")
def build_lesson(request: Request, lesson_id: TopicIdParam) -> LessonOut:
    store = _store(request)
    found = store.build_lessons.get(lesson_id)
    if found is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    path, meta = found
    return LessonOut(
        id=meta.id,
        title=meta.title,
        est_minutes=meta.est_minutes,
        html=render_file(_repo_path(store, path)),
    )


# ---------- quizzes ----------


class PublicQuestion(BaseModel):
    id: str
    kind: str
    difficulty: int
    prompt: str
    choices: list[str]
    objective: ObjectiveLabelOut | None = None  # e.g. "Network+ 1.4"; not a hint to the answer


class QuizOut(BaseModel):
    topic: str
    questions: list[PublicQuestion]
    pass_mark: float = 0.8


@router.get("/quizzes/{quiz_id}")
def get_quiz(request: Request, quiz_id: TopicIdParam) -> QuizOut:
    quiz = _quiz(request, quiz_id)
    store = _store(request)
    return QuizOut(
        topic=quiz.topic,
        questions=[
            PublicQuestion(
                **public_question(q),
                objective=next(iter(_objective_labels(store, [q.objective])), None)
                if q.objective
                else None,
            )
            for q in quiz.questions
        ],
    )


class QuizSubmit(StrictIn):
    answers: Annotated[dict[QuestionId, AnswerIn], Field(max_length=100)]
    flagged: Annotated[list[QuestionId], Field(max_length=100)] = []
    test_out: bool = False  # true: a pass (>= 80%) marks the topic tested_out


class QuestionResultOut(BaseModel):
    id: str
    correct: bool
    answer: str | list[str]
    explanation: str


class QuizResultOut(BaseModel):
    score: float
    correct: int
    total: int
    passed: bool
    tested_out: bool
    new_review_cards: int
    results: list[QuestionResultOut]


def _schedule_miss(session, topic: str, question_id: str, now: datetime) -> bool:  # noqa: ANN001
    """Make (or reschedule) the review card for a missed or flagged question. True if new."""
    card = session.scalar(
        select(ReviewCard).where(
            ReviewCard.topic_id == topic, ReviewCard.question_id == question_id
        )
    )
    if card is None:
        state, _ = srs.new_card_state(now)
        state, due = srs.review(state, "again", now)
        session.add(
            ReviewCard(topic_id=topic, question_id=question_id, fsrs_state=state, due_at=due)
        )
        return True
    card.fsrs_state, card.due_at = srs.review(card.fsrs_state, "again", now)
    return False


@router.post("/quizzes/{quiz_id}/submit")
def submit_quiz(request: Request, quiz_id: TopicIdParam, body: QuizSubmit) -> QuizResultOut:
    store = _store(request)
    quiz = _quiz(request, quiz_id)
    known = {q.id for q in quiz.questions}
    if not set(body.answers) <= known or not set(body.flagged) <= known:
        raise HTTPException(status_code=422, detail="Answer for a question not in this quiz")
    result = grade(quiz, body.answers)
    now = _now()
    tested_out = False
    with transaction(request.app.state.db) as session:
        new_cards = 0
        to_review = {r.id for r in result.results if not r.correct} | set(body.flagged)
        for qid in sorted(to_review):
            new_cards += _schedule_miss(session, quiz.topic, qid, now)
        is_topic = quiz.topic in store.topics
        if is_topic:
            session.add(
                Activity(
                    topic_id=quiz.topic,
                    kind="quiz",
                    score=result.score,
                    note=f"{'test-out' if body.test_out else 'practice'}: "
                    f"{result.correct}/{result.total}",
                )
            )
        if body.test_out and result.passed and is_topic:
            row = session.get(Mastery, quiz.topic)
            if row is None or row.state != "mastered":
                if row is None:
                    row = Mastery(topic_id=quiz.topic)
                    session.add(row)
                row.state, row.source = "tested_out", "quiz"
                row.confidence = max(STARTING_CONFIDENCE["tested_out"], result.score)
                row.updated_at = now
                tested_out = True
    return QuizResultOut(
        score=result.score,
        correct=result.correct,
        total=result.total,
        passed=result.passed,
        tested_out=tested_out,
        new_review_cards=new_cards,
        results=[
            QuestionResultOut(
                id=r.id, correct=r.correct, answer=r.answer, explanation=r.explanation
            )
            for r in result.results
        ],
    )


# ---------- review cards ----------


class ReviewCardOut(BaseModel):
    id: int
    topic_id: str
    topic_title: str
    due_at: datetime
    question: PublicQuestion


def _title(store: KBStore, topic_id: str) -> str:
    if topic_id in store.topics:
        return store.topics[topic_id].title
    found = store.build_lessons.get(topic_id)
    return found[1].title if found else topic_id


@router.get("/reviews/due")
def reviews_due(
    request: Request, limit: Annotated[int, Query(ge=1, le=200)] = 50
) -> list[ReviewCardOut]:
    store = _store(request)
    with request.app.state.db() as session:
        return [
            ReviewCardOut(
                id=card.id,
                topic_id=card.topic_id,
                topic_title=_title(store, card.topic_id),
                due_at=card.due_at.replace(tzinfo=UTC),
                question=PublicQuestion(**public_question(q)),
            )
            for card, q in due_cards(store, session, _now(), limit)
        ]


class CardAnswer(BaseModel):
    answer: str | list[str]
    explanation: str
    correct: bool | None  # if you typed or picked an answer before revealing


class RevealIn(StrictIn):
    given: AnswerIn | None = None


@router.post("/reviews/{card_id}/reveal")
def reveal(request: Request, card_id: CardId, body: RevealIn) -> CardAnswer:
    """Show a card's answer. (POST, so the answer isn't fetched by mistake before you try.)"""
    store = _store(request)
    with request.app.state.db() as session:
        card = session.get(ReviewCard, card_id)
        q = card_question(store, card) if card else None
    if q is None:
        raise HTTPException(status_code=404, detail="Card not found")
    return CardAnswer(
        answer=q.answer,
        explanation=q.explanation,
        correct=None if body.given is None else is_correct(q, body.given),
    )


class GradeIn(StrictIn):
    grade: srs.Grade


class GradeOut(BaseModel):
    id: int
    due_at: datetime


@router.post("/reviews/{card_id}")
def grade_card(request: Request, card_id: CardId, body: GradeIn) -> GradeOut:
    now = _now()
    with transaction(request.app.state.db) as session:
        card = session.get(ReviewCard, card_id)
        if card is None:
            raise HTTPException(status_code=404, detail="Card not found")
        card.fsrs_state, card.due_at = srs.review(card.fsrs_state, body.grade, now)
        if card.topic_id in _store(request).topics:
            session.add(Activity(topic_id=card.topic_id, kind="review", minutes=1, note=body.grade))
        return GradeOut(id=card.id, due_at=card.due_at.replace(tzinfo=UTC))


# ---------- in-app placement walk ----------

WALK_KEY = "placement_walk"


class WalkStart(StrictIn):
    fields: Annotated[
        list[Annotated[str, Field(pattern=r"^[a-z]{2,10}$")]], Field(min_length=1, max_length=20)
    ]


class WalkOut(BaseModel):
    active: bool
    done: bool
    answered: int
    field: str | None = None
    topic_id: str | None = None
    topic_title: str | None = None
    question: PublicQuestion | None = None
    results: dict[str, str] = {}  # the states that will be saved when you finish


def _walk_out(store: KBStore, walk: dict | None) -> WalkOut:
    if not walk:
        return WalkOut(active=False, done=False, answered=0)
    cur = walk_svc.current_question(store, walk)
    if cur is None:
        return WalkOut(
            active=True,
            done=True,
            answered=walk["answered"],
            results=walk_svc.final_states(store, walk),
        )
    topic, qid = cur
    q = walk_svc.quiz_question(store.quizzes[topic], qid)
    return WalkOut(
        active=True,
        done=False,
        answered=walk["answered"],
        field=store.topics[topic].field,
        topic_id=topic,
        topic_title=store.topics[topic].title,
        question=PublicQuestion(**public_question(q)),
    )


@router.get("/placement/fields")
def placement_fields(request: Request) -> dict[str, int]:
    """Fields that can be checked in the app, with how many topics each has questions for."""
    return walk_svc.fields_available(_store(request))


@router.get("/placement/walk")
def get_walk(request: Request) -> WalkOut:
    with request.app.state.db() as session:
        row = session.get(Setting, WALK_KEY)
    return _walk_out(_store(request), row.value if row else None)


@router.post("/placement/walk/start")
def start_walk(request: Request, body: WalkStart) -> WalkOut:
    store = _store(request)
    walk = walk_svc.start(store, list(dict.fromkeys(body.fields)))
    if not walk["fields"]:
        raise HTTPException(status_code=422, detail="None of those fields has placement questions")
    with transaction(request.app.state.db) as session:
        session.merge(Setting(key=WALK_KEY, value=walk))
    return _walk_out(store, walk)


class WalkAnswer(StrictIn):
    question_id: QuestionId
    answer: AnswerIn


class WalkAnswerOut(BaseModel):
    correct: bool
    answer: str | list[str]
    explanation: str
    next: WalkOut


@router.post("/placement/walk/answer")
def answer_walk(request: Request, body: WalkAnswer) -> WalkAnswerOut:
    store = _store(request)
    with transaction(request.app.state.db) as session:
        row = session.get(Setting, WALK_KEY)
        walk = dict(row.value) if row else None
        cur = walk_svc.current_question(store, walk) if walk else None
        if cur is None or cur[1] != body.question_id:
            raise HTTPException(status_code=409, detail="That isn't the current question")
        q = walk_svc.quiz_question(store.quizzes[cur[0]], cur[1])
        correct = is_correct(q, body.answer)
        walk = walk_svc.record_answer(store, walk, correct)
        session.merge(Setting(key=WALK_KEY, value=walk))
    return WalkAnswerOut(
        correct=correct, answer=q.answer, explanation=q.explanation, next=_walk_out(store, walk)
    )


class Confirm(StrictIn):
    confirm: Literal[True]


@router.post("/placement/walk/finish")
def finish_walk(request: Request, body: Confirm) -> dict[str, int]:
    """Save the walk's results as mastery. Topics you set by hand are kept."""
    store = _store(request)
    now = utcnow()
    with transaction(request.app.state.db) as session:
        row = session.get(Setting, WALK_KEY)
        walk = row.value if row else None
        if not walk or walk_svc.current_question(store, walk) is not None:
            raise HTTPException(status_code=409, detail="The placement check isn't finished")
        saved = 0
        for topic, state in sorted(walk_svc.final_states(store, walk).items()):
            m = session.get(Mastery, topic)
            if m is not None and m.source == "manual":
                continue
            if state == "practiced" and m is not None and m.state in ("mastered", "tested_out"):
                continue  # don't lower a stronger state just because it's upstream
            if m is None:
                m = Mastery(topic_id=topic)
                session.add(m)
            m.state, m.source, m.updated_at = state, "placement", now
            m.confidence = STARTING_CONFIDENCE[state]
            session.add(Activity(topic_id=topic, kind="placement", note=f"in-app check: {state}"))
            saved += 1
        session.delete(row)
    return {"saved": saved}


@router.post("/placement/walk/cancel")
def cancel_walk(request: Request, body: Confirm) -> dict[str, bool]:
    with transaction(request.app.state.db) as session:
        row = session.get(Setting, WALK_KEY)
        if row:
            session.delete(row)
    return {"cancelled": True}
