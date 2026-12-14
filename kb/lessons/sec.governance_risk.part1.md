---
id: lesson.sec_governance_risk.part1
topic: sec.governance_risk
part: 1
title: "GRC artifacts: policies, standards, procedures, guidelines and plans"
est_minutes: 35
objectives: [cert.comptia_security_plus:5.1]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://www.law.cornell.edu/cfr/text/16/314.4
  - https://www.rfc-editor.org/rfc/rfc9116
  - https://www.rfc-editor.org/rfc/rfc8446
  - https://www.cisecurity.org/cis-benchmarks
  - https://www.nist.gov/news-events/news/2024/02/nist-releases-version-20-landmark-cybersecurity-framework
  - https://www.iso.org/standard/27001
---

## Learn
**GRC** stands for **governance, risk and compliance**. Governance is how leadership decides and writes down
what "secure" means for the organization. Risk management (part 2) decides which dangers to spend money on.
Compliance (part 3) proves the organization follows both its own rules and outside ones. The written
documents that carry all of this are **GRC artifacts**, and Security+ objective 5.1 is about telling them apart.

You already know this structure from banking. A bank's board approves a **credit policy** ("we lend only to
borrowers who can repay"). Underwriting **standards** turn that into hard numbers (maximum debt-to-income, minimum
credit score). The loan-processing **procedure** tells a processor which screens to open, in which order.
**Guidelines** are the senior underwriter's tips ("for self-employed applicants, ask for two years of
returns"): good advice, not a rule. And the bank keeps **plans** for when things go wrong: a branch flood, a
core-system outage. Security documents follow the same ladder.

### The hierarchy

| Artifact | Answers | Mandatory? | Changes | Example |
| --- | --- | --- | --- | --- |
| **Policy** | What and why, at a high level | Yes, approved by senior leadership | Rarely (reviewed yearly) | "All customer data is encrypted at rest and in transit." |
| **Standard** | Which specific tech, value or setting | Yes | When technology changes | "AES-256 at rest; TLS 1.2 or later in transit." |
| **Procedure** | How, step by step | Yes, for that task | Often | "To rotate a database key: 1. ... 2. ..." |
| **Guideline** | Recommended practice | No, advisory | Often | "Prefer passphrases of four or more words." |
| **Plan** | What we do when a disruption happens | Yes, and it is tested | After tests and incidents | Business continuity, disaster recovery |

A good exam trick: if the document is **mandatory and specific** (a number, a product, a setting), it's a
standard. If it's **mandatory and general**, it's a policy. If it's **steps**, it's a procedure. If it says
**"should" or "recommended"**, it's a guideline.

### Guidelines (advisory)
- **Benchmarks:** published secure-configuration recommendations, such as the CIS Benchmarks from the Center
  for Internet Security, which give hardening settings for operating systems, cloud platforms and apps.
- **Advisories:** notices about a current threat or vulnerability with suggested actions (a vendor security
  advisory, or a government alert).
- **Implementation guides:** a vendor's or framework's advice on deploying something securely.
- **Reference architecture:** a recommended design you adapt, for example a vendor's diagram of a
  segmented payment environment.

A benchmark becomes mandatory only when a standard adopts it: "All Linux servers meet the CIS Level 1 benchmark,
with documented exceptions" turns advice into a rule.

### Standards (mandatory specifics)
- **Baselines:** the minimum approved configuration for a type of system (the "golden image").
- **Passwords:** length, complexity, reuse, MFA requirements, how passwords are stored (hashed and salted).
- **Physical security:** badge readers, visitor logs, camera retention, who can enter the server room.
- **RFC (request for comments):** the IETF's documents that define internet protocols. A standard can require
  an RFC-defined protocol ("TLS 1.3 per RFC 8446") so everyone builds to the same spec.
- **Encryption:** approved algorithms, key lengths and key-management rules.

### Procedures (how)
- **SOP (standard operating procedure):** a routine task written step by step so anyone trained can do it the
  same way, like a bank's cash-drawer balancing routine.
- **Runbook:** a procedure for an operational or incident situation, often partly automated ("if the payment
  API alert fires: check X, restart Y, page Z"). A **playbook** is the higher-level incident response version;
  a runbook is the hands-on-keyboard steps.

### Plans
- **Business continuity plan (BCP):** keeps the *business* running during a disruption: manual processing,
  alternate site, who decides.
- **Disaster recovery plan (DRP):** restores the *IT systems* after a disaster: backups, failover, recovery
  order. The DRP is one part of the broader continuity effort.

### Policies on the exam

| Policy | What it sets |
| --- | --- |
| **Information security** | The top policy: the program's scope, goals, roles and authority |
| **AUP (acceptable use policy)** | What users may and may not do with company systems; users sign it |
| **BYOD (bring your own device)** | Rules for personal devices: enrollment in MDM, separation of work data, remote wipe rights |
| **Clean desk** | No sensitive papers, unlocked screens or written passwords left out |
| **Incident response** | Who declares an incident, the IR team's authority, reporting duties |
| **Data classification and retention** | Labels (public, internal, confidential, restricted) and how long each kind is kept |
| **Access control** | Least privilege, approvals, access reviews, removal on termination |
| **Data disposal** | How media and records are destroyed when retention ends (wipe, shred, degauss, certificate of destruction) |
| **Vulnerability disclosure** | How outsiders report a bug, what testing is allowed, the promise not to pursue good-faith reporters |
| **Privacy** | How personal data is collected, used, shared and kept |

For vulnerability disclosure there is even a file format: **RFC 9116** defines `security.txt`, served at
`/.well-known/security.txt`, with two required fields, `Contact` and `Expires`, and optional ones like
`Policy` (a link to the disclosure policy).

### Why the artifacts matter: governance and law
Frameworks expect these documents. **NIST CSF 2.0** (released February 2024) added a sixth function,
**Govern**, next to Identify, Protect, Detect, Respond and Recover. **ISO/IEC 27001:2022** is the international
standard for an information security management system (ISMS), and certification audits check its documented
policies and risk process.

In US finance, the law requires some of these documents. The FTC's **Safeguards Rule** under the
**GLBA (Gramm-Leach-Bliley Act)**, which applies to non-bank financial institutions such as lenders and many
FinTechs (16 CFR 314.4), requires a designated **Qualified Individual** to run the program, a **written** risk
assessment, and a **written report to the board at least annually**. Governance isn't paperwork for its own
sake: when a regulator or auditor arrives, the artifacts *are* the evidence.

## Example
**Keystone Pay**, a fictional Pennsylvania payments startup, is writing its security program. Sort its drafts:
1. "Keystone Pay protects cardholder and customer data according to its classification." → **Policy**
   (information security / data classification), approved by the board.
2. "Production servers use the hardened Linux baseline image v3; SSH keys only; root login disabled." →
   **Standard** (a baseline).
3. "New merchant onboarding: 1. verify business registration, 2. create the account in the admin console with
   the Merchant role, 3. ..." → **Procedure** (SOP).
4. "When the fraud-score service is down, switch card authorizations to the fallback rules in steps 1–6." →
   **Runbook**.
5. "Developers should follow the cloud provider's reference architecture for the payment VPC." →
   **Guideline**.
6. "If the primary region fails, customer support switches to the manual dispute process and IT restores the
   ledger database in the second region within 4 hours." → the first half is the **BCP**, the second the
   **DRP**.
7. A security researcher finds a bug in the merchant API. Keystone Pay's `security.txt` points to its
   **vulnerability disclosure policy**, which promises not to take legal action against good-faith testing
   inside the published scope.

Because Keystone Pay lends to consumers, the GLBA Safeguards Rule applies: the CISO is named the Qualified
Individual and writes the yearly board report.

## Practice
1. "Passwords must be at least 15 characters and stored using a salted, slow hash." Which artifact is this?
2. A document says "Analysts should consider checking the threat-intel feed before closing an alert." Policy,
   standard, procedure or guideline?
3. Which plan restores the core banking database after a ransomware attack, and which plan keeps tellers
   serving customers in the meantime?
4. An employee prints a customer list and leaves it on the copier. Which policy did they break?
5. Your company adopts the CIS Benchmark for Windows 11 as the required configuration for every laptop. Is
   the benchmark now a guideline or a standard?
6. Which two fields must every `security.txt` file contain?

*Answers:* 1. Standard (password standard) · 2. Guideline ("should" = advisory) · 3. DRP restores the
systems; BCP keeps the business running · 4. Clean desk policy (and data handling under data
classification) · 5. It's a standard (a baseline) now, because the organization made it mandatory · 6.
`Contact` and `Expires` (RFC 9116)

## Apply it
Write a four-page "security program" for your own home lab and NixOS machine, one page per rung:
1. **Policy** (5 sentences): what you protect (banking logins, Kindling data, lab VMs) and why.
2. **Standard**: specific settings. For example: root disk encrypted with LUKS (check with `lsblk -f`), SSH
   with keys only, MFA on Gmail and banking, firewall on (`sudo nft list ruleset` shows the rules).
3. **Procedure / runbook**: the exact steps for a system update and a rollback (`sudo nixos-rebuild switch`,
   and `sudo nixos-rebuild switch --rollback` if the new generation breaks).
4. **Plan**: a one-paragraph DRP: if your laptop dies today, what do you restore first, from which backup,
   and how long would it take? Then test one step of it (restore one file from backup).

Keep it in `~/nixos-config` or your notes, and date it: you'll reuse it in part 2 as your asset list.

## Bridges
This is where security meets **financial compliance** (fin.compliance): PCI DSS and the GLBA Safeguards Rule
both expect written policies and tested plans, and examiners read them first. The BCP/DRP plans connect to
**incident response** (sec.incident_response), which supplies the IR policy and runbooks.

## Summary
- Policy = mandatory and general (what/why); standard = mandatory and specific (baselines, passwords,
  encryption, physical, RFCs); procedure = steps (SOPs, runbooks); guideline = advisory (benchmarks,
  advisories, implementation guides, reference architecture).
- Plans: BCP keeps the business going; DRP restores IT systems.
- Know the policy list: infosec, AUP, BYOD, clean desk, IR, data classification and retention, access
  control, data disposal, vulnerability disclosure (security.txt, RFC 9116), privacy.
- Frameworks (NIST CSF 2.0's Govern function, ISO/IEC 27001:2022) and laws (GLBA Safeguards Rule: Qualified
  Individual, written risk assessment, yearly board report) make these artifacts the audit evidence.
