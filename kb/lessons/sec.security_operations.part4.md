---
id: lesson.sec_security_operations.part4
topic: sec.security_operations
part: 4
title: "Threat intelligence, threat hunting and automating the SOC"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:1.4, cert.comptia_cysa_plus:1.5, cert.comptia_security_plus:4.6]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/68b1eae88e5011f08868a275d699e612
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://attack.mitre.org/
  - https://attack.mitre.org/tactics/enterprise/
  - https://github.com/mitre-attack/attack-navigator
  - https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html
  - https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats
  - https://www.first.org/tlp/
  - https://oasis-open.github.io/cti-documentation/
  - https://www.cisa.gov/topics/cyber-threats-and-advisories/information-sharing/automated-indicator-sharing-ais
  - https://www.misp-project.org/
  - https://www.cisa.gov/resources-tools/resources/federal-government-cybersecurity-incident-and-vulnerability-response-playbooks
---

## Learn
Parts 1–3 were reactive: an alert fires, you investigate. This part covers getting ahead of the attacker
(**threat intelligence** and **threat hunting**) and making the SOC faster and more consistent
(**standardization and automation**).

**Analogy (banking):** fraud teams share mule account numbers between banks (intelligence), go looking
through yesterday's transactions for a pattern nobody alerted on (hunting), and freeze a card automatically
when a rule fires, while a person approves the account closure (automation with a guardrail).

### Threat actors and TTPs (CySA+ 1.4)
- **APT** (advanced persistent threat): well-resourced, often state-linked, patient, aims for long-term
  access. Expect custom tools, living off the land and slow, quiet movement.
- **Insider threat:** a current or former employee, contractor or partner with legitimate access, either
  malicious or careless. Hard to catch with perimeter tools; UEBA and access reviews help.
- **TTPs** (tactics, techniques and procedures): *tactic* = the goal (credential access), *technique* = how
  (OS credential dumping), *procedure* = the specific way one group does it (a named tool against LSASS memory).
- **MITRE ATT&CK:** a public knowledge base of adversary tactics and techniques from real-world observation.
  The Enterprise matrix (ATT&CK v20.1) has 15 tactics, from Reconnaissance (TA0043) and Resource Development
  through Initial Access, Execution, Persistence, Privilege Escalation, Stealth (TA0005), Defense Impairment
  (TA0112), Credential Access, Discovery, Lateral Movement, Collection, Command and Control and Exfiltration, to
  Impact (TA0040). Older study material shows 14, with a single "Defense Evasion" tactic in place of Stealth and
  Defense Impairment. Techniques have IDs
  such as T1059 (Command and Scripting Interpreter).
- **Heat maps:** color each ATT&CK technique by a value, for example "how many of our detections cover it" or
  "how often threat groups targeting banks use it". MITRE's ATT&CK Navigator does this. Cold cells on
  techniques your adversaries use are your hunting and detection backlog.
- **Pyramid of Pain** (David Bianco, 2013): how much it hurts the attacker when you detect and deny each
  indicator type, bottom to top: **hash values, IP addresses, domain names, network/host artifacts, tools,
  TTPs**. Hashes are trivial for an attacker to change; TTPs are their habits and the most painful to change.
  So detections built on behavior last longer than blocklists.
- **Attribution:** naming who is behind an attack. It's hard (shared tools, false flags), often low-confidence,
  and less important to a SOC than knowing *what to detect*.

### Judging intelligence (CySA+ 1.4)
**Confidence-level impacts:** intelligence is only useful if it's
- **Timely:** an IP list from last year is mostly reassigned addresses by now;
- **Relevant:** a campaign against Asian telecoms matters less to a Pennsylvania credit union than one against US banks;
- **Accurate:** confirmed by more than one source, few false positives.
Low confidence in any of the three = use for hunting leads, not automatic blocking.

**Collection methods and sources:**
- **OSINT** (open-source intelligence): public feeds, vendor blogs, CISA advisories, social media, paste sites.
- **Closed-source:** paid vendor feeds, government or law-enforcement briefings, dark-web monitoring services.
- **Sharing:** ISACs (information sharing and analysis centers: industry groups, for example one for financial services),
  MISP communities, CISA's AIS (Automated Indicator Sharing). Formats: **STIX** (describes threat data) carried
  over **TAXII** (the transport), both OASIS standards. **TLP** (Traffic Light Protocol 2.0, FIRST) labels how far you can share:
  TLP:RED (named recipients only), TLP:AMBER+STRICT (your organization only), TLP:AMBER (your organization and its
  clients who need to know), TLP:GREEN (your community), TLP:CLEAR (no limit).

### IoCs, threat modeling and deception (CySA+ 1.4)
- **IoC life cycle:** **collection** (from feeds, incidents, sandboxes) → **analysis** (dedupe, check
  relevance and age, enrich) → **application/usage** (SIEM watchlists, firewall/DNS blocks, EDR custom
  detections, retro-hunting in old logs).
- **IoC types:** **atomic** = a single value that stands alone (an IP, a domain, a hash, an email address);
  **behavioral** = a pattern of activity (Office spawning PowerShell that then makes an outbound connection).
  Atomic is easy to deploy and easy to evade; behavioral is harder to build and harder to evade.
- **Threat modeling with STRIDE** (from Microsoft): each letter is a threat and the property it breaks:
  **S**poofing (authentication), **T**ampering (integrity), **R**epudiation (non-repudiation: "I never did
  that"), **I**nformation disclosure (confidentiality), **D**enial of service (availability), **E**levation of
  privilege (authorization).
- **Threat mapping:** mapping intel, detections and past incidents onto a framework (usually ATT&CK) to show
  coverage and gaps. The heat map is the output.
- **Cyber deception:** honeypots (fake systems), honeynets, honeytokens/canary tokens (fake credentials,
  documents or AWS keys that alert when touched). Any interaction is suspicious by definition, so the alerts
  are high-fidelity.
- **Threat hunting:** proactive, hypothesis-driven search for threats that didn't trigger alerts. Example
  hypothesis: "If an APT is in our network, it would use `rundll32.exe` with network connections (ATT&CK
  T1218.011). Search EDR data for the last 30 days." Findings become new detections.

### Efficiency and process improvement (CySA+ 1.5)
- **Standardize processes:** **playbooks** (the high-level decision flow for an incident type: phishing,
  ransomware) and **runbooks** (step-by-step technical instructions for one task: "isolate a host in EDR").
  They make **team coordination** work across shifts and new hires: everyone does the same steps and records the same fields.
- **Streamline operations:**
  - **SOAR** (security orchestration, automation and response): runs playbooks across tools through their
    APIs, such as enrichment, ticket creation and containment, with an analyst approving risky steps.
  - **IaC** (infrastructure as code): servers, networks and detection rules defined in version-controlled
    files, so builds are repeatable, reviewed and quick to redeploy. NixOS is IaC for one machine.
  - **Data enrichment:** add context automatically (asset owner, criticality, user's department, IP
    reputation, geo) so the analyst doesn't look it up by hand. **Rule/alert tuning** and **dashboard creation**
    are listed here too: fewer, richer alerts and views that answer the team's real questions.
- **Technology and tool integration:** **APIs** (one tool calls another on request: the SOAR asks the EDR to
  isolate a host); **webhooks** (a tool pushes an HTTP message when an event happens: a new alert posts to
  the SOAR or chat); **plug-ins** (add-ons that extend a platform, like a SIEM app for a new log source).

### Automation and orchestration (Security+ 4.6)
| Group | Items | Notes |
| --- | --- | --- |
| **Use cases** | User provisioning, resource provisioning, desired state management, anomaly detection, ticket management | Joiner/leaver accounts created and disabled from HR records; VMs built from templates; configuration drift corrected automatically (a declarative NixOS config is desired state management); tickets opened, enriched and closed by rules |
| **AI capabilities** | Agentic, chatbot, predictive analysis, AI-augmented baselines | Agentic AI takes multi-step actions with tools (triage an alert end to end); chatbots answer analysts' or users' questions; predictive analysis forecasts likely problems; AI-augmented baselines learn "normal" per user or host for anomaly detection |
| **Intended outcomes** | Efficiency/time saving, enforcing baselines, continuous improvements, productivity improvements, reduced downtime, increased proactivity | The machine does the repetitive work; people do the judgment |
| **Considerations** | Guardrails, automation logic, process engineering, complexity, financial, process risks, deployment | **Guardrails:** limits and approval steps (never auto-disable the CEO's account or delete data without a human). **Automation logic:** bad logic runs wrong at machine speed. **Process engineering:** fix the manual process first, then automate it. **Complexity:** more moving parts, harder to troubleshoot. **Financial:** licenses and engineering time. **Process risks:** a **single point of failure** (the automation server, or the one engineer who understands it) and **technical debt** (old scripts nobody maintains). **Deployment:** test in staging, roll out gradually, keep a rollback. |
| **SecOps** | CI/CD | Continuous integration and continuous deployment pipelines run security checks (code scans, dependency audits, tests) on every change before it ships |
| **Workflows** | Automation, integrations | Chains of automated steps joined by integrations (APIs, webhooks) between tools |

## Example: a phishing playbook in a SOAR
Trigger: a user reports a suspicious email (a webhook from the "Report phish" button).
1. **Enrich (automatic):** extract URLs, attachments and sender; check URL and domain reputation, WHOIS age
   and the attachment hash in the intel platform; look up the user's role.
2. **Decide (automatic logic):** if any indicator is known-bad with high confidence, continue; otherwise open
   a ticket for an analyst.
3. **Contain (automatic, with guardrail):** search all mailboxes for the same message and quarantine copies;
   block the domain at the proxy. **Disabling an account requires analyst approval.**
4. **Hunt:** search proxy logs for anyone who clicked the URL in the past 7 days.
5. **Close:** ticket updated with every step and timestamp; new indicators shared to MISP with TLP:AMBER.
Time per report falls from about 20 minutes of copy-paste to an analyst review of the results, and every
report is handled the same way.

## Practice
1. Order these from least to most painful for an attacker to change: domain names, TTPs, hash values, tools.
2. An indicator feed from 14 months ago lists 5,000 IPs. Which confidence factor is weakest?
3. "Office spawns PowerShell which connects outbound": atomic or behavioral IoC?
4. A user claims they never approved a funds transfer, and the app has no logs to prove otherwise. Which STRIDE threat?
5. The SOC's SOAR auto-disables accounts after five failed logins and locks out the whole executive team during a password-spray attack. Which Security+ 4.6 consideration was missing?
6. Which integration pushes an HTTP message to another tool the moment an event happens: API polling or a webhook?

*Answers:* hash values, domain names, tools, TTPs · timeliness · behavioral · repudiation · guardrails (and process risk: automation logic acting at machine speed) · a webhook.

## Apply it
1. Open the ATT&CK Navigator (mitre-attack.github.io/attack-navigator), create an Enterprise layer, and color
   the techniques you could detect on your NixOS machine with what you have (journald, sudo logs, `ss`). That's
   your personal heat map; the uncolored techniques are your hunting backlog.
2. Write one hunting hypothesis for your own machine (for example "a new systemd service would show
   persistence") and test it: `systemctl list-unit-files --state=enabled` compared with your `configuration.nix`.
   Anything enabled that your config doesn't declare is drift, and your Nix config is the desired state.
3. Sketch a five-step playbook for "Kindling's `make audit` reports a vulnerable dependency": trigger, enrich,
   decide, act, close. Mark which steps you'd automate and which need a human.

## Bridges
Your NixOS config is infrastructure as code and desired state management in practice (`linux.nix_basics`). Using
AI agents in the SOC connects to `ai.prompting_agents` and `ai.ai_security`: agentic automation needs the same
guardrails as any other automation. Playbooks and lessons learned flow on into `sec.incident_response` and
`sec.reporting_communication`.

## Summary
- ATT&CK maps tactics (goals) and techniques (methods); heat maps show detection coverage; Pyramid of Pain says detect TTPs, not just hashes.
- Judge intel by timeliness, relevance and accuracy; share with STIX/TAXII under TLP labels; atomic vs behavioral IoCs.
- STRIDE = spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege.
- Standardize with playbooks/runbooks; streamline with SOAR, IaC and enrichment; integrate via APIs, webhooks and plug-ins.
- Security+ 4.6: automate provisioning, desired state and tickets, but plan guardrails, complexity, cost, single points of failure and technical debt.
