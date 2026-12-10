---
name: add-topic
description: Add a new topic to the Kindling knowledge base with prerequisites, utility scores and bridges. Use when the owner wants to learn something not yet in kb/topics.
---

# Add a topic

The argument is a plain-language topic name (e.g. "/add-topic how home Wi-Fi mesh systems work").

1. Search `kb/topics/*.yaml` for an existing or overlapping topic. If one exists, say so and offer to extend it instead.
2. Choose the field from `kb/domains.yaml`. If none fits, propose a new field and ask before adding it.
3. Size it: a topic is 1–10 hours. If it's bigger, propose splitting it into 2–4 topics with an unlock chain.
4. Draft the YAML entry following `kb/README.md`:
   - `prereqs`: only topics that are truly needed first. Cross-field prerequisites are welcome.
   - `utility`: score `everyday`, `civic` and `demand` from 0 to 5, with a one-line `utility_note` explaining the scores. For `demand`, cite BLS or another dated source, or say "estimate".
   - `keywords`: 3–6 terms useful for tagging news.
5. Check for bridges: does this topic connect two fields the owner already studies? If so, draft a `kb/bridges.yaml` entry.
6. Show the owner the draft, then write it after approval.
7. Run `make kb-check` (once it exists) and fix any errors.
