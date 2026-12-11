"""News routes. Feeds are fetched by the backend only; the browser never contacts feed sites."""

import threading
from datetime import UTC, datetime, timedelta
from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, Query, Request
from pydantic import BaseModel, ConfigDict
from sqlalchemy import select

from app.db.models import NewsItem, NewsTag, Setting
from app.kb.store import KBStore
from app.services.news import utc_now
from app.services.news_refresh import enabled_sources, refresh_all

router = APIRouter(prefix="/api", tags=["news"])

MIN_REFRESH_GAP = timedelta(minutes=5)  # "on demand", but not a way to hammer feed sites
_refresh_lock = threading.Lock()  # one refresh at a time (button + hourly timer)


def _store(request: Request) -> KBStore:
    return request.app.state.kb


class NewsOut(BaseModel):
    id: int
    source_id: str
    source_title: str
    url: str
    title: str
    summary: str
    lang: str
    published_at: datetime | None
    topics: list[str]


@router.get("/news")
def list_news(
    request: Request,
    field: Annotated[str | None, Query(pattern=r"^[a-z]{2,10}$")] = None,
    lang: Literal["en", "es"] | None = None,
    topic: Annotated[str | None, Query(pattern=r"^[a-z]{2,10}\.[a-z0-9_]{1,60}$")] = None,
    limit: Annotated[int, Query(ge=1, le=200)] = 50,
) -> list[NewsOut]:
    store = _store(request)
    titles = {n.id: n.title for n in store.kb.news_sources}
    with request.app.state.db() as session:
        q = select(NewsItem).order_by(NewsItem.published_at.desc().nulls_last(), NewsItem.id.desc())
        if lang:
            q = q.where(NewsItem.lang == lang)
        if topic:
            q = q.where(NewsItem.id.in_(select(NewsTag.news_id).where(NewsTag.topic_id == topic)))
        if field:
            q = q.where(
                NewsItem.id.in_(select(NewsTag.news_id).where(NewsTag.topic_id.like(f"{field}.%")))
            )
        items = list(session.scalars(q.limit(limit)))
        tags: dict[int, list[str]] = {}
        for t in session.scalars(select(NewsTag).where(NewsTag.news_id.in_([i.id for i in items]))):
            tags.setdefault(t.news_id, []).append(t.topic_id)
    return [
        NewsOut(
            id=i.id,
            source_id=i.source_id,
            source_title=titles.get(i.source_id, i.source_id),
            url=i.url,
            title=i.title,
            summary=i.summary_text,
            lang=i.lang,
            published_at=i.published_at.replace(tzinfo=UTC) if i.published_at else None,
            topics=sorted(tags.get(i.id, [])),
        )
        for i in items
    ]


class SourceOut(BaseModel):
    id: str
    title: str
    lang: str
    fields: list[str]
    verified: bool
    enabled: bool


class SourcesOut(BaseModel):
    last_refresh: datetime | None
    sources: list[SourceOut]


@router.get("/news/sources")
def news_sources(request: Request) -> SourcesOut:
    store = _store(request)
    with request.app.state.db() as session:
        enabled = {s.id for s in enabled_sources(store, session)}
        row = session.get(Setting, "news_last_refresh")
    return SourcesOut(
        last_refresh=datetime.fromisoformat(row.value).replace(tzinfo=UTC) if row else None,
        sources=[
            SourceOut(
                id=n.id,
                title=n.title,
                lang=n.lang,
                fields=list(n.fields),
                verified=n.verified,
                enabled=n.id in enabled,
            )
            for n in store.kb.news_sources
        ],
    )


class RefreshIn(BaseModel):
    model_config = ConfigDict(extra="forbid")


class RefreshOut(BaseModel):
    added: int
    purged: int
    errors: dict[str, str]


def run_refresh(app) -> RefreshOut | None:  # noqa: ANN001
    """Refresh unless one is already running. Returns None if it was busy."""
    if not _refresh_lock.acquire(blocking=False):
        return None
    try:
        r = refresh_all(app.state.kb, app.state.db, app.state.fetcher)
        return RefreshOut(added=r.added, purged=r.purged, errors=r.errors)
    finally:
        _refresh_lock.release()


@router.post("/news/refresh")
def refresh(request: Request, body: RefreshIn) -> RefreshOut:
    with request.app.state.db() as session:
        row = session.get(Setting, "news_last_refresh")
    if row and utc_now() - datetime.fromisoformat(row.value) < MIN_REFRESH_GAP:
        raise HTTPException(status_code=429, detail="Refreshed less than 5 minutes ago")
    result = run_refresh(request.app)
    if result is None:
        raise HTTPException(status_code=409, detail="A refresh is already running")
    return result
