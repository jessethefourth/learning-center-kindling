"""Where the Today screen gets its reviews and news.

Phase 3 built the Today screen before reviews (Phase 4) and news (Phase 5) existed. These functions
are the plug points it calls.
"""

from datetime import datetime

from sqlalchemy.orm import Session

from app.kb.store import KBStore
from app.services.reviews import due_cards


def due_reviews(store: KBStore, session: Session, now: datetime) -> list[tuple[int, str, str]]:
    """(card id, topic id, prompt) for review cards due by `now`, oldest first."""
    return [(card.id, card.topic_id, q.prompt) for card, q in due_cards(store, session, now, 200)]


def today_news(session: Session, inp) -> list[tuple[int, str]]:  # noqa: ANN001
    """(news id, title) for recent stories tagged to topics you're learning or have mastered."""
    return []
