---
name: find-bridges
description: Look for new, genuinely useful connections between fields in the Kindling knowledge base and propose bridge entries. Use when the owner asks for new bridges or cross-field ideas.
---

# Find bridges

1. Load `kb/topics/*.yaml` and `kb/bridges.yaml`. If the app's database exists, also note which fields the owner is active in (via the API or a read-only query).
2. Look for pairs or triples of topics in **different fields** that share a concept, a tool, a career or a historical story. Favor connections that:
   - make one topic easier to learn because of the other,
   - feed a career in `kb/careers.yaml`, especially the overlap careers, or
   - link a field the owner is active in to one they haven't started.
3. Reject weak connections ("both involve computers"). Every bridge needs a concrete `why` that a learner would find surprising or useful.
4. Propose 3–5 bridges in the `kb/bridges.yaml` format, each with a one-line case for why it's worth studying.
5. Write only the ones the owner approves, then run `make kb-check`.
