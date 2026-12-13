---
id: lesson.web_python_basics.part2
topic: web.python_basics
part: 2
title: "Collections, decisions and loops"
est_minutes: 35
sources:
  - https://docs.python.org/3/tutorial/controlflow.html
  - https://docs.python.org/3/tutorial/datastructures.html
---

## Learn
Part 1 was single values. Real programs juggle many values at once and make decisions about them.

### Four containers
| Type | Looks like | Ordered? | Changeable? | Good for |
| --- | --- | --- | --- | --- |
| `list` | `[3, 1, 2]` | yes | yes | a sequence you add to: today's review cards |
| `tuple` | `(3, 1, 2)` | yes | no | a fixed bundle: a (card, question) pair |
| `dict` | `{"again": 1, "good": 3}` | yes (insertion order) | yes | look-ups by key: topic id to mastery state |
| `set` | `{1, 2, 3}` | no | yes | membership and no duplicates: lessons you've ticked |

- Lists and tuples are **indexed** from 0: `xs[0]` is the first item, `xs[-1]` the last.
- A dict maps **keys** to **values**: `mastery["net.subnetting"]`. A missing key with `[]` is an
  error (`KeyError`); `mastery.get("net.subnetting", "unknown")` returns a default instead.
- `x in collection` asks "is it there?". On a set or dict that check is instant even with millions of
  items; on a list Python has to walk the whole list.

### Decisions: if / elif / else
```python
if score >= 0.8:
    state = "tested_out"
elif score >= 0.5:
    state = "learning"
else:
    state = "unknown"
```
The **indentation** (4 spaces) is not decoration: it is how Python knows which lines belong to the
`if`. The colon `:` opens a block. `and`, `or` and `not` combine conditions.

### Loops
- `for item in collection:` runs the block once per item.
- `for n in range(1, 6):` counts 1, 2, 3, 4, 5 (the end number is *excluded*).
- `while condition:` repeats until the condition goes false. Make sure something changes, or it loops
  forever.
- `break` leaves a loop early; `continue` skips to the next item.

### Comprehensions: a loop in one line
```python
evens_squared = [x * x for x in range(1, 7) if x % 2 == 0]   # [4, 16, 36]
not_done = {n for n in range(1, 6) if n not in {2, 4}}        # {1, 3, 5}
```
Read it as "give me `x * x` for each `x` in the range, keeping only the even ones". Square brackets
make a list, curly braces a set (or a dict with `key: value`).

Useful built-ins that work on any collection: `len()`, `sum()`, `max()`, `min()`, `sorted()`, and
`next(...)`, which takes the *first* item a comprehension-like expression produces (or a default).

**Analogy (IT support):** a list is the ticket queue (order matters, tickets get added), a dict is the
asset register (look up a laptop by its asset tag), a set is the list of approved software (you only
ask "is it on there?"), and a tuple is a sealed ticket record. A `for` loop is working the queue one
ticket at a time; an `if` is your triage rule.

## Example: which Assimil lesson is next?
`backend/app/services/courses.py` decides your next outside-course lesson. Simplified:
```python
def active_limit(course, passive):
    start = course.active_wave_from
    if start is None or start not in passive:
        return 0
    if all(n in passive for n in range(1, course.lessons + 1)):
        return course.lessons  # passive wave finished: catch up to the end
    lag = start - 1
    return max(0, max(passive) - lag)
```
Trace it with a 100-lesson course, `active_wave_from = 50`, and `passive = {1, 2, ..., 55}` (a set of
the lessons you've ticked):
1. `start` is 50. It isn't `None`, and 50 **is** in the set, so we carry on.
2. `all(...)` asks "is every lesson 1 to 100 ticked?". `range(1, 101)` because the end is excluded.
   Lesson 56 isn't, so no.
3. `lag = 49`. `max(passive)` is 55. `55 - 49 = 6`. `max(0, 6)` is 6.

So you may now do active-wave lessons up to 6. Then `state()` in the same file finds the first one you
haven't done with
`next((n for n in range(1, limit + 1) if n not in active), None)`: walk 1, 2, 3 ... and stop at the
first number not in the `active` set, or give `None` if there isn't one. Sets are the right container
here: ticked lessons have no duplicates and the code only asks "is n in it?".

## Practice
1. `tickets = ["printer", "vpn", "wifi"]`. What is `tickets[0]`, and what is `tickets[-1]`?
2. `mastery = {"net.wireless": "practiced"}`. What does `mastery.get("net.dns", "unknown")` give?
3. Which numbers does `range(3, 7)` produce?
4. What does `[x * 2 for x in [1, 2, 3, 4] if x > 2]` give?
5. In the example above, with `passive = {1, ..., 60}` and the same course, what is `active_limit`?
6. Which container would you use to store "lessons I've ticked", and why?

*Answers:* `"printer"` and `"wifi"` · `"unknown"` · 3, 4, 5, 6 · `[6, 8]` · `11` (60 − 49) · a set: no duplicates, and "is lesson n ticked?" is an instant membership check.

## Apply it
In the REPL (`cd ~/Projects/kindling`, `nix develop`, `cd backend`, `uv run python`), model your own
pantry or a ticket queue:
1. Make a dict `pantry = {"flour": 2, "eggs": 0, "salt": 1}` (item to how many you have).
2. Write a `for` loop that prints each item with `0` as `f"Buy {item}"`. Hint:
   `for item, count in pantry.items():`.
3. Rewrite it as a list comprehension that builds the shopping list instead of printing it.
4. Bonus: load Kindling's real topics and count them per field:
   `import yaml`, then `topics = yaml.safe_load(open("../kb/topics/tech.yaml"))`, then build a dict of
   counts with a loop and `counts[t["field"]] = counts.get(t["field"], 0) + 1`.

## Bridges
SQL (web.databases_sql) thinks in the same shapes: a query result is a list of rows, and a `WHERE`
clause is an `if` filter. In linux.shell_scripting, Bash `for` loops and `if` tests do the same jobs
with fussier syntax, and in security work, sets of known-bad hashes or IPs are a classic use of fast
membership checks.

## Summary
- list (ordered, changeable), tuple (fixed), dict (key to value), set (unique, fast `in`).
- `if / elif / else` decide; indentation defines the block.
- `for` walks a collection or a `range` (end excluded); `while` repeats until a condition fails.
- Comprehensions build a list, set or dict from a loop and a filter in one line.
- Kindling's course tracker uses sets, `range`, `all`, `max` and `next` to pick your next lesson.
