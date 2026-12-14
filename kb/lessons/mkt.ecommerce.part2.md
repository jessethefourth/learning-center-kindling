---
id: lesson.mkt_ecommerce.part2
topic: mkt.ecommerce
part: 2
title: "After the click: fulfillment, returns, chargebacks and unit economics"
est_minutes: 35
sources:
  - https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule
  - https://www.emvco.com/emv-technologies/3-d-secure/
---

## Learn
A paid order is a promise. Part 2 is about keeping it profitably: getting the item to the customer,
handling it when it comes back, defending against fraud, and checking that each order actually made money.

### Fulfillment models
**Fulfillment** is everything between "paid" and "delivered": pick (find the item), pack, label, ship.

| Model | Who holds stock and ships | Good for | Watch out for |
| --- | --- | --- | --- |
| Self-fulfillment | You, from your home, shop or back room | Small volume, full control | Your time; it doesn't scale |
| 3PL (third-party logistics) | A warehouse company stores your stock and ships for a fee | Growing volume | Storage and per-order fees; less control over packing |
| Dropshipping | The supplier ships straight to your customer; you never touch stock | Testing products, no inventory cash tied up | Thin margins, slow or inconsistent shipping, your brand takes the blame |
| Marketplace fulfillment | The marketplace stores and ships for you | Fast delivery promises | Fees and dependence on one platform |

**Inventory accuracy** is the backbone: if the site says 5 in stock and the shelf has 0, you've sold something
you can't ship. Every sale, return and delivery must update the same count.

### The shipping promise is a legal promise (US)
The FTC's **Mail, Internet, or Telephone Order Merchandise Rule** applies to online orders:
- If you state a shipping time, you need a reasonable basis for it. If you state none, you must reasonably
  expect to ship within **30 days** of a complete order.
- If you can't ship on time, you must tell the customer, give a revised date and offer the choice to cancel.
- If the order is cancelled under the rule, you must refund promptly, and you can't substitute store credit.

### Returns (reverse logistics)
Returns are fulfillment run backwards: label, receive, inspect, restock or write off, refund. A clear return
policy builds trust and conversions, but each return costs shipping and handling, and some items can't be
resold. Track the **return rate** per product: a high one often means the photos or size chart are misleading.

### Fraud and chargebacks
A **chargeback** is when the card issuer reverses a charge because the cardholder disputed it. The merchant
loses the money, usually the goods too, and pays a fee. The merchant can contest with evidence (tracking,
delivery confirmation, a 3-D Secure authentication record).
- **True fraud:** a stolen card was used. Defenses: 3-D Secure, address and CVV checks, velocity rules (many
  orders from one device or card in minutes), and manual review of risky orders.
- **"Friendly" fraud:** the real cardholder buys, then disputes ("didn't arrive", "didn't authorize").
  Defenses: tracking with delivery confirmation, a clear billing descriptor so customers recognize the charge,
  and easy refunds so customers ask you before their bank.

### Unit economics: does an order make money?
**Contribution margin per order** = order revenue − product cost − shipping and packaging you pay − payment
fees − marketing cost to win the order. If this is negative, more sales means bigger losses.

**Analogy (kitchen):** fulfillment is the pass. Self-fulfillment is the chef plating and running every dish;
a 3PL is a catering company cooking from your recipes; dropshipping is selling a dish another restaurant
cooks and delivers under your name. A chargeback is a guest who ate the meal and then had the bank claw the
bill back: you lose the food *and* the money.

## Example: is the $54 apron order profitable?
The shop from part 1 sold an apron and towel set for $54. Its costs per order:
- Products from the supplier: $20.00
- Shipping label (the shop offered free shipping): $8.00
- Box and tissue: $1.50
- Payment fees, assuming 3% of the order + $0.30 (an illustrative rate; real rates vary by provider):
  0.03 × $54 = $1.62, + $0.30 = $1.92
- Ads: the campaign's cost per acquisition was $10.00

Total costs: 20 + 8 + 1.50 + 1.92 + 10 = **$41.42**. Contribution: 54 − 41.42 = **$12.58**, about 23% of the
order. Now suppose this order becomes a "never arrived" chargeback: the shop loses the $54, the $20 of goods
and the $8 label are gone, and a dispute fee is added. One chargeback wipes out the profit of several good
orders, which is why tracking numbers and delivery confirmation are worth paying for.

## Practice
1. Which fulfillment model lets you sell a product without ever buying stock, and what's its main risk?
2. A US shop's site makes no shipping-time claim. Within how many days must it reasonably expect to ship?
3. The shop can't ship on time. Under the FTC rule, what must it give the customer?
4. An order: $80 revenue, $35 product, $9 shipping, $2 packaging, $2.70 payment fees, $15 ad cost. What's the
   contribution margin in dollars?
5. A customer receives a parcel (signed for), then files "item not received" with their bank. What's this
   called, and what evidence helps the merchant?
6. One product has a 30% return rate while the rest of the store has 8%. What's the first thing to check?

*Answers:* dropshipping; you don't control quality or shipping speed but your brand takes the blame · 30 days ·
notice of the delay with a revised date and the option to cancel (with a prompt refund, not store credit) ·
80 − (35 + 9 + 2 + 2.70 + 15) = 80 − 63.70 = $16.30 · friendly fraud leading to a chargeback; tracking with
signed delivery confirmation · whether the description, photos or size chart match the product.

## Apply it
Take one online order you've placed recently (check your email). Rebuild its unit economics as the seller:
look up or estimate the product's wholesale cost (assume 40% of the retail price if you can't find it), the
shipping cost (check the label or a carrier's online rate calculator for the box size and distance), and
assume 3% + $0.30 payment fees and $10 marketing cost. Calculate the contribution margin. Then read the
seller's return policy and decide: would one return wipe out this order's profit?

## Bridges
Chargebacks and 3-D Secure are the merchant side of fin.payments_rails, and fraud velocity rules are the same
anomaly-detection thinking as SIEM alerts in sec.security_operations. Unit economics is plate costing from
cul.food_costing applied to a parcel instead of a plate.

## Summary
- Fulfillment = pick, pack, ship; choose self-fulfillment, a 3PL, dropshipping or marketplace fulfillment by volume and control.
- In the US, the FTC mail/internet order rule makes shipping promises binding: 30 days by default, notice and a cancel option on delays.
- Returns are reverse logistics; a high return rate usually points to a misleading listing.
- Chargebacks cost the money, the goods and a fee; 3-D Secure, tracking and clear descriptors are the defenses.
- Contribution margin per order = revenue − product − shipping and packing − fees − marketing; know it before scaling ads.
