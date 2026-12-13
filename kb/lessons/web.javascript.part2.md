---
id: lesson.web_javascript.part2
topic: web.javascript
part: 2
title: "Decisions, loops and functions"
est_minutes: 35
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/switch
---

## Learn
Part 1 gave you values and variables. Now you make the program *decide* and *repeat*, and you package
steps into reusable **functions**.

### Decisions: `if` and `switch`
JavaScript puts the condition in parentheses and the body in curly braces `{ }`. Indentation is only
for humans; the braces mark the block (in Python, indentation *is* the block).
```javascript
if (minutes < 60) {
  label = `${minutes} min ago`;
} else if (minutes < 48 * 60) {
  label = `${Math.round(minutes / 60)} h ago`;
} else {
  label = 'a while ago';
}
```
Conditions use **truthiness**: `if (x)` runs when `x` is anything except the six *falsy* values
`false`, `0`, `''`, `null`, `undefined` and `NaN` ("not a number", the result of failed number maths).

When one value picks between many fixed choices, `switch` reads better than a long `if` chain:
```javascript
switch (grade) {
  case 'again':
    return 'Didn’t know it';
  case 'good':
    return 'Got it';
  default:
    return 'Unknown grade';
}
```
Each `case` is compared with `===`. Inside a function, `return` ends the switch. Without `return`, end each
case with `break`, or execution *falls through* into the next case: a classic bug.

### Loops
```javascript
for (let i = 0; i < 3; i++) { /* runs with i = 0, 1, 2 */ }   // counting loop
for (const topic of topics) { /* once per item */ }            // like Python's "for topic in topics"
while (queue.length > 0) { /* until the queue is empty */ }
```
`i++` means "add 1 to i". `for...of` is the one you'll use most. (There is also `for...in`, which walks an
object's *keys*; don't use it on lists.)

### Functions
A **function** is a named recipe: it takes inputs (**parameters**), does work and can hand back a
result with `return`. A function with no `return` gives back `undefined`.
```javascript
function minutesToHours(mins) {
  return mins / 60;
}
const minutesToHours2 = (mins) => mins / 60;   // the same thing as an "arrow function"
```
Arrow functions (`=>`) are the short form you'll see all over Kindling's code. With a single expression
after the arrow, the result is returned automatically; with braces you write `return` yourself.

Parameters can have **default values**: `function ago(iso, now = new Date())` uses the current time when
the caller doesn't pass one, which also makes it easy to test with a fixed date.

### Scope
A variable made with `let` or `const` exists only inside the braces where it was declared (its
**scope**). A function can read variables from outside it, but its own variables vanish when it returns.

**Analogy (IT support):** a function is a runbook. "Reset a password" takes inputs (the username), follows
fixed steps and hands back a result (a temporary password). You don't rewrite the runbook each ticket; you
*call* it. Scope is the ticket's scratch notes: they belong to that ticket and are gone when it closes.

## Example: cleaning up `?part=N`
Kindling opens lesson parts with an address like `/topics/net.subnetting?part=3`. Anyone can type
anything into an address bar, so `frontend/src/lib/lessons.ts` cleans the value before using it:
```javascript
export const MAX_PART = 50; // the backend refuses anything above this

export function partFromSearch(raw) {
  const n = Number.parseInt(raw ?? '1', 10);
  if (!Number.isFinite(n) || n < 1) return 1;
  return Math.min(MAX_PART, n);
}
```
Trace it with three inputs:
| `raw` | `raw ?? '1'` | `n` | Which `return`? | Result |
| --- | --- | --- | --- | --- |
| `null` (no `?part`) | `'1'` | 1 | the last one: `Math.min(50, 1)` | 1 |
| `'abc'` | `'abc'` | `NaN` | `!Number.isFinite(NaN)` is true, so the early return | 1 |
| `'999'` | `'999'` | 999 | `Math.min(50, 999)` | 50 |

`Number.parseInt(text, 10)` reads a whole number in base 10. `!` flips true/false. The early `return 1`
is a **guard clause**: deal with bad input first, then the normal path. That's input validation, the
same habit that keeps a web app from trusting what users send. The project's test file
`frontend/tests/lessons.test.ts` checks exactly these cases.

## Practice
1. Which of these are falsy: `0`, `'0'`, `''`, `[]`, `null`?
2. A `switch` case has no `return` and no `break`. What happens after it runs?
3. Rewrite `function double(n) { return n * 2; }` as an arrow function.
4. What does `partFromSearch('-3')` return, and why?
5. A function ends without a `return` statement. What does calling it give back?
6. How many times does `for (let i = 0; i < 5; i++)` run its body, and what is the last value of `i` inside it?

*Answers:* `0`, `''` and `null` (`'0'` is a non-empty string and `[]` is an object, both truthy) · it falls through into the next case's code · `const double = (n) => n * 2;` · 1, because `-3 < 1` hits the guard clause · `undefined` · 5 times; the last value is 4

## Apply it
In `node` (or the browser console), write a function `ago(mins)` that returns `"N min ago"` under 60
minutes, `"N h ago"` under 48 hours (rounded with `Math.round`), and `"N d ago"` otherwise. Test it with
`5`, `59`, `60`, `2879` and `2880`, predicting each answer first. Then compare yours with the real
`ago` function in `frontend/src/lib/news.ts`: what does the real one do about negative minutes, and why
might a clock difference cause them?

## Bridges
Guard clauses are input validation, the first line of defense in sec.appsec_owasp: never trust what comes
in from an address bar or a form. Loops and conditions are the same ideas you'll use in Bash
(linux.shell_scripting), with different punctuation.

## Summary
- `if`/`else` and `switch` make decisions; `switch` compares with `===`, and a missing `break` or `return` falls through.
- Six values are falsy: `false`, `0`, `''`, `null`, `undefined`, `NaN`; everything else is truthy.
- `for...of` loops over items; the counting `for` loop and `while` cover the rest.
- Functions take parameters and `return` a result; arrow functions (`=>`) are the short form.
- `let`/`const` variables live only inside their braces (block scope).
