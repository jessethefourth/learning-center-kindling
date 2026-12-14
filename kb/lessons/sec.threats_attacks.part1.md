---
id: lesson.sec_threats_attacks.part1
topic: sec.threats_attacks
part: 1
title: "Threats, vulnerabilities and the people behind them"
est_minutes: 35
objectives: [cert.comptia_security_plus:2.1, cert.comptia_security_plus:2.2]
sources:
  - https://www.comptia.org/en-us/certifications/security/v8/
  - https://www.first.org/cvss/v4-0/specification-document
  - https://www.first.org/epss/
  - https://www.cve.org/Resources/Media/Archives/OldWebsite/about/index.html
  - https://www.cisa.gov/known-exploited-vulnerabilities-catalog
---

## Learn
You scored well on security in the skill check, so this part skips "what is malware" and goes straight to
how Security+ SY0-801 expects you to *reason* about threats (objective 2.1) and the people behind them
(objective 2.2). Domain 2.0 is 24% of the exam, the second-largest domain, so it pays to be exact here.

Think of a bank's fraud desk. It doesn't treat every alert the same. It asks: **who** is likely to hit us
(a teenager testing stolen cards, an organized ring, a teller), **how likely** is it, **how bad** would it
be, and **which weakness** would they use? That is the whole of this part.

### Threats: likelihood, impact, feeds and life cycle
A **threat** is a potential cause of harm: an actor, or an event like a flood. Risk thinking uses two dials:
- **Likelihood:** how probable it is that this threat acts on this weakness (exposed to the internet?
  already being exploited somewhere? easy to pull off?).
- **Impact:** how much damage if it does (money, downtime, data exposed, safety, reputation).

**Intelligence sources** tell you which threats are active:

| Source type | Examples | Note |
| --- | --- | --- |
| **OSINT** (open-source intelligence) | Vendor advisories, CISA alerts, security blogs, public breach reports | Free, but noisy and sometimes late |
| **Proprietary / commercial** | Paid threat-intel platforms | Curated, costs money |
| **Information-sharing communities** | ISACs (Information Sharing and Analysis Centers) per industry, e.g. finance | Peers share what hit them |
| **Internal** | Your own SIEM alerts, incident history, honeypots | The most relevant data you have |
| **Dark web** | Forums and markets where stolen data and access are sold | Early warning that your credentials leaked |

A **threat feed** is a machine-readable stream of that intelligence (bad IPs, domains, file hashes) that a
firewall or SIEM (security information and event management system) can ingest automatically. Feeds age
quickly: an IP that was malicious last month may belong to someone innocent today.

**Threat life cycle.** Intelligence itself runs as a cycle: plan what you need to know, collect, process,
analyze, share with the people who act on it, and take feedback. Attacks also have a life cycle
(reconnaissance, initial access, persistence, lateral movement, action on objectives), which is what
frameworks like MITRE ATT&CK map. A threat isn't static; it moves through stages, and defenders get more
chances to catch it the earlier the stage.

### Vulnerabilities: CVE, CVSS and prioritization
A **vulnerability** is a weakness that a threat can exploit. **Vulnerability types** you'll meet across
domain 2: software flaws (injection, buffer overflow), misconfigurations, weak or default credentials,
unpatched or end-of-life systems, zero-days (no patch exists yet), and weak cryptography.

**CVE (Common Vulnerabilities and Exposures)** is the catalog that gives each publicly disclosed
vulnerability one ID, like `CVE-2024-3094`. The program's stated mission is to identify, define and
catalog publicly disclosed cybersecurity vulnerabilities. IDs are assigned by **CNAs** (CVE Numbering
Authorities), such as large vendors. A CVE ID is a *name*, not a score.

**CVSS (Common Vulnerability Scoring System)**, maintained by FIRST, gives the *severity*. Version 4.0
(published November 2023) has four metric groups: **Base** (the flaw itself), **Threat** (is it being
exploited?), **Environmental** (your specific setup) and **Supplemental** (extra context that doesn't change
the score). Base metrics include:

| Metric | Values | The worse value |
| --- | --- | --- |
| Attack Vector (AV) | Network, Adjacent, Local, Physical | Network |
| Attack Complexity (AC) | Low, High | Low |
| Attack Requirements (AT) | None, Present | None |
| Privileges Required (PR) | None, Low, High | None |
| User Interaction (UI) | None, Passive, Active | None |
| Confidentiality/Integrity/Availability impact | High, Low, None (for the vulnerable system and any subsequent systems) | High |

The qualitative scale: **None 0.0, Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0**.
v4.0 names what a score includes: **CVSS-B** is Base only, **CVSS-BT** adds Threat, **CVSS-BE** adds
Environmental, **CVSS-BTE** has all three. Most published scores are CVSS-B, which is why a "9.8" in a
feed may be far less urgent for you.

**Prioritization** means not patching in CVSS order alone. Weigh:
- **Exploitation:** is it known exploited? CISA's **KEV** (Known Exploited Vulnerabilities) catalog lists
  vulnerabilities confirmed exploited in the wild. **EPSS** (Exploit Prediction Scoring System, also from
  FIRST) estimates the probability a CVE will be exploited in the wild in the next 30 days.
- **Exposure:** internet-facing beats internal.
- **Asset value:** the payments server beats the lobby kiosk.
- **Compensating controls:** is the vulnerable service already firewalled off?

### Threat actors (objective 2.2)

| Actor | Typical motivation | Resources / sophistication |
| --- | --- | --- |
| **State-sponsored** (nation-state) | Espionage, political, disruption of rivals | Highest: funded, patient, custom tools; often run **APTs** (advanced persistent threats) |
| **Crime syndicate / organized crime** | Financial, extortion | High: run ransomware as a business, buy access from others |
| **Hacktivist** | Ideological, political | Low to moderate: DDoS, defacement, leaks |
| **Terrorist** | Fear/chaos, ideological | Varies; aims for visible disruption |
| **Insider** | Revenge, financial, sometimes ethical (whistleblowing) | Low skill often needed: they already have access |
| **Accidental / unintentional** | None: a mistake | No intent; misdirected email, misconfigured bucket |
| **Competitor** | Intellectual property, financial advantage | Varies; corporate espionage |
| **Unskilled attacker** (formerly "script kiddie") | Notoriety, general curiosity | Lowest: runs others' tools without understanding them |

**Motivations** on the exam list: financial, influence, intellectual property, notoriety, espionage,
fear/chaos, extortion, general curiosity, revenge, ideological, political and ethical. **Ethical** covers
authorized hackers (penetration testers, bug-bounty researchers) who break in to help, with permission.

**Attributes** used to compare actors:
- **Internal / external:** insiders bypass the perimeter; that is why least privilege and monitoring of
  trusted users matter.
- **Resources / funding:** a nation-state can afford a zero-day; a hacktivist usually can't.
- **Level of sophistication / capability:** from copy-paste tools to custom implants that live in firmware.

Exam tip: match the *motivation in the scenario* to the actor. "Defaced the site with a political message" is
a hacktivist. "Encrypted files and demanded payment" is organized crime. "Quietly exfiltrated design files
for two years" is a state-sponsored APT or a competitor. "Disgruntled admin deleted backups after being
fired" is an insider with revenge.

## Example
Your credit-union employer gets three items on Monday:
1. A feed says `CVE-2024-XXXX` in the VPN appliance has CVSS-B 9.8, is on CISA KEV, and has an EPSS
   probability near the top of the range. The VPN faces the internet.
2. A CVSS-B 9.1 flaw in a reporting tool that runs only on an isolated internal segment, not on KEV, low EPSS.
3. A CVSS-B 6.5 flaw in the online-banking web server, with a public proof-of-concept exploit.

Prioritize: **1 first** (critical, known exploited, exposed, and a VPN is a favorite target of
organized crime and APTs). **3 second**: medium base score, but internet-facing, high asset value and a
working exploit exists, so the likelihood is high. **2 last**: high base score, but the environment
(isolated, low exploitation probability) lowers the real risk. The ordering comes from likelihood times
impact, not from the raw number.

## Practice
1. A vulnerability scores 7.0 under CVSS v4.0. Which qualitative rating is that?
2. What is the difference between a CVE ID and a CVSS score?
3. A group floods a bank's website with traffic after it announces a controversial investment, and posts a
   manifesto. Which actor and which motivation?
4. Which attribute most separates a nation-state actor from an unskilled attacker?
5. A CVSS score labeled CVSS-BTE includes which metric groups?
6. An employee emails a spreadsheet of customer data to the wrong address. Which threat actor category?

*Answers:* High (7.0–8.9) · a CVE ID names the vulnerability; CVSS rates its severity · hacktivist, ideological/political · resources/funding (and with it sophistication) · Base, Threat and Environmental · accidental/unintentional (an insider with no malicious intent)

## Apply it
Prioritize real vulnerabilities on your own NixOS machine:
1. Run `nix-shell -p vulnix --run "vulnix --system"`. vulnix is a NixOS vulnerability scanner that matches
   the packages in your current system against published CVEs.
2. Pick the three highest-scoring results. For each, look up the CVE on nvd.nist.gov, note the CVSS score
   and its vector, then check whether it appears in CISA's KEV catalog and look up its EPSS probability on
   first.org/epss.
3. Re-rank the three using exposure: is the package actually reachable from the network on your laptop, or
   only a library nothing listens with? Write one line per CVE: "patch now", "patch at next rebuild" or
   "accept, because...".
4. Fix by updating your flake inputs and rebuilding, then rerun vulnix to verify.

## Bridges
Fraud teams in banking reason the same way about threat actors: organized rings with resources versus
opportunists, which is why the bridge to payment fraud (fin.fraud_risk) starts here. Prioritizing by
likelihood and impact is the core of vulnerability management (sec.vuln_mgmt), where CVSS and EPSS become
daily tools.

## Summary
- Risk weighs likelihood and impact; intelligence sources (OSINT, commercial, ISACs, internal, dark web) and threat feeds inform likelihood.
- CVE names a vulnerability; CVSS v4.0 rates it (Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0); CVSS-B is base only.
- Prioritize with exploitation (KEV, EPSS), exposure, asset value and compensating controls, not raw score.
- Actors: state-sponsored, organized crime, hacktivist, terrorist, insider, accidental, competitor, unskilled attacker.
- Compare actors by internal/external, resources/funding and sophistication; match scenario motivation to actor.
