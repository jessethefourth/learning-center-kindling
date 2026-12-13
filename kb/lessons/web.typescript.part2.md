---
id: lesson.web_typescript.part2
topic: web.typescript
part: 2
title: "Generics, utility types and the limits of types"
est_minutes: 40
sources:
  - https://www.typescriptlang.org/docs/handbook/2/generics.html
  - https://www.typescriptlang.org/docs/handbook/utility-types.html
  - https://www.typescriptlang.org/docs/handbook/2/narrowing.html
---

## Learn
Part 1 gave you types for values, objects and fixed choices. This part covers the tools that make types
reusable, and the one thing types can never do for you.

### Typing functions
```typescript
async function saveNote(topicId: string, text: string, minutes?: number): Promise<void> { ... }
```
- Parameter types go after each name; the **return type** goes after the parentheses.
- An `async` function returns `Promise<Something>`: "a promise that will deliver a Something".
- `void` means "returns nothing useful". `minutes?` is an optional parameter, like optional properties.

### Generics: one function, many types
Kindling fetches topics, news, progress and more. Writing `getTopics`, `getNews`... each with its own
fetch code would be wasteful. A **generic** takes a *type* as a parameter, written in angle brackets:
```typescript
function first<T>(items: T[]): T | undefined {
  return items[0];
}
first<number>([3, 4]);    // T is number, so the result is number | undefined
first(['a', 'b']);        // T is inferred as string
```
`T` is a placeholder filled in at each call. `Array<T>`, `Promise<T>` and `Map<K, V>` are all generics you
have already met.

**Analogy (banking):** a generic is a deposit slip with a currency box. The form and the process are the
same for every deposit; you fill in USD or EUR, and everything on that slip is then checked in that
currency.

### Utility types: building types from types
TypeScript ships helpers that make a new type out of an existing one:
| Utility | Means | Kindling example |
| --- | --- | --- |
| `Record<K, V>` | an object whose keys are `K` and values are `V` | `Record<MasteryState, string>` for `STATE_LABELS` |
| `Pick<T, 'a' or 'b'>` | only some properties of `T` | `Pick<TodayItem, 'kind' or 'topic_id'>` in `src/lib/today.ts` |
| `Exclude<U, X>` | a union minus some members | `Exclude<MasteryState, 'tested_out'>` (`ManualState` in `src/api/types.ts`) |
| `Partial<T>` | every property optional | a form being filled in |

(In real code the "or" in `Pick` is written with the union bar `|`.) `ManualState` is a nice example:
you may set a topic to anything *except* "tested out", which only the placement check can award, and the
type makes the screen unable to offer it.

### `any`, `unknown` and `as`
- `any` switches checking **off** for that value. Anything goes, so mistakes go too. Avoid it.
- `unknown` means "could be anything, so prove it first": you must narrow (with `typeof`, `===`, etc.)
  before using it. It is the safe choice for data from outside.
- `x as T` is a **type assertion**: "trust me, this is a T". TS stops arguing, but nothing is checked.

### Types vanish at runtime
Because types are erased (part 1), they can't check data that arrives while the program runs: JSON from
a server, text from a form, a file. If the server sends `{ "state": 42 }`, a variable typed `Mastery`
holds `42` anyway. Types catch *your* mistakes; untrusted *input* still needs runtime checks. In
Kindling that job belongs to the backend, whose Pydantic models validate every request and response.

### Exhaustive switches with `never`
`never` is the type with no values. If a `switch` handles every member of a union, the variable is
`never` in the `default` branch. Passing it to a function that only accepts `never` turns "I forgot a
case" into a compile error when someone adds a new member later.

## Example: one typed fetch for every screen
Part 4 of JavaScript showed `getJson` without types. Here is the real signature from
`frontend/src/api/client.ts`:
```typescript
export async function getJson<T>(path: string): Promise<T> {
  const response = await fetch(`/api${path}`, { headers: { Accept: 'application/json' } });
  if (!response.ok) {
    throw new ApiError(response.status, `Request failed (${response.status})`);
  }
  if (response.status === 204) return undefined as T; // "done, nothing to send back"
  return (await response.json()) as T;
}
```
And a caller in `frontend/src/api/news.ts`:
```typescript
queryFn: () => getJson<NewsItem[]>(`/news?${params.toString()}`),
```
Reading it:
1. `getJson<T>` is generic. The caller picks `T = NewsItem[]`, so the result is `Promise<NewsItem[]>`
   and every screen using it gets autocomplete and checks on `item.title`, `item.url` and so on.
2. `response.json()` returns `Promise<any>`, since TS can't know what a server will send. `as T` is the
   assertion: "trust that the backend sent a `T`".
3. That trust is a deliberate design choice: the same project's backend validates its responses, and both
   sides live in one repo. Against a third-party API you would treat the result as `unknown` and check it.
4. `undefined as T` for a 204 is a small lie to the type checker; callers that expect 204 ask for
   nothing, as in `sendJson<void>('DELETE', ...)` in `src/api/phrases.ts`, so the lie never matters.
5. `sendJson(method: 'POST' | 'PUT' | 'DELETE', ...)` uses a literal union so nobody can send `'GTE'`.

## Practice
1. In `function last<T>(xs: T[]): T | undefined`, what is the return type of `last([true, false])`?
2. Write the type of an object mapping each `Grade` (`'again' | 'hard' | 'good' | 'easy'`) to a number.
3. What is `Exclude<'a' | 'b' | 'c', 'b'>`?
4. You receive data from an outside API you don't control. Should you type it as `any`, `unknown`, or assert it with `as`?
5. A variable is typed `Mastery` but the server sent `{ "state": 42 }`. Does TypeScript stop the value at runtime?
6. What return type should `async function load(): ... { return 5; }` declare?

*Answers:* `boolean | undefined` · `Record<Grade, number>` · `'a' | 'c'` · `unknown`, then narrow or validate it before use · no: types are erased, so only a runtime check (like the backend's Pydantic validation) would catch it · `Promise<number>`

## Apply it
Prove to yourself that types are checked but not enforced.
1. In a scratch folder (for example `~/ts-practice`), create `money.ts`. Amounts are in whole cents:
   ```typescript
   type Cents = number;
   function addFee(balance: Cents): Cents {
     return balance + 250;
   }
   const fromServer: unknown = JSON.parse('{"balance": "1250"}');
   console.log(addFee(fromServer.balance));
   ```
2. Type-check it with Kindling's copy of TypeScript:
   `~/Projects/kindling/frontend/node_modules/.bin/tsc --noEmit --strict money.ts`. Read the error:
   `'fromServer' is of type 'unknown'`.
3. Change the last line to `console.log(addFee((fromServer as { balance: number }).balance));`.
   The check now passes. Run it with `node money.ts` (the Node on your machine strips the types and runs
   the JavaScript). You expect 1500, but it prints **1250250**: the "server" sent the balance as a string,
   so `+` joined text (part 1 of JavaScript). The `as` told TypeScript a lie and nothing caught it. In a
   banking app, that's a wrong balance on someone's screen.
4. Fix it properly: narrow instead of asserting. Check that `fromServer` is an object (and not `null`),
   that it has a `balance`, and that `typeof balance === 'number'`; otherwise print an error message.
   Run it again with the string `"1250"` and with the number `1250`.

## Bridges
Runtime validation of untrusted input is the backend's job in web.fastapi (Pydantic) and a core
sec.appsec_owasp control; TypeScript only guards the code you write. Next, web.react uses these types for
component props and state.

## Summary
- Type functions by their parameters and return type; `async` functions return `Promise<T>`.
- Generics (`<T>`) let one function or type work for many types with full checking.
- `Record`, `Pick`, `Exclude` and `Partial` build new types from existing ones.
- Prefer `unknown` to `any` for outside data; `as` silences the checker without checking anything.
- Types are erased at runtime: validate untrusted input with real code.
