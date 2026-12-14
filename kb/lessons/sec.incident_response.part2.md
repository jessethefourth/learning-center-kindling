---
id: lesson.sec_incident_response.part2
topic: sec.incident_response
part: 2
title: "Attack frameworks, triage and investigation"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:3.1, cert.comptia_cysa_plus:3.3, cert.comptia_security_plus:4.7]
sources:
  - https://securityandtechnology.org/wp-content/uploads/2020/07/lm-white-paper-intel-driven-defense.pdf
  - https://apps.dtic.mil/sti/pdfs/ADA586960.pdf
  - https://attack.mitre.org/tactics/enterprise/
  - https://csrc.nist.gov/pubs/sp/800/61/r2/final
  - https://www.first.org/cvss/v4-0/specification-document
---

## Learn
Part 1 gave you the lifecycle. This part covers the middle of it: **identification and investigation**
(Security+ 4.7) and the analyst's hands-on work between an alert and a decision (CySA+ 3.3). It starts
with the three **attack methodology frameworks** CySA+ 3.1 tests, because they're how analysts describe
what they're seeing.

Analogy: a bank fraud desk. One odd card charge is an alert. The fraud analyst pulls the account history
(enrichment), lines up every charge by time (timeline), decides whether it's one stolen card or a ring
(scope and severity), freezes cards (containment) and calls the branch manager if it's big (escalation).

### Framework 1: the Cyber Kill Chain
Lockheed Martin's **intrusion kill chain** (Hutchins, Cloppert and Amin, 2011) splits an attack into
seven ordered stages:

| # | Stage | What the attacker does | Example defender action |
|---|---|---|---|
| 1 | Reconnaissance | Research the target: staff names, exposed services | Limit what's public; watch for scanning |
| 2 | Weaponization | Build the payload, such as a malicious document plus exploit | (Happens on the attacker's side; use threat intel) |
| 3 | Delivery | Send it: email, web, USB | Mail filtering, web proxy |
| 4 | Exploitation | Trigger the vulnerability | Patching, exploit protection |
| 5 | Installation | Install a backdoor for persistence | EDR (endpoint detection and response), allow-listing |
| 6 | Command and control (C2) | Malware calls home for orders | DNS filtering, egress firewall rules |
| 7 | Actions on objectives | Steal, encrypt, destroy | DLP (data loss prevention), backups |

The key idea: **break any link and the chain fails**, and earlier is cheaper. Its weakness is that it's
linear and malware-centric: it fits insider threats and "living off the land" attacks (abusing built-in
tools like PowerShell) poorly.

### Framework 2: the Diamond Model of Intrusion Analysis
Caltagirone, Pendergast and Betz (2013) describe every **event** with four core features, drawn as the
corners of a diamond:
- **Adversary:** who is behind it (often unknown at first).
- **Capability:** the tools and techniques (malware, exploit, phishing kit).
- **Infrastructure:** what they use to deliver and control it (domains, IP addresses, email accounts).
- **Victim:** the target person, organization or asset.

Its power is **pivoting**: knowing one corner leads to others. A C2 domain (infrastructure) leads to
other malware samples using it (capability), which leads to other victims. The model also has
**meta-features** (timestamp, phase, result, direction, methodology, resources) and two extended axes:
**social-political** (the adversary-victim relationship, meaning motive) and **technology** (the
capability-infrastructure link). Events chained in order form an **activity thread**.

### Framework 3: MITRE ATT&CK
ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge) is a free knowledge base of real-world
attacker behavior:
- **Tactic** = the attacker's goal at that step (the *why*), such as Persistence.
- **Technique / sub-technique** = how they reach it, with IDs like T1059 (Command and Scripting
  Interpreter) and sub-techniques like T1059.001 (PowerShell).
- **Procedure** = how a specific group actually did it.

There are matrices for Enterprise, Mobile and ICS (industrial control systems). The Enterprise matrix
currently lists 15 tactics: Reconnaissance, Resource Development, Initial Access, Execution,
Persistence, Privilege Escalation, Stealth, Defense Impairment, Credential Access, Discovery, Lateral
Movement, Collection, Command and Control, Exfiltration and Impact. (Older study material shows 14 with
a single "Defense Evasion" tactic: MITRE has since split it into Stealth and Defense Impairment. Check
the live site, since ATT&CK is versioned.) Unlike the kill chain, tactics aren't a strict order:
attackers loop back. Analysts map detections to techniques to find coverage gaps.

**Quick comparison:** Kill Chain = phases of one intrusion; Diamond = relationships for pivoting and
attribution; ATT&CK = a detailed catalog of behaviors for detection engineering and reporting.

### From alert to decision
**Log collection, correlation, augmentation and enrichment.** Collection gets logs (firewall, DNS, proxy,
EDR, authentication, cloud audit) into one place, usually a SIEM (security information and event
management). **Correlation** links events across sources ("failed logins, then a success, then a new
admin account, same user, ten minutes"). **Enrichment/augmentation** adds context: asset owner and
criticality from the inventory, user role from the directory, geolocation, and threat intel reputation
for an IP or hash.

**Alerts and notifications.** Rules and analytics raise alerts; tuning keeps the false-positive rate
low enough that analysts still read them. Notifications route the right alerts to the right people
(on-call paging for critical, ticket for low).

**Triage.** Decide quickly: true positive or false positive? What is affected? Is it still happening?
Triage is the ER (emergency room) nurse, not the surgeon.

**Timeline.** Put every relevant event in UTC (coordinated universal time) order across sources. This is
where unsynchronized clocks hurt. The timeline answers "first seen", "dwell time" (how long the attacker
was inside) and "what happened in between".

**Severity and impact.** NIST SP 800-61 Rev. 2 suggests rating three kinds of impact:
- **Functional:** effect on business operations (none, low, medium, high).
- **Information:** what data was affected (none, privacy breach, proprietary breach, integrity loss).
- **Recoverability:** how hard recovery is (regular, supplemented with more resources, extended,
  not recoverable).

Also consider scope (how many systems), data classification, and whether it's still spreading.

**Prioritization.** Handle incidents by business impact, not first-come-first-served: a ransomware
outbreak on the payment system beats malware on an isolated test box. Vulnerability scores like CVSS
(Common Vulnerability Scoring System) feed this but don't replace business context.

**Escalation.** Hand up when it crosses a threshold defined in the plan: severity, regulated data,
executive involvement, or the analyst's authority. Escalation paths should be written down *before*
the incident (functional escalation to specialists, hierarchical escalation to management).

**Evidence gathering during investigation.** Collect in order of volatility (Part 1), hash it, log
chain of custody, and record every command you run. Security+ 4.7's *investigation* step is exactly
this: find scope, root cause and attacker actions without destroying evidence.

## Example: one alert, worked through
09:40 UTC, the EDR raises: `powershell.exe -enc ...` (encoded command) launched by `winword.exe` on
FIN-WS-07.
1. **Triage:** Word spawning encoded PowerShell is almost never legitimate. True positive, likely.
2. **Enrichment:** the asset inventory says FIN-WS-07 belongs to the accounts-payable team (handles
   payment data, so high criticality). The PowerShell reached out to `cdn-update[.]example`;
   threat intel says the domain was registered three days ago.
3. **Correlation:** the mail gateway shows the user opened an attachment "Invoice_0912.docm" at 09:38.
   DNS logs show two *other* workstations resolved the same domain this morning.
4. **Frameworks:**
   - Kill Chain: delivery (email), exploitation (macro), installation and C2 (beacon).
   - ATT&CK: Initial Access (Phishing: Spearphishing Attachment), Execution (PowerShell), Command and Control.
   - Diamond: infrastructure = the domain; capability = the macro dropper; victim = AP team. Pivot on the
     domain to find the two other hosts.
5. **Timeline:** 09:38 email opened, 09:39 macro runs, 09:40 PowerShell, 09:41 first beacon.
6. **Severity:** functional impact low so far; information impact possible (payment data); three hosts;
   active C2. Rate it high.
7. **Escalate** to the IR lead per the playbook, and begin containment (Part 3).

## Practice
1. An analyst finds one C2 IP address and uses it to discover three more malware samples and a second victim
   company. Which framework describes this technique, and what is it called?
2. In which Kill Chain stage does a defender's egress filtering mainly break the attack?
3. Which ATT&CK term answers "why": tactic, technique or procedure?
4. Adding the asset owner and threat-intel reputation to a raw firewall log is called what?
5. Two incidents arrive together: a defaced internal wiki page and confirmed data exfiltration from the HR
   database. Which goes first, and which NIST impact category drives that?
6. You're building a timeline from logs in three time zones. What do you do first?

*Answers:* 1. The Diamond Model, pivoting (from infrastructure to capability to victim) · 2. Command and
control (also exfiltration in Actions on objectives) · 3. Tactic · 4. Enrichment (augmentation) ·
5. The HR exfiltration; information impact (privacy breach) outweighs a low functional impact ·
6. Normalize every timestamp to UTC (and check the sources' clocks are synced).

## Apply it
Map a real attack on your own machine to ATT&CK, safely:
1. Open the ATT&CK Enterprise matrix (attack.mitre.org) and pick three techniques that would matter on a
   NixOS desktop, for example T1053 (Scheduled Task/Job, which includes systemd timers and cron),
   T1098 (Account Manipulation) and T1059.004 (Unix Shell).
2. For each, write which log on your machine would show it: `systemctl list-timers --all`,
   `journalctl -u sshd`, `/etc/passwd` changes tracked by your NixOS config in git, `last`.
3. Run those commands now and note what "normal" looks like. That baseline is what triage compares against.
4. Write a one-line severity rule for each: "a new timer I didn't declare in configuration.nix = high,
   escalate to me-with-coffee immediately."

## Bridges
The Diamond Model's pivoting is the same move as a bank fraud investigator linking one mule account to a
whole ring. ATT&CK technique IDs reappear in Security operations (sec.security_operations) and Network defense (sec.network_defense), and severity
ratings feed straight into Security reporting and communication (sec.reporting_communication).

## Summary
- Kill Chain: 7 linear stages, break any link. Diamond: adversary, capability, infrastructure, victim, used for pivoting. ATT&CK: tactics (why), techniques (how), procedures (who did it how).
- Collect, correlate and enrich logs so an alert arrives with context.
- Triage fast, build a UTC timeline, then rate functional, information and recoverability impact.
- Prioritize by business impact and escalate by predefined thresholds.
