---
id: lesson.sec_vuln_mgmt.part1
topic: sec.vuln_mgmt
part: 1
title: "Finding vulnerabilities: inventory, scan planning and scan types"
est_minutes: 40
objectives: [cert.comptia_security_plus:4.3, cert.comptia_cysa_plus:2.1]
sources:
  - https://www.cve.org/
  - https://www.cisecurity.org/cis-benchmarks
  - https://blog.pcisecuritystandards.org/resource-guide-vulnerability-scans-and-approved-scanning-vendors
  - https://www.pcisecuritystandards.org/nacm_thursday_7_a-risk-based-approach-to-vulnerability-management-in-pci-dss_lholloway_jbloomfield_final/
  - https://www.iso.org/standard/27001
  - https://nmap.org/book/man-port-specification.html
---

## Learn
You already know what a vulnerability is. This topic is about running the **program** that finds them,
ranks them, gets them fixed and proves they're fixed, week after week. Both exams test it as scenarios:
"a scan is planned for X, what should the analyst do first?"

Think of a restaurant health program. The inspector doesn't wait for food poisoning. There's a list of
every cooler and prep station (inventory), a checklist (baseline), a schedule that avoids the dinner rush
(planning), different ways to check (thermometer probe versus looking through the door), and a re-check
after a fix. Vulnerability management is the same loop for IT.

### The lifecycle
| Step | What happens | Security+ 4.3 wording |
| --- | --- | --- |
| 1. Identify | Know your assets, then scan, review code, read advisories | Identification methods |
| 2. Analyze and prioritize | Confirm findings, score them, rank by real risk | Prioritization |
| 3. Remediate | Patch, reconfigure, add a compensating control, or accept by exception | Remediation |
| 4. Verify | Rescan or retest to prove the fix worked | Verification |
| 5. Report | Tell the right audience: internal teams, auditors, outside researchers | Reporting |

Then it starts again. New assets appear and new **CVEs** are published every day. A CVE (Common
Vulnerabilities and Exposures) ID such as `CVE-2021-44228` is a public name for one specific
vulnerability, issued through the CVE Program so that every scanner, vendor and analyst means the same flaw.

### Step 0: asset inventory
You can't scan what you don't know exists. An **asset inventory** lists every host, application, cloud
resource and owner, plus how important each one is. It drives everything later: scope, scan credentials,
who gets the ticket, and asset value when you prioritize. Sources that feed it:

- **IPAM** (IP address management): the system that tracks which IP ranges and addresses are allocated,
  often tied to DHCP and DNS. Comparing IPAM to scan results finds **unknown hosts** (shadow IT, rogue
  devices) and **stale records**.
- **CSPM** (cloud security posture management): a tool that reads your cloud accounts through the
  provider's API and flags misconfigurations, such as a public storage bucket, a security group open to the
  world or logging turned off. In the cloud, misconfiguration is the most common "vulnerability".
- **Source code review**: reading code (by people or by tools) to find flaws before the software ships.
  It finds bugs that no network scan can see, because they aren't deployed yet. Part 4 covers SAST and DAST.
- Others: endpoint management (MDM), EDR agents, CMDB (configuration management database) and discovery scans.

### Planning considerations (CySA+ 2.1)
A scan is an action against production systems, so plan it like a change.

| Consideration | Question to ask | Typical answer |
| --- | --- | --- |
| **Scheduling** | When does the scan run, how often? | Off-peak windows; frequency set by policy, risk and regulation; also after big changes |
| **Operations** | Will it break or disrupt the business? | Notify the operations team; avoid month-end batch jobs; have a contact if something falls over |
| **Performance** | How much load on hosts and links? | Throttle threads, limit bandwidth; agents avoid network load |
| **Sensitivity levels** | How aggressive should the checks be? | Fragile systems (OT, old printers, medical devices) get safe or passive checks only; "dangerous" plugins off in production |
| **Segmentation** | Can the scanner reach every zone? | Place a scanner in each segment, or open firewall rules for the scanner only; otherwise you get blind spots |
| **Regulatory requirements** | Does a law or standard set the rules? | PCI DSS, for example, sets the frequency and who may run external scans |

**Sensitivity** has a second meaning on the exam: how sensitive the *data* on the target is. Highly
sensitive systems may need tighter scan windows, approved scanner accounts and extra care with the results,
which are themselves a sensitive document (a map of your weaknesses).

### Scan types (CySA+ 2.1)
| Pair | First option | Second option |
| --- | --- | --- |
| **Internal vs external** | Inside the network: sees what an insider or a foothold would see | From the internet: sees only the exposed attack surface, like an outside attacker |
| **Agent vs agentless** | Software on each host reports inventory and findings; works for laptops that are off the network; little network load | Scanner reaches over the network (or cloud API); nothing to install; misses hosts that are offline or unreachable |
| **Credentialed vs non-credentialed** | Scanner logs in (SSH, Windows account) and reads installed packages and settings: far more accurate, fewer false positives | Sees only what answers on the network (banners, open ports): an attacker's-eye view with more guesses |
| **Passive vs active** | Watches traffic (for example from a SPAN port) and infers software and versions: zero impact, good for OT | Sends probes and checks: complete, but adds load and some risk |

**Discovery scans** come first in a new scope:
- **Mapping scans** find which hosts are alive and how the network is laid out (ping sweeps, ARP scans,
  traceroute). Output: a list and a topology.
- **Device fingerprinting** works out what each host *is*: operating system, device type and service
  versions, from how it answers probes (TCP/IP stack quirks, banners). Nmap's `-O` (OS detection) and
  `-sV` (version detection) do this. By default Nmap checks the 1,000 most common ports per protocol;
  `-p-` scans all 65,535.

**Security baseline scanning** compares settings against a standard rather than hunting CVEs:
- **PCI DSS** (Payment Card Industry Data Security Standard): anyone handling card data must scan.
  External scans must be done by a PCI **Approved Scanning Vendor (ASV)**, with a passing scan at least
  once every three months (requirement 11.3.2); passing means no vulnerabilities above CVSS 3.9 remain.
  Internal scans may be run by qualified internal staff, and v4.x added **authenticated** internal scanning
  (requirement 11.3.1.2).
- **CIS Benchmarks** (Center for Internet Security): consensus-built configuration checklists for operating
  systems, cloud platforms, browsers and network devices. Scanners can check a host against them.
- **ISO 27000 series**: ISO/IEC 27001 is the standard for an information security management system; its
  controls include managing technical vulnerabilities. ISO doesn't name a scanner or frequency; it expects a
  defined, evidenced process.

**Exam trap:** a baseline (compliance) scan answers "is it configured the way our standard says?"; a
vulnerability scan answers "does it have known flaws?". Many tools do both.

## Example: planning a scan for a regional bank
A bank's security team must scan 40 branch networks, an internet-facing online banking site and a
data center that holds card data.

1. **Inventory first.** The IPAM shows 2,300 allocated addresses; the last discovery scan found 2,410 live
   hosts. The 110 extras go on a list for investigation (rogue Wi-Fi bridges? a developer's test VMs?).
2. **External scan** of the online banking site, run by the bank's ASV, because card data is in scope.
   It must pass at least once every three months.
3. **Internal credentialed scans** of servers and workstations, using a dedicated scanner account stored in
   the vault, so the results list exact package versions instead of guesses from banners.
4. **Agents** on teller laptops that travel between branches and are often off VPN at night.
5. **Segmentation:** the card data environment is firewalled, so a scanner appliance sits inside it rather
   than punching holes from the general LAN.
6. **Sensitivity and operations:** the ATM controllers and the HVAC system are fragile; they get a passive
   scan from a SPAN port only. The core banking batch runs from 1 to 4 a.m., so scans of those servers run
   on Sunday afternoon, with the operations on-call warned.
7. **Baseline:** Windows servers are checked against the CIS Benchmark the bank adopted as its standard.

## Practice
1. A scan of a server shows "OpenSSH (version unknown)" and 14 possible vulnerabilities based on its banner.
   What change makes the results more accurate?
2. A team needs to find vulnerable software on sales laptops that rarely connect to the office network.
   Agent or agentless?
3. Discovery found 60 hosts that aren't in IPAM. Which two problems might this reveal?
4. A plant engineer warns that an old PLC crashed during last year's scan. Which scan type and which
   planning consideration apply?
5. Which scan shows what an attacker on the internet can reach before they have any foothold?
6. An auditor asks whether servers match the company's hardening standard. Which kind of scan answers that?

*Answers:* run a credentialed scan, so the scanner logs in and reads the installed package version · agent,
because it reports whenever the laptop has internet access and doesn't need the scanner to reach it · rogue
or shadow-IT devices, and an out-of-date inventory (unknown hosts are unmanaged and unpatched) · a passive scan
(or very low-sensitivity safe checks), driven by sensitivity levels and operations · an external,
non-credentialed scan · a security baseline (configuration compliance) scan, for example against CIS Benchmarks

## Apply it
Build the first two steps of the lifecycle for your own home network and lab (only scan devices you own):
1. **Inventory:** open your router's DHCP client list and write a table: IP, MAC, device name, owner,
   importance (high, medium, low). Add your NixOS laptop and the three lab VMs.
2. **Mapping scan:** `nix shell nixpkgs#nmap -c nmap -sn 192.168.1.0/24` (use your own subnet). Compare the
   live hosts with your table. Anything unknown is your first finding.
3. **Fingerprinting:** from the red VM, run `sudo nmap -O -sV <target-VM-IP>` against the lab target VM.
   Note what it guessed for the OS and each service version.
4. **Credentialed view:** on the target VM itself, run `dpkg -l openssh-server` and compare the exact version
   with what Nmap guessed from the banner. That gap is why credentialed scans exist.

## Bridges
Asset inventory is the same discipline as the IPAM and documentation work in Network+, and the CIS
Benchmark idea will feel familiar from hardening NixOS (sec.attack_surface). In FinTech security, PCI DSS
scanning is part of the daily calendar: the ASV report is something an auditor will ask to see.

## Summary
- The lifecycle: identify, prioritize, remediate, verify, report, then repeat.
- Inventory comes first: IPAM, CSPM, agents and discovery scans show what exists; source code review finds flaws before deployment.
- Plan scans around scheduling, operations, performance, sensitivity, segmentation and regulation.
- Know the pairs: internal/external, agent/agentless, credentialed/non-credentialed, passive/active; discovery = mapping plus fingerprinting.
- Baseline scans check configuration against PCI DSS, CIS Benchmarks or ISO 27001 controls; PCI external scans need an ASV and a passing result at least every three months.
