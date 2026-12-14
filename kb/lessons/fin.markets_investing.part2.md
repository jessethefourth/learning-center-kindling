---
id: lesson.fin_markets_investing.part2
topic: fin.markets_investing
part: 2
title: "Risk, diversification and investment fraud"
est_minutes: 35
sources:
  - https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/diversify-your-investments
  - https://www.investor.gov/additional-resources/general-resources/publications-research/info-sheets/beginners-guide-asset
  - https://www.finra.org/investors/insights/pump-and-dump-scams
  - https://www.finra.org/investors/insights/investment-group-imposter-scams
  - https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/updated-11
---

## Learn
Part 1 named the ingredients. This part is about risk: why returns and risk travel together, how
diversification works, and how fraudsters exploit both. It stays general; it is not advice about your own
portfolio.

### Risk and return travel together
Investors want to be paid for taking risk. Cash in an insured account barely moves; bonds move a little;
stocks can rise or fall a lot in a year. Over long periods, riskier assets have tended to earn more,
**but with no guarantee**, and the bad years can be very bad. Risk is usually measured as **volatility**:
how widely returns swing around their average (the standard deviation from statistics).

| Asset | Typical swings | Main risks |
| --- | --- | --- |
| Insured cash | Very small | Inflation eats its value |
| Bonds | Moderate | Interest rates, credit (default) |
| Stocks | Large | Market falls, company failure |

### Diversification
Diversification means not putting everything in one place. Losses in one holding can be offset by others
that behave differently. The SEC's Investor.gov is careful here: diversification **can't guarantee** you
won't lose money when the market drops, but it improves the odds that losses are smaller.

Two layers:
- **Asset allocation:** the split between stocks, bonds and cash. It's driven by your time horizon and
  your tolerance for watching the balance fall.
- **Diversification within each class:** many companies, sectors and countries, not five tech stocks.
  Picking an allocation alone doesn't diversify you.

**Rebalancing** brings the mix back to the plan after markets move it.

**Analogy (security):** diversification is defence in depth. No single control stops every attack, and
no single investment survives every market. You layer things that fail differently so one failure isn't
fatal. Concentrating everything in one stock is a single point of failure.

### Fees and time
A 1% yearly fee sounds tiny, but it's charged on the whole balance every year and compounds. Over decades
it can consume a large share of growth, which is the case for low-cost index funds you met in part 1.

### Investment fraud: the security angle
Markets attract the same attackers you study in security, using the same social engineering.
- **Pump and dump:** promoters hype a cheap, thinly traded stock (often on social media or in chat groups)
  so the price jumps, then sell their own shares and the price collapses.
- **"Investment group" imposters:** ads or unsolicited texts invite you to an "investment club" in an
  encrypted chat, often fronted by a fake persona copied from a real, clean-record professional. FINRA
  warns a request for a **screenshot of your account** confirming a trade is a red flag: disengage.
- **Account takeover:** stolen brokerage logins used to sell holdings and wire the cash out, or to buy a
  pumped stock with your money.

Defences regulators recommend:
- Check anyone selling investments on **FINRA BrokerCheck** (brokers) or the SEC's **Investment Adviser
  Public Disclosure** site (advisers), and call the firm on a number you looked up yourself.
- Be suspicious of guaranteed high returns, pressure to act now and unsolicited tips.
- Protect the brokerage account like any high-value account: unique password, the strongest MFA it offers,
  and alerts on logins, trades and withdrawals.

## Example: two portfolios, one bad year
Two hypothetical $10,000 portfolios face a year in which stocks fall 30% and bonds gain 2%.
- **A:** 100% in one company's stock, which falls 30% → $10,000 × 0.70 = **$7,000**.
- **B:** 60% stock index fund, 40% bond fund.
  - Stocks: $6,000 × 0.70 = $4,200
  - Bonds: $4,000 × 1.02 = $4,080
  - Total **$8,280**, a 17.2% loss.

B still lost money (diversification isn't a guarantee), but less. Portfolio A also carries a risk B
doesn't: the single company could go to zero. To rebalance B back to 60/40: 60% of $8,280 = $4,968 in
stocks, so move $768 from bonds to stocks.

## Practice
1. In the example's bad year, what would a 40% stock / 60% bond version of portfolio B be worth?
2. True or false: a diversified portfolio cannot lose money.
3. What's the difference between asset allocation and diversification?
4. A stranger in a chat group asks you to send a screenshot showing you bought the stock they recommended.
   What should you do?
5. Which free regulator tools check a broker's and an investment adviser's registration?
6. Name the security principle diversification resembles.

*Answers:* $4,000 × 0.70 = $2,800 plus $6,000 × 1.02 = $6,120, total $8,920 · false · allocation is the split between asset classes; diversification is spreading within and across them · disengage; it's a known scam tactic · FINRA BrokerCheck and the SEC's Investment Adviser Public Disclosure · defence in depth (no single point of failure).

## Apply it
Do a security review of one financial account you already have (a brokerage, retirement or bank account).
Check: unique password in your password manager; the strongest MFA offered (a security key or authenticator
app over SMS where possible); alerts turned on for logins, trades or transfers and changes to contact
details; and a trusted contact on file if the firm offers it. Write down any gap and fix it, the same way
you'd harden a server.

## Bridges
Statistics (math.statistics) supplies volatility and correlation, the measures behind diversification:
the same ideas explain model accuracy and A/B tests. Threats and attacks (sec.threats_attacks) covers the
social engineering behind pump-and-dump and imposter scams, and fraud and risk (fin.fraud_risk) looks at
how firms detect it.

## Summary
- Higher expected return comes with higher risk; nothing guarantees returns.
- Asset allocation splits money across classes; diversification spreads within them; rebalancing restores the plan.
- Diversification reduces, but doesn't eliminate, losses: it's defence in depth for money.
- Fees compound against you; low-cost index funds keep more of the return.
- Pump-and-dump and imposter "investment groups" use social engineering; verify with BrokerCheck and harden your accounts.
