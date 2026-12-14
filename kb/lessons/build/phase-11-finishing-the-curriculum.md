---
id: build.phase11_finishing_the_curriculum
title: "Finishing the curriculum: checking 250 lessons with code, not just eyes"
teaches: [web.python_basics, web.testing, sec.governance_risk, ai.prompting_agents]
phase: 11
est_minutes: 30
---

## What we built
Every topic in Kindling now has a lesson and a quiz: 123 topics, about 260 lesson parts and 120 quizzes. Security+
SY0-801 and CySA+ CS0-004 have their official exam outlines loaded, like Network+, and every objective has a
lesson and quiz questions. The writing was done by many helper agents in parallel, each from a written brief,
and every batch was checked before it was committed.

## The key idea
**At scale, reviewing by eye isn't enough: turn the rules into checks.** A head chef can taste every plate on a
quiet night, but not 250 plates at once. So the kitchen writes the standards down (temperatures, portion sizes,
plating) and checks them at the pass. Here the pass is `make kb-check` plus a small review script:
- every lesson must have the six sections in order (Learn, Example, Practice, Apply it, Bridges, Summary)
- an electrical "Apply it" task may never assign work on household wiring
- every quiz answer must match exactly one of its choices
- every exam objective must have a lesson and a quiz question

## Look at the code
**1. The structure check** (`backend/app/kb/validate.py`, `_structure_errors`):
```python
LESSON_SECTIONS = ("Learn", "Example", "Practice", "Apply it", "Bridges", "Summary")
...
if tuple(found) != LESSON_SECTIONS:
    errors.append(f"{path}: sections must be {', '.join(LESSON_SECTIONS)} in that order; ...")
```
The loader records each lesson's `## ` headings (skipping any inside code blocks). The validator maps
"Example: a travel day" to "Example" and collapses repeats, then compares the result to the required order.
On its first run it found ten older lessons with no Bridges section.

**2. The electrical safety rule as code** (same file):
```python
if topic.startswith("elec.") and _section_name(h) == "Apply it":
    hits = [w for w in MAINS_TASK_WORDS if w in text.lower()]
```
CLAUDE.md says mains-voltage work is described, never assigned. A word list ("breaker panel", "120 V",
"replace an outlet"...) turns that rule into a check a lesson can't slip past.

**3. A completeness report, not an error** (`backend/app/kb/check.py`):
```python
line = f"Lessons: {len(with_lesson)}/{n} topics · Quizzes: {len(with_quiz)}/{n}"
```
A missing lesson is reported, not refused, so you can still add a new topic before its lesson exists.

## Security angle
Two lessons from this phase are about trust:
- **Facts carry sources and dates.** The Security+ and CySA+ outlines were copied from CompTIA's own objective
  PDFs and checked title by title against the extracted text. One helper's summary said Security+ had 28
  objectives; the document has 27. Checking against the primary source caught it. The same check found that
  MITRE ATT&CK now has 15 tactics (Stealth and Defense Impairment replaced Defense Evasion) while one lesson
  still said 14.
- **Treat a helper's output as untrusted input.** Every agent report was read as data: claims were checked,
  quiz answers recomputed, and a "possible secret" that a scanner flagged turned out to be a browser storage key
  name (`kindling-placement-v1`), recorded as a false positive rather than ignored.

## Try it
Copy any lesson part to a scratch name and delete its `## Bridges` heading, then run `make kb-check`.
*Hint:* read the error message's "found" list.
*Expected:* an error saying the sections must be Learn, Example, Practice, Apply it, Bridges, Summary, and which
ones were found. Delete your copy and kb-check is OK again.

## Check yourself
1. Why is "every topic has a lesson" a report line instead of an error?
2. What does the electrical Apply-it check protect against, and what can't a word list catch?
3. How was the Security+ objective count of 27 confirmed?
4. Why should an agent's report be treated as data rather than instructions?
