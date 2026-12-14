---
id: lesson.web_databases_sql.part2
topic: web.databases_sql
part: 2
title: "Asking questions: filtering, grouping, joins and indexes"
est_minutes: 40
sources:
  - https://www.sqlite.org/lang_select.html
  - https://www.sqlite.org/lang_aggfunc.html
  - https://www.sqlite.org/foreignkeys.html
  - https://www.sqlite.org/queryplanner.html
  - https://www.sqlite.org/eqp.html
  - https://docs.sqlalchemy.org/en/20/tutorial/data_select.html
---

## Learn
Part 1 built tables. This part is about getting answers out of them: "how many stories mention each
topic?", "what's due for review?", "which stories have no tags?".

### The shape of a SELECT
```sql
SELECT   columns or calculations
FROM     table (plus any JOINs)
WHERE    filter rows
GROUP BY bundle rows into groups
HAVING   filter groups
ORDER BY sort
LIMIT    how many  OFFSET  how many to skip
```

You *write* it in that order, but the database *works* in roughly this order: FROM → WHERE → GROUP BY
→ HAVING → SELECT → ORDER BY → LIMIT. That explains a classic mistake: you can't use `WHERE COUNT(*) > 5`,
because WHERE runs before any counting happens. Filtering on a count is HAVING's job.

### Filtering with WHERE
- Comparisons: `=`, `<>` (not equal), `<`, `>=`, `BETWEEN 1 AND 5`, `IN ('a', 'b')`.
- Combine with `AND`, `OR`, `NOT`, and parentheses.
- **NULL is "unknown", not a value.** `minutes = NULL` is never true (even `NULL = NULL` gives NULL).
  Use `minutes IS NULL` / `IS NOT NULL`.
- `LIKE` matches patterns: `%` = any run of characters, `_` = exactly one. `topic_id LIKE 'web.%'`
  finds every web topic. If the user's search text may itself contain `%` or `_`, escape them, as
  Kindling's phrase search does (`backend/app/api/phrases.py`), so searching `50%` means the text "50%".

### Aggregates and GROUP BY
**Aggregate functions** squeeze many rows into one value: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`.
`GROUP BY` makes one result row per group. On a copy of a real Kindling database:

```sql
SELECT COUNT(*), COUNT(minutes), SUM(minutes) FROM activity;
-- 86|2|2
```

`COUNT(*)` counts rows (86); `COUNT(minutes)` counts only rows where `minutes` isn't NULL (2), because
the placement import logged rows with no minutes. Aggregates other than `COUNT(*)` skip NULLs: easy to
misread if you forget.

### Relationships and foreign keys
Some tables point at others. Kindling's news has two tables: `news_item` (one row per story) and
`news_tag` (one row per story-topic pair). A story can mention many topics:

```python
class NewsTag(Base):
    __tablename__ = "news_tag"
    news_id: Mapped[int] = mapped_column(
        ForeignKey("news_item.id", ondelete="CASCADE"), primary_key=True
    )
    topic_id: Mapped[str] = mapped_column(String(72), primary_key=True, index=True)
```

```sql
-- what SQLite holds (from .schema news_tag)
FOREIGN KEY(news_id) REFERENCES news_item (id) ON DELETE CASCADE
```

A **foreign key** says "this value must exist as a primary key over there." `ON DELETE CASCADE` means
"delete a story and its tags go with it." Note the two-column primary key: the *pair*
`(news_id, topic_id)` must be unique, so a story can't be tagged with the same topic twice.

**SQLite gotcha:** foreign key enforcement is **off by default**, per connection. Kindling switches it
on every time it connects (`PRAGMA foreign_keys = ON` in `backend/app/db/session.py`). If you open the
file in the `sqlite3` shell, `PRAGMA foreign_keys;` shows `0` until you turn it on yourself.

### JOINs: combining tables
| Join | Returns |
| --- | --- |
| `JOIN` (inner) | only rows that match on both sides |
| `LEFT JOIN` | every row from the left table; NULLs where the right side has no match |

```sql
-- stories per topic, only topics with 5 or more
SELECT t.topic_id, COUNT(*) AS stories
FROM news_tag AS t
JOIN news_item AS n ON n.id = t.news_id
GROUP BY t.topic_id
HAVING COUNT(*) >= 5
ORDER BY stories DESC
LIMIT 5;

-- stories with no tag at all
SELECT COUNT(*) FROM news_item AS n
LEFT JOIN news_tag AS t ON t.news_id = n.id
WHERE t.news_id IS NULL;
```

`AS t` gives a table a short **alias**. The LEFT JOIN trick (keep everything, then look for the NULLs)
is the standard way to find "rows with nothing attached."

### Indexes: the difference between SEARCH and SCAN
An **index** is a sorted copy of one or more columns with pointers back to the rows, so the database can
jump straight to matches instead of reading the whole table. `EXPLAIN QUERY PLAN` shows which happens:

```text
EXPLAIN QUERY PLAN SELECT * FROM activity WHERE topic_id = 'web.fastapi';
`--SEARCH activity USING INDEX ix_activity_topic_id (topic_id=?)

EXPLAIN QUERY PLAN SELECT * FROM activity WHERE note LIKE '%x%';
`--SCAN activity
```

**SEARCH** = used an index; **SCAN** = read every row. `index=True` on `Activity.topic_id` created
`ix_activity_topic_id`. A `LIKE` starting with `%` can't use a normal index (there's no fixed start to
look up). Indexes aren't free: each one takes space and slows every INSERT and UPDATE a little, so you
add them for columns you filter or sort on often, not for everything.

### The ORM versions
SQLAlchemy builds the same statements from Python:

```python
# WHERE + ORDER BY + LIMIT  (backend/app/api/phrases.py, due_phrases)
select(PhraseCard).where(PhraseCard.due_at <= now).order_by(PhraseCard.due_at, PhraseCard.id).limit(limit)

# COUNT with a filter
select(func.count(PhraseCard.id)).where(PhraseCard.due_at <= now)

# a subquery instead of a join  (backend/app/api/news.py)
q.where(NewsItem.id.in_(select(NewsTag.news_id).where(NewsTag.topic_id == topic)))

# the "stories per topic" join, written with the ORM
select(NewsTag.topic_id, func.count().label("stories"))
    .join(NewsItem, NewsItem.id == NewsTag.news_id)
    .group_by(NewsTag.topic_id)
    .having(func.count() >= 5)
    .order_by(desc("stories"))
    .limit(5)
```

The method names mirror the SQL keywords, so reading one teaches you the other.

**Analogy (banking):** a statement is a query. WHERE picks your account's lines; GROUP BY with SUM
gives monthly totals by category; HAVING keeps only categories over $200; a JOIN matches each card
transaction to the merchant table to show the store name. An index is the account-number tab on a
filing cabinet: the clerk goes straight to your folder instead of flipping through every customer's.

## Example: "what did I study this week?"
Goal: minutes and sessions per topic since Monday, most time first, from the activity log.

```sql
SELECT topic_id,
       COUNT(*)      AS sessions,
       SUM(minutes)  AS minutes,
       ROUND(AVG(rating), 1) AS avg_rating
FROM activity
WHERE kind = 'session' AND created_at >= '2026-12-07'
GROUP BY topic_id
ORDER BY minutes DESC;
```

Walk it in the database's order: FROM `activity` → WHERE keeps only logged sessions since 7 December
(timestamps are text like `2026-12-11 01:39:26`, and that format sorts correctly as text) → GROUP BY
makes one bucket per topic → SELECT counts, sums and averages each bucket (`AVG` skips sessions with
no rating) → ORDER BY puts the biggest time first. On a copy of the database, `EXPLAIN QUERY PLAN` showed SQLite walking
the `topic_id` index (`SCAN activity USING INDEX ix_activity_topic_id`), which hands it rows already
grouped by topic, plus a temporary sort for the ORDER BY. The planner weighs its options; your job is
to read what it chose.

## Practice
1. Why is `SELECT * FROM activity WHERE rating = NULL` always empty? Fix it.
2. Write SQL for: the number of mastery rows in each state, biggest group first.
3. Your query has `WHERE COUNT(*) > 3` and fails. What should it use instead?
4. `news_item` has 300 rows, 120 with at least one tag. How many rows does
   `SELECT COUNT(*) FROM news_item n LEFT JOIN news_tag t ON t.news_id = n.id WHERE t.news_id IS NULL` return
   as its count?
5. `EXPLAIN QUERY PLAN` says `SCAN phrase_card` for `WHERE front LIKE '%hola%'`. Would an index on
   `front` change that? Why?
6. You open the database in the `sqlite3` shell and delete a story. Its tags remain. What did you forget?

*Answers:* 1. NULL never equals anything; use `WHERE rating IS NULL` · 2. `SELECT state, COUNT(*) FROM mastery GROUP BY state ORDER BY COUNT(*) DESC;` · 3. `HAVING COUNT(*) > 3` (after a GROUP BY) · 4. 180: 300 stories minus the 120 that have tags · 5. no: a pattern starting with `%` has no fixed beginning to look up, so it still reads every row · 6. `PRAGMA foreign_keys = ON;` (enforcement, including ON DELETE CASCADE, is off by default for each new connection)

## Apply it
Open your practice copy from part 1 (`sqlite3 ~/sql-lab/kindling-copy.sqlite`; make a fresh copy the
same way if you like newer data). Then:

1. `.headers on` and `.mode column`. Run `PRAGMA foreign_keys;` and note the 0.
2. Count your mastery states by field: `SELECT substr(topic_id, 1, instr(topic_id, '.') - 1) AS field,
   state, COUNT(*) FROM mastery GROUP BY field, state ORDER BY field;`. Which field has the most
   `learning` topics?
3. Run the "stories per topic" JOIN above. Then the LEFT JOIN for untagged stories.
4. Prefix each with `EXPLAIN QUERY PLAN` and find every SEARCH and SCAN.
5. Watch the planner choose: `EXPLAIN QUERY PLAN SELECT * FROM news_item WHERE source_id = 'x' AND lang = 'es';`,
   then `CREATE INDEX ix_test ON news_item (lang);` on the copy and run the plan again. Did SQLite
   switch indexes or keep its first choice? (Either is fine: the point is learning to read the plan.)

## Bridges
Reading query plans is the same skill as reading a SIEM's search performance in security operations
(sec.network_defense, CySA+ territory): log searches are queries over huge tables. GROUP BY and HAVING
are also how you'd total spending by category in personal finance (fin.personal_finance).

## Summary
- SELECT runs as FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT; filter groups with HAVING.
- NULL means unknown: test it with `IS NULL`; most aggregates skip NULLs.
- Foreign keys link tables; SQLite only enforces them after `PRAGMA foreign_keys = ON`, which Kindling sets on every connection.
- JOIN keeps matches only; LEFT JOIN keeps every left row, which finds "rows with nothing attached".
- Indexes turn a SCAN into a SEARCH; check with `EXPLAIN QUERY PLAN`, and add them only where you filter or sort often.
