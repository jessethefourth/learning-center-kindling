---
id: lesson.web_python_basics.part3
topic: web.python_basics
part: 3
title: "Functions, type hints and dataclasses"
est_minutes: 35
sources:
  - https://docs.python.org/3/tutorial/controlflow.html#defining-functions
  - https://docs.python.org/3/library/dataclasses.html
  - https://docs.python.org/3/library/typing.html
---

## Learn
A **function** is a named, reusable recipe: it takes **inputs** (parameters), does some work and hands
back an **output** (the return value). Instead of copying the same ten lines in five places, you write
them once and call the function five times. Fix a bug there, and it's fixed everywhere.

### Defining and calling
```python
def minutes_for_reviews(session_minutes: int, share: float = 0.35) -> float:
    """How many minutes of a session go to reviews."""
    return session_minutes * share


minutes_for_reviews(30)              # 10.5  (share uses its default)
minutes_for_reviews(60, share=0.5)   # 30.0  (passed by name: a "keyword argument")
```
- `def` starts the function, then its name and its **parameters** in brackets.
- `share: float = 0.35` gives a **default**: callers can leave it out.
- The triple-quoted string right under `def` is the **docstring**: a description that editors show
  when you hover over the name.
- `return` hands the result back and ends the function. With no `return`, a function gives `None`.
- Variables made inside a function are **local**: they vanish when it returns and can't clash with
  names elsewhere.

### Type hints
`session_minutes: int` and `-> float` are **type hints**: labels saying what goes in and what comes
out. Python itself doesn't enforce them when the code runs. Tools do: Kindling's editor and linters
read them, and the web framework (FastAPI, built on Pydantic) uses them to *validate* incoming data.
Common hints: `str`, `int`, `list[str]`, `dict[str, int]`, `str | None` ("a string or nothing").

### Pure functions
A **pure** function's answer depends only on its inputs, and it changes nothing outside itself (no
database, no clock, no files). Same inputs, same output, every time. That makes it easy to test with
tiny hand-made examples. Kindling's recommender, Today screen, course tracker and quiz grader are all
written this way on purpose (each file's docstring says so).

### Dataclasses: a record with named fields
When a function needs to return several related values, bundle them in a **dataclass**:
```python
from dataclasses import dataclass


@dataclass
class QuizResult:
    score: float  # 0-1
    correct: int
    total: int
```
`@dataclass` (a **decorator**: a line starting with `@` that adds behaviour to what follows) writes the
boring setup code for you, so `QuizResult(score=0.9, correct=9, total=10)` just works and
`result.correct` reads a field. `@dataclass(frozen=True)` makes the record read-only once created.
A **class** is the general idea behind this: a blueprint for objects that carry data and their own
functions (called **methods**).

**Analogy (banking):** a function is a standard teller procedure, such as "process a deposit": the
inputs are the account and amount, the output is a receipt, and every teller follows the same steps. A
dataclass is the receipt form itself: fixed, labelled boxes, so nobody has to guess which number is
the balance.

## Example: grading a quiz
`backend/app/services/quizzes.py` grades every quiz you take:
```python
def grade(quiz: Quiz, answers: dict[str, Answer]) -> QuizResult:
    results = [
        QuestionResult(
            q.id, is_correct(q, answers.get(q.id)), answers.get(q.id), q.answer, q.explanation
        )
        for q in quiz.questions
    ]
    right = sum(r.correct for r in results)
    return QuizResult(
        score=right / len(results), correct=right, total=len(results), results=results
    )
```
1. Inputs: the quiz from the knowledge base, and your answers as a dict of question id to what you chose.
2. A list comprehension (part 2) builds one `QuestionResult` per question. It calls another small
   function, `is_correct`, so each job lives in one place. `answers.get(q.id)` gives `None` for a
   question you skipped, and `is_correct` returns `False` for `None`.
3. `sum(r.correct for r in results)`: each `r.correct` is `True` or `False`, and in Python `True`
   counts as 1 and `False` as 0, so the sum is the number right.
4. It returns a `QuizResult` dataclass. That class also has a `passed` **property** (a computed
   field): `self.score >= PASS_MARK`.

Worked numbers: 11 questions, 9 right. `score = 9 / 11 = 0.818...`, which is at least `0.8`, so
`passed` is `True`. With 10 questions and 8 right, `score = 0.8`: still a pass, because the test is
`>=`, not `>`.

Notice that `grade` never touches the database or the network. A test can hand it a tiny made-up quiz
and check the result, which is exactly what `backend/tests/` does.

## Practice
1. Given `def area(w, h=2): return w * h`, what do `area(3)` and `area(3, 4)` return?
2. What does a function return if it has no `return` line?
3. Does Python stop you at run time if you pass a `str` where the hint says `int`?
4. A quiz has 12 questions and you get 9 right. What is `score`, and is it a pass at `PASS_MARK = 0.8`?
5. What is `sum([True, False, True, True])`?
6. Why is a pure function easier to test than one that reads the clock?

*Answers:* `6` and `12` · `None` · no, hints aren't enforced by Python itself; linters, editors and libraries like Pydantic use them · `0.75`, not a pass · `3` · the same inputs always give the same output, so a test can feed fixed inputs and expect a fixed answer.

## Apply it
Write a small pure function for something you know well, then test it by hand in the REPL:
1. In a file `~/py-practice/tips.py`, write `def split_bill(total: float, people: int, tip: float = 0.2) -> float:`
   with a docstring, returning each person's share including the tip, rounded to cents with `round(x, 2)`.
2. Add a `@dataclass` called `Bill` with fields `total`, `people`, `tip`, and a second function that
   takes a `Bill` and calls `split_bill`.
3. Run `cd ~/py-practice && python3 -i tips.py` (the `-i` drops you into the REPL after the file
   runs, with your functions loaded) and try `split_bill(84.50, 3)`. Check one answer with a
   calculator.

## Bridges
FastAPI (web.fastapi) turns type hints into automatic request validation, so what you learned here
becomes a security control. Pure functions are what make automated tests (web.testing) cheap, and the
same idea, "same input, same output, no side effects", is why Nix (linux.nix_basics) builds are
reproducible.

## Summary
- `def name(params) -> type:` defines a function; `return` hands back a value (no `return` means `None`).
- Defaults and keyword arguments make calls short and readable.
- Type hints document inputs and outputs; tools and Pydantic use them, Python itself doesn't enforce them.
- Pure functions depend only on their inputs, which makes them easy to test.
- `@dataclass` builds a record with named fields; Kindling's quiz grader returns one.
