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
