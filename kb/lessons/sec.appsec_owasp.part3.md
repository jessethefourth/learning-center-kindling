---
id: lesson.sec_appsec_owasp.part3
topic: sec.appsec_owasp
part: 3
title: "Building it securely: supply chain, misconfiguration, errors and secure code tooling"
est_minutes: 40
objectives: [cert.comptia_security_plus:4.1, cert.comptia_security_plus:2.4]
sources:
  - https://top10.owasp.org/2025/
  - https://top10.owasp.org/2025/0x00_2025-Introduction/
  - https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/
  - https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/
  - https://csrc.nist.gov/pubs/sp/800/218/final
  - https://www.comptia.org/en-us/certifications/security/v8/
---

## Learn
Parts 1 and 2 were about bugs an attacker can poke from the browser. The rest of the OWASP Top 10:2025
is mostly about **how software is built, configured and run**. These are the categories a security
administrator (the Security+ job role) can fix with process and tooling, not just code.

### The "operations" half of the list
| Category | Typical finding | Control |
| --- | --- | --- |
| **A02 Security Misconfiguration** | Default admin password, directory listing on, debug mode in production, public cloud bucket, missing security headers | Hardened baseline, config as code, automated checks |
| **A03 Software Supply Chain Failures** | A dependency with a known CVE, a malicious package, a compromised build server or update | SBOM, software composition analysis (SCA), trusted and signed sources, staged rollouts |
| **A04 Cryptographic Failures** | Passwords hashed with a fast hash, HTTP instead of HTTPS, hardcoded keys | Modern algorithms, TLS everywhere, proper key storage |
| **A06 Insecure Design** | A "reset password" flow that can be skipped; no limit on gift card guesses | Threat modeling at design time; abuse cases |
| **A08 Software or Data Integrity Failures** | Auto-update without signature checks; deserializing untrusted data | Code signing and verification; integrity checks |
| **A09 Security Logging and Alerting Failures** | Failed logins not logged; logs exist but nothing alerts | Log security events, centralize, alert on patterns |
| **A10 Mishandling of Exceptional Conditions** | Stack traces shown to users; an error path that skips the auth check (fails open); half-finished transactions | Global exception handler, generic messages, fail closed and roll back |

OWASP's A03 page lists real cases, including SolarWinds (a trusted vendor's update carried malware) and
the 2025 Shai-Hulud npm worm, which stole developer tokens to publish malicious versions of other packages.

### Code-level weaknesses Security+ names (2.4)
- **Hardcoded secrets:** API keys or passwords written into source code. Anyone with the repo, or a
  decompiled binary, has them. Fix: environment variables or a secrets manager, then *rotate* the leaked
  secret (deleting it from the code doesn't remove it from git history).
- **Unsafe exception handling:** catching errors in a way that leaks details or leaves the program in an
  insecure state. This is exactly A10.
- **Race conditions, TOC/TOU** (time-of-check to time-of-use): the program checks something, then uses
  it a moment later, and an attacker changes it in between. Example: check "balance ≥ $100", then debit;
  two simultaneous withdrawals both pass the check. Fix: make check-and-use one atomic operation (a
  database transaction or lock).
- **Malicious update:** a legitimate update channel delivers attacker code (the supply chain again).

### The Security+ 4.1 application security toolbox
- **Input validation** and **secure cookies** (parts 1 and 2).
- **Static code analysis** (SAST, static application security testing): tools read the source code
  without running it and flag risky patterns (SQL built from strings, `shell=True`, weak hashes). Fast and
  early, but can't see runtime behavior and produces false positives. Its partner, **DAST** (dynamic
  testing), attacks the running app from outside.
- **Code signing:** the publisher signs the software with a private key; the installer checks the
  signature with the public key in a certificate. It proves **who** published it and that it **wasn't
  changed**. It does *not* prove the code is safe: a compromised build server signs malware too.
- **Repositories: secrets scanning:** scan commits for keys and passwords before or as they are pushed.
- **Sandboxing:** run untrusted code or files in an isolated environment with no access to the real system.
- **WAF** and **rate limiting** in front of the app; **application control** (allow lists of programs) on hosts.

NIST's Secure Software Development Framework (SSDF, SP 800-218) bundles these practices into a
development life cycle: prepare the organization, protect the software, produce well-secured software,
and respond to vulnerabilities.

Analogy (kitchen): SAST is reading the recipe for dangerous steps before anyone cooks; DAST is tasting
the finished dish; SCA and an SBOM are checking every supplier's delivery against recall notices; code
signing is the sealed, labelled crate that proves the supplier sent it and nobody opened it on the way.

## Example: an exception that fails open
```python
def can_view(user, doc):
    try:
        return permissions_service.check(user, doc)
    except TimeoutError:
        return True   # "don't block users if the service is slow"
```
When the permissions service is slow (or an attacker makes it slow), everyone can view everything: a
**fail-open** bug (A10, and a broken access control outcome). Fail closed instead: return `False`, log the
event and alert if it repeats. Kindling does the related job for unexpected errors:
`SecurityHeadersMiddleware` in `backend/app/security.py` logs the full error locally and returns only
"Internal server error", so stack traces never reach the browser.

## Practice
1. A pentest finds `/.git/` downloadable on a production web server. Which OWASP Top 10:2025 category?
2. A developer removes an AWS key from the code and pushes a new commit. Is the problem solved?
3. Two simultaneous gift card redemptions both succeed although the card had value for one. Name the weakness.
4. Which tool type reads source code without running it, and which attacks the running app?
5. A signed installer from a vendor contains malware inserted on the vendor's build server. Did code signing fail?
6. Which document lists every component and version inside an application?

*Answers:* A02:2025 Security Misconfiguration · no: the key is still in git history and must be rotated (revoked and replaced) · a race condition (TOC/TOU) · SAST reads code; DAST attacks the running app · no: signing proved who published it and that it wasn't changed after signing; it never proves the code is safe (a supply chain failure, A03) · an SBOM (software bill of materials).

## Apply it
Run static analysis and secrets scanning on Kindling, your own code, with tools from nixpkgs (nothing is
installed permanently):

```bash
cd ~/Projects/kindling
nix shell nixpkgs#bandit -c bandit -r backend/app -ll        # Python SAST, medium+ severity
nix shell nixpkgs#gitleaks -c gitleaks detect --source . -v  # secrets in files and git history
```
For each finding, decide: real issue, false positive, or accepted risk. A good first one to judge: bandit
may flag `yaml.load` in `backend/app/kb/loader.py` as unsafe. Read the line: the loader passed in is a
subclass of `SafeLoader`, so the tool's pattern match is a false positive, which is exactly why SAST
output needs a human. Note one finding (or the
absence of findings) in your study notes with the OWASP category it would fall under. If anything real
turns up, don't fix it silently: raise it with the project's security review, as CLAUDE.md asks.

## Bridges
This is the build side of Kindling itself: each phase ends with a security review, and docs/SECURITY.md
is a living misconfiguration and supply chain checklist (bridge "Building it securely"). CySA+ later
asks you to read SAST, DAST and SCA output and prioritize the findings (sec.vuln_mgmt).

## Summary
- The rest of the OWASP Top 10:2025 is about build and operations: misconfiguration (A02), supply chain (A03), crypto (A04), design (A06), integrity (A08), logging and alerting (A09), exceptional conditions (A10).
- Security+ 2.4 code weaknesses: hardcoded secrets, unsafe exception handling, race conditions (TOC/TOU), malicious updates.
- Security+ 4.1 controls: input validation, secure cookies, static code analysis, code signing, secrets scanning, sandboxing, WAF and rate limiting.
- Code signing proves origin and integrity, not safety; SAST reads code, DAST attacks the running app.
- Fail closed: on error, deny, roll back, log, and show users a generic message.
