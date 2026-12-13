---
id: lesson.web_html_css.part2
topic: web.html_css
part: 2
title: "CSS: selectors, the cascade, the box model and design tokens"
est_minutes: 35
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics
  - https://developer.mozilla.org/en-US/docs/Web/CSS/Specificity
  - https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties
  - https://www.w3.org/TR/WCAG22/
---

## Learn
CSS is a list of **rules**. Each rule says *which elements* (the **selector**) get *which styles* (the
**declarations**, each a property and a value):

```css
a {                      /* selector: every link */
  color: var(--accent-text);   /* property: value; */
  text-decoration: underline;
}
```

### Selectors
| Selector | Matches | Example |
| --- | --- | --- |
| `p` | Every element of that type | all paragraphs |
| `.lesson` | Every element with `class="lesson"` | Kindling's lesson text |
| `#root` | The one element with `id="root"` | React's mount point |
| `.lesson h2` | `h2` elements *inside* `.lesson` (descendant) | lesson headings only |
| `a:hover`, `:focus-visible` | A **pseudo-class**: an element in a state | mouse over; keyboard focus |
| `input[type='checkbox']` | An **attribute selector** | only checkboxes |

### The cascade: who wins when rules disagree
Several rules often target the same element. The browser decides in this order:
1. **Importance:** `!important` beats normal declarations (use it rarely; it's a sledgehammer).
2. **Specificity:** the more precise selector wins. Roughly: ids beat classes (and pseudo-classes,
   attribute selectors), which beat element types. `#root` > `.lesson h2` > `h2`.
3. **Order:** if specificity is equal, the rule written **later** wins.

Some properties are also **inherited**: set `color` or `font-family` on `body` and the text inside picks
it up, unless a closer rule overrides it.

**Analogy (security):** the cascade works like firewall rules. A more specific rule (one host) beats a
broad one (the whole subnet), and among equals, order decides. Kindling's git history has a real case:
commit `3e795e7` fixed buttons where two padding classes with equal specificity applied to one element, so
"whichever was written last won" and square buttons came out the wrong width.

### The box model
Every element is a rectangle made of four layers, from the inside out:

| Layer | What it is |
| --- | --- |
| **Content** | The text or image |
| **Padding** | Space inside the border, which takes the background color |
| **Border** | The edge line |
| **Margin** | Space outside the border, pushing neighbours away |

By default, `width` sets only the content box, so padding and border make the element *wider* than you
asked. Most sites set `box-sizing: border-box` on everything so `width` includes padding and border (Tailwind,
which Kindling uses, does this for you). Dev tools show the box model of any element as a coloured diagram.

### Units
- `px`: CSS pixels, fixed. Good for borders and small details.
- `rem`: relative to the root font size, so it grows if the user enlarges text in the browser.
- `em`: relative to the element's own font size (Kindling's `code` uses `font-size: 0.9em`).
- `%`: relative to the parent's size.

### Custom properties (CSS variables) and design tokens
A **custom property** is a named value you define once and reuse:

```css
:root { --accent: #6ee7b7; }
button { background-color: var(--accent); }
```

`:root` means the top of the page, so every element can read it. A set of these named by *role* rather than
by look is called **design tokens**. Change a token once and the whole site follows, like changing a price in
the master price list instead of on every menu.

### Color contrast
Text must stand out from its background. WCAG 2.2 success criterion 1.4.3 (level AA) asks for a contrast ratio
of at least **4.5:1** for normal text and **3:1** for large text. Light grey text on white fails; the same grey on
near-black may pass.

## Example: Kindling's tokens and lesson styles
`frontend/src/styles/tokens.css` defines every color, size and corner radius once, named by role:

```css
:root {
  --bg: #15171c;        /* the page */
  --surface: #1b1e24;   /* cards */
  --text: #e8eaed;
  --text-muted: #9aa3ad;
  --accent: #6ee7b7;
  --corner-card: 10px;
}
```

The comment at the top explains why they're named `--accent` and not `--green`: a light theme later is "one
more block that redefines these, with no component changes". And `frontend/tests/tokens.test.ts` checks each
text/background pair against 4.5:1 every time tests run, so a low-contrast color can't sneak in.

`frontend/src/styles/index.css` then styles the page and the lesson you're reading now:

```css
html, body {
  background-color: var(--bg);
  color: var(--text);              /* inherited by all text inside */
  font-family: var(--typeface-sans);
}
:focus-visible {                   /* pseudo-class: keyboard focus only */
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}
```

Lesson headings are styled with descendant selectors such as `.lesson h2`, scoped so they only affect text
inside the lesson box, never the page's own headings. That's specificity doing useful work.

## Practice
1. Which wins for a paragraph: `p { color: red }` or `.note { color: blue }` on `class="note"`?
2. Two rules, both `.btn`, set different padding. Which applies?
3. An element is `width: 200px` with `padding: 20px` and a 1px border, without `border-box`. How wide is it on screen?
4. Which unit grows when the user increases the browser's default font size: `px` or `rem`?
5. Why is `--accent` a better token name than `--green`?
6. Grey text on a white card measures 3.2:1. Does it pass WCAG AA for body text?

*Answers:* 1. blue (a class is more specific than an element type) · 2. the one written later · 3. 242px (200 + 20 + 20 + 1 + 1) · 4. `rem` · 5. it names the role, so a theme can change the color without the name lying · 6. no: normal text needs 4.5:1 (3:1 is only enough for large text).

## Apply it
Add a `<style>` block inside the `<head>` of the recipe page you made in part 1 (`~/html-lab/index.html`).
1. Define tokens on `:root`: `--bg`, `--text`, `--accent`, and `--space: 16px`.
2. Style `body` with them, give `main` `padding: var(--space)`, and style `button` with the accent.
3. Add a `:focus-visible` rule with a 2px accent outline, and press Tab to see it.
4. Open dev tools (F12), select the button, and find the box model diagram. Change the padding live and watch it grow.
5. Check your text and background colors in Firefox's Accessibility panel (dev tools) or any WCAG contrast checker
   and adjust until body text is at least 4.5:1.

## Bridges
Specificity and "later wins" are the same reasoning you use for firewall rules and NixOS module priorities
(linux.nix_basics). Design tokens are the front-end version of a single source of truth, like a chart of
accounts in fin.accounting_basics. Part 3 uses these tokens to lay out pages that work on any screen.

## Summary
- A CSS rule is a selector plus property: value declarations.
- Conflicts resolve by importance, then specificity (id > class > element), then order (later wins).
- Every element is content + padding + border + margin; `border-box` makes `width` include padding and border.
- Custom properties (`--name`, read with `var()`) hold design tokens: one place to change colors and sizes.
- WCAG AA asks for 4.5:1 contrast for normal text, 3:1 for large text.
