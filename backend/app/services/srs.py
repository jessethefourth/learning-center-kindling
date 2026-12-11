"""Spaced repetition with FSRS (the Free Spaced Repetition Scheduler, `fsrs` package).

The idea: you forget on a curve, and every successful review flattens the curve. So review a card
just before you'd forget it: soon after the first miss, then days later, then weeks later.
FSRS keeps a small memory model per card (stability, difficulty) and picks the next due date
from how each review went: Again, Hard, Good or Easy.

This module is the only place that talks to the fsrs library, so swapping it later is one file.
"""

from datetime import UTC, datetime
from typing import Literal

from fsrs import Card, Rating, Scheduler

Grade = Literal["again", "hard", "good", "easy"]
_RATINGS: dict[str, Rating] = {
    "again": Rating.Again,
    "hard": Rating.Hard,
    "good": Rating.Good,
    "easy": Rating.Easy,
}

_scheduler = Scheduler()


def _aware(dt: datetime) -> datetime:
    return dt.replace(tzinfo=UTC) if dt.tzinfo is None else dt


def _naive(dt: datetime) -> datetime:
    return dt.astimezone(UTC).replace(tzinfo=None)


def new_card_state(now: datetime) -> tuple[dict, datetime]:
    """A fresh card, due right away."""
    card = Card(due=_aware(now))
    return card.to_dict(), _naive(card.due)


def review(state: dict, grade: Grade, now: datetime) -> tuple[dict, datetime]:
    """Record one review and return the card's new state and when it's due next."""
    card = Card.from_dict(state)
    card, _log = _scheduler.review_card(card, _RATINGS[grade], review_datetime=_aware(now))
    return card.to_dict(), _naive(card.due)
