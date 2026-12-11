"""The Kindling web API.

Routes live under /api. The interactive API docs page (Swagger UI) is turned off because it loads
scripts from a third-party CDN, which the security baseline forbids. The machine-readable API
description is still available at /api/openapi.json.
"""

import asyncio
import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware

from app.api.careers import router as careers_router
from app.api.kb import router as kb_router
from app.api.learn import router as learn_router
from app.api.news import router as news_router
from app.api.news import run_refresh
from app.api.progress import router as progress_router
from app.api.recommend import router as recommend_router
from app.config import (
    ALLOWED_HOSTS,
    ALLOWED_ORIGINS,
    DB_PATH,
    KB_DIR,
    NEWS_AUTO,
    NEWS_INTERVAL_S,
)
from app.db.session import init_db, transaction
from app.kb.store import build_store
from app.security import SecurityHeadersMiddleware, WriteProtectionMiddleware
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
    kb_dir: Path = KB_DIR, db_path: Path = DB_PATH, news_auto: bool = NEWS_AUTO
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

    # Middleware added last runs first.
    # Order of a request: security headers -> host check -> write protection -> route.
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
    return app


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


app = create_app()
