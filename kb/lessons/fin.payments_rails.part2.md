---
id: lesson.fin_payments_rails.part2
topic: fin.payments_rails
part: 2
title: "Cards, instant payments and ISO 20022: where payment fraud lives"
est_minutes: 40
sources:
  - https://www.federalreserve.gov/paymentsystems/fednow_about.htm
  - https://frbservices.org/news/press-releases/090525-fednow-transaction-limit-increase
  - https://www.nacha.org/news/raising-limit-10-million-reflects-demand-same-day-ach
  - https://www.theclearinghouse.org/payment-systems/rtp
  - https://frbservices.org/news/communications/061825-fedwire-iso-go
  - https://www.nacha.org/rules/risk-management-topics-fraud-monitoring-phase-1
  - https://www.nacha.org/news/new-nacha-risk-management-rules-now-effect
  - https://www.ic3.gov/AnnualReport/Reports/2024_IC3Report.pdf
  - https://www.pcisecuritystandards.org/
---

## Learn
Part 1 covered the bank-to-bank rails, ACH and wires. This part adds the two rails consumers touch most,
**cards** and **instant payments**, the message standard tying them together, and the fraud rules
written in 2026.

### Cards: the four-party model
| Party | Role |
| --- | --- |
| **Cardholder** | You |
| **Issuer** | Your bank, which gave you the card and approves or declines |
| **Merchant** | The shop |
| **Acquirer** | The merchant's bank (often via a processor) |
| **Card network** | Visa, Mastercard and others: the rulebook and the switch connecting issuers and acquirers |

A card payment has three stages:
1. **Authorization** (seconds): terminal → acquirer → network → issuer, which checks funds and fraud
   scores and says yes or no.
2. **Clearing** (later, usually in a batch): the merchant submits the final amounts.
3. **Settlement:** the network nets everything up and the money moves from issuers to acquirers, minus
   fees (the **interchange** fee goes to the issuer).

Cards are a **pull** system with a built-in undo: the **chargeback**, where the issuer reverses a
disputed charge through the network's rules. That's why stolen card numbers are worth so much less to
criminals than tricking someone into a push payment.

Security controls you already know from the security side:
- **EMV chip:** each in-store transaction carries a one-time cryptogram, so copied card data can't simply
  be replayed. (Magnetic stripes can.)
- **Tokenization:** phone wallets and many online merchants store a token instead of the real card number;
  a stolen token is useless elsewhere.
- **PCI DSS:** the industry standard for protecting card data, set by the PCI Security Standards Council
  (covered in fin.compliance).

### Instant payments: RTP and FedNow
| | **RTP network** | **FedNow Service** |
| --- | --- | --- |
| Operator | The Clearing House (bank-owned, private) | The Federal Reserve Banks |
| Live since | 2017 | July 20, 2023 |
| Hours | 24/7/365 | 24x7x365, including weekends and holidays |
| Per-payment limit | Up to $10 million | Up to $10 million (raised in 2025) |
| Messages | ISO 20022 | ISO 20022 |
| Type | Credit push | Credit push |

Both settle each payment within seconds, and The Clearing House describes RTP settlement as final. Instant
payments also support **request for payment**: the payee sends a request, and the payer approves a push.

Security trade-off: money arrives in seconds, at 3 a.m. on a Sunday, with no batch window for a fraud team
to review and no card-style chargeback. Controls must run **before** the payment is sent: limits,
confirmation of payee details, behavioural scoring and holds on brand-new payees. FedNow offers fraud
prevention tools as an optional feature.

### ISO 20022: richer messages
**ISO 20022** is an international standard for financial messages. Instead of short free-text fields, it
uses structured, tagged data (in XML) for names, addresses, purposes and invoice references. Fedwire Funds
moved to it on July 14, 2025; RTP and FedNow use it natively.

For security and compliance, structured data means:
- better **sanctions screening** and AML monitoring (the name field is really a name);
- better **fraud analytics** (amount, purpose and parties are machine-readable);
- a new **attack surface**: parsers for complex XML must be hardened against malformed or oversized
  messages, like any input validation problem in application security.

### The 2026 Nacha fraud-monitoring rules
Nacha added a defined term, **False Pretenses**: getting a payment by misrepresenting your identity, your
authority to act for someone else, or who owns the receiving account. It covers business email compromise,
vendor impersonation and payroll impersonation (not disputes about poor-quality goods).
- **Phase 1 (March 20, 2026):** every ODFI, plus large originators and third parties, must run risk-based
  processes to spot entries that are unauthorized or sent under false pretenses; large RDFIs must monitor
  incoming credits.
- **Phase 2 (June 2026):** the volume thresholds go away, so all non-consumer originators, third parties
  and RDFIs are covered.
- RDFI red flags Nacha lists include an entry type that doesn't fit the account, unusually large amounts,
  and bursts of similar credits into new, dormant or **mule** accounts. An RDFI may delay availability to
  investigate, and can return a suspect entry with reason code **R17** ("QUESTIONABLE").

### When a push payment goes wrong
Speed matters more than anything. The FBI's IC3 **Recovery Asset Team** (set up in 2018) works with banks
to freeze money from fraudulent transfers. Victims should call their bank's fraud line at once and file a
report at ic3.gov.

**Analogy (banking):** a card is a cheque you can stop; a wire or instant payment is cash handed over the
counter. You're careful counting cash because you can't take it back, and that care has to be built into
software for push rails.

## Example: a vendor-impersonation attack, step by step
A small restaurant group pays its produce supplier by ACH credit.
1. The attacker phishes the supplier's email and watches invoices for weeks.
2. From the real mailbox, they send: "We've changed banks; please use this new account from now on."
3. The restaurant's bookkeeper updates the vendor record and the next $18,000 payment goes out.

Where each control could have stopped it:
- **Originator:** call the supplier back on a number already on file (never one from the email) before
  changing bank details: the single most effective control.
- **ODFI:** Nacha's rules now require risk-based monitoring for false pretenses; a first payment to a new
  account for a long-standing payee is a classic flag.
- **RDFI:** a newly opened account receiving a large business credit unlike its history is a mule red flag;
  the bank can hold the funds and return the entry with R17.
- **After the fact:** report immediately to the bank and IC3. If it had been an instant payment, the money
  might have moved on within minutes.

## Practice
1. In the four-party model, which party approves or declines your card at the till?
2. Why is a stolen magnetic-stripe card more useful to a criminal than chip data captured from an EMV
   transaction?
3. What is the per-payment limit on both RTP and FedNow, and when did FedNow go live?
4. Give one security benefit and one new risk of ISO 20022.
5. Under Nacha's rules, which defined term covers BEC and vendor impersonation?
6. Which return reason code can an RDFI use for an entry it believes was sent under false pretenses?

*Answers:* the issuer · EMV generates a one-time cryptogram per transaction, so captured data can't be replayed; stripe data can be cloned · $10 million; July 20, 2023 · benefits: better sanctions screening, AML or fraud analytics from structured data; risk: complex XML parsers to harden · False Pretenses · R17.

## Apply it
Write a one-page "payment change verification" procedure for a small business you know (a restaurant, a
friend's shop, or a past employer). Include: who may approve a change to a payee's bank details, the
call-back rule using a number already on file, a hold or second approval for the first payment to new
details, what to do in the first hour if money goes to the wrong place (bank fraud line, ic3.gov), and
which alerts to turn on in the business banking portal. This is the kind of control a FinTech security
analyst writes and audits.

## Bridges
Financial compliance (fin.compliance) covers PCI DSS and the AML monitoring ISO 20022 makes easier, and
fraud and risk (fin.fraud_risk) builds detection on top of these red flags. Threats and attacks
(sec.threats_attacks) covers the phishing and BEC that start most push-payment fraud, and the FinTech
landscape (fin.fintech_landscape) shows the apps built on these rails.

## Summary
- Cards: cardholder, issuer, merchant, acquirer and network; authorize, clear, settle; chargebacks make cards reversible.
- EMV cryptograms and tokenization make stolen card data less useful; PCI DSS protects card data.
- RTP (2017) and FedNow (July 20, 2023) are 24/7 credit-push rails with $10 million limits and ISO 20022 messages.
- ISO 20022's structured data improves screening and analytics but adds parser attack surface.
- Nacha's 2026 rules require risk-based monitoring for unauthorized and false-pretenses entries; speed and call-backs beat recovery.
