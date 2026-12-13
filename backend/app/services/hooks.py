"""Where the Today screen gets its reviews and news.

Phase 3 built the Today screen before reviews (Phase 4) and news (Phase 5) existed. These functions
are the plug points it calls.
"""

from datetime import UTC, datetime, timedelta
from typing import TYPE_CHECKING

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.db.models import CourseLesson, NewsItem, NewsTag, PhraseCard, Setting
from app.kb.models import Course
from app.kb.store import KBStore
from app.services import courses as course_svc
from app.services.reviews import due_cards

ACTIVE = frozenset({"learning", "practiced", "mastered", "tested_out"})

if TYPE_CHECKING:
    from app.services.recommender import Inputs


def due_reviews(store: KBStore, session: Session, now: datetime) -> list[tuple[int, str, str]]:
    """(card id, topic id, prompt) for review cards due by `now`, oldest first."""
    return [(card.id, card.topic_id, q.prompt) for card, q in due_cards(store, session, now, 200)]


def due_phrases(session: Session, now: datetime, limit: int = 200) -> list[tuple[int, str]]:
    """(phrase id, front) for your own phrase cards due by `now`, oldest first."""
    rows = session.scalars(
        select(PhraseCard)
        .where(PhraseCard.due_at <= now.replace(tzinfo=None))
        .order_by(PhraseCard.due_at, PhraseCard.id)
        .limit(limit)
    )
    return [(p.id, p.front) for p in rows]


COURSES_OFF_TODAY = "courses_off_today"  # setting: course ids you've taken off the Today screen


def course_progress(session: Session, course: Course) -> tuple[set[int], set[int], bool]:
    """(passive lessons done, active lessons done, ticked a passive lesson today?).

    "Today" is the computer's local calendar day, since that's the day you're living in.
    """
    passive: set[int] = set()
    active: set[int] = set()
    today = datetime.now().astimezone().date()
    ticked_today = False
    for row in session.scalars(select(CourseLesson).where(CourseLesson.course_id == course.id)):
        if row.wave == "passive":
            passive.add(row.lesson)
            local = row.done_at.replace(tzinfo=UTC).astimezone().date()
            ticked_today = ticked_today or local == today
        else:
            active.add(row.lesson)
    return passive, active, ticked_today


def courses_off_today(session: Session) -> set[str]:
    row = session.get(Setting, COURSES_OFF_TODAY)
    value = row.value if row else []
    return {v for v in value if isinstance(v, str)} if isinstance(value, list) else set()


def today_courses(store: KBStore, session: Session) -> list[tuple[str, int, str, str]]:
    """(course id, minutes, title, main topic) for each course with a lesson due today."""
    off = courses_off_today(session)
    out = []
    for c in store.kb.courses:
        if c.id in off:
            continue
        passive, active, ticked = course_progress(session, c)
        slot = course_svc.today_slot(c, course_svc.state(c, passive, active), ticked)
        if slot:
            out.append((c.id, slot.minutes, course_svc.slot_title(c, slot), c.main_topic))
    return out


def today_news(session: Session, inp: "Inputs", limit: int = 5) -> list[tuple[int, str, str]]:
    """(news id, title, why) for this week's stories.

    Mostly stories tagged to topics you're learning or have learned. When you're actively studying
    Spanish, about a third of the slots go to Spanish-language stories for reading practice.
    """
    active = {t for t, s in inp.mastery.items() if s in ACTIVE}
    week = inp.now - timedelta(days=7)
    spanish = any(t.startswith("es.") and s == "learning" for t, s in inp.mastery.items()) or any(
        a.topic_id.startswith("es.") and a.created_at >= week for a in inp.activity
    )
    recent = or_(NewsItem.published_at >= week, NewsItem.published_at.is_(None))
    newest = (NewsItem.published_at.desc().nulls_last(), NewsItem.id.desc())

    es_slots = max(1, limit // 3) if spanish else 0
    es_rows = []
    if es_slots:
        es_rows = list(
            session.scalars(
                select(NewsItem)
                .where(recent, NewsItem.lang == "es")
                .order_by(*newest)
                .limit(es_slots)
            )
        )
    tagged = select(NewsTag.news_id).where(NewsTag.topic_id.in_(sorted(active)))
    tagged_rows = list(
        session.scalars(
            select(NewsItem)
            .where(recent, NewsItem.id.in_(tagged), NewsItem.id.notin_([n.id for n in es_rows]))
            .order_by(*newest)
            .limit(limit - len(es_rows))
        )
    )
    return [(n.id, n.title, "Tagged to topics you're studying") for n in tagged_rows] + [
        (n.id, n.title, "Spanish reading practice") for n in es_rows
    ]
