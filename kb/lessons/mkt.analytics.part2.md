---
id: lesson.mkt_analytics.part2
topic: mkt.analytics
part: 2
title: "A/B tests, consent and the security cost of tracking scripts"
est_minutes: 40
sources:
  - https://www.edpb.europa.eu/system/files/2024-10/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_v2_en_0.pdf
  - https://oag.ca.gov/privacy/ccpa
  - https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2023/03/lurking-beneath-surface-hidden-impacts-pixel-tracking
  - https://blog.pcisecuritystandards.org/new-information-supplement-payment-page-security-and-preventing-e-skimming
  - https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a
---

## Learn
Part 1 measured what happened. This part asks two harder questions: **did our change cause it?** (A/B
testing) and **were we allowed to collect it, and did collecting it open a hole?** (privacy and security).

### A/B testing in plain language
An **A/B test** splits visitors at random: half see version A (the **control**, what you have now), half see
version B (the **variant**, one change). Because the split is random, the only systematic difference between
the groups is your change, so a difference in conversion rate is evidence the change caused it.

Rules that keep a test honest:
1. **Change one thing** (the button text, *or* the price, not both).
2. **Decide the goal metric and the sample size before starting.** Small samples swing wildly by chance.
3. **Don't peek and stop early.** Checking daily and stopping the moment B looks ahead is like flipping a coin
   until you get three heads in a row and declaring the coin biased.
4. **Check significance.** A common rule of thumb: for two conversion rates, compute a z-score (the gap divided
   by its standard error); |z| above about 1.96 means a gap that big would happen by chance less than 5% of the
   time if there were no real difference. That's "significant at the 95% level", not proof.

**Analogy (security):** an A/B test is a controlled detection-rule trial. You don't judge a new IDS rule on one
quiet afternoon; you run it against the same traffic as the old rule long enough for the alert counts to mean
something, and you decide in advance what "better" means (fewer false positives at the same catch rate).

### Privacy: what you're allowed to collect
Analytics works by putting identifiers on people's devices and reading them back. Laws treat that seriously:
- **EU (ePrivacy Directive, Article 5(3)):** storing or reading information on a user's device (cookies and
  similar) needs the user's **consent**, unless it's strictly necessary for a service the user asked for (like
  a shopping-cart cookie). The European Data Protection Board's Guidelines 2/2023 (final version adopted
  October 2024) say the rule also reaches newer techniques, including **tracking pixels, URL tracking and
  unique identifiers**, not just cookies. Consent must be a real choice, collected *before* the tracking fires.
- **California (CCPA, as amended):** consumers can tell a business to **stop selling or sharing** their
  personal information. A business that sells or shares must offer a "Do Not Sell or Share My Personal
  Information" link, and must honor a browser's **Global Privacy Control (GPC)** signal as a valid opt-out.
- **US federal (FTC):** there's no single federal privacy law, but the FTC acts against unfair or deceptive
  practices. In 2023 its technologists warned that **tracking pixels** are invisible to most users, can send
  what people buy or type into forms to third parties, and that hashing an email before sending it doesn't
  reliably anonymize it.

The habit that keeps you out of trouble everywhere is **data minimization**: collect only what answers a real
question, keep it only as long as needed, and prefer first-party, aggregate counts over per-person tracking.

### Security: every tag is someone else's code on your page
A tracking tag is JavaScript loaded from another company's server. It runs with the same power as your own
code: it can read the page, including anything typed into a form. If that vendor is compromised, or a tag is
injected through a vulnerable plugin, attackers can **skim card numbers** as shoppers type them. This is called
**e-skimming** (the "Magecart" attacks).

PCI DSS v4.0.1 answers this with two requirements for **payment pages**, mandatory since 31 March 2025:
- **6.4.3:** keep an inventory of every script on the payment page, with a written reason it's needed, a way to
  confirm it's authorized, and a way to check its integrity.
- **11.6.1:** detect unauthorized changes to the payment page's scripts and security-relevant HTTP headers.

Merchants that fully outsource card entry to a PCI-compliant provider can validate with the short **SAQ A**
(self-assessment questionnaire A). In January 2025 the PCI Council removed 6.4.3 and 11.6.1 from SAQ A and
replaced them with an eligibility criterion: the merchant must confirm its site isn't susceptible to attacks
from scripts that could affect its e-commerce systems. So "we outsourced checkout" doesn't mean "scripts are
not our problem."

The practical rule: **no marketing tags on checkout pages.** Measure the conversion on the *confirmation* page
with first-party, server-side counting instead.

## Example: testing a checkout button, safely
A shop tests button text on its product page: A = "Buy now", B = "Add to bag". 10,000 visitors are split at
random, 5,000 each, and the run length was set in advance at two weeks.

| | Visitors | Purchases | Conversion |
| --- | --- | --- | --- |
| A (control) | 5,000 | 150 | 3.0% |
| B (variant) | 5,000 | 190 | 3.8% |

- Relative lift: (3.8 − 3.0) ÷ 3.0 ≈ **26.7%**.
- Significance check: pooled rate = 340 ÷ 10,000 = 3.4%. Standard error = √(0.034 × 0.966 × (1/5,000 + 1/5,000))
  ≈ 0.00362. z = 0.008 ÷ 0.00362 ≈ **2.2**, above 1.96, so the gap is unlikely to be chance alone.

How it was measured matters as much as the result:
- The test assignment uses a first-party cookie, so EU visitors see it only after consenting (or the test runs
  on consenting visitors only).
- Purchases are counted by the shop's own server when an order is created, not by an ad pixel on the payment
  page. The payment page loads only the payment provider's script, which is listed in the script inventory.

## Practice
1. Why must visitors be assigned to A or B *at random*, rather than letting them choose?
2. A test has 1,000 visitors per arm: A converts 26, B converts 34. The z-score works out to about 1.05. Should
   you declare B the winner?
3. Under the EU rule, does a shopping-cart cookie need consent? Does an analytics cookie normally?
4. Which browser signal must California-covered businesses honor as an opt-out of sale or sharing?
5. Which two PCI DSS v4.0.1 requirements deal with scripts on payment pages, and what does each do?
6. A marketer wants the ad platform's pixel on the card-entry page "to track checkouts." What do you suggest
   instead?

*Answers:* random assignment makes the change the only systematic difference; self-selected groups differ in
other ways · no: |z| ≈ 1.05 is below 1.96, so the gap could easily be chance; keep running to the planned
sample size · no, it's strictly necessary for a service the user asked for; yes, analytics normally needs
consent · Global Privacy Control (GPC) · 6.4.3 inventories, authorizes and integrity-checks payment-page
scripts; 11.6.1 detects unauthorized changes to them and to security headers · keep tags off payment pages
and count conversions first-party on the confirmation page or server side.

## Apply it
Pick an online shop you use. In Firefox or Chromium, open the developer tools (F12), go to the **Network**
tab, tick "Disable cache", and load (1) the home page and (2) the cart page. Don't enter card details. List the
domains that aren't the shop's own (filter by domain or sort by the Domain column). For each, guess its job
(analytics, ads, payments, fonts). Then answer: did any third-party requests fire *before* you clicked the cookie
banner? Compare with Kindling: its `backend/app/security.py` sends a Content-Security-Policy of
`script-src 'self'`, which is why the browser refuses any script from another site, and CLAUDE.md forbids
analytics outright.

## Bridges
This is where marketing meets your security career: script inventories and change detection on payment pages
are PCI DSS work (fin.compliance), and e-skimming is a supply-chain and injection problem from sec.appsec_owasp.
The significance check is the same statistics that judges model accuracy and investment risk (math.statistics).

## Summary
- A/B tests randomize visitors so the change is the only systematic difference; fix the sample size first and don't stop early.
- |z| above about 1.96 means the gap is unlikely to be chance at the 95% level; it isn't proof.
- EU law needs consent before non-essential cookies, pixels and similar tracking; California requires honoring opt-outs, including GPC.
- Every tag is third-party code that can read your page; PCI DSS 6.4.3 and 11.6.1 control scripts on payment pages.
- Minimize data and keep marketing tags off checkout; count conversions first-party.
