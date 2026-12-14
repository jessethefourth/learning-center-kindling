---
id: lesson.fin_fraud_risk.part1
topic: fin.fraud_risk
part: 1
title: "How payment fraud happens: attack types, chargebacks and who pays"
est_minutes: 35
sources:
  - https://www.ftc.gov/news-events/news/press-releases/2025/03/new-ftc-data-show-big-jump-reported-losses-fraud-125-billion-2024
  - https://www.consumerfinance.gov/rules-policy/regulations/1005/6/
  - https://www.consumerfinance.gov/rules-policy/regulations/1026/12/
---

## Learn
Fraud is a security incident where the asset is money. As a security person you already think in
threats, vulnerabilities and controls; fraud teams use the same thinking, with a ledger at the end.

### How big is it?
The FTC reported on March 10, 2025 that consumers reported losing more than **$12.5 billion** to fraud
in 2024, up 25% on the year before. Investment scams caused the largest losses ($5.7 billion), imposter
scams were second, and **bank transfers and cryptocurrency** together accounted for more reported losses
than all other payment methods combined. Reported losses are only part of the real total.

### The main attack types
| Type | How it works | Security parallel |
| --- | --- | --- |
| **Card-present fraud** | Skimmed or counterfeit cards at a terminal; chip (EMV) cards made this much harder | Physical attack, cloned credential |
| **Card-not-present (CNP)** | Stolen card numbers used online or by phone | Credential stuffing with card data |
| **Account takeover (ATO)** | Criminal logs in as the real customer (phishing, reused passwords, SIM swap) and moves money or changes the phone number | Compromised account |
| **Synthetic identity** | A "person" built from a real SSN plus fake name and birth date, grown for months, then maxed out ("bust-out") | Fake identity that passes onboarding |
| **First-party fraud** | The real customer lies: "I never got it" on a delivered order (**friendly fraud**), or borrows with no plan to repay | Insider threat |
| **Authorized push payment (APP) scam** | The victim is tricked into sending the money themselves: fake bank employee, romance, investment, business email compromise | Social engineering; every technical control passes because the real user approved it |
| **Money mules** | Accounts (sometimes recruited with "job offers") that receive and pass on stolen funds | Staging hosts for exfiltration |

Notice that the hardest cases, APP scams and first-party fraud, involve the **real user** acting. MFA
doesn't help when the customer is the one typing the code.

### Chargebacks: the card dispute process
A **chargeback** is a forced reversal of a card payment, started by the cardholder through their issuer.
1. Cardholder disputes a charge with the issuer (unauthorized, not received, not as described).
2. Issuer credits the cardholder provisionally and sends the dispute through the card network.
3. Merchant can **represent** (fight back) with evidence: delivery proof, signed receipts, 3-D Secure
   authentication records, logs.
4. The network's rules decide who keeps the loss. Merchants also pay dispute fees, and too many
   chargebacks can put them in a network monitoring program.

### Who pays (US consumer protections)
- **Credit card, unauthorized use** (Regulation Z, 12 CFR 1026.12): the cardholder's liability is at most
  the lesser of **$50** or the amount taken before notice, and card agreements often promise $0.
- **Debit card or other electronic transfer** (Regulation E, 12 CFR 1005.6): tell the bank within **two
  business days** of learning of a lost card and liability is capped at **$50**; later, up to **$500**; if
  you don't report an unauthorized transfer within **60 days** of the statement, you can be liable for
  later transfers that prompt reporting would have stopped.
- **APP scams:** because the customer authorized the payment, these protections generally don't apply in
  the same way, which is why victims often lose everything.

**Analogy (kitchens):** a restaurant loses food three ways: a thief at the back door (ATO, card fraud),
a guest who eats and claims the dish never came (friendly fraud), and a fake supplier who convinces
the chef to pay their invoice (APP / business email compromise). Different doors, different controls.

## Example: tracing an account takeover
1. The customer's email password is reused from a breached site. The attacker logs into the email.
2. The attacker calls the mobile carrier and ports the customer's number to a new SIM (**SIM swap**).
3. Using "forgot password" on the bank's site, the reset code goes to the attacker's SIM.
4. The attacker changes the email and phone on the bank account, adds a new payee and sends money to a
   **mule** account, which forwards it to crypto within the hour.
Where it could have been stopped: unique passwords and an app-based or hardware MFA instead of SMS;
carrier port-out PINs; the bank holding a new payee or large transfer after a recent change of contact
details; and mule account detection at the receiving bank.

## Practice
1. A customer orders a TV, signs for it, then tells the card issuer it never arrived. Which fraud type?
2. Why doesn't MFA stop an authorized push payment scam?
3. Someone opens credit cards with a real child's SSN and a made-up name. Which fraud type?
4. A debit card is stolen and the owner reports it the next morning. Under Regulation E, what is their
   maximum liability?
5. In a chargeback, what is it called when the merchant sends evidence to fight it?
6. According to the FTC's 2024 data, which two payment methods had the highest combined reported losses?

*Answers:* first-party (friendly) fraud · the real customer passes MFA themselves; they've been tricked into approving the payment · synthetic identity fraud · $50 (or less if less was taken) · representment · bank transfers and cryptocurrency.

## Apply it
Do a fraud-resistance check on your own money, like a mini risk assessment: (1) for your main bank, card
and email, write down which MFA method each uses and switch SMS to an authenticator app or key where
offered; (2) ask your mobile carrier to set a port-out or account PIN; (3) turn on transaction alerts for
every card; (4) note the phone number on the back of each card, so you'll call that number, never one
from a text. Record what you changed.

## Bridges
Fraud meets phishing: most payment fraud starts as social engineering, so sec.threats_attacks is the
front half of this topic. Financial compliance (KYC and AML) is how banks stop mules and synthetic
identities at onboarding, and payment rails explains why instant, irreversible payments attract APP scams.

## Summary
- Fraud is a security incident where the asset is money; the FTC counted over $12.5 billion in reported 2024 losses.
- Main types: card-present, card-not-present, account takeover, synthetic identity, first-party and authorized push payment scams.
- The hardest cases involve the real customer acting, so login controls alone can't stop them.
- Chargebacks reverse card payments; merchants can fight them with evidence.
- Reg Z caps unauthorized credit card liability at $50; Reg E's debit limits depend on how fast you report.
