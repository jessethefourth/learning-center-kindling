from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, base_url="http://127.0.0.1:8000")


def test_health_returns_ok():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_swagger_docs_page_is_disabled():
    # The docs page would load third-party CDN scripts, so it must stay off.
    assert client.get("/docs").status_code == 404
