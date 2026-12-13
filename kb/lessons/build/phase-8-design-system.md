---
id: build.phase8_design_system
title: "Design systems: tokens, components and rules a computer can check"
teaches: [web.html_css, web.react, web.testing, sec.attack_surface]
phase: 8
est_minutes: 40
---

## What we built
Every screen in Kindling now shares one look, called **Workbench**: dark, compact and calm, with a
sidebar on the left. Before this, each screen picked its own grey shades and button styles, so nothing
quite matched and a change meant editing a dozen files. Now there is one file of **design tokens**
(the colors, sizes and timings), one folder of **shared components** (buttons, cards, queue rows) and
**tests** that fail if a screen sneaks in its own colors. The Today screen was rebuilt to match the
mockup you approved, including a new card of certification readiness bars.

(This lesson is numbered 8 so it lists after Phase 7. The SPEC's Phase 8, phone access, is separate
and still needs your approval.)

## The key idea: name things by their job, not their look
You already know this from wiring. In the US, the color of a conductor's insulation says what the
conductor *does*: white or gray for the grounded conductor (neutral), green or bare for equipment
ground. An electrician doesn't think "the green wire", they think "ground". If a building used a
different color for ground, every electrician who opened a box would still know the job, as long as
the rule is written down and followed.

Design tokens work the same way. The page background isn't "#15171c" scattered through 40 files.
It's `--bg`, defined **once**:

| Token (the job) | Value (the look today) |
| --- | --- |
| `--bg` | `#15171c` |
| `--surface` | `#1b1e24` |
| `--accent` | `#6ee7b7` (primary actions, progress, "done") |
| `--bridge` | `#b4a7f5` (bridges, and nothing else) |

Because components only ever say `bg-surface` or `text-accent`, changing a token re-colors the whole
app. A light theme later is a second block of values for the same names. No component changes, just
like repainting the cover plates without rewiring the house.

A **design system** is three layers stacked on that idea:
1. **Tokens:** the named values (colors, type sizes, corner radii, spacing, motion).
2. **Components:** building blocks made only from tokens (`Button`, `Card`, `TaskRow`).
3. **Rules:** how screens may use them ("no raw colors in screens"), written down *and* checked.

## Look at the code

**1. The tokens** (`frontend/src/styles/tokens.css`):
```css
:root {
  --surface: #1b1e24; /* cards */
  --accent: #6ee7b7; /* primary actions, progress, "done", status */
  --on-accent: #0d2a20; /* text on a filled accent background */
  --corner-card: 10px; /* cards */
  --duration-fast: 150ms; /* hover, press */
}
```
- `:root` means "the whole page". A **CSS variable** (custom property) starts with `--`, and anything
  can read it later with `var(--surface)`.
- The comments say each token's job, so nobody uses `--accent` for an error message.

**2. Mapping tokens into Tailwind** (`frontend/src/styles/index.css`):
```css
@theme inline {
  --color-*: initial; /* drop Tailwind's built-in palette: only our tokens exist */
  --color-surface: var(--surface);
  --color-accent: var(--accent);
  --radius-card: var(--corner-card);
}
```
- Tailwind makes a class for each `--color-…` it knows, so `--color-surface` gives you `bg-surface`,
  `text-surface` and `border-surface`.
- `--color-*: initial` deletes Tailwind's hundreds of stock colors (`red-600`, `neutral-200`...). If a
  screen tries one, there is simply no such class. The easiest way to follow a rule is to make breaking
  it impossible.

**3. A component built only from tokens** (`frontend/src/components/ui/Button.tsx`, shortened):
```tsx
const VARIANTS: Record<ButtonVariant, string> = {
  primary: 'bg-accent text-on-accent hover:bg-accent-text',
  secondary: 'border-2 border-accent text-accent-text hover:bg-surface-raised',
  bridge: 'border-2 border-bridge text-bridge-text hover:bg-surface-raised',
};
```
- Every screen asks for `<Button variant="primary">` and gets the same 48px-tall, 6px-cornered button
  with a label that never wraps. Fix the button once, and every screen is fixed.
- `variant` is a TypeScript **union type** (`'primary' | 'secondary' | 'bridge'`), so a typo like
  `"primery"` fails `make lint` before you ever see the page.

**4. A rule a computer can check** (`frontend/tests/tokens.test.ts`):
```ts
it.each(TEXT.flatMap((fg) => BACKGROUNDS.map((bg) => [fg, bg])))(
  '--%s on --%s reaches 4.5:1 (WCAG AA body text)',
  (fg, bg) => {
    expect(contrastRatio(t[fg], t[bg])).toBeGreaterThanOrEqual(4.5);
  },
);
```
- **Contrast ratio** compares how bright two colors look, from 1:1 (identical) to 21:1 (black on
  white). The web accessibility standard (WCAG) asks for at least 4.5:1 for normal text.
- This reads `tokens.css` itself, so if someone darkens `--text-muted` too far, `make test` fails and
  names the pair. The lowest pair today is muted text on the raised surface: 5.86:1.
- Its sibling, `designRules.test.ts`, scans every screen for hex colors, stock Tailwind colors and
  spacing off the 4/8/12/16/24/32/40px scale.

## Smoothness without a library
- **Skeletons:** while data loads, grey blocks the size of the real content show instead of a blank
  page, so nothing jumps when it arrives (designers call the jump "layout shift").
- **Keep the old data:** switching Today from 30 min to 1 hour keeps the old queue on screen, dimmed,
  until the new one arrives (`placeholderData: keepPreviousData` in `src/api/recommend.ts`).
- **Reduced motion:** some people get dizzy from movement and turn on "reduce motion" in their system
  settings. One CSS rule turns off every fade and pulse when that's on.

## Security angle
The new fonts are the security story, because **fonts are code your browser runs a parser on**.
- **Self-hosted, not a font service.** Loading fonts from a public font server would mean every page
  view tells a third party your IP address and when you study. It would also mean loosening the
  Content Security Policy beyond `'self'`. Instead, the `@fontsource` packages hold the font files,
  and Vite copies them into the build, so the browser only ever talks to 127.0.0.1.
- **New dependencies, checked.** `@fontsource/ibm-plex-sans` 5.3.1 and `@fontsource/ibm-plex-mono`
  5.3.2 are pinned to exact versions, with checksums in `package-lock.json`. They run no install
  scripts, depend on nothing else and are OFL-licensed. `make audit` reports them clean. Font parsers
  in browsers and operating systems have had serious bugs before, so "few, known, pinned" matters even
  for something as harmless-looking as a typeface.
- **The CSP didn't change.** The graph's canvas needs real colors, so `lib/tokens.ts` *reads* the
  tokens from the page instead of the app injecting a style tag (which the CSP would block).

Security+ connection: this is **supply chain risk** and **attack surface reduction**. Every outside
request or package is something to justify, pin and audit.

## Try it
Change the accent and watch the whole app follow, then break a rule on purpose.
1. Run `make web` and open http://127.0.0.1:5173.
2. In `frontend/src/styles/tokens.css`, change `--accent` to `#7dd3fc` (a light blue). Save. The
   Today buttons, progress bars, queue numbers and focus ring all change, with no other file touched.
3. Now change `--text-muted` to `#555b66` and run `cd frontend && npm test`.

*Hint:* read the failure's name. *Expected result:* the `--text-muted on --surface…` tests fail
because the ratio drops below 4.5:1. Put both values back (`#6ee7b7` and `#9aa3ad`) and the tests pass
again.

## Check yourself
1. Why is `--accent` a better token name than `--green`?
2. What does `--color-*: initial` do, and why does it help keep screens consistent?
3. What contrast ratio does body text need for WCAG AA?
4. Why are the fonts installed from npm instead of loaded from a font website?
5. What does a skeleton loader prevent?
