---
id: build.phase10_courses_and_phrases
title: "Tracking an outside course and storing text you type"
teaches: [web.databases_sql, web.fastapi, web.react, web.testing, sec.appsec_owasp]
phase: 10
est_minutes: 35
---

## What we built
Kindling can now follow a course you study **outside** the app, Assimil Spanish. You tick lesson numbers, and
Kindling works out which new lesson is next and when the "active wave" review starts. It also logs your time and
puts today's lesson on the Today screen. You can also type in your own **phrase cards**, which come back for
review on a spaced schedule. Spanish lessons suggest phrases you can add with one click, and an accent bar lets you
type á, ñ or ¿ without changing your keyboard.

## The key idea
**Keep the rules in pure functions, and treat anything you type as untrusted.** Think of a bank teller. The
interest formula lives on a rate sheet: same inputs, same answer, easy to audit. That's `services/courses.py`. A
handwritten deposit slip is different: it gets checked before anything is entered, and it is never "run" as an
instruction. That's how `api/phrases.py` treats your phrase text.

## Look at the code
**1. The wave math is a pure function** (`backend/app/services/courses.py`):
```python
def active_limit(course: Course, passive: set[int]) -> int:
    start = course.active_wave_from
    if start is None or start not in passive:
        return 0
    ...
    return max(0, max(passive) - (start - 1))
```
Give it the lessons you've done and it returns the highest active lesson allowed. It doesn't touch the database or
the clock, so the tests can check "after passive lesson 55, active lessons up to 6" without any setup.

**2. A migration adds tables without losing data** (`backend/migrations/versions/0004_courses_and_phrases.py`):
```python
op.create_table(
    "course_lesson",
    ...
    sa.UniqueConstraint("course_id", "lesson", "wave", name="uq_course_lesson"),
    sa.CheckConstraint("wave IN ('passive', 'active')", name="ck_course_wave"),
)
```
Your database already has progress in it, so it can't just be rebuilt. A migration is a dated, numbered change
that Alembic applies once, at startup. The unique constraint means the same lesson can't be ticked twice. The
CHECK means even a bug can't store a third wave.

**3. Text you type is validated, then stored as data** (`backend/app/api/phrases.py`):
```python
def _no_control_chars(v: str) -> str:
    if any(ord(ch) < 32 or 0x7F <= ord(ch) < 0xA0 for ch in v):
        raise ValueError("must not contain control characters ...")
    return v
```
Each side of a card is trimmed and limited to 200 characters, and invisible control characters are refused (422).
The search box escapes SQL's `LIKE` wildcards, so searching for `50%` finds the text "50%". It doesn't mean
"50 followed by anything".

**4. The browser shows it as text, never as HTML** (`frontend/src/pages/PhrasesPage.tsx`):
```tsx
<p lang="es" className="font-semibold">{p.back}</p>
```
React escapes `{p.back}`. A phrase typed as `<script>alert(1)</script>` shows up as those characters on screen,
and a test stores exactly that phrase.

## Security angle
This phase adds Kindling's first **delete** endpoints and its first free text you type. The defenses:
- **CSRF:** another website can't make your browser delete your phrases. Every write, delete included, must send
  JSON, and the server refuses any other request (415). That's why the frontend's `sendJson` now also does DELETE.
- **Input validation:** lesson numbers 1–500 and within the course's lesson count; course ids match a strict
  pattern and must exist (404); phrase ids are positive integers; unknown fields are refused.
- **Stored XSS:** stored text is only ever rendered as React text.
- **Backups:** the strict backup format gained the two new tables. A backup made before this phase still restores,
  because the new tables default to empty.
- **Copyright as a rule in the data:** Kindling stores Assimil lesson *numbers* only, never its text or audio.

## Try it
Run `make serve`, open **Settings → Courses → Assimil**, and enter 55 in "Already done lessons 1 to".
*Hint:* look at the Active wave tab.
*Expected:* lessons 1–6 can be ticked in the active wave and 7 onward are locked. Today now offers lesson 56 plus
an active review of lesson 1. Untick lessons 1–55 on the New lessons tab to undo it, or restore a backup.

## Check yourself
1. Why can the wave math be tested without a database?
2. What does the unique constraint on `course_lesson` prevent?
3. Why does the phrase search escape `%` and `_`?
4. A malicious page tries `fetch('http://127.0.0.1:8000/api/phrases/1', {method: 'DELETE'})`. What stops it?
