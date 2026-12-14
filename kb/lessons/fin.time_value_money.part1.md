---
id: lesson.fin_time_value_money.part1
topic: fin.time_value_money
part: 1
title: "Time value of money: compounding, present value and payments"
est_minutes: 40
sources:
  - https://www.consumerfinance.gov/rules-policy/regulations/1030/2/
  - https://www.consumerfinance.gov/rules-policy/regulations/1030/A
---

## Learn
A dollar today is worth more than a dollar next year, because today's dollar can earn interest in the
meantime (and inflation erodes the later one). Every loan, savings account, retirement plan and "is solar
worth it?" question comes down to moving money through time with a few formulas.

### Simple vs compound interest
- **Simple interest** pays only on the original amount: `interest = P × r × t`.
- **Compound interest** pays interest on earlier interest: `FV = PV × (1 + r)^n`.

`PV` is present value (money now), `FV` is future value, `r` is the rate **per period**, `n` is the number
of periods. If the rate is annual but interest compounds monthly, use `r = annual rate ÷ 12` and
`n = years × 12`.

### APR vs APY
- **APR** (annual percentage rate) on a loan or card is the stated yearly rate, without the effect of
  compounding within the year.
- **APY** (annual percentage yield) on a deposit includes compounding. Regulation DD (the Truth in Savings
  rule the CFPB administers) requires banks to quote deposit returns as APY, so savings accounts can be
  compared fairly.
- Conversion: `APY = (1 + APR ÷ m)^m − 1`, where `m` is compounding periods per year.

### Present value: running the clock backwards
`PV = FV ÷ (1 + r)^n`. This answers "what is a future amount worth today?" The rate you divide by is
the **discount rate**: what you could otherwise earn.

### The rule of 72
Years to double ≈ 72 ÷ (rate in percent). At 6%, about 12 years. It's a mental shortcut that's close for
rates between roughly 4% and 12%.

### Streams of payments (annuities)
A steady payment each period is an **annuity** (here meaning any equal payment stream, not only the
insurance product).
- Future value of payments: `FV = PMT × ((1 + r)^n − 1) ÷ r`
- Loan payment: `PMT = P × r ÷ (1 − (1 + r)^−n)`
- Present value of payments: `PV = PMT × (1 − (1 + r)^−n) ÷ r`

**Analogy (kitchen):** compounding is a sourdough starter. You feed it, it grows, and the new growth
itself grows the next day. Skip the early feedings and you can't catch up later by feeding more: time
in the jar does most of the work.

## Example: the same five formulas, worked
```python
# Run with: python3 tvm.py
pv = 1000
print(pv * (1 + 0.05 * 3))          # simple, 5% for 3 years  -> 1150.00
print(pv * (1.05 ** 3))             # compound annually       -> 1157.63
print((1 + 0.05 / 12) ** 12 - 1)    # APY of 5% APR monthly   -> 0.05116 (5.12%)
print(10000 / 1.04 ** 5)            # PV of $10,000 in 5 yrs at 4% -> 8219.27
r, n = 0.06 / 12, 60
print(20000 * r / (1 - (1 + r) ** -n))  # $20,000 car loan, 6% APR, 60 months -> 386.66
```
1. **Simple vs compound:** $1,000 at 5% for 3 years earns $150 simple ($1,150), but compounds to
   $1,000 × 1.157625 = **$1,157.63**. The extra $7.63 is interest on interest.
2. **APY:** 5% APR compounded monthly = (1.0041667)^12 − 1 ≈ **5.12% APY**.
3. **Present value:** $10,000 five years from now at 4% is worth $10,000 ÷ 1.21665 = **$8,219.27** today.
4. **Loan payment:** $20,000 at 6% APR for 60 months → **$386.66 a month**. Total paid = $386.66 × 60 =
   $23,199.60, so about **$3,200** of interest.
5. **Saving monthly:** $200 a month for 10 years at 6% compounded monthly (r = 0.005, n = 120):
   $200 × (1.005^120 − 1) ÷ 0.005 ≈ **$32,775.87**, of which $24,000 is your own deposits.

## Practice
1. $5,000 at 7% compounded annually for 20 years: what's the future value (to the nearest dollar)?
2. Using the rule of 72, roughly how many years does money take to double at 8%?
3. A card has a 12% APR compounded monthly. What is the effective annual rate (to two decimals)?
4. Someone promises you $8,000 in 3 years. At a 6% discount rate, what is it worth today?
5. Which is the better deposit offer: 4.00% APY, or 3.95% APR compounded daily?

*Answers:* $5,000 × 1.07^20 ≈ $19,348 · about 9 years (72 ÷ 8) · (1.01)^12 − 1 ≈ 12.68% · $8,000 ÷ 1.06^3 ≈ $6,716.95 · the 3.95% APR offer: (1 + 0.0395 ÷ 365)^365 − 1 ≈ 4.03% APY, slightly more than 4.00% (always compare APY to APY).

## Apply it
Open a terminal and save the Example code as `tvm.py`. Change the loan line to match a real loan or card
you have (or a car you're considering): balance, APR and months. Compare the monthly payment and total
interest with what your lender's statement or offer says. Then change `n` to a shorter term and see how
much interest that saves.

## Bridges
bridge.solar_finance: whether solar panels pay off is a present-value-of-payments problem (the yearly
savings) set against an upfront electrical install (elec.solar_pv). The same math values bonds and stocks in
fin.markets_investing and explains why early retirement contributions (fin.personal_finance) matter most.

## Summary
- Compound interest earns interest on interest: `FV = PV × (1 + r)^n`, with r and n in the same periods.
- APY includes compounding; Regulation DD makes banks quote deposit returns as APY.
- Present value discounts future money: `PV = FV ÷ (1 + r)^n`.
- Rule of 72: years to double ≈ 72 ÷ rate.
- Annuity formulas give loan payments and the growth of regular savings.
