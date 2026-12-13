"""Database tables for the owner's progress (docs/ARCHITECTURE.md, "Database tables").

The knowledge base (kb/) is the source of truth for *content*. The database stores only what
changes as the owner learns: mastery states, an activity log and settings.

Each class below is one table. SQLAlchemy turns Python code like `session.get(Mastery, "net.x")`
into SQL with the values sent separately ("parameterized"), so text from a request can never be
run as SQL. That is what stops SQL injection.

The CheckConstraints repeat the API's validation inside the database itself ("defense in depth"):
even a bug in the Python code can't store a mastery state that doesn't exist.

Changing a table here also needs a migration in backend/migrations/versions/ (see the lesson).
"""

from datetime import UTC, datetime
from typing import Any, Literal, get_args

from sqlalchemy import (
    JSON,
    CheckConstraint,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

MasteryState = Literal["unknown", "learning", "practiced", "mastered", "tested_out"]
# Why a topic has its state: so the owner can always see "from placement" vs "you set this".
MasterySource = Literal["aplus_baseline", "placement", "override", "manual", "quiz"]
ActivityKind = Literal["lesson", "quiz", "review", "apply", "placement", "manual", "session"]

MASTERY_STATES: tuple[str, ...] = get_args(MasteryState)
MASTERY_SOURCES: tuple[str, ...] = get_args(MasterySource)
ACTIVITY_KINDS: tuple[str, ...] = get_args(ActivityKind)


def utcnow() -> datetime:
    """The current time in UTC, without a timezone attached (SQLite has no timezone type).

    Every timestamp in the database is UTC, so they all compare correctly.
    """
    return datetime.now(UTC).replace(tzinfo=None)


def _in(column: str, values: tuple[str, ...]) -> str:
    quoted = ", ".join(f"'{v}'" for v in values)  # fixed values from this file, not user input
    return f"{column} IN ({quoted})"


class Base(DeclarativeBase):
    pass


class Mastery(Base):
    """One row per topic the owner has a state for. No row means `unknown`."""

    __tablename__ = "mastery"
    __table_args__ = (
        CheckConstraint(_in("state", MASTERY_STATES), name="ck_mastery_state"),
        CheckConstraint(_in("source", MASTERY_SOURCES), name="ck_mastery_source"),
        CheckConstraint("confidence >= 0 AND confidence <= 1", name="ck_mastery_confidence"),
    )

    topic_id: Mapped[str] = mapped_column(String(72), primary_key=True)
    state: Mapped[str] = mapped_column(String(16))
    confidence: Mapped[float] = mapped_column(Float)
    source: Mapped[str] = mapped_column(String(16))
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class Activity(Base):
    """The learning log: what was done, when, for how long, and how it felt (rating 1-5)."""

    __tablename__ = "activity"
    __table_args__ = (
        CheckConstraint(_in("kind", ACTIVITY_KINDS), name="ck_activity_kind"),
        CheckConstraint("minutes IS NULL OR (minutes >= 0 AND minutes <= 1440)", name="ck_minutes"),
        CheckConstraint("score IS NULL OR (score >= 0 AND score <= 1)", name="ck_score"),
        CheckConstraint("rating IS NULL OR (rating >= 1 AND rating <= 5)", name="ck_rating"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[str] = mapped_column(String(72), index=True)
    kind: Mapped[str] = mapped_column(String(16))
    minutes: Mapped[int | None] = mapped_column(Integer)
    score: Mapped[float | None] = mapped_column(Float)
    rating: Mapped[int | None] = mapped_column(Integer)
    note: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, index=True)


class Setting(Base):
    """Key/value settings. The value is stored as JSON, so it can be a number, list or mapping."""

    __tablename__ = "settings"

    key: Mapped[str] = mapped_column(String(64), primary_key=True)
    value: Mapped[Any] = mapped_column(JSON)


class ReviewCard(Base):
    """A quiz question to see again later. FSRS decides when (`due_at`) from how each review went.

    One card per question: missing it again doesn't make a duplicate, it reschedules the card.
    """

    __tablename__ = "review_card"
    __table_args__ = (UniqueConstraint("topic_id", "question_id", name="uq_card_question"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[str] = mapped_column(String(72))  # a topic or build-lesson id
    question_id: Mapped[str] = mapped_column(String(40))
    fsrs_state: Mapped[Any] = mapped_column(JSON)  # the scheduler's memory of this card
    due_at: Mapped[datetime] = mapped_column(DateTime, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


CourseWave = Literal["passive", "active"]
COURSE_WAVES: tuple[str, ...] = get_args(CourseWave)

PHRASE_TEXT_MAX = 200
PHRASE_NOTE_MAX = 500
PHRASE_SOURCE_MAX = 60


class CourseLesson(Base):
    """One ticked lesson of an outside course (kb/courses.yaml), per wave. No row means not done.

    Only the lesson *number* is stored: never the course's own text or audio.
    """

    __tablename__ = "course_lesson"
    __table_args__ = (
        UniqueConstraint("course_id", "lesson", "wave", name="uq_course_lesson"),
        CheckConstraint(_in("wave", COURSE_WAVES), name="ck_course_wave"),
        CheckConstraint("lesson >= 1 AND lesson <= 500", name="ck_course_lesson"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    course_id: Mapped[str] = mapped_column(String(72), index=True)
    lesson: Mapped[int] = mapped_column(Integer)
    wave: Mapped[str] = mapped_column(String(8))
    done_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class PhraseCard(Base):
    """A phrase you typed in yourself (front: the cue, back: the answer), scheduled by FSRS.

    Kept apart from `review_card`, whose rows point at quiz questions in the KB. This text comes
    from you, so the API limits its length and the browser only ever shows it as plain text.
    """

    __tablename__ = "phrase_card"
    __table_args__ = (
        CheckConstraint(f"length(front) BETWEEN 1 AND {PHRASE_TEXT_MAX}", name="ck_phrase_front"),
        CheckConstraint(f"length(back) BETWEEN 1 AND {PHRASE_TEXT_MAX}", name="ck_phrase_back"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    front: Mapped[str] = mapped_column(String(PHRASE_TEXT_MAX))
    back: Mapped[str] = mapped_column(String(PHRASE_TEXT_MAX))
    note: Mapped[str | None] = mapped_column(String(PHRASE_NOTE_MAX))
    source: Mapped[str | None] = mapped_column(String(PHRASE_SOURCE_MAX))
    fsrs_state: Mapped[Any] = mapped_column(JSON)
    due_at: Mapped[datetime] = mapped_column(DateTime, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class NewsItem(Base):
    """One cached news story: plain text and a link only (never HTML). Dropped after 30 days."""

    __tablename__ = "news_item"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    source_id: Mapped[str] = mapped_column(String(40), index=True)
    url: Mapped[str] = mapped_column(String(2000), unique=True)
    title: Mapped[str] = mapped_column(String(300))
    summary_text: Mapped[str] = mapped_column(Text)
    lang: Mapped[str] = mapped_column(String(2))
    published_at: Mapped[datetime | None] = mapped_column(DateTime, index=True)
    fetched_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)


class NewsTag(Base):
    """Which topics a story mentions. Deleting a story deletes its tags (ON DELETE CASCADE)."""

    __tablename__ = "news_tag"

    news_id: Mapped[int] = mapped_column(
        ForeignKey("news_item.id", ondelete="CASCADE"), primary_key=True
    )
    topic_id: Mapped[str] = mapped_column(String(72), primary_key=True, index=True)
