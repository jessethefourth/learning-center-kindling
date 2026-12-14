---
id: lesson.fin_banking_system.part2
topic: fin.banking_system
part: 2
title: "The Federal Reserve: monetary policy and the banks' bank"
est_minutes: 35
sources:
  - https://www.federalreserve.gov/faqs/what-economic-goals-does-federal-reserve-seek-to-achieve-through-monetary-policy.htm
  - https://www.federalreserve.gov/aboutthefed/section2a.htm
  - https://www.federalreserve.gov/monetarypolicy/fomc.htm
  - https://www.federalreserve.gov/monetarypolicy/policytools.htm
  - https://www.federalreserve.gov/monetarypolicy/reserve-balances.htm
  - https://www.federalreserve.gov/monetarypolicy/files/FOMC_LongerRunGoals_202508.pdf
  - https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm
---

## Learn
Part 1 showed one bank's balance sheet. Banks also need a bank: somewhere to hold their own money, settle
with each other and borrow in an emergency. In the US that is the **Federal Reserve** ("the Fed").

### How the Fed is built
- **Board of Governors** in Washington: seven governors.
- **12 regional Reserve Banks**, each serving a district (Pennsylvania is split between the
  Philadelphia and Cleveland districts).
- **FOMC** (Federal Open Market Committee): 12 voting members: the seven governors, the president of the
  New York Fed, and four of the other eleven Reserve Bank presidents on one-year rotating terms. It holds
  eight scheduled meetings a year and sets the stance of monetary policy.

### What the Fed is trying to do
Congress gave the Fed the goals of **maximum employment, stable prices and moderate long-term interest
rates** (the Federal Reserve Act, section 2A). The first two are called the **dual mandate**. The FOMC
reads "stable prices" as **2 percent inflation** over the longer run, measured by the PCE price index.

### The main lever: the federal funds rate
The **federal funds rate** is the overnight rate at which banks lend reserve balances to each other. The
FOMC sets a **target range** for it. Other rates (savings accounts, car loans, credit cards, and, more
loosely, mortgages) tend to move with it.
- Inflation too high: raise the range, borrowing gets dearer, spending cools.
- Economy weak: cut the range, borrowing gets cheaper, spending picks up.

### The tools that steer it
The Fed lists these among its policy tools:

| Tool | Plain-language job |
| --- | --- |
| **Interest on reserve balances (IORB)** | The rate the Fed pays banks on money held in their Fed accounts. Why lend overnight for less than the Fed pays? It acts as a guide rail for the funds rate. |
| **Overnight reverse repos (ON RRP)** | Lets money market funds and others park cash with the Fed overnight, putting a floor under short-term rates. |
| **Discount window** | The Fed lends to banks against collateral. This is the emergency exit from part 1's bank run. |
| **Open market operations** | Buying or selling Treasury securities, which adds or drains reserves. |
| **Reserve requirements** | Currently 0 percent (since March 2020). |

### The banks' bank: master accounts and payments
Each bank that uses Fed services holds a **master account** at its Reserve Bank. Those balances are the
reserves from part 1, and they're the money banks use to pay each other. The Reserve Banks also operate
payment systems: **Fedwire Funds** (large-value wires), **FedACH** and the **FedNow** instant payment
service. Part 2 of the payments topic follows a payment across them.

**Analogy (IT support):** the Fed is the domain controller for money. Banks are member servers; their
master accounts are trusted machine accounts. Interest rate policy is like a group policy pushed to every
member: individual servers can still behave differently, but the defaults shift everywhere.

### Where security fits
Because Fed payment services move central bank money between master accounts, access to them is tightly
controlled: banks connect through dedicated Fed channels, and a compromised bank operator workstation is a
direct route to sending real money. Central banks and payment operators are high-value targets, which is
why FinTech security jobs exist around these connections.

## Example: following a rate decision
Suppose inflation has been running well above 2 percent and the FOMC raises its target range by a quarter
point.
1. The Fed raises IORB in step, so banks won't lend reserves overnight for less than the new rate.
2. Overnight lending between banks moves into the new range.
3. Banks raise their prime rate; new credit-card and variable loan rates follow within weeks.
4. Higher savings rates make saving slightly more attractive than spending.
5. Fixed-rate bonds already held by banks lose market value (part 1's interest rate risk).
6. Over months, slower borrowing and spending should ease inflation. Policy works with long and uneven lags,
   which is why the FOMC watches data at every meeting.

## Practice
1. How many voting members does the FOMC have, and which Reserve Bank president always votes?
2. What inflation rate does the FOMC aim for over the longer run, and which price index does it use?
3. The FOMC wants to cool an overheating economy. Does it raise or lower the target range?
4. A bank is solvent but facing a sudden wave of withdrawals. Which Fed tool is designed for this?
5. What is the reserve requirement ratio on checking-type accounts today?
6. Which three goals does the Federal Reserve Act give the Fed for monetary policy?

*Answers:* 12; New York · 2 percent, PCE price index · raise it · the discount window · 0 percent · maximum employment, stable prices, moderate long-term interest rates.

## Apply it
Open the FOMC's most recent statement on federalreserve.gov (Monetary Policy, then FOMC, then the latest
statement). Write three lines: the current target range, the reason the statement gives, and whether any
member dissented. Then check the savings rate on one of your own accounts and note whether it moved after
the last change. Do this again after the next meeting to see the chain from part 2's example in real life.

## Bridges
Payment rails (fin.payments_rails) run on the master accounts described here. Time value of money
(fin.time_value_money) is the math behind why rate changes move loan payments and bond prices, and markets
(fin.markets_investing) react to every FOMC statement. Spanish news (es.news_reading) covers the same
decisions for the European Central Bank (el BCE, los tipos de interés).

## Summary
- The Fed: Board of Governors, 12 Reserve Banks, and the 12-member FOMC that meets eight times a year.
- Goals: maximum employment, stable prices (2 percent PCE inflation) and moderate long-term interest rates.
- Main lever: the federal funds target range, steered with IORB, ON RRP, open market operations and the discount window.
- Reserve requirements are 0 percent; banks hold reserves in Fed master accounts and settle payments there.
- Fed-run payment systems (Fedwire, FedACH, FedNow) are critical infrastructure and prime targets.
