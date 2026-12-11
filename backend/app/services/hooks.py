"""Where the Today screen gets its reviews and news.

Phase 3 builds the Today screen before reviews (Phase 4) and news (Phase 5) exist. These
functions are the plug points: they return nothing for now, and later phases fill them in.
"""

from datetime import datetime

from sqlalchemy.orm import Session


def due_reviews(session: Session, now: datetime) -> list[tuple[int, str, str]]:
    """(card id, topic id, prompt) for review cards due by `now`, oldest first."""
    return []


def today_news(session: Session, inp) -> list[tuple[int, str]]:  # noqa: ANN001
    """(news id, title) for recent stories tagged to topics you're learning or have mastered."""
    return []
