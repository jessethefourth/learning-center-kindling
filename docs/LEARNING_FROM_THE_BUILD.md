# Learning from the build

Every phase of building Kindling doubles as a lesson. Build lessons are saved in `kb/lessons/build/`
and linked to the web-development and security topics they teach, so finishing them counts as progress
inside the app itself.

## Lesson format
Save as `kb/lessons/build/phase-<n>-<slug>.md` with this frontmatter:
```yaml
---
id: build.phase1_kb_loader
title: "How the app reads its knowledge base"
teaches: [web.python_basics, web.http_apis, sec.appsec_owasp]   # topic ids from kb/topics
phase: 1
est_minutes: 30
---
```
Sections:
1. **What we built:** 3–5 sentences, no jargon.
2. **The key idea:** one concept explained with an analogy from IT support, electrical work or cooking.
3. **Look at the code:** 2–4 short excerpts from the real repo, with file paths, each explained line by line.
4. **Security angle:** what could go wrong here and what we did about it.
5. **Try it:** one small hands-on change for the owner to make (with a hint and the expected result).
6. **Check yourself:** 3–5 quiz questions. Also add them to `kb/quizzes/` so they become review cards.

## What each phase teaches
| Phase | Front-end / back-end ideas | Security ideas |
| --- | --- | --- |
| 0 Dev environment | Reproducible environments, package managers, lockfiles, git | Supply chain basics, `.gitignore`, why pin versions |
| 1 KB + graph | Files vs databases, data validation, REST endpoints, components | Safe YAML loading, input validation |
| 2 Progress + placement | Databases, schemas, migrations, forms, state | SQL injection and parameterized queries, least privilege on files |
| 3 Recommender + Today | Algorithms, unit tests, pure functions, UI state | Business-logic testing, avoiding trust in client data |
| 4 Lessons + SRS | Rendering markdown, libraries vs writing it yourself | XSS and sanitization, Content Security Policy |
| 5 News | HTTP clients, scheduling, caching | SSRF, timeouts and size caps, untrusted input from the internet |
| 6 Careers | Joining data, derived values, data provenance | Integrity of facts, citing sources |
| 7 Hardening | Headers, error handling, backups | Threat modeling, attack surface reduction, dependency audits |
| 8 Remote access | Reverse proxies, TLS, authentication | Network exposure, zero trust, VPN vs public endpoint |

## Rules
- Teach with the owner's actual code, not generic examples.
- Point out where a concept connects to A+, Network+ or Security+ material (e.g. ports and binding map to Network+ ports and protocols; CSP and XSS map to Security+ application attacks).
- Keep each lesson to 45 minutes or less. Split it if it runs longer.
