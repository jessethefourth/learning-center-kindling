---
id: lesson.sec_iam.part2
topic: sec.iam
part: 2
title: "Passwords, MFA, SSO and federation"
est_minutes: 40
objectives: [cert.comptia_security_plus:4.5]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://pages.nist.gov/800-63-4/sp800-63b.html
  - https://csrc.nist.gov/pubs/sp/800/63/4/final
  - https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf
  - https://www.rfc-editor.org/rfc/rfc6749
  - https://openid.net/specs/openid-connect-core-1_0.html
  - https://www.rfc-editor.org/rfc/rfc6238
---

## Learn
Part 1 decided *what* an account may do. This part is about proving *who* is using it, and doing that once
for many systems. Kitchen analogy: the staff entrance has a keypad code (something you know), a badge
(something you have) and the sous-chef who recognizes you (something you are). SSO is the wristband from
the front door that every station in the kitchen accepts, and federation is a partner restaurant honoring
your wristband too.

### Password concepts
Modern guidance (NIST SP 800-63B-4, part of the Revision 4 suite finalized in 2025) has moved away from the
old "complex and changed every 90 days" rules:
- **Length beats complexity**: at least **15 characters** when a password is the only factor, at least 8 when
  it's one factor of MFA; allow at least 64 characters, spaces and Unicode.
- **No composition rules** (no forced "one symbol, one digit"); they produce predictable `Summer2026!`.
- **No scheduled expiration**: change only on evidence of compromise.
- **Check against a blocklist** of breached, common and context words (company name, username).
- **Allow password managers** and pasting.
The exam may still list classic settings: **length, complexity, reuse/history, expiration, age** (minimum
age stops someone cycling back to an old password). Know what each does, and that current NIST advice prefers
length and blocklists.

**Password managers** generate and store unique passwords. **Passwordless** login uses something other
than a typed secret, most often **passkeys** (FIDO2/WebAuthn): the device holds a private key, unlocked by a PIN
or biometric, and signs a challenge bound to the real site's domain.

### Multifactor authentication (MFA)
Factors are **types**, not counts: something you **know** (password, PIN), **have** (phone, hardware key,
smart card), **are** (fingerprint, face) and sometimes somewhere you **are** (location). Password + security
question is still one factor.

| Method | Notes |
| --- | --- |
| **Hardware security key** (FIDO2) | Strongest common option; **phishing-resistant** because the key checks the site's domain |
| **Smart card / PIV** with certificate | Common in government and enterprises |
| **Authenticator app, TOTP** | Time-based one-time password, a code that changes every 30 seconds (RFC 6238) |
| **HOTP** | Counter-based one-time password; the code changes each use, not with time |
| **Push notification** | Easy, but open to **MFA fatigue** (push bombing): attacker spams prompts until the user taps Approve. Fix with **number matching** |
| **SMS / voice codes** | NIST lists PSTN delivery as **restricted** because of SIM swapping and interception |
| **Biometrics** | Measured by **FAR** (false acceptance rate), **FRR** (false rejection rate) and their crossover, the **CER** (lower is better) |

NIST counts methods where the user types a code (OTP, SMS) as **not** phishing-resistant: a fake site can
relay the code in real time. Phishing-resistant MFA binds the login to the real site (WebAuthn) or channel.

### Single sign-on (SSO) and federation
**SSO**: authenticate once to an **identity provider (IdP)**, then reach many apps (**service providers**,
SP, or relying parties) without logging in again. Benefits: one strong MFA point, one place to disable a
leaver. Risk: the IdP is a single point of compromise (part 1 of sec.attack_surface).

**Federation**: separate organizations trust each other's IdPs, so a partner's employee logs in with their own
company account.

| Protocol | What it carries | Typical use |
| --- | --- | --- |
| **SAML** 2.0 (Security Assertion Markup Language) | XML **assertions** signed by the IdP: "this user authenticated, with these attributes" | Enterprise web SSO to SaaS |
| **OAuth 2.0** (RFC 6749) | **Authorization**: an access token that lets an app act on a user's behalf, with **scopes**, without the password | "Let this app read your calendar" |
| **OpenID Connect (OIDC)** | **Authentication** on top of OAuth 2.0: adds an **ID token** (a JWT, JSON Web Token) saying who the user is | "Sign in with Google" |
| **LDAP** (Lightweight Directory Access Protocol) | Queries a directory of users and groups (TCP 389; LDAPS 636) | Active Directory lookups |
| **Kerberos** | Ticket-based authentication inside a Windows domain | Domain logons, SSO on the LAN |

Exam trap: **OAuth is authorization, not authentication.** If the scenario is "users log in with their
corporate identity to a SaaS app", the answer is SAML or OIDC. If it's "an app needs delegated access to an API
without the user's password", it's OAuth.

### Interoperability and attestation
**Interoperability** means the IdP and every app speak the same standard (SAML or OIDC), which is why open
standards win. **Attestation** proves something about the authenticator itself, for example that a security
key is a genuine certified model, so an organization can require approved hardware.

## Example: a credit union moves to SSO
A 60-person credit union uses ten SaaS apps, each with its own password.
1. It chooses an IdP and connects the apps with **SAML** (older apps) and **OIDC** (newer ones).
2. Staff get **FIDO2 security keys** as the main factor, with an authenticator app as backup. SMS is removed
   because of SIM-swap risk.
3. Password policy: 15-character minimum, blocklist check, no forced 90-day change.
4. A mobile banking integration needs to read transaction data from a partner API: that's **OAuth** with a
   read-only scope, not a shared password.
5. Auditors from a partner bank get access through **federation**: they log in with their own bank's IdP.
6. When a teller leaves, disabling one IdP account removes access to all ten apps at once.

## Practice
1. Password plus a security-question answer: is that MFA?
2. A user gets 40 push prompts at 2 a.m. and finally taps Approve. Name the attack and one fix.
3. A biometric system's FAR is set very low. What happens to the FRR, and which value is used to compare systems?
4. Which protocol issues an ID token (a JWT) that tells the app who signed in?
5. An app needs permission to post to a user's social account without ever seeing the password. Which protocol?
6. Under NIST SP 800-63B-4, what is the minimum length for a password used as the only factor, and should it expire every 90 days?

*Answers:* 1. No: both are something you know. · 2. MFA fatigue (push bombing); number matching, or phishing-resistant FIDO2 keys. · 3. FRR rises (more legitimate users rejected); compare with the CER (crossover error rate). · 4. OpenID Connect. · 5. OAuth 2.0. · 6. 15 characters; no, change only on evidence of compromise.

## Apply it
Upgrade your own accounts (all yours, all free):
1. In your Google account, open Security and list your sign-in methods. Add a passkey, and if you use SMS as
   a second factor, switch the default to an authenticator app or passkey.
2. In your password manager, run its breach or reuse report and fix the top three reused passwords.
3. Decode an ID token's structure without a real secret: in a Python shell, base64-decode the middle part of
   the sample JWT in the OpenID Connect Core spec and read the claims (`iss`, `sub`, `aud`, `exp`).
4. Optional lab: in a home-lab VM, install an open-source IdP such as Keycloak and set up OIDC login to a test
   app. Notice that disabling one user at the IdP locks them out of the app.

## Bridges
FinTech security depends on these: strong customer authentication for online banking, OAuth scopes for open
banking APIs and phishing-resistant MFA for staff. In Kindling, the app listens only on 127.0.0.1, so it skips
login entirely: limiting who can reach a service is also an access decision (sec.attack_surface).

## Summary
- NIST SP 800-63B-4: length (15+ alone), blocklists, password managers; no composition rules or scheduled expiry.
- MFA needs different factor types; FIDO2/passkeys are phishing-resistant, OTP and SMS are not; number matching stops push fatigue.
- Biometrics: FAR, FRR and the CER (lower is better).
- SSO = one IdP login for many apps; federation = trust across organizations.
- SAML (XML assertions) and OIDC (ID token) authenticate; OAuth 2.0 authorizes with scoped tokens; LDAP queries directories; Kerberos uses tickets.
