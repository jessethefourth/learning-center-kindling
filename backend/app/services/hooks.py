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

if TYPE_CHECKING:
    from app.services.recommender import Inputs


def due_reviews(store: KBStore, session: Session, now: datetime) -> list[tuple[int, str, str]]:
    """(card id, topic id, prompt) for review cards due by `now`, oldest first."""
    return [(card.id, card.topic_id, q.prompt) for card, q in due_cards(store, session, now, 200)]


def today_news(session: Session, inp: "Inputs", limit: int = 5) -> list[tuple[int, str]]:
    """(news id, title) for this week's stories tagged to topics you're learning or have learned.

    Spanish-language stories are included when you're actively studying Spanish.
    """
    active = {
        t
        for t, s in inp.mastery.items()
        if s in ("learning", "practiced", "mastered", "tested_out")
    }
    week = inp.now - timedelta(days=7)
    spanish = any(t.startswith("es.") and s == "learning" for t, s in inp.mastery.items()) or any(
        a.topic_id.startswith("es.") and a.created_at >= week for a in inp.activity
    )
    tagged = select(NewsTag.news_id).where(NewsTag.topic_id.in_(sorted(active)))
    wanted = NewsItem.id.in_(tagged)
    if spanish:
        wanted = or_(wanted, NewsItem.lang == "es")
    rows = session.scalars(
        select(NewsItem)
        .where(wanted, or_(NewsItem.published_at >= week, NewsItem.published_at.is_(None)))
        .order_by(NewsItem.published_at.desc().nulls_last(), NewsItem.id.desc())
        .limit(limit)
    )
    return [(n.id, n.title) for n in rows]
