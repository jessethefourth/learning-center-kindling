"""Security headers and safe error handling (docs/SECURITY.md baseline items 4 and 9).

This is "ASGI middleware": a wrapper that every request and response passes through, like a
firewall rule that sits in front of all the app's routes.
"""

import json
import logging

from starlette.types import ASGIApp, Message, Receive, Scope, Send

logger = logging.getLogger("kindling")

SECURITY_HEADERS: dict[str, str] = {
    # Only load scripts, styles and images from this same server; nothing from other sites.
    "Content-Security-Policy": (
        "default-src 'self'; script-src 'self'; img-src 'self' data:; object-src 'none'; "
        "base-uri 'none'; frame-ancestors 'none'; form-action 'self'"
    ),
    # Don't let the browser guess a file's type (stops some script-injection tricks).
    "X-Content-Type-Options": "nosniff",
    # Don't tell other sites which page the user came from.
    "Referrer-Policy": "no-referrer",
    # Don't allow this app to be shown inside another site's frame (clickjacking).
    "X-Frame-Options": "DENY",
}


class SecurityHeadersMiddleware:
    """Adds SECURITY_HEADERS to every HTTP response, including error responses.

    If a route crashes before it starts responding, this logs the details locally and returns a
    plain "internal error" message, so stack traces never reach the browser.
    """

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        response_started = False

        async def send_with_headers(message: Message) -> None:
            nonlocal response_started
            if message["type"] == "http.response.start":
                response_started = True
                headers = list(message.get("headers", []))
                present = {name.lower() for name, _ in headers}
                for name, value in SECURITY_HEADERS.items():
                    if name.lower().encode() not in present:
                        headers.append((name.lower().encode(), value.encode()))
                message["headers"] = headers
            await send(message)

        try:
            await self.app(scope, receive, send_with_headers)
        except Exception:
            logger.exception("Unhandled error on %s %s", scope.get("method"), scope.get("path"))
            if response_started:
                raise  # too late to send a clean error; the server closes the connection
            body = json.dumps({"detail": "Internal server error"}).encode()
            await send_with_headers(
                {
                    "type": "http.response.start",
                    "status": 500,
                    "headers": [
                        (b"content-type", b"application/json"),
                        (b"content-length", str(len(body)).encode()),
                    ],
                }
            )
            await send({"type": "http.response.body", "body": body})


# ---------- Cross-site request forgery (CSRF) defense for routes that change data ----------

SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}


class WriteProtectionMiddleware:
    """Refuse a write (POST, PUT, PATCH, DELETE) that could have come from another website.

    The attack: while Kindling runs, the owner visits a malicious page. That page can make the
    browser send a request to http://127.0.0.1:8000/api/... (a "cross-site request forgery").
    Two checks stop it, and a request must pass both:
    1. Content-Type must be application/json. A plain HTML form can only send form encodings.
       A script that wants to send JSON to another site must first ask permission (a CORS
       "preflight"), and Kindling never grants it, so the browser never sends the request.
    2. If the browser says where the request came from (the Origin header), it must be this app
       itself (the backend, or the Vite dev server in development).
    """

    def __init__(self, app: ASGIApp, allowed_origins: set[str]) -> None:
        self.app = app
        self.allowed_origins = allowed_origins

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or scope["method"] in SAFE_METHODS:
            await self.app(scope, receive, send)
            return
        headers = {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in scope["headers"]}
        content_type = headers.get("content-type", "").split(";", 1)[0].strip().lower()
        origin = headers.get("origin")
        if content_type != "application/json":
            await _refuse(send, 415, "Writes must send JSON (Content-Type: application/json)")
        elif origin is not None and origin not in self.allowed_origins:
            await _refuse(send, 403, "Request came from another site")
        else:
            await self.app(scope, receive, send)


async def _refuse(send: Send, status: int, detail: str) -> None:
    body = json.dumps({"detail": detail}).encode()
    await send(
        {
            "type": "http.response.start",
            "status": status,
            "headers": [
                (b"content-type", b"application/json"),
                (b"content-length", str(len(body)).encode()),
            ],
        }
    )
    await send({"type": "http.response.body", "body": body})


# ---------- Request size cap ----------


class BodySizeLimitMiddleware:
    """Refuse request bodies over a size limit with 413, before any route reads them.

    Without a cap, one giant request could fill memory. The whole body (at most `limit` bytes) is
    read and counted here, so a client can't get around it by leaving out Content-Length.
    """

    def __init__(self, app: ASGIApp, default_limit: int, limits: dict[str, int]) -> None:
        self.app = app
        self.default_limit = default_limit
        self.limits = limits  # path -> its own limit (e.g. backup import)

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http" or scope["method"] in SAFE_METHODS:
            await self.app(scope, receive, send)
            return
        limit = self.limits.get(scope["path"], self.default_limit)
        declared = dict(scope["headers"]).get(b"content-length", b"")
        if declared.isdigit() and int(declared) > limit:
            await _refuse(send, 413, "Request body too large")
            return
        body = bytearray()
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                return
            body += message.get("body", b"")
            if len(body) > limit:
                await _refuse(send, 413, "Request body too large")
                return
            if not message.get("more_body", False):
                break

        sent = False

        async def replay() -> Message:
            nonlocal sent
            if not sent:
                sent = True
                return {"type": "http.request", "body": bytes(body), "more_body": False}
            return await receive()

        await self.app(scope, replay, send)
