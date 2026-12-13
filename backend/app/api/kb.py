"""Read-only knowledge-base endpoints: /api/domains, /api/topics, /api/bridges, /api/careers,
/api/certifications.

These only answer GET requests and never change anything, so there's nothing for a malicious
page to trigger here. Topic ids in the URL are checked against a strict pattern before use.
"""

from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Request
from pydantic import BaseModel, ConfigDict

from app.kb.graph import downstream
from app.kb.models import Bridge, Career, Certification, Domain, Topic
from app.kb.store import KBStore

router = APIRouter(prefix="/api", tags=["knowledge base"])

TopicIdParam = Annotated[
    str, Path(pattern=r"^[a-z]{2,10}\.[a-z0-9_]{1,60}$", max_length=72, description="Topic id")
]


def _store(request: Request) -> KBStore:
    return request.app.state.kb


class TopicSummary(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str
    title: str
    field: str
    difficulty: int
    est_hours: float
    prereqs: list[str]
    is_bridge: bool  # appears in at least one bridge


class TopicRef(BaseModel):
    id: str
    title: str
    field: str


class Ref(BaseModel):
    id: str
    title: str


class CertRef(BaseModel):
    id: str
    title: str
    short_title: str  # the label shown first on a topic, e.g. "Network+"
    has_objectives: bool  # true when /api/certs/{id}/objectives has an outline to show


class TopicDetail(BaseModel):
    topic: Topic
    prereqs: list[TopicRef]
    unlocks: list[TopicRef]
    unlocks_total: int  # directly or indirectly
    bridges: list[Bridge]
    careers: list[Ref]
    certifications: list[CertRef]


def _ref(store: KBStore, topic_id: str) -> TopicRef:
    t = store.topics[topic_id]
    return TopicRef(id=t.id, title=t.title, field=t.field)


@router.get("/domains")
def list_domains(request: Request) -> list[Domain]:
    return _store(request).kb.domains


@router.get("/topics")
def list_topics(request: Request) -> list[TopicSummary]:
    store = _store(request)
    return [
        TopicSummary(
            id=t.id,
            title=t.title,
            field=t.field,
            difficulty=t.difficulty,
            est_hours=t.est_hours,
            prereqs=list(t.prereqs),
            is_bridge=bool(store.bridges_by_topic[t.id]),
        )
        for t in store.kb.topics
        if not t.retired
    ]


@router.get("/topics/{topic_id}")
def get_topic(request: Request, topic_id: TopicIdParam) -> TopicDetail:
    store = _store(request)
    topic = store.topics.get(topic_id)
    if topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")
    return TopicDetail(
        topic=topic,
        prereqs=[_ref(store, p) for p in topic.prereqs],
        unlocks=[_ref(store, u) for u in store.graph.unlocks[topic_id]],
        unlocks_total=len(downstream(store.graph, topic_id)),
        bridges=store.bridges_by_topic[topic_id],
        careers=[Ref(id=c.id, title=c.title) for c in store.careers_by_topic[topic_id]],
        certifications=[
            CertRef(
                id=c.id,
                title=c.title,
                short_title=c.short_title or c.title,
                has_objectives=bool(c.objectives),
            )
            for c in store.certs_by_topic[topic_id]
        ],
    )


@router.get("/bridges")
def list_bridges(request: Request) -> list[Bridge]:
    return _store(request).kb.bridges


@router.get("/careers")
def list_careers(request: Request) -> list[Career]:
    return _store(request).kb.careers


@router.get("/certifications")
def list_certifications(request: Request) -> list[Certification]:
    return _store(request).kb.certifications
