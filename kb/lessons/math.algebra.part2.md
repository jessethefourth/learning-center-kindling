---
id: lesson.math_algebra.part2
topic: math.algebra
part: 2
title: "Percentages, interest and exponents"
est_minutes: 35
---

## Learn
Part 1 rearranged formulas made of adding and multiplying. This part uses the same moves on the formulas
you meet in money and networking: percentages, interest and **exponents** (repeated multiplication).

### Percentages are multipliers
"Percent" means "per hundred", so 6% = 0.06. Turn every percentage change into a **multiplier**:
- add 6% → multiply by **1.06**
- take 20% off → multiply by **0.80**
- percent change = (new − old) / old

The multiplier makes reverse problems easy. If a price *after* 6% tax is $53, then
price × 1.06 = 53, so price = 53 / 1.06 = **$50**. (Taking 6% off $53 would be wrong: the 6% was of
the smaller number.)

### Interest: simple vs compound
- **Simple interest:** I = P × r × t (principal × yearly rate × years). The interest never earns interest.
- **Compound interest:** A = P × (1 + r)ⁿ, where n is the number of periods. Each period multiplies the
  balance again, so interest earns interest.

`(1 + r)ⁿ` is an **exponent**: 1.05² means 1.05 × 1.05.

### Undoing an exponent
- To solve for the **base** (the rate), take a root. If 1000 × (1 + r)² = 1210, then (1 + r)² = 1.21,
  so 1 + r = √1.21 = 1.1 and r = 10%.
- To solve for the **exponent** (how many periods), use a logarithm: if 2 = 1.07ⁿ, then
  n = log(2) / log(1.07) ≈ 10.24. A logarithm just answers "what power gives this number?"
  Any calculator (or `python3 -c "import math; print(math.log(2)/math.log(1.07))"`) does it.
- Shortcut: the **rule of 72** says money roughly doubles in 72 / (rate in %) years: 72 / 7 ≈ 10.3 years.

### Powers of two in networking
Exponents are everywhere in IT. With n bits you can make 2ⁿ different values: 8 bits give
2⁸ = 256. That's why a subnet with 8 host bits has 256 addresses, and why each extra bit doubles the
count, the same way each year of compounding multiplies a balance.

**Analogy (banking):** simple interest is a flat fee the bank pays you each year; compound interest is a
sourdough starter, where each feeding grows from everything that grew before.

## Example: comparing two savings offers
You have $1,000 for 2 years. Offer A pays 5% simple interest; offer B pays 5% compounded yearly.
1. A: I = 1000 × 0.05 × 2 = **$100**, so you end with $1,100.
2. B: A = 1000 × 1.05² = 1000 × 1.1025 = **$1,102.50**.
3. Check B year by year: 1000 × 1.05 = 1050; 1050 × 1.05 = 1102.50. Same.

The $2.50 difference is the interest earned on the first year's $50. Over 30 years the gap is huge,
because the exponent keeps multiplying.

## Practice
1. A router's price rises from $80 to $92. What is the percent increase?
2. You paid $106 including a 6% tax. What was the price before tax?
3. Simple interest on $2,000 at 4% for 3 years?
4. $500 compounded at 10% a year for 2 years grows to what?
5. A balance went from $1,000 to $1,210 in 2 years of yearly compounding. What was the rate?
6. How many addresses do 5 host bits give?

*Answers:* (92 − 80) / 80 = 15% · 106 / 1.06 = $100 · 2000 × 0.04 × 3 = $240 · 500 × 1.21 = $605 · √1.21 = 1.1, so 10% · 2⁵ = 32.

## Apply it
Open the details of one savings account or loan you have (or a bank's published savings rate). Use
A = P × (1 + r)ⁿ to work out what $1,000 would be after 1, 5 and 10 years at that rate, then check the
rule of 72 against your 10-year figure. If the account compounds monthly, use r / 12 per period and
n = 12 × years, and notice how little that changes versus yearly.

## Bridges
Compound growth is the core of **fin.time_value_money**, and 2ⁿ is the counting rule in
**net.subnetting** and **math.logic_boolean**. Part 1's rearranging covers **elec.ohms_law**; here the
same skill handles percentages that show up in power factor and efficiency in **elec.ac_theory**.

## Summary
- Turn percentages into multipliers: +6% is × 1.06, −20% is × 0.80.
- Reverse a percentage by dividing by the multiplier, not by subtracting the percent.
- Simple interest: I = P × r × t. Compound: A = P × (1 + r)ⁿ.
- Undo an exponent with a root (to find the rate) or a logarithm (to find the number of periods).
- n bits give 2ⁿ values: the same exponent idea drives subnetting.
