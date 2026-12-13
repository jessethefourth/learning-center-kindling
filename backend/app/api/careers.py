"""Career readiness, certification roadmaps and the IT + electrical overlap view."""

from datetime import date
from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Request
from pydantic import BaseModel
from sqlalchemy import select

from app.db.models import Mastery, Setting
from app.kb.models import Certification
from app.kb.store import KBStore
from app.services.careers import (
    career_is_verified,
    cert_is_verified,
    cert_readiness,
    is_it_electrical_overlap,
    readiness,
)
from app.services.objectives import cert_label, coverage

router = APIRouter(prefix="/api", tags=["careers"])

CertIdParam = Annotated[
    str, Path(pattern=r"^cert\.[a-z0-9_]{1,60}$", max_length=65, description="Certification id")
]


class ExamOut(BaseModel):
    code: str
    version: str
    launched: date
    retires_english: date | None


class CertOut(BaseModel):
    id: str
    title: str
    issuer: str
    owner_status: str | None
    verified: bool
    has_objectives: bool = False  # an exam outline exists at /api/certs/{id}/objectives
    # Facts below are filled only when verified (they always come with verified_on and sources).
    status: str | None = None
    exams: list[ExamOut] = []
    domains: list[str] = []
    notes: str | None = None
    verified_on: date | None = None
    sources: list[str] = []


def cert_out(c: Certification) -> CertOut:
    base = CertOut(
        id=c.id,
        title=c.title,
        issuer=c.issuer,
        owner_status=c.owner_status,
        verified=False,
        has_objectives=bool(c.objectives),
    )
    if not cert_is_verified(c):
        return base
    exams = [c.current_exam] if c.current_exam else list(c.current_exams)
    return base.model_copy(
        update={
            "verified": True,
            "status": c.status,
            "exams": [ExamOut(**e.model_dump()) for e in exams],
            "domains": list(c.domains),
            "notes": c.notes,
            "verified_on": c.verified_on,
            "sources": list(c.sources),
        }
    )


class NextTopic(BaseModel):
    id: str
    title: str
    state: str
    ready: bool


class StageOut(BaseModel):
    title: str
    certs: list[CertOut]


class CareerOut(BaseModel):
    id: str
    title: str
    fields: list[str]
    overlap: bool
    priority: float  # 0-1, from your placement interview
    barrier_tier: int
    barrier_name: str
    usefulness: dict[str, int]
    readiness_percent: float
    hours_done: float
    hours_total: float
    topics_done: int
    topics_total: int
    next_topics: list[NextTopic]
    stages: list[StageOut]
    certs: list[CertOut]
    licensing: str | None
    verified: bool
    verified_on: date | None
    sources: list[str]


@router.get("/careers/progress")
def careers_progress(request: Request) -> list[CareerOut]:
    store: KBStore = request.app.state.kb
    with request.app.state.db() as session:
        mastery = {m.topic_id: m.state for m in session.scalars(select(Mastery))}
        row = session.get(Setting, "career_priority")
    priority = row.value if row else {}
    certs = {c.id: c for c in store.kb.certifications}
    tiers = {t.tier: t.name for t in store.kb.barrier_tiers}
    out = []
    for c in store.kb.careers:
        r = readiness(c, store.topics, store.graph, mastery)
        verified = career_is_verified(c)
        out.append(
            CareerOut(
                id=c.id,
                title=c.title,
                fields=list(c.fields),
                overlap=is_it_electrical_overlap(c),
                priority=float(priority.get(c.id, 0)),
                barrier_tier=c.barrier_tier,
                barrier_name=tiers.get(c.barrier_tier, str(c.barrier_tier)),
                usefulness={"civic": c.utility.civic, "demand": c.utility.demand},
                readiness_percent=r.percent,
                hours_done=r.hours_done,
                hours_total=r.hours_total,
                topics_done=r.topics_done,
                topics_total=r.topics_total,
                next_topics=[
                    NextTopic(
                        id=t, title=store.topics[t].title, state=mastery.get(t, "unknown"), ready=ok
                    )
                    for t, ok in r.next_topics
                ],
                stages=[
                    StageOut(
                        title=s.title, certs=[cert_out(certs[x]) for x in s.certs if x in certs]
                    )
                    for s in c.stages
                ],
                certs=[cert_out(certs[x]) for x in c.certs if x in certs],
                licensing=c.licensing,
                verified=verified,
                verified_on=c.verified_on if verified else None,
                sources=list(c.sources) if verified else [],
            )
        )
    out.sort(key=lambda x: (-x.priority, x.title))
    return out


class CertReadinessOut(BaseModel):
    id: str
    title: str
    owner_status: str
    verified: bool
    topics_done: int
    topics_total: int
    has_objectives: bool = False


@router.get("/certs/readiness")
def certs_readiness(request: Request) -> list[CertReadinessOut]:
    """The Today screen's readiness bars: one per cert you're studying or planning."""
    store: KBStore = request.app.state.kb
    with request.app.state.db() as session:
        mastery = {m.topic_id: m.state for m in session.scalars(select(Mastery))}
    return [
        CertReadinessOut(
            id=r.cert.id,
            title=r.cert.title,
            owner_status=r.cert.owner_status or "planned",
            verified=cert_is_verified(r.cert),
            topics_done=r.topics_done,
            topics_total=r.topics_total,
            has_objectives=bool(r.cert.objectives),
        )
        for r in cert_readiness(store.kb.certifications, store.topics, mastery)
    ]


class ObjectivePartOut(BaseModel):
    topic_id: str
    topic_title: str
    part: int | None
    title: str


class ObjectiveOut(BaseModel):
    id: str  # "1.4"
    title: str
    parts: list[ObjectivePartOut]
    quiz_questions: int
    done: bool


class ExamDomainOut(BaseModel):
    id: str  # "1.0"
    title: str
    weight: int  # percent of the exam
    objectives: list[ObjectiveOut]


class CertObjectivesOut(BaseModel):
    id: str
    title: str
    short_title: str
    owner_status: str | None
    exam_code: str | None
    domains: list[ExamDomainOut]
    objectives_total: int
    objectives_done: int


@router.get("/certs/{cert_id}/objectives")
def cert_objectives(request: Request, cert_id: CertIdParam) -> CertObjectivesOut:
    """The official exam outline, with the lesson parts that teach each objective."""
    store: KBStore = request.app.state.kb
    cert = next((c for c in store.kb.certifications if c.id == cert_id), None)
    if cert is None or not cert.objectives:
        raise HTTPException(status_code=404, detail="No exam outline for this certification")
    with request.app.state.db() as session:
        mastery = {m.topic_id: m.state for m in session.scalars(select(Mastery))}
    domains = coverage(store, cert, mastery)
    objectives = [o for d in domains for o in d.objectives]
    return CertObjectivesOut(
        id=cert.id,
        title=cert.title,
        short_title=cert_label(cert),
        owner_status=cert.owner_status,
        exam_code=cert.current_exam.code if cert.current_exam else None,
        domains=[
            ExamDomainOut(
                id=d.id,
                title=d.title,
                weight=d.weight,
                objectives=[
                    ObjectiveOut(
                        id=o.id,
                        title=o.title,
                        parts=[ObjectivePartOut(**vars(p)) for p in o.parts],
                        quiz_questions=o.quiz_questions,
                        done=o.done,
                    )
                    for o in d.objectives
                ],
            )
            for d in domains
        ],
        objectives_total=len(objectives),
        objectives_done=sum(o.done for o in objectives),
    )
