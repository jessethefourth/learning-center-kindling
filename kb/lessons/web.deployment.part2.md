---
id: lesson.web_deployment.part2
topic: web.deployment
part: 2
title: "Going online: reverse proxies, TLS, access and backups"
est_minutes: 40
sources:
  - https://letsencrypt.org/how-it-works/
  - https://caddyserver.com/docs/automatic-https
  - https://nginx.org/en/docs/http/ngx_http_proxy_module.html
  - https://uvicorn.dev/deployment/
  - https://www.cisa.gov/back-business-data
---

## Learn
Part 1 ended with a question: what changes if Kindling had to be reachable from somewhere other than
this computer? Almost everything about trust. On 127.0.0.1, the only possible client is you. Once it
listens on a network, every request might be a stranger. (Kindling's own remote-access phase is on hold
by your decision until the app is finished; this lesson describes the options, it doesn't build them.)

### The reverse proxy
A **reverse proxy** is a server that sits in front of your app, receives every request from outside and
passes it on to the app, which keeps listening only on loopback (or a local socket). Common ones are
nginx and Caddy. It typically does:
- **TLS termination:** it holds the certificate and handles HTTPS, then talks plain HTTP to the app on
  the same machine.
- **Routing:** `example.com/api` to one app, `example.com/` to static files, several sites on one IP.
- **Buffering and limits:** it absorbs slow clients, caps request sizes and can rate-limit.
- **Authentication in front of the app** (for example single sign-on or basic auth), for apps that
  have no logins of their own, like Kindling.

Because the app now sees every request coming *from the proxy*, the proxy adds headers such as
`X-Forwarded-For` (the real client IP) and `X-Forwarded-Proto` (http or https). The app must trust
those headers **only from the proxy**: Uvicorn's `--forwarded-allow-ips` setting exists for this, and
its docs warn to trust only clients you actually can. Otherwise any attacker could send
`X-Forwarded-For: 127.0.0.1` and pretend to be local.

### TLS certificates and ACME
HTTPS needs a certificate a browser trusts (you know the crypto side from Security+ topics). Let's
Encrypt is a free, automated certificate authority. Its protocol, **ACME**, works like this: your
server's ACME client asks for a certificate for a domain, the CA sets a **challenge** (put a file at a
well-known HTTP path, or create a DNS record), the CA checks it from several network locations, and if
it passes, issues the certificate. Renewal repeats the same steps automatically. Caddy does all of this
by default for public domain names and redirects HTTP (port 80) to HTTPS (port 443).

### What else changes online
| Concern | On 127.0.0.1 | Online |
| --- | --- | --- |
| Who can connect | only you | anyone who can route to it |
| Authentication | not needed | required: real logins, MFA, or a network that only lets you in |
| `Host` allow-list | `127.0.0.1`, `localhost` | must add the real hostname, nothing broader |
| Secrets | none | TLS keys, passwords: kept out of git, owner-only files |
| Updates | when convenient | patching becomes urgent (`make audit`, OS updates) |
| Logs and monitoring | optional | needed: you have to notice attacks and outages |
| Firewall | nothing listening outside | open only 443 (and 80 for the redirect/challenge) |

### Hosting choices
- **Your own machine, private network only:** a mesh VPN or overlay (WireGuard, Tailscale) gives your
  devices private addresses; the app is reachable only by devices you enrolled, never by the public
  internet. Smallest attack surface; this is one of the two options the Kindling spec lists for a
  future phone-access phase.
- **Your own machine, public:** port forwarding on the router plus a reverse proxy with authentication.
  More exposure: the whole internet can knock.
- **A rented server (VPS) or a platform service (PaaS):** someone else runs the hardware (and, for PaaS,
  the OS). Always on, but your data now lives on their machines.

### Backups: the part people skip
Deployment includes being able to recover. CISA describes the **3-2-1** guideline: 3 copies of
important files, on 2 different types of storage media, with 1 copy off-site. CISA also lists offline
copies among backup protections, because ransomware goes after backups it can reach. Two more rules:
**encrypt** backups that leave your control, and **test restores**, because a backup you've never
restored is a hope, not a plan. Kindling covers the first steps: `make backup` writes a JSON file
(mode 600 in a 700 folder), `make backup-encrypted` seals it with a passphrase-derived key (scrypt) and
authenticated encryption (Fernet), and restore validates the whole file before changing anything.

**Analogy (banking):** your app on loopback is cash in the back-office safe. Going online is opening a
branch: you need a front door with a guard (reverse proxy), armored transport (TLS), customer ID checks
(authentication), cameras (logs), and off-site copies of the ledgers (backups), tested by actually
reconciling them, not just assuming they're there.

## Example: designing phone access for Kindling (on paper only)
Suppose the owner one day approves phone access. A sensible design that keeps Kindling's rules:
1. **Keep the app on 127.0.0.1.** Kindling doesn't change at all.
2. **Option A, private overlay:** install WireGuard or Tailscale on the PC and the phone. Put a small
   reverse proxy on the PC, listening only on the overlay interface, forwarding to 127.0.0.1:8000. The
   phone is the only other device on that network.
3. **Option B, public reverse proxy:** forward port 443 on the router to the proxy, get a certificate
   via ACME, and require a login at the proxy. Every bot on the internet can now reach the login page.
4. **Either way:** add the new hostname to `ALLOWED_HOSTS` (and only that), add its origin to
   `ALLOWED_ORIGINS` so writes are accepted, set the proxy as the only trusted source of forwarded
   headers, and revisit the accepted risks in `docs/SECURITY.md` that were deferred "to Phase 8" (for
   example, writes without an `Origin` header are only safe because nobody else can connect today).
5. **Backups:** before any of this, a tested encrypted backup off the machine.

Option A wins for one user: same convenience, almost no public attack surface.

## Practice
1. Name two jobs a reverse proxy commonly does.
2. Why must an app trust `X-Forwarded-For` only from its own proxy?
3. In ACME, what proves to the certificate authority that you control the domain?
4. Your backup lives on the same SSD as the database. Which part of 3-2-1 is missing first?
5. For a single-user app, why is a private overlay network usually safer than a public reverse proxy
   with a login page?
6. Which file would you need to change so Kindling accepts requests for a new hostname?

*Answers:* any two of: TLS termination, routing, buffering and size limits, authentication in front of the app · otherwise any client could fake the header and pretend to be a trusted or local IP · completing a challenge: a file at a well-known HTTP path or a DNS record, checked by the CA · the second medium and the off-site copy (it's one device); a single SSD failure loses both · only enrolled devices can even reach the app, so there is no public login page to attack · `backend/app/config.py` (`ALLOWED_HOSTS`, and `ALLOWED_ORIGINS` for writes).

## Apply it
Run a **restore drill** without touching your real progress:
1. `cd ~/Projects/kindling && nix develop`, then `make backup-encrypted` and choose a passphrase you'll
   remember (12+ characters). Note the file name it prints.
2. Make a throwaway folder: `mkdir -m 700 ~/kindling-drill`.
3. Restore into a scratch database by pointing Kindling's config at it:
   `KINDLING_DB_PATH=$HOME/kindling-drill/drill.sqlite make restore FILE=data/backups/kindling-YYYYMMDD-HHMMSS-encrypted.json`
   and type `restore` when asked.
4. Compare: `sqlite3 ~/kindling-drill/drill.sqlite "select count(*) from mastery;"` versus the same
   query on `data/kindling.sqlite`. The numbers should match.
5. Clean up with `rm -r ~/kindling-drill`. Then copy the encrypted backup to a USB drive you keep
   elsewhere: you now have 3-2-1 (or close) for your learning record, and you know the restore works.

## Bridges
TLS and certificates are sec.crypto_basics applied; trusting forwarded headers only from the proxy is
the same allow-list thinking as firewall rules in sec.network_defense. The 3-2-1 backup and restore
testing habit is core incident-response material (sec.incident_response), and segmenting a service
behind a private overlay is the OT-security idea of keeping control systems off the open internet.

## Summary
- A reverse proxy fronts the app: TLS, routing, limits and often authentication; the app stays on loopback.
- Trust forwarded headers only from your own proxy.
- ACME (Let's Encrypt) automates certificates: prove control with an HTTP or DNS challenge, then renew automatically.
- Going online means authentication, a tight `Host` allow-list, secrets handling, patching and logs.
- Backups follow 3-2-1 (CISA), are encrypted when they leave your control, and are only real once a restore has been tested.
