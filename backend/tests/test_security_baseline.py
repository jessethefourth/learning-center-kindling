"""Tests for docs/SECURITY.md baseline items that exist so far."""

import ipaddress

from fastapi import FastAPI
from fastapi.testclient import TestClient
from starlette.middleware.trustedhost import TrustedHostMiddleware

from app import config
from app.main import app
from app.security import SECURITY_HEADERS, SecurityHeadersMiddleware

client = TestClient(app, base_url="http://127.0.0.1:8000")


def test_configured_host_is_loopback():
    # Baseline #1: the server must only listen on this machine.
    assert ipaddress.ip_address(config.HOST).is_loopback


def test_allowed_hosts_are_local_only():
    assert set(config.ALLOWED_HOSTS) == {"127.0.0.1", "localhost"}


def test_security_headers_on_success():
    response = client.get("/api/health")
    for name, value in SECURITY_HEADERS.items():
        assert response.headers[name] == value


def test_security_headers_on_404():
    response = client.get("/api/does-not-exist")
    assert response.status_code == 404
    assert "Content-Security-Policy" in response.headers


def test_unknown_host_header_is_rejected():
    # Baseline #2: blocks DNS rebinding (an attacker's domain pointing at 127.0.0.1).
    response = client.get("/api/health", headers={"Host": "evil.example"})
    assert response.status_code == 400
    assert "Content-Security-Policy" in response.headers


def test_localhost_host_header_is_accepted():
    response = client.get("/api/health", headers={"Host": "localhost:8000"})
    assert response.status_code == 200


def _crashing_app() -> FastAPI:
    test_app = FastAPI()
    test_app.add_middleware(TrustedHostMiddleware, allowed_hosts=config.ALLOWED_HOSTS)
    test_app.add_middleware(SecurityHeadersMiddleware)

    @test_app.get("/boom")
    def boom() -> None:
        raise RuntimeError("secret internal detail")

    return test_app


def test_errors_do_not_leak_stack_traces():
    # Baseline #9: crashes return a generic message, never internals.
    crash_client = TestClient(
        _crashing_app(), base_url="http://127.0.0.1", raise_server_exceptions=False
    )
    response = crash_client.get("/boom")
    assert response.status_code == 500
    assert response.json() == {"detail": "Internal server error"}
    assert "secret internal detail" not in response.text
    assert "Traceback" not in response.text
    assert "Content-Security-Policy" in response.headers
