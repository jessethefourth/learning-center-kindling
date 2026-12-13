"""Backup export and import: your progress as one JSON file, optionally encrypted.

What's included: mastery, the activity log, review cards and settings: everything that's yours.
News isn't included. It's a 30-day cache that refills itself from the feeds.

Encryption (optional, with a passphrase):
- The passphrase is stretched into a key with **scrypt**, which is deliberately slow and
  memory-hungry, so guessing passphrases is expensive for an attacker. A random **salt** makes each
  backup's key different even with the same passphrase.
- The data is sealed with **Fernet** (AES-128 in CBC mode plus an HMAC-SHA256 tag, from the
  `cryptography` library). The tag means any change to the file, even one bit, is detected and the
  import refuses it.

Import is all-or-nothing: the file is fully validated first, then everything is replaced in one
transaction. A bad file changes nothing.
"""

import base64
import json
import os
from datetime import datetime
from typing import Annotated, Any, Literal

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from pydantic import BaseModel, ConfigDict, Field, ValidationError
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.db.models import (
    ACTIVITY_KINDS,
    MASTERY_SOURCES,
    MASTERY_STATES,
    PHRASE_NOTE_MAX,
    PHRASE_SOURCE_MAX,
    PHRASE_TEXT_MAX,
    Activity,
    CourseLesson,
    Mastery,
    PhraseCard,
    ReviewCard,
    Setting,
    utcnow,
)

FORMAT = "kindling-backup"
FORMAT_ENCRYPTED = "kindling-backup-encrypted"
SCRYPT_N, SCRYPT_R, SCRYPT_P = 2**15, 8, 1
MAX_ROWS = 200_000

TopicLike = Annotated[str, Field(pattern=r"^[a-z]{2,10}\.[a-z0-9_]{1,60}$")]
State = Literal[MASTERY_STATES]  # type: ignore[valid-type]
Source = Literal[MASTERY_SOURCES]  # type: ignore[valid-type]
Kind = Literal[ACTIVITY_KINDS]  # type: ignore[valid-type]


class BackupError(Exception):
    """A backup couldn't be read: wrong passphrase, tampered or invalid file. Safe to show."""


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class MasteryRow(_Strict):
    topic_id: TopicLike
    state: State
    confidence: Annotated[float, Field(ge=0, le=1)]
    source: Source
    updated_at: datetime


class ActivityRow(_Strict):
    id: Annotated[int, Field(ge=1, le=2**62)]
    topic_id: TopicLike
    kind: Kind
    minutes: Annotated[int, Field(ge=0, le=1440)] | None
    score: Annotated[float, Field(ge=0, le=1)] | None
    rating: Annotated[int, Field(ge=1, le=5)] | None
    note: Annotated[str, Field(max_length=2000)] | None
    created_at: datetime


class ReviewCardRow(_Strict):
    id: Annotated[int, Field(ge=1, le=2**62)]
    topic_id: TopicLike
    question_id: Annotated[str, Field(pattern=r"^[a-z0-9_]{1,40}$")]
    fsrs_state: dict[str, Any]
    due_at: datetime
    created_at: datetime


_Phrase = Annotated[str, Field(min_length=1, max_length=PHRASE_TEXT_MAX)]


class PhraseCardRow(_Strict):
    id: Annotated[int, Field(ge=1, le=2**62)]
    front: _Phrase
    back: _Phrase
    note: Annotated[str, Field(max_length=PHRASE_NOTE_MAX)] | None
    source: Annotated[str, Field(max_length=PHRASE_SOURCE_MAX)] | None
    fsrs_state: dict[str, Any]
    due_at: datetime
    created_at: datetime


class CourseLessonRow(_Strict):
    id: Annotated[int, Field(ge=1, le=2**62)]
    course_id: Annotated[str, Field(pattern=r"^course\.[a-z0-9_]{1,60}$")]
    lesson: Annotated[int, Field(ge=1, le=500)]
    wave: Literal["passive", "active"]
    done_at: datetime


class SettingRow(_Strict):
    key: Annotated[str, Field(pattern=r"^[a-z0-9_]{1,64}$")]
    value: Any


class Tables(_Strict):
    mastery: Annotated[list[MasteryRow], Field(max_length=MAX_ROWS)]
    activity: Annotated[list[ActivityRow], Field(max_length=MAX_ROWS)]
    review_card: Annotated[list[ReviewCardRow], Field(max_length=MAX_ROWS)]
    settings: Annotated[list[SettingRow], Field(max_length=1000)]
    # Added in Phase 10: older backups don't have these, so they default to empty.
    phrase_card: Annotated[list[PhraseCardRow], Field(max_length=MAX_ROWS)] = []
    course_lesson: Annotated[list[CourseLessonRow], Field(max_length=MAX_ROWS)] = []


class Backup(_Strict):
    format: Literal["kindling-backup"]
    version: Literal[1]
    exported_at: datetime
    tables: Tables


class EncryptedBackup(_Strict):
    format: Literal["kindling-backup-encrypted"]
    version: Literal[1]
    kdf: Literal["scrypt"]
    n: Literal[32768]
    r: Literal[8]
    p: Literal[1]
    salt: Annotated[str, Field(min_length=20, max_length=100)]
    token: Annotated[str, Field(max_length=100_000_000)]


# ---------- export ----------


def _iso(dt: datetime) -> str:
    return dt.isoformat()


def export_data(session: Session) -> dict:
    return {
        "format": FORMAT,
        "version": 1,
        "exported_at": _iso(utcnow()),
        "tables": {
            "mastery": [
                {
                    "topic_id": m.topic_id,
                    "state": m.state,
                    "confidence": m.confidence,
                    "source": m.source,
                    "updated_at": _iso(m.updated_at),
                }
                for m in session.scalars(select(Mastery).order_by(Mastery.topic_id))
            ],
            "activity": [
                {
                    "id": a.id,
                    "topic_id": a.topic_id,
                    "kind": a.kind,
                    "minutes": a.minutes,
                    "score": a.score,
                    "rating": a.rating,
                    "note": a.note,
                    "created_at": _iso(a.created_at),
                }
                for a in session.scalars(select(Activity).order_by(Activity.id))
            ],
            "review_card": [
                {
                    "id": c.id,
                    "topic_id": c.topic_id,
                    "question_id": c.question_id,
                    "fsrs_state": c.fsrs_state,
                    "due_at": _iso(c.due_at),
                    "created_at": _iso(c.created_at),
                }
                for c in session.scalars(select(ReviewCard).order_by(ReviewCard.id))
            ],
            "phrase_card": [
                {
                    "id": c.id,
                    "front": c.front,
                    "back": c.back,
                    "note": c.note,
                    "source": c.source,
                    "fsrs_state": c.fsrs_state,
                    "due_at": _iso(c.due_at),
                    "created_at": _iso(c.created_at),
                }
                for c in session.scalars(select(PhraseCard).order_by(PhraseCard.id))
            ],
            "course_lesson": [
                {
                    "id": c.id,
                    "course_id": c.course_id,
                    "lesson": c.lesson,
                    "wave": c.wave,
                    "done_at": _iso(c.done_at),
                }
                for c in session.scalars(select(CourseLesson).order_by(CourseLesson.id))
            ],
            "settings": [
                {"key": s.key, "value": s.value}
                for s in session.scalars(select(Setting).order_by(Setting.key))
                if s.key != "placement_walk"  # an in-progress check isn't worth restoring
            ],
        },
    }


def _key(passphrase: str, salt: bytes) -> bytes:
    kdf = Scrypt(salt=salt, length=32, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P)
    return base64.urlsafe_b64encode(kdf.derive(passphrase.encode("utf-8")))


def encrypt(data: dict, passphrase: str) -> dict:
    salt = os.urandom(16)
    token = Fernet(_key(passphrase, salt)).encrypt(json.dumps(data).encode("utf-8"))
    return {
        "format": FORMAT_ENCRYPTED,
        "version": 1,
        "kdf": "scrypt",
        "n": SCRYPT_N,
        "r": SCRYPT_R,
        "p": SCRYPT_P,
        "salt": base64.b64encode(salt).decode("ascii"),
        "token": token.decode("ascii"),
    }


# ---------- import ----------


def decode(blob: Any, passphrase: str | None) -> Backup:
    """Validate (and if needed decrypt) a backup. Raises BackupError with a plain reason."""
    if not isinstance(blob, dict):
        raise BackupError("not a Kindling backup file")
    if blob.get("format") == FORMAT_ENCRYPTED:
        try:
            enc = EncryptedBackup.model_validate(blob)
        except ValidationError as exc:
            raise BackupError("the encrypted backup's header is invalid") from exc
        if not passphrase:
            raise BackupError("this backup is encrypted: enter its passphrase")
        try:
            raw = Fernet(_key(passphrase, base64.b64decode(enc.salt))).decrypt(enc.token.encode())
            blob = json.loads(raw)
        except (InvalidToken, ValueError) as exc:
            raise BackupError("wrong passphrase, or the file was changed") from exc
    try:
        return Backup.model_validate(blob)
    except ValidationError as exc:
        first = exc.errors()[0]
        where = ".".join(str(p) for p in first["loc"][:4])
        raise BackupError(f"invalid backup at {where}: {first['msg']}") from exc


def restore(session: Session, backup: Backup) -> dict[str, int]:
    """Replace all progress with the backup's. Call inside `transaction(...)`: all or nothing."""
    t = backup.tables
    for model in (Mastery, Activity, ReviewCard, PhraseCard, CourseLesson, Setting):
        session.execute(delete(model))
    session.add_all(Mastery(**r.model_dump()) for r in t.mastery)
    session.add_all(Activity(**r.model_dump()) for r in t.activity)
    session.add_all(ReviewCard(**r.model_dump()) for r in t.review_card)
    session.add_all(PhraseCard(**r.model_dump()) for r in t.phrase_card)
    session.add_all(CourseLesson(**r.model_dump()) for r in t.course_lesson)
    session.add_all(Setting(**r.model_dump()) for r in t.settings)
    session.flush()
    return {
        "mastery": len(t.mastery),
        "activity": len(t.activity),
        "review_card": len(t.review_card),
        "phrase_card": len(t.phrase_card),
        "course_lesson": len(t.course_lesson),
        "settings": len(t.settings),
    }
