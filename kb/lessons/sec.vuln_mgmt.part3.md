---
id: lesson.sec_vuln_mgmt.part3
topic: sec.vuln_mgmt
part: 3
title: "Prioritizing and fixing: CVSS, EPSS, context and remediation"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:2.3, cert.comptia_security_plus:4.3]
sources:
  - https://www.comptia.org/en-us/certifications/cybersecurity-analyst/v4/
  - https://www.first.org/cvss/v3.1/specification-document
  - https://www.first.org/cvss/v4.0/specification-document
  - https://www.first.org/epss/
  - https://www.cisa.gov/known-exploited-vulnerabilities-catalog
  - https://nvd.nist.gov/vuln/detail/CVE-2021-44228
  - https://github.com/nix-community/vulnix
---

## Learn
A real scan returns thousands of findings and the team can fix maybe a hundred this month. Prioritization
decides which hundred. Sorting by the scanner's "Critical" column alone is the classic wrong answer on the
exam: severity is only one input.

Banking analogy: a loan officer doesn't rank applications by loan size alone. They weigh the amount
(impact), the borrower's history (likelihood), the collateral (asset value) and what's already insured
(compensating controls). A vulnerability queue works the same way.

### Prioritization criteria (CySA+ 2.3)
| Criterion | Question |
| --- | --- |
| **Exploitability** | How hard is it to use? Network-reachable, no login, no user click = easy |
| **Active exploitation / threat intelligence** | Is it being exploited in the wild now? (CISA KEV catalog, vendor advisories, threat feeds) |
| **Asset value** | How important is this host or its data? (from the asset inventory) |
| **Impact** | What happens if it's exploited: data theft, tampering, outage, a foothold for more? |
| **Patch/remediation availability** | Is there a fix, or only a workaround? No fix means compensating controls |
| **True/false positives** | A **false positive** is reported but not really present (wasted effort, lost trust). A **true positive** is real |
| **True/false negatives** | A **false negative** is real but missed (the dangerous one: you think you're safe). A **true negative** is correctly absent |

Reduce false positives with credentialed scans and evidence checks; reduce false negatives with
credentialed scans, up-to-date plugins and full coverage (every segment, every asset).

### CVSS: the severity score
**CVSS** (Common Vulnerability Scoring System), run by **FIRST** (Forum of Incident Response and Security
Teams), scores how severe a vulnerability is from 0.0 to 10.0:
None 0.0, **Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0** (the same bands in v3.1 and v4.0).

**CVSS v3.1** has three metric groups: **Base** (the flaw itself, constant), **Temporal** (changes over
time: exploit code maturity, remediation level, report confidence) and **Environmental** (your setting:
modified metrics and how much confidentiality, integrity and availability matter to you).

Base metrics and how to read a vector:

| Metric | Values | Worse for defenders |
| --- | --- | --- |
| AV Attack Vector | Network, Adjacent, Local, Physical | N |
| AC Attack Complexity | Low, High | L |
| PR Privileges Required | None, Low, High | N |
| UI User Interaction | None, Required | N |
| S Scope | Unchanged, Changed | C (the impact escapes into other components, like a VM escape) |
| C / I / A impact | High, Low, None | H |

Log4Shell (CVE-2021-44228) on NVD: `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H` = **10.0**. Read it as:
over the network, easy, no login, no click, impact spreads beyond the vulnerable component, total loss of
confidentiality, integrity and availability.

**CVSS v4.0** renames and adds pieces. Four groups: **Base, Threat** (replaces Temporal; mainly Exploit
Maturity: Attacked, Proof-of-Concept, Unreported), **Environmental** and **Supplemental** (extra context
that doesn't change the score). Base adds **AT** (Attack Requirements: None or Present), splits UI into
None, Passive or Active, and replaces Scope with separate impacts on the **vulnerable system** (VC, VI, VA)
and **subsequent systems** (SC, SI, SA). Scores are labeled by what was used: **CVSS-B** (base only),
**CVSS-BT**, **CVSS-BE**, **CVSS-BTE**. A vector starts `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/...`.

Key exam point: the base score a scanner shows is **generic**. It knows nothing about your network.

### EPSS: the likelihood score
**EPSS** (Exploit Prediction Scoring System, also from FIRST; the CySA+ objective writes it as "First
Exploitability Prediction Scoring System") estimates the **probability, from 0 to 1, that a CVE will be
exploited in the wild in the next 30 days**. New scores are published daily for every CVE, each with a
**percentile** (how it ranks against all other CVEs). CVSS says "how bad if it happens"; EPSS says "how
likely it is to happen soon". Combine them: high CVSS plus high EPSS goes first; high CVSS with a tiny EPSS
can often wait for the normal patch cycle.

The **CISA KEV** (Known Exploited Vulnerabilities) catalog is the strongest signal of all: it lists
vulnerabilities confirmed as exploited in the wild, each with a due date for US federal agencies. If a
finding is on KEV and on an exposed asset, it jumps the queue.

### Context awareness (CySA+ 2.3)
| Context | Meaning | Effect on priority |
| --- | --- | --- |
| **External** | Reachable from the internet | Highest: anyone can try |
| **Internal** | Reachable only inside the network | Lower, but still matters for lateral movement and insiders |
| **Isolated** | Air-gapped or in a closed segment with no route in | Lowest, if the isolation is real (check for USB, vendor laptops, dual-homed hosts) |

### Security+ 4.3 prioritization
- **Severity assessment**: start from CVSS, then adjust for your environment (exposure, asset value,
  compensating controls). That's what CVSS's Environmental group is for.
- **Penetration test report review**: a pen test proves which findings are actually exploitable and how
  they chain together (a "medium" info leak plus a "medium" weak password can equal domain admin). Findings a
  tester exploited go to the top, whatever their individual score.

### Mitigation strategies
| Strategy | What it means |
| --- | --- |
| **Patching and configuration management** | Apply vendor fixes on a schedule, change settings to the approved baseline, and keep both under change control so they don't drift |
| **Secure coding best practices** | For in-house software: input validation, parameterized queries, output encoding, dependency updates; fix the code, not just the server |
| **Attack surface management (ASM)** | Shrink and watch what's exposed: remove unused services, close ports, retire old apps, continuously discover internet-facing assets |
| **Compensating controls** | When you can't fix it (no patch, legacy system), add a different control that reduces the risk: segmentation, a WAF rule, disable the feature, extra monitoring |
| **Exceptions** | A formal, approved, **time-limited** decision not to fix (yet), recorded with the business reason, the risk owner's sign-off, any compensating controls and an expiry date |

**Remediation and verification (Security+):** remediation is the fix; **verification** proves it. CySA+
calls it **validation of remediation**: **rescan** the host (ideally credentialed), confirm the version or
setting changed, retest pen-test findings with the original exploit, and close the ticket only with
evidence. Also check the fix didn't break anything and didn't reopen something else.

## Example: ranking four findings
A credit union's scan produced these. Rank them.

| # | Finding | CVSS | EPSS | KEV | Context |
| --- | --- | --- | --- | --- | --- |
| A | Remote code execution in VPN appliance | 9.8 | 0.94 | Yes | External |
| B | Remote code execution in an internal HR app's library | 9.8 | 0.02 | No | Internal |
| C | Privilege escalation on teller workstations | 7.8 | 0.40 | Yes | Internal, 300 hosts |
| D | Old SMBv1 on a lab PLC with no network route out | 8.1 | 0.15 | No | Isolated |

1. **A first, today**: critical, very likely, known exploited, internet-facing. Patch now; if a patch needs
   a maintenance window, restrict access to the VPN portal in the meantime.
2. **C next**: lower CVSS, but on KEV and on 300 hosts that handle money. Attackers chain privilege
   escalation after phishing.
3. **B**: severe but unlikely and internal. Normal patch cycle; ask developers to update the library (secure
   coding and dependency management).
4. **D**: can't be patched (vendor doesn't support it). File an **exception** with an expiry date, keep it
   isolated (compensating control), and monitor its segment.

After each fix: rescan, attach the evidence, close the ticket.

## Practice
1. Read `CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` in plain words. What severity band is a 7.8?
2. A scanner reports a vulnerability that a credentialed check proves isn't present. What is it called, and
   why does it matter?
3. Two criticals: one with EPSS 0.89, one with EPSS 0.01. Both internal, both on similar servers. Which first?
4. A medical device can't be patched for two years. Name the two things you document and put in place.
5. A pen test report chains two medium findings into full domain compromise. How should their priority change?
6. After a patch, what must happen before the ticket closes?

*Answers:* a local attacker with a low-privilege account, no user click needed, impact contained to that
component, full loss of confidentiality, integrity and availability; 7.8 is High · a false positive; it
wastes remediation time and erodes trust in the scanner · the one with EPSS 0.89, since it is far more likely
to be exploited soon · an exception (time-limited, signed by the risk owner) and compensating controls
(isolation or segmentation, monitoring) · raise both to the top, because they are proven exploitable together
· validation: rescan or retest and confirm the evidence shows the fix

## Apply it
Prioritize your own NixOS machine's findings:
1. Run `nix shell nixpkgs#vulnix -c vulnix --system`. It matches package names and versions against NVD
   CVEs with a simple heuristic, so expect **false positives**: that's part of the exercise.
2. Pick five CVEs it lists. For each, get the EPSS score:
   `curl -s "https://api.first.org/data/v1/epss?cve=CVE-XXXX-XXXXX"`. Look up its CVSS vector on NVD and
   whether it appears in the CISA KEV catalog.
3. Add context: is the package reachable from the network on your laptop, or only a library nothing exposed
   uses? Rank the five and write one line each: fix now, next update, or exception (with a reason).
4. For one false positive, write a vulnix whitelist entry with an `until` date: that's a formal exception
   with an expiry, in miniature.

## Bridges
EPSS and CVSS together are likelihood times impact, the same risk formula as in sec.governance_risk and in a
bank's credit risk models (fin.fraud_risk). Isolated context is daily life in OT security (sec.ot_ics), where
patching a controller may mean stopping a production line.

## Summary
- Prioritize on exploitability, active exploitation, asset value, impact, fix availability and finding accuracy, not CVSS alone.
- CVSS = severity (v3.1: Base, Temporal, Environmental; v4.0: Base, Threat, Environmental, Supplemental); bands Low 0.1–3.9, Medium 4–6.9, High 7–8.9, Critical 9–10.
- EPSS = probability of exploitation in the next 30 days; CISA KEV = confirmed exploited; external beats internal beats isolated.
- Mitigate by patching and config management, secure coding, attack surface management, compensating controls, or a time-limited exception.
- Verify every fix with a rescan or retest before closing; pen test findings that chain go to the top.
