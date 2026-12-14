# Kindling: project instructions for Claude Code

Kindling is a private, single-user learning center that runs on the owner's NixOS machine.
It keeps a graph of topics. Topics unlock other topics, and **bridges** connect fields that
look unrelated. The app recommends what to learn next, weighted by readiness, career pull,
usefulness and barrier to entry, and shows a daily screen with review, next steps and news.

The app is also a curriculum in its own right. The owner is learning front-end development,
back-end development and security hardening by watching this app get built. **Teaching is
part of every task.**

Read these before any substantial work:
- `docs/SPEC.md`: features, phases, acceptance criteria
- `docs/ARCHITECTURE.md`: stack, folder layout, data model
- `docs/RECOMMENDER.md`: scoring math
- `docs/SECURITY.md`: security baseline (non-negotiable)
- `docs/DESIGN.md`: the "Workbench" design system (tokens, type, components)
- `docs/LEARNING_FROM_THE_BUILD.md`: how each phase becomes lessons
- `kb/README.md`: knowledge base file formats

## About the owner
- Holds CompTIA A+. Treat A+-level IT knowledge as known; anything beyond it is new.
- Little coding background. Explain choices in plain language and define jargon the first time it appears.
- Pennsylvania resident. Career goals are IT (next step Network+ and Security+) and electrician (a 5-year plan).
- About 8 hours a week, sometimes more. The app must scale to however much time is available.
- Runs NixOS and already has Claude Code installed.

## Placement results: read before planning anything
`kb/placement_results.yaml` (taken 2026-12-10) holds the owner's interview, interests, career priorities and a skill
check across every field. Use it to tailor every plan and lesson, and import it as starting mastery in Phase 2
(see `docs/SPEC.md` and `kb/README.md`). Its `interview` values override `kb/profile.yaml` where they differ.

How to read it:
- `tested_out` = answered correctly, so start past it. `learning` = missed, so start here. `unknown` = said "I don't know".
- **Correction:** these 10 `practiced` entries were inferred from questions in *other* fields, so no answer of the owner's
  supports them. Treat them as `unknown`: elec.ac_theory, elec.blueprints, elec.circuits, elec.motors_controls,
  elec.plc_basics, math.chemistry_basics, math.probability, math.statistics, math.trigonometry, net.routing_switching.
- Each topic was checked with one question, so treat `tested_out` as likely, not certain. Confirm it with a short quiz before a certification exam depends on it.

What it says (summary for planning):
- **Time:** 8 hours a week, up to 12; 30-minute sessions. Learns best hands-on, with quizzes, discussion and reading.
- **Top goals:** CompTIA Network+, Security+ and CySA+ during 2027. Career priorities: IT/security path 5, FinTech security 5, OT security 4, building automation 3, electrician 2, data center 2, solar/EV 1, low-voltage 0.
- **Security+ timing:** the English SY0-701 exam retires 2027-06-11 and SY0-801 launched 2026-11-17 (see `kb/certifications.yaml`). Plan for SY0-801 unless the owner will test before the retirement date. Raise this when planning certification study.
- **Security+ and CySA+ courses (2026-12-14):** both official outlines (SY0-801 V8 and CS0-004 V4, objectives document version 2.0) are in `kb/certifications.yaml`, and every objective has lessons and quiz questions. Recheck with `/refresh-certs` before booking either exam.
- **CySA+ and Network+ timing (checked 2026-12-13):** the English CySA+ V3 exam retires 2026-12-22, so 2027 study is for CS0-004 (V4) only. Network+ N10-009 has no announced retirement date yet; secondary sources expect N10-010 around April–June 2027. Recheck with `/refresh-certs` before the owner books Network+.
- **Strong:** cybersecurity (9/10), culinary (8/8), A+ IT basics, Linux (5/6, NixOS included), much of web (React, TypeScript, SQL, testing, Python), AI usage, personal finance and banking.
- **Gaps that matter for the goals:** networking fundamentals (OSI model, subnetting, DNS/DHCP) are the critical path for Network+. Also incident response (Security+ and CySA+), binary/hex (math.logic_boolean, which feeds subnetting), and financial compliance (KYC/AML/PCI, for FinTech security).
- **Other gaps:** electrical basics (safety, Ohm's law), HTML/CSS and JavaScript, FastAPI, shell scripting, accounting basics, marketing fundamentals, history, Spanish past tenses.
- **Spanish:** intermediate. The goal is to travel around Spain alone with confidence, so prioritize past tenses, conversation and travel situations, and use Spain (Castilian) usage and vocabulary.
- **Assimil (personal goal, added 2026-12-13):** the owner studies Assimil Spanish (English-speaker edition) alongside Kindling; `kb/courses.yaml` tracks lesson numbers only. The owner confirmed 100 lessons on 2026-12-13 (`status: active`). Never copy Assimil text or audio into the KB. Spanish is a personal goal: keep Network+/Security+ first in plans.
- **New interest, not yet in the KB:** literature. Propose a `lit` field with starter topics and bridges (e.g. Spanish-language literature, the history of the novel, literature of the Industrial Revolution) and add it after the owner approves.

## How to work
1. **Plan before building.** Start every phase in plan mode. Present the plan in plain language and wait for approval.
2. **Small steps.** Build one vertical slice at a time, and make sure it runs before starting the next.
3. **Prefer boring, standard tools.** Use the stack in `docs/ARCHITECTURE.md`. Don't add a dependency without saying what it does, why it's needed and what it costs in attack surface. Ask first.
4. **Explain as you go.** After each completed step, give a short "what I just did and why" summary. Keep it under 10 lines and avoid jargon.
5. **Write the lesson.** At the end of each phase, write a build lesson in `kb/lessons/build/` (see `docs/LEARNING_FROM_THE_BUILD.md`).
6. **Run the security review.** Each phase ends with the `/security-review` skill. Fix the findings or record them in `docs/SECURITY.md` under "Accepted risks", with a reason.
7. **Commit often.** Use git with small commits and conventional messages (`feat:`, `fix:`, `docs:`, `chore:`, `test:`). Never commit secrets, `.env` files or the SQLite database.

## Design rules
- Use the tokens and shared components (`frontend/src/components/ui`). No raw hex values or one-off styles in screens. See `docs/DESIGN.md`.
- Colors come only from the role-named tokens in `frontend/src/styles/tokens.css` (no Tailwind palette colors, no `dark:`). Spacing stays on the 4/8/12/16/24/32/40px scale.
- New text colors need 4.5:1 contrast on every background they sit on. Add them to `frontend/tests/tokens.test.ts`.
- Every control has the accent focus ring and is at least 44px tall. Motion is CSS transitions only and respects reduced motion. Ask before adding an animation library.
- `make test` enforces these rules (`frontend/tests/designRules.test.ts`).

## Facts and content rules
- The knowledge base (`kb/`) is the source of truth for content. The database stores only the owner's progress and cached news.
- **Never invent facts** about certifications, licensing, exam codes, prices or job data. Any record of that kind must carry `sources:` (URLs) and `verified_on:` (a date). If you can't verify something, mark it `status: unverified` and say so.
- Electrician licensing in Pennsylvania is set by each municipality, not the state. Never describe a statewide PA license.
- Lessons explain concepts in the owner's own fields where possible, and every lesson ends with practice and one "apply it" task.
- Electrical "apply it" tasks are limited to low-voltage, battery-powered or simulator work. Mains-voltage work is described, never assigned.

## Commands (keep this section current as they're created)
- Enter the dev environment: `nix develop`
- Run the backend: `make api`. It listens on 127.0.0.1:8000 only.
- Run the frontend: `make web`. It listens on 127.0.0.1:5173 only.
- Everyday use (production mode, one port, strict CSP, no reload): `make serve`, then open http://127.0.0.1:8000
- Run all tests: `make test`
- Lint and format: `make lint`
- Validate the knowledge base: `make kb-check`
- Audit dependencies: `make audit`
- Back up and delete the progress database (next start re-imports placement): `make db-reset`
- Back up progress to `data/backups/`: `make backup` (or `make backup-encrypted`); restore: `make restore FILE=...`
- New database migration after changing `backend/app/db/models.py`: `cd backend && uv run alembic revision --autogenerate -m "..."`, then review the file

## Definition of done (every task)
- [ ] It works when run locally, and tests cover the new logic
- [ ] `make lint`, `make test` and `make kb-check` all pass
- [ ] No new listener on anything but 127.0.0.1
- [ ] The plain-language summary has been given to the owner
- [ ] For phase-ending tasks: the build lesson is written and the security review has run

## Never
- Bind a server to `0.0.0.0` or expose a port beyond localhost (until the SPEC's remote-access phase is explicitly approved). The owner decided on 2026-12-13: no phone access (Phase 8) until the app is fully finalized.
- Add analytics, telemetry or third-party scripts.
- Call paid AI APIs from the app. Claude Code produces content ahead of time, as files.
- Delete files in `kb/` without asking. They are the owner's learning record.
