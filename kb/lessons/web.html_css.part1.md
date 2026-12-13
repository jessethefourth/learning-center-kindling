---
id: lesson.web_html_css.part1
topic: web.html_css
part: 1
title: "HTML: the structure of a page, and building it so everyone can use it"
est_minutes: 35
sources:
  - https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content
  - https://www.w3.org/TR/WCAG22/
  - https://html.spec.whatwg.org/multipage/
---

## Learn
Every web page is three layers, each with one job:

| Layer | Job | Kitchen analogy |
| --- | --- | --- |
| **HTML** (HyperText Markup Language) | What things *are*: headings, paragraphs, buttons, forms | The ingredients and the recipe structure |
| **CSS** (Cascading Style Sheets) | How things *look*: colors, spacing, layout | Plating and presentation |
| **JavaScript** | What things *do* when you interact | The cook acting on tickets |

This part is HTML. Parts 2 and 3 are CSS.

### Elements, tags and attributes
HTML is text with **tags** wrapped around content. An opening tag, content and a closing tag make an
**element**. **Attributes** go inside the opening tag and add details:

```html
<a href="/settings" class="nav-link">Settings</a>
```

`a` is the element (a link), `href` and `class` are attributes, `Settings` is the content. Some elements
have no content and no closing tag, such as `<img src="logo.png" alt="Kindling logo">` or `<input>`.
Elements nest inside each other like folders, forming a tree that the browser calls the **DOM** (Document
Object Model). Browser dev tools (F12) show you that tree live.

### The skeleton of every page
```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Kindling</title>
  </head>
  <body>
    ...what you see...
  </body>
</html>
```
- `<!doctype html>`: "this is modern HTML".
- `lang="en"`: tells screen readers which language to pronounce, and translators what to translate.
- `<head>`: information *about* the page (character set, title in the browser tab, styles). Not shown.
- `viewport` meta: makes phones show the page at its real width instead of a zoomed-out desktop view.
- `<body>`: everything that appears.

### Semantic HTML: use the element that says what it is
"Semantic" means "carrying meaning". A `<div>` is a generic box with no meaning. Specific elements tell
the browser, search engines and **screen readers** (software that reads a page aloud for blind users)
what each part is for:

| Element | Meaning |
| --- | --- |
| `<header>`, `<footer>` | Top and bottom of a page or section |
| `<nav>` | A block of navigation links |
| `<main>` | The main content (one per page) |
| `<aside>` | Side content, like a sidebar |
| `<section>`, `<article>` | A themed group; a self-contained piece |
| `<h1>`...`<h6>` | Headings, in outline order (one `h1`, then `h2`s under it, no skipped levels) |
| `<button>` | Something you click to *do* an action |
| `<a href>` | Something you click to *go* somewhere |
| `<ul>`, `<ol>`, `<li>` | Lists (unordered, ordered, list item) |
| `<label>`, `<input>`, `<select>` | Form fields and their names |

Screen reader users jump between **landmarks** (`header`, `nav`, `main`, `aside`) and headings the way you
jump between sections of a manual with the table of contents. A page built from nothing but `div`s has no
table of contents.

### Accessibility basics
Accessibility (often shortened to **a11y**) means people with disabilities can use the page. The
international standard is **WCAG** (Web Content Accessibility Guidelines) from the W3C; version 2.2 is
current. Its levels are A (minimum), AA (the usual target) and AAA (strictest). HTML-level rules:
- **Text alternatives (WCAG 1.1.1, level A):** every meaningful image needs `alt` text. A purely decorative
  image gets `alt=""` so screen readers skip it.
- **Labels:** every form field needs a `<label>` tied to it. Clicking the label also focuses the field.
- **Buttons are buttons:** a `<div>` made clickable with JavaScript can't be reached with the Tab key and
  isn't announced as a button. A real `<button>` gets keyboard support for free.
- **Visible focus (WCAG 2.4.7, level AA):** keyboard users must see which control is selected.

**Analogy (IT support):** semantic HTML is like labelling every port and cable in a rack. The equipment
works without labels, but the next tech (or a screen reader) can't find anything.

## Example: Kindling's sidebar
Kindling's pages are written in React (TSX files), which produces HTML. The sidebar in
`frontend/src/components/Sidebar.tsx` boils down to this HTML:

```html
<aside>
  <p>kindling_</p>
  <nav aria-label="Main">
    <a href="/">Today</a>
    <a href="/next">Next</a>
    <a href="/reviews">Reviews</a>
    ...
  </nav>
</aside>
```

- `<aside>` marks it as side content, separate from the page's main content.
- `<nav>` makes it a navigation landmark. `aria-label="Main"` names it, so a screen reader announces "Main
  navigation". (**ARIA** attributes add accessibility information that plain HTML can't express.)
- The links are real `<a>` elements because they go to other pages.

The page header in `frontend/src/components/ui/PageHeader.tsx` uses `<header>` with one `<h1>` for the
page title, and `SectionTitle` produces `<h2>` for sections: a clean heading outline. And the checkbox in
`frontend/src/components/ui/Field.tsx` wraps the input *inside* its `<label>`, which ties them together and
makes the whole row clickable.

`frontend/index.html` is the real skeleton: `lang="en"`, the charset and viewport metas, the `<title>`, and
one empty `<div id="root">` that React fills in.

## Practice
1. Which element should a "Save settings" control be: `<a>`, `<button>` or `<div>`?
2. A page has an `<h1>`, then jumps straight to `<h4>`. What's wrong?
3. What `alt` should a purely decorative divider image have?
4. Why does `<html lang="en">` matter to a blind user?
5. Name the landmark element for the page's primary content.
6. A form has `<input type="email">` with the word "Email" in a nearby `<span>`. What should replace the span?

*Answers:* 1. `<button>` (it does an action; links go somewhere) · 2. skipped heading levels break the outline; use `<h2>` · 3. `alt=""` (empty, so it's skipped) · 4. the screen reader picks the right pronunciation · 5. `<main>` · 6. a `<label>` tied to the input (wrap it, or use `for` with the input's `id`).

## Apply it
Make `~/html-lab/index.html` with the skeleton above. Inside `body`, build a recipe card for a dish you know
well: a `header` with an `h1`, a `nav` with two links, a `main` containing an `h2` "Ingredients" with a `ul`,
an `h2` "Method" with an `ol`, and a small `form` with a labelled number input "Servings" and a `button`.
Open it with `firefox ~/html-lab/index.html`. Then test it without a mouse: press Tab repeatedly and check
you can reach every link, the input and the button, and that you can see which one is focused. Finally open
dev tools (F12), Inspector tab, and expand the DOM tree.

## Bridges
Accessible, well-labelled forms are also secure forms: sec.appsec_owasp starts from knowing which HTML
elements send data where. Clean HTML is the base for web.javascript, which finds and changes elements by
their tags and ids, and for web.react, which writes this same HTML from components.

## Summary
- HTML = what things are, CSS = how they look, JavaScript = what they do.
- Elements are tags plus content; attributes add details; elements nest into the DOM tree.
- Use semantic elements (`header`, `nav`, `main`, `aside`, `button`, headings in order), not bare `div`s.
- WCAG is the accessibility standard: alt text, labels, real buttons and visible focus.
