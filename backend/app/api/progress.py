"""Progress endpoints: the owner's mastery states, activity log, settings and placement import.

These are the first routes that change data. Protection, layer by layer:
- WriteProtectionMiddleware (app/security.py) refuses writes from other websites (CSRF).
- Every request body is a strict Pydantic model: unknown fields are refused, text is length-capped,
  numbers are range-checked.
- Topic ids must match the id pattern AND exist in the knowledge base.
- Database access goes through SQLAlchemy, so values are always sent as parameters (no SQL
  injection), and the tables' CHECK constraints refuse impossible values as a last line.
"""

from datetime import UTC, date, datetime
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Request, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from app.api.kb import TopicIdParam
from app.db.models import Activity, Mastery, Setting, utcnow
from app.db.session import transaction
from app.kb.models import TopicId
from app.kb.store import KBStore
from app.services.placement import STARTING_CONFIDENCE, import_placement, imported_on

router = APIRouter(prefix="/api", tags=["progress"])

RECENT_ACTIVITY = 20
# `tested_out` is earned through placement or (from Phase 4) a topic quiz, never just picked.
ManualState = Literal["unknown", "learning", "practiced", "mastered"]


class StrictIn(BaseModel):
    """Base for request bodies: unknown fields are an error, not silently ignored."""

    model_config = ConfigDict(extra="forbid")


def _db(request: Request) -> sessionmaker[Session]:
    return request.app.state.db


def _store(request: Request) -> KBStore:
    return request.app.state.kb


def _require_topic(request: Request, topic_id: str) -> None:
    topic = _store(request).topics.get(topic_id)
    if topic is None or topic.retired:
        raise HTTPException(status_code=404, detail="Topic not found")


# ---------- response shapes ----------


class MasteryOut(BaseModel):
    state: str
    confidence: float
    source: str | None  # None = no record yet (unknown)
    updated_at: datetime | None


class ActivityOut(BaseModel):
    id: int
    topic_id: str
    kind: str
    minutes: int | None
    rating: int | None
    note: str | None
    created_at: datetime


class TopicProgress(BaseModel):
    topic_id: str
    mastery: MasteryOut
    activity: list[ActivityOut]


def _utc(dt: datetime) -> datetime:
    """The database stores UTC without a zone; label it so browsers don't read it as local time."""
    return dt.replace(tzinfo=UTC)


UNKNOWN = MasteryOut(state="unknown", confidence=0.0, source=None, updated_at=None)


def _mastery_out(row: Mastery | None) -> MasteryOut:
    if row is None:
        return UNKNOWN
    return MasteryOut(
        state=row.state,
        confidence=row.confidence,
        source=row.source,
        updated_at=_utc(row.updated_at),
    )


def _activity_out(a: Activity) -> ActivityOut:
    return ActivityOut(
        id=a.id,
        topic_id=a.topic_id,
        kind=a.kind,
        minutes=a.minutes,
        rating=a.rating,
        note=a.note,
        created_at=_utc(a.created_at),
    )


def _topic_progress(session: Session, topic_id: str) -> TopicProgress:
    recent = session.scalars(
        select(Activity)
        .where(Activity.topic_id == topic_id)
        .order_by(Activity.created_at.desc(), Activity.id.desc())
        .limit(RECENT_ACTIVITY)
    )
    return TopicProgress(
        topic_id=topic_id,
        mastery=_mastery_out(session.get(Mastery, topic_id)),
        activity=[_activity_out(a) for a in recent],
    )


# ---------- mastery ----------


@router.get("/progress")
def list_progress(request: Request) -> dict[str, MasteryOut]:
    """Every topic that has a state. Topics missing from the answer are `unknown`."""
    with _db(request)() as session:
        return {m.topic_id: _mastery_out(m) for m in session.scalars(select(Mastery))}


@router.get("/progress/{topic_id}")
def get_progress(request: Request, topic_id: TopicIdParam) -> TopicProgress:
    _require_topic(request, topic_id)
    with _db(request)() as session:
        return _topic_progress(session, topic_id)


class ProgressUpdate(StrictIn):
    state: ManualState


@router.put("/progress/{topic_id}")
def set_progress(request: Request, topic_id: TopicIdParam, body: ProgressUpdate) -> TopicProgress:
    """Set a topic's state by hand. It's marked `manual`, so a placement re-import keeps it."""
    _require_topic(request, topic_id)
    with transaction(_db(request)) as session:
        row = session.get(Mastery, topic_id)
        if row is None:
            row = Mastery(topic_id=topic_id)
            session.add(row)
        row.state = body.state
        row.confidence = STARTING_CONFIDENCE[body.state]
        row.source = "manual"
        row.updated_at = utcnow()
        session.add(Activity(topic_id=topic_id, kind="manual", note=f"set to {body.state}"))
        session.flush()
        return _topic_progress(session, topic_id)


# ---------- activity log ----------


class ActivityIn(StrictIn):
    topic_id: TopicId
    minutes: Annotated[int, Field(ge=1, le=600)]
    rating: Annotated[int, Field(ge=1, le=5)] | None = None  # how it went, 1 (rough) to 5 (great)
    note: Annotated[str, Field(min_length=1, max_length=500)] | None = None


@router.post("/activity", status_code=status.HTTP_201_CREATED)
def log_activity(request: Request, body: ActivityIn) -> ActivityOut:
    """Log a study session on a topic."""
    _require_topic(request, body.topic_id)
    with transaction(_db(request)) as session:
        a = Activity(
            topic_id=body.topic_id,
            kind="session",
            minutes=body.minutes,
            rating=body.rating,
            note=body.note,
        )
        session.add(a)
        session.flush()  # assigns the id
        return _activity_out(a)


# ---------- settings ----------


@router.get("/settings")
def get_settings(request: Request) -> dict[str, Any]:
    """Read-only for now; the recommender's weight sliders (Phase 3) will edit these."""
    with _db(request)() as session:
        return {s.key: s.value for s in session.scalars(select(Setting))}


# ---------- placement ----------


class PlacementStatus(BaseModel):
    imported_on: date | None  # which assessment the database was set up from
    results_assessed_on: date | None  # the date of kb/placement_results.yaml right now
    newer_available: bool


@router.get("/placement/status")
def placement_status(request: Request) -> PlacementStatus:
    results = _store(request).kb.placement_results
    with _db(request)() as session:
        done = imported_on(session)
    file_date = results.assessed_on if results else None
    return PlacementStatus(
        imported_on=done,
        results_assessed_on=file_date,
        newer_available=file_date is not None and (done is None or file_date > done),
    )


class ImportRequest(StrictIn):
    confirm: Literal[True]  # an explicit "yes", so nothing re-imports by accident


class ImportResult(BaseModel):
    imported_topics: int
    assessed_on: date


@router.post("/placement/import")
def reimport_placement(request: Request, body: ImportRequest) -> ImportResult:
    """Re-import kb/placement_results.yaml (after a retake). Topics set by hand are kept."""
    kb = _store(request).kb
    if kb.placement_results is None:
        raise HTTPException(status_code=404, detail="No placement results file to import")
    with transaction(_db(request)) as session:
        count = import_placement(
            session, kb.topics, kb.profile, kb.placement_results, kb.placement_overrides
        )
    return ImportResult(imported_topics=count, assessed_on=kb.placement_results.assessed_on)
