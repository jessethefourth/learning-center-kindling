---
id: lesson.sec_governance_risk.part2
topic: sec.governance_risk
part: 2
title: "Risk management: identify, analyze, treat and track"
est_minutes: 40
objectives: [cert.comptia_security_plus:5.2]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://csrc.nist.gov/pubs/sp/800/30/r1/final
  - https://www.law.cornell.edu/cfr/text/16/314.4
  - https://www.pcisecuritystandards.org/standards/pci-dss/
---

## Learn
Risk management is how an organization decides where security money goes. It never reaches zero risk; it
gets risk down to a level leadership has agreed to live with. The guide most frameworks lean on is
**NIST SP 800-30 Rev. 1**, *Guide for Conducting Risk Assessments* (2012).

You have seen this logic in banking. A lender can't refuse every loan, so it prices risk: **expected loss =
probability of default x loss given default x exposure**. Security's quantitative formula is the same idea
with different names, and the bank's "credit risk appetite" statement is exactly what Security+ calls
**risk appetite**.

### 1. Risk identification
- **Asset identification:** you can't protect what you haven't listed. Inventory hardware, software, data
  and processes, and give each a value (what it would cost to replace, or to lose).
- **Stakeholder ownership:** every asset and every risk gets a named **owner**, a business person
  accountable for the decision (the head of payments owns "payment API outage" risk, not the sysadmin).

### 2. Risk assessment
- **Scoring:** rate each risk, often likelihood (1–5) x impact (1–5) = a score from 1 to 25, shown on a
  **heat map**.
- **Categorization:** group risks (operational, technical, compliance, third-party, financial) and label
  them (low, medium, high, critical) so the right team and the right approval level handle them.

### 3. Risk analysis
Each risk is described by its **impact** (how bad), **likelihood/probability** (how often), its **owner**
and the **current mitigations** already in place (what's left after them is what you analyze).

**Qualitative analysis** uses ranks and words (low/medium/high). It's fast and works when you lack data,
but it's subjective. **Quantitative analysis** uses money and numbers:

| Term | Meaning | Formula |
| --- | --- | --- |
| **AV** (asset value) | What the asset is worth | |
| **EF** (exposure factor) | Fraction of the asset lost in one event (0–100%) | |
| **SLE** (single loss expectancy) | Cost of one event | SLE = AV x EF |
| **ARO** (annualized rate of occurrence) | Expected events per year (once every 4 years = 0.25) | |
| **ALE** (annualized loss expectancy) | Expected cost per year | ALE = SLE x ARO |

A control is worth buying if **ALE before − ALE after − yearly cost of the control > 0**. That's the
security version of "does the reduction in expected credit loss pay for the extra underwriting?"

### 4. Risk treatment
| Treatment | What it means | FinTech example |
| --- | --- | --- |
| **Mitigate** (reduce) | Add controls to cut likelihood or impact | MFA on admin accounts, encryption, monitoring |
| **Transfer** (share) | Shift the financial impact to someone else | Cyber insurance; a contract that makes a processor liable |
| **Avoid** | Stop the activity that creates the risk | Don't store card numbers at all; use a processor's tokens |
| **Accept** | Knowingly live with it, documented and signed by the owner | A legacy report server with low data value, accepted until it's retired |

Transferring risk moves the **money**, never the **accountability**: if a vendor leaks your customers'
data, regulators and customers still come to you.

### 5. Business-level considerations
- **BIA (business impact analysis):** finds the critical business processes and what an outage costs over
  time. It produces the recovery targets: **RTO** (recovery time objective: how fast a system must be back),
  **RPO** (recovery point objective: how much data, measured in time, you can lose) and **MTD** (maximum
  tolerable downtime before the damage is unrecoverable).
- **Risk appetite:** how much risk leadership is willing to pursue for its goals (expansionary,
  conservative or neutral). **Risk tolerance** is the acceptable variation around it for a specific risk.
- **Inherent vs residual risk:** inherent risk is the risk before controls; **residual risk** is what
  remains after them. Residual risk must fall within appetite, or more treatment is needed.
- **Stakeholder involvement and management oversight:** business owners take part in rating and decide on
  treatment; senior management and the board oversee the program. The GLBA Safeguards Rule, for example,
  requires a **written** risk assessment and a written report to the board at least once a year.
- **Regulatory and legal:** some risks can't be accepted at all, because a law or contract forbids it
  (you can't "accept" storing card security codes after authorization under PCI DSS).

### 6. The risk register
The **risk register** is the living list of every risk: ID, description, owner, likelihood, impact, score,
current controls, treatment, residual risk and due date. It serves **communication** (everyone, from engineer
to board, sees the same list) and **reviews** (scheduled re-scoring, at least yearly and after big changes or
incidents). A **key risk indicator (KRI)** can trigger an early review, for example "unpatched critical
vulnerabilities older than 30 days".

## Example
Keystone Pay's account managers carry laptops that hold exports of merchant and customer data.
1. **Identify:** asset = sales laptops and the data on them; owner = VP of sales.
2. **Analyze (quantitative):** a lost laptop's data exposure (breach notification, legal, fraud monitoring)
   is valued at AV = $250,000. Without encryption, one loss exposes most of it: EF = 40%.
   - SLE = $250,000 x 0.40 = **$100,000**
   - History: about one laptop lost every two years, so ARO = 0.5.
   - ALE = $100,000 x 0.5 = **$50,000 per year**
3. **Treat (mitigate):** full-disk encryption plus remote wipe costs $8,000 a year. With it, a loss costs
   only the hardware and paperwork: EF drops to 2%.
   - New SLE = $250,000 x 0.02 = $5,000; new ALE = $5,000 x 0.5 = **$2,500**
   - Value of the control = $50,000 − $2,500 − $8,000 = **$39,500 a year**. Buy it.
4. **Residual risk:** $2,500 a year of expected loss remains. The VP of sales accepts it in writing, and it
   stays on the **risk register** for the yearly review.

## Practice
1. A payment server is worth $40,000. A flood would destroy 25% of it. What's the SLE?
2. Floods happen about three times a year at that site. What's the ALE?
3. A data center fire is expected once every 20 years. What's the ARO?
4. Keystone Pay buys cyber insurance for ransomware losses. Which treatment is that, and who is still
   accountable to regulators?
5. Leadership decides to stop offering a cash-deposit feature because the AML risk is too high. Which
   treatment?
6. Which document lists each risk with its owner, score, treatment and review date?

*Answers:* 1. $40,000 x 0.25 = $10,000 · 2. $10,000 x 3 = $30,000 · 3. 1/20 = 0.05 · 4. Transfer; Keystone
Pay stays accountable · 5. Avoid · 6. The risk register

## Apply it
Build a personal risk register in a spreadsheet (LibreOffice Calc works) with these columns: ID, asset,
risk, owner, likelihood (1–5), impact (1–5), score, current controls, treatment, residual risk, review date.
Add at least six real risks, for example:
- Phone stolen with banking apps unlocked
- Gmail account takeover (it resets everything else)
- Laptop disk failure with no recent backup
- Home router firmware out of date
- A phishing text that imitates your bank

For two of them, do the quantitative math with honest guesses (AV, EF, ARO), and decide whether a control
you could buy or set up (a backup drive, a hardware security key) pays for itself. Set a review date three
months out.

## Bridges
Quantitative risk is the security twin of credit-loss modeling in **banking** (fin.banking_system), and the
"avoid" decision on a risky product line is a daily call in **fraud risk** (fin.fraud_risk). The BIA's RTO
and RPO feed directly into the disaster recovery plan from part 1.

## Summary
- Identify assets and owners, assess (score, categorize), analyze (impact, likelihood, current
  mitigations), treat, and track in the risk register with regular reviews.
- SLE = AV x EF; ALE = SLE x ARO; a control pays off when the ALE it removes exceeds its yearly cost.
- Treatments: mitigate, transfer, avoid, accept. Transfer moves money, not accountability.
- Appetite is how much risk leadership will take; residual risk is what's left after controls and must fit
  the appetite.
- The BIA sets RTO, RPO and MTD; regulators (GLBA, PCI DSS) can take "accept" off the table.
