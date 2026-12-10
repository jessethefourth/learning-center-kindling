# Kindling starter kit

Everything Claude Code needs to build Kindling: a private learning center with a topic graph,
bridges between unrelated fields, career and certification paths, a daily review screen and news.

## How to start
1. Unzip this into a new folder, e.g. `~/projects/kindling`.
2. `cd ~/projects/kindling && git init && git add . && git commit -m "chore: starter kit"`
3. Run `claude` in that folder.
4. Open `KICKOFF_PROMPT.md` and paste the prompt into Claude Code.
5. Review its plan. Approve it, or push back. Then let it build Phase 0 and Phase 1.

From then on, start each phase with a message like "Plan Phase 2 from docs/SPEC.md."

## What's in here
| Path | What it is |
| --- | --- |
| `CLAUDE.md` | Standing instructions Claude Code loads every session |
| `KICKOFF_PROMPT.md` | The first message to paste in |
| `docs/SPEC.md` | Features, build phases, acceptance criteria |
| `docs/ARCHITECTURE.md` | Stack, folder layout, data model |
| `docs/RECOMMENDER.md` | How "what next?" is scored |
| `docs/SECURITY.md` | Security baseline and threat model |
| `docs/LEARNING_FROM_THE_BUILD.md` | How each build phase becomes lessons for you |
| `kb/` | The seed knowledge base: topics, bridges, careers, certifications, news sources |
| `.claude/skills/` | Upkeep skills: `/add-topic`, `/find-bridges`, `/write-lesson`, `/build-quiz`, `/security-review`, `/teach-me`, `/refresh-certs` |

## Growing it later
- `/add-topic Ohm's law for AC circuits` adds a topic with prerequisites and bridges.
- `/write-lesson elec.ohms_law` writes the lesson and practice for that topic.
- `/build-quiz net.subnetting` writes quiz questions, including placement questions.
- `/find-bridges` looks for new connections across your fields.
- `/refresh-certs` re-checks certification facts against official sources.
- `/teach-me` turns the latest code changes into a lesson.

Certification facts were checked on 2026-12-10. Run `/refresh-certs` every few months.
