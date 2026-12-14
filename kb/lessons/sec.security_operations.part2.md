---
id: lesson.sec_security_operations.part2
topic: sec.security_operations
part: 2
title: "Indicators of malicious activity and the data that proves them"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:1.2, cert.comptia_security_plus:4.8]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://lecbyo.files.cmp.optimizely.com/download/68b1eae88e5011f08868a275d699e612
  - https://lolbas-project.github.io/
  - https://gtfobins.github.io/
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4720
  - https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672
  - https://www.ic3.gov/PSA/2024/PSA240911
  - https://csrc.nist.gov/pubs/sp/800/86/final
  - https://www.rfc-editor.org/rfc/rfc3227
  - https://www.rfc-editor.org/rfc/rfc7011
---

## Learn
Part 1 set up the telemetry. This part is about reading it: **what does "bad" look like**, and **which data
source proves it** in an investigation. An **indicator** is an observation that suggests malicious activity;
an **IoC** (indicator of compromise) is evidence that a compromise has actually happened.

**Analogy (kitchen):** a line cook doesn't taste every plate. They notice the signs: a walk-in cooler
reading 48 °F, a delivery from a supplier nobody ordered from, a dish leaving the pass that wasn't on any
ticket. Each sign sends them to a specific record: the temperature log, the invoice, the ticket printer.
Indicators work the same way: notice the sign, then go to the data that confirms it.

### Indicators by category (CySA+ 1.2)
| Category | Indicators | What it often means |
| --- | --- | --- |
| **Network** | **Rogue devices** (unknown MACs, a new DHCP server or AP); **enumeration** (one host touching many ports or many hosts: a scan); **anomalous activity** (traffic spikes, odd hours, beaconing at regular intervals); **activity on unexpected ports** (SSH on 8443, a workstation listening on 4444, DNS traffic not going to your DNS servers) | Reconnaissance, command and control (C2), exfiltration |
| **Host** | **Resource consumption** (CPU pegged by a cryptominer, disk filling up); **unauthorized software**; **suspicious or rogue processes** (wrong path, wrong parent, misspelled name like `scvhost.exe`); **LOLBins** (see below); **file system changes** (new files in temp folders, changed system binaries, mass renames during ransomware); **data exfiltration** (large outbound transfers, archives created before upload) | Malware, persistence, ransomware, theft |
| **Unauthorized configuration** | New admin accounts, disabled antivirus or logging, firewall rules opened, new scheduled tasks or services, changed DNS settings | Persistence and defense evasion |
| **Application** | **Service disruption** (crashes, unexpected restarts); **anomalous activity** (new admin users in the app, error spikes, unusual queries, new outbound connections from a web server) | Exploitation, injection, web shells |
| **Cloud** | **Anomalous activity** (API calls from a new country, logging turned off, storage made public); **resource compromise** (new VMs spun up in unused regions for mining, leaked access keys) | Stolen keys, misconfiguration abuse |
| **Social engineering** | **Typosquatting** (`paypa1.com`, `micros0ft-support.com`: look-alike domains); **URL shorteners** hiding the real destination | Phishing, credential theft |
| **Identity** | **IAM account compromise** (password changed, MFA device added, mailbox rules created); **unauthorized access** (access outside role or hours); **impossible travel** (logins from two places too far apart to travel between in the time) | Stolen credentials, insider abuse |
| **Email** | **BEC** (business email compromise): a real or look-alike executive or vendor account asks for a wire transfer or changed bank details, often with urgency and no malware at all | Wire fraud |

### Living off the land
**LOLBins** (living-off-the-land binaries) and scripts are legitimate, signed tools already on the system that
attackers reuse so they don't need to drop malware. The LOLBAS project catalogs Windows examples:
- `certutil.exe` (a certificate tool) can download and decode files;
- `mshta.exe` runs HTML applications, `rundll32.exe` runs DLL functions, `regsvr32.exe` can load remote scripts;
- `powershell.exe` with `-EncodedCommand` or `-enc` hides a Base64-encoded command;
- On Linux the equivalent list (GTFOBins) includes `curl`, `wget`, `bash`, `python`.

Because the binary is legitimate, hash-based antivirus won't flag it. You detect the **behavior**: who launched
it (parent process), with what arguments, and what it connected to.

### Log and trace data types (Security+ 4.8)
| Type | Examples | Answers the question |
| --- | --- | --- |
| **Access and accounting**, logical | VPN, RADIUS/TACACS+ accounting, file share access | Who accessed which system or file, and for how long? |
| **Access and accounting**, physical | Badge readers, door logs | Who was in the building or server room? |
| **Device** | Firewall, switch, router, AP | What crossed the network boundary? What was blocked? |
| **Server** | OS logs (Windows Security log, Linux syslog/journal) | What happened on the server? |
| **Application** | Web server access logs, database audit, app errors | What did the app do with each request? |
| **Authentication** | Domain controller, IdP (identity provider), SSO logs | Who logged in, from where, success or failure? |
| **Communication** | Email gateway, chat, VoIP logs | Who sent what to whom? |
| **Audit** | Admin actions, policy changes, cloud audit trails | Who changed a configuration or permission? |
| **Endpoint** | EDR, antivirus, host firewall | Which process ran, what did it touch? |
| **Network** | IDS/IPS alerts, proxy, DNS logs, flows | Which hosts talked, to which domains? |
| **Metadata** | Email headers, file timestamps and owners, photo EXIF data, document authors | Where did this come from, and when? |

Windows Security log event IDs worth memorizing: **4624** successful logon (logon type 2 = at the keyboard,
3 = network, 10 = Remote Desktop), **4625** failed logon, **4672** special privileges assigned (an admin
logon), **4688** new process created, **4720** user account created, **1102** audit log cleared.

### Data sources (Security+ 4.8)
- **Vulnerability scans:** was the exploited host vulnerable, and since when?
- **Automated reports:** scheduled summaries from tools (failed logins per day, patch status).
- **NetFlow/IPFIX:** volume and direction of traffic. Good for exfiltration ("4 GB to an unknown IP at 02:00"), lateral movement and beaconing. No content.
- **Surveillance footage:** confirms who was physically present; pairs with badge logs.
- **Security tools:** EDR, IDS, DLP, email gateway alerts.
- **Dashboards:** quick view of the spike that started the investigation.
- **Packet captures:** full content, the strongest proof of what was sent, but large and often encrypted.

### Preserving and trusting the evidence (Security+ 4.8)
- **File/log integrity:** hash evidence (SHA-256) when collected and again before analysis; matching hashes
  show it hasn't changed. Logs stored write-once, forwarded off-host.
- **System image:** a **memory dump** (RAM: running processes, network connections, decrypted keys, fileless
  malware), a **bit-level copy** (forensic image of every sector of a disk, including deleted and unallocated
  space, made through a write blocker), and a **snapshot** (a VM or cloud volume's state at a moment: quick, but
  not a full forensic copy of physical media).
- Collect from **most volatile to least**: memory before disk (RFC 3227's order of volatility). Pulling the
  power loses RAM forever.
- **Stakeholders:** **HR** (an employee is involved: discipline, interviews), **legal** (preservation holds,
  privacy, law enforcement, regulator notice), **accounts** (finance: fraudulent payments, BEC, recovery of
  funds; also the team that manages user accounts in some organizations).

### Log-parsing techniques (Security+ 4.8)
Filter (only event 4625), **group and count** (failures per source IP), **sort** (top talkers), **search with
patterns** (regular expressions for IPs or encoded commands), **correlate** across sources by time, user or
IP, and **build a timeline**. Part 3 shows the tools and commands.

## Example: a Monday-morning investigation
An alert: "impossible travel" for the CFO, logins from Pittsburgh at 08:02 and Lagos at 08:20.
1. **Authentication logs (IdP):** the Lagos login succeeded after MFA fatigue (many push prompts, one approved).
2. **Audit log (mail):** at 08:25 a new inbox rule moved anything containing "invoice" to RSS Feeds. That's a
   classic BEC trick to hide replies.
3. **Communication logs:** at 08:40 an email from the CFO to accounts payable asked to change a supplier's bank details.
4. **Stakeholders:** **accounts** (finance) is told immediately to freeze the payment change; **legal** decides
   on notifications; **HR** isn't needed because no insider is suspected.
5. **Integrity:** the exported logs are hashed and stored with a chain-of-custody note.

Indicators used: identity (impossible travel, account compromise), unauthorized configuration (inbox rule),
email (BEC).

## Practice
1. A workstation process `rundll32.exe` was started by `winword.exe` and connects to an external IP. Which indicator category, and why is antivirus likely silent?
2. Which data source best shows that 3 GB left a server at 02:00, without storing the content?
3. An analyst must capture fileless malware running only in RAM. Which system image type?
4. Which Windows event ID shows an account was created, and which shows the Security log was wiped?
5. A badge log says an employee entered the server room on Sunday. What second data source confirms it was really that person?
6. A user clicks `bit.ly/xyz` and lands on `rnicrosoft-login.com`. Name the two social engineering indicators.

*Answers:* host (rogue process, LOLBin); it's a legitimate signed Windows binary · NetFlow/IPFIX · memory dump · 4720 and 1102 · surveillance footage · URL shortener and typosquatting.

## Apply it
On your NixOS machine, run an "indicator sweep" of your own host:
1. `ss -tulpn` lists listening ports with the owning process: anything unexpected?
2. `journalctl _SYSTEMD_UNIT=sshd.service --since "-7 days" | grep -i "failed\|invalid"` (if SSH is enabled):
   any failed logins?
3. `find /tmp /var/tmp -type f -newermt "-2 days" -executable` finds recently created executables in temp folders.
4. `sha256sum` one of your own log exports, note the hash, and check it again tomorrow: that's file integrity.
Write a three-line "finding" for each: what you checked, what you saw, whether it's normal.

## Bridges
BEC is wire fraud, so this ties directly to `fin.fraud_risk` and the "Fraud meets phishing" bridge: banks see
the same changed-bank-details trick from the payments side. The evidence handling here feeds `sec.incident_response`
(chain of custody, forensics), which the placement check marked as a gap.

## Summary
- CySA+ groups indicators into network, host, configuration, application, cloud, social engineering, identity and email.
- LOLBins are legitimate tools used maliciously; detect them by parent process, arguments and connections, not hashes.
- Security+ 4.8: match the question to the log type (authentication, audit, endpoint, network, metadata...) and data source (flows, pcaps, footage...).
- Prove integrity with hashes; collect RAM before disk; know memory dump vs bit-level copy vs snapshot.
- Bring in HR for people issues, legal for holds and notifications, accounts (finance) for money.
