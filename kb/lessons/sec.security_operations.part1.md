---
id: lesson.sec_security_operations.part1
topic: sec.security_operations
part: 1
title: "Monitoring and logging foundations: SIEM, protocols and the architecture you watch"
est_minutes: 40
objectives: [cert.comptia_security_plus:4.4, cert.comptia_cysa_plus:1.1]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://lecbyo.files.cmp.optimizely.com/download/68b1eae88e5011f08868a275d699e612
  - https://csrc.nist.gov/pubs/sp/800/92/final
  - https://www.rfc-editor.org/rfc/rfc5424
  - https://www.rfc-editor.org/rfc/rfc5425
  - https://www.rfc-editor.org/rfc/rfc5426
  - https://www.rfc-editor.org/rfc/rfc3417
  - https://www.rfc-editor.org/rfc/rfc3411
  - https://www.rfc-editor.org/rfc/rfc3954
  - https://www.rfc-editor.org/rfc/rfc7011
  - https://csrc.nist.gov/pubs/sp/800/126/r3/final
  - https://www.rfc-editor.org/rfc/rfc5905
  - https://csrc.nist.gov/pubs/sp/800/207/final
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-1102
---

## Learn
A **security operations center (SOC)** is the team that watches an organization's systems, decides which
events matter and acts on them. Everything in this topic rests on one thing: **good telemetry**
(the logs, flows and alerts that machines send about themselves). You can't detect what you never logged,
and you can't trust a log that an attacker could edit.

**Analogy (banking):** a bank's fraud desk doesn't stand at every teller window. Every card swipe, ATM
withdrawal and login is recorded centrally, rules flag odd patterns ("card used in Ohio and Spain within an
hour"), and analysts review the flagged cases. A SOC does the same with computers: collect centrally,
flag with rules, review with people.

### What to monitor (Security+ 4.4)
- **Systems:** servers, workstations, virtual machines. CPU, memory, disk, logins, process starts, services.
- **Applications:** web servers, databases, SaaS apps. Errors, authentication, admin actions, API calls.
- **Infrastructure:** firewalls, switches, routers, VPN concentrators, cloud control planes.

### Logging concepts (CySA+ 1.1)
| Concept | What it means | Exam-level detail |
| --- | --- | --- |
| **Ingestion** | Getting logs into the central platform | Via an installed **agent** (richer data, can buffer if the network drops, but one more thing to patch) or **agentless** (syslog forwarding, API pulls, Windows Event Forwarding: nothing to install, less detail). The SIEM then **parses** and **normalizes** each source into common fields (user, source IP, action). |
| **Configuration** | Deciding what gets logged | Audit policies, verbosity levels. Too little and you're blind; too much and you pay for noise. Success *and* failure events for logins and privilege use. |
| **Integrity and security** | Making logs trustworthy | Forward logs off the host quickly, restrict who can read or delete them, use write-once (immutable) storage, hash archived files. On Windows, event **1102** ("The audit log was cleared") is itself a red flag. |
| **Time synchronization** | Every device agrees on the time | Use **NTP** (Network Time Protocol, RFC 5905) from a trusted source and store times in **UTC**. Without it, you can't build a timeline across devices. |
| **Retention** | How long logs are kept | Set by policy, law and contracts. Recent logs stay "hot" (fast search); older ones are archived to cheaper storage. |

NIST SP 800-92 (*Guide to Computer Security Log Management*) is the classic reference for these practices.

### SOC activities (Security+ 4.4)
- **Log aggregation:** collect from many sources into one place (usually the SIEM).
- **Alerting:** a rule or model fires when something matches; **automated alerts** go to a queue, a chat
  channel or a ticket without a person watching a screen.
- **Scanning:** scheduled vulnerability and configuration scans.
- **Archiving:** moving older logs to long-term storage for investigations and compliance.
- **Reporting:** daily/weekly summaries for managers and auditors.
- **Alert tuning:** adjusting rules to cut **false positives** (alert fired, nothing bad happened) without
  creating **false negatives** (something bad happened, no alert). A **true positive** is a correct alert.
  Tuning examples: raise a threshold, exclude a known-good scanner's IP, add context (only alert if the
  account is privileged).

### Tools (Security+ 4.4)
| Tool | Role |
| --- | --- |
| **SIEM** (security information and event management) | Aggregates, normalizes, correlates (links events from different sources), alerts, stores and reports. The SOC's main console. |
| **Agents / agentless** | How data is collected (see ingestion above). |
| **Benchmarks** | Hardening baselines such as the CIS Benchmarks. Scanners compare systems against them. |
| **Antivirus** | Signature- and heuristic-based malware detection on endpoints; its alerts feed the SIEM. |
| **DLP** (data loss prevention) | Watches data in use, in motion and at rest for sensitive patterns (card numbers, SSNs) and blocks or alerts. |
| **Vulnerability scanners** | Find missing patches and misconfigurations; results become monitoring data. |
| **Orchestration** | Ties tools together and runs response steps automatically (SOAR, covered in part 4). |
| **Packet analyzer** | Captures and decodes full packets (Wireshark, tcpdump). |
| **Network management system (NMS)** | Polls and maps network devices for health and availability, mainly over SNMP. |
| **Dashboards** | Live visual summaries: top alerts, events per hour, failed logins, open tickets. |

### Protocols (Security+ 4.4)
| Protocol | What it carries | Facts to know |
| --- | --- | --- |
| **syslog** | Text log messages from devices and Linux/Unix systems | RFC 5424 format; severity 0 (Emergency) to 7 (Debug). UDP 514 (RFC 5426), or TLS on TCP 6514 (RFC 5425) for integrity and confidentiality. |
| **SNMP** (Simple Network Management Protocol) | Device health and counters | Managers poll agents on UDP 161; agents send **traps** (unrequested alerts) to UDP 162 (RFC 3417). Only **SNMPv3** adds authentication and encryption; v1/v2c use plaintext "community strings". |
| **NetFlow / IPFIX** | Flow records: who talked to whom, when, how much | Metadata only: source/destination IP and port, protocol, bytes, packets, times. No payload. NetFlow v9 is RFC 3954; **IPFIX** (Internet Protocol Flow Information Export) is the IETF standard, RFC 7011, default port 4739. |
| **SCAP** (Security Content Automation Protocol) | Machine-readable security checks | A NIST suite (SP 800-126) that combines standards such as XCCDF (checklists), OVAL (test logic), CPE (platform names), CVE (vulnerability IDs), CCE (configuration IDs) and CVSS (scores), so scanners can check baselines automatically. |

### Port mirroring
A switch copies traffic from chosen ports or VLANs to a monitoring port (**SPAN**, switched port analyzer)
where an IDS or packet analyzer listens. It's cheap and configurable but can drop packets under heavy load.
A **network TAP** is a hardware device that copies every bit on a link, which is more reliable and harder to
tamper with.

### Architecture shapes what you can see (CySA+ 1.1)
| Area | What the analyst needs to know |
| --- | --- |
| **OS concepts** | **Hardening** (remove unused services, apply benchmarks) shrinks noise. Know **critical files**: Linux `/etc/passwd`, `/etc/shadow`, `/etc/sudoers`, cron files, `~/.ssh/authorized_keys`; Windows registry hives, the SAM, `C:\Windows\System32\drivers\etc\hosts`. Know normal **system processes**: on Windows, `lsass.exe` handles authentication, `services.exe` starts `svchost.exe`. A `svchost.exe` running from the wrong folder or with the wrong parent is suspicious. |
| **Cloud native, virtualization, containers** | Containers and serverless functions are short-lived: when they stop, local logs vanish, so ship logs out in real time. Cloud control planes have their own audit logs (who changed what via the API). Hypervisors add a layer: a compromised host can see every guest. |
| **APIs** | Most cloud and SaaS activity is API calls. Monitor API keys, unusual call volumes and calls from new locations. |
| **Device management** | **Mobile:** MDM (mobile device management) enforces policy and reports device state. **Endpoint:** EDR agents record process, file and network activity on each host. |
| **ZTNA** (zero trust network access) | Access to each app is granted per session after checking identity and device posture, never because you're "inside" (NIST SP 800-207). Logs come from the policy engine and access broker, not just the firewall. |
| **SASE** (secure access service edge) | Networking and security (secure web gateway, CASB, ZTNA, firewall as a service) delivered from the cloud. Remote users' traffic is inspected and logged in the provider's cloud. |
| **Hybrid cloud** | Some systems on-premises, some in the cloud: you need both log streams in one SIEM with consistent time and identities. |
| **IAM** | **PAM** (privileged access management) vaults admin credentials, checks them out per task and records sessions. Know authentication vs authorization methods (MFA, SSO, OAuth tokens). **Secrets management** stores API keys and passwords in a vault rather than in code or config files. |
| **Encryption techniques** | TLS everywhere protects users but hides payloads from network sensors. Options: TLS inspection at a proxy, endpoint visibility (EDR) or metadata (flows, certificates, DNS). |
| **Data protection** | Classification, DLP, masking and tokenization decide which events are high-impact. |
| **Critical infrastructure** | **OT** (operational technology) runs physical processes; **ICS** (industrial control systems) is the family of control systems; **SCADA** (supervisory control and data acquisition) supervises spread-out sites such as pipelines and grids. Availability and safety come first, so monitoring is usually **passive** (a TAP or SPAN feeding an OT-aware IDS) rather than active scanning that could crash a controller. |

## Example: building a monitoring plan for a small credit union
1. **Sources:** domain controllers (Windows Security log), Linux web servers (syslog over TLS on 6514),
   firewall (syslog plus NetFlow), core switch (SNMPv3 to the NMS, SPAN port to an IDS), Microsoft 365 audit
   log (API pull), EDR on every endpoint (agent).
2. **Time:** all devices sync to the same internal NTP servers; the SIEM stores UTC.
3. **Integrity:** logs forwarded within seconds; the SIEM archive is write-once; an alert fires on Windows event 1102.
4. **Retention:** hot storage for recent months, archive for the period that policy and regulators require.
5. **First alerts:** many failed logins then a success for one account; admin group membership changes;
   outbound traffic from a server that never talks to the internet (from NetFlow).
6. **Tuning:** the vulnerability scanner sets off the IDS every Tuesday night, so its IP is excluded from
   those specific signatures, but still logged.

## Practice
1. Which protocol gives you "who talked to whom and how many bytes" without capturing the payload?
2. A switch sends an unrequested message to the NMS when a port goes down. Which SNMP feature, and which UDP port receives it?
3. Two servers' logs disagree by four minutes, so the attack timeline doesn't line up. Which logging concept failed, and what fixes it?
4. An IDS on a busy 10 Gb/s link misses packets. It's fed from a SPAN port. What would be more reliable?
5. Which SCAP component describes checklists such as a hardening baseline?
6. Why should container workloads stream logs to a central platform instead of keeping them locally?

*Answers:* NetFlow/IPFIX · an SNMP trap, UDP 162 · time synchronization; NTP from a trusted source and UTC timestamps · a hardware network TAP · XCCDF · containers are short-lived, and their local logs disappear when they're destroyed.

## Apply it
On your NixOS machine, look at your own telemetry:
1. `timedatectl` shows whether NTP sync is active (time synchronization).
2. `journalctl -p warning -b` lists warnings and worse since boot. The `-p` values are the syslog severities you just learned.
3. `journalctl _COMM=sudo --since "-7 days"` shows every sudo use this week: a mini privileged-access audit.
4. Run Kindling (`make api`) and watch its `kindling:` log lines in the terminal. They come from the logger set
   up in `backend/app/main.py`. Note which fields a SIEM would need to parse (level, message, time).

Write down one thing you'd want alerted on (for example, a sudo failure) and what false positives it might produce.

## Bridges
This builds on `sec.network_defense` (IDS/IPS, segmentation) and `net.network_operations` (SNMP, NetFlow, syslog
as network tools). The OT row links to `sec.ot_ics` and the bridge to `elec.motors_controls`: passive monitoring
exists because an active scan can stop a real machine.

## Summary
- Telemetry is only useful if it's ingested, parsed, time-synced (NTP, UTC), protected from tampering and kept for the right time.
- SIEM aggregates, normalizes, correlates and alerts; alert tuning trades false positives against false negatives.
- syslog (UDP 514, TLS 6514), SNMP (161 polls, 162 traps; v3 for security), NetFlow/IPFIX (metadata, 4739), SCAP (automated baseline checks).
- SPAN is a switch copy; a TAP is a hardware copy that doesn't drop packets.
- Architecture decides visibility: containers, APIs, ZTNA/SASE, encryption and OT all change where the logs come from.
