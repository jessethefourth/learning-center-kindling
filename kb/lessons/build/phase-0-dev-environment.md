---
id: build.phase0_dev_environment
title: "Setting up a workshop you can rebuild anywhere"
teaches: [linux.nix_basics, web.git, web.python_basics, web.http_apis, sec.attack_surface]
phase: 0
est_minutes: 40
---

## What we built
Before writing any real features, we built the *workshop*: a set of tools, a folder layout, and
two tiny servers that each say "hello". One command, `nix develop`, gives you the exact same
Python, Node.js and database tools every time, on any NixOS machine. A `Makefile` turns long
commands into short ones (`make test`, `make api`). Both servers listen only on your own computer,
and git now checks the code's style before every save point (commit).

## The key idea: a pinned recipe, not a pile of installs
Think about stocking a restaurant kitchen. If every cook brings their own knives and spices, the
same recipe comes out differently every night. A professional kitchen has a **standard station**:
the same tools in the same places, from the same suppliers.

- `flake.nix` is the **station list**: "Python 3.12, Node 22, SQLite, uv, git, make."
- `flake.lock`, `backend/uv.lock` and `frontend/package-lock.json` are the **supplier invoices**.
  They record the *exact* version (and a fingerprint, or "hash") of every ingredient, so next month
  you get the identical item, not "whatever's newest."

In A+ terms, it's like a standard disk image for help-desk PCs: known-good and repeatable. When
something breaks, you know it wasn't because a tool quietly changed.

## Look at the code

**1. The dev shell (`flake.nix`)**
```nix
packages = [
  python
  pkgs.uv        # Python package manager (reads backend/uv.lock)
  pkgs.nodejs_22 # Node.js LTS + npm (reads frontend/package-lock.json)
  pkgs.sqlite
  ...
];
UV_PYTHON_DOWNLOADS = "never";
```
- `packages = [...]` is the list of tools that appear when you run `nix develop`.
- `UV_PYTHON_DOWNLOADS = "never"` tells uv not to fetch its own Python from the internet. We
  use the one Nix already verified. That's one less download to trust.

**2. Where the server listens (`backend/app/config.py`)**
```python
HOST = "127.0.0.1"
PORT = 8000
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
```
- `HOST` is the IP address the server **binds** to (attaches itself to). `127.0.0.1` is loopback:
  only programs on this computer can reach it. If it were `0.0.0.0` it would bind to *every*
  network card, and any device on your Wi-Fi could connect.
- `PORT = 8000` is the door number. (Network+ link: an open port is a socket in the LISTEN state.)
- `ALLOWED_HOSTS` is checked against the `Host:` line in every request (see Security angle).

**3. Refusing to start in the wrong place (`backend/app/__main__.py`)**
```python
if not ipaddress.ip_address(HOST).is_loopback:
    raise SystemExit(f"Refusing to start: HOST {HOST!r} is not a loopback address.")
uvicorn.run("app.main:app", host=HOST, port=PORT, reload=True, server_header=False)
```
- Line 1 asks Python's `ipaddress` library: "is this a loopback address?"
- Line 2 stops the program with a clear message if it isn't. This is a **guard rail**: a mistake
  turns into an error, not into an exposed server.
- `server_header=False` stops the server from announcing its software name and version, so an
  attacker learns less about it.

**4. Security headers on every response (`backend/app/security.py`)**
```python
"Content-Security-Policy": "default-src 'self'; script-src 'self'; ...",
"X-Content-Type-Options": "nosniff",
"Referrer-Policy": "no-referrer",
"X-Frame-Options": "DENY",
```
These are instructions to the browser. The first one says "only run scripts that come from this
same server." So even if something sneaks text into a page, the browser won't run outside code.

## Security angle
- **Supply chain (Security+):** most of the code we run was written by other people (172 npm
  packages, ~50 Python packages). Lockfiles pin exact versions and hashes, and `make audit` checks
  them against public vulnerability lists. Every new dependency needs a reason.
- **We turned off FastAPI's built-in docs page.** It loads scripts from a third-party website (a
  CDN). That breaks our "no third-party scripts" rule, and it would let that site run code on our page.
- **DNS rebinding:** a malicious website could point its own domain name at `127.0.0.1` and get
  your browser to talk to your local server. The request would carry `Host: evil.example`, and
  both our backend (400) and Vite (403) reject it. We tested this.
- **Reading `ss -tlnp` correctly:** the line `127.0.0.1:8000  0.0.0.0:*` shows a *local* address of
  127.0.0.1. The `0.0.0.0:*` column is the *peer* (remote) side, meaning "any remote address could
  connect", but only through loopback. The column that matters for exposure is the first one.
- **`.gitignore`** keeps `.env` files and your `data/` folder out of git history forever.

## Try it
Make the guard rail fire:
1. In `backend/app/config.py`, change `HOST = "127.0.0.1"` to `HOST = "0.0.0.0"`.
2. Run `make test`, then `make api`.
3. **Expected:** `test_configured_host_is_loopback` fails, and `make api` prints
   `Refusing to start: HOST '0.0.0.0' is not a loopback address.`
4. Change it back, or run `git checkout backend/app/config.py`, and confirm `make test` passes again.

*Hint:* `git diff` shows exactly what you changed before you undo it.

## Check yourself
These questions are also in `kb/quizzes/build.phase0_dev_environment.yaml`.
1. What's the difference between binding to `127.0.0.1` and `0.0.0.0`?
2. What problem does a lockfile solve?
3. Why does the backend reject a request whose `Host` header is `evil.example`?
4. Why did we turn off the automatic API docs page?
5. In `ss -tlnp` output, which column tells you whether a port is exposed to the network?
