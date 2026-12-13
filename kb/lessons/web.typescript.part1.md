---
id: lesson.web_typescript.part1
topic: web.typescript
part: 1
title: "Types for values, objects and choices"
est_minutes: 35
sources:
  - https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
  - https://www.typescriptlang.org/docs/handbook/2/narrowing.html
  - https://www.typescriptlang.org/tsconfig/#strict
---

## Learn
JavaScript only finds many mistakes when the code *runs*: you call `topic.feild` (typo), get `undefined`,
and the bug shows up three screens later. **TypeScript** (TS) is JavaScript plus **type annotations**:
notes that say what kind of value each variable, parameter and result should hold. A tool called the
**type checker** (`tsc`) reads those notes and reports mismatches *before* the code runs.

Two facts to hold on to:
- TypeScript is checked, then the types are **erased**: the browser runs plain JavaScript. Types cost
  nothing at runtime, and they also *protect* nothing at runtime (more on that in part 2).
- Every valid JavaScript program is nearly valid TypeScript, so you can add types gradually.

**Analogy (kitchen):** types are the labels and the station rules on the line. "This container: diced
onion. This burner: sauces only." Nothing physically stops a cook from breaking a rule, but the expo
(the type checker) inspects every plate before it leaves the pass, so mistakes are caught before the
customer (the user) ever sees them.

### Annotations and inference
```typescript
let attempts: number = 0;
const title: string = 'Subnetting';
function hours(mins: number): number {   // parameter type, then return type
  return mins / 60;
}
hours('90');   // error: Argument of type 'string' is not assignable to parameter of type 'number'.
```
You rarely need to annotate everything: TS **infers** types. `let attempts = 0` is already known to be a
`number`. The usual habit is to annotate function parameters and let inference do the rest.

### Arrays and object types
```typescript
const grades: string[] = ['again', 'hard'];          // array of strings

type Topic = {                                       // a type alias: a named shape
  id: string;
  field: string;
  difficulty: number;
  utility_note?: string;                             // ? = optional (may be missing)
};
```
Using a `Topic` with a missing required property, an extra unknown one, or a typo in a property name is
an error. (`interface Topic { ... }` is a near-identical way to name an object shape; Kindling uses `type`.)

### Union and literal types
A **union** (`|`) means "one of these". Combined with **literal types** (an exact value used as a type),
you get a closed list of allowed values:
```typescript
type Grade = 'again' | 'hard' | 'good' | 'easy';
let g: Grade = 'good';    // fine
g = 'great';              // error: Type '"great"' is not assignable to type 'Grade'.
```
This is far safer than plain `string`: the editor autocompletes the four choices, and a typo can't
slip through.

### `null`, `undefined` and narrowing
With **strict mode** on (Kindling's `frontend/tsconfig.json` sets `"strict": true`), `null` and
`undefined` are not allowed unless the type says so: `string | null` must be spelled out. Then TS makes
you check before using the value. Checking is called **narrowing**: after an `if`, TS knows more about
the type inside that branch.
```typescript
function label(source: string | null): string {
  if (source === null) return 'No record yet';
  return source.toUpperCase();   // here TS knows source is a string
}
```
Without the check, `source.toUpperCase()` is an error ("'source' is possibly 'null'"). That one rule
removes a whole family of "cannot read properties of null" crashes.

## Example: Kindling's mastery types
`frontend/src/api/types.ts` describes what the backend sends. Here is the progress part:
```typescript
export type MasteryState = 'unknown' | 'learning' | 'practiced' | 'mastered' | 'tested_out';
export type MasterySource = 'aplus_baseline' | 'placement' | 'override' | 'manual';

export type Mastery = {
  state: MasteryState;
  confidence: number;
  source: MasterySource | null; // null = no record yet
  updated_at: string | null;
};
```
What each line buys you:
1. `MasteryState` is a closed list of five words. If a screen compares `state === 'mastred'`, `tsc` flags
   it: that comparison can never be true.
2. `source: MasterySource | null` forces every screen to handle "no record yet". In
   `frontend/src/lib/mastery.ts`, `sourceLabel(source: MasterySource | null)` uses a `switch` with a
   `default` that covers `null`, returning `'No record yet'`.
3. `updated_at: string | null`: dates travel as JSON text (ISO strings such as `"2026-12-13T09:00:00Z"`),
   so the type says `string`, not `Date`.
4. The comment at the top of the file names the backend files the shapes mirror. If the backend
   changes a field, this file is where the frontend learns about it, and `tsc` then points at every screen
   that must change.

## Practice
1. Does TypeScript's type checking happen while the browser runs the page, or before?
2. `let count = 5; count = 'five';` Is that an error? Why, if there's no annotation?
3. Write a type `Band` that allows only `'2.4'`, `'5'` or `'6'`.
4. In `type Lesson = { title: string; part?: number }`, which property can be left out?
5. With strict mode on, why is `function f(s: string | null) { return s.length; }` an error, and how do you fix it?
6. Can a value of type `Mastery` have `confidence: '0.8'`?

*Answers:* before: `tsc` checks it, then the types are erased and plain JS runs · yes, because TS inferred `count` as `number` from the first value · `type Band = '2.4' | '5' | '6';` · `part` · `s` might be `null`; narrow first, for example `if (s === null) return 0;` (or `s?.length ?? 0`) · no: `confidence` is a `number`, and `'0.8'` is a string

## Apply it
See the expo catch a mistake in Kindling itself, then undo it.
1. In `~/Projects/kindling/frontend`, run `nix develop -c npm run typecheck` and confirm it passes
   (no output means no errors).
2. Open `src/lib/mastery.ts` and change `tested_out: 'Tested out',` in `STATE_LABELS` to
   `tested_ot: 'Tested out',`. Run the type check again and read the error. `STATE_LABELS` is typed
   `Record<MasteryState, string>` (part 2 explains `Record`), so TS knows the object must have exactly the
   five `MasteryState` keys, and it even suggests the spelling you meant.
3. Put it back, and confirm the check passes again (`git diff src/lib/mastery.ts` should show nothing).

## Bridges
Types are a contract between the frontend and the backend: the Python side (web.fastapi) describes the
same shapes with Pydantic models, which *do* check data at runtime. Literal unions are allow-lists, the
same idea as a firewall's default-deny rule set in sec.network_defense.

## Summary
- TypeScript adds type annotations to JavaScript; `tsc` checks them before running, then erases them.
- Annotate parameters; let inference handle most variables.
- `type Name = { ... }` names an object shape; `?` marks optional properties.
- Unions of literals (`'again' | 'good'`) make a closed list of allowed values.
- Strict mode makes `null` explicit, and narrowing (`if (x === null)`) proves a value is safe to use.
