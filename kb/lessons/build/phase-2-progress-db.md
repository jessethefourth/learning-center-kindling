---
id: build.phase2_progress_db
title: "How the app remembers your progress, and who's allowed to change it"
teaches: [web.databases_sql, web.fastapi, web.react, sec.appsec_owasp, linux.permissions]
phase: 2
est_minutes: 45
---

## What we built
Kindling now remembers what you know. A small database file, `data/kindling.sqlite`, stores a state
for every topic: not started, learning, practiced, mastered or tested out. It also keeps a log of what
you did and settings such as your weekly hours. On the very first start, the app filled the database
from your placement check, with the corrections we agreed at kickoff. The graph now shows your
progress, each topic page lets you change your state and log a study session, and a new Progress
page sums it all up by field.

## The key idea: the ticket rail
Think of a busy kitchen line.

- **The database is the ticket rail.** The recipes (the knowledge base in `kb/`) don't change during
  service. The tickets (your progress) change constantly. That's why the two live in different places:
  content in files that git tracks, progress in a database.
- **A transaction is sending a plate.** A plate goes out complete or it doesn't go out. If the fries
  burn, you don't send the steak alone. Importing your placement writes 82 topics, 82 log lines and
  your settings in **one transaction**. If anything fails halfway, the database rolls back to how it
  was, as if nothing had happened.
- **A migration is a dated change to the station layout.** When the line gets a new station, you don't
  just shove equipment around mid-service. You plan the change, write it down and do it once. Each
  migration file is one such change, numbered, and the database remembers which ones it has had.
- **CSRF is a forged ticket.** Someone slips a fake ticket onto the rail. The expo (the person who
  checks tickets before they go to the line) only accepts tickets printed by the kitchen's own POS
  system. Our backend does the same: it only accepts changes that are printed in our format (JSON)
  and come from our own pages.

## Look at the code

**1. A table, described in Python (`backend/app/db/models.py`)**
```python
class Mastery(Base):
    __tablename__ = "mastery"
    __table_args__ = (
        CheckConstraint(_in("state", MASTERY_STATES), name="ck_mastery_state"),
        ...
    )
    topic_id: Mapped[str] = mapped_column(String(72), primary_key=True)
    state: Mapped[str] = mapped_column(String(16))
    source: Mapped[str] = mapped_column(String(16))
```
- Each class is one **table**, and each `mapped_column` is one **column**. The table's design is
  called its **schema**.
- `primary_key=True` means a topic can only have one row, so you can't be both "learning" and
  "mastered" at once.
- `CheckConstraint` is a rule the database itself enforces. Even if the Python code had a bug, SQLite
  would refuse to store a state like `"genius"`. There's a test that tries exactly that.
- `source` records *why* a topic has its state (`aplus_baseline`, `placement`, `override`, `manual`).
  That's how the topic page can say "You set this", and how a re-import knows to leave your own
  changes alone.

**2. The first migration (`backend/migrations/versions/0001_progress_tables.py`)**
```python
revision: str = "0001"
down_revision: str | None = None

def upgrade() -> None:
    op.create_table("mastery", sa.Column("topic_id", sa.String(72), primary_key=True), ...)
```
- `revision` is this change's number, and `down_revision` is the one before it (none, since it's the first).
- The app runs every migration it hasn't had yet each time it starts (`run_migrations` in
  `app/db/session.py`), so there's no separate step to forget.
- `tests/test_db.py::test_migrations_match_the_models` compares the migrations to the models.
  It caught a real mismatch while this phase was being built: the model said a setting's value was
  required, but the migration allowed it to be empty.

**3. Layers of starting mastery (`backend/app/services/placement.py`)**
```python
for t in topics:
    if t.id in known and t.baseline == "aplus":
        out[t.id] = StartingState("practiced", "aplus_baseline")
...
for topic_id, state in results.suggested_mastery.items():
    out[topic_id] = StartingState(state, "placement")
```
- Each layer writes over the one before it: A+ assumption, then your real answers, then the kickoff
  corrections. That's why `net.osi_tcpip` (A+ material that you missed) starts as *learning*.
- This function never touches the database. A function like this is called **pure**: same inputs, same
  answer, every time. That makes it easy to test: `tests/test_placement.py` checks each layer on its own.

**4. The CSRF guard (`backend/app/security.py`)**
```python
if content_type != "application/json":
    await _refuse(send, 415, "Writes must send JSON (Content-Type: application/json)")
elif origin is not None and origin not in self.allowed_origins:
    await _refuse(send, 403, "Request came from another site")
```
- It only runs for requests that change things (POST, PUT, PATCH, DELETE).
- **Rule 1:** a plain HTML form on another website can only send form-style data. To send JSON to
  another site, a page's script must first ask the browser for permission. That check is called a
  CORS preflight, and Kindling never grants it. So a forged JSON request never leaves the browser.
- **Rule 2:** browsers label requests with the page they came from (the `Origin` header). Only
  Kindling's own two addresses are accepted.

## Security angle
- **SQL injection** (Security+: application attacks). If code glued your input straight into a SQL
  command, a "topic id" like `x'; DROP TABLE mastery;--` could end the command and start a new one.
  SQLAlchemy always sends values separately from the command (**parameterized queries**), so input is
  only ever data. On top of that, topic ids must match a strict pattern and exist in the KB. A test sends
  that exact string and checks the table survives.
- **Least privilege on files** (Linux permissions). The database file is created as `600` (only you can
  read or write it) inside a `700` folder. It's created that way from the start, so there's never a
  moment when it's readable by others. Looser permissions get tightened at startup, and a symlink in
  place of the database is refused.
- **CSRF**, covered above. Tests send a hidden-form style request (refused, 415) and a request from
  a foreign site (refused, 403).
- **Stored XSS check.** A note like `<script>alert(1)</script>` is saved as-is, but React shows it as
  text, never as HTML. It was tried in a real browser during this phase: it showed up as harmless text.

## Try it
1. Start fresh: `make db-reset` (it backs up first), then `make api`. Watch for the line
   `kindling: imported placement results from 2026-12-10: 82 topics`.
2. Check the file's permissions: `stat -c '%a %n' data data/kindling.sqlite`.
   *Expected:* `700 data` and `600 data/kindling.sqlite`.
3. Ask the database directly, in plain SQL:
   `sqlite3 data/kindling.sqlite "SELECT state, COUNT(*) FROM mastery GROUP BY state;"`
   *Expected:* a count per state, matching the Progress page totals (topics with no row are "Not started").
4. Play attacker. Send what a hidden form would send:
   `curl -i -X POST -d 'topic_id=net.subnetting&minutes=30' http://127.0.0.1:8000/api/activity`
   *Expected:* `HTTP/1.1 415`. Now add `-H 'Content-Type: application/json' -H 'Origin: https://evil.example'`
   and send JSON with `-d '{"topic_id":"net.subnetting","minutes":30}'`. *Expected:* `403`.
   *Hint:* drop the `Origin` header and it's accepted (201), because curl isn't a browser and isn't
   tricked into anything. The guard defends against *web pages*, not against programs you run yourself.

## Check yourself
1. Why does the placement import run inside a single transaction?
2. What does a migration file do, and how does the database know which ones it has already had?
3. Why can't a hidden HTML form on another website change your Kindling progress?
4. What does mode `600` on `data/kindling.sqlite` mean, in plain words?
5. A topic id like `x'; DROP TABLE mastery;--` arrives in a request. Name two things that stop it.

(These questions are also in `kb/quizzes/build.phase2_progress_db.yaml`.)
