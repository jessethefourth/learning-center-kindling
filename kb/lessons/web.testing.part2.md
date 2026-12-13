---
id: lesson.web_testing.part2
topic: web.testing
part: 2
title: "Front-end tests with Vitest, and writing tests that earn their keep"
est_minutes: 35
sources:
  - https://vitest.dev/api/expect
---

## Learn
Part 1 tested the Python backend with pytest. Kindling's front end (TypeScript and React) is tested with
**Vitest**, a test runner built for Vite projects. `cd frontend && npm test` runs it (the other half of
`make test`), and it finds every file matching `tests/**/*.test.ts` (set in `frontend/vite.config.ts`).

### The three building blocks
```ts
import { describe, expect, it } from 'vitest';

describe('describeHealth', () => {              // a group of related tests
  it('reports ok', () => {                      // one test: "it reports ok"
    expect(describeHealth({ status: 'ok' }, null)).toBe('Backend says: ok');   // the check
  });
});
```
`describe` groups, `it` (also called `test`) is one test, and `expect(actual)` followed by a
**matcher** is the assertion. Read it aloud: "expect describeHealth(...) to be 'Backend says: ok'".

### Choosing the right matcher
| Matcher | Passes when | Use for |
| --- | --- | --- |
| `toBe(x)` | exactly the same value (`Object.is`); for objects, the *same object* | numbers, strings, booleans |
| `toEqual(x)` | same contents, compared deeply | objects and arrays you built fresh |
| `toMatchObject(x)` | the object contains at least these properties | checking a few fields of a big object |
| `toContain(x)` | an array has the item, or a string has the substring | messages, lists |
| `toThrow()` | the function throws when called | error handling (wrap the call: `expect(() => f()).toThrow()`) |

A common beginner failure: `expect({ a: 1 }).toBe({ a: 1 })` fails, because they're two different
objects. Use `toEqual`.

`it.each([...])` is Vitest's version of pytest's `parametrize`: one test body, many rows of input.

### Keep logic where it's easy to test
Testing a rendered React component needs a fake browser and extra libraries. Kindling avoids most of
that by keeping decisions in **pure functions** in `frontend/src/lib/` (same input, same output, no
network, no screen) and leaving components thin. The tests then call the functions directly. For
example, `partFromSearch` in `src/lib/lessons.ts` decides which lesson part to show, and
`TopicPage.tsx` just calls it.

**Analogy (kitchen):** you don't test a sauce by serving a whole banquet. You taste the sauce on a
spoon. Pure functions are the spoon: you can check the flavor without plating the dish.

### What makes a good test
- **Tests behavior, not implementation:** check what comes out, not how the function got there, so you
  can rewrite the inside freely.
- **Independent and repeatable:** no shared state, no real network, no dependence on today's date
  unless you pass the date in. A test that sometimes fails for no reason is **flaky**, and people learn
  to ignore it, which is worse than no test.
- **Covers the edges:** empty input, zero, negative, huge, malformed, missing. Most bugs live there.
- **Fails for one reason**, with a name that says what broke.
- **A bug becomes a test:** when you fix a bug, first write a test that reproduces it (it fails), then
  fix the code (it passes). That bug can never silently return. Writing the test first for *new*
  features too is called **test-driven development (TDD)**.

### Tests can enforce rules, not just logic
`frontend/tests/designRules.test.ts` reads the source of every page and component and fails if any use a
raw hex color or off-scale spacing. `frontend/tests/health.test.ts` checks that the dev server's host is
`127.0.0.1`. These turn the rules in `CLAUDE.md` into checks that run every time, so the rules can't
quietly drift.

## Example: testing partFromSearch
The function (`frontend/src/lib/lessons.ts`):
```ts
export const MAX_PART = 50;
export function partFromSearch(raw: string | null): number {
  const n = Number.parseInt(raw ?? '1', 10);
  if (!Number.isFinite(n) || n < 1) return 1;
  return Math.min(MAX_PART, n);
}
```
The address bar is user input: anyone can type `?part=abc`. The test (`frontend/tests/lessons.test.ts`):
```ts
describe('partFromSearch', () => {
  it.each([
    [null, 1],     // no ?part at all
    ['2', 2],      // the normal case
    ['0', 1],      // too small
    ['-3', 1],     // negative
    ['abc', 1],    // not a number
    ['999', 50],   // too big: capped
  ])('%s -> %i', (raw, want) => {
    expect(partFromSearch(raw)).toBe(want);
  });
});
```
One normal case, five edge cases. `toBe` is right because the result is a number. The `'%s -> %i'`
title fills in each row's values, so a failure reads like `abc -> 1`, which tells you exactly which
input broke.

## Practice
1. `expect([1, 2]).toBe([1, 2])` fails. Why, and which matcher should it use?
2. Which matcher checks only that a result object has `state: 'learning'`, ignoring its other fields?
3. Add one more useful row to the `partFromSearch` table and give the expected value.
4. A function uses `new Date()` inside, and its test passes on weekdays but fails on Sundays. What's
   the problem called, and what's a fix?
5. You find a bug where an empty quiz shows "NaN%". What should you write before fixing it?
6. Why does Kindling keep its decision logic in `src/lib/` instead of inside page components?

*Answers:* they're two different arrays, and `toBe` compares identity; use `toEqual` · `toMatchObject` ·
for example `['50', 50]` (the exact limit) or `['', 1]` (empty string: `parseInt` gives NaN) · a flaky,
time-dependent test; pass the date in as an argument (Kindling's recommender tests use a fixed `NOW`) ·
a test that reproduces it (an empty quiz must not give NaN), watch it fail, then fix · pure functions can
be tested directly and quickly, without rendering a page or a fake browser.

## Apply it
Run `nix develop -c bash -c "cd ~/Projects/kindling/frontend && npx vitest run tests/lessons.test.ts"`.
Then add the row `['50', 50],` to the `it.each` table in `frontend/tests/lessons.test.ts`, run it again
and confirm the count goes up by one. Next, add a deliberately wrong row such as `['7', 8],`, run it,
and read the failure message. Remove the wrong row, keep the good one if you like, and finish with
`make test` to see both halves (pytest and Vitest) pass.

## Bridges
Writing tests for the edges (empty, negative, huge, malformed) is the same mindset as fuzzing and
input-validation testing in security (`sec.network_defense` and CySA+ vulnerability work). A
"bug becomes a test" habit is the software version of an incident review that ends with a new
detection rule (`sec.incident_response`).

## Summary
- Vitest structures tests with `describe`, `it` and `expect(...).matcher()`; `it.each` runs a table of cases.
- `toBe` is identity (use for primitives); `toEqual` compares contents; `toMatchObject` checks a subset.
- Keep logic in pure functions so it can be tested without rendering; keep components thin.
- Good tests check behavior, stay independent, cover edge cases and fail for one clear reason.
- Turn every fixed bug into a test, and let tests enforce project rules automatically.
