"""The Kindling web API.

Routes live under /api. The interactive API docs page (Swagger UI) is turned off because it loads
scripts from a third-party CDN, which the security baseline forbids. The machine-readable API
description is still available at /api/openapi.json.
"""

import asyncio
import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware

from app.api.backup import router as backup_router
from app.api.careers import router as careers_router
from app.api.courses import router as courses_router
from app.api.kb import router as kb_router
from app.api.learn import router as learn_router
from app.api.news import router as news_router
from app.api.news import run_refresh
from app.api.phrases import router as phrases_router
from app.api.progress import router as progress_router
from app.api.recommend import router as recommend_router
from app.config import (
    ALLOWED_HOSTS,
    ALLOWED_ORIGINS,
    DB_PATH,
    KB_DIR,
    MAX_BODY_BYTES,
    MAX_IMPORT_BYTES,
    NEWS_AUTO,
    NEWS_INTERVAL_S,
    frontend_dist_from_env,
)
from app.db.session import init_db, transaction
from app.kb.store import build_store
from app.security import (
    BodySizeLimitMiddleware,
    SecurityHeadersMiddleware,
    WriteProtectionMiddleware,
)
from app.services.fetch import fetch
from app.services.placement import import_placement, imported_on

logger = logging.getLogger("kindling")
# Uvicorn sets up only its own loggers. Give the app's logger a handler so INFO lines (like the
# placement import) show up in the terminal next to uvicorn's.
if not logger.handlers:
    _handler = logging.StreamHandler()
    _handler.setFormatter(logging.Formatter("%(levelname)s:     kindling: %(message)s"))
    logger.addHandler(_handler)
    logger.setLevel(logging.INFO)


@asynccontextmanager
async def _lifespan(app: FastAPI):  # noqa: ANN202
    """Runs while the server is up: refresh news shortly after start, then at most hourly."""
    task = asyncio.create_task(_news_loop(app)) if app.state.news_auto else None
    yield
    if task:
        task.cancel()


async def _news_loop(app: FastAPI) -> None:
    await asyncio.sleep(30)  # let the server finish starting first
    while True:
        try:
            await asyncio.to_thread(run_refresh, app)
        except Exception:
            logger.exception("news: scheduled refresh failed")
        await asyncio.sleep(NEWS_INTERVAL_S)


def create_app(
    kb_dir: Path = KB_DIR,
    db_path: Path = DB_PATH,
    news_auto: bool = NEWS_AUTO,
    frontend_dist: Path | None = None,
) -> FastAPI:
    app = FastAPI(
        lifespan=_lifespan,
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
    app.state.news_auto = news_auto
    app.state.fetcher = fetch  # tests swap in a fake, so they never touch the internet
    _first_run_import(app)

    # Middleware added last runs first. Order of a request:
    # security headers -> host check -> write protection -> body size cap -> route.
    app.add_middleware(
        BodySizeLimitMiddleware,
        default_limit=MAX_BODY_BYTES,
        limits={"/api/import": MAX_IMPORT_BYTES},
    )
    app.add_middleware(WriteProtectionMiddleware, allowed_origins=ALLOWED_ORIGINS)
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
    app.include_router(progress_router)
    app.include_router(recommend_router)
    app.include_router(learn_router)
    app.include_router(news_router)
    app.include_router(careers_router)
    app.include_router(backup_router)
    app.include_router(courses_router)
    app.include_router(phrases_router)
    if frontend_dist is not None:
        _serve_frontend(app, frontend_dist)
    return app


def _serve_frontend(app: FastAPI, dist: Path) -> None:
    """Serve the built React app. Unknown paths get index.html so page links like /careers work.

    Only files inside `dist` are ever served: the resolved path must stay inside it, so a request
    for `/../../data/kindling.sqlite` can't escape.
    """
    root = dist.resolve()
    index = root / "index.html"
    if not index.is_file():
        raise RuntimeError(f"{index} not found: run `npm run build` in frontend/ (make serve does)")

    @app.get("/{path:path}", include_in_schema=False)
    def frontend(path: str) -> FileResponse:
        if path == "api" or path.startswith("api/"):
            raise HTTPException(status_code=404, detail="Not found")
        candidate = (root / path).resolve()
        if path and candidate.is_file() and candidate.is_relative_to(root):
            return FileResponse(candidate)
        return FileResponse(index)


def _first_run_import(app: FastAPI) -> None:
    """On the very first start, use kb/placement_results.yaml as the starting mastery.

    Later starts leave progress alone. A retake is imported only when the owner asks
    (POST /api/placement/import).
    """
    kb = app.state.kb.kb
    if kb.placement_results is None:
        return
    with transaction(app.state.db) as session:
        if imported_on(session) is not None:
            return
        count = import_placement(
            session, kb.topics, kb.profile, kb.placement_results, kb.placement_overrides
        )
    logger.info(
        "imported placement results from %s: %d topics", kb.placement_results.assessed_on, count
    )


app = create_app(frontend_dist=frontend_dist_from_env())
