"""Backup export and import over the API (the Settings page uses these).

Both are POST: export carries an optional passphrase in the body (never in a URL, where it could end
up in logs or history), and both are covered by the CSRF write guard.
"""

from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from app.db.models import utcnow
from app.db.session import transaction
from app.services.backup import BackupError, decode, encrypt, export_data, restore

router = APIRouter(prefix="/api", tags=["backup"])

Passphrase = Annotated[str, Field(min_length=12, max_length=200)]


class ExportIn(BaseModel):
    model_config = ConfigDict(extra="forbid")
    passphrase: Passphrase | None = None  # set it to encrypt the file


@router.post("/export")
def export_backup(request: Request, body: ExportIn) -> JSONResponse:
    with request.app.state.db() as session:
        data = export_data(session)
    if body.passphrase:
        data = encrypt(data, body.passphrase)
    stamp = utcnow().strftime("%Y%m%d-%H%M")
    suffix = "-encrypted" if body.passphrase else ""
    return JSONResponse(
        data,
        headers={
            "Content-Disposition": f'attachment; filename="kindling-backup-{stamp}{suffix}.json"',
            "Cache-Control": "no-store",
        },
    )


class ImportIn(BaseModel):
    model_config = ConfigDict(extra="forbid")
    backup: dict[str, Any]
    passphrase: Annotated[str, Field(max_length=200)] | None = None
    confirm: Literal[True]  # replaces all current progress, so it must be explicit


@router.post("/import")
def import_backup(request: Request, body: ImportIn) -> dict[str, int]:
    try:
        backup = decode(body.backup, body.passphrase)
    except BackupError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    with transaction(request.app.state.db) as session:
        return restore(session, backup)
