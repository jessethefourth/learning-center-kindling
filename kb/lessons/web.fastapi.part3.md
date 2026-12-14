---
id: lesson.web_fastapi.part3
topic: web.fastapi
part: 3
title: "Structuring a real app: routers, shared state, middleware and tests"
est_minutes: 40
sources:
  - https://fastapi.tiangolo.com/tutorial/bigger-applications/
  - https://fastapi.tiangolo.com/tutorial/dependencies/
  - https://fastapi.tiangolo.com/advanced/events/
  - https://fastapi.tiangolo.com/tutorial/middleware/
  - https://fastapi.tiangolo.com/tutorial/testing/
---

## Learn
A one-file app like your pantry API is fine for ten routes. Kindling has dozens, a database, a
knowledge base, security checks and a news timer. This part is about how those pieces fit together.

### Routers: one file per area
An `APIRouter` is a mini-app: a group of routes with a shared prefix and tag.

```python
router = APIRouter(prefix="/api", tags=["phrases"])   # backend/app/api/phrases.py

@router.get("/phrases/due")
def due_phrases(...): ...
```

`backend/app/main.py` then plugs each router into the real app:

```python
app.include_router(progress_router)
app.include_router(phrases_router)
```

Each file in `backend/app/api/` (progress, phrases, courses, news, ...) owns one area. To find the code
behind `/api/phrases/due`, you open `phrases.py`, not a 3,000-line file.

### The app factory
Kindling doesn't build its app at import time with loose global code. It has a function,
`create_app(kb_dir, db_path, news_auto, frontend_dist)`, that builds and returns a configured app.
That's an **app factory**. Its payoff: tests call `create_app(db_path=tmp_path / "k.sqlite")` and get a
fresh app with an empty, throwaway database, so a test can never touch your real progress.

### Sharing things between routes: `app.state` and dependencies
Routes need shared things: the database connection factory, the loaded knowledge base. Kindling puts
them on `app.state` once, at startup:

```python
app.state.kb = build_store(kb_dir)     # load and validate kb/ once
app.state.db = init_db(db_path)        # open SQLite, run migrations
```

and each router reads them through the request with tiny helpers:

```python
def _db(request: Request) -> sessionmaker[Session]:
    return request.app.state.db
```

FastAPI also has a built-in system for this, **dependency injection** with `Depends`: you declare
"this route needs X" as a parameter and FastAPI calls the function that provides X for you.

```python
def get_session(request: Request):
    with request.app.state.db() as session:
        yield session              # code after yield runs once the response is done

@router.get("/progress")
def list_progress(session: Annotated[Session, Depends(get_session)]): ...
```

Both approaches are common. Kindling uses the plain helpers because they're explicit and easy to read;
`Depends` shines when many routes need the same setup (a logged-in user, a session) and when tests want
to swap one piece out.

### Middleware: checks on every request
**Middleware** wraps the whole app: every request passes through it on the way in, and every response
on the way out. Kindling's chain, from `create_app`:

| Order (request arrives) | Middleware | What it does |
| --- | --- | --- |
| 1 | `SecurityHeadersMiddleware` | adds security headers (like CSP) to every response |
| 2 | `TrustedHostMiddleware` | refuses requests whose `Host` isn't 127.0.0.1 or localhost |
| 3 | `WriteProtectionMiddleware` | writes must be JSON and, if an `Origin` is given, from Kindling itself (CSRF defense) |
| 4 | `BodySizeLimitMiddleware` | refuses oversized bodies before they're read into memory |

One gotcha: **middleware added last runs first**, so the code adds them in reverse order (body size
first, security headers last). The comment in `main.py` spells out the resulting order.

### Lifespan: code that runs while the server is up
`lifespan` is a function with a `yield` in the middle: code before it runs at startup, code after it at
shutdown. Kindling uses it to start a background news refresh and cancel it cleanly on exit.

### Running it, safely
`backend/app/__main__.py` starts **Uvicorn** (the server program that actually listens on the network
port and hands requests to FastAPI) on `127.0.0.1:8000`, and refuses to start if the host isn't a
loopback address. Binding to `0.0.0.0` would put your learning history on every network you join.

### Testing with `TestClient`
`TestClient` sends fake HTTP requests straight into the app, with no server and no network:

```python
@pytest.fixture
def client(tmp_path):
    return TestClient(create_app(db_path=tmp_path / "k.sqlite"), base_url="http://127.0.0.1:8000")

def test_tested_out_cannot_be_picked_by_hand(client):
    r = client.put("/api/progress/net.subnetting", json={"state": "tested_out"})
    assert r.status_code == 422
```

(from `backend/tests/conftest.py` and `backend/tests/test_api_progress.py`). A **fixture** is setup code
pytest runs for each test that names it as a parameter; `tmp_path` is a built-in fixture giving a fresh
temporary folder. `make test` runs all of them.

**Analogy (kitchen brigade):** routers are stations (grill, garde manger, pastry), each with its own
mise en place. `app.state` is the walk-in cooler every station draws from. Middleware is the door
staff and the expo: the host checks reservations (trusted host), the expo refuses tickets not written
on the house pad (write protection), and every plate gets garnished on the way out (security headers).
Lifespan is opening and closing duties. The app factory is a pop-up kitchen kit you can unpack in a
test kitchen without touching the real restaurant.

## Example: following one write through every layer
A browser on a malicious page tries `POST http://127.0.0.1:8000/api/activity` with
`Origin: https://evil.example`:

1. Security headers middleware: passes it on (it only adds headers to the response).
2. Trusted host: the `Host` is 127.0.0.1, fine.
3. Write protection: the `Origin` isn't Kindling's own, so it stops here with
   `403 {"detail": "Request came from another site"}`. The route never runs.

The same request from Kindling's own frontend passes all four layers, then FastAPI validates the body
against `ActivityIn` (part 2), the route checks the topic exists, writes the row in a transaction,
and returns `201` with an `ActivityOut`. Four generic layers, then the route-specific checks:
**defense in depth**.

## Practice
1. You add `backend/app/api/notes.py` with `router = APIRouter(prefix="/api")` and a
   `@router.get("/notes")` route. You get 404 at `/api/notes`. What line is probably missing, and where?
2. Why does `create_app` take `db_path` as a parameter instead of always using `data/kindling.sqlite`?
3. Middleware is added in the order A, then B, then C. Which one sees an incoming request first?
4. What runs before and after `yield` in a lifespan function?
5. Which layer refuses a POST sent as an HTML form (`Content-Type: application/x-www-form-urlencoded`),
   and with what status? (Hint: read `WriteProtectionMiddleware` in `backend/app/security.py`.)
6. In a test, why use the `tmp_path` fixture for the database?

*Answers:* 1. `app.include_router(notes_router)` in `create_app` in `backend/app/main.py` (plus the import) · 2. so tests (and other callers) can give each app its own database; tests use a temporary file and never touch real progress · 3. C: middleware added last runs first · 4. before: startup work (Kindling starts the news task); after: shutdown work (cancel it) · 5. `WriteProtectionMiddleware`, with 415, because writes must be JSON · 6. each test gets a fresh, empty, throwaway database, so tests can't affect each other or your data

## Apply it
Grow your pantry API from part 2 into a structured app with tests.

1. In `~/pantry-api`, run `uv add httpx pytest` (`TestClient` needs httpx).
2. Move the two routes and models into `items.py` with `router = APIRouter(prefix="/items", tags=["items"])`
   (change `@app.post("/items")` to `@router.post("")` and `@app.get("/items/{item_id}")` to
   `@router.get("/{item_id}")`).
3. In `main.py`, write `def create_app() -> FastAPI:` that makes the app, calls
   `app.include_router(items.router)` and returns it, then `app = create_app()`.
4. Write `test_items.py` with a `client` fixture returning `TestClient(create_app())` and three tests:
   adding flour returns 201 and an `id`; a negative quantity returns 422; `GET /items/999` returns 404.
5. Run `uv run pytest -q`. Then break something on purpose (change `ge=0` to `ge=-10`) and watch a test
   fail. That red test is the whole point.

Bonus: your pantry stores items in a module-level dict, so tests share it. Move `PANTRY` onto
`app.state` inside `create_app` and read it via `request.app.state` in the routes, and each test gets
a clean pantry, just like Kindling's per-test database.

## Bridges
The middleware chain is the "Building it securely" bridge in practice (sec.appsec_owasp,
sec.attack_surface): CSRF defense, host checks and size limits are network-defense ideas
(sec.network_defense) applied inside one process. Tests are their own topic, web.testing, and the
localhost-only rule links to web.deployment, where reverse proxies and TLS come in.

## Summary
- `APIRouter` groups routes by area; `app.include_router(...)` plugs each one in.
- An app factory (`create_app`) builds a configured app, so tests get fresh, isolated copies.
- Shared resources live on `app.state` (Kindling) or are provided with `Depends` (FastAPI's dependency injection).
- Middleware wraps every request; the one added last runs first. Kindling layers headers, host check, CSRF check and size cap.
- `TestClient` sends requests into the app without a server; pytest fixtures give each test clean setup.
