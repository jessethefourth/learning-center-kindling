---
id: lesson.web_fastapi.part1
topic: web.fastapi
part: 1
title: "Routes and parameters: how FastAPI turns a URL into a Python function call"
est_minutes: 35
sources:
  - https://fastapi.tiangolo.com/tutorial/path-params/
  - https://fastapi.tiangolo.com/tutorial/query-params-str-validations/
  - https://fastapi.tiangolo.com/async/
---

## Learn
You already know the HTTP side of an API: a client sends a **method** (GET, POST, PUT, DELETE) and a
**path** (`/api/progress/web.fastapi`), and gets back a **status code** and usually some **JSON**.
FastAPI is a Python library for writing the *server* side of that conversation. Its big idea: you
write ordinary Python functions with **type hints** (labels like `topic_id: str` that say what kind of
value a variable holds), and FastAPI uses those hints to read the request, check it, and convert it.

### Path operations
A **path operation** (FastAPI's word for an endpoint, also called a route) is one method plus one path,
tied to one function by a **decorator** (the `@...` line above a function, which registers it):

```python
@router.get("/progress")
def list_progress(request: Request) -> dict[str, MasteryOut]:
    ...
```

Read it as: "when a GET for `/api/progress` arrives, call `list_progress` and send back whatever it
returns, as JSON." Other methods use `@router.post`, `@router.put` and `@router.delete`.

### Where the inputs come from
FastAPI decides where each function parameter comes from by looking at it:

| Parameter looks like | Comes from | Example in the URL |
| --- | --- | --- |
| Its name appears in the path as `{name}` | the **path** | `/api/progress/{topic_id}` |
| A simple type (str, int, bool) not in the path | the **query string** (after `?`) | `/api/phrases?q=cuenta&limit=10` |
| A Pydantic model (part 2) | the **request body** (JSON) | sent by POST/PUT |
| `request: Request` | the raw request object | (FastAPI hands it over) |

The type hint does the converting: `limit: int` turns the text `"10"` from the URL into the number 10.
If the client sends `limit=ten`, FastAPI never calls your function. It answers **422 Unprocessable
Content** with a list of what was wrong, where.

### Adding rules with `Annotated`
A type says *what kind* of value; often you also want *which* values. `Annotated[type, rules]` attaches
rules to a type. Kindling's phrase list does this for its query parameters:

```python
def list_phrases(
    request: Request,
    q: Annotated[str | None, Query(max_length=100)] = None,
    limit: Annotated[int, Query(ge=1, le=200)] = 50,
    offset: Annotated[int, Query(ge=0, le=100_000)] = 0,
) -> PhraseList:
```

- `str | None` with `= None`: optional; leave it out and `q` is `None`.
- `ge=1, le=200`: "greater than or equal to 1, less than or equal to 200". Asking for a million rows
  is refused before any database work happens.
- `= 50`: the default when the client doesn't say.

Path parameters work the same way with `Path(...)`. Kindling defines one reusable rule for topic ids:

```python
TopicIdParam = Annotated[
    str, Path(pattern=r"^[a-z]{2,10}\.[a-z0-9_]{1,60}$", max_length=72, description="Topic id")
]
```

The `pattern` is a **regular expression** (a text pattern): 2–10 lowercase letters, a dot, then
1–60 lowercase letters, digits or underscores. `web.fastapi` passes; `../../etc/passwd` doesn't.

### Status codes you'll see
| Code | Meaning | When Kindling sends it |
| --- | --- | --- |
| 200 | OK | normal success (FastAPI's default) |
| 201 | Created | `POST /api/activity` added a row |
| 204 | No Content | a delete worked; nothing to send back |
| 404 | Not Found | the id is well-formed but doesn't exist |
| 409 | Conflict | adding a phrase you already have |
| 422 | Unprocessable Content | the input failed validation |

Note the difference between 422 and 404: `Not-An-Id` is the wrong *shape* (422), while `web.nosuch`
has the right shape but no such topic exists (404). Shape is checked by FastAPI; existence is checked
by your code.

### `def` or `async def`?
Kindling's routes use plain `def`. FastAPI runs a plain `def` route in a **thread pool** (a set of
worker threads), so a slow database call doesn't freeze the whole server. `async def` is for code that
uses `await` with async libraries. Rule of thumb for beginners: use `def` unless the libraries you call
are async.

**Analogy (kitchen):** the expo at the pass reads each ticket ("table 12, two burgers, no onion") and
routes it to the right station. A path operation is a station assignment: method + path decides who
cooks it. The type hints are the expo's checks: a ticket that says "table banana" is sent back (422)
before any cook touches it, and an order for a dish not on tonight's menu gets "we don't have that"
(404).

## Example: one request, start to finish
`GET /api/progress/web.fastapi` hits this route in `backend/app/api/progress.py`:

```python
@router.get("/progress/{topic_id}")
def get_progress(request: Request, topic_id: TopicIdParam) -> TopicProgress:
    _require_topic(request, topic_id)
    with _db(request)() as session:
        return _topic_progress(session, topic_id)
```

1. The router has `prefix="/api"`, so the full path is `/api/progress/{topic_id}`. FastAPI matches it
   and pulls out `topic_id = "web.fastapi"`.
2. `TopicIdParam` checks the pattern. It matches, so the function is called.
3. `_require_topic` looks the id up in the knowledge base and raises a 404 if it's missing or retired.
4. The database is queried, and the `TopicProgress` object that comes back is turned into JSON.

What the client sees for three different inputs (real responses from Kindling):

```text
GET /api/progress/web.fastapi  -> 200 {"topic_id":"web.fastapi","mastery":{...},"activity":[...]}
GET /api/progress/web.nosuch   -> 404 {"detail":"Topic not found"}
GET /api/progress/Not-An-Id    -> 422 {"detail":"Invalid request","errors":[{"loc":["path","topic_id"],
                                   "msg":"String should match pattern '^[a-z]{2,10}\\.[a-z0-9_]{1,60}$'"}]}
```

`loc` ("location") says where the bad value was: in the `path`, parameter `topic_id`.

## Practice
1. In `@router.get("/phrases/{phrase_id}")`, where does `phrase_id` come from: path, query or body?
2. A route has `limit: Annotated[int, Query(ge=1, le=200)] = 50`. What happens with `?limit=0`?
   With no `limit` at all?
3. `GET /api/progress/WEB.FASTAPI`: 404 or 422? Why?
4. Which status code fits "the phrase was deleted and there's nothing to return"?
5. A route function is declared with plain `def` and makes a slow database query. Does it block every
   other request? Why or why not?
6. Write the decorator line for a route that answers `DELETE /api/phrases/{phrase_id}` on a router
   whose prefix is `/api`.

*Answers:* 1. the path (its name is in `{...}`) · 2. `0` is refused with 422 (it must be at least 1); no `limit` means the default, 50 · 3. 422: uppercase letters don't match the id pattern, so the shape is wrong before existence is ever checked · 4. 204 No Content · 5. no: FastAPI runs plain `def` routes in a thread pool, so other requests keep being served · 6. `@router.delete("/phrases/{phrase_id}")`

## Apply it
Start Kindling's API with `make api` (in `~/Projects/kindling`, inside `nix develop`). In a second
terminal, explore it with curl, which only reads, so nothing changes:

1. `curl -s http://127.0.0.1:8000/api/health`
2. `curl -s http://127.0.0.1:8000/api/progress/web.fastapi` (your own progress on this topic)
3. `curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8000/api/progress/web.nosuch` and the same
   with `Not-An-Id`. Explain to yourself why one is 404 and the other 422.
4. `curl -s 'http://127.0.0.1:8000/api/phrases?limit=500'` and read the error message.
5. `curl -s http://127.0.0.1:8000/api/openapi.json | python3 -m json.tool | less` and find the
   `/api/phrases` entry. This machine-readable description is generated from the type hints you just
   read; nobody wrote it by hand.

## Bridges
This is the server side of the HTTP you already know from web.http_apis, and the same request
anatomy shows up in sec.appsec_owasp: input validation at the edge is your first defense against
injection. The 422-before-the-code behaviour is a working example of "fail closed".

## Summary
- A path operation = method + path + one Python function, registered with a decorator like `@router.get(...)`.
- Parameters in `{braces}` come from the path; other simple parameters come from the query string.
- Type hints convert and check input; `Annotated[..., Query(...)]` or `Path(...)` add limits and patterns.
- Bad shape gets 422 before your code runs; a well-formed id that doesn't exist is your code's 404.
- Plain `def` routes run in a thread pool; use `async def` only with async libraries.
