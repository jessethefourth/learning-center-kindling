---
id: lesson.sec_threats_attacks.part3
topic: sec.threats_attacks
part: 3
title: "Indicators of malicious activity: malware, network, application and credential attacks"
est_minutes: 40
objectives: [cert.comptia_security_plus:2.5]
sources:
  - https://www.comptia.org/en-us/certifications/security/v8/
---

## Learn
Objective 2.5 starts with "Given a scenario", which means the exam will show you **symptoms** (a log
line, a user complaint, an alert) and ask which attack it is or what it indicates. So learn each attack
by its *fingerprint*, not its textbook definition.

Banking analogy: a fraud analyst doesn't see "fraud". They see a card used in Pittsburgh and Madrid an hour
apart, ten $1 test charges, or a dormant account suddenly wiring money. Those are **indicators**. Security
works the same way.

### Malware by fingerprint

| Malware | What it does | Fingerprint you'd notice |
| --- | --- | --- |
| **Ransomware** | Encrypts (and often first steals) data, demands payment | Mass file renames/new extensions, ransom notes, shadow copies and backups deleted, sudden disk I/O spike |
| **Trojan** | Looks legitimate, carries a hidden payload | User installed "free PDF converter"; then an outbound connection to an unknown host. A **RAT** (remote access trojan) gives the attacker control |
| **Worm** | Self-replicates across the network, no user action | Many hosts infected fast; scanning traffic on one port (e.g. SMB) |
| **Virus** | Attaches to a file or program, spreads when that is run | Modified executables, needs a user to run the host file |
| **Spyware** | Secretly collects activity and data | Unknown process sending small regular uploads |
| **Adware** | Pushes ads, hijacks browser | Pop-ups, changed home page or search engine |
| **Rootkit** | Hides itself and other malware at kernel or firmware level | Tools on the host show nothing, but network traffic or an offline scan disagrees |
| **Keylogger** | Records keystrokes | Accounts compromised right after use, even with strong passwords |
| **Logic bomb** | Code that triggers on a condition (date, an account being deleted) | Damage at a specific time or right after a person leaves; often an insider |
| **Fileless malware** | Runs in memory and uses built-in tools (PowerShell, WMI), little or nothing on disk | Encoded PowerShell command lines, suspicious child processes of Office, nothing for AV to scan |

Worm vs virus: a **worm** spreads by itself; a **virus** needs a host file and a user to run it.

### Network attacks
- **DDoS (distributed denial of service):** many sources overwhelm a target. Indicators: traffic spike from
  many IPs, service slow or down. **Amplification/reflection** variants send small spoofed requests (DNS,
  NTP) so big replies hit the victim.
- **Protocol downgrade:** forcing a connection to an older, weaker protocol or cipher (TLS 1.0, SSL) that
  the attacker can break or read. Indicator: sessions negotiating old versions that clients normally avoid.
- **Rogue:** an unauthorized device: a **rogue access point** plugged into a wall jack, a rogue DHCP server,
  or an **evil twin** (a fake AP with the real network's name).
- **Sniffing:** capturing traffic to read it. Needs a position on the path or a mirrored port.
- **Spoofing:** faking an identity: IP, MAC, email sender, caller ID.
- **On-path** (formerly man-in-the-middle): sitting between two parties to read or change traffic, often
  via **ARP poisoning** on a LAN. Indicator: duplicate MAC for the gateway IP in ARP tables, certificate
  warnings.
- **DNS attacks:** **DNS spoofing** (forged replies), **domain hijacking** (taking over a registrar
  account), **DNS tunneling** (hiding data in DNS queries: very long, random-looking subdomains).
  **Cache poisoning** puts a forged record into a resolver's cache so *everyone* using it is sent to the
  attacker's IP.

### Application attacks
- **Injection:** untrusted input treated as code: SQL injection (`' OR 1=1 --` in a login field), command
  injection, LDAP injection. Indicator: SQL keywords and quote characters in web logs and form fields.
- **Buffer overflow:** writing more data than a memory buffer holds, overwriting nearby memory to crash the
  program or run code. Indicator: crashes, very long input strings, repeated `\x90` (NOP sled) bytes.
- **Replay:** capturing a valid message (a login, a token, a payment) and sending it again. Defeated by
  timestamps, nonces (numbers used once) and session expiry.
- **Privilege escalation:** going from a normal user to admin/root (vertical) or to another user's data
  (horizontal). Indicator: a web service account suddenly spawning a root shell.
- **Forgery:** **CSRF** (cross-site request forgery) makes your logged-in browser send a request you didn't
  intend; **SSRF** (server-side request forgery) makes the server fetch an internal URL for the attacker.
- **Directory traversal:** `../../../../etc/passwd` in a URL parameter to escape the web root.

### Credential attacks
- **Brute force:** many passwords against one account. Indicator: many failures on one user, then
  **account lockout**.
- **Password spraying:** one or two common passwords against *many* accounts, slowly, to stay under the
  lockout threshold. Indicator: one failure each across hundreds of users from one source.
- **User enumeration:** learning which usernames exist (different error messages, timing differences).
  It's the reconnaissance before spraying.
- **Replay:** reusing captured credentials, hashes (pass-the-hash) or session tokens.
- **MFA bypass:** **MFA fatigue** (push-bombing until the user taps "approve"), real-time phishing proxies
  that relay the code and steal the session cookie, SIM swapping to receive SMS codes, or social engineering
  the help desk to reset MFA.

### Indicators of compromise (IoCs)
An **IoC** is evidence that an attack happened or is happening. The outline's list:

| Indicator | What it looks like |
| --- | --- |
| **Hash** | A file's SHA-256 matches a known-malware hash from a feed |
| **IP address / domain** | Connections to known command-and-control (C2) infrastructure or a newly registered look-alike domain |
| **Malicious processes** | `winword.exe` spawning `powershell.exe -enc ...`; an unknown process with a system-sounding name in an odd folder |
| **File system artifacts** | New files in temp folders, scheduled tasks, ransom notes, unexpected executables |
| **Timestamp** | Activity at 3 a.m. for a 9-to-5 user; file times that don't fit (see timestomping below) |
| **Log manipulation** | Gaps in logs, cleared event logs, edited timestamps (timestomping): attackers covering tracks |
| **Excessive resource consumption** | CPU pegged (cryptominer), disk I/O spike (ransomware encrypting), bandwidth spike (exfiltration) |
| **Plaintext strings** | Readable text inside a binary or traffic: C2 URLs, ransom note text, hard-coded credentials |
| **Account lockout** | Many lockouts: brute force; a user locked out who wasn't typing: someone else is guessing |
| **Impossible travel** | Logins from two places too far apart for the time between them |
| **Concurrent sessions** | The same account active from two devices or locations at once when policy or habit says it shouldn't be |

## Example
A SOC (security operations center) analyst gets these alerts for one bank employee within 40 minutes:
1. 08:02 login from Pennsylvania. 08:31 successful login from another continent: **impossible travel**.
2. Both sessions active at once: **concurrent sessions**.
3. Before 08:31, the identity provider logged 14 MFA push requests to the user in 3 minutes, then one
   approval: **MFA bypass (fatigue)**.
4. The foreign session downloads the customer export and the file server's outbound bandwidth spikes:
   **excessive resource consumption**, likely exfiltration.
5. The Windows security log on that file server has a gap, and event 1102 (audit log cleared) appears:
   **log manipulation**.

Read it as a story: the password was already stolen (likely phishing or reuse), MFA fatigue got past the
second factor, data was taken, and tracks were covered. Next steps: revoke the user's sessions and tokens,
reset the password, re-register MFA with number matching or a security key, block the source IP, and
hand off to incident response (sec.incident_response) to scope what left.

## Practice
1. A web log shows `GET /download?file=../../../../etc/shadow`. Which attack?
2. Over two hours, 600 different accounts each have exactly one failed login from the same IP, all with
   the password `Winter2026!`. Which attack, and why no lockouts?
3. A finance server's CPU sits at 100% all weekend, and the process connects to a mining pool. Which IoC
   category applies?
4. A user's PC shows nothing unusual in Task Manager, but the firewall sees it beaconing to an unknown host
   every 60 seconds and an offline scan finds a modified kernel driver. Which malware type?
5. A former admin's account is disabled on Friday; on Monday at midnight a script deletes the payroll
   database. Which malware type?
6. Clients connecting to your site negotiate TLS 1.0 even though both sides support TLS 1.3. Which attack?

*Answers:* directory traversal · password spraying; one attempt per account stays under the lockout threshold · excessive resource consumption (cryptomining, plus the C2/domain indicator) · rootkit · logic bomb (triggered by the account being disabled or a date) · protocol downgrade (an on-path attacker stripping newer versions)

## Apply it
Find real indicators in your own NixOS logs, safely:
1. Run `journalctl -u sshd --since "7 days ago" | grep -i "failed\|invalid user"` (if sshd runs; otherwise
   `journalctl --since "7 days ago" -p warning`). Are there failures? From which IPs? Many users once each
   would suggest spraying; one user many times would be brute force.
2. Run `last -n 20` and look for logins at unusual times or from unexpected hosts.
3. Run `sha256sum` on a file you downloaded recently and look the hash up on a public malware hash database
   such as VirusTotal's search page: that is a hash IoC check.
4. Run `ps -eo pid,ppid,user,etime,cmd --forest | less` and identify the parent of each process you don't
   recognize. Write down three processes and what started them.

## Bridges
These indicators are the raw material of SOC work (sec.security_operations), where a SIEM correlates them,
and of incident response (sec.incident_response), which decides what to do once they fire. Impossible
travel and concurrent sessions are the same checks a bank runs on card transactions (fin.fraud_risk).

## Summary
- Recognize malware by fingerprint: ransomware (mass encryption), worm (self-spreading), rootkit (hides), logic bomb (condition-triggered), fileless (in memory, built-in tools).
- Network attacks: DDoS, protocol downgrade, rogue devices, sniffing, spoofing, on-path, DNS attacks and cache poisoning.
- Application attacks: injection, buffer overflow, replay, privilege escalation, forgery (CSRF/SSRF), directory traversal.
- Credential attacks: brute force (one user, many passwords) vs spraying (many users, one password), enumeration, replay, MFA bypass.
- IoCs: hashes, IPs/domains, malicious processes, file artifacts, timestamps, log manipulation, resource spikes, plaintext strings, lockouts, impossible travel, concurrent sessions.
