"""Outside courses (kb/courses.yaml), such as Assimil: tick off numbered lessons, wave by wave.

Kindling never stores a course's own text or audio, only which lesson numbers you've done. Every
input is checked twice: its shape (a strict pattern or number range), then against what exists
(the course in the KB, its lesson count).
"""

from datetime import date, timedelta
from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, Path, Request, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.db.models import Activity, CourseLesson, Setting, utcnow
from app.db.session import transaction
from app.kb.models import Course
from app.kb.store import KBStore
from app.services import courses as svc
from app.services import hooks

router = APIRouter(prefix="/api", tags=["courses"])

CourseIdParam = Annotated[str, Path(pattern=r"^course\.[a-z0-9_]{1,60}$")]
LessonNum = Annotated[int, Field(ge=1, le=500)]
Wave = Literal["passive", "active"]


class StrictIn(BaseModel):
    model_config = ConfigDict(extra="forbid")


class TopicRef(BaseModel):
    id: str
    title: str


class TodayOut(BaseModel):
    minutes: int
    passive: int | None
    active: int | None
    title: str


class CourseSummaryOut(BaseModel):
    id: str
    title: str
    publisher: str
    lessons: int
    status: str
    passive_done: int
    active_done: int
    next_passive: int | None
    on_today: bool
    topic_ids: list[str]  # the Kindling topics this course goes with


class CourseOut(CourseSummaryOut):
    active_wave_from: int | None
    minutes_per_lesson: int
    active_minutes: int
    notes: str | None
    sources: list[str]
    verified_on: date
    main_topic: TopicRef
    topics: list[TopicRef]
    next_active: int | None
    active_open: bool
    active_limit: int
    ticked_today: bool
    today: TodayOut | None
    passive_lessons: list[int]
    active_lessons: list[int]


def _store(request: Request) -> KBStore:
    return request.app.state.kb


def _course(request: Request, course_id: str) -> Course:
    course = next((c for c in _store(request).kb.courses if c.id == course_id), None)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


def _check_lesson(course: Course, lesson: int, wave: str) -> None:
    if lesson > course.lessons:
        raise HTTPException(status_code=422, detail=f"This course has {course.lessons} lessons")
    if wave == "active" and course.active_wave_from is None:
        raise HTTPException(status_code=422, detail="This course has no active wave")


def _topic(store: KBStore, topic_id: str) -> TopicRef:
    return TopicRef(id=topic_id, title=store.topics[topic_id].title)


def _summary(course: Course, session: Session, off: set[str]) -> CourseSummaryOut:
    passive, active, _ = hooks.course_progress(session, course)
    st = svc.state(course, passive, active)
    return CourseSummaryOut(
        id=course.id,
        title=course.title,
        publisher=course.publisher,
        lessons=course.lessons,
        status=course.status,
        passive_done=st.passive_done,
        active_done=st.active_done,
        next_passive=st.next_passive,
        on_today=course.id not in off,
        topic_ids=list(course.topics),
    )


def _detail(store: KBStore, course: Course, session: Session) -> CourseOut:
    passive, active, ticked = hooks.course_progress(session, course)
    st = svc.state(course, passive, active)
    slot = svc.today_slot(course, st, ticked)
    off = hooks.courses_off_today(session)
    return CourseOut(
        **_summary(course, session, off).model_dump(),
        active_wave_from=course.active_wave_from,
        minutes_per_lesson=course.minutes_per_lesson,
        active_minutes=course.active_minutes,
        notes=course.notes,
        sources=list(course.sources),
        verified_on=course.verified_on,
        main_topic=_topic(store, course.main_topic),
        topics=[_topic(store, t) for t in course.topics],
        next_active=st.next_active,
        active_open=st.active_open,
        active_limit=st.active_limit,
        ticked_today=ticked,
        today=TodayOut(
            minutes=slot.minutes,
            passive=slot.passive,
            active=slot.active,
            title=svc.slot_title(course, slot),
        )
        if slot
        else None,
        passive_lessons=sorted(n for n in passive if n <= course.lessons),
        active_lessons=sorted(n for n in active if n <= course.lessons),
    )


@router.get("/courses")
def list_courses(request: Request) -> list[CourseSummaryOut]:
    with request.app.state.db() as session:
        off = hooks.courses_off_today(session)
        return [_summary(c, session, off) for c in _store(request).kb.courses]


@router.get("/courses/{course_id}")
def get_course(request: Request, course_id: CourseIdParam) -> CourseOut:
    course = _course(request, course_id)
    with request.app.state.db() as session:
        return _detail(_store(request), course, session)


class TickIn(StrictIn):
    lesson: LessonNum
    wave: Wave


@router.post("/courses/{course_id}/lessons", status_code=status.HTTP_201_CREATED)
def tick_lesson(request: Request, course_id: CourseIdParam, body: TickIn) -> CourseOut:
    """Mark one lesson done. Ticking it again changes nothing (and logs no extra time)."""
    course = _course(request, course_id)
    _check_lesson(course, body.lesson, body.wave)
    with transaction(request.app.state.db) as session:
        exists = session.scalar(
            select(CourseLesson.id).where(
                CourseLesson.course_id == course.id,
                CourseLesson.lesson == body.lesson,
                CourseLesson.wave == body.wave,
            )
        )
        if exists is None:
            session.add(CourseLesson(course_id=course.id, lesson=body.lesson, wave=body.wave))
            minutes = course.minutes_per_lesson if body.wave == "passive" else course.active_minutes
            short = course.title.split(" (")[0]
            session.add(
                Activity(
                    topic_id=course.main_topic,
                    kind="lesson",
                    minutes=minutes,
                    note=f"{short} lesson {body.lesson} ({body.wave})",
                )
            )
            session.flush()
        return _detail(_store(request), course, session)


@router.delete("/courses/{course_id}/lessons/{wave}/{lesson}")
def untick_lesson(
    request: Request,
    course_id: CourseIdParam,
    wave: Wave,
    lesson: Annotated[int, Path(ge=1, le=500)],
) -> CourseOut:
    """Undo a tick. (The time already logged stays in your activity history.)"""
    course = _course(request, course_id)
    _check_lesson(course, lesson, wave)
    with transaction(request.app.state.db) as session:
        session.execute(
            delete(CourseLesson).where(
                CourseLesson.course_id == course.id,
                CourseLesson.lesson == lesson,
                CourseLesson.wave == wave,
            )
        )
        session.flush()
        return _detail(_store(request), course, session)


class ThroughIn(StrictIn):
    through: LessonNum


@router.post("/courses/{course_id}/mark-through")
def mark_through(request: Request, course_id: CourseIdParam, body: ThroughIn) -> CourseOut:
    """You've already done passive lessons 1..N (e.g. from an earlier attempt). Logs no time.

    These ticks are dated yesterday, so they don't count as today's lesson.
    """
    course = _course(request, course_id)
    _check_lesson(course, body.through, "passive")
    earlier = utcnow() - timedelta(days=1)
    with transaction(request.app.state.db) as session:
        done = set(
            session.scalars(
                select(CourseLesson.lesson).where(
                    CourseLesson.course_id == course.id, CourseLesson.wave == "passive"
                )
            )
        )
        for n in range(1, body.through + 1):
            if n not in done:
                session.add(
                    CourseLesson(
                        course_id=course.id,
                        lesson=n,
                        wave="passive",
                        done_at=earlier,
                    )
                )
        session.flush()
        return _detail(_store(request), course, session)


class OnTodayIn(StrictIn):
    on: bool


@router.put("/courses/{course_id}/today")
def set_on_today(request: Request, course_id: CourseIdParam, body: OnTodayIn) -> CourseOut:
    """Show or hide this course's daily lesson on the Today screen."""
    course = _course(request, course_id)
    with transaction(request.app.state.db) as session:
        off = hooks.courses_off_today(session)
        off = off - {course.id} if body.on else off | {course.id}
        row = session.get(Setting, hooks.COURSES_OFF_TODAY)
        if row is None:
            session.add(Setting(key=hooks.COURSES_OFF_TODAY, value=sorted(off)))
        else:
            row.value = sorted(off)
        session.flush()
        return _detail(_store(request), course, session)
