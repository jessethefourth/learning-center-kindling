---
id: lesson.web_javascript.part3
topic: web.javascript
part: 3
title: "Arrays, objects and JSON"
est_minutes: 35
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Optional_chaining
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures
---

## Learn
Real programs work with collections: a list of topics, a record of your progress. JavaScript has two
workhorses for this: **arrays** (ordered lists) and **objects** (labeled fields).

### Arrays
```javascript
const grades = ['again', 'hard', 'good', 'easy'];
grades[0]          // "again"  (counting starts at 0)
grades.length      // 4
grades.includes('good')   // true
grades.push('perfect')    // adds to the end (allowed even with const: see below)
```
The most useful array methods take a function and apply it to every item. They return a *new* array and
leave the original alone:
| Method | Does | Example | Result |
| --- | --- | --- | --- |
| `map` | transform each item | `[1, 2, 3].map((n) => n * 10)` | `[10, 20, 30]` |
| `filter` | keep items that pass a test | `[1, 2, 3, 4].filter((n) => n % 2 === 0)` | `[2, 4]` |
| `find` | first item that passes, or `undefined` | `[5, 8, 9].find((n) => n > 6)` | `8` |
| `reduce` | fold everything into one value | `[1, 2, 3].reduce((sum, n) => sum + n, 0)` | `6` |
| `join` | glue into one string | `['2026', '12', '13'].join('-')` | `"2026-12-13"` |

Careful with `sort()`: by default it sorts as *text*, so `[3, 1, 10].sort()` gives `[1, 10, 3]`. For
numbers, pass a comparison: `.sort((a, b) => a - b)`. Also, `sort` changes the array in place.

### Objects
An object groups named values (**properties**), like a Python dict:
```javascript
const topic = { id: 'net.subnetting', field: 'net', difficulty: 3 };
topic.field            // "net"
topic['difficulty']    // 3   (bracket form: needed when the key is in a variable)
topic.est_hours = 6;   // add a property
```
A **Map** is a purpose-built lookup table (`new Map()`, then `.get(key)`, `.set(key, value)`,
`.has(key)`). Use it when keys come from data, like "field id → counts".

### References: `const` doesn't freeze
Arrays and objects are passed around by **reference**: the variable holds the address of the data, not a
copy. `const` stops the *name* being pointed elsewhere, but the contents can still change:
```javascript
const a = [1, 2, 3];
const b = a;        // b points at the SAME array
b.push(4);
a                   // [1, 2, 3, 4]
```
To copy, use the **spread** syntax `...`: `const copy = [...a]` or `const t2 = { ...topic, difficulty: 4 }`.

**Analogy (banking):** a reference is an account number. Give two people the same account number and a
deposit by either shows up for both. Spreading opens a *new* account with the same starting balance.

### Destructuring, optional chaining and JSON
- **Destructuring** unpacks values into variables: `const { id, field } = topic;` or
  `const [first, second] = grades;`.
- **Optional chaining** `?.` stops safely at a missing value instead of crashing:
  `progress?.[topicId]?.state` gives `undefined` if `progress` or that topic's entry is missing.
  Combine it with `??` from part 1 for a default.
- **JSON** (JavaScript Object Notation) is the text format web APIs use, and it looks like JS objects with
  double-quoted keys. `JSON.stringify(obj)` turns an object into text; `JSON.parse(text)` turns text back
  into an object. Kindling's backend sends JSON, which you'll fetch in part 4.

## Example: counting topics per field
The Map page shows how many topics in each field you've mastered. `frontend/src/lib/mastery.ts` does it
like this (type notes removed; the TypeScript topic covers those):
```javascript
export function stateOf(progress, topicId) {
  return progress?.[topicId]?.state ?? 'unknown';
}

export function countByField(topics, progress) {
  const out = new Map();
  for (const t of topics) {
    let c = out.get(t.field);
    if (!c) {
      c = { unknown: 0, learning: 0, practiced: 0, mastered: 0, tested_out: 0, total: 0 };
      out.set(t.field, c);
    }
    c[stateOf(progress, t.id)] += 1;
    c.total += 1;
  }
  return out;
}
```
Walk through it with two topics, `net.subnetting` (you're learning it) and `net.wireless` (no record):
1. `stateOf` for `net.subnetting` finds `progress['net.subnetting'].state`, which is `'learning'`. For
   `net.wireless` the chain hits `undefined`, so `?? 'unknown'` supplies the default.
2. First topic: the Map has no `'net'` entry yet, so a fresh counts object is made and stored.
3. `c['learning'] += 1`: bracket form, because the key comes from a variable.
4. Second topic: `out.get('net')` returns the *same* object (a reference), so its counts keep growing.
5. Result: `Map { 'net' => { learning: 1, unknown: 1, total: 2, ...zeros } }`.

## Practice
1. What does `['a', 'b', 'c'].map((s) => s.toUpperCase())` return?
2. What does `[10, 25, 40].filter((n) => n > 20).length` give?
3. `const x = { n: 1 }; const y = x; y.n = 2;` What is `x.n`?
4. What does `[20, 3, 100].sort()` return, and how do you sort it by number?
5. `const user = {};` What does `user.profile?.name ?? 'guest'` give?
6. Which one turns the text `'{"state":"learning"}'` into an object: `JSON.parse` or `JSON.stringify`?

*Answers:* `['A', 'B', 'C']` · 2 · 2 (both names point at the same object) · `[100, 20, 3]` (sorted as text); use `.sort((a, b) => a - b)` · `"guest"` · `JSON.parse`

## Apply it
Make a small expense list in `node`, the way a budgeting app would:
`const spend = [{ what: 'groceries', cents: 8450 }, { what: 'gas', cents: 4200 }, { what: 'coffee', cents: 525 }];`
Using only `filter`, `map`, `reduce` and `join`: (1) total all spending in cents, then show it as
dollars with `(total / 100).toFixed(2)`; (2) list the names of items over $10 joined by `", "`;
(3) print the whole list with `JSON.stringify(spend, null, 2)` to see the JSON an API would send.
Keeping money in whole cents is the habit from part 1.

## Bridges
JSON is what every API you met in web.http_apis sends and receives, and Python's `json` module is the same
idea (web.python_basics). The spend list is the shape of a bank-statement export; personal finance and
FinTech work are full of exactly this filter-and-total code.

## Summary
- Arrays are ordered lists (index from 0); `map`, `filter`, `find`, `reduce` and `join` do most of the work without loops.
- Default `sort()` compares as text: pass `(a, b) => a - b` for numbers.
- Objects hold named properties (dot or bracket access); `Map` is a lookup table for data-driven keys.
- Arrays and objects are references: `const` doesn't freeze them, and `...` makes a copy.
- `?.` and `??` handle missing data safely; `JSON.parse`/`JSON.stringify` convert to and from API text.
