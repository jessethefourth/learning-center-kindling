---
id: lesson.web_fastapi.part2
topic: web.fastapi
part: 2
title: "Pydantic models: checking what comes in and shaping what goes out"
est_minutes: 40
sources:
  - https://fastapi.tiangolo.com/tutorial/body/
  - https://fastapi.tiangolo.com/tutorial/response-model/
  - https://fastapi.tiangolo.com/tutorial/handling-errors/
  - https://docs.pydantic.dev/latest/concepts/models/
  - https://docs.pydantic.dev/latest/concepts/fields/
---

## Learn
Part 1 covered inputs in the URL. Writes (POST, PUT) usually send a **JSON body** instead, and that
body can hold anything: missing fields, extra fields, a novel in the `note`, `-5` minutes. FastAPI
checks bodies with **Pydantic**, a library where you describe the data you expect as a Python class.

### A model is a form with rules
```python
class ActivityIn(StrictIn):
    topic_id: TopicId
    minutes: Annotated[int, Field(ge=1, le=600)]
    rating: Annotated[int, Field(ge=1, le=5)] | None = None  # how it went, 1 (rough) to 5 (great)
    note: Annotated[str, Field(min_length=1, max_length=500)] | None = None
```

This is Kindling's "log a study session" body (`backend/app/api/progress.py`). Each line is a field:
name, type, rules, and an optional default.

- `topic_id` is required and must match the topic id pattern (`TopicId` is defined once, in
  `backend/app/kb/models.py`, and reused).
- `minutes` is required: a whole number from 1 to 600.
- `rating` and `note` are optional (`| None = None`): leave them out and they're `None`.

When a route takes a model as a parameter, FastAPI knows to read it from the body:

```python
@router.post("/activity", status_code=status.HTTP_201_CREATED)
def log_activity(request: Request, body: ActivityIn) -> ActivityOut:
```

By the time the first line of `log_activity` runs, `body.minutes` is guaranteed to be an int between
1 and 600. Your code never has to re-check it.

### The useful rule types
| Rule | Means | Kindling example |
| --- | --- | --- |
| `Field(ge=.., le=..)` | number range | minutes 1–600, rating 1–5 |
| `Field(min_length=.., max_length=..)` | text length | note up to 500 characters |
| `StringConstraints(pattern=...)` | regular expression | topic ids |
| `StringConstraints(strip_whitespace=True)` | trim spaces first | phrase front and back |
| `Literal["a", "b"]` | one of these exact values | `ManualState` |
| `AfterValidator(fn)` | your own check function, after the type check | no control characters in phrases |

### Refuse what you didn't ask for
By default Pydantic *ignores* unknown fields. Kindling turns that into an error:

```python
class StrictIn(BaseModel):
    """Base for request bodies: unknown fields are an error, not silently ignored."""
    model_config = ConfigDict(extra="forbid")
```

Why it matters: `PUT /api/progress/{topic_id}` takes only `{"state": ...}`. If a client also sends
`"source": "placement"` hoping to fake where the state came from, a lenient model would quietly drop
it (fine) or, in a sloppier design, copy it into the database (a **mass assignment** bug). Refusing
it outright makes probing obvious and mistakes loud.

`Literal` does similar work: `ManualState = Literal["unknown", "learning", "practiced", "mastered"]`
deliberately leaves out `tested_out`, which can only be earned through placement or a quiz. Sending
it gets a 422.

### The other direction: response models
The **return type** of a route (`-> ActivityOut`) is its **response model**. FastAPI uses it to:
1. convert your return value to JSON,
2. **filter** it: only fields declared on the model are sent, and
3. document the response in `/api/openapi.json`.

Kindling keeps "in" and "out" models separate on purpose. `ActivityIn` has no `id` or `created_at`
(the database assigns those); `ActivityOut` has them. Separate models mean a client can never set the
id, and a new database column never leaks out by accident: it only appears in responses once someone
adds it to an `...Out` model.

### Errors your code raises
Validation errors are automatic (422). Errors that need data, like "that topic doesn't exist", are
raised with `HTTPException`:

```python
if card is None:
    raise HTTPException(status_code=404, detail="Phrase not found")
```

Raising stops the function immediately and FastAPI sends `{"detail": "Phrase not found"}` with the
status code. Kindling also replaces FastAPI's default 422 body with its own handler in
`backend/app/main.py`, which reports *where* and *what* was wrong but **doesn't echo the submitted
value back**, so a bad request can't bounce an attacker's payload back out through the API.

**Analogy (banking):** a deposit slip has boxes: account number (fixed format), amount (positive, two
decimals), date. The teller rejects a slip with letters in the amount or a scribbled extra box saying
"also open a credit line" before the money goes near the vault. The receipt you get back (the response
model) shows the transaction number and balance the bank chooses to print, not the bank's internal
ledger columns.

## Example: four requests against `POST /api/activity`
Real responses from Kindling:

```text
{"topic_id":"web.fastapi","minutes":30,"rating":4}
  -> 201 {"id":83,"topic_id":"web.fastapi","kind":"session","minutes":30,"rating":4,
          "note":null,"created_at":"2026-12-13T23:15:50.680827Z"}

{"topic_id":"web.fastapi","minutes":0}
  -> 422 {"detail":"Invalid request","errors":[{"loc":["body","minutes"],
          "msg":"Input should be greater than or equal to 1"}]}

PUT /api/progress/net.subnetting  {"state":"learning","source":"x"}
  -> 422 ... {"loc":["body","source"],"msg":"Extra inputs are not permitted"}

PUT /api/progress/net.subnetting  {"state":"tested_out"}
  -> 422 ... {"loc":["body","state"],
          "msg":"Input should be 'unknown', 'learning', 'practiced' or 'mastered'"}
```

Notice in the first response: `kind` is `"session"` and `id` and `created_at` appeared, though the
client sent none of them. The server decided those, and `ActivityOut` declared them. Also note the
`Z` on the time: the database stores UTC with no zone, and `_utc()` labels it so browsers don't
mistake it for local time.

## Practice
1. Write a Pydantic field for `servings`: a required whole number from 1 to 50.
2. A body `{"topic_id": "web.fastapi", "minutes": 45, "mood": "good"}` is sent to a model that
   inherits from `StrictIn`. What status code, and which field is named in the error?
3. Why does `ActivityIn` have no `id` field?
4. Your route returns a database row object that has a `secret_token` attribute, and its return type
   is a model without that field. Is `secret_token` sent to the client?
5. Inside a route, the phrase id exists in the URL but no row has it. What do you write?
6. In `rating: Annotated[int, Field(ge=1, le=5)] | None = None`, what does the client send to leave
   the rating empty?

*Answers:* 1. `servings: Annotated[int, Field(ge=1, le=50)]` · 2. 422, naming `["body", "mood"]` ("Extra inputs are not permitted") · 3. the database assigns ids; letting the client send one would invite overwriting other rows, so the "in" model simply doesn't have it · 4. no: the response model filters the output to its declared fields · 5. `raise HTTPException(status_code=404, detail="Phrase not found")` · 6. nothing: leave the field out (or send `null`), and it becomes `None`

## Apply it
Build a tiny API of your own, outside Kindling, for your kitchen pantry.

1. Inside Kindling's dev shell (`cd ~/Projects/kindling && nix develop`), run
   `cd ~ && uv init pantry-api && cd pantry-api && uv add fastapi uvicorn`.
2. Replace `main.py` with:

```python
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()
PANTRY: dict[int, dict] = {}  # in memory only: it's empty again after a restart


class ItemIn(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[str, Field(min_length=1, max_length=60)]
    quantity: Annotated[int, Field(ge=0, le=1000)]
    unit: Literal["g", "kg", "ml", "l", "each"]


class ItemOut(ItemIn):
    id: int


@app.post("/items", status_code=201)
def add_item(body: ItemIn) -> ItemOut:
    new_id = len(PANTRY) + 1
    PANTRY[new_id] = body.model_dump()
    return ItemOut(id=new_id, **PANTRY[new_id])


@app.get("/items/{item_id}")
def get_item(item_id: int) -> ItemOut:
    if item_id not in PANTRY:
        raise HTTPException(status_code=404, detail="No such item")
    return ItemOut(id=item_id, **PANTRY[item_id])
```

3. Run it on localhost only: `uv run uvicorn main:app --host 127.0.0.1 --port 8001`.
4. From another terminal, add flour:
   `curl -s -X POST http://127.0.0.1:8001/items -H 'Content-Type: application/json' -d '{"name":"flour","quantity":2,"unit":"kg"}'`
   then try a negative quantity, a unit of `"cups"`, and an extra `"price"` field. Read each 422.
5. Visit `http://127.0.0.1:8001/docs` in your browser: FastAPI's interactive docs page, built from your
   models. (Kindling turns this page off because it loads scripts from a CDN; for a throwaway lab
   it's handy.)

## Bridges
Strict input models are OWASP's "validate input" advice made concrete (sec.appsec_owasp), and the
separate in/out models are the API version of least privilege. The bridge "Building it securely"
links this topic to sec.attack_surface: every field you accept is part of your attack surface.

## Summary
- A Pydantic model describes a JSON body: fields, types, defaults and rules like `Field(ge=1, le=600)`.
- If a route parameter is a model, FastAPI reads it from the body and returns 422 when it doesn't fit.
- `extra="forbid"` refuses unknown fields; `Literal[...]` limits a field to exact values.
- The return type is the response model: it converts, filters and documents what goes out.
- Raise `HTTPException(status_code=..., detail=...)` for errors that depend on data (404, 409).
