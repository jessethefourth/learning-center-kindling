---
id: lesson.fin_fraud_risk.part2
topic: fin.fraud_risk
part: 2
title: "Detecting fraud: rules, risk scores, step-up checks and false positives"
est_minutes: 40
sources:
  - https://eur-lex.europa.eu/eli/reg_del/2018/389/oj/eng
---

## Learn
Part 1 was the attacker's side. This part is the defender's: how a bank or FinTech decides, in a fraction
of a second, whether to approve a payment. It looks a lot like a SIEM (security information and event
management) system: collect signals, score them, alert or block, and tune to cut false positives.

### Layers of control
| Layer | What it does | Examples |
| --- | --- | --- |
| **Prevent** | Make stolen data useless | EMV chip cryptograms, **tokenization** (a stand-in card number), strong authentication |
| **Detect** | Score each event for risk | Rules, machine-learning models, consortium data shared between banks |
| **Respond** | Act in proportion to risk | Approve, **step up** (ask for more proof), hold for review, decline, freeze |
| **Recover** | Get money back and learn | Chargebacks, recalls, mule account closures, rule tuning |

### Signals (features)
A **feature** is one measurable fact the system looks at:
- **Velocity:** how many transactions, cards or failed logins in the last minute, hour or day.
- **Device and network:** a new device fingerprint, an emulator, a VPN or data-center IP address.
- **Geography:** the card's usual region vs. this one; "impossible travel" between two logins.
- **Behaviour:** typing speed, time of day, a new payee, a sudden change of email or phone right
  before a large transfer.
- **Amount and merchant:** unusually large, or a merchant category often used for cash-out (gift cards,
  crypto exchanges).

### Rules vs models
- **Rules** are if-then statements written by analysts: "decline if more than 5 card attempts in 10
  minutes from one device". Easy to explain and fast to change, but fraudsters learn them and stay just
  under the limit.
- **Machine-learning models** learn patterns from past labeled fraud and give each event a **risk score**
  (say 0 to 1000). They catch subtler combinations but need good labels, monitoring for drift, and
  explanations when a customer is declined.
Most real systems use both: a model score plus rules that act on it.

### Step-up and strong authentication
Not every risky event should be declined. **Step-up authentication** asks for more proof only when the
score is high, such as a push approval in the bank's app. Online card payments use **3-D Secure** for
this. In the EU, the PSD2 technical standards (Delegated Regulation (EU) 2018/389) require strong
customer authentication but allow exemptions based on **transaction risk analysis**: low-risk payments
can skip the extra step, which is exactly a risk score in action.

### The trade-off: false positives
Every threshold trades **missed fraud** against **blocked good customers**. Two numbers measure it:
- **Precision** = of the transactions we flagged, how many were really fraud.
- **Recall** = of all the real fraud, how much we flagged.
Raise the threshold and precision goes up but recall drops. A declined honest customer costs a sale and
often their loyalty, so false positives are a real cost, not just an annoyance.

**Analogy (security operations):** a fraud queue is an alert queue. Too many noisy rules and analysts
burn out and miss the real one; too few and the attacker walks through. Tuning is the job.

## Example: scoring one transaction with rules
A simple points system (real systems are far richer):
```python
def score(tx):
    points = 0
    if tx["new_device"]:              points += 30
    if tx["country"] != tx["home"]:   points += 25
    if tx["attempts_last_hour"] > 3:  points += 25
    if tx["payee_added_minutes"] < 60: points += 30
    if tx["amount"] > 5 * tx["avg_amount"]: points += 20
    return points

tx = {"new_device": True, "country": "US", "home": "US", "attempts_last_hour": 1,
      "payee_added_minutes": 12, "amount": 2400, "avg_amount": 300}
print(score(tx))   # 30 + 30 + 20 = 80
```
Policy: under 40 approve, 40 to 79 step up, 80 or more hold for review. This transfer scores **80**:
new device, brand-new payee and eight times the usual amount. It's held, and an analyst calls the
customer on the number on file. That pattern matches an account takeover or an APP scam in progress.

Now measure the rule set. Last month it flagged 200 transactions; 50 were fraud. In total there were 80
fraud cases. **Precision** = 50 / 200 = **25%**. **Recall** = 50 / 80 = **62.5%**.

## Practice
1. Name the four control layers in order.
2. Which feature type catches "12 card numbers tried from one device in 5 minutes"?
3. A rule flags 400 transactions; 100 are fraud. There were 125 fraud cases in total. Precision? Recall?
4. Why do fraud teams use step-up authentication instead of declining every risky payment?
5. What is one weakness of fixed rules that models help with?
6. Using the Example's score function, what does a transaction score if it has only a new device and a
   foreign country?

*Answers:* prevent, detect, respond, recover · velocity · precision 100 / 400 = 25%, recall 100 / 125 = 80% · to stop fraud without blocking good customers; honest customers pass the extra check · fraudsters learn the thresholds and stay just under them (models weigh many signals together) · 30 + 25 = 55, which means step up.

## Apply it
Copy the Example into a file and run it with `python3`. Then invent five transactions of your own, two
of them honest but unusual (you travelling in Spain, a big but normal purchase), and score them. Adjust
the points or thresholds so both honest ones are approved or stepped up, not held, while your fraud cases
are still held. Write one sentence on what you had to trade away.

## Bridges
Security operations: fraud monitoring is alert triage with money attached, the same skill CySA+ tests
for a SOC. Statistics and machine learning (ai.ml_basics) explain how risk scores are trained, and
financial compliance requires banks to report suspicious activity that these systems surface.

## Summary
- Fraud defence has four layers: prevent, detect, respond, recover.
- Signals include velocity, device, geography, behaviour and amount.
- Rules are explainable but gameable; models weigh many signals; most systems combine them.
- Step-up authentication (3-D Secure, PSD2 risk-based exemptions) adds friction only when risk is high.
- Precision and recall measure the trade-off between missed fraud and blocked customers.
