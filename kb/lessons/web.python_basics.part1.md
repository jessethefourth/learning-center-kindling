---
id: lesson.web_python_basics.part1
topic: web.python_basics
part: 1
title: "Values, variables and types: Python's raw ingredients"
est_minutes: 35
sources:
  - https://docs.python.org/3/tutorial/introduction.html
  - https://docs.python.org/3/library/stdtypes.html
---

## Learn
Python is a programming language you can read almost like English. A Python **program** (or
**script**) is a text file ending in `.py` that the Python **interpreter** reads top to bottom and
carries out one line at a time. Kindling's whole back end (the part that grades quizzes, schedules
reviews and picks your next topic) is Python, in `backend/app/`.

### Two ways to run Python
- **The REPL** (read-eval-print loop): type `python3` and you get a `>>>` prompt. Type a line, press
  Enter, see the result. Great for trying things.
- **A script:** save lines in `hello.py`, then run `python3 hello.py`.

### Values and types
Every piece of data is a **value**, and every value has a **type** that decides what you can do with it.

| Type | What it holds | Examples |
| --- | --- | --- |
| `int` | whole numbers | `30`, `-2`, `1_000_000` (underscores are just for readability) |
| `float` | numbers with a decimal point | `0.8`, `3.5` |
| `str` | text ("string" of characters) | `"good"`, `'again'` |
| `bool` | true or false | `True`, `False` |
| `None` | "nothing here" | `None` |

`type(0.8)` tells you a value's type. Types matter: `3 + 4` is `7`, but `"3" + "4"` is `"34"` (gluing
text together), and `"3" + 4` is an error, because Python won't guess whether you meant math or text.

### Variables
A **variable** is a name stuck on a value with `=`:
```python
session_minutes = 30
pass_mark = 0.8
```
Read `=` as "now refers to", not "equals". `session_minutes = session_minutes + 10` is fine: work out
the right side, then move the label. Names use lowercase with underscores (`due_at`, not `DueAt`).
A name in ALL_CAPS is a **constant** by convention: a value the program treats as fixed.

### Arithmetic and comparisons
`+ - *` work as expected. `/` always gives a float (`7 / 2` is `3.5`), `//` drops the remainder
(`7 // 2` is `3`), `%` gives the remainder (`7 % 2` is `1`) and `**` is a power (`2**15` is `32768`).
Comparisons (`==`, `!=`, `<`, `>=` ...) give a `bool`. Note `==` compares and `=` assigns.

### Strings and f-strings
Strings come with built-in **methods**, actions you call with a dot:
`"Hola".lower()` gives `"hola"`, `"  /26 ".strip()` gives `"/26"`, `"a b  c".split()` gives
the list `["a", "b", "c"]`. An **f-string** drops values into text: `f"Score: {9/11:.0%}"`
gives `"Score: 82%"`.

### Truthiness
`if` checks treat some values as false: `0`, `0.0`, `""` (empty text), `[]` (empty list) and `None`.
Everything else counts as true, including the string `"0"`.

**Analogy (kitchen):** types are like ingredient categories. You can add flour to flour (numbers add
up) or line up garnishes on a plate (strings join), but "add 3 eggs to the word *eggs*" makes no sense,
so Python stops you instead of guessing. A variable is the label on the deli container: the tape says
`stock`, and you can relabel or refill the container without changing the recipe.

## Example: Kindling's short-answer check
Open `backend/app/services/quizzes.py`. Near the top:
```python
PASS_MARK = 0.8  # 80% or more on a test-out marks the topic `tested_out`


def normalize(text: str) -> str:
    """Compare short answers ignoring case and extra spaces: ' /26 ' matches '/26'."""
    return " ".join(text.casefold().split())
```
Line by line:
1. `PASS_MARK = 0.8` is a constant (ALL_CAPS) holding a float. The `#` starts a **comment**: Python
   ignores everything after it; it's a note for humans.
2. `normalize` takes some text. Ignore `def` and `-> str` for now (functions are part 3).
3. `text.casefold()` lowercases it (a stronger `lower()` that also handles some non-English letters).
   `" /26 "` stays `" /26 "`.
4. `.split()` with no argument breaks on any run of spaces and throws the empty bits away:
   `["/26"]`.
5. `" ".join([...])` glues the pieces back together with single spaces: `"/26"`.

So `"  Sudo   Apt "` becomes `"sudo apt"`, which is why a typed answer with stray spaces or capitals
still gets marked right. Another constant file, `backend/app/services/today.py`, holds
`REVIEW_SHARE = 0.35`: in a 30-minute session, reviews get up to `0.35 * 30`, which is `10.5` minutes.

## Practice
1. What does `type(30)` give, and what does `type("30")` give?
2. What is `17 // 5`, and what is `17 % 5`?
3. What does `"Good".casefold() == "good"` give?
4. What does `" ".join("  Mise   en place ".casefold().split())` give?
5. `minutes = 40`, then `minutes = minutes - 10`. What is `minutes` now?
6. Is the string `"0"` treated as true or false by `if`?

*Answers:* `int`, then `str` · `3` and `2` (5 goes into 17 three times, with 2 left over) · `True` · `"mise en place"` · `30` · true (only the empty string `""` is false).

## Apply it
Open a terminal and start the REPL with Kindling's own environment: `cd ~/Projects/kindling`,
`nix develop`, then `cd backend` and `uv run python`. Then:
1. Type `from app.services.quizzes import normalize, PASS_MARK` and try `normalize("  SSH   Port 22 ")`.
2. Work out a quiz score: `correct = 9`, `total = 11`, `score = correct / total`, then
   `score >= PASS_MARK` and `f"{score:.0%}"`.
3. Try `"3" + 4` on purpose and read the `TypeError` message: learning to read error messages is half
   of programming.
Type `exit()` to leave.

## Bridges
Every later web topic builds on this: FastAPI (web.fastapi) is Python, and pytest tests (web.testing)
are Python functions. On the security side, "never let types guess" is the same instinct behind input
validation in sec.appsec_owasp, and the Bash variables in linux.shell_scripting will feel familiar.

## Summary
- A Python script is a `.py` file the interpreter runs top to bottom; the REPL runs one line at a time.
- Values have types (`int`, `float`, `str`, `bool`, `None`) and Python refuses to mix them by guessing.
- `=` sticks a name on a value; ALL_CAPS names are constants by convention.
- `/` gives a float, `//` a whole-number quotient, `%` the remainder; `==` compares.
- String methods (`strip`, `split`, `join`, `casefold`) and f-strings do most everyday text work.
