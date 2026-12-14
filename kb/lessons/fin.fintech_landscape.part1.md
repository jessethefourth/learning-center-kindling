---
id: lesson.fin_fintech_landscape.part1
topic: fin.fintech_landscape
part: 1
title: "Mapping FinTech: neobanks, payment apps and lending platforms"
est_minutes: 35
---

## Learn
**FinTech** (financial technology) means companies that deliver financial services mainly through
software: apps, websites and APIs instead of branches. You already know the plumbing underneath (banks,
card networks, ACH). This part maps who sits on top of that plumbing and, for a security career,
*where the trust and the risk actually live* in each model.

### The four big categories
| Category | What the customer sees | Who usually holds the money or the licence | Main security worry |
| --- | --- | --- | --- |
| **Neobank** (digital-only bank brand) | A slick app with a debit card and a checking-style account | Often a **partner bank** with a bank charter; the FinTech runs the app | Account takeover, onboarding fraud, data held by many parties |
| **Payment app / wallet** (P2P apps, phone wallets) | Send money to a friend, tap to pay | Funds sit in a bank account or a stored balance; cards are linked | Scams that trick users into "authorized" payments, stolen phones, linked-card abuse |
| **Lending platform** (online lenders, buy now pay later) | A loan decision in minutes, or "pay in 4" at checkout | The platform, a partner bank, or investors who buy the loans | Synthetic identities, loan stacking, model manipulation |
| **Infrastructure / banking APIs** | Invisible: "Connect your bank" buttons, card-issuing platforms | API companies sitting between apps and banks | API flaws, leaked tokens, one vendor breach hitting many apps |

### Two models worth knowing
**Chartered bank vs bank partnership.** A company with its own bank charter is supervised directly by
bank regulators. Many neobanks instead use **banking-as-a-service (BaaS)**: a licensed partner bank holds
the deposits, and the FinTech builds the app. Sometimes a **middleware** company sits between them,
keeping the ledger of who owns what. Each extra layer is another system that must keep accurate records.
If the FinTech's ledger and the bank's ledger disagree, customers can struggle to prove what they own.
Deposit insurance protects you if an insured *bank* fails; it does not, by itself, protect you against a
non-bank FinTech's failure or bad record-keeping. The app's fine print says which bank holds the money.

**Analogy (kitchens):** the neobank is the front of house: menu, service, the app the guest touches.
The partner bank is the licensed kitchen that passed the health inspection. A BaaS middleware company is
the expediter passing tickets between them. If the expediter loses tickets, the guest's order is
"somewhere" and nobody can say exactly where.

**Lending: where the decision is made.** Online lenders replace the loan officer with an automated
underwriting model fed by credit reports, bank-account data and device signals. **Buy now, pay later
(BNPL)** splits a purchase into instalments at checkout. Fast decisions are the selling point, and also
the attack surface: a fraudster who learns what the model trusts can feed it exactly that.

### Why security people care
Every arrow in the stack is a trust relationship: customer to app, app to API provider, API provider to
bank, bank to card network. A FinTech security team spends much of its time on **third-party risk**
(is our vendor secure?), **identity** (is this really the customer?) and **data minimization** (do we
even need to store this?). Your A+ and security background maps straight onto this.

## Example: tracing one tap
You tap your phone to buy coffee using a debit card issued by a neobank.
1. The **phone wallet** sends a *token* (a stand-in card number), not your real card number.
2. The merchant's **processor** routes it over the **card network** to the **issuer processor**, a
   company the neobank pays to approve or decline transactions.
3. The issuer processor checks the balance with the neobank's ledger, which reflects funds held at the
   **partner bank**, and runs fraud rules.
4. Approve. Later the networks settle the money between banks.

Count the companies: wallet provider, merchant processor, card network, issuer processor, neobank,
partner bank. Six organizations, each with logs, keys and staff. A breach at any one can expose data,
which is why contracts and audits (third-party risk management) matter as much as firewalls.

## Practice
1. A neobank's app says "Banking services provided by X Bank, Member FDIC." Who holds the deposits?
2. Which category does a "pay in 4 instalments" button at checkout belong to?
3. Why does a phone wallet send a token instead of the real card number?
4. Name one security risk that grows as more middleware companies sit between an app and a bank.
5. A fraudster builds a fake person from a real Social Security number plus a made-up name and applies
   for 20 online loans in one day. Which FinTech category is the target?

*Answers:* X Bank, the partner bank · lending (BNPL) · so a stolen token is useless elsewhere and the merchant never stores the real number · more places for data to leak, ledgers to disagree and vendors to be breached (third-party risk) · lending platforms (synthetic identity and loan stacking).

## Apply it
Open one financial app you already use (a P2P app, a budgeting app or your card's wallet). Find its terms
or "About" page and answer in a note: Which bank actually holds the money? Is there a middleware or
issuer-processor company named? What does it say about deposit insurance? Then draw the boxes and
arrows for one payment you made with it, like the Example. Mark the arrow you think is weakest and why.

## Bridges
History of money: every new payment technology repeats the old questions of trust, settlement and who
issues money (bridge "From coins to code"). Payment rails gives you the plumbing under these apps, and
financial compliance explains why the partner bank, not the app, carries the KYC and AML duties.

## Summary
- FinTech delivers financial services through software: neobanks, payment apps, lending platforms and API infrastructure.
- Many neobanks use banking-as-a-service: a licensed partner bank holds deposits; the FinTech runs the app.
- Each extra company in the chain is another trust relationship and another place for data or ledgers to fail.
- Fast automated lending is both the product and the attack surface.
- FinTech security leans heavily on third-party risk, identity and data minimization.
