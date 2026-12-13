---
id: lesson.web_javascript.part1
topic: web.javascript
part: 1
title: "Values, variables and operators"
est_minutes: 35
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing
---

## Learn
JavaScript (JS) is the programming language web browsers run. HTML says what is on a page, CSS says how
it looks, and JavaScript says what it *does*: react to clicks, fetch data, change the page. The same
language also runs outside the browser in **Node.js** (a program that runs JS files from the terminal),
which is how Kindling's frontend tools and tests run.

You already know Python, so a lot of this will feel familiar. This part covers the building blocks:
values, variables and operators. Parts 2–4 cover decisions and functions, arrays and objects, and finally
the page itself (the DOM) and talking to a server.

### Values and their types
Every piece of data is a **value**, and every value has a **type**:

| Type | Examples | Python cousin |
| --- | --- | --- |
| number | `42`, `3.5`, `-1` | `int` and `float` (JS has one number type for both) |
| string | `'Again'`, `"net.subnetting"` | `str` |
| boolean | `true`, `false` (lowercase) | `True`, `False` |
| undefined | `undefined`: "no value was ever set" | (no direct cousin) |
| null | `null`: "deliberately empty" | `None` |
| object | `{ grade: 'good' }`, `[1, 2, 3]` | `dict`, `list` (part 3) |

`typeof` tells you a value's type: `typeof 42` is `"number"`. One famous oddity: `typeof null` is
`"object"`, a bug from the language's first version that can never be fixed without breaking old sites.

Numbers are stored as binary floating point, so `0.1 + 0.2` gives `0.30000000000000004`. That is why
banking software counts money in whole cents, never in fractional dollars.

### Variables: `const` and `let`
A **variable** is a named box that holds a value.
```javascript
const MAX_PART = 50;      // const: this name can never point at another value
let attempts = 0;         // let: this name can be reassigned
attempts = attempts + 1;  // fine
// MAX_PART = 60;         // TypeError: Assignment to constant variable.
```
Use `const` by default and `let` only when the value really has to change. You'll still see `var` in old
code: it's the original keyword with looser rules about where the name is visible. Don't use it in new code.

**Analogy (kitchen):** a `const` is the labeled bin on the line that always holds salt. A `let` is the
"today's special" whiteboard that gets wiped and rewritten. Labeling bins you never refill as `const`
stops anyone from dumping sugar in the salt bin by accident.

### Strings and template literals
Strings use single quotes, double quotes or **backticks**. Backticks make a *template literal*: you can drop
a value in with `${...}`, like a Python f-string.
```javascript
const part = 3;
const url = `/topics/net.subnetting?part=${part}`;   // "/topics/net.subnetting?part=3"
```
Strings have handy methods: `'7'.padStart(2, '0')` gives `"07"`, `' hi '.trim()` gives `"hi"`,
`'ABC'.toLowerCase()` gives `"abc"`.

### Operators and the equality trap
Arithmetic (`+ - * / %`) and comparison (`< > <= >=`) work as in Python. Logic uses symbols instead of
words: `&&` (and), `||` (or), `!` (not).

JavaScript quietly converts types when you mix them (**type coercion**):
- `'5' + 3` is `"53"` (a string is involved, so `+` joins text)
- `'5' - 3` is `2` (`-` only works on numbers, so `'5'` becomes 5)

Equality has two forms:
- `==` (loose) converts types first: `'5' == 5` is `true`. Surprising rules, so avoid it.
- `===` (strict) needs the same type *and* value: `'5' === 5` is `false`. **Always use `===` and `!==`.**

### Missing values: `??` and `||`
`a ?? b` (the *nullish coalescing* operator) means "use `a`, unless it is `null` or `undefined`, then use
`b`". `a || b` falls back for any *falsy* value, which also includes `0`, `''` and `false`:
```javascript
0 || 'none'   // "none"  (0 counts as falsy, so the fallback wins)
0 ?? 'none'   // 0       (0 is a real value, so it stays)
```
Use `??` when `0` or an empty string is a legitimate answer.

## Example: the Today screen's queue numbers
Kindling's Today screen numbers its rows like a terminal listing: 01, 02, 03. The code is one line in
`frontend/src/lib/today.ts`:
```javascript
export const queueNumber = (i) => String(i + 1).padStart(2, '0');
```
(The real file is TypeScript and says `i: number`; that's part of the TypeScript topic.) Read it piece by piece
for the first row, where `i` is `0`:
1. `i + 1` is `1`: lists count from 0 in code, but people count from 1.
2. `String(1)` turns the number into the text `"1"`. `padStart` is a string method, so a string is needed.
3. `"1".padStart(2, '0')` pads on the left with `'0'` until the text is 2 characters long: `"01"`.
4. `const` holds the function, because `queueNumber` should never be reassigned.

For row 12 (`i = 11`): `String(12)` is already 2 characters, so `padStart` leaves it as `"12"`.

## Practice
1. What does `'10' + 5` give? And `'10' - 5`?
2. Is `'0' === 0` true or false? What about `'0' == 0`?
3. Which keyword would you use for a tax rate that never changes during the program, and which for a running total?
4. What does `` `Lesson ${2 + 1} of 4` `` produce?
5. `const count = 0;` What do `count || 'none'` and `count ?? 'none'` each give?
6. What is `typeof undefined`, and what is `typeof null`?

*Answers:* `"105"` and `5` · false (different types); true (loose equality converts types) · `const` for the rate, `let` for the total · `"Lesson 3 of 4"` · `"none"` and `0` · `"undefined"` and `"object"` (a historic bug)

## Apply it
Open a JavaScript console. Either run `node` in a terminal (Ctrl+D to leave), or open Firefox's developer tools
(F12) and pick the **Console** tab. Try each line from the Practice questions and check the answers. Then write
your own queue numbers: `const n = (i) => String(i + 1).padStart(3, '0')`, and call `n(0)`, `n(41)` and
`n(999)`. Predict each result before you press Enter, and notice what happens when the number is already
longer than the padding.

## Bridges
You know Python (web.python_basics), so lean on it: most of today's ideas map one to one, and the differences
(one number type, `===`, `null` vs `undefined`) are exactly where bugs hide. Type coercion is also a security
topic: loose comparisons have caused real authentication bypasses, which you'll meet again in
sec.appsec_owasp.

## Summary
- JavaScript runs in every browser (and in Node.js); values are numbers, strings, booleans, `null`, `undefined` and objects.
- Use `const` by default and `let` when the value must change; avoid `var`.
- Template literals (backticks with `${...}`) build strings from values.
- JavaScript converts types silently: always compare with `===` and `!==`.
- `??` falls back only on `null`/`undefined`; `||` also replaces `0`, `''` and `false`.
