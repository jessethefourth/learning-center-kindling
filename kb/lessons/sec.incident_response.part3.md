---
id: lesson.sec_incident_response.part3
topic: sec.incident_response
part: 3
title: "Plans, playbooks, containment and closing the incident"
est_minutes: 40
objectives: [cert.comptia_security_plus:4.7, cert.comptia_cysa_plus:3.2, cert.comptia_cysa_plus:3.3]
sources:
  - https://csrc.nist.gov/pubs/sp/800/61/r2/final
  - https://csrc.nist.gov/pubs/sp/800/61/r3/final
  - https://cisa.gov/sites/default/files/2024-08/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf
  - https://gdpr-info.eu/art-33-gdpr/
  - https://www.sec.gov/newsroom/press-releases/2023-139
  - https://ofac.treasury.gov/recent-actions/20210921
---

## Learn
Part 2 ended with an escalated, high-severity incident. This part covers what makes the response work
(the plan, playbooks, roles and training) and the second half of the lifecycle: containment,
negotiation, notification, eradication, recovery and the post-incident work.

Analogy: a restaurant kitchen. The **IR plan** is the restaurant's operations manual. A **playbook** is
one recipe card: "grease fire: smother, kill the gas, evacuate the line, call 911". **Roles** are the
brigade: everyone knows who's on sauté and who calls the order. **Training** is service practice before
opening night.

### Preparation: plan, playbooks, roles, training (CySA+ 3.3)
**Developing plans.** An IR plan is a management-approved document: mission, scope, authority (who can
take a server offline), definitions of "incident" and severity levels, the team structure, the
communication and escalation paths, and how the plan is reviewed. Related plans: business continuity
(BCP) and disaster recovery (DRP) cover keeping the business running and restoring systems.

**Creating playbooks.** A playbook is a step-by-step procedure for *one* incident type: phishing,
ransomware, lost device, compromised account, DDoS (distributed denial of service). Good playbooks
include triggers, decision points ("is PII (personally identifiable information) involved? then notify
legal"), exact containment steps, who to call, and evidence to collect. CISA's federal incident and
vulnerability response playbooks are a public model. **Runbooks** are the most mechanical version,
often automated by a SOAR (security orchestration, automation and response) platform.

**Defining roles.** Typical roles: incident commander/IR lead (decides and coordinates), analysts and
forensic investigators, IT/system owners (do the changes), legal, HR (for insiders), communications/PR
(public relations), executive sponsor, and outside parties (an IR retainer firm, cyber insurer, law
enforcement). A RACI chart (responsible, accountable, consulted, informed) avoids two people running
the same incident.

**Performing training.** From light to heavy:
- **Tabletop exercise:** people talk through a scenario around a table. Cheap, finds gaps in the plan
  and in decision authority.
- **Walkthrough:** each team steps through its procedures.
- **Simulation / functional exercise:** a realistic test with live tools, sometimes a red team against
  the blue team, with a white team refereeing.

### Containment (Security+ 4.7, CySA+ 3.2/3.3)
**Isolating affected targets.** Options, from least to most disruptive:
- **Segmentation:** move the host into a quarantine VLAN (virtual LAN) that can only reach the IR tools.
- **Isolation:** EDR "network contain" or pulling the cable. The host stays powered on for memory capture.
- **Account actions:** disable the account, reset credentials, revoke sessions and tokens.
- **Blocking:** C2 domains and IPs at DNS, proxy and firewall.

Choosing a strategy means weighing: damage and theft potential, need to preserve evidence, service
availability, time and resources, and how long the fix lasts. Sometimes you **watch** an attacker in a
sandbox for intelligence before closing the door, but only with management and legal approval.

### Negotiation (Security+ 4.7)
In ransomware and extortion cases, someone may talk to the attacker: to buy time, verify what was
stolen, or (as a business decision) negotiate payment. This is a specialist and legal job, not the
analyst's. Key points: paying doesn't guarantee decryption or deletion of stolen data, and the US
Treasury's OFAC (Office of Foreign Assets Control) warns that ransom payments can carry **sanctions
risk** if the recipient is a sanctioned party. Involve legal counsel, the insurer and law enforcement
before any decision.

### Notification and external reporting (Security+ 4.7)
Who must be told, and when, comes from law, contracts and the plan, so legal counsel leads. Examples
to know:
- **GDPR** (EU General Data Protection Regulation) Article 33: notify the supervisory authority of a
  personal data breach without undue delay and, where feasible, within **72 hours** of becoming aware.
- **US SEC** (Securities and Exchange Commission): public companies disclose a **material** cybersecurity
  incident on Form 8-K, Item 1.05, generally within **four business days** of determining it is material.
- Others depend on the data and sector: health data (HIPAA), card data (PCI DSS contracts with the
  card brands), US state breach laws, customers, partners, insurers and law enforcement.

### Eradication, recovery and release (CySA+ 3.3)
- **Remediation:** remove malware and persistence, close the entry point (patch, fix the configuration),
  rotate every credential the attacker could have touched. Reimaging from a known-good image is often
  safer than "cleaning".
- **Verification:** prove the fix worked: rescan, confirm the persistence is gone, check no beaconing
  remains in DNS/proxy logs, confirm the vulnerability scan is clean.
- **Release from isolation:** only after verification and with the system owner's sign-off. Watch it
  closely afterward (heightened monitoring) in case the attacker returns.
- **Performing restoration:** restore data from backups taken *before* the compromise (check the timeline
  from Part 2), test integrity, bring services back in priority order.

### Post-incident (Security+ 4.7, CySA+ 3.2/3.3)
- **Root cause analysis (RCA):** why did it happen, not just what happened. Ask "why?" repeatedly
  (the "5 whys"): the macro ran → macros were allowed → no policy blocked internet macros → nobody owned
  Office hardening.
- **Corrective action development:** specific, owned, dated fixes: "block macros from internet files via
  group policy, owner: desktop team, due in 30 days". Track them to completion.
- **Lessons learned meeting:** blameless, soon after the incident, with everyone involved. Update the
  plan, playbooks, detections and training.
- **Evidence retention:** keep evidence and records as long as policy and any legal hold require.

NIST SP 800-61 Rev. 3 frames all of this as continuous improvement across the CSF 2.0 functions:
lessons feed back into Govern, Identify and Protect, not just into the next response.

## Example: closing out the phishing incident
Continuing Part 2's three infected finance workstations:
1. **Contain:** EDR network-contains all three hosts (still powered on), the C2 domain is blocked at DNS
   and the proxy, and the three users' passwords and sessions are reset.
2. **Evidence:** memory captures and disk images, hashed, with chain-of-custody forms.
3. **Notify:** legal reviews whether payment data was accessed. Forensics shows no access to the
   payment database, so no external notification is required; the decision and its reasoning are documented.
4. **Eradicate:** reimage all three from the gold image. Search the whole fleet (EDR) for the dropper's hash and the
   C2 domain: no further hits.
5. **Verify and release:** clean scans, no DNS lookups for the domain for 48 hours. The finance manager
   signs off on release; heightened monitoring for two weeks.
6. **RCA:** macros from internet files were allowed. **Corrective actions:** block them by policy, add the
   attachment type to the mail filter, and run a phishing tabletop with the finance team.

## Practice
1. Which exercise is the cheapest way to test whether managers know who may shut down a production server?
2. A playbook step says "if customer PII is involved, notify legal." What playbook element is this?
3. The fix is deployed. What must happen before the host is released from isolation?
4. A ransomware gang demands payment. Name two parties to involve before any negotiation decision, and one
   legal risk of paying.
5. Under GDPR Article 33, what is the target deadline for notifying the supervisory authority?
6. Which comes from RCA, and which from corrective action development: "macros were allowed" vs "block macros
   by policy by 1 March"?

*Answers:* 1. A tabletop exercise · 2. A decision point (branch) in the playbook · 3. Verification that
remediation worked, plus the system owner's sign-off · 4. Legal counsel, the cyber insurer, law
enforcement (any two); payments can carry sanctions risk (OFAC) · 5. Without undue delay and, where
feasible, within 72 hours of becoming aware · 6. The first is the root cause; the second is a corrective action.

## Apply it
Write and run a tabletop for your own home setup, 30 minutes:
1. Write a one-page playbook titled "My laptop is compromised" with: trigger, containment steps (unplug
   Ethernet or turn off Wi-Fi, but don't power off), credentials to rotate from a *different* device (email,
   bank, password manager), who to call, and how to restore (your NixOS config in git plus your data backups).
2. Read the scenario aloud: "Your bank texts about a login from another country, and your browser has an
   extension you don't recognize."
3. Walk through the playbook with a timer. Note every step where you didn't know an answer (where is the
   backup? which device do you trust?).
4. Write two corrective actions with dates, for example "test a restore of ~/Documents by Friday".

## Bridges
Playbooks are recipe cards and the IR plan is the kitchen's operations manual: both exist so a crisis
runs on practiced steps. Notification duties connect to governance and compliance (sec.governance_risk and
fin.compliance), and the reports you write after an incident are the subject of Security reporting and
communication (sec.reporting_communication).

## Summary
- Preparation means a plan with authority, playbooks per incident type, clear roles, and tabletop or simulation training.
- Contain by isolation, segmentation, account actions and blocking, weighing evidence, availability and damage.
- Negotiation and notification (GDPR 72 hours, SEC 8-K four business days) are legal-led decisions.
- Remediate, verify, then release from isolation and restore from pre-compromise backups.
- Finish with RCA, owned corrective actions and a blameless lessons-learned review.
