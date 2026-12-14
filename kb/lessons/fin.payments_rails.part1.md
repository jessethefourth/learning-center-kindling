---
id: lesson.fin_payments_rails.part1
topic: fin.payments_rails
part: 1
title: "Moving money between banks: clearing, settlement, ACH and wires"
est_minutes: 35
sources:
  - https://www.federalreserve.gov/paymentsystems/fedach_about.htm
  - https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm
  - https://www.nacha.org/content/what-is-ach
  - https://www.nacha.org/rules/increasing-same-day-ach-dollar-limit-10-million-0
  - https://frbservices.org/news/communications/061825-fedwire-iso-go
  - https://www.consumerfinance.gov/rules-policy/regulations/1005/6/
---

## Learn
A **payment rail** is the network and rulebook a payment travels on. You already know the customer side
of these rails from banking. This part opens the back office, and each rail's design tells you where
attackers aim.

### Four words that unlock every rail
- **Clearing:** banks exchange the payment instructions ("pay $500 from account A to account B") and
  check them.
- **Settlement:** the banks actually move money between themselves, usually in their Fed master accounts.
- **Credit push:** the payer's bank sends the money out (direct deposit, a wire, an instant payment).
- **Debit pull:** the payee's side asks for money and the payer's bank pays it (a utility autopay, a gym
  membership).

Security consequence: a **pull** rail must prove the payer agreed (authorization), and a **push** rail
must make sure the payer isn't being tricked into sending (because getting it back is hard).

### ACH: the batch rail
The **ACH** (Automated Clearing House) network is a nationwide system in which banks exchange **batches**
of electronic credits and debits: payroll direct deposit, Social Security benefits, tax refunds, mortgage
and utility debits, and one-off online payments.

| Role | Who |
| --- | --- |
| **Originator** | The company or person starting the payment (an employer, a utility) |
| **ODFI** (originating depository financial institution) | The originator's bank, which sends the file |
| **ACH operator** | Two national operators: the Federal Reserve Banks (FedACH) and The Clearing House's **EPN** (Electronic Payments Network). They sort files, deliver them and settle. |
| **RDFI** (receiving depository financial institution) | The receiver's bank, which posts the entry |
| **Receiver** | The employee, customer or account holder at the other end |

**Nacha** writes and enforces the **Nacha Operating Rules** that every participant follows. Key facts
from Nacha:
- Payments can settle the same business day or be scheduled one to two business days out.
- **Same Day ACH** started in 2016. The limit is **$1 million per payment**, rising to **$10 million on
  September 17, 2027** (approved by Nacha's members).
- The network doesn't settle at weekends, on federal holidays, or overnight (6:30 p.m. to 7:30 a.m. ET).

Because ACH is a batch system, payments can be **returned** with a reason code (insufficient funds,
account closed, unauthorized). That return path is a safety valve for consumers and a fraud tool for
banks.

### Wires: the big, final rail
**Fedwire Funds** is the Fed's **real-time gross settlement (RTGS)** system: each payment settles
individually, at once, in central bank money. The Fed states transfers are "immediate, final, and
irrevocable once processed." It's used for large-value, time-sensitive payments such as real estate
closings and bank-to-bank funding.
- Business day: Monday to Friday (not holidays), opening 9:00 p.m. ET the evening before and closing
  7:00 p.m. ET; transfers for a bank's customers must start by 6:45 p.m. ET.
- On **July 14, 2025** Fedwire Funds switched its message format to **ISO 20022**, an international
  standard for payment messages that carries richer, structured data (more on this in part 2).

Final and irrevocable is great for certainty and terrible for fraud victims. That's why **business email
compromise** (BEC: a fake "new bank details" email from a supplier or title company) targets wires.

### Consumer protection: Regulation E
For consumer accounts, the CFPB's **Regulation E** limits your liability for unauthorized electronic
transfers (ACH debits, debit cards, ATM). Report a lost or stolen card or access device within **two
business days** of learning of it and your loss is capped at **$50**; later, up to **$500**; and if you
don't report an unauthorized transfer within **60 days** of the statement that shows it, you can be liable
for later transfers. Reg E covers *unauthorized* transfers. If you were tricked into sending money
yourself, it's generally treated as authorized, which is exactly why scammers push victims to send it.

**Analogy (kitchen):** ACH is the overnight supplier delivery: orders are batched, the truck comes on a
schedule, and a wrong item can be sent back. A wire is a cash purchase at the market: instant, and once the
vendor pockets the money, it's gone.

## Example: one paycheck, end to end
Your employer pays you $2,000 by direct deposit on Friday.
1. Wednesday: payroll software builds an ACH file of credit entries (one per employee) and sends it to the
   employer's bank, the **ODFI**.
2. The ODFI checks the file against the employer's limits and forwards it to its ACH operator.
3. The operator sorts the entries by receiving bank and delivers them to your bank, the **RDFI**. If your
   bank uses the other operator, the two operators exchange the entry.
4. On the settlement date, the Fed debits the ODFI's master account and credits the RDFI's.
5. Your bank posts $2,000 to your account Friday morning.

Where an attacker hits it: a phishing email to HR, "please change my direct deposit to this new account".
Every step above works perfectly, and your pay lands in a mule account. The rail wasn't hacked; the
**instruction** was.

## Practice
1. Is a gym's monthly autopay a credit push or a debit pull?
2. In ACH, what do ODFI and RDFI stand for, and which one is your employer's bank for payroll?
3. Name the two national ACH operators.
4. What is the current Same Day ACH limit per payment, and what will it be from September 17, 2027?
5. Why do BEC scammers prefer wires to ACH debits?
6. You notice your debit card is missing and report it the next morning. Under Reg E, what's the most you
   can lose to unauthorized use?

*Answers:* debit pull · originating and receiving depository financial institution; the ODFI · the Federal Reserve Banks (FedACH) and EPN · $1 million; $10 million · Fedwire transfers are final and irrevocable once processed, and the victim authorized them · $50 (or the amount taken before you reported, if less).

## Apply it
Log in to your own online banking and find three recent transactions: one ACH credit (like a paycheck),
one ACH debit (an autopay) and one card payment. Look at how each is labelled (many banks show "ACH" or a
company ID). Then check your bank's alert settings and turn on alerts for outgoing transfers, new payees
and changes to your contact details: those are the warning signs of an account takeover.

## Bridges
The banking system (fin.banking_system) explains the master accounts where all of this settles. Financial
compliance (fin.compliance) adds the AML and KYC rules each bank applies to these payments, and fraud and
risk (fin.fraud_risk) looks at how banks spot mule accounts and BEC before money leaves.

## Summary
- Clearing exchanges instructions; settlement moves the money. Push = payer sends; pull = payee requests.
- ACH is a batch rail with roles (originator, ODFI, operator, RDFI, receiver), Nacha rules and returns.
- Same Day ACH: $1 million per payment now, $10 million from September 17, 2027.
- Fedwire is RTGS: immediate, final and irrevocable; ISO 20022 since July 14, 2025. BEC targets wires.
- Reg E caps consumer liability for unauthorized transfers ($50 / $500 / 60-day rule), not for scams the victim authorized.
