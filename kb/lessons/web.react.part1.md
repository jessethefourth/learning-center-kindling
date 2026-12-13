---
id: lesson.web_react.part1
topic: web.react
part: 1
title: "Components and props: building screens from small pieces"
est_minutes: 35
sources:
  - https://react.dev/learn/rendering-lists
---

## Learn
**React** is a JavaScript library for building user interfaces. Instead of writing one giant page,
you build small pieces called **components** and snap them together. Every screen in Kindling (the
Today page, a topic page, the quiz) is made this way, out of the files in `frontend/src`.

### A component is a function that returns markup
A **component** is a plain function whose name starts with a capital letter. It returns **JSX**:
HTML-like markup written inside JavaScript (TypeScript, in Kindling). A build step turns JSX into
ordinary function calls the browser understands.

```tsx
export default function LessonBadge({ ready }: { ready: boolean }) {
  return ready ? <Tag>lesson ready</Tag> : <Tag tone="muted">no lesson yet</Tag>;
}
```
That is the whole of `frontend/src/components/LessonBadge.tsx`. Three things to notice:
- `<Tag>` is *another component* being used inside this one, exactly like an HTML tag.
- Curly braces `{ }` in JSX mean "switch back to JavaScript here": `{ready ? ... : ...}`.
- JSX uses `className` instead of HTML's `class` (because `class` is a reserved word in JavaScript).

### Props: the inputs
**Props** (properties) are the inputs a component receives, written like HTML attributes:
`<LessonBadge ready={true} />`. Inside, the component reads them from one object. Kindling uses
**destructuring** (`{ ready }`) to pull named values straight out of that object, and TypeScript
types (`{ ready: boolean }`) so a wrong prop is caught before the app ever runs.

Props flow **one way: parent to child.** A child never edits its props; it just displays them.
Props can have defaults: `tone = 'accent'` in `Tag` means "accent unless the parent says otherwise".

### children: what goes between the tags
A special prop called `children` holds whatever you put between opening and closing tags:
`<Tag>web.react</Tag>` passes the text `"web.react"` as `children`. This is how wrapper components
like `Card` and `EmptyState` (`frontend/src/components/ui/EmptyState.tsx`) hold any content you hand them.

### Lists and keys
To show a list, you turn an array of data into an array of JSX with `.map()`:
```tsx
{items.map((t) => (
  <li key={t.id}>
    <TopicChip id={t.id} label={t.title} />
  </li>
))}
```
Each item needs a **key**: a value unique among its siblings that stays the same between renders,
such as a database id. React uses keys to tell which item is which when the list changes. The array
index is a poor key when items can be inserted, deleted or reordered, because the index describes a
*position*, not an *item*.

### Composition: small parts, reused everywhere
| Kitchen | React |
| --- | --- |
| A house recipe for béchamel, made the same way every time | A component such as `Button` |
| The ticket from the pass: "table 4, no onions" | Props: `variant="primary"`, `disabled` |
| Plating whatever the chef hands you on the house plate | `children` inside a `Card` |
| A dish built from several house recipes | A page built from components |

Because Kindling's buttons all come from one `Button` component, changing its look in one file
changes every button in the app, the same way updating the house béchamel fixes every dish that uses it.

## Example: Kindling's Tag and TopicChip
Open `frontend/src/components/ui/Tag.tsx`. A simplified `Tag`:
```tsx
type Tone = 'accent' | 'bridge' | 'muted';
const TONES: Record<Tone, string> = {
  accent: 'text-accent',
  bridge: 'text-bridge',
  muted: 'text-muted',
};

export function Tag({ children, tone = 'accent' }: { children: string; tone?: Tone }) {
  return <span className={`font-mono text-tag ${TONES[tone]}`}>{children}</span>;
}
```
Walk through it:
1. `Tone` lists the only three allowed values. `<Tag tone="red">` is a TypeScript error, so a typo
   can't ship.
2. `TONES` maps each tone to a style class (Kindling's design tokens).
3. `tone = 'accent'` is a default prop. `tone?:` in the type means "optional".
4. The returned `<span>` builds its class list with a template string: `` `...${TONES[tone]}` ``.

Now `TopicChip` in the same file wraps a router `Link`:
`<TopicChip id="net.subnetting" label="Subnetting and CIDR" />` renders a 44px-tall clickable chip that
opens `/topics/net.subnetting`. The topic page uses it inside a `.map()` with `key={t.id}` to list
prerequisites, so each chip is matched to its topic, not to its position.

## Practice
1. In `<Button variant="primary" disabled>Save</Button>`, what are the props, and what is `children`?
2. Why must a component's name start with a capital letter (`LessonBadge`, not `lessonBadge`)?
3. A list of review cards can be reordered and deleted. Should each `<li>` use `key={index}` or
   `key={card.id}`?
4. What does `{count > 0 && <p>{count} new cards</p>}` show when `count` is 0? When it is 3?
5. Write the JSX to use `LessonBadge` for a topic that has no lesson yet.
6. A child component wants to change one of its props. Can it?

*Answers:* props are `variant="primary"` and `disabled` (true); `children` is the text "Save" ·
JSX treats lowercase names as built-in HTML tags, so a capital marks your own component ·
`key={card.id}`: an index key would attach the wrong item when the order changes ·
nothing when 0 (be careful: with a number, React prints `0`, so `count > 0 &&` is the safe form); "3 new cards" when 3 ·
`<LessonBadge ready={false} />` · no: props are read-only; the parent owns them (part 2 shows how a child asks the parent to change something).

## Apply it
With Kindling running (`make web`), open `frontend/src/components/ui/Tag.tsx` and
`frontend/src/pages/TopicPage.tsx` side by side. In `TopicPage.tsx`, find three places where a `Tag`
or `TopicChip` is used and write down which props each one receives. Then find one `.map()` and
note what it uses as its `key`. Don't edit anything yet; you're reading a real codebase the way a
junior developer does in their first week.

## Bridges
JSX sits on top of HTML and JavaScript (`web.html_css`, `web.javascript`), and the `: boolean` and
`'accent' | 'muted'` annotations are TypeScript (`web.typescript`). The habit of one shared,
reviewed building block reused everywhere is the same idea as a standard hardened image in
security: fix it once, and every copy is fixed.

## Summary
- A component is a capitalized function that returns JSX; pages are built by composing components.
- Props are read-only inputs that flow from parent to child; `children` is what goes between the tags.
- Curly braces switch JSX back into JavaScript for values, conditions and `.map()` lists.
- Every list item needs a stable, unique `key`, usually the item's id, not its index.
- TypeScript prop types catch wrong or missing props before the app runs.
