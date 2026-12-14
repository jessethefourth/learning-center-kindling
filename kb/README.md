# Knowledge base formats

All files are YAML (`yaml.safe_load` only) or Markdown with YAML frontmatter.
IDs are `field.slug`, lowercase, with underscores (e.g. `net.subnetting`). IDs never change once created;
to retire a topic, set `retired: true`.

## kb/topics/*.yaml
A list of topics. Required fields:
```yaml
- id: net.subnetting
  title: Subnetting and CIDR
  field: net                     # must exist in domains.yaml
  summary: One sentence on what you'll be able to do.
  prereqs: [net.osi_tcpip]       # topic ids; may cross fields
  difficulty: 3                  # 1 (intro) to 5 (advanced)
  est_hours: 6
  utility: {everyday: 1, civic: 2, demand: 4}   # each 0-5; see docs/RECOMMENDER.md
  keywords: [subnet, cidr, netmask]             # for news tagging and search
```
Optional: `baseline: aplus` (covered by the owner's A+), `barrier_tier` (default 0), `utility_note`,
`careers: [career ids]`, `certs: [cert ids]`, `retired: true`.

`utility` values in the seed files are first estimates. Refine `demand` with BLS data and cite it in `utility_note`.

## kb/bridges.yaml
```yaml
- id: bridge.poe_power
  title: PoE power budgets
  connects: [elec.ohms_law, net.network_hardware]  # 2+ topics from 2+ different fields
  why: One sentence on why knowing both fields helps here.
  topic: elec.low_voltage                          # optional: a topic that teaches the bridge itself
```

## kb/careers.yaml, kb/certifications.yaml
See the comments at the top of each file. Every factual record needs `sources:` and `verified_on:`, or `status: unverified`.

## kb/lessons/<topic-id>.md (or <topic-id>.part<N>.md)
Every topic lesson must use these `## ` sections in this order (kb-check enforces it): Learn, Example (a
subtitle such as "Example: a travel day" is fine, and it may repeat), Practice, Apply it, Bridges, Summary.
For `elec.*` topics, the Apply it section may not assign mains work (kb-check refuses words such as
"breaker panel", "120 V", "replace an outlet").

Frontmatter: `id`, `topic`, `title`, `est_minutes`, `sources` (optional), `objectives` (optional, e.g.
`[cert.comptia_network_plus:1.7]`). Body sections: Learn, Example, Practice, Apply it, Bridges, Summary.
A long topic is split into parts: name the files `<topic-id>.part1.md`, `.part2.md`, ... and add `part: N`.
Parts must run 1..N with no gaps, and a topic can't have both a single file and parts.
An objective tag must name a real objective of a cert that lists the topic (cert `topics:` or topic `certs:`).

Optional `phrases:` (up to 30) suggests phrase cards the owner can add in one click:
`- {front: "The bill, please", back: "La cuenta, por favor"}` (each side 1–200 characters). Write your own
examples; never copy a course book's text.

## kb/courses.yaml
Outside courses (books or audio studied away from Kindling, e.g. Assimil). Fields: `id` (`course.<name>`), `title`,
`publisher`, `lessons`, `active_wave_from` (optional: when a second, active wave starts), `minutes_per_lesson`,
`active_minutes`, `main_topic` (time is logged here), `topics`, `notes`, `status` (`active`/`unverified`),
`sources` (required), `verified_on`. Only lesson numbers are tracked, never the course's content.

## kb/quizzes/<topic-id>.yaml
```yaml
topic: net.subnetting
questions:
  - id: q1
    kind: multiple_choice        # multiple_choice | short_answer | order
    difficulty: 3
    placement: true              # usable in the placement check
    objective: "cert.comptia_network_plus:1.7"   # optional: the exam objective it tests
    prompt: "How many usable hosts are in a /26?"
    choices: ["30", "62", "64", "126"]
    answer: "62"
    explanation: "A /26 leaves 6 host bits: 2^6 = 64 addresses, minus network and broadcast = 62."
```

## kb/placement_results.yaml
Produced by the placement assessment page; the owner pastes it in. Read-only input: never edit it by hand
in place; a retake replaces the whole file.
- `interview`: weekly and maximum hours, session length, learning styles, Spanish level, coding comfort (0-3),
  `field_interest` (1-5 per field), `career_priority` (0-5 per career id), free-text `notes`.
- `fields`: per-field counts of questions asked, correct, incorrect and don't know, plus how the field ended.
- `answers`: one entry per question with `topic`, `difficulty`, `result`.
- `suggested_mastery`: topic id → `tested_out | practiced | learning | unknown`.
How to use it:
1. On first run (Phase 2) import `suggested_mastery` as the initial mastery states, and `interview` as settings.
2. Feed `field_interest` into the recommender's `interest` factor, and `career_priority` (÷5) into career priorities.
3. Until the app exists, use it to tailor plans: lessons pitched at the owner's level, gaps first in high-interest fields.

## kb/placement_overrides.yaml
Corrections applied on top of `placement_results.yaml` at import time (that file is read-only).
```yaml
version: 1
applies_to_assessed_on: 2026-12-10   # must match placement_results.yaml `assessed_on`
overrides:
  web.react: {state: learning, reason: prereq_missed}   # state: tested_out | practiced | learning | unknown
```
`reason` is `inferred_from_other_field` or `prereq_missed`. If a retake changes `assessed_on`, `kb-check`
flags the mismatch so the overrides get reviewed instead of silently applied to new results.
