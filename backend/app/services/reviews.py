"""Finding review cards that are due."""

from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import ReviewCard
from app.kb.models import QuizQuestion
from app.kb.store import KBStore


def card_question(store: KBStore, card: ReviewCard) -> QuizQuestion | None:
    quiz = store.quizzes.get(card.topic_id)
    if quiz is None:
        return None
    return next((q for q in quiz.questions if q.id == card.question_id), None)


def due_cards(
    store: KBStore, session: Session, now: datetime, limit: int
) -> list[tuple[ReviewCard, QuizQuestion]]:
    """Due cards whose question still exists in the KB (a retired question just stops appearing)."""
    rows = session.scalars(
        select(ReviewCard)
        .where(ReviewCard.due_at <= now)
        .order_by(ReviewCard.due_at, ReviewCard.id)
    )
    out = []
    for card in rows:
        q = card_question(store, card)
        if q is not None:
            out.append((card, q))
            if len(out) >= limit:
                break
    return out
