# Kindling spec

## Purpose
A private learning center for one person. It should:
1. Organize learning across unrelated fields as a **graph**: unlock chains inside each field, plus bridges between fields.
2. Recommend what to learn next, weighing readiness, career pull, usefulness to society, barrier to entry, interest and balance.
3. Run a daily loop of review (spaced repetition), next steps and news tagged to the graph.
4. Connect learning to careers and certifications, especially IT, electrician work in Pennsylvania, and where the two overlap.
5. Teach web development and security through its own build.

## Constraints
- Single user, local only: binds to 127.0.0.1, no login, no cloud services.
- No paid AI calls at runtime. Claude Code writes lessons and quizzes into `kb/` ahead of time.
- Runs on NixOS through a flake dev shell.
- Must scale from 15 minutes to several hours a session.

## Fields (initial)
IT and networking, cybersecurity, Linux and systems, web development, AI, electrical, finance and FinTech,
marketing and merchandising, Spanish, culinary arts and food science, history, math and science.
World news is a feed tagged to topics, not a field.

## Core concepts
- **Topic:** a learnable unit, roughly 1–10 hours. It belongs to one field and has prerequisites.
- **Unlock edge:** a prerequisite relation inside or across fields (A must be learned before B).
- **Bridge:** a topic or note that connects two or more fields. Bridges get a recommendation bonus.
- **Mastery state:** a topic is `unknown`, `learning`, `practiced`, `mastered` or `tested_out`.
- **Career:** a destination with required topics and certifications, plus usefulness and barrier scores.
- **Certification:** an exam or credential with verified facts (code, status, dates, sources).
- **Barrier tier:** a 0–6 scale running from free self-study up to a doctorate (`kb/barrier_tiers.yaml`).

## Screens
1. **Today:** fits the session to a time budget the user picks (15 min, 30 min, 1 hr, 2 hr+). Shows reviews due, the next step on each active path, one wildcard bridge, and 3–5 news items tagged to the user's graph.
2. **Graph:** an interactive map of topics, colored by field and shaded by mastery, with bridges highlighted. Click a topic for its details.
3. **Topic page:** summary, prerequisites, what it unlocks, bridges, lesson, practice quiz, an "apply it" task, and mastery controls (mark learned, take the test-out quiz).
4. **Placement:** the onboarding interview (interests, goals, time) plus an adaptive skill check for each field.
5. **Recommendations:** a ranked list showing every factor's contribution and a one-line "why" for each item. Includes weight sliders.
6. **Careers:** career cards showing a readiness % (skills gap), a certification roadmap, barrier tier, usefulness score and sources. Includes an "overlap" view for IT and electrical.
7. **News:** the full feed, filterable by field and language (English or Spanish). Spanish items can be opened in a "reading practice" mode.
8. **Build lessons:** lessons generated from building this app (see `LEARNING_FROM_THE_BUILD.md`).
9. **Settings:** weekly hour budget, recommender weights, news sources on or off, data export and import (JSON backup).

## Build phases
Each phase ends with tests passing, a build lesson and a security review.

### Phase 0: Dev environment
- `flake.nix` dev shell with Python 3.12+, uv, Node.js LTS, SQLite and git, plus a Makefile with the commands listed in CLAUDE.md.
- Repo skeleton per `ARCHITECTURE.md`, `.gitignore`, pre-commit-style lint hooks (ruff, eslint, prettier).
- **Accept:** `nix develop` then `make test` runs (with empty tests) on a fresh clone. Both servers start on 127.0.0.1 and show a "hello".

### Phase 1: Knowledge base loader and graph view
- Pydantic models for every KB file type, plus a `make kb-check` validator. It checks that references exist, that prerequisites have no cycles, and that required fields are present.
- The backend loads the KB at startup and exposes read-only endpoints: topics, bridges, careers, certifications.
- A Graph screen built with a standard graph library (Cytoscape.js recommended), and a basic Topic page.
- **Accept:** every seed topic renders. Clicking one shows its details. `kb-check` catches a broken reference in a test fixture.

### Phase 2: Progress and placement
- SQLite tables for mastery state, activity log and self-ratings.
- Placement flow: interview questions, then an adaptive quiz per field. It starts at a medium-difficulty topic, moves down a level if a question is missed and up if it's right, and stops after about 8 questions per field. Topics flagged `baseline: aplus` start as `practiced` until checked.
- If `kb/placement_results.yaml` exists, import it on first run instead of running the in-app placement: interview answers become settings, `suggested_mastery` becomes starting mastery. Offer a retake later.
- Test out of any topic later with its quiz (80% or more marks it `tested_out`).
- **Owner decision (2026-12-10):** the in-app adaptive placement quiz and quiz test-out move to Phase 4,
  when topic quizzes exist. In Phase 2 a retake means running `docs/placement-assessment.html` again,
  replacing `kb/placement_results.yaml`, and re-importing from the Progress page (topics set by hand are kept).
- **Accept:** finishing placement sets mastery states that show up in the graph. Progress survives a restart.

### Phase 3: Recommender and Today screen
- Implement `RECOMMENDER.md` exactly, with unit tests for each factor.
- The Recommendations screen shows factor breakdowns and has weight sliders that save to settings.
- The Today screen assembles a session for the chosen time budget.
- **Accept:** each recommendation's "why" matches its top factors. Changing the time budget changes how much the session holds.

### Phase 4: Lessons, quizzes and spaced repetition
- Render markdown lessons from `kb/lessons/`, run quizzes from `kb/quizzes/`, and turn missed or flagged items into review cards.
- Spaced repetition uses the FSRS algorithm (check for a maintained Python package first, and ask before adding it).
- **Accept:** a missed question shows up in Today's reviews on the scheduled day.

### Phase 5: News feed
- Fetch the RSS/Atom feeds listed in `kb/news_sources.yaml` from the backend only, with timeouts, size limits and a polite schedule (at most hourly, and on demand).
- Tag each story to topics by keyword matching against topic `keywords` (no AI). Cache stories in SQLite and drop them after 30 days.
- Sanitize all feed HTML. Store and render plain text plus the link only.
- **Accept:** stories show topic tags. A malicious HTML fixture renders inert.

### Phase 6: Careers and certifications
- Career readiness % = the required topics completed, weighted by hours. Show the certification roadmap with verified facts and sources.
- Show an overlap view listing careers that draw on both the IT and electrical fields.
- **Accept:** every certification fact on screen shows its `verified_on` date and source link.

### Phase 7: Hardening and backup
- Full review against `SECURITY.md`: dependency audit, security headers, CSP, input validation, error handling and a file-permission check.
- Encrypted backup export (optional) and an import round-trip test.
- Write up the threat model with the owner, as a lesson.
- **Accept:** the security review finds no open high or medium findings.

### Design foundation: "Workbench" (between Phases 7 and 8, done 2026-12-12)
- One design system for every screen: role-named tokens, IBM Plex (self-hosted), shared components, sidebar layout. Details in `docs/DESIGN.md`.
- Today matches the approved mockup: date line, time picker, numbered queue, news tagged with topic IDs, and readiness bars for the certs marked `studying`/`planned` in `kb/certifications.yaml` (`GET /api/certs/readiness`).
- Acceptance: every text token pairing reaches 4.5:1 (tested), every control has a visible focus ring and is at least 44px, screens contain no raw colors (tested), skeletons while loading, reduced motion respected.
- Its build lesson is listed as number 8 in the app; Phase 8 below keeps its name and still needs approval.

### Phase 9: Multi-part lessons and certification objectives (done 2026-12-13)
- A topic's lesson can be split into numbered parts (`kb/lessons/<topic>.part<N>.md`, 30–45 minutes each) so long topics fit 30-minute sessions. The topic page shows Part 1/2/3 buttons; the part is in the address (`?part=2`).
- Certifications can carry their official exam outline (`exam_domains`, `objectives`). Lesson parts and quiz questions tag objectives (`cert.comptia_network_plus:1.4`). The cert label ("Network+") is shown first on a topic, the topic's own field second; a topic gets the label from the cert's `topics` or its own `certs`.
- `/certs/:id` lists every objective with the parts that teach it, its quiz-question count and a done mark (all teaching topics practiced or better).
- Content: the full CompTIA Network+ N10-009 course: 11 topics, 28 parts, 11 quizzes, all 25 objectives covered (`make kb-check` reports coverage).
- **Accept:** `kb-check` shows 25/25 Network+ objectives with a lesson and a quiz; bad part numbers and cert ids are refused (422/404, tested).
- Phase 9 was built before Phase 8; Phase 8 still needs approval.

### Phase 10: Spanish with Assimil, your own phrase cards, travel Spanish (done 2026-12-13)
- **Outside courses** (`kb/courses.yaml`): a book or audio course studied outside Kindling, such as Assimil. Kindling
  stores only which numbered lessons you've ticked, never the course's text or audio. Two-wave courses: one new
  lesson a day (passive wave); from lesson `active_wave_from` an active review of an earlier lesson, trailing by
  `active_wave_from - 1`. `/courses/:id` shows today's lesson(s), a tick grid per wave, "done through lesson N" and a
  Show-on-Today switch. Today gets a course slot (sessions ≥ 30 min, once a day).
- **Your phrase cards:** you type a cue and the Spanish (or add a lesson's suggested phrases in one click); FSRS
  schedules them. `/phrases` to add, search, edit and delete; Reviews has a Phrases tab; due phrases share Today's
  review time. An accent bar (á é í ó ú ñ ü ¿ ¡) appears under Spanish text boxes and Spanish quiz short answers.
- **Content:** new topic `es.travel_spain`; 14 parts and 5 quizzes for past tenses, travel, conversation,
  subjunctive and news reading, in Castilian Spanish, each part with suggested phrases.
- **Accept:** wave math, Today slot, phrase validation (length, control characters, duplicates), backup round trip
  (including backups from before Phase 10) all tested; the Assimil record is `status: unverified` until the owner
  checks the lesson count against their copy.

### Phase 11: Every subject finished (done 2026-12-14)
- **Security+ SY0-801 and CySA+ CS0-004** official outlines loaded from CompTIA's objectives documents (version
  2.0, not marked draft; titles checked against the PDF text). Four new topics: `sec.security_architecture`,
  `sec.security_operations`, `sec.governance_risk`, `sec.reporting_communication`. Coverage: Security+ 27/27,
  CySA+ 15/15, Network+ 25/25.
- **Every topic has a lesson and a quiz** (123 topics): about one 30–40 minute part per 3 hours of `est_hours`
  (1–4 parts; certification topics deeper). Older single-file lessons were split into parts where longer, and
  short quizzes were extended to 10–12 questions.
- **Checks:** `make kb-check` refuses topic lessons without Learn, Example, Practice, Apply it, Bridges and
  Summary in order, and electrical Apply-it tasks that mention mains work; it reports
  "Lessons: N/N topics · Quizzes: N/N".
- Content written by helper agents from a written brief; every quiz answer recomputed and checked before commit.
- **Accept:** kb-check shows 123/123 lessons and quizzes and full coverage of all three exam outlines; tests pass.

### Phase 8 (optional, needs explicit approval): Private access from a phone
- **Owner decision 2026-12-14:** not until the app is fully finalized.
- Only after Phase 7. Options to compare with the owner: a private overlay network (for example Tailscale or WireGuard) versus a reverse proxy with authentication. This becomes a lesson in its own right.

## Out of scope for now
Multiple users, public hosting, in-app AI tutor, payments, mobile app.
