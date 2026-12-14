---
id: lesson.fin_compliance.part2
topic: fin.compliance
part: 2
title: "Compliance in practice: AML programs, SARs, sanctions and PCI DSS assessments"
est_minutes: 40
sources:
  - https://www.law.cornell.edu/cfr/text/31/1020.210
  - https://www.law.cornell.edu/cfr/text/31/1010.230
  - https://www.law.cornell.edu/cfr/text/31/1020.320
  - https://www.fincen.gov/system/files/shared/fr05fe96ra.pdf
  - https://ofac.treasury.gov/specially-designated-nationals-and-blocked-persons-list-sdn-human-readable-lists
  - https://ofac.treasury.gov/faqs/248
  - https://listings.pcisecuritystandards.org/documents/PCI-DSS-v4-0-SAQ-D-Merchant.pdf
  - https://blog.pcisecuritystandards.org/now-is-the-time-for-organizations-to-adopt-the-future-dated-requirements-of-pci-dss-v4-x
---

## Learn
Part 1 gave you the vocabulary: KYC, AML, CTRs, SARs and PCI DSS. This part is about how those rules
actually run inside a bank or FinTech, which is where a security analyst ends up working alongside the
compliance team.

### The AML program: five required pieces
FinCEN's rule for banks (31 CFR 1020.210) says every bank's anti-money-laundering program must include
at least:
1. **Internal controls**: policies, procedures and systems that keep the bank compliant day to day.
2. **Independent testing**: someone other than the people running the program (staff or an outside
   firm) checks that it works.
3. **A designated person**: usually called the BSA officer, responsible for coordinating and monitoring
   compliance.
4. **Training** for the staff who need it.
5. **Customer due diligence (CDD)**: risk-based procedures to understand each customer, build a risk
   profile, monitor for suspicious activity and keep customer information current.

**Kitchen analogy:** this is a food-safety plan. Written procedures (internal controls), a health
inspector who isn't the head chef (independent testing), a kitchen manager who owns it (designated
person), staff food-handler training, and knowing your suppliers (due diligence). Missing any one of
the five fails the inspection, even if the food is fine.

### Beneficial owners: who really owns the company?
When a *company* opens an account, criminals can hide behind layers of shell companies. FinCEN's CDD
rule (31 CFR 1010.230) makes banks identify the company's **beneficial owners** in two ways:
- **Ownership prong:** every individual who owns **25 percent or more** of the company's equity
  (so up to four people).
- **Control prong:** **one** individual with significant responsibility to control or manage it,
  such as the CEO or another senior officer.

A company can therefore have up to five beneficial owners on file, and always at least one (the control
person), even if nobody owns 25%.

### SARs: the mechanics
Under FinCEN's bank SAR rule (31 CFR 1020.320):
| Rule | What it means |
| --- | --- |
| **Threshold** | Transactions involving, or **aggregating** to, at least **$5,000** that the bank knows or suspects are illegal, structured, have no apparent lawful purpose, or use the bank to facilitate crime |
| **Deadline** | No later than **30 calendar days** after the bank first detects facts that may justify a SAR |
| **Extension** | If no suspect has been identified, up to 30 more days to find one, but never more than **60 days** in total |
| **Retention** | Keep a copy of the SAR and its supporting documents for **five years** from filing |
| **Confidentiality** | A SAR, and anything revealing that one exists, is confidential. Don't tell the customer ("tipping off") |

"Aggregating" matters: three related $2,000 transfers add up to $6,000. Monitoring systems look at
patterns, not single transactions.

### Sanctions screening
The US Treasury's **OFAC** (Office of Foreign Assets Control) publishes the **SDN list** (Specially
Designated Nationals and Blocked Persons): people and companies whose assets are blocked and whom US
persons generally may not deal with. Banks screen customers and payments against it.

Names are messy (spellings, transliteration, typos), so screening uses **fuzzy matching**. OFAC's own
free Sanctions List Search tool scores matches from 0 to 100 and lets the user choose a minimum score;
OFAC says it doesn't recommend a cutoff, and each institution sets its own threshold based on its risk.
A low threshold catches more real matches but floods analysts with **false positives**. It's the same
trade-off as tuning an IDS rule.

### PCI DSS: the 12 requirements in six goals
From the PCI DSS v4.0 documents:
| Goal | Requirements |
| --- | --- |
| Build and maintain a secure network and systems | 1 Network security controls · 2 Secure configurations |
| Protect account data | 3 Protect stored account data · 4 Strong cryptography in transit over open, public networks |
| Maintain a vulnerability management program | 5 Anti-malware · 6 Secure systems and software |
| Implement strong access control | 7 Access by business need to know · 8 Identify users and authenticate access · 9 Physical access |
| Regularly monitor and test networks | 10 Log and monitor all access · 11 Test security regularly |
| Maintain an information security policy | 12 Policies and programs |

### How PCI compliance is proven
- **SAQ (Self-Assessment Questionnaire):** the business assesses itself. There are several SAQ types;
  the right one depends on how the business takes cards (for example, fully outsourced e-commerce vs
  a merchant that stores card data). SAQ D is the full one.
- **ROC (Report on Compliance):** a detailed assessment, usually written by a **QSA** (Qualified
  Security Assessor) for larger businesses.
- **AOC (Attestation of Compliance):** the signed declaration that goes with either one.
- Who must use which is decided by the **payment brands and the acquirer** (the merchant's bank), not by
  the merchant.
- **ASV scans:** requirement 11.3.2 calls for external vulnerability scans at least once every three
  months by a PCI-approved scanning vendor.
- **v4.x timing:** 51 of the new requirements in v4.x were "future-dated" best practices that became
  mandatory on **31 March 2025**, so they apply in every assessment now.

## Example: one alert, start to finish
A FinTech's monitoring flags a small business customer, "Blue Plate Catering LLC".
1. **Alert:** over two weeks, twelve incoming transfers from unrelated people, each $400–$900, total
   $7,800, immediately sent on to an overseas account. The account's CDD profile says "local catering,
   mostly card sales". The pattern doesn't fit the profile.
2. **Investigation:** the analyst checks the beneficial ownership record (one owner with 100%, who is
   also the control person), screens the overseas recipient against the SDN list (a 92-score match to a
   similar name, which turns out to have a different country and date of birth, so it's a false
   positive), and reviews login history (new device, new IP region the day the pattern started).
3. **Decision:** the activity aggregates above $5,000, has no clear business purpose, and the takeover
   signs suggest the account may be used as a "money mule". The BSA officer decides to file.
4. **Clock:** detection was 3 March, so the SAR is due by 2 April (30 days). The case file is kept for
   five years.
5. **What the customer hears:** nothing about the SAR. The security team separately handles the
   suspected account takeover: reset credentials and review MFA.

## Practice
1. Name the five minimum pieces of a bank AML program.
2. A company is owned 40% by Ana, 35% by Ben and 25% by Carla, and run by CEO Dev, who owns nothing.
   Who are its beneficial owners?
3. A bank first detects suspicious facts on 1 June and has identified the suspect. What's the latest
   day it can file the SAR?
4. Your sanctions screening threshold is set very low and analysts drown in alerts. What's the
   trade-off if you raise it?
5. Which PCI DSS requirement number covers logging and monitoring?
6. A small online shop that fully outsources its payment page asks whether it needs a QSA. Who decides?

*Answers:* internal controls, independent testing, a designated BSA officer, training, customer due diligence ·
Ana, Ben and Carla (ownership prong, each 25% or more) plus one control person, Dev · 1 July (30 calendar days) ·
fewer false positives, but a higher chance of missing a real match with an unusual spelling · requirement 10 ·
the payment brands and its acquirer; small merchants like this usually self-assess with an SAQ.

## Apply it
Open OFAC's free Sanctions List Search (linked from ofac.treasury.gov, "Sanctions List Search Tool").
1. Search a common surname (for example "Garcia") with the minimum name score at 100, then at 90,
   then at 80. Write down how many results each setting returns.
2. Open one result and note what details besides the name are listed (dates of birth, addresses,
   ID numbers, program tags).
3. Write three sentences: which threshold you'd pick for a small FinTech and why, and which extra
   details you'd use to clear a false positive.

This is the same tuning decision you'll make for SIEM alerts in CySA+.

## Bridges
Sanctions screening and transaction monitoring are detection engineering: the same precision vs recall
trade-off you meet in IDS tuning (sec.network_defense) and in ML classifiers (ai.ml_basics). PCI DSS
requirements 1, 8, 10 and 11 map almost one-to-one onto Security+ controls, which is why FinTech
security roles ask for both (bridge.payment_security).

## Summary
- A bank AML program needs five pieces: internal controls, independent testing, a BSA officer, training and CDD.
- Beneficial owners: everyone with 25% or more, plus one control person.
- SARs: $5,000 aggregate threshold for banks, 30 days (60 max without a suspect), keep five years, never tip off.
- Sanctions screening uses fuzzy matching against OFAC's SDN list; thresholds trade false positives for missed matches.
- PCI DSS has 12 requirements in six goals; compliance is proven with an SAQ or a QSA's ROC plus an AOC, and quarterly ASV scans.
