---
id: build.phase7_hardening
title: "Hardening, backups and Kindling's threat model"
teaches: [sec.fundamentals, sec.attack_surface, sec.crypto_basics, sec.incident_response, linux.permissions]
phase: 7
est_minutes: 45
---

## What we built
The last phase makes Kindling ready to live with:
- **`make serve`** runs it the way you'll actually use it. One program on one port (127.0.0.1:8000),
  no auto-reload, and every page served under the strict security headers.
- **Backups:** download your progress from **Settings** (optionally encrypted with a passphrase), or
  run `make backup` in a terminal. Restoring checks the file completely before changing anything.
- **Limits:** oversized requests are refused before they can fill memory.
- A full **security review** against `docs/SECURITY.md`. Running `make serve` for real caught a bug
  that every unit test had missed.

## The key idea: a threat model
A **threat model** answers four questions (a common framing, used widely in security work):
1. **What are we building?** A single-user learning app on your own machine.
2. **What can go wrong?** Who might attack, how, and what they'd want.
3. **What are we doing about it?** A defense for each path.
4. **Did we do a good enough job?** Tests, reviews, and the risks we've knowingly accepted.

Think of a kitchen's food-safety plan (HACCP, Hazard Analysis and Critical Control Points). You list
the hazards (raw chicken, the cooling window, allergens), pick the control point for each
(separate boards, cooling logs, labels), and check them on a schedule. Kindling's version of that plan
is the table in `docs/SECURITY.md`. Here it is, condensed:

| Who or what | How they'd try | What stops it | Built in phase |
| --- | --- | --- | --- |
| Another device on your Wi-Fi | Connect to an open port | Only 127.0.0.1 listens | 0 |
| A malicious web page you visit | Make your browser call Kindling (CSRF, DNS rebinding) | Host check, JSON-only writes, Origin check, no CORS | 0, 2 |
| Script hidden in content | XSS via lessons, notes or news | Plain text for notes and news, a sanitizer for lessons, the CSP, a lint rule | 1, 4, 5 |
| A hostile feed or redirect | SSRF into your network | HTTPS only, public addresses checked twice, redirects re-checked, caps | 5 |
| Bad or tampered data files | YAML tricks, XML bombs, a tampered backup | Safe loaders, validation, encryption that detects tampering, all-or-nothing imports | 1, 5, 7 |
| Other users on this computer | Reading your database or backups | Files 600 in folders 700 | 2, 7 |
| A compromised library | Supply chain | Few dependencies, lockfiles, `make audit` | 0–7 |
| You, by accident | Overwriting progress | Confirm prompts, `make db-reset` backs up first, manual states survive re-imports | 2, 7 |

## Look at the code

**1. Encrypted backups (`backend/app/services/backup.py`)**
```python
kdf = Scrypt(salt=salt, length=32, n=SCRYPT_N, r=SCRYPT_R, p=SCRYPT_P)
token = Fernet(_key(passphrase, salt)).encrypt(json.dumps(data).encode("utf-8"))
```
- **scrypt** turns a passphrase into a key. It's deliberately slow and memory-hungry, so each guess
  costs an attacker real time and memory.
- **salt:** random bytes stored with the file, so the same passphrase gives a different key each time.
- **Fernet** encrypts *and* adds an authentication tag. Change one character of the file and decryption
  fails. A test flips one character to prove it.

**2. All-or-nothing restore**
```python
backup = decode(body.backup, body.passphrase)   # validate everything first
with transaction(request.app.state.db) as session:
    return restore(session, backup)              # then replace in one transaction
```
The same idea as the Phase 2 placement import, now protecting your whole history.

**3. The bug that only a real run could find (`backend/app/config.py`)**
```python
def frontend_dist_from_env() -> Path | None:
    """Read at app creation, not at import, so `python -m app --serve` can switch it on first."""
```
`make serve` first answered 404 for every page. The setting was read when the config file was
*imported*, which happened before the `--serve` flag set it. Every unit test passed, because the
tests built the app directly. **Run the real thing before calling it done.**

## Security angle
- **Defense in depth:** almost every row in the table has two or more layers, so one mistake isn't a breach.
- **Accepted risk is a decision, not an oversight.** `docs/SECURITY.md` lists what we chose *not* to fix
  and why. Examples: Cytoscape's blocked inline style, and test-outs being retakeable. Three accepted
  risks were closed in this phase.
- **Backups are part of incident response** (see the incident response lesson). An encrypted, tested
  backup is what makes recovery possible.

## Try it
1. Run `make serve` and open http://127.0.0.1:8000. In another terminal, run `ss -tlnp` and confirm that
   only `127.0.0.1:8000` is listed.
2. Go to **Settings**, enter a passphrase of 12 or more characters, and download a backup. Open the
   file in a text editor: no topic names should be readable.
3. Restore it with the right passphrase. *Expected:* everything is the same. Then try a wrong one.
   *Expected:* refused, and nothing changed.
4. Your turn at question 2: add one row to the threat table for a threat we haven't covered. (For
   example: someone with your unlocked laptop. What would protect you?) Put it in `docs/SECURITY.md`
   under the table, and decide whether it's worth fixing or should be accepted.

## Check yourself
1. Name the four questions of a threat model.
2. Why stretch a passphrase with scrypt instead of using it directly as a key?
3. What does Fernet's authentication tag protect against?
4. Why did `make serve` pass every unit test but fail when run for real?
5. What makes an "accepted risk" different from an ignored bug?

(Also in `kb/quizzes/build.phase7_hardening.yaml`.)
