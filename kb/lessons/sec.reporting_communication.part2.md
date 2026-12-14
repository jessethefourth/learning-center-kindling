---
id: lesson.sec_reporting_communication.part2
topic: sec.reporting_communication
part: 2
title: "Incident and security operations reporting"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:4.2]
sources:
  - https://csrc.nist.gov/pubs/sp/800/61/r2/final
  - https://csrc.nist.gov/pubs/sp/800/61/r3/final
  - https://www.sec.gov/newsroom/press-releases/2023-139
---

## Learn
During an incident, communication fails more often than technology does: the wrong people hear about it
on social media, the attacker reads the response team's email, or the night shift doesn't know what the
day shift already tried. CySA+ 4.2 covers the reports and communication around incidents and daily SOC
(security operations center) work.

Analogy: a restaurant's shift change and a health-department call. The closing chef tells the opener
exactly what's prepped, what ran out and what's on hold. And when a customer gets sick, one designated
person talks to the inspector and the press, while the line keeps cooking without gossip.

### Incident declaration and escalation
**Declaring** an incident is a formal act: someone with authority (per the IR plan) says "this is an
incident, severity 2", which starts the clock, activates the team and the playbook, and may trigger
legal duties. Criteria should be written ahead of time so analysts don't hesitate. **Escalation** moves
it up by severity or scope: analyst → IR lead → CISO (chief information security officer) → executives,
legal, the board. Write down when and why you declared and escalated; regulators may later ask when you
"became aware".

### Communication plan
The plan answers who tells whom, what, when and how:
- **Internal:** IR team, management, legal, HR, PR, affected business units.
- **External:** regulators, law enforcement, customers, partners, the cyber insurer, vendors, and the
  media (only through PR/legal). Some disclosures are legally timed, for example a US public company's
  Form 8-K Item 1.05 within four business days of determining an incident is material.
- **Channels and cadence:** a regular update rhythm ("every 2 hours to the steering group") and backup
  contact methods.
- **One voice:** a single spokesperson for outside parties, with pre-approved message templates.

### Operational security (OPSEC) awareness
Assume the attacker may be watching your normal channels:
- Use **out-of-band communication**: a separate chat or phone bridge, not the possibly compromised email
  or Teams/Slack tenant.
- **Need to know:** share details only with those working the incident. Leaks warn the attacker and can
  become premature public disclosure.
- Don't tip off the attacker during investigation: avoid visible actions (like mass password resets)
  before the containment plan is ready, and don't upload sensitive samples to public analysis sites.

### Executive summary
One page or less, at the top of any report, for readers who stop there:
- What happened, in plain business language (no jargon, no IP addresses).
- Impact: systems, data, customers, money, legal exposure.
- Current status: contained? recovered?
- Decisions or resources needed from leadership.
Bottom line up front: the first sentence should be the most important one.

### Post-incident reporting
The full report after closure usually contains: the executive summary; a **timeline** (UTC) from first
sign to closure; **scope** (systems, accounts, data); **impact**; **who/what/when/where/why/how**;
evidence references (with hashes and chain of custody); **root cause**; what went well and what didn't;
and **recommendations / corrective actions** with owners and dates. Write facts, mark assumptions as
assumptions, and keep it blameless.

### Shift and incident handover
SOCs run around the clock, and incidents outlive shifts. A **handover** (a written log plus a short
verbal brief) covers: open incidents and their status, actions taken and their results, pending tasks
and who owns them, indicators being watched, and anything unusual. A bad handover means duplicate work or
a dropped thread; a good one reads like a chef's prep list.

### Internal threat intelligence report
After incidents (or from hunting), the team publishes intelligence for its own organization: the
adversary's TTPs (tactics, techniques and procedures, often as ATT&CK IDs), IoCs (indicators of
compromise: hashes, domains, IPs), affected assets, detections created, and recommended defensive
actions. Its audience is technical (other analysts, detection engineers, IT) and it often carries a
sharing marking such as TLP (Traffic Light Protocol).

### Metrics and KPIs for security operations
- **MTTD** (mean time to detect): from compromise or first malicious activity to detection.
- **MTTR** (mean time to respond, sometimes to *remediate* or *recover*; define which in the report).
- **Mean time to contain.**
- **Alert volume** and **false-positive rate:** too many alerts cause fatigue.
- **Incidents by category, severity and source** (which detections actually caught things).
- **Dwell time:** how long attackers were inside before detection.
- **SLA compliance:** percentage of alerts triaged within target time.
Trend them; a single month's number says little.

## Example: one incident, four messages
A compromised VPN account was used to access a file server (Severity 2).
1. **Declaration (to IR team, out-of-band bridge, 10:05 UTC):** "Declaring SEV-2: unauthorized VPN access
   to FS-02 via user jdoe. IR lead: Kim. Playbook: compromised account. Next update 12:00."
2. **Executive summary (to CISO and CFO, 14:00):** "An attacker used a stolen employee password to reach
   one file server for about 40 minutes this morning. We've locked the account and blocked the access.
   We are confirming whether customer files were copied; answer expected by 18:00. Legal is engaged.
   No decision needed yet."
3. **Handover (to night shift, 22:00):** "SEV-2 open. Done: jdoe disabled, sessions revoked, FS-02 access
   logs exported and hashed. Pending: forensics on FS-02 (owner: Raj, 09:00). Watching: logins from
   ASN of attacker IP, alert rule 'VPN-geo-anomaly' added. Don't reboot FS-02."
4. **Internal threat intel (after closure):** TTPs: Valid Accounts (T1078), Remote Services, IoCs: two
   IPs, one user-agent string. Detections added. Recommendation: phishing-resistant MFA for VPN.

## Practice
1. Why should the IR team avoid the corporate email system when coordinating a suspected domain-admin
   compromise?
2. Rewrite this for an executive summary: "Threat actor leveraged CVE-based RCE on edge appliance for
   initial access and C2 via HTTPS beaconing."
3. What three things must a good shift handover include at minimum?
4. MTTD went from 30 days to 4 days this year. Good or bad, and what does it measure?
5. Who should speak to the press during an incident?
6. What is the audience of an internal threat intelligence report, and what kind of content does it carry?

*Answers:* 1. The attacker may be reading it; use out-of-band communication (OPSEC) · 2. For example
"Attackers broke in through an unpatched flaw in our internet gateway and controlled a computer
remotely" · 3. Open incidents and status, actions already taken, pending tasks with owners (plus what's
being watched) · 4. Good: attacks are detected much sooner after they start · 5. A single designated
spokesperson through PR/legal, per the communication plan · 6. Technical staff (analysts, detection
engineers, IT); TTPs, IoCs, detections and defensive recommendations.

## Apply it
Turn a real event on your own machine into a full mini-report:
1. Pick something from your logs: failed SSH logins (`journalctl -u sshd --since "7 days ago"`), a
   service that crashed, or a past Kindling `make kb-check` failure.
2. Write a one-paragraph executive summary for a non-technical friend (no jargon).
3. Write a UTC timeline of 4–6 entries, a root cause and two corrective actions with dates.
4. Write a five-line "handover" as if a friend were taking over your machine tomorrow.
5. Pick one metric you could track monthly (for example failed SSH logins per week) and record this
   month's value.

## Bridges
An executive summary is the same skill as a bank's incident notice to customers or a chef's report to the
owner after a failed inspection: what happened, the impact, what's fixed, what's needed. It closes the
loop on Incident response (sec.incident_response) and Security operations (sec.security_operations).

## Summary
- Declare formally by written criteria, escalate by severity, and record when you became aware.
- A communication plan sets audiences, channels, cadence and a single external voice; use out-of-band channels and need-to-know for OPSEC.
- Executive summaries put impact, status and decisions first in plain language.
- Post-incident reports add timeline, scope, root cause and owned recommendations; handovers carry status, actions and pending tasks across shifts.
- Track MTTD, MTTR, time to contain, alert volume and false positives as trends.
