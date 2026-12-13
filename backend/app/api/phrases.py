"""Your own phrase cards: you type a cue (front) and an answer (back), and FSRS schedules reviews.

This is the first place Kindling stores free text you type, so it's handled carefully:
- Shape: trimmed, 1-200 characters (note up to 500, source up to 60), and no control characters
  (invisible characters such as NUL or escape codes have no place in a phrase).
- Display: the browser shows it as plain text only, never as HTML, so a phrase like
  "<script>" is just those eight characters on screen.
- Storage: SQLAlchemy sends values separately from the SQL, and the table repeats the length rules.
"""

from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query, Request, status
from pydantic import AfterValidator, BaseModel, ConfigDict, StringConstraints
from sqlalchemy import func, or_, select

from app.db.models import PHRASE_NOTE_MAX, PHRASE_SOURCE_MAX, PHRASE_TEXT_MAX, PhraseCard
from app.db.session import transaction
from app.services import srs

router = APIRouter(prefix="/api", tags=["phrases"])

PhraseId = Annotated[int, Path(ge=1, le=2**62)]


def _no_control_chars(v: str) -> str:
    if any(ord(ch) < 32 or 0x7F <= ord(ch) < 0xA0 for ch in v):
        raise ValueError("must not contain control characters (such as tabs or line breaks)")
    return v


def _text(max_len: int, min_len: int = 1) -> object:
    return Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=min_len, max_length=max_len),
        AfterValidator(_no_control_chars),
    ]


Front = _text(PHRASE_TEXT_MAX)
Note = _text(PHRASE_NOTE_MAX)
Source = _text(PHRASE_SOURCE_MAX)


class PhraseIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    front: Front  # type: ignore[valid-type]
    back: Front  # type: ignore[valid-type]
    note: Note | None = None  # type: ignore[valid-type]
    source: Source | None = None  # type: ignore[valid-type]


class PhraseOut(BaseModel):
    id: int
    front: str
    back: str
    note: str | None
    source: str | None
    due_at: datetime
    created_at: datetime


class PhraseList(BaseModel):
    total: int
    due: int
    items: list[PhraseOut]


class GradeIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    grade: srs.Grade


def _now() -> datetime:
    return datetime.now(UTC)


def _out(p: PhraseCard) -> PhraseOut:
    return PhraseOut(
        id=p.id,
        front=p.front,
        back=p.back,
        note=p.note,
        source=p.source,
        due_at=p.due_at.replace(tzinfo=UTC),
        created_at=p.created_at.replace(tzinfo=UTC),
    )


def _blank_to_none(v: str | None) -> str | None:
    return v or None


@router.get("/phrases")
def list_phrases(
    request: Request,
    q: Annotated[str | None, Query(max_length=100)] = None,
    limit: Annotated[int, Query(ge=1, le=200)] = 50,
    offset: Annotated[int, Query(ge=0, le=100_000)] = 0,
) -> PhraseList:
    """Newest first. `q` searches the front, back and note (plain substring, not a pattern)."""
    stmt = select(PhraseCard)
    if q and q.strip():
        # Escape LIKE's own wildcards so "50%" means the text "50%", not "50 then anything".
        term = q.strip().replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        like = f"%{term}%"
        stmt = stmt.where(
            or_(
                PhraseCard.front.ilike(like, escape="\\"),
                PhraseCard.back.ilike(like, escape="\\"),
                PhraseCard.note.ilike(like, escape="\\"),
            )
        )
    now = _now().replace(tzinfo=None)
    with request.app.state.db() as session:
        total = session.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        due = session.scalar(select(func.count(PhraseCard.id)).where(PhraseCard.due_at <= now)) or 0
        rows = session.scalars(
            stmt.order_by(PhraseCard.created_at.desc(), PhraseCard.id.desc())
            .limit(limit)
            .offset(offset)
        )
        return PhraseList(total=total, due=due, items=[_out(p) for p in rows])


@router.get("/phrases/due")
def due_phrases(
    request: Request, limit: Annotated[int, Query(ge=1, le=200)] = 50
) -> list[PhraseOut]:
    now = _now().replace(tzinfo=None)
    with request.app.state.db() as session:
        rows = session.scalars(
            select(PhraseCard)
            .where(PhraseCard.due_at <= now)
            .order_by(PhraseCard.due_at, PhraseCard.id)
            .limit(limit)
        )
        return [_out(p) for p in rows]


@router.post("/phrases", status_code=status.HTTP_201_CREATED)
def add_phrase(request: Request, body: PhraseIn) -> PhraseOut:
    """Add a card, due right away. The same front and back twice is refused (409)."""
    state, due = srs.new_card_state(_now())
    with transaction(request.app.state.db) as session:
        clash = session.scalar(
            select(PhraseCard.id).where(
                PhraseCard.front == body.front, PhraseCard.back == body.back
            )
        )
        if clash is not None:
            raise HTTPException(status_code=409, detail="You already have this phrase")
        card = PhraseCard(
            front=body.front,
            back=body.back,
            note=_blank_to_none(body.note),
            source=_blank_to_none(body.source),
            fsrs_state=state,
            due_at=due,
        )
        session.add(card)
        session.flush()
        return _out(card)


@router.put("/phrases/{phrase_id}")
def edit_phrase(request: Request, phrase_id: PhraseId, body: PhraseIn) -> PhraseOut:
    """Change the text. The review schedule is kept."""
    with transaction(request.app.state.db) as session:
        card = session.get(PhraseCard, phrase_id)
        if card is None:
            raise HTTPException(status_code=404, detail="Phrase not found")
        card.front, card.back = body.front, body.back
        card.note, card.source = _blank_to_none(body.note), _blank_to_none(body.source)
        session.flush()
        return _out(card)


@router.delete("/phrases/{phrase_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_phrase(request: Request, phrase_id: PhraseId) -> None:
    with transaction(request.app.state.db) as session:
        card = session.get(PhraseCard, phrase_id)
        if card is None:
            raise HTTPException(status_code=404, detail="Phrase not found")
        session.delete(card)


@router.post("/phrases/{phrase_id}/grade")
def grade_phrase(request: Request, phrase_id: PhraseId, body: GradeIn) -> PhraseOut:
    with transaction(request.app.state.db) as session:
        card = session.get(PhraseCard, phrase_id)
        if card is None:
            raise HTTPException(status_code=404, detail="Phrase not found")
        card.fsrs_state, card.due_at = srs.review(card.fsrs_state, body.grade, _now())
        session.flush()
        return _out(card)
