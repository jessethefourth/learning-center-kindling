"""Data models for every knowledge-base file type (see kb/README.md).

A "model" is a strict description of what a record must look like: which fields exist, their types
and their allowed ranges. Pydantic checks each record against its model when the file is loaded.
`extra="forbid"` means an unexpected field (often a typo such as `prereq:` instead of `prereqs:`)
is an error instead of being silently ignored.
"""

from datetime import date
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

# ---------- Shared building blocks ----------

FieldId = Annotated[str, StringConstraints(pattern=r"^[a-z]{2,10}$")]
TopicId = Annotated[str, StringConstraints(pattern=r"^[a-z]{2,10}\.[a-z0-9_]{1,60}$")]
BridgeId = Annotated[str, StringConstraints(pattern=r"^bridge\.[a-z0-9_]{1,60}$")]
CareerId = Annotated[str, StringConstraints(pattern=r"^career\.[a-z0-9_]{1,60}$")]
CertId = Annotated[str, StringConstraints(pattern=r"^cert\.[a-z0-9_]{1,60}$")]
BuildLessonId = Annotated[str, StringConstraints(pattern=r"^build\.[a-z0-9_]{1,60}$")]
# A certification objective number, e.g. "1.4" (domain 1, objective 4).
ObjectiveNum = Annotated[str, StringConstraints(pattern=r"^[0-9]{1,2}\.[0-9]{1,2}$")]
# A reference to one objective of one cert: "cert.comptia_network_plus:1.4".
ObjectiveRef = Annotated[
    str, StringConstraints(pattern=r"^cert\.[a-z0-9_]{1,60}:[0-9]{1,2}\.[0-9]{1,2}$")
]
Url = Annotated[str, StringConstraints(pattern=r"^https://\S{4,500}$")]
ShortText = Annotated[str, StringConstraints(min_length=1, max_length=200)]
LongText = Annotated[str, StringConstraints(min_length=1, max_length=2000)]
Score0to5 = Annotated[int, Field(ge=0, le=5)]

MasteryState = Literal["unknown", "learning", "practiced", "mastered", "tested_out"]


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


# ---------- domains.yaml, barrier_tiers.yaml ----------


class Domain(Strict):
    id: FieldId
    title: ShortText
    color: ShortText


class BarrierTier(Strict):
    tier: Annotated[int, Field(ge=0, le=6)]
    name: ShortText
    examples: ShortText
    typical_time: ShortText
    multiplier: Annotated[float, Field(gt=0, le=20)]


# ---------- topics/*.yaml ----------


class TopicUtility(Strict):
    everyday: Score0to5
    civic: Score0to5
    demand: Score0to5


class Topic(Strict):
    id: TopicId
    title: ShortText
    field: FieldId
    summary: LongText
    prereqs: list[TopicId]
    difficulty: Annotated[int, Field(ge=1, le=5)]
    est_hours: Annotated[float, Field(gt=0, le=100)]
    utility: TopicUtility
    keywords: list[ShortText]
    baseline: Literal["aplus"] | None = None
    barrier_tier: Annotated[int, Field(ge=0, le=6)] = 0
    utility_note: LongText | None = None
    careers: list[CareerId] = []
    certs: list[CertId] = []
    retired: bool = False


# ---------- bridges.yaml ----------


class Bridge(Strict):
    id: BridgeId
    title: ShortText
    connects: Annotated[list[TopicId], Field(min_length=2)]
    why: LongText
    topic: TopicId | None = None


# ---------- careers.yaml ----------


class CareerUtility(Strict):
    civic: Score0to5
    demand: Score0to5


class CareerStage(Strict):
    title: ShortText
    certs: list[CertId] = []


class Career(Strict):
    id: CareerId
    title: ShortText
    fields: list[FieldId]
    barrier_tier: Annotated[int, Field(ge=0, le=6)]
    required_topics: list[TopicId]
    utility: CareerUtility
    stages: list[CareerStage] = []
    certs: list[CertId] = []
    overlap: bool = False
    licensing: LongText | None = None
    status: Literal["unverified", "verified"] | None = None
    sources: list[Url] = []
    verified_on: date | None = None


# ---------- certifications.yaml ----------


class Exam(Strict):
    code: ShortText
    version: ShortText
    launched: date
    retires_english: date | None = None


class CertObjective(Strict):
    id: ObjectiveNum  # "1.4"
    domain: ObjectiveNum  # "1.0"
    title: ShortText


class CertDomain(Strict):
    id: ObjectiveNum  # "1.0"
    title: ShortText
    weight: Annotated[int, Field(ge=0, le=100)]  # percent of the exam


class Certification(Strict):
    id: CertId
    title: ShortText
    short_title: Annotated[str, StringConstraints(min_length=1, max_length=24)] | None = None
    issuer: ShortText
    barrier_tier: Annotated[int, Field(ge=0, le=6)]
    status: Literal["active", "retired", "unverified"]
    owner_status: Literal["earned", "studying", "planned"] | None = None
    current_exam: Exam | None = None
    current_exams: list[Exam] = []
    domains: list[ShortText] = []
    # Official exam outline: weighted domains and numbered objectives (lessons and quiz
    # questions point at these with an ObjectiveRef).
    exam_domains: list[CertDomain] = []
    objectives: list[CertObjective] = []
    topics: list[TopicId] = []
    notes: LongText | None = None
    sources: list[Url] = []
    verified_on: date | None = None


# ---------- courses.yaml ----------

CourseId = Annotated[str, StringConstraints(pattern=r"^course\.[a-z0-9_]{1,60}$")]


class Course(Strict):
    """A book or audio course you study outside Kindling (e.g. Assimil). Kindling tracks only which
    numbered lessons you've done, never the course's own text or audio."""

    id: CourseId
    title: ShortText
    publisher: ShortText
    lessons: Annotated[int, Field(ge=1, le=500)]
    # Two-wave courses: the active (second) wave opens when passive lesson `active_wave_from` is
    # done and then trails the passive wave by `active_wave_from - 1` lessons.
    active_wave_from: Annotated[int, Field(ge=2, le=500)] | None = None
    minutes_per_lesson: Annotated[int, Field(ge=5, le=120)] = 20
    active_minutes: Annotated[int, Field(ge=5, le=120)] = 10
    main_topic: TopicId  # progress minutes are logged here
    topics: list[TopicId] = []
    notes: LongText | None = None
    status: Literal["active", "unverified"]
    sources: Annotated[list[Url], Field(min_length=1)]
    verified_on: date


# ---------- news_sources.yaml ----------


class NewsSource(Strict):
    id: Annotated[str, StringConstraints(pattern=r"^[a-z0-9_]{1,40}$")]
    title: ShortText
    lang: Literal["en", "es"]
    fields: list[FieldId]
    url: Url
    verified: bool


# ---------- profile.yaml ----------


class Credential(Strict):
    id: CertId
    status: Literal["earned", "studying", "planned"]


class CareerGoal(Strict):
    id: CareerId
    priority: Annotated[float, Field(ge=0, le=1)]
    horizon: Literal["near", "medium", "five_year", "long"]


class Interests(Strict):
    high: list[FieldId] = []
    medium: list[FieldId] = []
    low: list[FieldId] = []


class Profile(Strict):
    name: ShortText
    location_state: Annotated[str, StringConstraints(pattern=r"^[A-Z]{2}$")]
    os: ShortText
    weekly_hours: Annotated[float, Field(gt=0, le=80)]
    credentials: list[Credential] = []
    knowledge_baseline: list[Literal["aplus"]] = []
    coding_experience: ShortText
    career_goals: list[CareerGoal] = []
    interests: Interests
    preferences: dict[ShortText, bool | ShortText] = {}


# ---------- placement_results.yaml ----------


class Interview(Strict):
    weekly_hours: Annotated[float, Field(gt=0, le=80)]
    max_weekly_hours: Annotated[float, Field(gt=0, le=80)]
    session_minutes: Annotated[int, Field(ge=5, le=600)]
    learning_styles: list[ShortText]
    spanish_level: ShortText
    coding_comfort: Annotated[int, Field(ge=0, le=3)]
    field_interest: dict[FieldId, Annotated[int, Field(ge=1, le=5)]]
    career_priority: dict[CareerId, Score0to5]
    notes: LongText | None = None


class FieldSummary(Strict):
    asked: Annotated[int, Field(ge=0)]
    correct: Annotated[int, Field(ge=0)]
    incorrect: Annotated[int, Field(ge=0)]
    dont_know: Annotated[int, Field(ge=0)]
    ended: ShortText


class PlacementAnswer(Strict):
    topic: TopicId
    difficulty: Annotated[int, Field(ge=1, le=5)]
    result: Literal["correct", "incorrect", "dont_know"]


class PlacementResults(Strict):
    version: Literal[1]
    assessed_on: date
    interview: Interview
    fields: dict[FieldId, FieldSummary]
    answers: list[PlacementAnswer]
    suggested_mastery: dict[TopicId, Literal["tested_out", "practiced", "learning", "unknown"]]


# ---------- placement_overrides.yaml ----------


class PlacementOverride(Strict):
    state: Literal["tested_out", "practiced", "learning", "unknown"]
    reason: Literal["inferred_from_other_field", "prereq_missed"]


class PlacementOverrides(Strict):
    version: Literal[1]
    applies_to_assessed_on: date
    overrides: dict[TopicId, PlacementOverride]


# ---------- quizzes/*.yaml ----------


class QuizQuestion(Strict):
    id: Annotated[str, StringConstraints(pattern=r"^[a-z0-9_]{1,40}$")]
    kind: Literal["multiple_choice", "short_answer", "order"]
    difficulty: Annotated[int, Field(ge=1, le=5)]
    placement: bool = False
    objective: ObjectiveRef | None = None
    prompt: LongText
    choices: list[ShortText] = []
    answer: LongText | list[ShortText]
    explanation: LongText


class Quiz(Strict):
    topic: TopicId | BuildLessonId
    questions: Annotated[list[QuizQuestion], Field(min_length=1)]


# ---------- lessons (markdown frontmatter) ----------


PhraseText = Annotated[str, StringConstraints(min_length=1, max_length=200, strip_whitespace=True)]


class SuggestedPhrase(Strict):
    """A phrase a lesson suggests for your review cards (Kindling's own example, never copied)."""

    front: PhraseText  # the cue, usually English
    back: PhraseText  # the answer, usually Spanish


class TopicLessonMeta(Strict):
    id: ShortText
    topic: TopicId
    title: ShortText
    est_minutes: Annotated[int, Field(ge=1, le=600)]
    # Long topics are split into numbered parts: kb/lessons/<topic>.part<N>.md with `part: N`.
    # A topic with a single lesson file leaves this out.
    part: Annotated[int, Field(ge=1, le=50)] | None = None
    objectives: list[ObjectiveRef] = []
    phrases: Annotated[list[SuggestedPhrase], Field(max_length=30)] = []
    sources: list[Url] = []


class BuildLessonMeta(Strict):
    id: BuildLessonId
    title: ShortText
    teaches: list[TopicId]
    phase: Annotated[int, Field(ge=0, le=20)]
    est_minutes: Annotated[int, Field(ge=1, le=600)]
