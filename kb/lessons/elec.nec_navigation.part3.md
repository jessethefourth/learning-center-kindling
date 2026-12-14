---
id: lesson.elec_nec_navigation.part3
topic: elec.nec_navigation
part: 3
title: "Finding answers fast: the lookup method, exam habits and the 2026 changes"
est_minutes: 35
sources:
  - https://iaeimagazine.org/standards/how-to-use-the-nec/
  - https://cablinginstall.com/standards/article/14276764/revisions-to-cable-requirements-in-the-2023-national-electrical-code
  - https://www.dli.mn.gov/sites/default/files/pdf/NEC-2026-adoption-review-092525-minutes.pdf
  - https://www.dli.mn.gov/sites/default/files/pdf/NEC-2026-adoption-review-092525-change-summary.pdf
  - https://www.ecmag.com/magazine/articles/article-detail/beyond-the-general-requirements--changes-in-chapters-5-8
  - https://www.mikeholt.com/files/PDF/23_FREE_PDF_Fire_Alarm_Systems.pdf
  - https://ieci.org/wp-content/uploads/2026/07/Changes-to-the-National-Electrical-Code-2026-NEC-Edition-IEC-Webinar-One-Pager-1.pdf
---

## Learn
Licensing exams that use the NEC are usually **open book and timed**: the test isn't whether you
memorized the code, it's whether you can find the right rule quickly and read it correctly. This part
is the method.

### Two ways in: index and table of contents
- **Table of contents** (front): lists chapters and articles in order. Best when you already know the
  *kind* of thing: "this is a wiring method, so Chapter 3" or "this is a special condition, so Chapter 7".
- **Index** (back): alphabetical by keyword, often with several entries for one idea (ampacity shows up
  under both "Ampacities" and "Conductors"). Best when you only know a keyword.

### The five-step lookup
1. **Name the keyword** in the question, and translate everyday words into code words (Article 100
   helps: "wire" in conversation is usually "conductor" in the code).
2. **Find the article** with the index or the table of contents.
3. **Read the scope** (at the start of the article) to confirm you're in the right article, and check which
   **Part** applies.
4. **Read the rule, then everything attached to it:** the exception(s) right after it and any table it
   points to. Skim informational notes for pointers, but don't treat them as rules.
5. **Check for modifiers:** does a Chapter 5–7 article change this rule for the situation (a pool, a
   hazardous location, a limited-power circuit)? Does the rule send you to a Chapter 9 table?

### Low-voltage articles you'll meet (2023 edition)
The 2023 edition reorganized Chapter 7's limited-energy articles. Useful anchors for the low-voltage
topic:

| Article (2023) | Covers |
| --- | --- |
| **722** | Cables for power-limited and fault-managed circuits and optical fiber (new in 2023) |
| **724** | Class 1 power-limited circuits (moved out of 725) |
| **725** | Class 2 and Class 3 power-limited circuits (doorbells, thermostats, many control circuits) |
| **726** | Class 4 fault-managed power systems (new in 2023) |
| **760** | Fire alarm systems |
| **800** / **805** | General requirements for communications systems / communications circuits (Chapter 8) |

### Habits that save time
- **Tab the book** by chapter and for the articles you use most. Many exams allow tabs that are
  permanently attached; check your exam's rules before tabbing or highlighting.
- **Write the edition on your notes.** An answer that's right in one edition can be wrong in another.
- **Don't stop at the first hit.** Read to the end of the section: the exception that changes the answer
  is often the next paragraph.
- **Bring answers back to the address:** write "per 110.x(A)" in your notes, not a paraphrase from memory.

### The 2026 edition: what moved
NFPA 70-2026 started a multi-edition reorganization. Examples reported by state adoption reviews and
trade press: load calculations moved from Article 220 to a new **Article 120**; Chapter 7 was rebuilt
with new articles (including 720, 721 and 723); energy management systems moved to Article 130;
Chapter 8 now follows the general chapters like Chapters 5–7 do; and a new annex previews a further
restructure planned for the 2029 edition. Old study guides and videos may cite numbers that no longer
match the book in front of you, which is one more reason to know which edition your AHJ enforces.

**Analogy (IT support):** the NEC lookup is the same as working a ticket with a vendor knowledge base.
You search by keyword, confirm the article applies to your product *version*, read the whole article
including the "this does not apply if..." caveats, and cite the article number in the ticket. A tech
who answers from memory without checking the version gets the ticket reopened.

## Example: a lookup, start to finish
Question: "Which part of the code governs the cable from a doorbell transformer to the button?"
1. **Keyword:** a doorbell runs on a small transformer, so it's a **Class 2** circuit (power-limited).
2. **Article:** Index under "Class 2", or the table of contents: Chapter 7 (special conditions) →
   **Article 725** in the 2023 edition.
3. **Scope:** read the scope section at the start of the article to confirm Class 2 circuits are covered. Check its Parts for the one about
   installation and wiring methods.
4. **Rules and attachments:** the cable types themselves are in **Article 722**, which 725 points to.
   Read exceptions under each rule you use.
5. **Modifiers:** none for an ordinary house. (A fire alarm would send you to Article 760 instead.)

Answer: Article 725, with cable rules in Article 722 (2023 edition); confirm the edition your AHJ uses.

## Practice
1. You only know the keyword "ampacity". Index or table of contents?
2. Put the five-step lookup in order: check modifiers, find the article, name the keyword, read the
   scope, read the rule and its attachments.
3. In the 2023 edition, which article covers Class 2 and Class 3 power-limited circuits?
4. In the 2023 edition, which new article covers cables for power-limited circuits and optical fiber?
5. A 2020 study guide sends you to Article 220 for a dwelling load calculation, but you're using the
   2026 book. Where should you look?
6. Why write the edition on every page of your notes?

*Answers:* the index · keyword → article → scope → rule and attachments → modifiers · 725 · 722 · Article 120 (load calculations moved there in 2026) · rules and article numbers change between editions, and the AHJ enforces one specific edition.

## Apply it
Run a timed lookup drill in the free NFPA online reader (pick an edition and note which one; some
numbers differ from the 2023 tables in this lesson). Set a 3-minute timer for each:
(1) find the article that covers Class 2 circuits, (2) find where "plenum" is defined, (3) find the
article for fire alarm systems, (4) find the article for communications circuits, (5) find the article
for swimming pools. For each, record the address, the edition and your time. Repeat the drill next
week and compare times.

## Bridges
The lookup method is a troubleshooting method: define the problem, find the right reference, confirm
scope and version, read the caveats, document the source. It's the same loop you'll use for Network+
troubleshooting and CySA+ playbooks. Article 725 is where this topic meets the low-voltage topic (doorbells,
thermostats, PoE and security systems).

## Summary
- NEC exams are usually open book and timed: practice finding, not memorizing.
- Use the index for keywords and the table of contents when you know the kind of installation.
- Lookup: keyword → article → scope and Part → rule plus exceptions and tables → Chapter 5–7 modifiers.
- 2023 low-voltage anchors: 722 (cables), 724 (Class 1), 725 (Class 2/3), 726 (Class 4), 760 (fire alarm), 800/805 (communications).
- The 2026 edition renumbered and moved articles (e.g. 220 → 120); always note the edition.
