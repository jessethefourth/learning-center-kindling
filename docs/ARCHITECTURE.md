# Architecture

These are industry-standard choices, picked so the owner can learn tools that are widely used in real jobs.

## Stack
| Layer | Choice | Why |
| --- | --- | --- |
| Dev environment | Nix flake `devShell` | Reproducible on NixOS, and one command sets everything up |
| Backend language | Python 3.12+ | Readable; also used in IT automation, security, AI and finance |
| Dependency manager | uv | Fast, with a lockfile, and now standard for Python |
| Web API | FastAPI | Typed, automatic API docs, very common |
| Data models | Pydantic v2 (KB files), SQLModel or SQLAlchemy 2 (database) | Validation built in |
| Database | SQLite (one file) | No server, so zero network attack surface |
| Migrations | Alembic | The standard for schema changes |
| Backend tests and lint | pytest, ruff | Standard |
| Frontend language | TypeScript | JavaScript with types: catches mistakes and is the industry default |
| Frontend framework | React + Vite | The most common choice, with a fast dev server |
| Routing and data | React Router, TanStack Query | Standard ways to handle pages and API calls |
| Styling | Tailwind CSS | Common, and keeps styles next to markup |
| Graph view | Cytoscape.js | A mature library for graph visualization |
| Frontend tests and lint | Vitest, ESLint, Prettier | Standard |
| Feeds | feedparser + httpx (backend) | Feeds are never fetched in the browser |
| Markdown | A server-side renderer with sanitization (e.g. markdown-it-py + nh3) | Safe rendering |

### NixOS notes
- Python wheels with compiled code (like pydantic-core) may need `stdenv.cc.cc.lib` on `LD_LIBRARY_PATH` in the dev shell, or `programs.nix-ld` enabled system-wide. Prefer the dev shell approach so nothing system-wide changes, and explain whichever one is used.
- Use Nix's Python for uv (`UV_PYTHON_DOWNLOADS=never`, `UV_PYTHON` pointing at the shell's Python).

## Folder layout
```
kindling/
  CLAUDE.md  README.md  KICKOFF_PROMPT.md  flake.nix  flake.lock  Makefile
  docs/                 design docs (this folder)
  kb/                   knowledge base (source of truth for content)
    topics/  lessons/  lessons/build/  quizzes/
    profile.yaml  domains.yaml  barrier_tiers.yaml  bridges.yaml
    careers.yaml  certifications.yaml  news_sources.yaml
  backend/
    pyproject.toml  uv.lock
    alembic.ini         settings for running Alembic by hand
    migrations/         Alembic migrations (versions/0001_..., applied at startup)
    app/
      main.py          FastAPI app, security middleware
      kb/              loaders + Pydantic models + validator
      db/              models.py (tables), session.py (open, permissions, migrate on startup)
      api/             routers: topics, progress, placement, recommend, today, news, careers, settings
      services/        recommender.py, srs.py, news.py, placement.py
    tests/
  frontend/
    package.json  package-lock.json  vite.config.ts
    src/  pages/  components/  api/  styles/
    tests/
  data/                 SQLite database and backups (gitignored)
```

## Data flow
1. At startup the backend loads and validates `kb/`, then builds an in-memory graph (adjacency lists and topological order).
2. User progress lives in SQLite. The KB never stores progress.
3. The frontend calls the backend over `http://127.0.0.1:8000/api/...`. In development, Vite proxies `/api` so the browser sees a single origin.
4. News is fetched by the backend and stored as plain text, with links and topic tags.

## Database tables
Built so far (Phase 2, migration `0001`). Each table has CHECK constraints that repeat the API's rules:
- `mastery(topic_id PK, state, confidence 0–1, source[aplus_baseline|placement|override|manual], updated_at)`.
  No row = `unknown`. A placement re-import replaces only rows whose source isn't `manual`.
- `activity(id, topic_id, kind[lesson|quiz|review|apply|placement|manual|session], minutes, score 0–1, rating 1–5, note, created_at)`
- `settings(key PK, value JSON)`: from `kb/profile.yaml`, then the placement interview on top, plus `placement_imported_on`.

Planned for later phases:
- `review_card(id, topic_id, prompt_ref, fsrs_state JSON, due_at)`
- `settings(key PK, value JSON)`: weights, weekly hours, enabled feeds
- `news_item(id, source_id, url UNIQUE, title, summary_text, lang, published_at, fetched_at)`
- `news_tag(news_id, topic_id)`

## API (read-mostly, all under /api)
Built so far: `GET /domains`, `GET /topics`, `GET /topics/{id}`, `GET /bridges`, `GET /careers`,
`GET /certifications`, `GET /progress`, `GET/PUT /progress/{topic_id}`, `POST /activity`, `GET /settings`,
`GET /placement/status`, `POST /placement/import` (body `{"confirm": true}`), `GET /recommendations?limit=`,
`GET /today?minutes=` (15–480), `PUT /settings` (allow-listed keys only: weights, weekly_hours, session_minutes, disabled_feeds).
Phase 4: `GET /content`, `GET /lessons/topic/{id}`, `GET /lessons/build/{id}`, `GET /quizzes/{id}`,
`POST /quizzes/{id}/submit`, `GET /reviews/due`, `POST /reviews/{id}/reveal`, `POST /reviews/{id}`,
`GET /placement/fields`, `GET /placement/walk`, `POST /placement/walk/{start,answer,finish,cancel}`.
Migration `0002` adds `review_card(id, topic_id, question_id, fsrs_state JSON, due_at, created_at)` and the
`quiz` mastery source. Rendering: `app/services/content.py`; grading: `quizzes.py`; FSRS: `srs.py`;
placement walk: `placement_walk.py`.
Phase 5: `GET /news?field=&lang=&topic=&limit=`, `GET /news/sources`, `POST /news/refresh` (429 within 5 min).
Migration `0003` adds `news_item` and `news_tag` (cascade delete). Fetching: `app/services/fetch.py` (the
app's only outbound access); parsing/tagging: `news.py`; refresh job: `news_refresh.py`; hourly loop in
`main.py`'s lifespan (`KINDLING_NEWS_AUTO=0` turns it off; tests do).
Phase 6: `GET /careers/progress` (readiness by hours including prerequisite chains, next topics, roadmap; certification
facts only when verified). Logic in `app/services/careers.py`.
Phase 7: `POST /export` (`{"passphrase"?}`), `POST /import` (`{"backup", "passphrase"?, "confirm": true}`);
`app/services/backup.py`, CLI `app/backup_cli.py`. `make serve` = `npm run build` + `python -m app --serve`
(no reload; backend serves `frontend/dist` with an `index.html` fallback). Request bodies capped by
`BodySizeLimitMiddleware` (`app/security.py`).
Phase 9: `GET /lessons/topic/{id}?part=N` (1–50, default 1) also returns `part`, `parts[]` and `objectives[]`
(labels like "Network+ 1.4"); `GET /quizzes/{id}` questions carry an optional `objective` label;
`GET /certs/{cert_id}/objectives` (the exam outline with the parts and quiz-question counts per objective and a
done mark from mastery). `KBStore.topic_lessons` maps a topic to its list of parts in order. Logic in
`app/services/objectives.py`; validation of parts and objective references in `app/kb/validate.py`. No migration.
Phase 10: `GET /courses`, `GET /courses/{id}`, `POST /courses/{id}/lessons` (`{lesson, wave}`),
`DELETE /courses/{id}/lessons/{wave}/{lesson}`, `POST /courses/{id}/mark-through` (`{through}`),
`PUT /courses/{id}/today` (`{on}`); `GET /phrases?q=&limit=&offset=`, `GET /phrases/due`, `POST /phrases`,
`PUT/DELETE /phrases/{id}`, `POST /phrases/{id}/grade`. Lesson responses add `phrases[]` (suggested cards).
Migration `0004` adds `course_lesson(id, course_id, lesson 1–500, wave[passive|active], done_at; unique per
course/lesson/wave)` and `phrase_card(id, front ≤200, back ≤200, note ≤500, source ≤60, fsrs_state JSON, due_at,
created_at)`. The setting `courses_off_today` lists courses hidden from Today. Wave math: `app/services/courses.py`
(pure); DB reads for Today: `app/services/hooks.py`. Backups include both new tables (older backups restore with
them empty). All writes, deletes included, must send JSON (CSRF rule in `app/security.py`).
Scoring lives in `app/services/recommender.py` and `app/services/today.py` (pure functions); `app/services/hooks.py`
is where later phases plug reviews and news into Today.
Every write must be `Content-Type: application/json` from the app's own origin (see SECURITY.md).

Full plan:
`GET /topics`, `GET /topics/{id}`, `GET /bridges`, `GET /careers`, `GET /certifications`,
`GET/PUT /progress/{topic_id}`, `POST /activity`, `GET /placement/next`, `POST /placement/answer`,
`GET /recommendations?limit=`, `GET /today?minutes=`, `GET /news?field=&lang=`, `POST /news/refresh`,
`GET/PUT /settings`, `GET /export`, `POST /import`.
