---
id: lesson.sec_reporting_communication.part1
topic: sec.reporting_communication
part: 1
title: "Vulnerability management reporting and communication"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:4.1]
sources:
  - https://www.first.org/cvss/v4-0/specification-document
  - https://www.first.org/epss/
  - https://www.cisa.gov/known-exploited-vulnerabilities-catalog
  - https://cisa.gov/sites/default/files/2024-08/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf
---

## Learn
A vulnerability scanner can produce 40,000 findings in an afternoon. None of them get fixed until the
right person understands which ones matter, agrees to fix them, and has the time to do it. CySA+ 4.1 is
about that translation: from raw scan data to reports, plans and numbers that people act on.

Analogy: a health inspector's report for a restaurant. The inspector doesn't hand the owner a list of
every speck of dust. They give a scorecard, rank the critical violations (raw chicken above
ready-to-eat food), set deadlines for each, and come back to check. The cook, the manager and the owner
each need a different part of that report.

### Vulnerability scan reports
A scan report lists each finding with: the affected host or asset, the vulnerability (usually a CVE,
Common Vulnerabilities and Exposures, ID), its severity, evidence (the banner, version or response that
triggered it), and a recommended fix. Analysts add value by:
- **Validating:** removing false positives (a backported patch the scanner can't see), and noting
  false negatives (hosts the scan couldn't log in to).
- **Prioritizing with more than one signal:**
  - **CVSS** (Common Vulnerability Scoring System) v4.0 has Base, Threat, Environmental and Supplemental
    metric groups. Its rating scale: None 0.0, Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9,
    Critical 9.0–10.0. A Base score alone ignores your environment.
  - **EPSS** (Exploit Prediction Scoring System, from FIRST): the probability, 0 to 1, that a CVE will
    be exploited in the wild in the next 30 days, updated daily.
  - **CISA KEV** (Known Exploited Vulnerabilities) catalog: CVEs confirmed exploited in the wild.
  - **Asset context:** internet-facing? holds regulated data? compensating controls in place?
- **Grouping:** one missing cumulative patch may close 300 findings. Report "deploy update X to 120
  servers", not 300 lines.

### Compliance findings
Some findings matter because a standard or regulation requires them, regardless of exploitability: for
example a PCI DSS (Payment Card Industry Data Security Standard) requirement for passing external scans,
or a CIS (Center for Internet Security) Benchmark configuration check. Compliance findings carry
deadlines and audit consequences, so they're reported separately with the requirement they map to.
A low-severity finding can still be a compliance failure.

### Risk scorecards
A **risk scorecard** summarizes risk per business unit, system or vendor in a few colored measures
(open criticals, overdue items, patch compliance %, trend arrows). It lets an executive compare
"Finance is green, Manufacturing is red" in seconds. Keep the method consistent month to month or the
trend means nothing.

### Action plans
Each prioritized finding gets an owner, a deadline and an action, chosen from:
- **Patching:** the default fix.
- **Configuration management:** change a setting (disable SMBv1, enforce TLS 1.2+), ideally in
  configuration-as-code so it stays fixed.
- **Compensating controls:** when you can't patch, reduce risk another way: segment the host, add a WAF
  (web application firewall) rule, restrict access, increase monitoring.
- **Awareness, education and training:** when the root cause is people or process (admins deploying
  default passwords).
- **Changing business requirements:** sometimes the fix is retiring the service or changing how it's used.
- **Risk acceptance / exception:** a documented, time-limited decision by someone with authority.

### Inhibitors to remediation
CySA+ expects you to recognize why fixes stall and how to report them honestly:
- **MOU** (memorandum of understanding) and **SLA** (service-level agreement) terms: a vendor-managed
  system you're not allowed to touch, or uptime commitments that leave no maintenance window.
- **Organizational governance:** change advisory board (CAB) schedules and approvals.
- **Business process interruption:** the patch needs a reboot on a 24/7 production line.
- **Degrading functionality:** the fix breaks a feature the business relies on.
- **Legacy systems:** end of life, no patches will ever come.
- **Proprietary systems:** only the vendor can patch, on their schedule (medical devices, ICS).

The report should name the inhibitor and propose a compensating control, not just mark it "red".

### Stakeholder identification and communication
Tailor the same data to each audience:

| Stakeholder | Wants | Give them |
|---|---|---|
| Executives / board | Business risk, trend, cost | Scorecard, top risks, decisions needed |
| System owners / IT ops | What to fix, where, by when | Asset-level list, fix steps, deadlines |
| Compliance / audit | Evidence of control | Findings mapped to requirements, exceptions |
| Developers | Which code and library | CVE, affected package and version, fix version |
| Vendors / third parties | What they must patch | Specific findings and contractual deadlines |

### Metrics and KPIs
A **metric** is any measurement; a **KPI** (key performance indicator) is the handful you manage to.
- **Trends:** open findings by severity over time; are we gaining or losing?
- **Top 10:** most common vulnerabilities, most vulnerable assets, worst-performing teams.
- **Critical vulnerabilities and zero-days:** count, exposure, and time to mitigate.
- **SLOs** (service-level objectives): fix targets by severity, such as "criticals in 15 days"; report the
  percentage met. (Your organization sets these numbers; there's no universal standard.)
- **Mean time to remediate (MTTR):** average time from discovery to verified fix.
- **Scan coverage:** percentage of assets scanned (and authenticated) on schedule. Unscanned assets are
  invisible risk.

## Example: one month's report, three audiences
The monthly scan finds 6,200 findings across 900 assets.
1. **Validate and group:** 400 false positives removed (backported Linux kernel patches). The rest
   collapse into 140 distinct fixes.
2. **Prioritize:** 9 CVEs are in CISA KEV; 4 of those are on internet-facing servers. One CVSS 9.8
   finding has an EPSS of 0.01 and sits on an isolated lab host; it ranks below a CVSS 7.5 KEV item on the
   VPN gateway.
3. **Inhibitor:** the KEV item on a building-control server can't be patched (proprietary, vendor
   updates quarterly). Action plan: move it to an isolated VLAN, block internet access, alert on any new
   connection, vendor ticket opened, exception expires in 90 days.
4. **Executive summary:** "Critical exposure down 30% from last month. 4 internet-facing exploited
   vulnerabilities fixed within 5 days. One exception approved with compensating controls. Decision
   needed: funding to replace two end-of-life file servers."
5. **IT ops list:** the 140 fixes by owner and due date. **Audit:** PCI-scope findings and their status.

## Practice
1. A CVSS 9.8 finding has an EPSS of 0.02; a CVSS 7.5 finding is listed in CISA KEV on an internet-facing
   VPN. Which is likelier to be fixed first by a mature program, and why?
2. A hospital's infusion pumps can only be patched by the manufacturer. Which inhibitor is this, and give
   one compensating control.
3. What's the difference between a metric and a KPI?
4. The board asks "are we getting better?" Which metric type answers this best?
5. A finding is CVSS 3.1 but fails a PCI DSS requirement. Can you deprioritize it as "low"?
6. Name two things a system owner needs in their version of the report that the board doesn't.

*Answers:* 1. The KEV item: it's confirmed exploited and exposed, while the 9.8 has a low chance of
exploitation · 2. Proprietary system (vendor-controlled); segmentation, access restriction or extra
monitoring · 3. A KPI is a metric chosen as a key target the team manages to · 4. A trend over time
(open criticals, MTTR, SLO compliance) · 5. No: compliance findings carry their own deadline and audit
consequence · 6. Specific hosts, fix steps, deadlines, the CVE and fix version (any two).

## Apply it
Build a mini vulnerability report for your own NixOS machine:
1. Run `nix run nixpkgs#vulnix -- --system` (vulnix checks your system's packages against the NVD, the
   National Vulnerability Database). If you'd rather not, list `nixos-version` and look up a few of your
   main packages' recent CVEs on nvd.nist.gov.
2. Pick the five most interesting findings. For each, look up its CVSS score and check whether it's in the
   CISA KEV catalog and what its EPSS score is (first.org/epss).
3. Write a half-page report with a three-line executive summary, a prioritized table (finding, CVSS, EPSS,
   KEV yes/no, action, deadline) and one inhibitor (for example "waiting for the fix to reach my NixOS
   channel"), with your compensating control.

## Bridges
Writing for executives is like a bank's monthly risk report to its board: a few trends and decisions,
with the detail in the appendix. This builds on Vulnerability management (sec.vuln_mgmt), and the next
part applies the same audience thinking to incidents from Incident response (sec.incident_response).

## Summary
- Validate, group and prioritize scan findings with CVSS, EPSS, CISA KEV and asset context.
- Report compliance findings separately; low severity can still mean an audit failure.
- Action plans assign owner, deadline and fix: patch, config change, compensating control, training or a time-limited exception.
- Name inhibitors (MOU/SLA, governance, business interruption, degraded functionality, legacy, proprietary) and propose mitigations.
- Tailor reports to each stakeholder and track trends, top 10s, SLO compliance and mean time to remediate.
