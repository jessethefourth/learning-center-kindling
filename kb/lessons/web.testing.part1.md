---
id: lesson.web_testing.part1
topic: web.testing
part: 1
title: "Why test, and writing tests with pytest"
est_minutes: 40
sources:
  - https://docs.pytest.org/en/stable/how-to/fixtures.html
  - https://docs.pytest.org/en/stable/how-to/parametrize.html
---

## Learn
An **automated test** is a small program that runs your real code and checks the result. You write it
once, and it re-checks the code every time anything changes. Kindling runs hundreds of them with one
command, `make test`, before every commit.

**Analogy (security):** a test suite is a vulnerability scanner for your own behavior. You define what
"correct" looks like once, then re-scan after every change. A test that fails after a change is a
**regression** caught before it reaches production, the way a scan catches a config drift.

### Kinds of test
| Kind | What it checks | Kindling example |
| --- | --- | --- |
| **Unit** | One small function, in isolation, fast | `backend/tests/test_recommender.py` checks scoring math |
| **Integration** | Several parts working together (route + database) | `backend/tests/test_api_progress.py` calls the real API with a real (temporary) database |
| **End-to-end** | The whole app through a real browser | Kindling has none yet; they're slow and brittle, so use them sparingly |

The usual advice is the **test pyramid**: many fast unit tests, fewer integration tests, very few
end-to-end tests.

### Arrange, act, assert
Most tests have three steps:
1. **Arrange:** set up the inputs and the world (a fresh database, some data).
2. **Act:** call the one thing you're testing.
3. **Assert:** check the result. If the check is false, the test fails.

### pytest basics
**pytest** is the standard Python test runner. Its rules are simple:
- Files named `test_*.py`, functions named `test_*`. pytest finds and runs them automatically
  (Kindling's `pyproject.toml` points it at `backend/tests`).
- Checks are plain `assert` statements: `assert response.status_code == 200`. When one fails, pytest
  prints both sides so you can see what went wrong.
- Run it with `cd backend && uv run pytest -q` (that's half of `make test`). Add `-k progress` to run
  only tests whose names contain "progress", or a file path to run one file.

### Fixtures: reusable setup
A **fixture** is a function marked `@pytest.fixture` that prepares something a test needs. A test asks
for it just by **naming it as an argument**; pytest runs the fixture and passes in what it returns.
The default scope is per test: each test gets a fresh one. A fixture that uses `yield` instead of
`return` can run cleanup code after the test.

pytest ships built-in fixtures too. `tmp_path` gives each test its own empty temporary folder;
`monkeypatch` temporarily changes an environment variable or attribute and puts it back afterwards.

### parametrize: one test, many cases
`@pytest.mark.parametrize("name", [values...])` runs the same test once per value, and reports each
case separately. Perfect for "all of these bad inputs must be refused".

## Example: Kindling's progress API tests
From `backend/tests/test_api_progress.py`:
```python
@pytest.fixture
def client(tmp_path):
    # A fresh app and empty database for each test, so tests can't affect each other.
    return TestClient(create_app(db_path=tmp_path / "k.sqlite"), base_url="http://127.0.0.1:8000")


def test_set_state_by_hand(client):
    r = client.put("/api/progress/net.subnetting", json={"state": "practiced"})   # act
    assert r.status_code == 200                                                    # assert
    assert r.json()["mastery"]["source"] == "manual"
    assert client.get("/api/progress").json()["net.subnetting"]["state"] == "practiced"


def test_tested_out_cannot_be_picked_by_hand(client):
    r = client.put("/api/progress/net.subnetting", json={"state": "tested_out"})
    assert r.status_code == 422
```
- **Arrange** is the `client` fixture: `tmp_path` gives a throwaway folder, `create_app` builds the
  FastAPI app on a new SQLite file there, and `TestClient` lets the test send HTTP requests without
  starting a server. Every test gets its own database, so tests can run in any order.
- The second test is a **negative test**: it proves something is *refused*. Security rules need these
  as much as features need positive tests: "tested out" must only come from passing a quiz.

And from `backend/tests/test_api_kb.py`, a parametrized security test:
```python
@pytest.mark.parametrize(
    "bad_id",
    ["NET.osi", "net", "net.osi;rm", "..%2F..%2Fetc%2Fpasswd", "net." + "a" * 80, "%3Cscript%3E"],
)
def test_malformed_topic_id_is_rejected(bad_id: str):
    response = client.get(f"/api/topics/{bad_id}")
    assert response.status_code in (404, 422)
```
Six cases, one function: path traversal, a script tag, an overlong id. Each shows up as its own pass or
fail. Notice also `backend/tests/conftest.py`: pytest loads it first, and Kindling uses it to point the
app at a temporary database *before* anything imports the app, so a test run can never touch your real
progress file.

## Practice
1. Name the three steps of a typical test.
2. A test function is called `check_login()`. Will pytest run it?
3. How does a pytest test get a fixture's value?
4. You want to check that ten different malformed emails are all rejected. Which pytest feature?
5. Why does Kindling's `client` fixture build a new database in `tmp_path` for every test?
6. Is a test that sends a real HTTP request to the app and checks the database a unit test or an integration test?

*Answers:* arrange, act, assert · no, test functions must start with `test_` · by naming the fixture
as a parameter of the test function · `@pytest.mark.parametrize` · so tests are isolated: no test can
see or break another's data, and the owner's real database is never touched · integration (several
parts working together).

## Apply it
In `~/Projects/kindling`, run `nix develop -c bash -c "cd backend && uv run pytest -q -k progress"` and
read the output: dots are passes, and the summary line counts them. Then open
`backend/tests/test_api_progress.py`, pick one test, and change its expected value (for example
`== 200` to `== 201`). Run it again and read how pytest reports the failure. **Change it back** and
confirm it passes again. Seeing a test fail on purpose is how you know it actually checks something.

## Bridges
Negative tests such as "a SQL injection attempt is refused" (`test_sql_injection_attempt_in_topic_id_is_refused`)
are security controls written as code: the same checks a penetration tester runs by hand for
Security+ and CySA+, but repeated on every commit. Fixtures pair naturally with `web.python_basics`
(functions and arguments) and `web.fastapi`, whose `TestClient` they use.

## Summary
- Automated tests re-check behavior on every change and catch regressions early.
- Prefer many fast unit tests, fewer integration tests, very few end-to-end tests.
- pytest finds `test_*` functions in `test_*.py` files; checks are plain `assert`.
- Fixtures provide fresh setup by argument name; `tmp_path` and `monkeypatch` are built in.
- `parametrize` turns one test into many cases; include negative tests for what must be refused.
