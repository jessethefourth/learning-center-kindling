---
id: lesson.fin_compliance.part1
topic: fin.compliance
part: 1
title: "Financial compliance: KYC, AML and PCI DSS"
est_minutes: 40
sources:
  - https://www.fincen.gov/
  - https://www.ecfr.gov/current/title-31/subtitle-B/chapter-X
  - https://www.pcisecuritystandards.org/
---

## Learn
Financial compliance is the set of rules that keeps money systems honest and customer data safe.
For a FinTech security job, three topics come up constantly.

### KYC: Know Your Customer
Before a bank opens an account, it must know who it's dealing with. In the US this comes from the
**Bank Secrecy Act (BSA)**, administered by **FinCEN** (the Treasury's Financial Crimes Enforcement
Network). Its rules are in Title 31, Chapter X of the Code of Federal Regulations.
- **CIP (Customer Identification Program):** at minimum, collect and verify **name, date of birth,
  address and an ID number** for each customer.
- **CDD (Customer Due Diligence):** understand what the customer normally does, so unusual activity
  stands out. For companies, that includes identifying the **beneficial owners**: the real people
  who own or control the company.
- **EDD (Enhanced Due Diligence):** extra checks for higher-risk customers.

### AML: Anti-Money Laundering
Money laundering makes dirty money look clean, in three classic stages: **placement** (getting cash
into the system), **layering** (moving it around to hide its trail) and **integration** (spending it
as if it were legitimate). Banks fight it with monitoring and reports to FinCEN:
- **CTR (Currency Transaction Report):** filed for cash transactions **over $10,000** in a day.
- **SAR (Suspicious Activity Report):** filed when activity looks suspicious. Customers must not be
  told a SAR was filed.
- **Structuring**, which means splitting cash into amounts under $10,000 to avoid a CTR, is itself a
  federal crime, even if the money is clean.
- **Sanctions screening:** customers and payments are checked against government sanctions lists
  (in the US, OFAC's).

### PCI DSS: protecting card data
The **Payment Card Industry Data Security Standard** is written by the PCI Security Standards Council,
which the major card brands founded. It's a contractual requirement for any business that stores,
processes or transmits card data, not a law. Version 4.0 was published in 2022, and 4.0.1 in 2024.
Key ideas:
- **Cardholder data** is the card number, called the **PAN** (Primary Account Number), plus name and
  expiry. If you store a PAN, it must be **unreadable**: encrypted, hashed or truncated.
- **Sensitive authentication data** (the CVV code, full magnetic-stripe data, PINs) must **never be
  stored** after a payment is authorized, not even encrypted.
- **Scope:** every system that touches card data falls under PCI. **Tokenization** swaps the PAN for a
  meaningless token, which shrinks scope. Less card data means fewer systems to secure.
- The 12 requirements read like a Security+ syllabus: firewalls and segmentation, secure
  configurations, encryption in transit, anti-malware, patching, least-privilege access, MFA, logging,
  regular testing, and policy.

## Example
A new payments app lets users top up their balance with cards and withdraw cash at partner shops.
- **KYC:** collect name, date of birth, address and ID number at sign-up, and verify them against an
  identity service before allowing withdrawals.
- **AML:** a user deposits $9,500 in cash on Monday, $9,800 on Tuesday and $9,700 on Wednesday. Each
  is under $10,000, but the pattern looks like **structuring**. The monitoring system flags it, an
  analyst reviews it, and the compliance team decides whether to file a SAR. Nobody tells the user.
- **PCI DSS:** the app uses a payment processor's hosted fields and tokens, so card numbers never touch
  its own servers. That keeps most of its systems out of PCI scope.

## Practice
1. Name the four pieces of information a CIP must collect at minimum.
2. Which report covers a $12,000 cash deposit? Which covers a suspicious pattern?
3. Can a merchant store CVV codes if they're encrypted?
4. Why does tokenization help with PCI DSS?

*Answers:* name, date of birth, address, ID number · CTR · SAR · no: sensitive authentication data must
never be stored after authorization · it removes card numbers from systems, shrinking PCI scope.

## Apply it
Pick a payment app you use. From its website (privacy policy, help pages or security page), find:
1. What identity information it asked for at sign-up (KYC).
2. Whether it mentions monitoring or reporting suspicious activity (AML).
3. Whether it says it's PCI DSS compliant, or that card details are handled by a processor (tokenization).

Write three sentences, one per topic. Then note which Security+ control each one depends on.

## Bridges
PCI DSS is a security framework written for the payments industry, so it overlaps directly with application security (OWASP) and with the controls you'll meet in Security+. KYC and AML checks are also a fraud-detection problem, which ties this topic to fraud and risk.

## Summary
- KYC: know who the customer is (CIP), what's normal for them (CDD), and dig deeper for high risk (EDD).
- AML: placement, layering, integration. CTRs for cash over $10,000; SARs for suspicious activity; structuring is a crime.
- PCI DSS: protect the PAN, never store CVVs, and shrink scope with tokenization and segmentation.
