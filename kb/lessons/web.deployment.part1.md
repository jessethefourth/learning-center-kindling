---
id: lesson.web_deployment.part1
topic: web.deployment
part: 1
title: "From dev server to production: environments, config and listeners"
est_minutes: 35
sources:
  - https://12factor.net/config
  - https://uvicorn.dev/deployment/
---

## Learn
**Deployment** is everything between "it works on my laptop while I'm editing it" and "it runs
reliably for the people who use it". Kindling is a good small case: it already has a development mode
and a production mode, on one machine, for one user.

### Environments
An **environment** is one place the app runs, with its own settings and data.

| | Development | Production |
| --- | --- | --- |
| Goal | fast feedback while changing code | stable, safe, everyday use |
| Kindling command | `make api` + `make web` | `make serve` |
| Front end | Vite dev server on 127.0.0.1:5173, rebuilds on every save | built once into `frontend/dist/`, served by the back end |
| Back end | `--reload`: restarts when code changes | no reload; started once |
| Ports | two (5173 and 8000) | one (8000) |
| Errors (typical apps) | detailed tracebacks on screen are fine | logged privately; users see a plain message (Kindling does this in both modes) |

Bigger teams add a **staging** (or "test") environment: a copy of production with fake data, where
changes are tried before real users see them.

### Build, then run
A **build** turns source code into what actually runs. For Kindling's front end, `npm run build`
type-checks the TypeScript (`tsc --noEmit`) and bundles it with Vite into a few static files in
`frontend/dist/`. The back end is Python, so it has no compile step, but it still has a "build" of
sorts: installing the exact dependencies (`uv sync --frozen`, `npm ci`). Production should run what
was built and tested, not whatever happens to be in your editor.

### Configuration
**Config** is whatever changes between deployments: where the database lives, which hostname, which
credentials. The Twelve-Factor App guide recommends keeping it strictly separate from code, usually in
**environment variables**, and keeping secrets out of the code repository entirely. Kindling has few
settings, so most are constants in `backend/app/config.py`, plus a couple of environment variables:
`KINDLING_DB_PATH` (tests point it at a temporary file so they never touch real progress) and
`KINDLING_SERVE_FRONTEND` (set by `make serve`). `.gitignore` keeps `.env` files, `data/` and any
`*.sqlite` out of git.

### Listeners: where the server answers
A server **binds** (listens) on an IP address and a port.
- `127.0.0.1` (loopback): only programs on this same computer can connect.
- `0.0.0.0`: every network interface, so anyone who can reach the machine (your LAN, or the internet
  if a router forwards the port) can connect.
- A specific LAN IP (like `192.168.1.20`): that one interface.

Kindling hard-codes `HOST = "127.0.0.1"` in `config.py`, and `backend/app/__main__.py` refuses to start
if that is ever changed to something that isn't loopback. `TrustedHostMiddleware` also rejects requests
whose `Host` header isn't `127.0.0.1` or `localhost` (blocking DNS rebinding, where a malicious web page
gets your browser to talk to a local server under another name).

### Reproducible tools and keeping it running
"Works on my machine" usually means two machines had different versions. Kindling pins everything:
`flake.lock` pins the exact nixpkgs (so Python, Node, uv and sqlite are identical), `backend/uv.lock`
pins Python packages and `frontend/package-lock.json` pins npm packages. In production, something also
has to **supervise** the process: start it at boot, restart it if it crashes and collect its logs. On
Linux that is usually a systemd service; Uvicorn's docs also describe Gunicorn and Supervisor. Kindling
doesn't need one yet because you start `make serve` yourself.

**Analogy (kitchen):** development is the test kitchen: you taste, tweak and remake a sauce twenty
times. Production is service: the recipe is fixed, mise en place is prepped (the build), the line runs
from the standardized recipe card (the lockfile), and the pass is the only door food leaves through
(the one listener). Config is the day's specials board: it changes daily without reprinting the menu.

## Example: what `make serve` actually does
From the `Makefile`:
```make
serve:
	cd frontend && npm run build
	cd backend && uv run python -m app --serve
```
1. **Build:** `npm run build` type-checks and bundles the front end into `frontend/dist/`. If the
   TypeScript has a type error, the build stops here and nothing starts.
2. **Start:** `python -m app --serve` runs `backend/app/__main__.py`. It checks that `HOST` is a loopback
   address (or quits with "Refusing to start"), sets `KINDLING_SERVE_FRONTEND=1`, and starts Uvicorn
   with `reload=False` and `server_header=False` (no "server: uvicorn" banner advertising the software).
3. **App startup:** `backend/app/main.py` opens the database with owner-only permissions, applies any
   pending migrations, adds the security middleware (security headers, host check, write protection,
   body size limit) and, because the variable is set, serves the built files from `frontend/dist/`.
4. **Result:** one process, one port (127.0.0.1:8000), strict Content-Security-Policy on every response,
   including the front end's files. That's why the Uvicorn docs reserve `--reload` for local development:
   a server that restarts itself whenever a file changes is a development convenience, not something you
   want in production.

## Practice
1. Kindling's back end listens on `127.0.0.1:8000`. Can your phone on the same Wi-Fi reach it?
2. Name two things that differ between `make api` and `make serve`.
3. A database password is written directly in a `.py` file that is committed to git. Which principle does
   that break, and what's the usual fix?
4. Which Kindling file pins the exact version of Python and Node for everyone using the project?
5. What would happen if someone changed `HOST` in `config.py` to `0.0.0.0` and ran `make serve`?
6. What does a process supervisor such as systemd add in production?

*Answers:* no, loopback only accepts connections from the same computer · any two of: reload on/off; two ports vs one; Vite dev server vs a built `frontend/dist/`; production serves the front end under the strict security headers · keeping config and secrets out of code; put it in an environment variable or a secrets store that isn't committed · `flake.lock` (via `flake.nix`) · it refuses to start: `__main__.py` checks that the host is a loopback address (and a test fails too) · starting at boot, restarting after crashes and collecting logs.

## Apply it
Inspect Kindling in production mode, using commands you already know from Linux:
1. `cd ~/Projects/kindling && nix develop`, then `make serve`. Leave it running.
2. In a second terminal: `ss -tlnp | grep 8000`. Confirm the local address is `127.0.0.1:8000`, not
   `0.0.0.0:8000` or `*:8000`.
3. `curl -s -D - -o /dev/null http://127.0.0.1:8000/api/health` prints only the response headers. Find
   `content-security-policy`, `x-frame-options` and `x-content-type-options`, and notice there is no
   `server:` header.
4. `curl -s -H "Host: evil.example" http://127.0.0.1:8000/api/health` should be refused (`Invalid host
   header`, status 400): that's the DNS-rebinding guard.
5. Stop the server with Ctrl+C. Write down in one sentence each what you'd have to change for a phone to
   reach it, and which of those changes worries you most as a security person. Part 2 covers the answer.

## Bridges
The listener check is net.ports_protocols and sec.attack_surface in practice: every open port is a door,
and binding to loopback is the smallest possible door. Supervising a service is linux.systemd_services,
and pinned flakes are linux.nix_basics; together they're the "build once, run the same everywhere" idea
that DevOps and cloud roles lean on.

## Summary
- Development optimizes for fast change (reload, dev server); production runs a fixed, built, tested version.
- Config (paths, hostnames, secrets) stays out of code; environment variables are the usual home.
- Binding decides who can connect: 127.0.0.1 is this machine only, 0.0.0.0 is every interface.
- Lockfiles (`flake.lock`, `uv.lock`, `package-lock.json`) make every install identical.
- Production processes need a supervisor (often systemd) to start, restart and log them.
