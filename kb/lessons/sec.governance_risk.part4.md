---
id: lesson.sec_governance_risk.part4
topic: sec.governance_risk
part: 4
title: "Audits, assessments and security awareness programs"
est_minutes: 40
objectives: [cert.comptia_security_plus:5.5, cert.comptia_security_plus:5.6]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://www.sec.gov/rule-release/33-8212
  - https://attack.mitre.org/
  - https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html
  - https://apps.dtic.mil/sti/pdfs/ADA586960.pdf
  - https://csrc.nist.gov/pubs/sp/800/115/final
  - https://www.iso.org/standard/27001
  - https://www.law.cornell.edu/cfr/text/16/314.4
  - https://csrc.nist.gov/pubs/sp/800/50/r1/final
---

## Learn
An audit asks "can you prove it?" A policy that says "access is reviewed quarterly" is worth nothing to an
auditor without the signed reviews. You know this from bank audits: the auditor doesn't trust the teller's
word that the drawer balanced; they count a sample of drawers.

### Data gathering (objective 5.5)
- **Sampling:** testing a subset of a large population. Of 2,000 user accounts, the auditor picks 40 at
  random and checks each has an approved access request. If the sample is clean, the control is likely working.
- **Questionnaires/surveys:** structured questions sent to control owners or vendors; cheap, broad,
  self-reported.
- **Interviews:** talking to the people who run a control, to see whether practice matches the paperwork.
- **Assertion:** a formal claim by management that its controls are effective, which the auditor then
  tests. SOX section 404 works this way: management states its assessment of internal control over
  financial reporting, and for many public companies the external auditor attests to it. A SOC 2 report
  also starts from management's assertion.
- **Reference sources:** models that give assessors a shared language for attacks:
  - **MITRE ATT&CK:** a knowledge base of real adversary **tactics** (the goal, like credential access) and
    **techniques** (how, like OS credential dumping). Assessors map controls to techniques to find gaps.
  - **Cyber Kill Chain** (Lockheed Martin): seven stages: reconnaissance, weaponization, delivery,
    exploitation, installation, command and control (C2), actions on objectives. Break any link, stop the attack.
  - **Diamond Model of Intrusion Analysis** (Caltagirone, Pendergast and Betz, 2013): every intrusion event
    links four points: **adversary, capability, infrastructure, victim**.

### Scoping
- **Audit charter:** the document (approved by the board or audit committee) that gives internal audit its
  purpose, authority, independence and access to records. It's why an auditor can demand logs from IT.
- **Frequency:** how often each area is audited, based on risk and regulation (yearly for high-risk areas;
  some rules fix it, like the GLBA Safeguards Rule's annual penetration test and vulnerability assessments at
  least every six months).

### Engagement types
| Type | Who and why |
| --- | --- |
| **Gap analysis** | Compare where you are against a target framework ("we meet 70% of ISO/IEC 27001's requirements"); produces a remediation roadmap |
| **Internal: compliance** | The company's own compliance team checks adherence to laws and policies |
| **Internal: audit committee** | The board committee that oversees internal audit and the external auditors; internal audit reports to it for independence |
| **Internal: self-assessments** | Control owners test and rate their own controls (cheap, but least independent) |
| **External: examinations** | Formal reviews, such as a bank regulator's exam or a CPA's examination engagement |
| **External: assessments** | An outside party evaluates against a standard (for example a PCI DSS assessment) |
| **External: regulatory** | A regulator inspects you under its legal authority |
| **External: independent third-party audits** | An outside auditor with no stake gives an opinion: SOX 404 attestation, SOC 2, ISO/IEC 27001 certification |
| **Benchmarking** | Comparing your controls or metrics with peers or a published benchmark |

### Penetration testing
| Term | Meaning |
| --- | --- |
| **Known environment** (white box) | Testers get full details: diagrams, source code, credentials |
| **Partially known** (gray box) | Some details, e.g. a normal user account |
| **Unknown environment** (black box) | No details: simulates an outside attacker |
| **Physical** | Tailgating, badge cloning, lock picking, planting devices, under written authorization |
| **Offensive** (red team) | Attacks like an adversary |
| **Defensive** (blue team) | Detects and responds |
| **Integrated** (purple team) | Red and blue work together, sharing results in real time so detections improve |
| **Passive reconnaissance** | Gathering information without touching the target: public records, DNS lookups through third parties, job posts, social media |
| **Active reconnaissance** | Interacting with the target: port scans, banner grabbing, vulnerability scans. Requires authorization |

NIST SP 800-115 is the classic guide to planning, running and reporting technical security tests.

### Frameworks and standards; functional and behavioral testing
- **Industry-based standards:** written for one sector, like **PCI DSS** for payment cards.
- **International standards:** **ISO/IEC 27001:2022** (an ISMS anyone can certify against).
- **Region-specific standards:** tied to one country or region, such as NIST publications for US federal
  systems, or a national regulator's rules.
- **Functional testing:** does the control *work as designed*? Log in to the admin portal with only a
  password and confirm MFA blocks you; restore a backup and check it opens.
- **Behavioral testing:** do *people and processes* behave as required? A phishing simulation, a fake
  "CEO" call asking for a wire, a tailgating test at the door.

### Security awareness (objective 5.6)
NIST's **SP 800-50 Rev. 1** (*Building a Cybersecurity and Privacy Learning Program*, September 2024) treats
awareness and training as a managed life cycle, with metrics. The GLBA Safeguards Rule also requires security
awareness training for staff.

**Types of training:**
- **Initial/onboarding:** before or at first access; includes signing the AUP.
- **Ongoing:** regular refreshers (yearly modules, monthly tips, phishing simulations).
- **Targeted:** for high-risk roles: finance staff on wire fraud, developers on secure coding, executives on
  whaling.
- **Corrective:** after a mistake (clicked a simulated phish), short and immediate, not punitive.

**Delivery mechanisms:** an **LMS (learning management system)** assigns courses and tracks completion;
**self-service portals** hold policies, guides and a "report a phish" button; **one-to-one** coaching (for
corrective training or executives); **one-to-many** sessions (all-hands briefings, webinars).

**Reporting and monitoring of effectiveness:**
- **Metrics:** phishing click rate, **report rate** (the better measure: people who report), time to report,
  training completion, repeat clickers.
- **Managerial reports:** results by department for managers and the board.
- **Personnel behavior risk scoring:** each person gets a risk score from behavior (failed simulations,
  policy violations, risky access), so targeted training goes where it matters.

**Common training topics:** social engineering (phishing, vishing, smishing, pretexting); emerging security
topics (AI voice and video deepfakes, QR-code phishing); password and credential management (password
manager, MFA, never share codes); remote work/teleworking/hybrid (home Wi-Fi, screen privacy in public,
VPN); BYOD; **BEC (business email compromise)**: a fake or hijacked executive or vendor email asking for a
wire or a change of bank details; removable media and cables (found USB drives, malicious charging cables);
situational awareness (tailgaters, shoulder surfers, unusual requests); operational security, or OPSEC (not
posting badge photos, travel plans or internal system names).

## Example
Keystone Pay prepares for its first SOC 2 Type 2 audit and fixes its awareness program.
1. **Gap analysis** against the trust services criteria shows no formal access reviews. Fixed, and evidence
   collected for six months.
2. The auditor reads management's **assertion**, then **samples** 25 of 300 new hires and checks each signed
   the AUP and finished onboarding training. Two hadn't: a finding.
3. A **partially known environment** pen test (testers get a merchant account) finds an API flaw. The
   red team then works with the SOC in a **purple team** session to write a detection for it, mapped to a
   MITRE ATT&CK technique.
4. **Behavioral test:** a phishing simulation imitates a "vendor bank-details change". Finance clicks at 18%
   and reports at 12%. **Targeted** BEC training goes to finance through the **LMS**, with **one-to-one**
   **corrective** coaching for repeat clickers. Three months later, the **managerial report** shows clicks at
   6% and reports at 41%.

## Practice
1. An auditor checks 30 of 1,200 firewall change tickets for approvals. Which data-gathering method?
2. Testers receive network diagrams and admin credentials before the test. Which environment type?
3. Checking a company's job postings and DNS records through public sites is which kind of reconnaissance?
4. A CFO receives an email "from the CEO" asking for an urgent wire to a new account. Which training topic
   covers this?
5. Which metric better shows awareness success: click rate going down, or report rate going up? Why?
6. A company compares its current controls against ISO/IEC 27001 to plan a certification. Which engagement?

*Answers:* 1. Sampling · 2. Known environment (white box) · 3. Passive reconnaissance · 4. BEC (business
email compromise), plus social engineering · 5. Report rate going up: it shows people actively detect and
escalate, which also gives the SOC early warning; a lower click rate alone can reflect easier simulations · 6. Gap analysis

## Apply it
Run a mini audit of your own NixOS machine, like an auditor would:
1. **Scope and charter:** write two lines: what you're auditing (your laptop) against what (your standard
   from part 1).
2. **Functional tests:** prove three controls work, not just exist: `lsblk -f` shows `crypto_LUKS`;
   `systemctl is-active sshd` (if it's inactive, SSH isn't exposed); log in to Gmail from a private
   window and confirm MFA is requested.
3. **Sampling:** pick 5 entries at random from `nix profile list` or `environment.systemPackages` in your
   config and ask "do I still need this?" (least functionality).
4. **Gap list:** record each failed check with a fix and a date: that's your remediation roadmap.
5. **Awareness:** write a three-question "phish test" for a family member, built around a fake bank text, and
   discuss the answers with them. Don't send real simulated phishing to anyone who hasn't agreed to it.

## Bridges
MITRE ATT&CK, the Kill Chain and the Diamond Model come back in force in **security operations**
(sec.security_operations) and CySA+. BEC is where awareness training meets **fraud risk** (fin.fraud_risk):
banks see it as unauthorized wire and ACH fraud, and **incident response** (sec.incident_response) handles
it when training fails.

## Summary
- Auditors gather evidence by sampling, questionnaires, interviews and testing management's assertions;
  ATT&CK, the Kill Chain and the Diamond Model are shared reference models.
- The audit charter gives authority; frequency follows risk and regulation. Engagements range from gap
  analysis and self-assessments to regulatory exams and independent third-party audits.
- Pen tests: known, partially known, unknown; red (offensive), blue (defensive), purple (integrated);
  passive vs active recon.
- Functional testing checks that controls work; behavioral testing checks that people follow them.
- Awareness: onboarding, ongoing, targeted, corrective training, delivered by LMS, portals, one-to-one and
  one-to-many, measured by metrics, managerial reports and behavior risk scores.
