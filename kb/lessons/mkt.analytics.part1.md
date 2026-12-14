---
id: lesson.mkt_analytics.part1
topic: mkt.analytics
part: 1
title: "Measuring campaigns: funnels, conversion rate and attribution"
est_minutes: 35
---

## Learn
Marketing analytics answers one question: **did the money and effort we spent change what people did?**
Everything else (dashboards, tags, reports) is plumbing for that question.

### The funnel
Most campaigns are measured as a **funnel**: a sequence of steps where some people drop out at each one.

| Stage | What you count | Example metric |
| --- | --- | --- |
| Reach | People who saw the ad or post | Impressions |
| Interest | People who clicked | Click-through rate (CTR) = clicks ÷ impressions |
| Action | People who did the thing you wanted (bought, signed up) | Conversion rate = conversions ÷ visitors (or clicks) |
| Value | Money that came back | Revenue, average order value (AOV) |

A **conversion** is whatever goal you define: a purchase, a newsletter sign-up, a booked table. Define it
*before* the campaign starts, or you'll be tempted to pick whichever number looks best afterwards.

### Money metrics
- **CPC** (cost per click) = ad spend ÷ clicks.
- **CPA** or **CAC** (cost per acquisition / customer acquisition cost) = spend ÷ new customers.
- **ROAS** (return on ad spend) = revenue from the ads ÷ ad spend. A ROAS of 3 means $3 back per $1.
  Revenue isn't profit: a ROAS of 3 on a product with a 25% margin still loses money.

### Vanity metrics vs actionable metrics
**Vanity metrics** (likes, page views, followers) go up and feel good but don't tell you what to do.
**Actionable metrics** tie to a decision: "the Instagram ad converts at 2%, the email at 6%, so move budget
to email." Ask of every number: *what would I do differently if it doubled or halved?*

### Where the data comes from
- **UTM parameters:** tags added to a link so the analytics tool knows where a visitor came from, e.g.
  `?utm_source=newsletter&utm_medium=email&utm_campaign=spring_menu`. They're just text in the URL, so anyone
  can see (and fake) them.
- **Tags and pixels:** small scripts or 1×1 images on a page that report visits and actions back to an
  analytics or ad company. Part 2 covers why they matter for privacy and security.
- **First-party data:** what you collect directly (your own orders, your own server logs). **Third-party
  data:** what an outside company collects about people across many sites.

### Attribution
A customer sees an Instagram ad Monday, reads your email Wednesday and buys after a Google search Friday.
Which channel gets credit? That's **attribution**:
- **Last-click:** all credit to the final touch (Google search). Simple, but undervalues awareness ads.
- **First-click:** all credit to the first touch (Instagram).
- **Linear / multi-touch:** credit split across touches.
No model is "true". Each is a lens; pick one, use it consistently, and remember its bias.

**Analogy (kitchen):** a funnel is a dinner service. 200 covers booked (reach), 180 showed up (interest),
150 ordered dessert (conversion). Attribution is arguing whether the dessert sold because of the server's
pitch, the menu photo or the table-side cart. Every station claims the credit; the chef has to pick a rule.

## Example: a café's newsletter vs Instagram campaign
A café spends $300 on Instagram ads and $40 on its email tool in one month.

| | Instagram | Email |
| --- | --- | --- |
| Spend | $300 | $40 |
| Clicks to the order page | 1,500 | 400 |
| Orders | 30 | 24 |
| Revenue | $900 | $720 |

- Conversion rate: Instagram 30 ÷ 1,500 = **2%**; email 24 ÷ 400 = **6%**.
- CPC: Instagram $300 ÷ 1,500 = **$0.20**; email $40 ÷ 400 = **$0.10**.
- CPA: Instagram $300 ÷ 30 = **$10**; email $40 ÷ 24 ≈ **$1.67**.
- ROAS: Instagram $900 ÷ $300 = **3.0**; email $720 ÷ $40 = **18.0**.

Email looks far better, but notice the bias: email goes to people who *already* know the café. Instagram
may be what got them on the list in the first place. That's the attribution problem in one table.

## Practice
1. An ad got 20,000 impressions and 300 clicks. What's the CTR?
2. A landing page had 800 visitors and 20 purchases. What's the conversion rate?
3. You spent $500 and got 25 new customers. What's the CAC?
4. A campaign cost $200 and brought in $500 of revenue. What's the ROAS? Is the campaign profitable if the
   product margin is 30%?
5. Your boss celebrates "10,000 new followers this month." Vanity or actionable? What would you ask next?
6. A customer clicks a Facebook ad, later clicks an email link and buys. Under last-click attribution, which
   channel gets the credit?

*Answers:* 300 ÷ 20,000 = 1.5% · 20 ÷ 800 = 2.5% · $500 ÷ 25 = $20 · ROAS 2.5; no: 30% of $500 = $150
gross profit, less than the $200 spent · vanity; ask how many of them visited, signed up or bought · email.

## Apply it
Open the last three marketing emails in your inbox (a shop, a bank, a restaurant). Hover over or copy a link
from each and look for `utm_` parameters. Write down the `utm_source`, `utm_medium` and `utm_campaign` values.
For each, guess what conversion the sender is measuring and what funnel step the email sits in. Bonus: note any
long random-looking parameter (a click ID); that's a per-recipient identifier, which part 2 returns to.

## Bridges
Conversion rates and A/B tests are applied statistics (bridge: statistics powers three fields, with
math.statistics and ai.ml_basics). Average order value and margins tie straight to cul.food_costing and
mkt.merchandising: a campaign is only good if the orders it brings in are profitable.

## Summary
- Measure campaigns as a funnel: reach, clicks, conversions, value; define the conversion before you start.
- Key formulas: CTR = clicks ÷ impressions, conversion rate = conversions ÷ visitors, CAC = spend ÷ customers, ROAS = revenue ÷ spend.
- Revenue isn't profit: check ROAS against the product's margin.
- UTM tags, pixels and first-party data are where numbers come from.
- Attribution models (last-click, first-click, multi-touch) each carry a bias; pick one and use it consistently.
