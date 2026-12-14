---
id: lesson.elec_nec_navigation.part1
topic: elec.nec_navigation
part: 1
title: "What the NEC is, who adopts it, and how the book is laid out"
est_minutes: 35
sources:
  - https://iaeimagazine.org/standards/how-to-use-the-nec/
  - https://www.ecmweb.com/test-measurement/article/20902862/tip-of-the-week-insights-from-nec-article-90-part-3
  - https://www.dli.mn.gov/sites/default/files/pdf/NEC-2026-adoption-review-092525-minutes.pdf
  - https://www.yorkcity.org/decd/bureau-of-permits-and-inspections/2021-ucc-code-update-and-implementation/
  - https://www.pa.gov/en/agencies/dli/programs-services/labor-management-relations/bureau-of-occupational-and-industrial-safety/uniform-construction-code-home.html
  - https://blog.heatspring.com/the-2026-national-electrical-code-is-now-available-online-for-free/
---

## Learn
The **National Electrical Code (NEC)** is the rulebook for safe electrical installations in the US. Its
official name is **NFPA 70**, because the National Fire Protection Association (NFPA) publishes it. A
new edition comes out every three years (2020, 2023, 2026...). This course uses the **2023 edition**
for article numbers and points out where the **2026 edition** moved things.

Two things surprise most newcomers:
1. **The NEC is not a law by itself.** It's a model standard. It only becomes enforceable when a state,
   county or city *adopts* it, sometimes with local amendments. The official who enforces it is the
   **AHJ** (authority having jurisdiction): usually the local electrical inspector or code office.
2. **Jurisdictions lag behind.** Many places enforce an edition or two behind the newest one. So
   "what does the code say?" always starts with "which edition does *this* AHJ enforce?"

### Pennsylvania
Pennsylvania adopts building codes through the **Uniform Construction Code (UCC)**, run by the
Department of Labor & Industry and enforced locally. The state's 2021 UCC update took effect on
**January 1, 2026**; the City of York's summary of it lists the **2020 NEC** as the electrical code
being enforced. Treat that as a starting point and confirm with the municipality you'd work in: local
code offices are the final word, and editions change with each update cycle.

Licensing is a separate matter: **Pennsylvania has no statewide electrician license.** Each
municipality (Philadelphia, Pittsburgh, Allentown and so on) sets its own license types, exams and
rules, and licenses don't transfer between cities. Exams for those licenses are often open-book NEC
exams, which is exactly why navigation is a skill worth practicing.

### How the book is organized
Article 90 (the Introduction) sets the scope and, in section **90.3**, explains the layout:

| Part of the book | What it holds | How it applies |
| --- | --- | --- |
| **Article 90** | Introduction: purpose, scope, how to read the code | Read it once; it explains the rest |
| **Chapters 1–4** | General rules: definitions (Article 100), general requirements (Article 110), wiring and protection, wiring methods and materials (e.g. Articles 300, 310), general equipment | Apply to **every** installation |
| **Chapters 5–7** | Special occupancies (e.g. hazardous locations), special equipment (e.g. Article 680, pools), special conditions (e.g. limited-power circuits) | **Add to or change** the general rules for that situation |
| **Chapter 8** | Communications systems (Articles 800, 805 and others) | In 2023: stands on its own, using Chapters 1–7 only where it points to them |
| **Chapter 9** | Tables (conductor properties, conduit fill...) | Apply **only where an earlier rule refers to them** |
| **Informative annexes** | Lettered annexes at the back (calculation examples, fill tables...) | Helpful, but **not requirements** |

Numbering follows the chapters: Chapter 3's articles are in the 300s, Chapter 7's in the 700s. Within
an article, sections are numbered like **110.26** (Article 110, section 26).

**Analogy (kitchen):** Chapters 1–4 are your restaurant's base recipes and food-safety rules, used for
every dish. Chapters 5–7 are the special-event sheets ("for the gluten-free banquet, change steps 3 and
7"). Chapter 9 is the conversion charts taped inside the cupboard: you only use one when a recipe says
"see chart". And the annexes are the chef's notes: useful, but no inspector will cite you for them.

### What changed in 2026 (so you're not confused later)
The 2026 edition began a large reorganization. For example, load calculations moved from **Article 220**
to a new **Article 120**, Chapter 8 lost its "stands on its own" status, and a new annex previews an
even bigger restructuring planned for 2029. Lesson part 3 comes back to this. NFPA lets anyone read
the current edition free online with an account (read-only; printed copies are sold).

## Example: "Which rules apply to a hot tub?"
A homeowner asks what the code says about wiring a backyard hot tub. A code navigator thinks:
1. **Edition:** which edition does this municipality enforce? (Check with the code office.)
2. **General rules (Chapters 1–4):** these always apply: definitions, general requirements,
   wiring methods.
3. **Special rules:** pools and spas are a special kind of equipment, so look in Chapter 6: Article
   **680**. Its Part I applies to everything in the article; later parts cover specific equipment.
4. **Where they conflict:** the Chapter 6 rule wins for the hot tub, because Chapters 5–7 modify
   Chapters 1–4.
5. **Tables:** use a Chapter 9 table only if one of those rules sends you there.

(Lesson only: the electrician does that wiring, not you.)

## Practice
1. What is the NEC's NFPA number?
2. True or false: a new NEC edition automatically becomes law everywhere when it's published.
3. Which chapters apply generally to every installation?
4. A rule in Chapter 5 says something different from a rule in Chapter 3 for a hazardous location. Which
   one governs in that location?
5. Do informative annexes contain enforceable requirements?
6. Who issues electrician licenses in Pennsylvania?

*Answers:* NFPA 70 · false: it must be adopted by a jurisdiction, and the AHJ enforces it · Chapters 1–4 · the Chapter 5 rule (Chapters 5–7 modify the general rules) · no · each municipality; there is no statewide license.

## Apply it
Create a free NFPA account and open the free read-only NEC (search the NFPA codes list for NFPA 70).
Without reading any rules in detail, map the book: write down each chapter's title and the first and
last article number in Chapters 1, 3, 7 and 8. Then visit your own municipality's or county's website
and find which code edition they say they enforce, and whether they license electricians. Save the
notes: they're your personal "where things are" page for the next two parts.

## Bridges
Reading the NEC is like reading a compliance framework in security: PCI DSS or NIST controls are also
model standards that only bind you when a contract or law adopts them, and they also split
requirements from guidance. The habit you built reading RFCs ("MUST" versus "SHOULD") transfers
directly to the NEC's mandatory and permissive wording (part 2).

## Summary
- The NEC is NFPA 70, revised every three years; it's enforceable only where a jurisdiction adopts it, and the AHJ enforces it.
- Pennsylvania adopts codes through the UCC; confirm the edition with the local code office. PA licensing is municipal, not statewide.
- Chapters 1–4 apply generally; 5–7 modify them for special occupancies, equipment and conditions; 8 covers communications; 9 is tables used only when referenced.
- Informative annexes and the like help you understand but aren't requirements.
- The 2026 edition renumbered several articles (e.g. load calculations 220 → 120), so always check which edition you're reading.
