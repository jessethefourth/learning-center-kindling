---
id: lesson.mkt_ecommerce.part1
topic: mkt.ecommerce
part: 1
title: "Storefronts and checkout: from product page to paid order"
est_minutes: 35
sources:
  - https://www.emvco.com/emv-technologies/3-d-secure/
  - https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a
---

## Learn
E-commerce is a shop where the counter, the shelves and the till are all software. Part 1 follows an order
from the product page to the moment the money is approved. Part 2 covers what happens after: fulfillment,
returns, fraud and whether the order made any money.

### The storefront
- **Catalog:** every product, each with a **SKU** (stock-keeping unit: a unique code for one exact variant,
  e.g. "apron, black, large"). Price, photos, description and stock level hang off the SKU.
- **Platform choices:**
  | Option | What it means | Trade-off |
  | --- | --- | --- |
  | Hosted (SaaS) store | The platform runs the servers, checkout and updates; you pay a monthly fee and/or a cut | Fast and secure by default; less control |
  | Self-hosted | You run open-source shop software on your own server | Full control; you own the patching and the PCI scope |
  | Marketplace | You list on someone else's site (a big online marketplace, a delivery app) | Instant traffic; they own the customer and take a commission |
- **Cart:** a temporary list tied to the visitor, usually kept in a cookie or a session on the server.

### The checkout funnel
Cart → contact details → shipping address and method → payment → review → confirmation. Each step loses
people. **Cart abandonment** is a cart created but never paid. Common causes: surprise shipping costs at the
end, forced account creation, too many form fields, and a payment page that looks untrustworthy. The fixes are
mostly subtraction: show total cost early, allow guest checkout, fewer fields.

### What happens when the shopper clicks "Pay"
You already know the card rails from banking. Online, the same chain runs, with a website at the start:
1. The card details go to a **payment gateway** (the online equivalent of the card terminal) which passes them
   to the merchant's **acquirer / processor**.
2. The processor sends an **authorization** request through the card network to the **issuer** (the
   shopper's bank), which approves or declines and places a hold.
3. The merchant **captures** the payment, usually when the order ships, turning the hold into a charge.
4. **Settlement** moves the money to the merchant's account a day or more later, minus fees.

### Keeping card data off your servers
Under PCI DSS, every system that stores, processes or transmits card numbers is "in scope" and must meet the
standard. The smart move is to never touch the card number at all:
- **Hosted fields / iframe:** the card boxes on the page are actually served by the payment provider. The
  merchant's server only ever receives a **token** (a stand-in value useless to a thief).
- **Redirect:** the shopper is sent to the provider's own payment page and back.
A merchant whose card handling is fully outsourced to PCI-compliant providers can validate with the short
**SAQ A** self-assessment, but must still confirm its own site isn't open to script attacks that could affect
its e-commerce systems (see mkt.analytics part 2).

### 3-D Secure
Online purchases are **card-not-present (CNP)**: the shop can't see the card or the person. **EMV 3-D Secure**
lets the merchant send the issuer data about the transaction, payment method and device. For most purchases
the issuer approves silently; for risky ones it **challenges** the shopper, for example with a one-time code
or a banking-app biometric check.

**Analogy (restaurant):** the storefront is the menu, the cart is the order pad, and checkout is the
moment the server runs the card. Hosted payment fields are like handing the guest the bank's own card
terminal instead of carrying their card to the back office: the card never leaves the guest's sight, so the
kitchen can't lose it.

## Example: tracing one order
A shopper buys a $42 chef's apron (SKU APR-BLK-L) from a small hosted-platform shop.
1. Product page shows $42 and "free shipping over $50", so the shopper adds a $12 towel set: cart $54.
2. Guest checkout: email, address, standard shipping (free).
3. Payment step: the card boxes are the payment provider's iframe. The shop's server receives only a token.
4. The issuer's 3-D Secure check scores it low-risk: no challenge. Authorization approved; $54 is on hold.
5. The order is "paid, unfulfilled". When it ships, the shop captures the $54. Settlement lands two business
   days later, minus processing fees.
At no point did a card number touch the shop's systems, which keeps the shop's PCI work small.

## Practice
1. What's a SKU, and why does "apron, black, large" need a different one from "apron, black, medium"?
2. Name two common causes of cart abandonment and one fix for each.
3. Put in order: settlement, authorization, capture.
4. Why does using a payment provider's hosted fields shrink a merchant's PCI scope?
5. In 3-D Secure, who decides whether to challenge the shopper: the merchant or the issuer?
6. A marketplace brings instant traffic. What do you give up compared to your own store?

*Answers:* a unique code for one exact variant, so stock and sales are tracked per size · e.g. surprise
shipping costs (show them early), forced sign-up (offer guest checkout), long forms (cut fields) ·
authorization, capture, settlement · the card number goes straight to the provider; the merchant only gets a
token, so its servers don't store, process or transmit card data · the issuer · the customer relationship
(their data and repeat business) and a commission on every sale.

## Apply it
Do a "checkout walk" on a shop you trust, stopping before you pay. Note: how many steps and form fields there
are; whether guest checkout is offered; when shipping cost first appears. On the payment step, open the
developer tools (F12), right-click the card-number box and choose Inspect: is it inside an `iframe` whose
`src` is a payment provider's domain? Write three lines: one friction point, one trust signal, and whether the
shop likely keeps card data off its own servers.

## Bridges
The authorization, capture and settlement chain is fin.payments_rails seen from the merchant's side, and PCI
scope and tokenization come from fin.compliance. Product layout and pricing on the storefront are
mkt.merchandising, the same thinking as menu engineering in cul.food_costing.

## Summary
- A store is a catalog of SKUs, a cart and a checkout funnel; each checkout step loses shoppers, so remove friction.
- Hosted platforms trade control for security and speed; marketplaces trade the customer relationship for traffic.
- "Pay" runs gateway → processor → card network → issuer: authorize, capture at shipping, settle later.
- Hosted fields, redirects and tokens keep card numbers off the merchant's servers and shrink PCI scope.
- EMV 3-D Secure lets the issuer approve low-risk card-not-present purchases silently and challenge risky ones.
