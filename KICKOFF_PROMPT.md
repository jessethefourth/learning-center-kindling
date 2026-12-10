# Kickoff prompt

Paste everything below the line into Claude Code, started from the project folder.

---

We're building Kindling, my private learning center. Everything you need is in this folder:
CLAUDE.md holds your standing instructions, docs/ has the spec and design, kb/ is the seed knowledge
base, and .claude/skills/ has the upkeep skills.

Please:

1. Read CLAUDE.md, every file in docs/, and kb/README.md. Skim the kb/ YAML files so you know the content.
2. Read kb/placement_results.yaml carefully, applying the correction in CLAUDE.md's "Placement results"
   section. It holds my interview answers and skill check. Use it to tailor the plan and set my starting mastery.
3. Tell me back in plain language, in 15 lines or fewer:
   - what we're building and what you'll build first,
   - what my placement results mean for the build and for my study plan (including Network+, Security+ and
     CySA+ in 2027, and which Security+ exam version I should prepare for),
   - anything in the docs that seems contradictory, unclear or risky.
4. Propose a literature field (a `lit` field with starter topics and bridges) for me to approve.
5. In plan mode, plan **Phase 0 (dev environment) and Phase 1 (knowledge base loader and graph view)
   only**, as defined in docs/SPEC.md. For each step, say what it is, what files it touches,
   how we'll check it works, and which security baseline items apply. Phase 1's validator should also
   check kb/placement_results.yaml (all topic ids exist).
6. Wait for my approval before writing any code.

Remember: I'm learning from this build. I have CompTIA A+ but little coding experience, so explain
each step plainly, and write the phase lesson when each phase ends.
