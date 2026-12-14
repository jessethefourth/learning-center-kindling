---
id: lesson.math_statistics.part2
topic: math.statistics
part: 2
title: "Samples, base rates and misleading numbers"
est_minutes: 35
---

## Learn
Most statistics you meet describe a **sample** (the people or events actually measured) and claim
something about a **population** (everyone or everything you care about). The leap from one to the
other is where numbers go wrong.

### Sampling and bias
A sample only speaks for the population if it was chosen **randomly**, so every member had a fair
chance of being picked. Common biases:
- **Selection bias:** the sample isn't representative ("we surveyed customers who visited our website"
  leaves out everyone who left).
- **Non-response bias:** the people who answer differ from those who don't.
- **Survivorship bias:** you only see what made it through. Fund ads show the funds that are still
  open; the ones that failed were quietly closed.

### Margin of error
A random sample gives an estimate plus a margin of error. For a percentage, a handy rule of thumb for
95% confidence is **about 1 ÷ √n**, where n is the sample size:
- n = 400 → 1 ÷ 20 = about ±5 percentage points.
- n = 1,600 → 1 ÷ 40 = about ±2.5 points.

Quadrupling the sample only halves the error. And margin of error covers *random* error only: a biased
sample of a million is still biased.

### Correlation is not causation
Two things that move together may share a hidden cause (a **confounder**). Ice-cream sales and
sunburns rise together because of sunny weather, not because ice cream burns you. Machines with
more antivirus alerts may simply be the ones used most.

### Base rates: why most alerts are false alarms
When the thing you're hunting is rare, even an accurate test produces mostly false alarms. Always
ask: "out of how many?"

### Spotting misleading numbers
| Trick | Ask |
| --- | --- |
| "Attacks up 200%!" | From what? 3 to 9 is +200% but only 6 more attacks. Ask for the **absolute** numbers. |
| Bar chart whose y-axis starts at 95 instead of 0 | Does the axis start at zero? Small differences look huge when it doesn't. |
| "9 out of 10 users prefer..." | How many users, and how were they picked? |
| An average with no spread | What's the median, and the SD? |

**Analogy (kitchen):** tasting one spoonful from the top of an unstirred pot is a biased sample:
the salt sank to the bottom. Stir first (randomize), then taste, and a small spoonful tells you
about the whole pot.

## Example: the IDS alert that is usually wrong
An intrusion detection system (IDS) watches 100,000 logins a day. 100 of them are malicious. The IDS
catches 99% of malicious logins and wrongly flags 1% of normal ones.
1. Malicious logins caught: 99% of 100 = **99** true alerts.
2. Normal logins: 100,000 − 100 = 99,900. Wrongly flagged: 1% of 99,900 = **999** false alarms.
3. Total alerts: 99 + 999 = 1,098. The share that are real: 99 ÷ 1,098 ≈ **9%**.

A "99% accurate" detector produces alerts that are wrong about 91% of the time, because normal
logins vastly outnumber attacks. This is why SOC (security operations centre) teams tune rules and
add context: cutting the false-alarm rate matters as much as catching attacks. Fraud teams at banks
face the same arithmetic.

## Practice
1. A poll of 900 randomly chosen voters finds 52% support a measure. Using the 1 ÷ √n rule, what's the
   approximate margin of error?
2. A report says ransomware incidents rose 200%, from 3 last year. How many were there this year?
3. A newsletter shows only funds that beat the market over 10 years, and says "look how well active
   funds do". Which bias is this?
4. Towns with more firefighters have more fire damage. What's the likely confounder?
5. A fraud model sees 1,000,000 card transactions; 1,000 are fraudulent. It catches 90% of fraud and
   flags 0.5% of legitimate transactions. Roughly what share of its alerts are real fraud?

*Answers:* about ±3.3 points (1 ÷ 30), so 52% could really be anywhere from about 49% to 55% · 9 (3 + 200% of 3 = 3 + 6) · survivorship bias · the size of the fire: big fires bring more firefighters *and* more damage · 900 true alerts and 4,995 false ones (0.5% of 999,000), so 900 ÷ 5,895 ≈ 15%.

## Apply it
Find one security or finance headline with a statistic this week (a breach report, a "scams up X%"
story, a fund's marketing page). Write down: the sample (who or what was counted, and how they were
picked), whether absolute numbers are given or only percentages, and one possible confounder or bias.
Then rewrite the headline so it's honest. Ten minutes of this per week builds the habit Security+ and
CySA+ expect when you read threat reports.

## Bridges
Base rates come back in probability (math.probability) and in tuning detection rules for incident
response (sec.incident_response). Marketing A/B tests (mkt.analytics) and investment returns
(fin.markets_investing) both live or die on sample size and survivorship bias, the "Statistics
powers three fields" bridge.

## Summary
- A sample speaks for a population only if it was chosen randomly; watch for selection, non-response and survivorship bias.
- Margin of error for a percentage is roughly 1 ÷ √n; quadruple the sample to halve it.
- Correlation can come from a confounder; it doesn't prove cause.
- When the target is rare, most alerts are false alarms: always check the base rate.
- Ask for absolute numbers, the y-axis and the spread before believing a headline.
