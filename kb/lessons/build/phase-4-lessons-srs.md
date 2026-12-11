---
id: build.phase4_lessons_srs
title: "Lessons, quizzes and remembering: safe rendering and spaced repetition"
teaches: [web.react, web.python_basics, web.testing, sec.appsec_owasp, web.html_css]
phase: 4
est_minutes: 45
---

## What we built
Topics now have **lessons** and **quizzes**. The first nine are on your Network+ critical path plus
incident response. A quiz can be practice or a **test-out**: 80% or more marks the topic tested out.
Every question you miss or flag becomes a **review card**. The **Reviews** screen brings each card back
just before you'd forget it, spaced further apart each time you remember it. The Today screen now opens
with due reviews. This **Build lessons** page and an **in-app placement check** arrived in the same
phase.

## The key idea: the forgetting curve, and the walk-in rotation
Memory fades on a curve: fast at first, then slower. Each successful review flattens the curve, so the
next review can wait longer. Spaced repetition means reviewing right before you'd forget: a few minutes
after a miss, then a day, then several days, then weeks.

It's FIFO in the walk-in, but for facts. You don't check every item every day. You check each one when
it's due. The **FSRS** algorithm keeps a small model per card: *stability* (how long the memory
lasts) and *difficulty*. It picks the next due date from your answer: Again, Hard, Good or Easy.

## Look at the code

**1. Two locks on lesson HTML (`backend/app/services/content.py`)**
```python
_md = MarkdownIt("commonmark", {"html": False, ...})
...
return nh3.clean(html, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRIBUTES,
                 url_schemes={"http", "https", "mailto"}, link_rel="noopener noreferrer")
```
- **Lock 1:** with `html: False`, any raw HTML in a lesson (like `<script>`) becomes visible *text*
  instead of real HTML.
- **Lock 2:** nh3 is a **sanitizer**. Whatever comes out of step 1, it keeps only an allow-list of
  plain formatting tags and safe link types. A `javascript:` link is removed.
- Two locks means one mistake isn't enough. That's **defense in depth**.

**2. The one exception, fenced in (`frontend/src/components/LessonBody.tsx` + `eslint.config.js`)**
```tsx
<div className="lesson" dangerouslySetInnerHTML={{ __html: lesson.html }} />
```
React normally refuses to insert HTML, which protects against XSS. This component is the only place it's
allowed, and the lint rule enforces that: anywhere else, `make lint` fails.

**3. Answers stay on the server until you submit (`backend/app/services/quizzes.py`)**
```python
def public_question(q: QuizQuestion) -> dict:
    return {"id": q.id, "kind": q.kind, "difficulty": q.difficulty,
            "prompt": q.prompt, "choices": public_choices(q)}
```
The browser only ever gets these five fields. The answer and explanation come back in the *response to
your submission*. A test checks the exact set of fields.

**4. A database change on a live table (`backend/migrations/versions/0002_review_cards.py`)**
```python
with op.batch_alter_table("mastery") as batch:
    batch.drop_constraint("ck_mastery_source", type_="check")
    batch.create_check_constraint("ck_mastery_source", f"source IN ({sources})")
```
SQLite can't edit a CHECK rule in place, so Alembic copies the table with the new rule, moves the rows
across and swaps it in. A test upgrades a database that has rows in it and checks they survive.

## Security angle
- **XSS (cross-site scripting)** (Security+: application attacks) is the big one for any page that shows
  formatted text. The defense is layered: no raw HTML from markdown, a sanitizer allow-list, a strict CSP
  from Phase 0 that blocks inline scripts anyway, and a lint rule that fences in the one risky API.
  The tests feed in nine classic attack strings and parse the output to check that no dangerous element
  or attribute survives.
- **Don't send secrets to the client.** Quiz answers aren't secrets in the password sense, but the
  principle is the same: anything sent to the browser can be read, so send only what the screen needs.
- **Server-side state for multi-step flows.** The placement walk's progress lives on the server. The
  browser can't skip ahead or claim it answered a different question: out-of-turn answers get 409.
- **Input bounds:** a review card id like `2^70` used to crash inside the database driver (a 500 error).
  The route now refuses it with 422. That was found in this phase's review.

## Try it
1. Open **OSI and TCP/IP models** and take the quiz as practice. Miss one on purpose and flag another.
   *Expected:* "2 new review cards for later."
2. Wait a few minutes, then open **Reviews**. *Expected:* your missed card is due. Grade it **Good**, and
   notice it disappears for much longer.
3. Stretch: add a line containing `<b onclick="alert(1)">hi</b>` to a lesson file in `kb/lessons/` and
   restart `make api`. *Expected:* the page shows the tag as plain text. Then remove the line.

## Check yourself
1. What do the two locks on lesson HTML each do?
2. Why does the quiz API leave out the answers until you submit?
3. In spaced repetition, why does a "Good" review push the next one further away?
4. Why is `dangerouslySetInnerHTML` allowed in exactly one file, and what enforces that?
5. What did this phase's security review find, and how was it fixed?

(Also in `kb/quizzes/build.phase4_lessons_srs.yaml`.)
