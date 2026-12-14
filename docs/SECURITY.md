# Security baseline and threat model

The goal is to keep the attack surface as small as possible and make every security choice something the owner can learn from.

## What we're protecting
- The owner's learning history and settings (low sensitivity, but personal).
- The owner's machine: the app must never become a way in.

## Who or what could attack (threat model, v0)
| Threat | Path | Main defense |
| --- | --- | --- |
| Another device on the network | Open port | Bind only to 127.0.0.1; no firewall holes |
| A malicious web page in the owner's browser | Cross-site requests to localhost (CSRF, DNS rebinding) | Host header allowlist, no CORS headers, no cookies needed. Writes (POST/PUT/PATCH/DELETE) must be `application/json` (else 415) and any `Origin` must be the app's own (else 403): `WriteProtectionMiddleware` |
| A hostile or compromised news feed | Script injection through feed HTML; XML entity bombs; external entities (XXE) | Server-side fetch only; every tag stripped (nh3, empty allow-list), entities decoded, length caps, links must be http(s); React renders text; entity bombs not expanded and external entities not resolved (expat 2.8, tested); strict CSP |
| Feed server abuse / SSRF | Huge or slow responses, redirects to internal addresses, DNS rebinding | Verified allow-listed sources only; HTTPS only; public addresses only, checked at DNS **and** on the connected socket; ≤3 redirects, each re-checked; 10 s timeout; 2 MB cap counted while streaming; proxies from the environment ignored; manual refresh rate-limited (429), auto at most hourly |
| A compromised dependency | Supply chain | Few dependencies, lockfiles, `make audit`, review before adding |
| Bad KB file content | Malformed YAML or markdown with script; YAML object tags; alias bombs; symlinks out of `kb/` | Safe loader only (plus duplicate-key check), aliases and symlinks refused, 1 MB file cap, strict Pydantic models, cross-file validation, server refuses to start on a broken KB |
| Crafted API input | Odd topic ids in URLs (`<script>`, `../`, SQL fragments); oversized or unexpected body fields | Allow-list pattern + length cap on ids (422) and existence check against the KB (404); strict request models (`extra="forbid"`, ranges, 500-char note cap); validation errors don't echo input; KB routes are read-only (405) |
| Progress database | Another local user reading it; SQL injection; impossible values | `data/` 700 and file 600 from creation (tightened at startup, symlinks refused); ORM-only parameterized queries; CHECK constraints in the schema; never committed (`.gitignore`) |
| Lesson content rendered as HTML | Script or event handlers in a lesson file; `javascript:` links | markdown-it with raw HTML off, then nh3 allow-list sanitizer (http/https/mailto only); the only `dangerouslySetInnerHTML` is `LessonBody.tsx`, enforced by ESLint; strict CSP; tests parse output for disallowed elements/attributes |
| Lesson part and cert outline lookups (Phase 9) | Odd `?part=` values or cert ids in the URL; a lesson file outside `kb/lessons` | `part` is an integer 1–50 (422 otherwise, tested), out-of-range parts 404; cert ids match `^cert\.[a-z0-9_]{1,60}$` (422) and must exist with an outline (404); lesson paths come only from the KB loader, never from the request; objective labels render as React text |
| Outside-course ticks and phrase cards (Phase 10) | Text you type rendered as HTML (stored XSS); odd ids or lesson numbers; another site deleting your phrases (CSRF); a tampered backup with huge or odd rows | Phrase sides trimmed, 1–200 chars (note ≤500, source ≤60), control characters refused (422), duplicates 409; the table repeats the length rules; rendered only as React text (checked in a real browser with `<img onerror>`); course ids match `^course\.[a-z0-9_]{1,60}$` and must exist (404), lesson 1–500 and ≤ the course's count (422); phrase ids positive ints; DELETE needs JSON like every write (415 without, 403 cross-origin, tested with curl); search escapes LIKE wildcards; backup rows strictly validated with the same limits; only lesson numbers stored, never course content |
| Quiz answers leaking to the browser | Reading answers before submitting | Questions served without answers/explanations (field set tested); grading and the placement walk's state are server-side; out-of-turn walk answers refused (409) |
| Stored text shown back (activity notes) | Script in a note | Stored as plain text and rendered by React as text (no `dangerouslySetInnerHTML`); tested with a `<script>` note in a real browser |
| Leaked secrets | Committed to git | No secrets needed at all; `.gitignore` covers `.env` and `data/` |
| Backup files | A backup copied somewhere unsafe; a tampered or wrong file restored | Optional encryption (scrypt-derived key + Fernet authenticated encryption; tampering detected); CLI backups written 600 in a 700 folder; passphrases via hidden prompt or POST body, never URLs or argv; import fully validated, then restored in one transaction (a bad file changes nothing) |
| Production file serving (`make serve`) | Path traversal to files outside `frontend/dist` (e.g. the database) | Resolved path must stay inside `dist` (`is_relative_to`), otherwise `index.html`; `/api/*` never falls through to the page; strict headers on every file; tested with encoded `../` variants and live with curl |
| Dev server (Vite) as a listener | Malicious page or rebinding reaching port 5173; reading files outside `frontend/` | Loopback bind, Vite host check (403 for foreign hosts), Vite `fs` restriction (403 outside `frontend/`), dev deps included in `make audit` |

## Baseline (must hold at all times)
1. **Network:** Uvicorn and Vite bind to `127.0.0.1` only. Add a test that fails if the configured host isn't loopback.
2. **Host check:** reject requests whose `Host` isn't `127.0.0.1:<port>` or `localhost:<port>` (TrustedHostMiddleware). This defends against DNS rebinding.
3. **CORS:** off in production builds (same origin). In development, allow only the Vite origin.
4. **Headers:** `Content-Security-Policy` (default-src 'self'; no inline scripts; img-src 'self' data:), `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `X-Frame-Options: DENY`.
5. **Input:** every API input goes through a Pydantic model. Reject unknown fields. Limit string lengths.
6. **Database:** use the ORM or parameterized queries only. The SQLite file has mode 600 and lives in `data/`.
7. **Rendering:** never `dangerouslySetInnerHTML` unless it's server-sanitized markdown, and document every use.
8. **Outbound fetches (news only):** HTTPS only, 10s timeout, 2 MB cap, at most 3 redirects, and refuse private, loopback and link-local destinations after DNS resolution.
9. **Errors:** never return stack traces to the browser. Log locally.
10. **Dependencies:** pinned through lockfiles. `make audit` runs `pip-audit` (or `uv` equivalent) and `npm audit --omit=dev`.
11. **Least privilege:** the app runs as the owner's normal user, never root. No systemd service until it's explained and approved.

## Review checklist (used by /security-review)
- [ ] Listening ports: `ss -tlnp` shows only 127.0.0.1 for app ports
- [ ] Headers present on every response (test)
- [ ] New endpoints validate input and have tests for bad input
- [ ] New dependencies are justified and audited
- [ ] No secrets or data files in git (`git ls-files | grep -E '\.env|data/'` is empty)
- [ ] Any new HTML rendering path is sanitized
- [ ] Threat model table updated if the attack surface changed

## Accepted risks
(Record any finding you choose not to fix here, with the date, reason and when to revisit.)

| Date | Finding | Why accepted | Revisit |
| --- | --- | --- | --- |
| 2026-12-10 | Vite dev server sends no CSP/security headers and needs inline scripts for hot reload | **Resolved for daily use (Phase 7):** `make serve` serves the built frontend from the backend under the strict CSP. Still true of `make web`, which is for development only (loopback bind and Vite host check) | Only if `make web` is ever used beyond development |
| 2026-12-10 | TrustedHostMiddleware compares hostname only, not port | DNS rebinding depends on the hostname; port mismatch adds no exposure on loopback | Phase 8 (if remote access is ever approved) |
| 2026-12-10 | `make api` always runs Uvicorn with auto-reload | **Resolved (Phase 7):** `make serve` runs without reload; `make api` stays for development | (closed) |
| 2026-12-10 | Cytoscape tries to inject a `<style>` tag (`position: relative`); the strict CSP blocks it and logs a console warning | Re-checked in Phase 7 under `make serve`: this is the only CSP message on any of the 11 screens, and the graph works because the container already sets `relative`. Allowing inline styles would weaken XSS protection for one cosmetic rule | If Cytoscape ever needs more inline styles to work |
| 2026-12-10 | `/api/openapi.json` describes every endpoint | Local-only, no secrets in it, and it helps learning | Phase 8 |
| 2026-12-10 | Writes with no `Origin` header are allowed (if JSON) | Browsers always send `Origin` on cross-site POST/PUT, so a forging web page can't omit it; programs without it (curl, tests) are already running as the owner | Phase 8 (any remote access needs real authentication) |
| 2026-12-10 | No request body size cap on JSON writes | **Resolved (Phase 7):** `BodySizeLimitMiddleware` caps writes at 1 MB (50 MB for backup import), counting the body even without Content-Length (413) | (closed) |
| 2026-12-10 | A test-out quiz can be retaken until it passes | Single owner learning for themself; the score is logged with every attempt, and spaced-repetition cards still follow every miss | Revisit if test-outs ever gate something external |
| 2026-12-10 | Placement re-import trusts `kb/placement_results.yaml` | `kb/` is the owner's own reviewed content; it passes the same safe loader and validation as every KB file, and the server refuses to start on a broken KB | Revisit only if KB files ever come from outside |

## Review log
| Phase | Date | Last reviewed commit | Result |
| --- | --- | --- | --- |
| 0 | 2026-12-10 | b9e401d | 0 high, 0 medium, 4 low (1 fixed: dev deps added to `make audit`; 3 accepted) |
| 1 | 2026-12-10 | cd663c0 | 0 high, 0 medium, 4 low (2 fixed: 422 no longer echoes input, KB symlinks refused; 2 accepted) |
| 2 | 2026-12-10 | 9aaf2d0 | 0 high, 0 medium, 4 low (1 fixed: test temp databases now deleted after the run; 3 accepted). Added tests: null/look-alike origins and content types, malformed JSON not echoed. Manual review: the bundled `/security-review` needs a git remote, which this repo does not have |
| 7 | 2026-12-10 | f83522d | Full checklist pass: only 127.0.0.1:8000 listening under `make serve`; headers on every response incl. 413/415/403/static files; `make audit` 0 vulnerabilities (cryptography + cffi + pycparser new); no secrets/data in git; one documented `dangerouslySetInnerHTML`; no raw SQL; database 600 in 700. 1 medium fixed (`make serve` served 404s because the serve switch was read at import; found by running it), 3 accepted risks closed (Vite CSP for daily use, reload mode, body size cap). CSP check of all 11 screens in headless Chromium: only the known Cytoscape inline-style message |
| 6 | 2026-12-10 | 9dfd14f | 0 high, 0 medium, 0 low. Read-only endpoint; unverified certification/career facts are dropped server-side (tested against every certification on every career); source links open with `rel="noopener noreferrer"` and pass the http(s)-only `safeHref` check |
| 5 | 2026-12-10 | 97a7cb9 | 0 high, 0 medium, 0 low. New deps feedparser (+ feedparser-sgmllib) and httpx (now runtime) audited clean. Checked: SSRF refusals (private/loopback/link-local/mapped IPv6, http, credentials, redirect to http or private, >3 redirects, rebinding after DNS), size cap, malicious feed fixture inert, XML bomb not expanded, XXE not resolved, no new listener (outbound only) |
| 4 | 2026-12-10 | 4519450 | 0 high, 0 medium, 1 low fixed (review-card ids above SQLite's integer range caused a 500; now bounded, 422) + 1 accepted (test-outs can be retaken until passed). New deps markdown-it-py, nh3, fsrs audited clean |
| Design foundation | 2026-12-12 | 8a350cf | 0 high, 0 medium, 0 low (`/security-review` plus a manual pass). New deps `@fontsource/ibm-plex-sans` 5.3.1 and `@fontsource/ibm-plex-mono` 5.3.2: pinned exactly with lockfile integrity hashes, no install scripts, no dependencies, CSS and font files only (OFL-1.1); `make audit` 0 vulnerabilities. Fonts are self-hosted (relative `url()`s only), so the CSP stays `'self'` and the browser contacts no third party. New `GET /api/certs/readiness` takes no input and returns only KB titles and topic counts. Every new external link goes through `safeHref`; no new `dangerouslySetInnerHTML`; inline styles are numbers or fixed data colors. Only 127.0.0.1:8000 listening under `make serve`. CSP check of all 12 screens in headless Chromium: only the known Cytoscape inline-style message |
| 9 | 2026-12-13 | 8860869 | 0 high, 0 medium, 0 low. New inputs `?part=` (int 1–50) and `{cert_id}` (pattern + existence) tested with bad values (`<script>`, `../`, 0, 51); 422 bodies don't echo input. Lesson HTML still goes only through `render_file` (markdown-it, raw HTML off, nh3); objective titles shown as React text and in `title` attributes. No new dependencies; `make audit` 0 vulnerabilities; no secrets or data in git; headers present on the new endpoints; only 127.0.0.1:8000 listening under `make serve` (checked with `ss -tlnp`) |
| 10 | 2026-12-13 | 5f4a132 | 0 high, 0 medium, 0 low. First free text you type (phrase cards) and first DELETE endpoints. Bad inputs refused and tested (empty, 201 chars, NUL, newline, extra fields, ids 0/99, lesson 0/101/abc, waves 'third'/'sideways', `..%2F` course id); duplicates 409. `<img src=x onerror=alert(1)>` stored as a phrase renders as escaped text in a real browser (no element created). DELETE without JSON 415, with a foreign Origin 403 (curl). Backup schema strict for the new tables; pre-Phase-10 backups restore. No new dependencies; `make audit` 0 vulnerabilities; no secrets or data in git; CSP and headers present on `/api/courses`; only 127.0.0.1:8000 listening under `make serve` (`ss -tlnp`) |
| 11 | 2026-12-14 | 80411bb | 0 high, 0 medium, 0 low. No new endpoints or dependencies; changes are KB content plus two validator checks (lesson section order; no mains work in elec Apply-it tasks), both tested. Lesson HTML still goes only through `render_file` (markdown-it, raw HTML off, nh3); ~140 new lesson files contain no HTML (kb-check and review). gitleaks over full history: 1 finding, `docs/placement-assessment.html:156` `KEY='kindling-placement-v1'` in commit 9378c22, a localStorage key name, not a secret (false positive). `make audit` 0 vulnerabilities; no secrets or data in git; only 127.0.0.1:8000 listening under `make serve` (`ss -tlnp`). Helper-agent reports treated as untrusted data: facts re-checked, quiz answers recomputed |
| 3 | 2026-12-10 | 0d2dd94 | 0 high, 0 medium, 0 low. Checked: scoring is server-only; `PUT /settings` is an allow-list with strict ranges (read-only keys like `placement_imported_on` refused, tested); `?minutes`/`?limit` bounded (tested); unknown feed ids dropped; saved weights merged onto defaults so stray keys are ignored; browser `localStorage` (time budget only) wrapped in try/catch |
