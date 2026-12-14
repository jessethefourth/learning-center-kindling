---
id: lesson.sec_ot_ics.part3
topic: sec.ot_ics
part: 3
title: "OT for the SOC analyst: attacks, ATT&CK for ICS and safe incident response"
est_minutes: 35
objectives: [cert.comptia_cysa_plus:1.1]
sources:
  - https://www.isa.org/documents/d/isa-public/isagca-quick-start-guide
  - https://attack.mitre.org/matrices/ics/
  - https://csrc.nist.gov/pubs/sp/800/82/r3/final
  - https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf
  - https://www.comptia.org/en-us/certifications/cybersecurity-analyst/v4/
---

## Learn
A CySA+ analyst in a utility, a hospital or a manufacturer watches IT and OT telemetry side by side. This
part turns parts 1 and 2 into analyst judgment: what OT attacks look like, how to describe them, and why
the usual incident response moves can be dangerous.

### Landmark incidents (from the ISAGCA guide's list)
| Year | Target | Malware named | Lesson for analysts |
| --- | --- | --- | --- |
| 2010 | Iranian uranium enrichment | Stuxnet | Malware can reach and damage a physical process, not just data |
| 2015 | Ukrainian power grid | BlackEnergy, KillDisk | A grid operator's systems can be attacked to cause outages; destructive "wiper" malware slows recovery |
| 2016 | Ukrainian substation | CrashOverride | Malware built specifically for electric grid equipment |
| 2017 | Saudi petrochemical plant | TRITON/TRISIS | Attackers targeted the **safety instrumented system**, the last line of defense |

A common path into OT is **through IT**: phishing, stolen VPN or vendor credentials, or an exposed remote
access tool, followed by a pivot through a weak IT/OT boundary. That's why the IT SOC matters to OT at all.

### Describing OT attacks: MITRE ATT&CK for ICS
MITRE maintains a separate ATT&CK matrix for ICS. Its tactics include the familiar ones (Initial Access,
Execution, Persistence, Privilege Escalation, Evasion, Discovery, Lateral Movement, Collection, Command and
Control) plus three that are OT-specific:
- **Inhibit Response Function:** stop safety and protection from working (Alarm Suppression, Device
  Restart/Shutdown, Service Stop).
- **Impair Process Control:** manipulate the process (Modify Parameter, Unauthorized Message, Modify
  Firmware, Brute Force I/O).
- **Impact:** the outcome, such as Loss of Control, Denial of Control, Manipulation of Control, or Theft of
  Operational Information.

### OT indicators worth an alert
- A PLC **program download or firmware change** outside a scheduled maintenance window.
- **Write or control commands** (Modbus writes, DNP3 Operate) from a host that normally only reads, or
  from anything outside the control zone.
- A controller switched from run to program mode; repeated device restarts.
- **New remote access** paths: a vendor tool or a cellular modem appearing on the control network.
- Engineering workstation logins at unusual times; IT-zone hosts talking directly to Level 1–2 devices.
- Alarm floods or, the reverse, alarms going silent (possible alarm suppression).

OT networks are unusually *predictable* (the same devices poll the same values all day), so a
**baseline** of normal traffic, built with passive monitoring, makes anomalies stand out.

### Incident response: safety first
The phases are the same (prepare, detect, analyze, contain, eradicate, recover, post-incident review), but
NIST SP 800-82r3 and ISA/IEC 62443 change the moves:
- **Safety and operations lead.** Operators and control engineers are part of the response team; the
  analyst does not unplug a controller or HMI on their own, because that can cause loss of view or loss of
  control.
- **Contain at boundaries first:** tighten the IT/OT DMZ, cut remote access, block the conduit, rather
  than isolating devices running the process.
- **Manual operation** may be the fallback while systems are rebuilt; plan it before an incident.
- **Recovery** needs known-good controller programs and configurations, kept offline, plus vendor support.
- **Forensics** must not disturb the process: prefer passive captures and logs from historians and
  network sensors over running tools on controllers.

Analogy (kitchen): if you suspect a gas leak, you don't flip light switches to look for it. You follow a
procedure with the person who knows the equipment, shut off at the source and ventilate. OT incident
response is the same: the "obvious" IT action can be the dangerous one.

## Example: triage on a Monday morning
The SOC sees: (1) a successful VPN login for a vendor account at 02:10 on Sunday, (2) at 02:40, DNP3 Operate
commands to a pump station RTU from the engineering workstation, (3) no maintenance ticket.
- Map it: Initial Access (valid accounts via remote services), Lateral Movement to the engineering
  workstation, Impair Process Control (Unauthorized Message).
- Severity: high, because commands reached Level 1 outside a window.
- Next moves: call the control room to confirm the pump's state and whether operators saw changes; disable
  the vendor account and remote access path (boundary containment); preserve VPN, firewall and historian
  data; do **not** shut down the engineering workstation without operations agreeing.

## Practice
1. Which ATT&CK for ICS tactic covers disabling alarms or safety functions?
2. Why was TRITON/TRISIS considered especially dangerous?
3. What is a common entry path into an OT network?
4. An analyst finds malware on an HMI. Why not wipe and reimage it immediately?
5. Which data source can give historical process values to an investigation without touching controllers?

*Answers:* Inhibit Response Function · it targeted the safety instrumented system, the last line of defense · in IT (phishing, stolen or vendor remote access), then pivot into OT · the HMI may be the operators' view of the process; coordinate with operations, contain at the boundary and plan recovery (manual operation) first · the data historian.

## Apply it
Tabletop only, on paper or in your notes. Using your building drawing from parts 1 and 2, write a
one-page OT incident playbook for the scenario "unauthorized write commands to the HVAC controllers from
an IT-zone laptop". Include: who you call first (and why it's facilities, not just IT), three
boundary-containment steps, what evidence you collect passively, what you must *not* do, and how the
building runs manually if the building management system is taken offline. Then open the ATT&CK for ICS
matrix (attack.mitre.org/matrices/ics) and tag your scenario with at least three techniques.

## Bridges
Incident response in sec.incident_response gives the phases; this part adds the safety constraints. For
the electrician path, "manual operation" means hand-off-auto switches and local controls, the physical
fallback that only someone who knows the equipment can run (bridge "Securing the physical world").

## Summary
- Landmark OT incidents (Stuxnet, Ukraine 2015 and 2016, TRITON/TRISIS) show attacks on process and safety; IT is a common way in.
- ATT&CK for ICS adds Inhibit Response Function, Impair Process Control and Impact (loss, denial and manipulation of control).
- Key OT alerts: out-of-window program or firmware changes, writes from unexpected hosts, mode changes, new remote access, silent alarms.
- OT incident response is safety-first: involve operators, contain at boundaries, preserve view and control, keep offline known-good configs.
- A passive baseline makes OT's predictable traffic a detection advantage.
