# Design: "Workbench"

Kindling's look: dark, developer-tool feel, compact and calm. Approved 2026-12-12 from the Today-screen
mockup ("E · Workbench, final"). Dark only for now; the tokens are named so a light theme can be added
later without touching components.

**The rule (also in CLAUDE.md):** screens use tokens and shared components. No raw hex values, no
Tailwind palette colors, no `dark:` variants and no one-off styles in `src/pages/` or
`src/components/`. `frontend/tests/designRules.test.ts` enforces this on every `make test`.

## Where things live
| What | File |
| --- | --- |
| Tokens (colors, type, radii, motion) | `frontend/src/styles/tokens.css` |
| Tailwind mapping, base styles, motion, lesson text | `frontend/src/styles/index.css` |
| Shared components | `frontend/src/components/ui/` (import from `components/ui`) |
| Data colors (fields, score factors) | `frontend/src/lib/graphElements.ts`, `frontend/src/lib/factors.ts` |
| Tokens read from code (the graph's canvas) | `frontend/src/lib/tokens.ts` (`cssVar`) |
| Contrast math | `frontend/src/lib/contrast.ts`, checked by `frontend/tests/tokens.test.ts` |

## Tokens
Named by role, never by look. Tailwind's built-in palette is switched off (`--color-*: initial`), so
only these colors exist as classes.

| Token | Value | Tailwind | Used for |
| --- | --- | --- | --- |
| `--bg` | `#15171c` | `bg-bg` | the page |
| `--surface` | `#1b1e24` | `bg-surface` | cards, unselected picker buttons |
| `--surface-raised` | `#23272f` | `bg-surface-raised` | active nav item, inputs, skeletons, hovers |
| `--border` | `#2a2e37` | `border-border`, `bg-border` | card edges, dividers, progress track |
| `--text` | `#e8eaed` | `text-text` | body text |
| `--text-muted` | `#9aa3ad` | `text-muted` | subtitles, labels, hints |
| `--accent` | `#6ee7b7` | `bg-accent`, `text-accent`, `border-accent` | primary actions, progress, "done", status, focus ring |
| `--accent-text` | `#a7f3d0` | `text-accent-text` | accent-colored text (links, outlined buttons, success) |
| `--on-accent` | `#0d2a20` | `text-on-accent` | text on a filled accent background |
| `--bridge` | `#b4a7f5` | `text-bridge`, `border-bridge` | bridges only |
| `--bridge-text` | `#d4ccfa` | `text-bridge-text` | bridge-colored text |
| `--danger` | `#fca5a5` | `text-danger`, `border-danger` | errors only |

Shape: `--corner-button` 6px (`rounded-button`: buttons, nav items), `--corner-panel` 8px
(`rounded-panel`: small panels), `--corner-card` 10px (`rounded-card`: cards).

Spacing: 4, 8, 12, 16, 24, 32, 40px, which are Tailwind steps 1, 2, 3, 4, 6, 8, 10 (`p-4` = 16px).
Other steps fail the design-rules test. The one exception is the button's 22px side padding, which is
part of the button spec and lives inside `Button`.

Motion: `--duration-fast` 150ms for hover and press (Tailwind's default transition), `--duration-route`
200ms for the page fade, `--motion-ease` ease-out. CSS transitions only, no animation library. Under
`prefers-reduced-motion: reduce` every animation and transition is switched off.

## Type
IBM Plex Sans (400, 600, 700) for text and headings; IBM Plex Mono (400, 600) for labels, dates,
durations, topic IDs and numbers. Both are self-hosted from the `@fontsource` npm packages (Latin
subset, which covers Spanish accents), imported once in `main.tsx`. Vite copies the font files into the
build, so the CSP stays `'self'` only.

| Role | Size / weight | Tailwind |
| --- | --- | --- |
| Page title | 34 / 600 | `text-title font-semibold` |
| Section title | 16 / 600 | `text-section font-semibold` |
| Body | 15 | (default) |
| Secondary | 14 | `text-secondary` |
| Mono label | 13 | `font-mono text-label` |
| Mono tag | 12 | `font-mono text-tag` |

## Components (`src/components/ui`)
| Component | What it is |
| --- | --- |
| `Button`, `ButtonLink` | Rectangular, 6px corners, weight 700, at least 48px tall, `0 22px` padding, label never wraps. `primary` = filled accent with on-accent text (one per view); `secondary` = transparent, 2px accent border, accent-text; `bridge` = the same in the bridge colors, bridges only. `square` makes a 48px icon button (give it an `aria-label`). |
| `Segmented` | Separate 6px buttons, 44px tall, 8px apart. Selected = filled accent; others = surface with muted text. Uses `aria-pressed`. The Today time picker and the Careers view switch. |
| `Card`, `CardHeader` | Surface background, 1px border, 10px corners, 16px padding (`pad={false}` for lists that run edge to edge). |
| `Panel` | The smaller 8px-corner box: results, notes, the sidebar footer. `raised` gives it the raised surface. |
| `TaskRow` | A numbered queue row: mono number (accent, or bridge for bridges), title and muted subtitle, mono duration, an action on the right. On narrow screens the duration and action wrap to their own right-aligned line; long titles wrap instead of overflowing. |
| `ProgressBar` | 8px, border-colored track, accent fill, with `role="progressbar"`. |
| `Tag`, `TopicChip` | `Tag` is a 12px mono label (topic IDs), not clickable. `TopicChip` is a 44px link to a topic. |
| `Sidebar` | (in `components/`) Fixed on the left on wide windows, active item on the raised surface, footer box showing `127.0.0.1:<port> · local only` with the status dot in the accent (danger and "backend offline" when the backend doesn't answer). |
| `Page`, `PageHeader`, `SectionTitle` | Page padding and width; the title block (optional mono line above, description below, actions on the right). |
| `EmptyState` | A dashed panel with a title, a hint and an optional way forward. |
| `Skeleton`, `PageSkeleton` | Raised-surface blocks the size of what's loading, gently pulsing. |
| `Input`, `Select`, `Checkbox` | 44px form controls. `Checkbox` makes the whole labeled row clickable. |
| `Notice` | A one-line status: `danger`, `success` or `muted`. Errors are announced (`role="alert"`). |
| `TextLink` | A link on its own line ("← Graph"), padded to 44px. Links inside sentences stay plain. |

## Layout
A grid: the sidebar (200–220px) and a fluid main column. Below the `md` breakpoint (768px) the
sidebar sits above the content and its links wrap into rows. Pages start right after the sidebar
(`Page` widths: narrow 768px for reading, normal 1024px, wide 1152px for two-column pages). The graph
uses the full height and width.

## Smoothness
- **Skeletons, not blank screens.** Each loading state is shaped like what replaces it, so nothing jumps
  (no layout shift) when data arrives.
- **Keep the old data while refetching.** Changing the Today time budget or a News filter keeps the old
  list on screen, dimmed, until the new one lands (TanStack Query `keepPreviousData`).
- **Route changes** fade in over 200ms (opacity only, so nothing moves).
- Reduced motion turns all of it off.

## Accessibility
- **Contrast.** Every text token reaches WCAG AA 4.5:1 on every background it can sit on. The test
  re-computes these whenever tests run, so a token change that breaks one fails the build:

  | Text \ background | `--bg` | `--surface` | `--surface-raised` |
  | --- | --- | --- | --- |
  | `--text` | 14.88 | 13.85 | 12.42 |
  | `--text-muted` | 7.02 | 6.53 | 5.86 |
  | `--accent` | 11.76 | 10.95 | 9.82 |
  | `--accent-text` | 13.98 | 13.02 | 11.67 |
  | `--bridge` | 8.36 | 7.78 | 6.98 |
  | `--bridge-text` | 11.80 | 10.99 | 9.85 |
  | `--danger` | 9.45 | 8.80 | 7.89 |

  `--on-accent` on `--accent` (filled buttons): 10.06. The focus ring (`--accent`) against `--border`:
  8.92 (UI parts need 3:1).
- **Focus.** A 2px accent outline, 2px out from the edge, on every control, shown for keyboard focus
  (`:focus-visible`).
- **Targets.** Every control is at least 44px tall: buttons 48, picker buttons, nav items, chips, form
  fields and checkbox rows 44. Links inside running text are exempt (WCAG 2.5.8 inline exception).
- **Not by color alone.** Status always has words too ("unverified", "backend offline", "Correct").

## Data colors
Field colors (one per field in `kb/domains.yaml`) and score-factor colors are **data**, not theme: they
tell categories apart on the graph and in score bars. They're the lighter (400) shades so they read on
the dark background (every one is at least 5.6:1 against `--bg`), and the field or factor name is
always written next to them. The bridge factor uses `--bridge`. These hex values live in `src/lib`,
outside the design-rules check.

## Adding a light theme later
Add a block that redefines the color tokens, e.g. `:root[data-theme='light'] { --bg: …; … }`, and set
`color-scheme`. Add the light pairs to `tokens.test.ts`. No component should need to change; if one
does, it was using something other than a token.
