---
id: lesson.sec_fundamentals.part1
topic: sec.fundamentals
part: 1
title: "Security concepts and controls: CIA, AAA, Zero Trust and control types"
est_minutes: 35
objectives: [cert.comptia_security_plus:1.1]
sources:
  - https://www.comptia.org/en/certifications/security/v8/
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://csrc.nist.gov/pubs/sp/800/207/final
---

## Learn
You scored well on security basics, so this part tightens the vocabulary to the way Security+ SY0-801
objective 1.1 tests it. The exam gives you a short scenario and asks you to name the concept, category or type
behind it. Most wrong answers come from mixing up two words that are close in meaning.

### Defense in depth
**Defense in depth** means layering independent controls so that when one fails, another still stands. Think
of a bank branch: a guard at the door, cameras, a teller who checks ID, a dual-control vault and an audit at
the end of the day. No single layer is perfect. Breaking in means beating all of them. Everything else in
this part is a layer you can stack.

### CIA: confidentiality, integrity, availability
| Goal | Question it answers | Typical controls | Typical attack |
| --- | --- | --- | --- |
| **Confidentiality** | Can only the right people read it? | Encryption, access control, data masking | Data theft, sniffing |
| **Integrity** | Is it unchanged and accurate? | Hashing, digital signatures, change control, input validation | Tampering, on-path modification |
| **Availability** | Is it there when needed? | Redundancy, backups, patching, DDoS protection | DoS/DDoS, ransomware |

Ransomware is the classic trick question. Its first hit is **availability**: your files are locked. Modern
gangs also steal the data first ("double extortion"), which is a **confidentiality** breach as well.

### AAA: authentication, authorization, accounting
- **Authentication** proves identity: "who are you?". Factors are something you know, have or are, plus
  context such as location. On the exam, *systems* authenticate too: a laptop presents a device certificate,
  a switch port demands 802.1X, a server checks an API key.
- **Authorization** decides what an authenticated identity may do: "what may you touch?". Authorization
  models (role-based, attribute-based and others) live in objective 4.5.
- **Accounting** records what was done, and when: logs, session records, audit trails. A RADIUS
  accounting record that shows a VPN session lasting 3 hours is accounting.

Order matters: you can't authorize someone you haven't authenticated, and accounting only helps if each
action is tied to one identity. Shared accounts break all three.

### Non-repudiation
**Non-repudiation** means a person can't credibly deny an action. A **digital signature** made with a
private key that only they hold is the textbook control. A banking analogy: a wet-ink signature on a
withdrawal slip, but mathematically checkable. Logs help, but an admin who can edit the log weakens it, which
is why signed or write-once logs exist. Note the difference: a hash proves the data didn't change
(integrity); a signature proves *who* sent it (integrity plus authentication plus non-repudiation).

### Zero Trust principles
NIST SP 800-207 (Zero Trust Architecture, August 2020) defines Zero Trust as granting **no implicit trust to
assets or user accounts based only on their network location or ownership**. Being "inside the LAN" earns
nothing. Each request is authenticated and authorized before a session to a resource is set up.

The NIST model splits the work into two planes:
- **Control plane** (decides): the **policy engine** makes the grant or deny decision using identity, device
  health, location and threat intelligence; the **policy administrator** carries it out by setting up or
  tearing down the session. Together they are the **policy decision point (PDP)**. Ideas tested here:
  **adaptive identity** (risk-based checks: a login from a new country triggers extra MFA),
  **policy-driven access control** and **threat scope reduction** (shrink what any one compromise can reach).
- **Data plane** (carries traffic): the **subject** (user or device) reaches the resource only through a
  **policy enforcement point (PEP)**, such as a gateway or proxy that obeys the PDP. Zero Trust removes broad
  **implicit trust zones**. Where one must remain, it is kept as small as possible, right behind the PEP.

Kitchen analogy: in a Zero Trust kitchen the line cook doesn't get into the walk-in freezer just because
they're already in the building. The chef (PDP) decides each time, and the locked freezer door (PEP) enforces
the decision.

### Least privilege
**Least privilege** gives each user, service and process only the access its job needs, and only for as long
as it needs it. Examples: a help-desk role that can reset passwords but not change domain admins; a web
server process that runs as an unprivileged user; just-in-time admin rights that expire after an hour.
Least privilege limits the **blast radius** (how far the damage spreads) of a stolen account, which makes it
a close partner of threat scope reduction.

### Control categories: *who or what* carries out the control
| Category | What it is | Examples |
| --- | --- | --- |
| **Technical (logical)** | Implemented by systems | Firewall rules, encryption, MFA, EDR (endpoint detection and response) |
| **Managerial (administrative)** | Decisions and oversight by management | Risk assessments, security policies, vendor reviews |
| **Operational** | Carried out by people day to day | Security guards, awareness training, change management, log reviews by an analyst |
| **Physical (environmental)** | Tangible protections in the real world | Locks, fences, bollards, badge readers, fire suppression |

The trap: a written policy is **managerial**, but the guard who enforces it is **operational**. Managerial
sets direction; operational is people doing the work.

### Control types: *what the control does*
| Type | Purpose | Examples |
| --- | --- | --- |
| **Preventive** | Stops the event | Firewall deny rule, locked door, MFA |
| **Deterring** (deterrent) | Discourages the attempt but can't stop it | Warning banner, "CCTV in use" sign, visible guard |
| **Detective** | Finds it during or after | IDS (intrusion detection system), log review, motion sensor, CCTV footage review |
| **Corrective** | Fixes it after it happens | Restore from backup, reimage, patching an exploited flaw |
| **Compensating** | An alternative when the normal control isn't possible | Isolating a legacy system that can't be patched |
| **Directive** | Tells people what to do | Policy, acceptable use policy (AUP), "authorized personnel only" sign, SOP |

One control has one **category** and can have more than one **type**. A guard is operational (people) and
can be preventive, deterring and detective at once. Exam questions usually point to one type with a verb:
"discourage" means deterring, "identify" means detective, "restore" means corrective, "instead of" means
compensating.

## Example: auditing a credit union's online banking login
A credit union asks you to map its controls for online banking.

| Control | Category | Type | CIA / AAA / principle |
| --- | --- | --- | --- |
| MFA on member login | Technical | Preventive | Authentication; confidentiality |
| Banner: "Unauthorized access is prosecuted" | Technical | Deterring | — |
| SIEM (security information and event management) alert on 20 failed logins | Technical | Detective | Accounting |
| Board-approved access control policy | Managerial | Directive | Least privilege |
| Teller workstations allowed only the core banking app | Technical | Preventive | Least privilege |
| Old check-imaging server that can't take MFA is put in its own segment behind a jump host | Technical | Compensating | Threat scope reduction |
| Restore of the transaction DB after corruption | Technical | Corrective | Integrity, availability |
| Wire transfers above a limit signed with the officer's private key | Technical | Preventive | Non-repudiation |
| Badge reader on the server room | Physical | Preventive | Confidentiality, availability |
| Staff phishing training | Operational | Preventive (and directive) | — |

Now add Zero Trust: an employee's laptop on the branch LAN still has to pass device-health checks and MFA at
the gateway (PEP) before it reaches the loan system. The PDP raises the bar (adaptive identity) when the same
account logs in at 3 a.m. from a new country. Every row above is one layer of defense in depth.

## Practice
1. A data center adds bollards in front of its glass entrance. Name the category and the main type.
2. An attacker on Wi-Fi changes the amount in a payment request before it reaches the bank. Which CIA goal
   is attacked, and which control would detect it?
3. A PCI-scoped server can't run the required endpoint agent, so the team adds a host firewall rule set and
   extra log monitoring. What control type is this?
4. A user denies sending an email that has a valid S/MIME signature from their key. Which concept defeats the
   denial?
5. In NIST's Zero Trust model, which component makes the allow or deny decision, and which enforces it?
6. A login banner says activity is monitored. A weekly log review is done by an analyst. Give the type of each.

*Answers:* 1. physical, preventive (it can also deter) · 2. integrity; a hash or MAC/signature check (a
detective check on integrity) · 3. compensating · 4. non-repudiation (the digital signature) · 5. the policy
engine (with the policy administrator, the PDP) decides; the policy enforcement point (PEP) enforces ·
6. banner = deterring (and directive); log review = detective (an operational control)

## Apply it
Map the controls on your own NixOS laptop and home network (about 20 minutes):
1. Make a table with columns: control, category, type, CIA goal. Aim for 10 rows.
2. Find real ones: LUKS full-disk encryption (`lsblk -f`), the NixOS firewall
   (`sudo nft list ruleset | head -40`), `sudo` and the `wheel` group (`groups`), your screen lock, the
   router's Wi-Fi WPA2/WPA3 password, backups, NixOS generations you can roll back to (corrective), and
   `journalctl` logs (detective, accounting).
3. Mark one gap where you rely on a **compensating** control or have none. Example: an IoT device that never
   gets updates and should sit on a guest network.
4. Bonus Zero Trust check: what does a device on your home Wi-Fi get just for being on it? Write down one way
   to reduce that implicit trust.

## Bridges
Control categories and types are the same language auditors use in FinTech compliance work (see
sec.network_defense for PCI DSS segmentation). Least privilege and AAA come back in detail in sec.iam, and
change management (part 2) is how controls are kept from quietly breaking.

## Summary
- Defense in depth stacks independent layers; CIA names what each layer protects.
- AAA: authentication (who), authorization (what), accounting (record). Non-repudiation comes from digital signatures.
- Zero Trust (NIST SP 800-207): no implicit trust from network location. The PDP (policy engine plus administrator) decides and the PEP enforces.
- Categories (technical, managerial, operational, physical) say *who* runs a control; types (preventive, deterring, detective, corrective, compensating, directive) say *what* it does.
- Least privilege limits the blast radius; compensating controls stand in when the normal one can't be used.
