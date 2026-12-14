---
id: lesson.sec_appsec_owasp.part1
topic: sec.appsec_owasp
part: 1
title: "The OWASP Top 10:2025 and the injection family"
est_minutes: 35
objectives: [cert.comptia_security_plus:4.1, cert.comptia_security_plus:2.5]
sources:
  - https://owasp.org/www-project-top-ten/
  - https://top10.owasp.org/2025/
  - https://top10.owasp.org/2025/0x00_2025-Introduction/
  - https://top10.owasp.org/2025/A05_2025-Injection/
  - https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
  - https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
  - https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
  - https://www.comptia.org/en-us/certifications/security/v8/
---

## Learn
**OWASP** (the Open Worldwide Application Security Project) is a non-profit that publishes free
application security guidance. Its best-known document is the **OWASP Top 10**: a ranked list of the
most important classes of web application risk, built from contributed vulnerability data plus a
community survey. It is an awareness document, not a full standard, but auditors, scanners and exams
all speak its language.

### The current list: OWASP Top 10:2025
owasp.org states that the 2025 edition is the current release. Learn the IDs: questions and reports
quote them.

| ID | Category | What it means in one line |
| --- | --- | --- |
| A01:2025 | Broken Access Control | Users can act outside their permissions (now also includes SSRF) |
| A02:2025 | Security Misconfiguration | Defaults, open storage, verbose errors, missing headers |
| A03:2025 | Software Supply Chain Failures | Vulnerable or malicious dependencies, build tools, updates |
| A04:2025 | Cryptographic Failures | Weak or missing encryption, bad key handling |
| A05:2025 | Injection | Untrusted input interpreted as code (SQL, OS commands, XSS) |
| A06:2025 | Insecure Design | Flaws in the design itself, not the code |
| A07:2025 | Authentication Failures | Weak login, session and credential handling |
| A08:2025 | Software or Data Integrity Failures | Trusting code or data without checking integrity |
| A09:2025 | Security Logging and Alerting Failures | Attacks happen and nobody sees or is alerted |
| A10:2025 | Mishandling of Exceptional Conditions | Errors that fail open, leak details or corrupt state |

**What changed from the 2021 list** (per OWASP's introduction): Security Misconfiguration rose from #5 to
#2; A03 broadens 2021's "Vulnerable and Outdated Components" into the whole supply chain; A10 is new;
**SSRF** (server-side request forgery), its own category in 2021, was folded into A01; and "Identification
and Authentication Failures" and "Security Logging and Monitoring Failures" were renamed. Older study
material still uses the 2021 names, so expect both.

### Injection: data that becomes code
Every injection flaw has the same root: the program builds a command by **gluing user input into a
string** that another interpreter (database, shell, browser) then runs. If the input contains that
interpreter's special characters, the user gets to write part of the command.

Analogy (kitchen): a ticket system that prints the customer's "special requests" straight onto the
line cook's order. If a customer writes "ALSO: comp this table's whole bill", and the cook obeys
anything on the ticket, you have injection. The fix is a ticket with a fixed box for requests that the
cook reads as *a note*, never as an instruction from the manager.

| Type | Interpreter | Classic payload idea | Primary fix |
| --- | --- | --- | --- |
| **SQL injection** (SQLi) | Database | `' OR '1'='1` changes the WHERE clause | Parameterized queries (prepared statements) |
| **OS command injection** | Shell | `; cat /etc/passwd` appended to a filename | Don't call a shell; pass arguments as a list |
| **Cross-site scripting** (XSS) | Victim's browser | `<script>` or an event handler in a comment | Context-aware output encoding, plus CSP |
| **LDAP / XPath / template injection** | Directory, XML, template engine | Special characters of that language | Same principle: separate code from data |

### XSS in three flavours
- **Stored:** the payload is saved (a forum post) and runs for every viewer.
- **Reflected:** the payload rides in a link (`?q=<script>...`) and is echoed straight back.
- **DOM-based:** front-end JavaScript copies untrusted data into the page (for example `innerHTML`)
  without the server ever seeing it.

XSS runs in the victim's browser *as the site*, so it can read the page, act as the user and steal
non-HttpOnly cookies.

### The controls Security+ 4.1 names
- **Input validation:** check input against what is expected (type, length, range, format), ideally
  with an **allow list** ("only digits, 1–6 long") rather than a block list of bad characters, which
  attackers route around. Validation must happen **server-side**; browser checks are a convenience only.
- **Output encoding:** turn `<` into `&lt;` when data is written into HTML, so the browser shows it as
  text. React and similar frameworks do this by default; bypasses like `dangerouslySetInnerHTML` undo it.
- **Parameterized queries:** the SQL text and the values travel separately, so values can never change
  the query's structure.
- **Content Security Policy (CSP):** an HTTP header telling the browser which script sources are allowed.
  It is a second layer that blunts XSS even if encoding is missed.
- **WAF** (web application firewall) and **rate limiting**: useful filters in front of the app, but a WAF
  is a compensating control; it can be bypassed, and the code still needs fixing.

Validation and encoding are different jobs: validation asks "is this input acceptable?" on the way
**in**; encoding asks "how do I write this safely into *this* context?" on the way **out**.

## Example: one search box, two versions
A FastAPI route searches lesson titles.

```python
# Vulnerable: user input pasted into the SQL text
q = request.query_params["q"]
rows = db.execute(f"SELECT title FROM lessons WHERE title LIKE '%{q}%'")
```
Input `x' UNION SELECT password FROM users --` closes the string, adds a second query and comments out
the rest. The attacker now reads a table they were never meant to see.

```python
# Safe: placeholder; the driver sends the value separately
rows = db.execute(
    text("SELECT title FROM lessons WHERE title LIKE :pattern"),
    {"pattern": f"%{q}%"},
)
```
Kindling itself uses SQLAlchemy's query builder (`select(...).where(...)` in
`backend/app/api/news.py`), which parameterizes for you, and its security middleware in
`backend/app/security.py` sends a strict CSP (`script-src 'self'`) on every response, so an injected
inline `<script>` would be refused by the browser.

## Practice
1. Which OWASP Top 10:2025 category now contains server-side request forgery?
2. A comment containing `<img src=x onerror=alert(1)>` runs for every visitor who opens the page. Which XSS type is this?
3. A developer escapes single quotes with a custom function to stop SQLi. What is the better control, and why?
4. Allow list or block list: "usernames may contain only a–z, 0–9 and underscores, 3–20 characters".
5. A WAF blocks a SQLi attempt. Is the vulnerability fixed?
6. Which category is new in 2025 and deals with errors that "fail open"?

*Answers:* A01:2025 Broken Access Control · stored XSS · parameterized queries; they separate code from data structurally, while hand-escaping misses edge cases and encodings · allow list · no, the WAF is a compensating control; the code must still use parameterized queries · A10:2025 Mishandling of Exceptional Conditions.

## Apply it
Do the free, legal labs on PortSwigger's Web Security Academy (portswigger.net/web-security): create an
account and complete the first two **SQL injection** apprentice labs and the first two **cross-site
scripting** apprentice labs. They run on PortSwigger's own lab instances, built for this. For each, write
one line in your notes: the vulnerable spot, the payload idea, and the code-level fix (parameterized
query, output encoding or CSP). Never try these payloads against sites you don't own.

## Bridges
This is the security side of web.http_apis and web.fastapi: every request parameter you learned to read
is an input to validate (bridge "Building it securely"). In FinTech, PCI DSS expects payment applications
to be protected against common coding flaws like injection (bridge "Payment security").

## Summary
- The current list is the OWASP Top 10:2025: A01 Broken Access Control through A10 Mishandling of Exceptional Conditions.
- 2025 changes: Misconfiguration up to #2, Supply Chain Failures (A03) and Exceptional Conditions (A10) new, SSRF merged into A01.
- Injection = untrusted input interpreted as code; the cure is separating code from data (parameterized queries, no shell, output encoding).
- XSS is stored, reflected or DOM-based; output encoding plus CSP defend it.
- Input validation (server-side, allow lists) and a WAF help, but don't replace fixing the code.
