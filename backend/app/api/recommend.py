"""Recommendations, the Today plan, and editing settings.

The routes gather data from the KB and the database, then hand it to the pure functions in
app/services/recommender.py and app/services/today.py. The server does all the scoring, so the
browser can't send its own "scores" (avoiding trust in client data).
"""

from datetime import UTC, datetime
from typing import Annotated, Any

from fastapi import APIRouter, Query, Request
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Activity, Mastery, Setting
from app.db.session import transaction
from app.kb.store import KBStore
from app.services import hooks
from app.services.recommender import (
    DEFAULT_WEIGHTS,
    FACTORS,
    ActivityLite,
    Inputs,
    almost_unlocked,
    effective_weights,
    score_all,
)
from app.services.today import plan_today

router = APIRouter(prefix="/api", tags=["recommendations"])


def _store(request: Request) -> KBStore:
    return request.app.state.kb


def _settings(session: Session) -> dict[str, Any]:
    return {s.key: s.value for s in session.scalars(select(Setting))}


def load_inputs(store: KBStore, session: Session, now: datetime | None = None) -> Inputs:
    now = now or datetime.now(UTC).replace(tzinfo=None)
    settings = _settings(session)
    acts = session.scalars(select(Activity).where(Activity.kind != "placement"))
    return Inputs(
        topics=store.topics,
        graph=store.graph,
        domains={d.id: d for d in store.kb.domains},
        careers=store.kb.careers,
        bridges=store.kb.bridges,
        tier_multiplier={t.tier: t.multiplier for t in store.kb.barrier_tiers},
        mastery={m.topic_id: m.state for m in session.scalars(select(Mastery))},
        activity=[
            ActivityLite(a.topic_id, a.kind, a.created_at, a.minutes, a.rating) for a in acts
        ],
        field_interest=settings.get("field_interest", {}),
        career_priority=settings.get("career_priority", {}),
        weights=settings.get("weights", {}),
        today=now.date(),
        now=now,
    )


# ---------- recommendations ----------


class FactorOut(BaseModel):
    value: float
    weight: float
    contribution: float


class RecommendationOut(BaseModel):
    topic_id: str
    title: str
    field: str
    state: str
    score: float
    why: str
    has_lesson: bool
    factors: dict[str, FactorOut]


class AlmostOut(BaseModel):
    topic_id: str
    title: str
    field: str
    missing_id: str
    missing_title: str


class RecommendationsOut(BaseModel):
    weights: dict[str, float]
    items: list[RecommendationOut]
    almost: list[AlmostOut]


@router.get("/recommendations")
def recommendations(
    request: Request, limit: Annotated[int, Query(ge=1, le=100)] = 20
) -> RecommendationsOut:
    store = _store(request)
    with request.app.state.db() as session:
        inp = load_inputs(store, session)
    weights = effective_weights(inp.weights)
    recs = score_all(inp)[:limit]
    return RecommendationsOut(
        weights=weights,
        items=[
            RecommendationOut(
                topic_id=r.topic_id,
                title=r.title,
                field=r.field,
                state=r.state,
                score=r.score,
                why=r.why,
                has_lesson=r.topic_id in store.topic_lessons,
                factors={
                    f: FactorOut(
                        value=r.factors[f], weight=weights[f], contribution=r.contributions[f]
                    )
                    for f in FACTORS
                },
            )
            for r in recs
        ],
        almost=[
            AlmostOut(
                topic_id=t,
                title=store.topics[t].title,
                field=store.topics[t].field,
                missing_id=m,
                missing_title=store.topics[m].title,
            )
            for t, m in almost_unlocked(inp)[:limit]
        ],
    )


# ---------- today ----------


class TodayItemOut(BaseModel):
    kind: str
    minutes: int
    topic_id: str | None
    title: str
    why: str
    has_lesson: bool = False
    ref: str | int | None


class TodayOut(BaseModel):
    minutes: int
    planned: int
    items: list[TodayItemOut]


@router.get("/today")
def today(request: Request, minutes: Annotated[int, Query(ge=15, le=480)] = 30) -> TodayOut:
    store = _store(request)
    with request.app.state.db() as session:
        inp = load_inputs(store, session)
        reviews = hooks.due_reviews(store, session, inp.now)
        news = hooks.today_news(session, inp)
        phrases = hooks.due_phrases(session, inp.now)
        courses = hooks.today_courses(store, session)
    plan = plan_today(minutes, score_all(inp), reviews, news, phrases, courses)
    return TodayOut(
        minutes=plan.minutes,
        planned=plan.planned,
        items=[
            TodayItemOut(**vars(i), has_lesson=i.topic_id in store.topic_lessons)
            for i in plan.items
        ],
    )


# ---------- settings ----------


class WeightsIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    career_pull: Annotated[float, Field(ge=0, le=1)] | None = None
    value_per_effort: Annotated[float, Field(ge=0, le=1)] | None = None
    bridge_bonus: Annotated[float, Field(ge=0, le=1)] | None = None
    interest: Annotated[float, Field(ge=0, le=1)] | None = None
    leverage: Annotated[float, Field(ge=0, le=1)] | None = None
    balance: Annotated[float, Field(ge=0, le=1)] | None = None
    freshness: Annotated[float, Field(ge=0, le=1)] | None = None


class SettingsUpdate(BaseModel):
    """Only these settings can be changed from the browser; everything else is read-only."""

    model_config = ConfigDict(extra="forbid")

    weights: WeightsIn | None = None
    reset_weights: bool = False
    weekly_hours: Annotated[float, Field(gt=0, le=80)] | None = None
    session_minutes: Annotated[int, Field(ge=5, le=480)] | None = None
    disabled_feeds: (
        Annotated[list[Annotated[str, Field(max_length=40)]], Field(max_length=50)] | None
    ) = None


@router.put("/settings")
def update_settings(request: Request, body: SettingsUpdate) -> dict[str, Any]:
    with transaction(request.app.state.db) as session:
        if body.reset_weights:
            session.merge(Setting(key="weights", value=dict(DEFAULT_WEIGHTS)))
        elif body.weights is not None:
            current = session.get(Setting, "weights")
            merged = effective_weights(current.value if current else None)
            merged.update(body.weights.model_dump(exclude_none=True))
            session.merge(Setting(key="weights", value=merged))
        for key in ("weekly_hours", "session_minutes", "disabled_feeds"):
            value = getattr(body, key)
            if value is not None:
                if key == "disabled_feeds":
                    known = {n.id for n in _store(request).kb.news_sources}
                    value = sorted(set(value) & known)
                session.merge(Setting(key=key, value=value))
        session.flush()
        return _settings(session)
