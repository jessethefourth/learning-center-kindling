---
id: lesson.mkt_seo.part2
topic: mkt.seo
part: 2
title: "On-page SEO and crawl controls: titles, links, robots.txt and noindex"
est_minutes: 40
sources:
  - https://developers.google.com/search/docs/fundamentals/seo-starter-guide
  - https://developers.google.com/search/docs/appearance/title-link
  - https://developers.google.com/search/docs/appearance/snippet
  - https://developers.google.com/search/docs/crawling-indexing/robots/intro
  - https://developers.google.com/search/docs/crawling-indexing/block-indexing
  - https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
---

## Learn
Part 1 was about *why* Google shows a page: it has to be crawled, indexed and useful. This part is the
hands-on side: the bits of HTML that help Google (and people) understand a page, and the controls that
decide what gets crawled or indexed. You're learning HTML in web.html_css; the tags here are ordinary
HTML, nothing special.

### The page's label: `<title>` and meta description
```html
<head>
  <title>Sourdough troubleshooting: dense crumb, flat loaves | Riverside Bakery</title>
  <meta name="description" content="Why your sourdough is dense or flat, and five fixes from our head baker, with photos of each stage.">
</head>
```
- The **`<title>`** is the main source for the blue **title link** in Google's results. Google's
  guidance: give every page a title; make it descriptive and concise; avoid vague text like "Home";
  avoid keyword stuffing and identical boilerplate across pages; brand it briefly (site name at the start
  or end, with a separator). Google also says title link generation is automated and it may use other
  sources (headings, link text) if the title doesn't describe the page well. Google states no length limit,
  but long titles get cut to fit the screen.
- The **meta description** is a short summary. Google builds the **snippet** (the grey text) mostly
  from page content, and uses the meta description only *sometimes*, when it describes the page more
  accurately. Google's advice: unique per page, an accurate summary, useful details (price, date,
  author) where relevant, not a list of keywords.

### Inside the page
- **Headings** (`<h1>`, `<h2>`): use them to structure the page for readers. Google says order and
  count don't matter to it, but a clear main heading helps people.
- **Link text** (anchor text, the clickable words): Google's starter guide says it tells users and Google
  about the page you link to, so write "our sourdough troubleshooting guide", not "click here".
- **Alt text** on images: a short description of what the image shows and how it relates to the page.
  It's also essential for screen-reader users (accessibility).
- **Descriptive URLs:** `/guides/sourdough-troubleshooting` beats `/p?id=8812` for people, and words in
  a URL can appear as breadcrumbs. (Google says keywords in the URL otherwise have hardly any effect.)
- **Duplicates:** the same page at several addresses is not a spam violation, says Google, but it wastes
  crawling. Redirect to one version, or mark the preferred one with `<link rel="canonical" href="...">`.

### Crawl and index controls: don't mix them up
This is where people (and security teams) get caught out.

| Tool | Controls | Keeps a page out of Google's results? |
| --- | --- | --- |
| **robots.txt** (file at the site root) | Which URLs crawlers *may fetch*; mainly to avoid overloading the server | **No.** Google says it is "not a mechanism for keeping a web page out of Google". A blocked URL can still be listed if other sites link to it. |
| **noindex** (`<meta name="robots" content="noindex">` or the `X-Robots-Tag: noindex` HTTP header) | Whether a crawled page *may be indexed* | **Yes**, once Google crawls the page and sees it. The page must *not* be blocked in robots.txt, or Google never sees the rule. |
| **Password / login** | Who can see the page at all | Yes, and it's the only one that also stops people. |
| **Sitemap** (XML list of your URLs) | Helps Google discover pages | Not a control. Google says it doesn't guarantee everything listed gets crawled or indexed, and a small, well-linked site may not need one. |

**Security analogy:** robots.txt is a "Staff only" sign on an unlocked door. Polite visitors obey it;
anyone else reads it as a map of the interesting rooms. Attackers routinely check robots.txt during
reconnaissance. Noindex is asking the librarian not to put a book in the catalogue. Only a password
(authentication) actually locks the door. Never rely on robots.txt to hide admin pages.

## Example: fixing a bakery's guide page
Before:
```html
<title>Home</title>
<meta name="description" content="bread, sourdough, bread bakery, best bread, bread near me">
...
<img src="IMG_4410.jpg">
<a href="/p?id=8812">Click here</a>
```
Problems, each matched to Google's guidance: a vague title ("Home"); a keyword-list description instead of
a summary; an image with no alt text; link text that says nothing; a URL made only of an ID.

After:
```html
<title>Sourdough troubleshooting: dense crumb, flat loaves | Riverside Bakery</title>
<meta name="description" content="Why your sourdough is dense or flat, and five fixes from our head baker, with photos of each stage.">
...
<img src="crumb-underproofed.jpg" alt="Cut sourdough loaf with a tight, gummy crumb from underproofing">
<a href="/guides/sourdough-troubleshooting">our sourdough troubleshooting guide</a>
```
The bakery also has a staff-only `/admin/` area listed in robots.txt "to hide it". The fix is to put it
behind a login (and add noindex for good measure), and take it out of robots.txt so it isn't advertised.

None of this guarantees a ranking; it makes the page clearer to Google and to people, which is what
Google's guidance asks for.

## Practice
1. Does Google always use the `<title>` element for the title link?
2. Is there a Google-stated maximum length for a meta description?
3. You add a page to robots.txt *and* put a noindex tag on it. Why might it still show up in results?
4. Which is better link text: "click here" or "our holiday opening hours"? Why, per Google?
5. A product page is reachable at three URLs. Is that a spam violation? What does Google suggest?
6. Kindling is a private app on 127.0.0.1. Its `frontend/index.html` has `<title>Kindling</title>`.
   For a public site, what would Google's title guidance suggest improving?

*Answers:* 1. No: it's automated and may use headings, link text or other sources. · 2. No; snippets are just truncated to fit the device. · 3. robots.txt stops Google crawling the page, so it never sees the noindex; if other sites link to it, the URL can still be listed. Remove the robots.txt block so noindex can work. · 4. "Our holiday opening hours": link text tells users and Google about the destination. · 5. Not a spam violation, but wasteful; redirect to one URL or use rel="canonical". · 6. Each page should have its own descriptive title (e.g. "Today's plan | Kindling"), not the same text everywhere. (Kindling itself is local-only and never public, so search doesn't apply to it.)

## Apply it
Pick any public website you use (a recipe site works well). In Firefox or Chrome, press Ctrl+U to view
the page source and find: the `<title>`, the meta description, two images' `alt` attributes and two
links' text. Then open `https://that-site/robots.txt` and read what it disallows. Score the page against
Google's guidance from this lesson (one line each), and note anything in robots.txt that looks like it's
trying to *hide* something rather than save crawl load. Finally, run `curl -sI https://that-site/ | grep
-i x-robots` to see whether the site sends an X-Robots-Tag header.

## Bridges
This connects straight to **web.html_css** (the tags are ordinary HTML) and to security
reconnaissance in **sec.attack_surface**: robots.txt is public, so anything it lists is a hint, not a
lock. Alt text and clear link text also serve accessibility, which helps every user, not just Google.

## Summary
- Write a unique, descriptive `<title>` per page; Google may still generate a title link from other sources.
- Meta descriptions are used only sometimes for snippets; make them accurate summaries, not keyword lists.
- Descriptive link text, alt text and readable URLs help people and Google understand a page.
- robots.txt controls crawling, not indexing; noindex controls indexing and needs the page to be crawlable; only a login actually hides a page.
- Sitemaps help discovery but guarantee nothing; duplicates are fixed with redirects or rel="canonical".
