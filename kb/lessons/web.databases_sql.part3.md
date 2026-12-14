---
id: lesson.web_databases_sql.part3
topic: web.databases_sql
part: 3
title: "Changing data safely: transactions, upserts and migrations"
est_minutes: 40
sources:
  - https://www.sqlite.org/lang_transaction.html
  - https://www.sqlite.org/lang_upsert.html
  - https://www.sqlite.org/lang_altertable.html
  - https://alembic.sqlalchemy.org/en/latest/tutorial.html
  - https://alembic.sqlalchemy.org/en/latest/batch.html
  - https://alembic.sqlalchemy.org/en/latest/autogenerate.html
---

## Learn
Parts 1 and 2 were about the shape of the data and reading it. This part is about changing it without
ever leaving it half-changed: a single write that touches several rows (transactions), "insert or update"
in one step (upserts), and changing the *tables themselves* once real data lives in them (migrations).

### Transactions: all or nothing
A **transaction** groups statements so they succeed or fail as one unit.

```sql
BEGIN;
UPDATE mastery SET state = 'practiced', source = 'manual' WHERE topic_id = 'web.fastapi';
INSERT INTO activity (topic_id, kind, note, created_at)
     VALUES ('web.fastapi', 'manual', 'set to practiced', '2026-12-13 20:00:00');
COMMIT;      -- or ROLLBACK; to undo everything since BEGIN
```

If the INSERT fails (say a CHECK refuses it), a ROLLBACK means the UPDATE never happened either: no
state change without its log line. Without `BEGIN`, SQLite wraps **each statement** in its own
automatic transaction, which protects one statement but not a group.

Kindling wraps every write in one helper (`backend/app/db/session.py`):

```python
@contextmanager
def transaction(factory: sessionmaker[Session]) -> Iterator[Session]:
    with factory() as session, session.begin():
        yield session
```

Used like `with transaction(_db(request)) as session: ...`. If the block finishes, it commits; if any
exception escapes (including an `HTTPException` for a 404), it rolls back. The placement import writes
dozens of mastery rows, log lines and settings in one transaction, so a crash halfway leaves nothing
half-imported.

You'll also see `session.flush()` in Kindling's routes. **Flush** sends the pending SQL to the database
*inside* the open transaction (so, for example, a new row gets its `id`), but doesn't commit. Commit is
what makes it permanent.

### Upserts: insert, or update if it already exists
Setting a topic's state needs "create the row if missing, otherwise change it." Kindling does it the ORM
way in `set_progress` (`backend/app/api/progress.py`):

```python
row = session.get(Mastery, topic_id)
if row is None:
    row = Mastery(topic_id=topic_id)
    session.add(row)
row.state = body.state
```

Plain SQLite has a one-statement form, the **upsert**:

```sql
INSERT INTO mastery (topic_id, state, confidence, source, updated_at)
VALUES ('web.fastapi', 'practiced', 0.6, 'manual', '2026-12-13 20:00:00')
ON CONFLICT(topic_id) DO UPDATE SET
    state = excluded.state,
    source = excluded.source;
```

`ON CONFLICT(topic_id)` triggers when the primary key (or a UNIQUE column) already exists.
`excluded.state` means "the value you tried to insert." Columns you don't list in `SET` keep their old
values: in the statement above, an existing row keeps its old `confidence`.

### Migrations: changing tables that already hold data
Your Python models (`backend/app/db/models.py`) describe the tables you *want*. Your database file holds
the tables you *have*, full of your progress. A **migration** is a small, numbered script that changes
the second to match the first, exactly once, without losing data.

Kindling uses **Alembic** (SQLAlchemy's migration tool). Each file in `backend/migrations/versions/` has:

| Part | Purpose |
| --- | --- |
| `revision = "0004"` | this migration's id |
| `down_revision = "0003"` | the one it builds on (they form a chain) |
| `upgrade()` | the change, e.g. `op.create_table("phrase_card", ...)` |
| `downgrade()` | how to undo it, e.g. `op.drop_table("phrase_card")` |

The database remembers where it is in a one-row table, `alembic_version`. At startup, Kindling runs the
equivalent of `alembic upgrade head` (`run_migrations` in `session.py`): every migration after the
stored version runs, in order, inside a transaction. `uv run alembic history` lists the chain.

### Autogenerate writes a draft, not the answer
After you change a model, `uv run alembic revision --autogenerate -m "..."` compares the models to the
database and drafts a migration. Always read it. Alembic's documentation lists what it can't detect:
for example, a **renamed table or column comes out as "drop the old one, add a new one"**, which in a
real database means deleting the column's data. Unnamed constraints are another blind spot, which is one
reason every constraint in Kindling has a `name=`.

### SQLite's limited ALTER TABLE, and batch mode
SQLite's `ALTER TABLE` supports only a few changes: rename a table, rename a column, add a column, drop a
column. It can't edit a CHECK constraint in place. Alembic's answer is **batch mode** ("move and copy"):
create a new table with the change, copy the rows across with `INSERT ... SELECT`, drop the old table,
rename the new one. Migration `0002` uses it to allow `quiz` as a mastery source:

```python
with op.batch_alter_table("mastery") as batch:
    batch.drop_constraint("ck_mastery_source", type_="check")
    batch.create_check_constraint("ck_mastery_source", f"source IN ({sources})")
```

In plain SQL, batch mode does roughly this, inside the migration's transaction:

```sql
CREATE TABLE new_mastery ( ...same columns..., CONSTRAINT ck_mastery_source CHECK (source IN (...,'quiz')) );
INSERT INTO new_mastery SELECT * FROM mastery;
DROP TABLE mastery;
ALTER TABLE new_mastery RENAME TO mastery;
```

**Analogy (banking):** a transfer is a transaction: debit one account and credit the other, or neither.
A bank that debited you and crashed before crediting the payee would be out of business. An upsert is
"deposit into this account, opening it if it doesn't exist yet." A migration is the bank switching to a
new ledger format: a planned, numbered, signed-off change, with every existing balance carried over and a
written way back if it goes wrong.

## Example: reading migration 0002's downgrade
```python
def downgrade() -> None:
    op.execute("DELETE FROM mastery WHERE source = 'quiz'")
    _set_sources(OLD_SOURCES)
    op.drop_table("review_card")
```

Why delete rows first? The downgrade puts back the *old* CHECK rule, which doesn't allow `'quiz'`. Batch
mode copies every row into the new table, and any `'quiz'` row would fail the CHECK and abort the whole
migration. So the downgrade first removes the rows the old shape can't hold. That's a real trade-off:
going back loses the quiz-earned states, and the code says so plainly instead of hiding it. The order of
the three steps is also the reverse of `upgrade()`, like unstacking boxes.

## Practice
1. Two statements run without `BEGIN`. The second fails. Is the first one undone?
2. In Kindling, an `HTTPException(404)` is raised inside `with transaction(...)` after a row was
   added. Is the row saved?
3. What's the difference between `session.flush()` and a commit?
4. Write an upsert for `settings` (columns `key` primary key, `value`) that sets `weekly_hours` to `10`
   whether or not the row exists.
5. You rename the model column `note` to `comment` and run autogenerate. What does the draft probably do,
   and what's the risk?
6. Why does migration 0002 need batch mode instead of a plain `ALTER TABLE` on SQLite?

*Answers:* 1. no: each statement was its own automatic transaction, so the first is already committed · 2. no: the exception escapes the block and the whole transaction rolls back · 3. flush sends the SQL inside the open transaction (e.g. to get a new row's id); commit makes it permanent · 4. `INSERT INTO settings (key, value) VALUES ('weekly_hours', 10) ON CONFLICT(key) DO UPDATE SET value = excluded.value;` · 5. drop `note` and add `comment`, which deletes every existing note; edit it into a rename (`batch.alter_column("note", new_column_name="comment")`) · 6. SQLite's ALTER TABLE can't change a CHECK constraint, so the table has to be rebuilt ("move and copy")

## Apply it
On your practice copy (`sqlite3 ~/sql-lab/kindling-copy.sqlite`, never the live database):

1. `SELECT * FROM alembic_version;` shows which migration this copy has had. In another terminal, run
   `cd ~/Projects/kindling/backend && uv run alembic history` (inside `nix develop`) and find that number
   in the chain. If the copy is behind the head, the app hasn't been restarted since the last migration
   was added; it will catch up on its next start.
2. Feel a rollback: `BEGIN;` then `DELETE FROM activity;` then `SELECT COUNT(*) FROM activity;` (0!), then
   `ROLLBACK;` and count again. Everything is back.
3. Feel all-or-nothing: `BEGIN;` then a valid `UPDATE mastery SET state = 'practiced' WHERE topic_id = 'web.fastapi';`
   then an invalid `UPDATE mastery SET confidence = 2 WHERE topic_id = 'web.fastapi';` (read the CHECK error),
   then `ROLLBACK;`. In your own words: why would an app want the first change undone too?
4. Try the upsert from the Learn section twice, and check with `SELECT` that there's still exactly one
   `web.fastapi` row and its `confidence` didn't change.
5. Read `backend/migrations/versions/0004_courses_and_phrases.py` and write down, for each CHECK in
   `upgrade()`, which rule in `backend/app/db/models.py` it matches.

## Bridges
Transactions are why banks never lose half a transfer (fin.banking_system, fin.payments_rails), and
change-controlled migrations mirror change management in IT operations and security (sec.vuln_mgmt
patch windows, rollback plans). Build lesson "How the app remembers your progress" tells the story of
Kindling's first migration.

## Summary
- A transaction makes several statements all-or-nothing: `BEGIN` ... `COMMIT` or `ROLLBACK`; Kindling's `transaction()` helper does this for every write.
- Flush sends SQL inside the transaction; commit makes it permanent.
- `INSERT ... ON CONFLICT(key) DO UPDATE SET col = excluded.col` is SQLite's upsert.
- Migrations are numbered, chained scripts (upgrade and downgrade); `alembic_version` records where a database is.
- Review every autogenerated migration (renames look like drop + add), and use batch mode for SQLite changes ALTER TABLE can't do.
