---
id: lesson.sec_vuln_mgmt.part4
topic: sec.vuln_mgmt
part: 4
title: "Controls, risk, application security, supply chain and reporting"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:2.4, cert.comptia_security_plus:4.3]
sources:
  - https://www.comptia.org/en/certifications/security/v8/
  - https://www.comptia.org/en-us/certifications/cybersecurity-analyst/v4/
  - https://owaspsamm.org/model/
  - https://www.cisa.gov/sbom
  - https://spdx.dev/about/overview/
  - https://cyclonedx.org/
  - https://www.rfc-editor.org/rfc/rfc9116
  - https://github.com/aquasecurity/trivy
---

## Learn
The last part zooms out from single findings to the program around them: which kinds of controls you can
use, how much risk the business is willing to carry, how software gets tested before it ships, how you
manage the code you didn't write, and how findings get reported, inside and outside the company.

Kitchen analogy: a restaurant can't eliminate every hazard. It decides how much risk it tolerates (no raw
oysters on the menu, maybe), buys insurance, trains staff, checks suppliers' paperwork, and has a way for a
customer to report a problem. That's a vulnerability management program.

### Control types and functions (CySA+ 2.4)
CySA+ sorts controls two ways. **Type** = what the control is made of:

| Type | Examples |
| --- | --- |
| **Administrative** (managerial) | Policies, patch SLOs, training, background checks, the exception process |
| **Technical** (logical) | Firewalls, EDR, MFA, encryption, scanners, WAF rules |
| **Physical** | Locks, badge readers, cameras, guards, cages |

**Function** = what the control does, relative to an incident:

| Function | Purpose | Examples |
| --- | --- | --- |
| **Preventative** | Stop it happening | Patching, MFA, firewall rule, least privilege |
| **Detective** | Notice it happening | SIEM alerts, IDS, vulnerability scans, log review |
| **Responsive** | Act while it happens, to contain it | EDR isolating a host, incident response playbook, blocking an IP |
| **Corrective** | Restore and fix afterward | Restore from backup, reimage, apply the missing patch, fix the code |

Every control has both a type and a function: a scanner is technical and detective; a patch policy is
administrative and preventative. Watch the wording: Security+ SY0-801 calls the first table **categories**
(technical, managerial, physical, plus operational) and uses **types** for the second (preventive, deterring,
detective, corrective, compensating, directive). CySA+ says "types" and "functions" as above.

### Risk concepts and strategies
- **Inherent risk**: the risk before any controls (a public web app with a known critical flaw).
- **Residual risk**: what's left after controls (same app, patched, behind a WAF). It's never zero.
- **Risk appetite**: how much risk leadership is willing to accept in pursuit of its goals. A bank's appetite
  for risk on payment systems is very low; a marketing microsite's may be higher. Residual risk must fall
  within appetite, or more treatment is needed.

| Strategy | Meaning | Vulnerability example |
| --- | --- | --- |
| **Mitigate** (reduce) | Add or improve controls | Patch, segment, add a WAF rule |
| **Transfer** (share) | Move the financial impact to someone else | Cyber insurance; a contract making a hosting provider responsible |
| **Avoid** | Stop the risky activity | Retire the legacy app; turn off the vulnerable feature entirely |
| **Accept** | Knowingly carry it | A documented exception, signed by the risk owner, with a review date |

Transfer moves the money, not the responsibility: a breach is still your breach.

### Policies, governance and SLOs
A **vulnerability management policy** says what gets scanned, how often, who owns fixes and how exceptions
work. **Governance** is the oversight: who approves exceptions, who reviews metrics, who can override a
deadline. **SLOs** (service-level objectives) are the internal targets for remediation time by severity,
for example "critical on internet-facing systems within N days, high within M days". The numbers are the
organization's choice (driven by regulation, contracts and risk appetite). Measuring against them gives the
key metrics: mean time to remediate and the percentage fixed within SLO. A broken SLO without an approved
exception is a governance failure, not just a late ticket.

### Application security (CySA+ 2.4)
| | **SAST** (static application security testing) | **DAST** (dynamic application security testing) |
| --- | --- | --- |
| Looks at | Source code or binaries, without running them | The running application, from outside, like an attacker |
| When | Early: in the IDE and on every commit (white-box) | Later: test or staging environment (black-box) |
| Finds | Injection-prone code, hard-coded secrets, unsafe functions, with the exact line | Real behavior: XSS, injection, auth and session flaws, server misconfiguration |
| Misses | Runtime and configuration issues; more false positives | Code it never reaches; can't point to the line of code |

ZAP and Burp (part 2) are DAST tools. Use both: SAST early, DAST before release.

**SAMM** (Software Assurance Maturity Model, from OWASP) measures how mature an organization's whole
secure-development program is, not one app. Version 2 has five **business functions**, each with three
security practices: **Governance**, **Design**, **Implementation**, **Verification** and **Operations**. You
score each practice, then plan which ones to improve.

### Third-party risk: supply chain, SCA and SBOM
Most of any modern app's code is open-source libraries. **Supply chain** risk covers everything you didn't
write: libraries, container base images, vendor software and services, and the build pipeline itself (a
compromised update server can push malware to every customer).

- **SCA** (software composition analysis) inventories an app's third-party components, including the
  dependencies of dependencies, and flags known CVEs and license problems. Kindling's `make audit` (pip-audit
  and npm audit) and Trivy are SCA.
- **SBOM** (software bill of materials): a machine-readable "ingredients list" of every component and
  version in a piece of software. When the next Log4Shell drops, an SBOM answers "are we affected, and
  where?" in minutes. Two main formats: **SPDX** (Linux Foundation; ISO/IEC 5962:2021) and **CycloneDX**
  (OWASP; Ecma standard ECMA-424).
- **VEX** (Vulnerability Exploitability eXchange): a vendor's statement on whether a product is actually
  affected by a CVE in one of its components, which cuts SBOM-driven false positives.

### Reporting (Security+ 4.3)
- **Internal reporting**: tickets to system owners, dashboards for the security team, trend metrics and risk
  summaries for leadership (more in sec.reporting_communication).
- **External reporting**: how outsiders report flaws in *your* systems.
  - A **responsible disclosure policy** (also called coordinated disclosure or a vulnerability disclosure
    policy) tells researchers how to report, what testing is allowed, that good-faith reports won't be
    pursued legally, and roughly how long you'll take to fix before they publish. Researchers are asked to
    report privately first and publish only after a fix or an agreed deadline.
  - A **bug bounty program** adds payment for valid findings, with a defined scope and rules of engagement.
  - **security.txt** (RFC 9116) publishes the contact: a plain-text file at
    `/.well-known/security.txt`; the `Contact` and `Expires` fields are required.

## Example: a FinTech start-up's program on one page
- **Policy**: all production assets scanned weekly (credentialed); SLOs set by severity and exposure;
  exceptions approved by the CISO for at most 90 days.
- **Controls**: patching (technical, preventative), weekly scans (technical, detective), EDR isolation
  (technical, responsive), restore runbooks (administrative, corrective), locked server cage (physical).
- **Risk**: payment API inherent risk is high; after WAF, MFA and patching, the residual risk sits within the
  board's low appetite. A legacy reporting server is **avoided** (retired); the remaining breach cost is
  partly **transferred** with cyber insurance; one unpatched appliance is **accepted** with an exception.
- **AppSec**: SAST on every pull request, DAST (ZAP) against staging before each release, a yearly SAMM
  self-assessment; the Verification function scores lowest, so that's next year's goal.
- **Supply chain**: SCA in the build pipeline; an SBOM (CycloneDX) shipped with each release; vendor VEX
  statements used to close non-affected findings.
- **Reporting**: monthly SLO metrics to leadership; a responsible disclosure policy and `security.txt` on
  the website; a private bug bounty for the mobile app.

## Practice
1. Classify by type and function: an EDR agent that automatically isolates a compromised laptop.
2. The company buys cyber insurance to cover breach costs. Which risk strategy?
3. Which testing approach finds a SQL injection by reading the code and reports the exact line?
4. A new critical CVE is announced in a popular library. Which artifact answers "which of our products
   include it?" fastest?
5. What's the difference between inherent and residual risk?
6. A researcher finds a flaw in your website and wants to report it. What two things should they be able to
   find on your site?

*Answers:* technical, responsive · transfer · SAST · an SBOM (with SCA to keep it current) · inherent is
before controls, residual is what remains after them · a responsible (coordinated) disclosure policy, and a
contact, ideally in `/.well-known/security.txt` (or a bug bounty program page)

## Apply it
Treat Kindling as a product you ship:
1. Generate its SBOM: `nix shell nixpkgs#trivy -c trivy fs --format cyclonedx --output ~/kindling-sbom.json ~/Projects/kindling`
   (written outside the repo so it isn't committed). Open it and find one Python and one JavaScript
   component with its version.
2. Read the "Accepted risks" table in `docs/SECURITY.md`. Each row is a risk acceptance. Check that each has
   a reason and a revisit point, the same fields a real exception needs.
3. Write a five-line vulnerability policy for your home lab: scan frequency, a remediation SLO for critical
   and high findings, who approves exceptions (you), the maximum exception length, and how you verify fixes.
4. Look at `https://<a large company of your choice>/.well-known/security.txt` and note the `Contact`,
   `Expires` and any `Policy` link.

## Bridges
Risk appetite, acceptance and transfer are the same ideas as in sec.governance_risk and in banking
(fin.compliance), where regulators expect a written appetite statement. SAST, DAST and SCA plug straight into
web.testing and web.deployment: security checks are just more tests in the pipeline.

## Summary
- Control types: administrative, technical, physical. Functions: preventative, detective, responsive, corrective.
- Inherent risk minus controls = residual risk, which must sit within risk appetite; strategies are mitigate, transfer, avoid, accept.
- Policies and governance set scan scope and exception rules; remediation SLOs turn severity into deadlines.
- SAST reads code, DAST tests the running app, SAMM measures program maturity (Governance, Design, Implementation, Verification, Operations).
- SCA and SBOMs (SPDX, CycloneDX) manage supply chain risk; report externally through responsible disclosure, bug bounties and security.txt.
