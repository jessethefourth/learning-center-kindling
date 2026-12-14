---
id: lesson.sec_vuln_mgmt.part2
topic: sec.vuln_mgmt
part: 2
title: "Assessment tools and reading their output"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:2.2, cert.comptia_security_plus:4.3]
sources:
  - https://nmap.org/book/man-port-scanning-basics.html
  - https://nmap.org/book/man-port-specification.html
  - https://github.com/projectdiscovery/nuclei
  - https://github.com/aquasecurity/trivy
  - https://github.com/bridgecrewio/checkov
  - https://github.com/prowler-cloud/prowler
  - https://github.com/nccgroup/ScoutSuite
  - https://github.com/redcanaryco/atomic-red-team
  - https://github.com/mitre/caldera
---

## Learn
CySA+ 2.2 names specific tools and expects you to **read their output** and pick the right one for a job.
You won't need every flag. You need to know what each tool is for, what its output looks like, and what
the output does and doesn't prove.

Think of a kitchen's tools: a thermometer, a scale, a pH strip and a fire drill. Each one answers one
question well and the wrong one badly. Nobody checks oil temperature with a scale.

### The tool map
| Category | Tool | What it's for |
| --- | --- | --- |
| **Network scanning and mapping** | **Angry IP Scanner** | Simple cross-platform GUI: ping sweep and a few ports across a range; fast inventory |
| | **Masscan** | Very fast asynchronous port scanner, built to sweep huge ranges (even the whole internet); finds open ports, little detail |
| **Multipurpose** | **Nmap** | Host discovery, port scans, service and version detection (`-sV`), OS fingerprinting (`-O`), plus the NSE scripting engine (`--script`) that can check for specific vulnerabilities |
| | **Metasploit Framework (MSF)** | Exploitation framework: modules for exploits, payloads, auxiliary scanners and post-exploitation; used to *prove* a finding is exploitable |
| | **Maltego** | OSINT (open-source intelligence) link analysis: draws a graph connecting domains, emails, people and IPs through "transforms" |
| | **Recon-ng** | OSINT reconnaissance framework with a module console (it feels like Metasploit); gathers hosts, contacts and credentials leaks into a database |
| **Web application scanners** | **Burp Suite** | Intercepting proxy for manual web testing (Proxy, Repeater, Intruder); the paid edition adds an automated scanner |
| | **ZAP** (Zed Attack Proxy) | Free, open-source intercepting proxy and automated web scanner (spider, passive and active scan); a common DAST tool in pipelines |
| | **Nikto** | Command-line web *server* scanner: dangerous files, default pages, outdated server versions, risky headers; very noisy |
| **Vulnerability scanners** | **Nessus** | Commercial vulnerability scanner with plugins per check; credentialed and compliance (baseline) scans |
| | **OpenVAS** | Open-source full vulnerability scanner (part of Greenbone); similar role to Nessus |
| | **Nuclei** | Fast scanner where each check is a YAML template describing the request and how to match the response; huge community template library |
| **Cloud infrastructure assessment** | **ScoutSuite** | Multi-cloud auditing (AWS, Azure, GCP) through the providers' APIs; produces an HTML report of risky settings |
| | **Prowler** | Cloud security and compliance checks (AWS, Azure, GCP, Kubernetes, M365) mapped to frameworks such as CIS, NIST, PCI DSS and ISO 27001 |
| | **Trivy** | Scans container images, filesystems, Git repos and Kubernetes for CVEs, misconfigurations, secrets and licenses; can produce an SBOM |
| | **Checkov** | Static analysis of infrastructure-as-code (Terraform, CloudFormation, Kubernetes, Helm, Dockerfiles) for misconfigurations *before* deployment |
| **Breach and attack simulation (BAS)** | **Atomic Red Team** | Library of small tests mapped to MITRE ATT&CK techniques; run one and check whether your detections fire |
| | **Caldera** | Automated adversary emulation platform built on ATT&CK, originally from MITRE, with agents that chain techniques together |

**Exam shortcuts:**
- "Scan a /8 as fast as possible" → Masscan. "Which services and versions?" → Nmap `-sV`.
- "Prove it is exploitable" → Metasploit. "Map a company's people and domains" → Maltego or Recon-ng.
- "Intercept and modify a web request" → Burp or ZAP. "Quick check of a web server's files and headers" → Nikto.
- "Is our S3 bucket public / is MFA on root?" → ScoutSuite or Prowler. "Check Terraform before deploy" → Checkov.
  "Scan a container image" → Trivy.
- "Do our SOC detections actually catch technique T1059?" → BAS: Atomic Red Team or Caldera. BAS tests
  **controls and detections**, not missing patches.

### Reading Nmap output
Nmap reports six port states: **open** (a service answers), **closed** (reachable, nothing listening),
**filtered** (a firewall drops the probes, so Nmap can't tell), **unfiltered** (reachable, open or closed
unknown), and the two uncertain combinations **open|filtered** and **closed|filtered**.

```
PORT     STATE    SERVICE  VERSION
22/tcp   open     ssh      OpenSSH 7.4 (protocol 2.0)
80/tcp   open     http     Apache httpd 2.4.6 ((CentOS))
443/tcp  closed   https
3306/tcp open     mysql    MySQL 5.5.68
8080/tcp filtered http-proxy
OS details: Linux 3.10 - 4.11
```
What an analyst takes from it: SSH and a web server are expected; **MySQL on 3306 open** to this scanner
is a finding (databases shouldn't be reachable from user networks); the version numbers are old, so check
them against advisories; 443 closed means no HTTPS, so logins may cross in plain text; 8080 filtered means
a firewall is in the way, not that it's safe. Remember that versions come from **banners**, and Linux
distributions often backport fixes without changing the banner number. That's a classic **false positive**
source, and why a credentialed scan should confirm.

### Reading a vulnerability scanner finding
A Nessus or OpenVAS finding usually has: the name, **severity** (from CVSS), the CVE IDs, the affected
host and port, the **evidence** ("installed version 2.4.6, fixed version 2.4.58"), the **solution**
(upgrade, setting change), and sometimes "exploit available". Your job is to confirm it against the
evidence before you assign it: does the host really run that software, is the version installed or only
advertised, is the vulnerable feature enabled?

### Web scanner output
ZAP and Burp report alerts such as reflected cross-site scripting (XSS), SQL injection, missing
security headers (Content-Security-Policy, HSTS) or cookies without `Secure`/`HttpOnly`. Each alert has a
risk level, a confidence level, the URL and parameter, and the request and response that triggered it.
Low-confidence alerts need manual confirmation in Repeater (Burp) or the request editor (ZAP).

## Example: one target, four tools
A FinTech start-up asks you to assess `app.lab.example` (a lab copy of its payment API) and the AWS account
behind it, with written permission.

1. **Masscan** sweeps the lab's /16 in seconds and finds 12 hosts with 443 open.
2. **Nmap** `-sV -O` on those 12: one host also shows `6379/tcp open redis Redis key-value store 5.0.7`.
   An open Redis without authentication is a serious finding.
3. **Nessus** credentialed scan confirms the Redis version and flags the missing authentication; it also
   lists an OpenSSL CVE that turns out to be a false positive because the distribution backported the fix
   (the package changelog proves it).
4. **ZAP** active scan on the API finds a missing `Strict-Transport-Security` header and one reflected
   parameter; manual retesting confirms the XSS.
5. **Prowler** on the AWS account reports a security group allowing 0.0.0.0/0 on port 6379. That explains
   how Redis was reachable: the root cause is cloud configuration, not the server.
6. Later, the SOC runs an **Atomic Red Team** test for credential dumping to check that EDR raises an alert.

## Practice
1. A scan shows `445/tcp filtered microsoft-ds`. Is SMB safe on that host?
2. Which tool would you use to test whether your SIEM alerts on a specific ATT&CK technique?
3. Developers want misconfigurations in their Terraform caught before anything is deployed. Which tool?
4. You need a list of employees, email formats and related domains for a phishing-awareness exercise. Which
   two tools fit?
5. Nessus flags a critical Apache CVE based on the banner `Apache/2.4.6`, but the server runs RHEL with
   current patches. What is the likely issue, and how do you confirm?
6. Which tool is a fast, template-driven scanner whose checks are written in YAML?

*Answers:* not proven either way: filtered means a firewall dropped the probes, so Nmap can't tell whether
SMB listens behind it · a BAS tool: Atomic Red Team or Caldera · Checkov (Trivy can also scan IaC) · Maltego
and Recon-ng (OSINT) · a probable false positive from a backported fix; confirm with a credentialed scan or
by checking the installed package version and changelog · Nuclei

## Apply it
Read real output from your own lab (red VM against the target VM only) and from Kindling:
1. On the red VM: `sudo nmap -sV -O <target-VM-IP> -oN target.txt`. For every open port write one line:
   expected or not, version, and what you'd check next.
2. On your NixOS laptop, scan Kindling's own dependencies and files:
   `nix shell nixpkgs#trivy -c trivy fs --scanners vuln,secret,misconfig ~/Projects/kindling`.
   Trivy reads the lock files (`backend/uv.lock`, `frontend/package-lock.json`). Note each finding's
   severity, installed version and fixed version.
3. Compare with `make audit`, which Kindling already runs (pip-audit and npm audit). Do the two tools agree?
   If they differ, work out why (different databases, different matching).

## Bridges
Nmap's port states rest on the TCP handshake from Network+ (net.osi_tcpip): filtered means the probe never
got a SYN/ACK or RST back. The cloud tools (Prowler, ScoutSuite) are CSPM in practice, and BAS tools
connect directly to the MITRE ATT&CK work in threat intelligence and incident response.

## Summary
- Mapping: Angry IP Scanner, Masscan. Multipurpose: Nmap, Metasploit, Maltego, Recon-ng.
- Web: Burp and ZAP (intercepting proxies and scanners), Nikto (web server checks).
- Vulnerability scanners: Nessus, OpenVAS, Nuclei (YAML templates). Cloud: ScoutSuite, Prowler, Trivy, Checkov.
- BAS (Atomic Red Team, Caldera) tests whether controls and detections work, mapped to ATT&CK.
- Read output critically: filtered isn't safe, banner versions can mislead, and every finding needs evidence before it becomes a ticket.
