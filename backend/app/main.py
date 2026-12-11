"""The Kindling web API.

Routes live under /api. The interactive API docs page (Swagger UI) is turned off because it loads
scripts from a third-party CDN, which the security baseline forbids. The machine-readable API
description is still available at /api/openapi.json.
"""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware

from app.api.kb import router as kb_router
from app.config import ALLOWED_HOSTS, DB_PATH, KB_DIR
from app.db.session import init_db
from app.kb.store import build_store
from app.security import SecurityHeadersMiddleware


def create_app(kb_dir: Path = KB_DIR, db_path: Path = DB_PATH) -> FastAPI:
    app = FastAPI(
        title="Kindling",
        docs_url=None,
        redoc_url=None,
        openapi_url="/api/openapi.json",
    )

    # Load and validate the knowledge base once, at startup. A broken KB stops the server
    # with the list of problems (the same list `make kb-check` prints).
    app.state.kb = build_store(kb_dir)

    # Open the progress database (owner-only file permissions) and apply any pending migrations.
    app.state.db = init_db(db_path)

    # Middleware added last runs first. Order of a request: security headers -> host check -> route.
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=ALLOWED_HOSTS)
    app.add_middleware(SecurityHeadersMiddleware)

    @app.exception_handler(RequestValidationError)
    async def invalid_request(_: Request, exc: RequestValidationError) -> JSONResponse:
        # Say what was wrong and where, but don't echo the submitted value back to the sender.
        errors = [
            {"loc": [str(part) for part in e.get("loc", ())], "msg": e.get("msg", "invalid")}
            for e in exc.errors()
        ]
        body = {"detail": "Invalid request", "errors": errors}
        return JSONResponse(status_code=422, content=body)

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(kb_router)
    return app


app = create_app()
