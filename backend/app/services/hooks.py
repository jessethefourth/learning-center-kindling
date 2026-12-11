"""Where the Today screen gets its reviews and news.

Phase 3 built the Today screen before reviews (Phase 4) and news (Phase 5) existed. These functions
are the plug points it calls.
"""

from datetime import datetime, timedelta
from typing import TYPE_CHECKING

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.db.models import NewsItem, NewsTag
from app.kb.store import KBStore
from app.services.reviews import due_cards

ACTIVE = frozenset({"learning", "practiced", "mastered", "tested_out"})

if TYPE_CHECKING:
    from app.services.recommender import Inputs


def due_reviews(store: KBStore, session: Session, now: datetime) -> list[tuple[int, str, str]]:
    """(card id, topic id, prompt) for review cards due by `now`, oldest first."""
    return [(card.id, card.topic_id, q.prompt) for card, q in due_cards(store, session, now, 200)]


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
