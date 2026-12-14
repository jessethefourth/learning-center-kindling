---
id: lesson.mkt_seo.part1
topic: mkt.seo
part: 1
title: "How search works and what Google asks for"
est_minutes: 35
sources:
  - https://developers.google.com/search/docs/fundamentals/how-search-works
  - https://developers.google.com/search/docs/fundamentals/seo-starter-guide
  - https://developers.google.com/search/docs/fundamentals/creating-helpful-content
  - https://developers.google.com/search/docs/essentials/spam-policies
---

## Learn
**Search engine optimization (SEO)** is making web pages easy for search engines to find and
understand, and genuinely useful to the people who land on them. It's the "earned" side of search,
next to the paid search ads from mkt.digital_marketing.

A warning before we start: the internet is full of confident SEO advice ("Google ranks pages with 2,000
words higher", "you need keywords in your domain"). Most of it is guesswork. Google keeps its ranking
system private, so in Kindling we only state what **Google documents itself** in Google Search Central.
When you meet an SEO claim, ask "where does Google say that?"

### The three stages (from Google's "How Search works")
1. **Crawling:** automated programs (Google's is **Googlebot**) find pages, mainly by following links,
   and download their text, images and video.
2. **Indexing:** Google analyses each page and stores what it learns in its **index**, a huge database.
   Near-duplicate pages are grouped, and one is chosen as the **canonical** (the representative copy).
3. **Serving:** when someone searches, Google picks the pages it judges most relevant and highest
   quality from the index, taking things like the searcher's location, language and device into account.

Google is clear about limits: it doesn't guarantee that it will crawl, index or serve any page; not every
page it processes gets indexed; ranking is done programmatically; and it says it "doesn't accept payment
to crawl a site more frequently, or rank it higher". Ads are a separate, labelled product.

**IT analogy:** this is a help desk knowledge base. Crawling is collecting every article; indexing is
tagging and filing them (and merging duplicates); serving is the search box returning the best article
for a ticket. If an article was never collected or filed, no amount of polish makes it show up.

### What Google asks for: people-first content
Google's guidance on helpful content says its systems aim to surface content "created primarily for
people, and not to manipulate search engine rankings". It suggests asking yourself questions such as:
- Does the page offer original information, research or analysis, or just rewrite other sources?
- Would someone bookmark it or recommend it?
- Is it clear who made it and why they know about the subject?
- Did the reader leave having learned enough to reach their goal?

Google also lists warning signs of "search engine-first" content: writing mainly to attract search
visits, covering lots of unrelated trending topics, summarising others without adding anything, and
writing to a word count because you think Google prefers one. Google's answer to that last one is that
it doesn't.

**E-E-A-T** (experience, expertise, authoritativeness, trustworthiness) is a framework from Google's
guidance; it says trust is the most important part. Google states E-E-A-T is **not** itself a specific
ranking factor: its systems use a mix of signals that tend to line up with it.

### Myths Google itself addresses
From Google's SEO Starter Guide:
- Google Search **doesn't use the keywords meta tag**.
- There's **no magic word count** target.
- Keywords in the domain name or URL path have hardly any effect beyond showing in breadcrumbs.
- Heading order and the number of headings don't matter to Google (they still matter for readers and
  accessibility).
- Changes can take anywhere from hours to months to show; Google suggests waiting a few weeks before
  judging.

### What gets you in trouble: spam policies
Google's spam policies list practices that can get a page demoted or removed, including **keyword
stuffing** (cramming a page with repeated words), **cloaking** (showing Google different content than
people), **hidden text**, **link spam** (for example buying links that pass ranking credit; paid links
should be marked `rel="sponsored"` or `rel="nofollow"`), **scaled content abuse** (mass-producing pages
mainly to rank) and **sneaky redirects**. Cloaking should sound familiar from security: it's the same
trick phishing kits use to hide from scanners.

## Example: is this page people-first?
Two pages target the search "how to sharpen a chef's knife".

**Page A:** 2,500 words, the phrase "how to sharpen a chef's knife" appears 40 times, a stock photo,
no author, the actual steps buried under a history of steel, and the last third is links to buy
sharpeners.

**Page B:** written by a line cook who says so in a short byline; the steps come first, with
photos of their own whetstone at each angle; a short "common mistakes" section; one honestly labelled
affiliate link.

Using Google's own questions: Page B shows first-hand experience, is clear about who wrote it, and the
reader can finish the job. Page A shows warning signs (writing to a length, repeating keywords to the
point of keyword stuffing) that Google's guidance names. We can't say exactly how Google will rank
either page, because Google doesn't publish that, but only Page B matches what Google says it's looking
for.

## Practice
1. Name the three stages of Google Search in order.
2. A friend says "pay Google and you'll rank first in the free results". What does Google say?
3. Does Google Search use the keywords meta tag?
4. Is E-E-A-T a specific ranking factor, according to Google?
5. A site shows Googlebot a clean article but shows visitors a page full of ads and redirects. What spam
   policy is that?
6. You changed your page titles yesterday and nothing has moved. What does Google suggest?

*Answers:* 1. Crawling, indexing, serving. · 2. Google says it doesn't accept payment to crawl more often or rank higher; ads are separate and labelled. · 3. No. · 4. No: Google uses a mix of signals that line up with it. · 5. Cloaking (possibly sneaky redirects too). · 6. Changes can take hours to months; wait a few weeks before judging.

## Apply it
Search Google for `site:` followed by a site you know well (for example a local restaurant's domain:
`site:example.com`). Google's starter guide says this is a quick way to see whether a site is in the
index. Count roughly how many results appear and look at the titles and snippets: are they clear? Then
pick one result and run it through four of Google's self-assessment questions above. Write one sentence
per question.

## Bridges
**mkt.digital_marketing** covered the paid side of search; SEO is the earned side, and the same
"useful to people first" idea runs through good content marketing. The crawl, index, serve pipeline
echoes **ai.llm_basics** too: retrieval systems also have to collect, store and rank documents before
they can answer.

## Summary
- Google Search works in three stages: crawling, indexing, serving; none is guaranteed and Google doesn't sell organic rank.
- Only state SEO claims Google documents; most "ranking factor" lists are guesses.
- Google asks for people-first content: original, clear about who made it, useful enough to finish the job.
- Google says it ignores the keywords meta tag and has no preferred word count; E-E-A-T isn't a ranking factor by itself.
- Spam policies (keyword stuffing, cloaking, link spam, scaled content abuse) can get pages demoted or removed.
