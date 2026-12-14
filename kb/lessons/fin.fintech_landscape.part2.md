---
id: lesson.fin_fintech_landscape.part2
topic: fin.fintech_landscape
part: 2
title: "Banking APIs and open banking: consent, tokens and API security"
est_minutes: 40
sources:
  - https://eur-lex.europa.eu/eli/dir/2015/2366/2025-01-17/eng/pdf
  - https://eur-lex.europa.eu/eli/reg_del/2018/389/oj/eng
  - https://www.consumerfinance.gov/personal-financial-data-rights/
  - https://www.rfc-editor.org/rfc/rfc6749
  - https://api-security.owasp.org/editions/2023/en/0x11-t10
---

## Learn
Part 1 mapped the companies. This part is about the wires between them: **banking APIs**. An **API**
(application programming interface) is a defined way for one program to ask another for data or an
action, like a form one system fills in and another answers. **Open banking** means customers can let
third-party apps reach their bank data, or start payments, through APIs.

### Screen scraping vs APIs
The old way to connect a budgeting app to your bank was **screen scraping**: you gave the app your bank
username and password, and its robot logged in as you and copied the pages.
- The app holds your real credentials, so a breach there is a breach of your bank login.
- The bank can't tell the robot from you, so its fraud controls get confused.
- You can't limit access to "balances only" or revoke it without changing your password.

The API way uses **delegated authorization**, usually **OAuth 2.0** (RFC 6749):
1. The app sends you to *your bank's* login page. You sign in there, with MFA, and never give the app
   your password.
2. The bank shows a **consent screen**: "Budget App wants read access to balances and transactions for
   90 days."
3. The bank gives the app an **access token**: a limited, expiring key that works only for that
   scope. A **refresh token** lets it get new access tokens until you revoke consent.

**Analogy (IT support):** scraping is giving a contractor your domain admin password. OAuth is creating
a scoped service account with read-only rights and an expiry date, which you can disable in one click.

### The rules (high level)
- **EU:** the revised Payment Services Directive, **PSD2** (Directive (EU) 2015/2366), made banks open
  account access to licensed third parties and requires **strong customer authentication** (two of:
  something you know, have or are) for most online payments.
- **US:** Section 1033 of the Dodd-Frank Act gives consumers a right to their financial data. The CFPB
  issued a final Personal Financial Data Rights rule on October 22, 2024, then released an advance notice
  to reconsider it on August 22, 2025 (questions included fees, data security and privacy). Treat the
  US rule as in flux and check the CFPB page for its current status before relying on any details.

### API security: where FinTech breaches happen
The OWASP API Security Top 10 (2023 edition) lists the common flaws. Three matter most here:
| Flaw | What it looks like in a bank API | Control |
| --- | --- | --- |
| **Broken object level authorization (BOLA)** | Change `/accounts/1001` to `/accounts/1002` and see a stranger's account | Check on *every* request that this token's user owns this object |
| **Broken authentication** | Tokens that never expire, weak token checks | Short-lived tokens, MFA at consent, token binding and rotation |
| **Unrestricted resource consumption** | Scripts hammering login or transfer endpoints | Rate limits, quotas, bot detection |

Add **token hygiene** (store tokens encrypted, never log them), **least privilege scopes** and a
**consent dashboard** where customers can see and revoke connected apps.

## Example: a BOLA bug in a transactions API
A neobank's app calls:
```text
GET /api/v1/accounts/58213/transactions
Authorization: Bearer eyJhbGciOi...   (the user's access token)
```
A tester changes `58213` to `58214` and gets another customer's transactions. The server checked that
the token was *valid* (authentication) but not that it *belonged to the owner of account 58214*
(authorization). The fix, in plain logic:
```python
account = load_account(account_id)
if account.owner_id != current_user.id:
    return error(404)   # 404, not 403, so attackers can't tell which IDs exist
```
Kindling itself is single-user and only listens on 127.0.0.1, so it has no per-user object checks to
make; a multi-user FinTech API must make this check on every endpoint that takes an ID.

## Practice
1. Give two reasons screen scraping is riskier than an OAuth-based bank API.
2. In OAuth, what does the consent screen let the customer limit?
3. Which PSD2 requirement asks for two of "know, have, are"?
4. A tester changes an invoice ID in a URL and sees someone else's invoice. Which OWASP API flaw is it?
5. Why should a FinTech never write access tokens into its application logs?
6. What happened to the US Section 1033 rule in August 2025?

*Answers:* the app holds your real password; the bank can't tell the robot from you; no scoped or revocable access (any two) · the scope (what data or actions) and how long access lasts · strong customer authentication · broken object level authorization (BOLA) · anyone who reads the logs could reuse the token to access the account · the CFPB released an advance notice of proposed rulemaking to reconsider it.

## Apply it
Log in to your own bank's website (not the app's shortcut) and look for "Connected apps", "Third-party
access" or "Data sharing". List every app connected, what each can see, and when you connected it.
Revoke anything you no longer use. If your bank has no such page, check a budgeting app instead and note
whether it uses a bank login page (OAuth) or asked for your bank password (scraping).

## Bridges
Security: OAuth scopes and token expiry are identity and access management (sec.iam) applied to money,
and BOLA is the top item in OWASP's API list (sec.appsec_owasp). Financial compliance covers who must
protect this data once it is shared; payment rails explains the money movement that "payment initiation"
APIs trigger.

## Summary
- Open banking lets customers share bank data or start payments through APIs instead of sharing passwords.
- OAuth 2.0 gives apps scoped, expiring tokens after the customer consents at the bank's own login page.
- PSD2 (EU) opened account access and requires strong customer authentication; the US 1033 rule is under reconsideration.
- BOLA, weak authentication and missing rate limits are the classic API flaws; check ownership on every request.
