---
id: lesson.sec_appsec_owasp.part2
topic: sec.appsec_owasp
part: 2
title: "Access control, sessions and forgery: IDOR, CSRF, SSRF and secure cookies"
est_minutes: 35
objectives: [cert.comptia_security_plus:4.1, cert.comptia_security_plus:2.5]
sources:
  - https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/
  - https://top10.owasp.org/2025/0x00_2025-Introduction/
  - https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
  - https://www.comptia.org/en-us/certifications/security/v8/
---

## Learn
Part 1 was about input turning into code. This part is about the app **trusting the wrong thing**:
the wrong user, the wrong website, or the wrong destination. A01:2025 Broken Access Control sits at
number one of the OWASP Top 10 for this reason: it is the most common serious flaw in tested apps.

Analogy (banking): a teller who hands over any account's statement as long as you can recite an
account number has broken access control. Being logged in (authentication) is the customer showing ID;
**authorization** is the teller checking that *this* customer may see *this* account. Apps often do the
first and forget the second.

### Broken access control patterns
| Pattern | What happens | Fix |
| --- | --- | --- |
| **IDOR** (insecure direct object reference) | `/api/invoices/1042` works; changing it to `1043` shows someone else's invoice | Check ownership on the server for every object, every request |
| **Vertical privilege escalation** | A normal user reaches `/admin` or calls an admin API | Deny by default; enforce roles server-side, not by hiding buttons |
| **Horizontal privilege escalation** | One user acts as another user of the same level (IDOR is the usual cause) | Same: per-object authorization |
| **Directory (path) traversal** | `?file=../../etc/passwd` walks out of the intended folder | Map IDs to files; canonicalize the path and confirm it stays inside the base folder |
| **Forced browsing / missing function-level checks** | Unlinked pages or APIs are reachable by guessing URLs | Every route checks permissions; "hidden" is not "protected" |

Security+ lists **privilege escalation** and **directory traversal** among application attacks (2.5).

### Forgery: CSRF and SSRF
- **CSRF** (cross-site request forgery): a malicious page makes the *victim's browser* send a request to
  a site where the victim is logged in. The browser attaches the session cookie automatically, so the
  request looks legitimate. Classic target: "change email" or "transfer funds".
  Defenses: **anti-CSRF tokens** (a secret value the attacker's page cannot read), **SameSite** cookies,
  checking the **Origin** header, and requiring re-authentication for sensitive actions.
- **SSRF** (server-side request forgery): the app fetches a URL the user supplies ("import an image from
  a link"), and the attacker points it at an internal address, such as a cloud metadata service or an
  admin panel on `127.0.0.1`. The *server* is the one tricked, and it sits inside the firewall. OWASP
  2025 files SSRF under A01. Defenses: allow list of destinations, block internal and link-local ranges,
  disable redirects, and segment the server's outbound access.

Memory hook: **C**SRF fools the **C**lient's browser; **S**SRF fools the **S**erver.

### Sessions and secure cookies (Security+ 4.1)
After login, the session ID in a cookie *is* the user. Protect it with cookie attributes:
| Attribute | Effect | Stops / reduces |
| --- | --- | --- |
| `Secure` | Sent only over HTTPS | Sniffing on the wire |
| `HttpOnly` | JavaScript cannot read it | Cookie theft through XSS |
| `SameSite=Strict` or `Lax` | Not sent (or sent only on top-level navigation) on cross-site requests | CSRF |
| Short `Max-Age`/`Expires`, narrow `Path`/`Domain` | Limits lifetime and scope | Replay of a stolen cookie |

Also: issue a **new session ID at login** (stops *session fixation*, where the attacker plants a known
ID before the victim logs in), invalidate it on logout and after idle time.

A **replay attack** (Security+ 2.5) re-sends a captured valid message or token. Defenses are
freshness: short-lived tokens, nonces (one-time numbers), timestamps and TLS.

### A07:2025 Authentication Failures, briefly
Credential stuffing (reused passwords from other breaches), no rate limiting on login, weak password
recovery, and missing MFA. Controls: MFA, rate limiting and lockout with care, breached-password
checks, and generic error messages ("invalid username or password") to slow user enumeration.

## Example: Kindling's own CSRF defense
Kindling has no login (it runs only on 127.0.0.1), but any website the owner visits could still try to
send a write request to `http://127.0.0.1:8000/api/...`. Open `backend/app/security.py` and find
`WriteProtectionMiddleware`. It refuses any POST/PUT/PATCH/DELETE unless:
1. the body is `application/json` (a plain HTML form can't send that; a cross-site script would need a
   CORS preflight that Kindling never approves), and
2. the `Origin` header, when present, is Kindling's own address.

That's two independent CSRF defenses: content-type enforcement and Origin checking. A bank with login
cookies would add `SameSite` cookies and anti-CSRF tokens on top.

## Practice
1. A user changes `?account=5531` to `?account=5532` and sees another customer's balance. Name the flaw and the fix.
2. A profile-picture "fetch from URL" feature returns data from `http://169.254.169.254/`. Which attack, and where in the OWASP Top 10:2025 is it?
3. Which cookie attribute stops JavaScript from reading the session cookie?
4. An attacker's page auto-submits a hidden form to `bank.example/transfer` while the victim is logged in. What attack, and name two defenses.
5. A request for `/download?file=../../../../etc/shadow` returns a file. Which attack?

*Answers:* IDOR (broken access control); check on the server that the logged-in user owns that account · SSRF, part of A01:2025 Broken Access Control · HttpOnly · CSRF; anti-CSRF tokens and SameSite cookies (also Origin checks, re-authentication) · directory (path) traversal.

## Apply it
Start Kindling with `make serve`, open http://127.0.0.1:8000 and then the browser's developer tools
(F12) > Network tab. Click around, select any `/api/` response and read its **response headers**: find
`Content-Security-Policy`, `X-Frame-Options` and `X-Content-Type-Options`. Then in a terminal, try a
forged write the way a malicious site would, and watch Kindling refuse it:

```bash
curl -i -X POST http://127.0.0.1:8000/api/activity \
  -H 'Content-Type: application/x-www-form-urlencoded' -d 'x=1'
```
You should see `415`. Note which middleware in `backend/app/security.py` produced it, and in one
sentence each, write which OWASP category each of the three headers helps with. (This is your own app on
your own machine: fully legal.)

## Bridges
FinTech security: IDOR and CSRF on a banking app mean moving or exposing real money, which is why PCI DSS
and bank regulators expect access control testing (bridge "Payment security"). This also continues
web.http_apis: methods, headers and cookies are the raw material of every attack here.

## Summary
- A01:2025 Broken Access Control is #1: IDOR, privilege escalation, path traversal, forced browsing and now SSRF.
- Authorization must be checked server-side, per object, on every request; deny by default.
- CSRF abuses the victim's browser (defend with tokens, SameSite, Origin checks); SSRF abuses the server (allow lists, block internal ranges).
- Secure cookies: Secure, HttpOnly, SameSite, short lifetime; rotate session IDs at login to stop fixation.
- Replay is stopped by freshness: nonces, timestamps, short-lived tokens.
