---
id: lesson.math_statistics.part1
topic: math.statistics
part: 1
title: "Describing data: averages, spread and outliers"
est_minutes: 35
---

## Learn
Statistics is the toolkit for turning a pile of numbers into a few honest sentences. This part covers
**descriptive statistics**: numbers that summarize a dataset you already have. Part 2 covers
samples, and the ways numbers mislead.

### Three kinds of "average"
| Measure | How to get it | Good for | Weak spot |
| --- | --- | --- | --- |
| **Mean** | Add everything, divide by the count | Data without extreme values | One huge value drags it |
| **Median** | Sort, take the middle value (or the mean of the two middle ones) | Skewed data: salaries, house prices, response times | Ignores how far out the extremes are |
| **Mode** | The most common value | Categories ("most common alert type") | There may be several, or none useful |

An **outlier** is a value far from the rest. When the mean and the median are far apart, an outlier or a
long tail is usually the reason. Check both numbers before trusting either one.

### Spread: how far values wander
Two datasets can share an average and still behave very differently.
- **Range** = max − min. Simple, but set entirely by the two most extreme values.
- **Standard deviation (SD)**: roughly "the typical distance from the mean". Steps:
  1. Find the mean.
  2. Subtract the mean from each value (the *deviations*).
  3. Square each deviation (so negatives don't cancel positives), then average the squares. This is the *variance*.
  4. Take the square root to get back to the original units.

  Dataset 2, 4, 4, 4, 5, 5, 7, 9: the mean is 5; the deviations are −3, −1, −1, −1, 0, 0, 2, 4; the squares
  add to 32; 32 ÷ 8 = 4; √4 = **2**. (When the data is a *sample* standing in for a bigger group,
  statisticians divide by n − 1 instead of n. Here that gives about 2.14. Calculators often label the
  two versions "population" and "sample" SD.)
- **Percentiles**: the 95th percentile (p95) is the value that 95% of observations fall at or below.
  Server teams report "p95 latency" because the slowest requests are the ones users complain about.

### Z-scores: "how unusual is this?"
z = (value − mean) ÷ SD tells you how many SDs a value sits from normal. In bell-shaped data, about
95% of values fall within 2 SDs of the mean, so |z| above 3 is rare and worth a look. This is the core of
simple anomaly detection in a SIEM (security information and event management system, the tool that
collects and searches logs): learn a baseline, then alert on large z-scores.

**Analogy (banking):** the mean balance at a branch is useless if one customer is a millionaire;
the median tells you about the typical customer. The SD is how much balances swing, which is why a
fraud model flags a $9,000 transfer from an account whose transfers normally sit within a few
hundred dollars of $200.

## Example: time to contain incidents
A security team's last five incidents took 12, 15, 18, 20 and 95 hours to contain.
1. **Mean:** 12 + 15 + 18 + 20 + 95 = 160; 160 ÷ 5 = **32 hours**.
2. **Median:** sorted, the middle (3rd) value is **18 hours**.
3. Four of five incidents were contained faster than the mean. The 95-hour incident pulled the
   mean up. Report "median 18 h, with one 95-hour outlier" and then investigate the outlier,
   which is where the lessons are.
4. The SD is about 31.6 hours, nearly as large as the mean, which is another sign the data is lopsided.

The same check applies to finance: if a fund's average return is propped up by one spectacular
year, the median year tells you what a typical year felt like.

## Practice
1. Daily failed logins over six days: 2, 3, 3, 5, 7, 10. Find the mean, median, mode and range.
2. A company of 20 staff includes a CEO paid ten times anyone else. Which average best describes a
   typical salary?
3. Two index funds both averaged 7% a year. Fund A's yearly returns have an SD of 2%; Fund B's have an SD
   of 15%. Which is riskier, and why?
4. A dashboard says "p95 page load: 1.2 s". What does that mean?
5. A user normally has 50 logins a day (SD 10). Today it's 85. What is the z-score, and is it worth
   investigating?

*Answers:* mean 5, median 4 (the average of 3 and 5), mode 3, range 8 · the median · Fund B: its returns swing much more from year to year, so any given year is less predictable · 95% of page loads finished in 1.2 s or less · z = (85 − 50) ÷ 10 = 3.5; yes, that's far outside normal.

## Apply it
Open your bank's transaction export (CSV) or a spreadsheet of a month's spending. In a spreadsheet,
use `=AVERAGE()`, `=MEDIAN()`, `=STDEV.S()` and `=PERCENTILE(range, 0.95)` on the purchase amounts.
Compare the mean and median: is a single big purchase (rent, a car repair) distorting the mean? Then
compute a z-score for your largest purchase. This is the same check a fraud model runs on every card
swipe.

## Bridges
The same summaries describe model accuracy in machine learning (ai.ml_basics), campaign results in
marketing analytics (mkt.analytics) and volatility in investing (fin.markets_investing): see the
"Statistics powers three fields" bridge. In security operations, baselines and z-scores are how a
SIEM decides what's abnormal.

## Summary
- Mean, median and mode answer "what's typical" in different ways; check the mean and the median together.
- Outliers drag the mean but barely move the median.
- Standard deviation measures the typical distance from the mean; percentiles describe the tails.
- A z-score says how many SDs a value is from normal, which is the basis of simple anomaly detection.
