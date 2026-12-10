"""The Kindling web API.

Routes live under /api. The interactive API docs page (Swagger UI) is turned off because it loads
scripts from a third-party CDN, which the security baseline forbids. The machine-readable API
description is still available at /api/openapi.json.
"""

from fastapi import FastAPI
from starlette.middleware.trustedhost import TrustedHostMiddleware

from app.config import ALLOWED_HOSTS
from app.security import SecurityHeadersMiddleware


def create_app() -> FastAPI:
    app = FastAPI(
        title="Kindling",
        docs_url=None,
        redoc_url=None,
        openapi_url="/api/openapi.json",
    )

    # Middleware added last runs first. Order of a request: security headers -> host check -> route.
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=ALLOWED_HOSTS)
    app.add_middleware(SecurityHeadersMiddleware)

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
