---
id: lesson.web_react.part2
topic: web.react
part: 2
title: "State and events: making components remember and respond"
est_minutes: 40
sources:
  - https://react.dev/learn/updating-objects-in-state
---

## Learn
Props (part 1) come from outside. **State** is a component's own memory: values that change while
the screen is open, such as which quiz answers you've picked. When state changes, React **re-renders**:
it calls the component function again and updates only the parts of the page that changed.

### useState
```tsx
const [testOut, setTestOut] = useState(false);
```
`useState` is a **hook**: a special function, always named `use...`, that plugs a component into a
React feature. It returns a pair: the current value (`testOut`) and a **setter** (`setTestOut`). The
argument (`false`) is the starting value. Rules for hooks: call them at the top of the component,
never inside an `if` or a loop, so React can match each hook to the same slot on every render.

### Events
You respond to the user by passing a function to an event prop:
```tsx
<Button onClick={restart}>Try again</Button>
<input onChange={(e) => setText(e.target.value)} />
```
`onClick={restart}` hands React the function to call later. `onClick={restart()}` would call it
immediately while rendering: a classic beginner bug.

### Never change state in place
State is a **snapshot** for this render. To change it, give the setter a *new* value:

| Wrong (mutating) | Right (replacing) |
| --- | --- |
| `answers[q.id] = v` | `setAnswers({ ...answers, [q.id]: v })` |
| `flagged.add(id)` | `const next = new Set(flagged); next.add(id); setFlagged(next)` |
| `list.push(item)` | `setList([...list, item])` |

The `...` (**spread**) copies the old object or array into a new one. If you mutate in place, React
compares the old and new value, sees the *same* object, and may not re-render, so the screen falls out
of sync with the data.

**Analogy (banking):** state is a ledger. You never rub out an old entry; you post a new balance.
React only notices a new posting, just as an auditor only trusts a new ledger line, not a scribbled-over one.

### Controlled inputs
A **controlled input** is a form field whose value comes from state and whose changes go back
through the setter: `value={text}` plus `onChange={(e) => setText(e.target.value)}`. State is the
single source of truth, so the component can validate, reset or pre-fill the field at any time.

### Lifting state up
When two components need the same data, the state lives in their **closest shared parent**, which
passes the value down as a prop and a callback (a function) down as another prop. The child calls the
callback to *ask* the parent to change it. This answers part 1's question: a child can't edit props,
but it can call a function the parent gave it.

### Derived values and effects
- If a value can be **computed** from props or state, compute it during render; don't store a copy
  in state. Kindling's quiz computes `byId` (results by question id) on every render.
- **useEffect** runs code *after* a render, to sync with something outside React. Use it sparingly.
  `WeightSliders.tsx` uses `useEffect(() => setDraft(saved), [saved])`: "whenever the saved weights
  from the server change, reset my draft to match". The array `[saved]` is the **dependency list**:
  the effect reruns only when those values change.

## Example: Kindling's quiz form
`frontend/src/components/QuizRunner.tsx` keeps three pieces of state:
```tsx
const [answers, setAnswers] = useState<Record<string, AnswerValue>>({});
const [flagged, setFlagged] = useState<Set<string>>(new Set());
const [testOut, setTestOut] = useState(false);
```
For each question it renders a `QuestionInput` (a child) and **lifts state up**: the child doesn't keep
its own answer, it gets the value and a callback.
```tsx
<QuestionInput
  question={q}
  value={answers[q.id]}
  onChange={(v) => setAnswers({ ...answers, [q.id]: v })}
  disabled={!!result}
/>
```
Inside `QuestionInput.tsx`, a radio button just calls `onChange(c)`. QuizRunner builds a *new*
answers object with one key replaced, React re-renders, and the radio shows as checked because
`checked={value === c}`. The flag checkbox copies the Set before changing it:
```tsx
const next = new Set(flagged);
if (e.target.checked) next.add(q.id);
else next.delete(q.id);
setFlagged(next);
```
And "Try again" (`restart`) resets everything by setting fresh empty values: `setAnswers({})` and
`setFlagged(new Set())`. Because the whole form is driven by state, that is all it takes to clear it.

## Practice
1. What two things does `useState(0)` return?
2. Why is `onClick={save()}` a bug, and what should it be?
3. Rewrite `cart.push('bread'); setCart(cart);` so React reliably re-renders.
4. A `total` is always `price * quantity`. Should `total` be its own `useState`?
5. Two sibling components both need to know the selected topic. Where should the state live?
6. An effect has the dependency list `[topicId]`. When does it run again?

*Answers:* the current value and a setter function · it calls `save` during render instead of on
click; use `onClick={save}` or `onClick={() => save()}` · `setCart([...cart, 'bread'])` · no, compute
it during render from the existing state · in their closest common parent, passed down as props
with a callback to change it · after any render in which `topicId` changed (and once after the first render).

## Apply it
Open `frontend/src/components/QuizRunner.tsx` and `QuestionInput.tsx`. Take any topic quiz in Kindling
(for example `/topics/net.wireless`), and while you answer, narrate to yourself which state changes:
picking a radio sets `answers`, ticking "Flag for review" replaces `flagged`, "Check answers" sends a
mutation, "Try again" resets. Then find the one line in `QuestionInput.tsx` that builds a *new* array
for the "order" questions (hint: `const next = [...items]`) and explain in one sentence why it copies first.

## Bridges
The "never edit in place, post a new value" rule is the same idea as immutable audit logs in
security (`sec.incident_response`) and append-only ledgers in accounting: history stays trustworthy
because nothing is overwritten. Controlled inputs are also where input validation starts on the
front end, though the server (`web.fastapi`) must always validate again.

## Summary
- State is a component's memory; changing it with the setter makes React re-render.
- Hooks (`useState`, `useEffect`) are called at the top of a component, never inside conditions or loops.
- Never mutate state: copy with spread (`{...obj}`, `[...arr]`, `new Set(old)`) and set the copy.
- Lift shared state to the closest common parent and pass down a value plus a callback.
- Compute derived values during render; use `useEffect` only to sync with things outside React.
