---
id: lesson.math_probability.part2
topic: math.probability
part: 2
title: "Base rates, false alarms and expected value"
est_minutes: 40
---

## Learn
Part 1 combined independent events. Real security and fraud work is about **evidence**: an alert fired,
a transaction was flagged. How much should that change your belief? And when you can't remove a risk,
how do you put a price on it? This part answers both.

### Conditional probability
P(A | B) reads "the probability of A **given** B". The given part shrinks the world you're counting in.
P(A | B) = P(A and B) / P(B).

Crucially, **P(A | B) is not P(B | A).** "99% of attacks trigger the alert" (alert given attack) is not
"99% of alerts are attacks" (attack given alert). Mixing them up is the most common probability error
in security.

### Base rates and the false-alarm trap
The **base rate** is how common something is before you see any evidence. When the thing you're
hunting is rare, even an accurate detector produces mostly false alarms. The easiest way to see it is
to imagine a concrete crowd (a *natural frequency* table) instead of juggling percentages.

Terms you'll meet in Security+ and CySA+:
- **True positive rate** (sensitivity, detection rate): share of real attacks that trigger an alert.
- **False positive rate:** share of harmless events that trigger an alert anyway.
- **Precision:** share of alerts that are real. This is what an analyst actually experiences.

The formal version is **Bayes' rule**:
P(attack | alert) = P(alert | attack) × P(attack) / P(alert). The crowd table does the same sum.

### Expected value
**Expected value (EV)** = the sum over outcomes of probability × value: the long-run average result if
you faced the same bet many times. A $60 extended warranty on a device with a 10% chance of a $400
repair: EV of repairs = 0.1 × 400 = $40, less than the $60 price, so on average the warranty loses
you money (it can still make sense if a $400 surprise would really hurt).

### Risk math: SLE, ARO, ALE
Security risk analysis uses expected value under its own names:
- **SLE** (single loss expectancy) = asset value × exposure factor (the fraction lost per incident).
- **ARO** (annualized rate of occurrence) = expected incidents per year (0.25 = once every 4 years).
- **ALE** (annualized loss expectancy) = SLE × ARO.

A control is worth buying, on these numbers, when the ALE it removes is more than it costs per year.

**Analogy (kitchen):** a smoke alarm that goes off whenever you sear a steak has a great detection rate
and terrible precision. If real fires are rare, almost every alarm is steak.

## Example: is this IDS alert real?
1 in 1,000 network connections is malicious. The IDS catches 99% of malicious connections and wrongly
flags 1% of harmless ones. An alert fires. How likely is it an attack?

Imagine 100,000 connections:

| | Malicious (100) | Harmless (99,900) |
| --- | --- | --- |
| Alert | 99 | 999 |
| No alert | 1 | 98,901 |

Alerts in total: 99 + 999 = 1,098. Real ones: 99. So P(attack | alert) = 99 / 1,098 ≈ **9%**.
Check with Bayes: P(alert) = 0.99 × 0.001 + 0.01 × 0.999 = 0.00099 + 0.00999 = 0.01098, and
0.00099 / 0.01098 ≈ 0.090. Same answer.

A "99% accurate" tool, and still about 10 of every 11 alerts are false. That's why SOCs tune rules,
add context and chain detections instead of trusting one alert.

## Practice
1. 0.5% of card transactions are fraud. A model flags 90% of fraud and 2% of legitimate transactions.
   Out of 10,000 transactions, how many are flagged, and what share of flags are real fraud
   (nearest percent)?
2. In question 1, the bank cuts the false positive rate to 0.5%. Now what share of flags are fraud
   (nearest percent)?
3. A raffle ticket costs $5. There's a 1-in-1,000 chance of winning $2,000. What's the EV of buying a
   ticket, net of its price?
4. A laptop fleet is worth $200,000. A theft incident loses 10% of it. Thefts happen about twice a year.
   Find SLE, ARO and ALE.
5. A control costs $15,000 a year and would cut the ALE in question 4 from $40,000 to $10,000. Worth it
   on these numbers?

*Answers:* 50 fraud → 45 flagged; 9,950 legit → 199 flagged; 244 flags, 45 / 244 ≈ 18% · 45 / (45 + 49.75) ≈ 47% · 0.001 × 2,000 − 5 = −$3 · SLE $20,000, ARO 2, ALE $40,000 · yes: it removes $30,000 of ALE for $15,000.

## Apply it
Pick one alert source you can see, such as your email's spam folder or your bank's fraud texts. For a
week, count how many flags were real and how many were false, and work out precision (real / total
flags). Then think about the base rate: roughly how many emails or transactions came through
unflagged? Write two sentences on whether the tool leans toward catching everything or toward
avoiding false alarms, and which you'd prefer.

## Bridges
Base rates and precision are daily work in **sec.security_operations** and CySA+ alert triage, and the
same table explains false declines in **fin.fraud_risk**. SLE, ARO and ALE are the quantitative risk
analysis of **sec.governance_risk**, and the sampling questions behind these rates continue in
**math.statistics**.

## Summary
- P(A | B) means "A given B", and it is not the same as P(B | A).
- When the base rate is low, even accurate detectors produce mostly false positives.
- Use a crowd table (natural frequencies) to get P(real | alert) without formulas; Bayes gives the same result.
- Expected value = Σ probability × value: the long-run average of a bet.
- ALE = SLE × ARO; a control pays off when it removes more ALE than it costs.
