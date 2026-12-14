---
id: lesson.mkt_branding.part1
topic: mkt.branding
part: 1
title: "Branding and messaging: a consistent identity and clear words"
est_minutes: 35
sources:
  - https://www.uspto.gov/trademarks/basics/what-trademark
  - https://www.uspto.gov/trademarks/basics/why-register-your-trademark
---

## Learn
A **brand** isn't the logo. It's what people expect from you: the reputation in their heads. The logo,
name, colors and words are tools for building that reputation, and **messaging** is how you put it into
sentences. Branding builds on positioning from mkt.fundamentals: positioning decides the place you want
in the customer's mind; branding is how you show up so consistently that you earn it.

### The parts of a brand identity
| Part | What it is | Diner example |
| --- | --- | --- |
| **Name** | What people call you | "Night Shift Diner" |
| **Visual identity** | Logo, colors, typefaces, photo style | Neon-blue sign, chrome, warm photos of real plates |
| **Voice** | How you sound in words, always the same personality | Friendly, a bit wry, never corporate |
| **Promise** | What you reliably deliver | "Hot breakfast at 3 a.m., done right" |
| **Experience** | Everything the customer touches | Staff greeting, how fast coffee arrives, clean restrooms |

The experience matters most. A great logo can't save a diner with cold eggs, and a great diner can
survive a plain logo.

### Consistency is the whole game
People trust what's predictable. Every touchpoint (sign, menu, website, receipts, staff, the voicemail
greeting) should feel like the same place.

**Kitchen analogy:** a brand is a house standard. Every cook plates the burger the same way, so the
customer gets the same burger on Tuesday night and Saturday morning. A recipe card and a plating photo
on the wall keep it consistent. Businesses do the same with a **brand guide**: logo rules, exact
colors, fonts and voice examples.

**Kindling's own example:** this app has a brand guide. `docs/DESIGN.md` defines the "Workbench" look,
and `frontend/src/styles/tokens.css` stores its colors as named roles (`--accent`, `--bridge`,
`--danger`). Screens may only use those tokens, and a test fails the build if someone slips in a
one-off color. That's brand consistency enforced by code.

### Messaging: say one thing clearly
A **messaging hierarchy** puts your words in order of importance:
1. **Core message** (one sentence): what you are and why it matters to the customer.
2. **Supporting points** (two to four): the main reasons to believe it.
3. **Proof**: facts, reviews, demonstrations behind each point.

When you write copy (the words on signs, menus, ads and web pages), turn **features** into
**benefits**:
| Feature (what it is) | Benefit (what the customer gets) |
| --- | --- |
| Open 24 hours | Breakfast whenever your shift ends |
| Sourdough fermented 36 hours | Bread that tastes deep and stays fresh longer |
| Card data handled by a payment processor | Your card number never sits on our servers |

Clear copy rules: one idea per sentence, the customer's words not insider jargon, specific over vague
("ready in 10 minutes" beats "fast service"), and one clear **call to action** (what to do next:
"Order ahead", "Book a table").

### Protecting the name: trademarks (US)
A **trademark** is a word, phrase, symbol or design that identifies whose goods or services these are.
According to the USPTO (the US Patent and Trademark Office):
- You may use **™** (goods) or **℠** (services) to claim a mark without filing anything.
- You may use **®** only after the USPTO has registered the mark, and only for the goods or services in
  that registration.
Before naming anything, search for existing marks so you don't build a brand on a name someone else owns.

## Example: rebranding a family bakery's message
Before, the bakery's sign and website said: "Quality baked goods. Est. 1987. Best in town!"
That's vague ("quality"), unprovable ("best") and says nothing to a specific customer.

After, using the hierarchy:
- **Core message:** "Real bread, baked before you wake up."
- **Supporting points:** slow-fermented sourdough · baked fresh every morning from 4 a.m. · the same
  family recipes since 1987.
- **Proof:** a window into the kitchen, the bake schedule on a chalkboard, a photo of the founders.
- **Voice:** warm, short sentences, no exclamation marks.
- **Call to action:** "Pre-order by 8 p.m. for tomorrow's first loaves."
- **Consistency check:** the same line on the sign, the bag sticker, the website header and the
  Instagram bio; the same cream-and-brown colors and one typeface everywhere.

The bakery didn't change its bread. It changed how clearly and consistently it tells people why the bread
is worth coming for.

## Practice
1. Is a brand the same thing as a logo? Explain in one sentence.
2. Turn the feature "locally sourced eggs" into a customer benefit.
3. A café's website is playful, but its menu reads like a legal contract. What's the problem?
4. A startup has applied for a trademark but it isn't registered yet. Can it print ® on its packaging?
5. Rewrite "We provide excellent, innovative IT support solutions" as clearer copy for small restaurants.

*Answers:* no: the brand is the reputation people hold; the logo is one tool for building it · for example,
"Eggs from farms down the road, so your breakfast is fresher" · inconsistent voice, so the brand feels like
two different places · no: it can use ™ for now; ® is only for registered marks · for example, "We keep your
card readers, Wi-Fi and POS running so you never stop taking orders. Call us and we answer in 15 minutes."

## Apply it
Use the one-page marketing sheet you made in the mkt.fundamentals lesson (or pick a local food business).
1. Write a core message in one sentence and three supporting points, each with one piece of proof.
2. Describe the voice in three words (for example "warm, direct, local").
3. Turn three of its features into benefits.
4. Visit its sign, website and one social media profile and note one place where the voice or look is
   inconsistent.

Bonus, for your IT career: do the same for yourself. Write a one-sentence core message for your résumé or
LinkedIn headline (for example "A+ certified IT support tech building toward network security, with a
home lab running NixOS") and three proof points.

## Bridges
Kindling's design tokens are a working brand guide in code (web.html_css covers the CSS behind them).
Branding feeds digital marketing (mkt.digital_marketing), where consistent messages are reused across
channels, and in security, phishing works by copying a trusted brand's look and voice, which is why brand
consistency also helps customers spot fakes (sec.threats_attacks).

## Summary
- A brand is the reputation in people's heads; name, visuals, voice, promise and experience build it.
- Consistency across every touchpoint builds trust; a brand guide (or design tokens) keeps it consistent.
- A messaging hierarchy: one core message, a few supporting points, and proof for each.
- Good copy turns features into benefits, stays specific and ends with one clear call to action.
- In the US, ™/℠ can be used freely; ® only for marks the USPTO has registered.
