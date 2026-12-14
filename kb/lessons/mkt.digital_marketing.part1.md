---
id: lesson.mkt_digital_marketing.part1
topic: mkt.digital_marketing
part: 1
title: "Digital channels map, content marketing and email"
est_minutes: 35
sources:
  - https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
  - https://support.google.com/a/answer/81126
---

## Learn
**Digital marketing** is reaching and keeping customers through online channels: websites, search,
email, social media and online ads. This part gives you the map and then goes deep on the two channels
a small business owns outright: **content** and **email**. Part 2 covers social media and paid ads, and
how to measure them.

### The map: owned, earned, paid
| Type | What it is | Examples | Trade-off |
| --- | --- | --- | --- |
| **Owned** | Channels you control | Your website, blog, email list | Slow to build, but nobody can take it away or raise the rent |
| **Earned** | Attention others give you for free | Reviews, shares, press mentions, search results you rank in | Credible, but you can't switch it on |
| **Paid** | Attention you buy | Search ads, social ads, sponsored posts | Fast and controllable, but stops the day the budget stops |

**Security analogy:** owned media is your own on-premises server, paid media is renting cloud capacity
by the hour, and earned media is reputation, which you can't buy but can lose quickly. A good plan
uses all three, just as a good architecture doesn't rest on one provider.

A simple way to think about what each piece of marketing is for is a **funnel**:
1. **Awareness:** a stranger learns you exist (a social post, a search result).
2. **Consideration:** they compare (reading your guide, your reviews).
3. **Conversion:** they act (buy, book, sign up). Any wanted action is called a *conversion*.
4. **Retention:** they come back (email, loyalty).

Different channels are good at different stages. Ads and social are strong at the top; email is strong
at the bottom and for retention.

### Content marketing
**Content marketing** means publishing useful material (articles, videos, recipes, how-to guides)
that your audience actually wants, so they find you, trust you and remember you. A bakery posting a
sourdough troubleshooting guide is doing content marketing: the guide helps people even if they never
buy, and some of them will.

Good content answers a real question your customer has. It is not an advert dressed up as an article.
That same "useful to people first" idea is exactly what Google asks for in search, which you'll meet in
mkt.seo.

### Email: the channel you own
An **email list** is permission to contact people. It's usually built with an **opt-in**: a sign-up
form, often with a reason to join (a discount, a newsletter, a free guide). Key ideas:
- **Segmentation:** splitting the list into groups (new subscribers, regulars, lapsed customers) so each
  gets relevant messages.
- **Automation:** messages sent by a trigger, such as a welcome email on sign-up or a reminder after an
  abandoned cart.
- **Open rate and click rate:** what share of recipients opened or clicked. Treat open rates loosely:
  some mail apps load images automatically, which inflates them.

### The rules for commercial email (US)
In the US, the **CAN-SPAM Act** covers commercial email, and the FTC's compliance guide says it makes
no exception for business-to-business email. Its main requirements, per the FTC:
- Header information ("From", "To", "Reply-To") must be accurate and identify the sender.
- The subject line must not be deceptive.
- The message must say clearly that it is an advertisement.
- It must include a valid physical postal address.
- It must tell people how to opt out, and opt-outs must be honoured within 10 business days.
- Hiring an email company doesn't move your legal responsibility to them.
The FTC guide states penalties of up to $53,088 per violating email.

Mailbox providers add their own technical rules. Google's guidelines for sending to Gmail require all
senders to set up SPF or DKIM, keep the spam rate reported in Postmaster Tools below 0.3%, and use TLS.
Senders of more than 5,000 messages a day to Gmail also need SPF, DKIM *and* DMARC, and one-click
unsubscribe on marketing mail. You know SPF, DKIM and DMARC from the security side as anti-spoofing
controls; here they decide whether marketing mail reaches the inbox at all.

## Example: a café's welcome email
A café adds a "join our list, get a free pastry" form to its website and at the till (a tablet sign-up).
New subscribers get one automated welcome email:

- **From:** "Riverside Café" with the café's real address in the From line, so it is honest about the
  sender.
- **Subject:** "Your free pastry is inside", which is true: the coupon is in the email.
- **Body:** the coupon code, three photos of this week's specials, a link to the opening hours page.
- **Footer:** "This is a promotional email from Riverside Café", the café's postal address, and a clear
  one-click "Unsubscribe" link that is honoured right away.

Funnel check: the form is at the conversion stage (a visitor becomes a subscriber), and the welcome
email starts retention. Owned/earned/paid check: the list is owned media.

## Practice
1. A food blogger writes about your restaurant without being asked or paid. Owned, earned or paid?
2. Which funnel stage is an email reminding a past customer to rebook?
3. Name two things CAN-SPAM requires in every commercial email.
4. A customer unsubscribes. Under CAN-SPAM, how long do you have to honour it?
5. Does CAN-SPAM exempt emails sent from one business to another?
6. Your shop sends 8,000 marketing emails a day to Gmail users. Besides SPF and DKIM, what authentication
   does Google require, and what kind of unsubscribe?

*Answers:* 1. Earned. · 2. Retention. · 3. Any two of: accurate header info, non-deceptive subject, identified as an ad, valid postal address, a working opt-out. · 4. 10 business days. · 5. No, B2B email is covered. · 6. DMARC, and one-click unsubscribe.

## Apply it
Open your own inbox (aerc or the Gmail web app) and pick three marketing emails from businesses you use.
For each, check: is the sender honest in the From line, does the subject match the content, is there a
postal address, and is there a clear unsubscribe link? Then in Gmail use "Show original" on one of them
and find the SPF, DKIM and DMARC results ("PASS" or "FAIL"). Unsubscribe from one list you no longer
read and note whether it was really one click.

## Bridges
Email authentication is shared ground with security: SPF, DKIM and DMARC protect against phishing and
also decide marketing deliverability. The AI-in-marketing bridge links this to **ai.prompting_agents**:
AI tools now draft email copy and segments, and you need the rules above to judge whether a draft is
honest and compliant.

## Summary
- Channels are owned (yours), earned (given) or paid (bought); strong plans mix all three.
- The funnel runs awareness → consideration → conversion → retention.
- Content marketing publishes genuinely useful material so people find and trust you.
- CAN-SPAM (FTC): honest headers and subjects, ad disclosure, postal address, opt-out honoured within 10 business days; B2B included.
- Gmail requires SPF or DKIM for all senders; bulk senders also need DMARC and one-click unsubscribe.
