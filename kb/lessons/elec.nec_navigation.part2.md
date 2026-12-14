---
id: lesson.elec_nec_navigation.part2
topic: elec.nec_navigation
part: 2
title: "Inside an article: sections, definitions, exceptions, notes and tables"
est_minutes: 35
sources:
  - https://iaeimagazine.org/standards/how-to-use-the-nec/
  - https://www.ecmweb.com/test-measurement/article/20902862/tip-of-the-week-insights-from-nec-article-90-part-3
  - https://iaeimagazine.org/electrical-fundamentals/the-fourth-conductor-where-the-termination-limit-stops-governing-and-derating-takes-over/
---

## Learn
Part 1 gave you the map of the book. This part is about reading one page of it correctly. Every rule
lives at an **address**, and every piece of text on the page has a **status**: binding or not.

### Reading an address
Take a made-up but correctly shaped reference: **110.26(A)(1)**.

| Piece | Meaning |
| --- | --- |
| **110** | Article 110 (Chapter 1, because it's in the 100s) |
| **.26** | Section 26 of that article |
| **(A)** | First lettered subdivision |
| **(1)** | First numbered item under (A) |

Big articles are also split into **Parts** with Roman numerals (Part I, Part II...). **Part I is
usually general and applies to the later parts.** So if you jump straight to Part III, glance back at
Part I too.

Some articles use **parallel numbering**: in Chapter 3, many wiring-method articles put the scope at
**.1** and "uses permitted" at **.10**, so once you know one, you can guess where the same topic sits
in the next.

### Definitions: Article 100
A word in the NEC can mean something narrower than everyday English. Since the 2023 edition, nearly all
definitions live together in **Article 100**. Before you argue about a rule, look up its key word there.
For example, the code treats an *overload* and a *fault* (like a short circuit) as different things,
and a rule about one doesn't automatically cover the other.

### Binding or not?
| You see | Status |
| --- | --- |
| **"shall"** / **"shall not"** | Mandatory requirement |
| **"shall be permitted"** / **"shall not be required"** | Permissive: an allowed option, not an obligation |
| **Exception** (printed right after a rule) | Changes **only the rule it follows**; it doesn't float free to other sections |
| **Informational Note** | Explanation or a pointer to another document. **Not enforceable.** Several notes under one rule are numbered |
| **Informative annex** | Background and examples. **Not enforceable** |

A common exam trap: an informational note can contain a number or a recommendation that sounds
like a rule, but it isn't one. Another: applying an exception from one section to a
different section.

### Tables
Tables carry a lot of the code's numbers. Two kinds:
- **Tables inside an article**, numbered after their section: the best known is **Table 310.16**, the
  conductor ampacity table (how much current a wire size may carry, with columns for different
  insulation temperature ratings). It's surrounded by rules that adjust those numbers, for example when
  several current-carrying wires share one raceway. A table is never the whole answer: read the section
  around it and the notes under it.
- **Chapter 9 tables**, used only when a rule refers to them (for example, how full a conduit may be
  filled).

**Analogy (security policy):** a bank's security policy has the policy statement ("all admin logins
shall use MFA"), a documented exception approved for one specific system ("the legacy teller terminal
is exempt from *this* control"), and guidance notes ("see the vendor's hardening guide"). Auditors
enforce the statement and the specific exception, not the guidance. The NEC reads the same way.

## Example: reading a section like an inspector
A study partner says: "The informational note under that section says X, so you have to do X." You
check:
1. **Is it a rule?** It's an informational note, so it's explanation only. Not enforceable by itself.
2. **Is there a "shall"?** Read the section text above the note. If the requirement isn't there, the note
   doesn't create one.
3. **Any exceptions?** Read directly below the rule. If there's an exception, check whether its
   conditions match your situation. If they do, the exception applies, but only to that rule.
4. **Any defined terms?** Look up key words in Article 100.
5. **Is a table involved?** If the rule points to Table 310.16 or a Chapter 9 table, use the table *plus*
   any adjustments the rule requires.

Result: you explain that the note is helpful advice, the binding part is the "shall" sentence above it,
and the exception doesn't apply because its conditions aren't met.

## Practice
1. In the reference 314.16(B)(1), what is "314"?
2. A sentence reads "...shall be permitted to be installed..." Is that a requirement or an option?
3. An exception follows section 300.X. Can you use it to get out of a rule in section 310.Y?
4. Are informational notes enforceable?
5. Where would you look up the code's meaning of a word in the 2023 edition?
6. You found the right row in Table 310.16. Why aren't you finished yet?

*Answers:* the article number (Article 314, in Chapter 3) · an option (permissive) · no: an exception applies only to the rule it follows · no · Article 100 · the surrounding rules and table notes may adjust the value (for example, several conductors in one raceway).

## Apply it
In the free NFPA online reader, open Article 725 (Class 2 and Class 3 power-limited circuits, the
low-voltage wiring you'll meet in the low-voltage topic). Without copying any text, write in your own
words: its Parts (I, II, III...) and what each covers; one sentence that uses "shall"; one that uses
"shall be permitted"; one exception and the rule it belongs to; and one informational note. Then look up
one of its key terms in Article 100. Keep this as your "anatomy of an article" sheet.

## Bridges
This is the same skill as reading an RFC (MUST versus MAY) or a CompTIA exam objective list: separating
binding requirements from commentary. In FinTech compliance, PCI DSS also separates requirements from
"guidance" columns, and auditors only test the requirements.

## Summary
- Addresses read article.section(letter)(number); large articles have Roman-numeral Parts, and Part I usually applies to the rest.
- Definitions live in Article 100 (since 2023); look up key words before applying a rule.
- "Shall" is mandatory; "shall be permitted" is an option; exceptions modify only the rule they follow.
- Informational notes and informative annexes explain but aren't enforceable.
- Tables (like Table 310.16) come with rules and notes that adjust them; Chapter 9 tables apply only when referenced.
