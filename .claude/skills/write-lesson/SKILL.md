---
name: write-lesson
description: Write a lesson for a Kindling topic into kb/lessons/, with practice and an apply-it task. Use when the owner asks for a lesson on a topic id or name.
---

# Write a lesson

The argument is a topic id (e.g. `net.subnetting`) or name.

1. Read the topic entry, its prerequisites and any bridges that include it. Read `kb/profile.yaml` so the lesson fits the owner (A+ holder, little coding background).
2. For facts that change (exam objectives, codes, laws, prices, statistics), check a primary source and list it under `sources` in the frontmatter. Don't state changeable facts from memory.
3. Write `kb/lessons/<topic-id>.md`, following `kb/README.md`:
   - **Learn:** the core idea in plain language. Use one analogy from another field the owner studies.
   - **Example:** one worked example.
   - **Practice:** 3–5 exercises with answers in a collapsible `<details>` block.
   - **Apply it:** one real-world task. For electrical topics, only low-voltage, battery-powered or simulator tasks.
   - **Bridges:** 1–2 sentences on how this topic connects to other fields.
   - **Summary:** 3–5 bullets.
4. Fit the topic's `est_hours`. If the topic is more than about 2 hours, split it into numbered parts (`<topic-id>.part1.md`, ...).
5. Offer to run `/build-quiz` for the same topic.
