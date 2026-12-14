---
id: lesson.web_databases_sql.part1
topic: web.databases_sql
part: 1
title: "Tables, types and constraints: designing a table in SQL and in SQLAlchemy"
est_minutes: 35
sources:
  - https://www.sqlite.org/lang_createtable.html
  - https://www.sqlite.org/datatype3.html
  - https://www.sqlite.org/stricttables.html
  - https://docs.sqlalchemy.org/en/20/orm/quickstart.html
  - https://www.sqlite.org/cli.html
---

## Learn
Your placement check says you already know some SQL, so this part moves quickly through the basics and
spends its time on what trips people up: how SQLite treats types, why constraints matter, and how the
same table looks as plain SQL and as Python (the **ORM**, object-relational mapper: a library that
turns Python classes into tables and Python calls into SQL. Kindling uses SQLAlchemy).

### The vocabulary
- A **database** holds **tables**. A table has **columns** (fixed, named, typed) and **rows** (records).
- The **primary key** is the column (or columns) that uniquely identifies a row. It can't repeat.
- **SQLite** keeps the whole database in one file (`data/kindling.sqlite`). There's no separate server
  process: the app opens the file directly.

### SQLite's types are relaxed, unless you say otherwise
SQLite stores every value as one of five **storage classes**: `NULL`, `INTEGER`, `REAL` (decimal
number), `TEXT`, `BLOB` (raw bytes). The type you write in `CREATE TABLE` is only a preference
(SQLite calls it **type affinity**). In an ordinary table:

```sql
CREATE TABLE t (n INTEGER, s VARCHAR(3));
INSERT INTO t VALUES ('abc', 'toolongtext');   -- accepted!
SELECT n, typeof(n), s FROM t;                 -- abc|text|toolongtext
```

SQLite tried to turn `'abc'` into an integer, couldn't, and stored it as text. It also ignored the
`(3)` length limit entirely. A **STRICT** table (add the word `STRICT` after the closing parenthesis)
refuses the wrong type: `cannot store TEXT value in INTEGER column`. Dates have no storage class of
their own either: SQLAlchemy stores Kindling's timestamps as text like `2026-12-11 01:39:26.143365`.

This is why Kindling doesn't trust column types alone. It checks input in the API (Pydantic) and again
with **constraints** in the table.

### Constraints: rules the database enforces itself
| Constraint | Rule | Kindling example |
| --- | --- | --- |
| `PRIMARY KEY` | unique, identifies the row | `mastery.topic_id`, `activity.id` |
| `NOT NULL` | a value is required | `activity.kind` |
| `UNIQUE` | no two rows share this (combination of) value(s) | `news_item.url`; `review_card (topic_id, question_id)` |
| `CHECK (...)` | any true/false rule | `rating IS NULL OR (rating >= 1 AND rating <= 5)` |
| `DEFAULT` | value used when none is given | (Kindling sets defaults in Python instead) |

Constraints are **defense in depth**: even a bug in the Python code can't store a rating of 9.

### The same table, two ways
SQLAlchemy model (`backend/app/db/models.py`, shortened):

```python
class Activity(Base):
    __tablename__ = "activity"
    __table_args__ = (
        CheckConstraint(_in("kind", ACTIVITY_KINDS), name="ck_activity_kind"),
        CheckConstraint("rating IS NULL OR (rating >= 1 AND rating <= 5)", name="ck_rating"),
    )
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    topic_id: Mapped[str] = mapped_column(String(72), index=True)
    kind: Mapped[str] = mapped_column(String(16))
    rating: Mapped[int | None] = mapped_column(Integer)
    note: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow, index=True)
```

And the SQL that SQLite actually holds (from `.schema activity`, shortened the same way):

```sql
CREATE TABLE activity (
    id INTEGER NOT NULL,
    topic_id VARCHAR(72) NOT NULL,
    kind VARCHAR(16) NOT NULL,
    rating INTEGER,
    note TEXT,
    created_at DATETIME NOT NULL,
    PRIMARY KEY (id),
    CONSTRAINT ck_activity_kind CHECK (kind IN ('lesson', 'quiz', 'review', 'apply', 'placement', 'manual', 'session')),
    CONSTRAINT ck_rating CHECK (rating IS NULL OR (rating >= 1 AND rating <= 5))
);
CREATE INDEX ix_activity_topic_id ON activity (topic_id);
```

Read them side by side: `Mapped[int | None]` became a column that allows NULL; `Mapped[str]` (no
`None`) became `NOT NULL`; `index=True` became a separate `CREATE INDEX` (part 2 explains indexes).
`default=utcnow` doesn't appear in the SQL at all: it's a *Python-side* default that SQLAlchemy fills
in when it inserts.

### The four basic statements, and parameters
| Plain SQL | SQLAlchemy (Kindling style) |
| --- | --- |
| `INSERT INTO activity (topic_id, kind, minutes) VALUES (?, ?, ?)` | `session.add(Activity(topic_id=..., kind="session", minutes=...))` |
| `SELECT * FROM mastery WHERE topic_id = ?` | `session.get(Mastery, topic_id)` |
| `UPDATE mastery SET state = ? WHERE topic_id = ?` | `row.state = body.state` (saved on commit) |
| `DELETE FROM phrase_card WHERE id = ?` | `session.delete(card)` |

The `?` marks are **parameters**: the SQL text and the values travel separately, so a value can never
be run as SQL. Building SQL with string formatting is how **SQL injection** happens:

```python
cur.execute(f"SELECT * FROM mastery WHERE topic_id = '{user_input}'")   # NEVER
cur.execute("SELECT * FROM mastery WHERE topic_id = ?", (user_input,))  # always
```

With the first line, `user_input = "x' OR '1'='1"` returns every row. The ORM always uses the second
form for you.

**Analogy (banking):** a table is a ledger with printed columns. The primary key is the transaction
number stamped on each line. Constraints are the bank's posting rules ("amount can't be negative",
"account number must exist") that the back office enforces even if a teller gets it wrong. Parameters
are the difference between a teller typing your amount into the amount field and letting you write
instructions directly into the ledger.

## Example: a constraint doing its job
On a practice copy of Kindling's database (never the live one):

```sql
INSERT INTO activity (topic_id, kind, created_at) VALUES ('web.fastapi', 'nap', '2026-12-13');
-- Error: CHECK constraint failed: ck_activity_kind
```

`nap` isn't in the allowed list, so SQLite refuses the whole row. The constraint has a **name**
(`ck_activity_kind`), which makes the error readable and, as part 3 shows, lets a migration find and
change that exact rule later.

## Practice
1. In a non-STRICT SQLite table, `INSERT INTO t (n) VALUES ('hello')` where `n` is `INTEGER`. Accepted
   or refused?
2. Which column in `Activity` may be left empty: `kind` or `note`? How can you tell from the Python?
3. Write a CHECK constraint that keeps `minutes` either empty or between 0 and 1440.
4. Write the plain SQL to change the state of topic `web.fastapi` to `practiced` in `mastery`, using
   parameters.
5. What's dangerous about `DELETE FROM phrase_card;`?
6. Which constraint stops the same news story URL being cached twice?

*Answers:* 1. accepted: it's stored as TEXT (a STRICT table would refuse it) · 2. `note`: its type is `Mapped[str | None]`; `kind` is `Mapped[str]`, so NOT NULL · 3. `CHECK (minutes IS NULL OR (minutes >= 0 AND minutes <= 1440))` · 4. `UPDATE mastery SET state = ? WHERE topic_id = ?` with values `('practiced', 'web.fastapi')` · 5. no WHERE: it deletes every row in the table · 6. `UNIQUE` on `news_item.url`

## Apply it
Make a private practice copy of your own Kindling database and explore it. From `~/Projects/kindling`
inside `nix develop` (which provides `sqlite3`):

```sh
umask 077 && mkdir -p ~/sql-lab
sqlite3 data/kindling.sqlite ".backup $HOME/sql-lab/kindling-copy.sqlite"
sqlite3 ~/sql-lab/kindling-copy.sqlite
```

`.backup` copies safely even while the app is running. `umask 077` keeps the copy owner-only, like the
original: it's your personal learning history. Then, at the `sqlite>` prompt:

1. `.headers on` and `.mode column`, then `.tables`.
2. `.schema mastery` and match each line to the `Mastery` class in `backend/app/db/models.py`.
3. `SELECT topic_id, state, source FROM mastery WHERE topic_id LIKE 'web.%';`
4. Try to break a rule: `UPDATE mastery SET confidence = 2 WHERE topic_id = 'web.fastapi';` and read
   the error.
5. Create your own STRICT table and prove it refuses bad types:
   `CREATE TABLE pantry (id INTEGER PRIMARY KEY, name TEXT NOT NULL, grams INTEGER CHECK (grams >= 0)) STRICT;`
   then try inserting `'lots'` as grams. `.quit` when done.

## Bridges
Constraints and parameters are the database half of sec.appsec_owasp (injection is a perennial top
risk), and the owner-only file copy repeats linux.permissions. Ledgers with posting rules are exactly
how banks keep books, which links this to fin.banking_system.

## Summary
- Tables have typed columns and a primary key; SQLite keeps everything in one file.
- SQLite's column types are preferences (type affinity) unless the table is STRICT; length limits like `VARCHAR(72)` are ignored.
- Constraints (NOT NULL, UNIQUE, CHECK) make the database refuse bad data even if the code has a bug.
- A SQLAlchemy model maps to `CREATE TABLE`: `Mapped[X | None]` allows NULL, `index=True` adds an index.
- Always use parameters (`?`), never string formatting; the ORM does this for you.
