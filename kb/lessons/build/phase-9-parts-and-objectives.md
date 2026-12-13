---
id: build.phase9_parts_and_objectives
title: "Splitting lessons into parts and tagging them with exam objectives"
teaches: [web.python_basics, web.http_apis, web.react, web.testing, sec.appsec_owasp]
phase: 9
est_minutes: 35
---

## What we built
Network+ topics take 3 to 10 hours, but you study in 30-minute sessions, so a topic's lesson can now be
split into numbered **parts**. Each part can also be **tagged** with the official exam objective it
teaches, such as "Network+ 1.4". The topic page shows Part 1/2/3 buttons and the objective tags. A new
page, `/certs/cert.comptia_network_plus`, lists all 25 objectives with links to the parts that teach them.
Finally, `make kb-check` reports whether every objective has both a lesson and a quiz question.

## The key idea
**Make the rules checkable, then let the computer check them.** Picture a commercial kitchen's prep list:
"station 3 makes sauce for tickets 1, 2 and 4". If someone writes "ticket 7" and there is no ticket 7, a
good kitchen catches it at the pass, before service. Here, the "tickets" are objective numbers and the
"pass" is the validator. A lesson that claims to teach `cert.comptia_network_plus:9.9` is refused when
the app starts, not discovered by you mid-study.

## Look at the code
**1. A reference has a strict shape** (`backend/app/kb/models.py`):
```python
ObjectiveRef = Annotated[
    str, StringConstraints(pattern=r"^cert\.[a-z0-9_]{1,60}:[0-9]{1,2}\.[0-9]{1,2}$")
]
```
The pattern says: `cert.`, a lowercase name, a colon, then a number like `1.4`. Anything else fails to load.
Checking the *shape* first means later code never has to wonder what a reference looks like.

**2. Parts must be numbered 1..N** (`backend/app/kb/validate.py`, `_lesson_part_errors`):
```python
expected = list(range(1, len(parts) + 1))
if sorted(set(parts)) != expected ...:
    errors.append(f"topic '{topic}' lesson parts are {sorted(parts)}; they must run 1..{len(parts)}")
```
If a topic has parts 1 and 3, the list `[1, 3]` doesn't equal `[1, 2]`, so you hear about the missing
Part 2 straight away. The same function refuses a topic that has both `net.x.md` and `net.x.part1.md`.

**3. The API refuses odd part numbers before doing anything** (`backend/app/api/learn.py`):
```python
PartParam = Annotated[int, Query(ge=1, le=50)]

def topic_lesson(request: Request, topic_id: TopicIdParam, part: PartParam = 1) -> LessonOut:
    parts = store.topic_lessons.get(topic_id)
    ...
    path, meta = parts[part - 1]
```
`?part=abc`, `?part=0` and `?part=51` never reach the lookup: FastAPI answers 422. The file path comes
from the knowledge base index, **never from the request**.

**4. The browser cleans up the address too** (`frontend/src/lib/lessons.ts`):
```ts
export function partFromSearch(raw: string | null): number {
  const n = Number.parseInt(raw ?? '1', 10);
  if (!Number.isFinite(n) || n < 1) return 1;
  return Math.min(MAX_PART, n);
}
```
Whatever is typed after `?part=` becomes a number between 1 and 50, and `tests/lessons.test.ts` checks it.

## Security angle
Every new input here is something a web page could put in a link: a part number and a cert id. Both are
**allow-listed** (a strict pattern or number range) and then **checked against what exists** (404 if not
found). This is the Security+ idea of input validation, done twice: the shape first, then the meaning.
The other risk is path traversal: if the server built a file name from `?part=`, a request like
`?part=../../data/kindling.sqlite` might read the database. It can't happen here, because the path only
ever comes from the knowledge base index, which the loader built from files inside `kb/lessons/`.

## Try it
Copy any lesson part, say `kb/lessons/net.wireless.part2.md`, to `net.wireless.part4.md`, and change
`part: 2` to `part: 4` inside it. Run `make kb-check`.
*Hint:* read the error. Then delete your copy and run it again.
*Expected:* first a "lesson parts are [1, 2, 4]; they must run 1..3" error, then `OK` with
"Network+: 25/25 objectives have a lesson and a quiz".

## Check yourself
1. Why does the server accept `?part=2` but answer 422 for `?part=two`?
2. Where does the lesson's file path come from, and why does that matter?
3. A lesson tags `cert.comptia_network_plus:1.4`, but its topic isn't in Network+'s `topics:` list and
   has no `certs:`. What happens?
4. What does `make kb-check` print about Network+ now?
