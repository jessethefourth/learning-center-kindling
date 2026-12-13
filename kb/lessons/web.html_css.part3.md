---
id: lesson.web_html_css.part3
topic: web.html_css
part: 3
title: "Layout: flexbox, grid, responsive pages and accessible controls"
est_minutes: 40
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout
  - https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
  - https://tailwindcss.com/docs/responsive-design
  - https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html
  - https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
---

## Learn
Part 2 styled single elements. Layout is about arranging many of them. By default, **block** elements
(`div`, `p`, `h1`, `section`) stack top to bottom, each taking the full width, and **inline** elements (`a`,
`span`, `code`) flow along a line like words. Two tools override that.

### Flexbox: one direction
`display: flex` lines up an element's children in a **row** (or a column with `flex-direction: column`).

| Property (on the parent) | What it controls |
| --- | --- |
| `flex-direction` | `row` or `column` |
| `justify-content` | Spacing along the main direction: `flex-start`, `center`, `space-between` |
| `align-items` | Alignment across it: `center`, `stretch`, `baseline` |
| `gap` | Space between children |
| `flex-wrap: wrap` | Let children drop to the next line when they run out of room |

On a child, `flex: 1` means "take the leftover space". Use flexbox for toolbars, button rows, a label beside
an input, a nav bar.

### Grid: two directions
`display: grid` places children into rows *and* columns you define:

```css
.layout {
  display: grid;
  grid-template-columns: 220px 1fr;  /* fixed sidebar, then the rest */
  gap: 24px;
}
```

`fr` is a "fraction of the leftover space". `repeat(auto-fit, minmax(18rem, 1fr))` means "as many columns of
at least 18rem as fit, sharing the rest", which makes a card grid that reflows on its own with no breakpoints.
Use grid for page skeletons and card grids.

**Analogy (kitchen):** flexbox is the pass, where plates line up in one row and slide together. Grid is the
walk-in shelving: fixed rows and columns, and each item gets a slot.

### Responsive design and media queries
A **media query** applies rules only when a condition is true, usually screen width:

```css
.layout { display: block; }                  /* phones: stack */
@media (min-width: 48rem) {                  /* 768px and wider */
  .layout { display: grid; grid-template-columns: 220px 1fr; }
}
```

This is **mobile-first**: write the narrow-screen layout as the default, then add rules as space grows. It
needs the viewport meta tag from part 1, or phones pretend to be wide. Tailwind's breakpoint prefixes work
the same way: `md:grid` means "grid from the `md` breakpoint (48rem, 768px) and up".

Media queries can also ask about the **user's settings**:
- `@media (prefers-reduced-motion: reduce)`: the user has told their OS to minimise animation (motion can
  cause nausea for people with vestibular disorders). Turn transitions and animations off.
- `@media (prefers-color-scheme: dark)`: the user prefers a dark theme.

### Accessible controls
- **Focus:** never remove the focus outline without replacing it. `:focus-visible` shows a ring for keyboard
  users without showing it on every mouse click.
- **Target size:** WCAG 2.2 asks for pointer targets of at least 24 by 24 CSS pixels at level AA (2.5.8,
  with exceptions) and 44 by 44 at level AAA (2.5.5). Bigger targets help everyone with a shaky hand or a
  phone in a moving bus.
- **Don't rely on color alone:** an error shown only in red is invisible to many colour-blind users; add text
  or an icon.
- **Zoom:** layouts built with `rem`, `fr`, `minmax` and wrapping survive 200% zoom; fixed pixel widths often don't.

### Utility CSS (Tailwind) in one paragraph
Kindling doesn't write most CSS in `.css` files. It uses **Tailwind**, where each small class sets one
property: `flex` is `display: flex`, `gap-4` is `gap: 16px` (Tailwind's spacing step is 4px), `p-4` is padding
16px, `md:grid` is "grid from 48rem up". Tailwind generates real CSS for the classes you use. Everything in this
lesson still applies; Tailwind is a shorthand for it.

## Example: Kindling's page layout
`frontend/src/App.tsx` builds the whole app's skeleton with one line of classes:

```html
<div class="min-h-screen md:grid md:grid-cols-[minmax(200px,220px)_minmax(0,1fr)]">
  <aside>...sidebar...</aside>
  <main class="min-w-0">...page...</main>
</div>
```

Translated into plain CSS:

```css
div { min-height: 100vh; }                  /* at least one screen tall */
@media (min-width: 48rem) {
  div {
    display: grid;
    grid-template-columns: minmax(200px, 220px) minmax(0, 1fr);
  }
}
```

- On a phone, no grid: the sidebar sits *above* the page. `Sidebar.tsx` adds `flex flex-wrap` to the nav so
  the links wrap into rows instead of making one long column, and `md:flex-col` turns it into a column on
  wide screens.
- From 768px, a two-column grid: sidebar 200 to 220px, page takes the rest. `minmax(0, 1fr)` and `min-w-0`
  stop a long code line from pushing the page wider than the window.

The Today page's card grid (`frontend/src/pages/TodayPage.tsx`) uses
`grid-cols-[repeat(auto-fit,minmax(min(100%,18rem),1fr))]`: as many 18rem columns as fit, reflowing with no
media query at all.

Accessibility rules are built in too. `frontend/src/components/ui/Button.tsx` gives every button `min-h-12`
(48px tall) and the sidebar links `min-h-11` (44px), meeting the 44px target the project's design rules require.
`frontend/src/styles/index.css` ends motion for users who asked:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation: none !important;
    transition: none !important;
  }
}
```

That's one of the rare good uses of `!important`: a user's accessibility setting should beat everything.

## Practice
1. A row of three buttons should sit side by side with 8px between them. Flexbox or grid, and which property sets the 8px?
2. What does `grid-template-columns: 1fr 2fr` do with 900px of width (no gap)?
3. In mobile-first CSS, is the default (no media query) style for small or large screens?
4. Which media feature lets you switch off animations for users who asked for less motion?
5. A form shows invalid fields only by turning their border red. What's the accessibility problem?
6. In Tailwind, what does `md:flex-col` mean?

*Answers:* 1. flexbox; `gap: 8px` · 2. two columns of 300px and 600px · 3. small screens · 4. `prefers-reduced-motion` · 5. it relies on color alone; add an error message in text · 6. `flex-direction: column` from the `md` breakpoint (48rem) and wider.

## Apply it
Finish the recipe page from parts 1 and 2 (`~/html-lab/index.html`):
1. Wrap `nav` and `main` in a `div class="layout"`. Mobile-first: stacked by default, and from `48rem` a grid with
   a 200px nav column and a `1fr` main column.
2. Make the nav links a flex row that wraps on phones and a column on wide screens.
3. Under `main`, add three "dish" cards in a grid with `repeat(auto-fit, minmax(14rem, 1fr))`.
4. Give buttons and links `min-height: 44px` and add a `prefers-reduced-motion` block that removes any transition you added.
5. Test with Firefox's Responsive Design Mode (Ctrl+Shift+M) at 375px and 1280px wide, then zoom to 200% (Ctrl
   and +) and check nothing needs sideways scrolling.

## Bridges
Responsive layout is what lets the same page work on a desktop SOC console and a phone during an on-call shift;
web.react and Kindling's own `frontend/src/components/ui` reuse these layouts as components. The `prefers-*` media
queries are the page reading the user's OS settings, the same kind of signal you configured in Windows and Linux
accessibility options for A+ (it.os_basics).

## Summary
- Flexbox lays out one direction (rows of buttons, nav bars); grid lays out rows and columns (page skeletons, card grids).
- `fr`, `minmax()` and `repeat(auto-fit, ...)` make layouts that reflow without breakpoints.
- Mobile-first: default styles for phones, `@media (min-width: ...)` for larger screens; Tailwind's `md:` is the same idea.
- Respect user settings (`prefers-reduced-motion`), keep focus visible, make targets big enough, and never use color alone.
