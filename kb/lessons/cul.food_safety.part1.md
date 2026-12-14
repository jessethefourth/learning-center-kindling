---
id: lesson.cul_food_safety.part1
topic: cul.food_safety
part: 1
title: "Food safety by the numbers: time, temperature and separation"
est_minutes: 40
sources:
  - https://www.fda.gov/food/fda-food-code/food-code-2026
  - https://www.fda.gov/media/194741/download
  - https://www.fda.gov/food/fda-food-code/summary-changes-2026-fda-food-code
  - https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/safe-temperature-chart
  - https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/danger-zone-40f-140f
  - https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/how-temperatures-affect-food
  - https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety
  - https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/refrigeration
---

## Learn
You already know the rules of thumb. This lesson is about **why the numbers are what they are**, so you
can reason about a situation no chart covers. Two documents set the numbers in the US:

| Document | Who it's for | Status |
| --- | --- | --- |
| **FDA Food Code 2026** (released September 2026; the edition before it was 2022) | Restaurants, retail, institutions | A *model* code: each state or locality adopts it on its own timeline, sometimes with changes, so your local inspector may still enforce an older edition |
| **USDA FSIS consumer guidance** (fsis.usda.gov) | Home cooks | Advice, not law |

Section and page references below are to the FDA Food Code 2026 PDF (printed page numbers).

### Pathogens grow on a curve, and die on one too
Bacteria such as *Salmonella* and *Listeria* multiply fastest at moderate temperatures. FSIS calls 40–140 °F
the **Danger Zone** and says bacteria there can double in as little as 20 minutes. Doubling is exponential:
ten cells become about 10,000 after ten doublings (2^10 = 1,024), which is 200 minutes (just over three hours)
at that fastest rate. That's why the rules are about **total time in the zone**, not one moment.

Killing works the same way in reverse. Heat destroys a *fraction* of the population per unit of time, and
the fraction rises steeply with temperature. Food scientists count in **log reductions**: a 1-log
reduction kills 90%, 5-log kills 99.999%. So a lower temperature held longer can be as lethal as a higher
temperature held briefly. The Food Code's whole-roast table (§3-401.11(B), p. 64) shows this directly:

| Roast internal temp | Hold time for the same kill |
| --- | --- |
| 130 °F | 112 minutes |
| 140 °F | 12 minutes |
| 145 °F | 4 minutes |
| 158 °F | instant (0 minutes) |

That table is the science behind sous vide and behind "rest the meat": time at temperature counts.

**Analogy (electrical):** a fuse or breaker has a *time-current curve*. A huge overload trips it almost
instantly; a modest overload trips it only if it lasts. Pathogen kill is the same shape: very hot, instant
kill; warm, kill only with time.

### Cooking temperatures (and why they differ)
| Food | FDA Food Code 2026 §3-401.11 (p. 63) | USDA FSIS consumer chart |
| --- | --- | --- |
| Intact whole cuts (steak, chops), fish | 145 °F for 15 seconds | 145 °F, then rest at least 3 minutes |
| Ground / non-intact meat | 155 °F for 17 seconds (or 150 °F 1 min, 145 °F 3 min) | 160 °F |
| Poultry, stuffed meats, stuffing | 165 °F, instantaneous | 165 °F |
| Leftovers reheated | 165 °F for 15 seconds, within 2 hours (§3-403.11, p. 68) | 165 °F |

Why is ground meat stricter than a steak? Bacteria live on the **surface** of intact muscle; searing the
outside kills them, so a rare steak's interior is sterile-ish. Grinding mixes the surface into the
middle, so the center must reach killing temperature. Poultry gets the highest number because
*Salmonella* is common throughout and it is often cooked to a single "done" reading with no hold time.
The two agencies differ on ground meat because FSIS gives home cooks one simple instant number without a
hold time, while the Food Code allows trained staff to use time-temperature equivalents.

### Holding and cooling: the two-gate rule
- **Hot holding** at 135 °F or above; **cold holding** at 41 °F or below (§3-501.16, p. 72). FSIS tells
  home cooks 140 °F and 40 °F: slightly more conservative round numbers.
- **Cooling** cooked food (§3-501.14, pp. 70–71): from 135 °F to 70 °F within **2 hours**, then to 41 °F
  or below within a **total of 6 hours**.

Why two stages? The Food Code's Annex 3 (p. 390) names 70–125 °F as near-ideal incubation temperature,
so the code demands you get *through* that band quickly. Cooking doesn't make food sterile: spore-formers
such as *Clostridium perfringens* and *Bacillus cereus* survive as spores and germinate as the food cools,
which is why big pots of stew, beans and rice are classic outbreak foods. The second leg is slower because growth is slower near fridge temperature. Approved
methods (§3-501.15, p. 71) include shallow pans, smaller portions, an ice-water bath with stirring, adding
ice as an ingredient, and filling no more than 2 inches deep: all of them shorten the distance heat has to
travel (the heat-transfer lesson explains why thickness matters so much). The 2026 edition also lets a
regulator approve an alternative: food filled no more than 2 inches deep, uncovered, in a fridge at 41 °F or
below that logs time and air temperature continuously.

- **Date marking** (§3-501.17, p. 72): ready-to-eat cold food kept over 24 hours gets a use-by of at most
  **7 days** at 41 °F, counting the day of prep as Day 1. Cold slows *Listeria*; it doesn't stop it.
- **At home** (FSIS): fridge at 40 °F or below, freezer at 0 °F or below, leftovers 3–4 days, and don't
  leave perishables out more than 2 hours (1 hour above 90 °F). Freezing stops growth but doesn't kill.

### Cross-contamination: segment the network
§3-302.11 (pp. 54–55) requires separating raw animal food from ready-to-eat food and from unwashed produce,
and separating raw species from each other. Kitchens apply this by shelving cold storage by **final cook
temperature**: ready-to-eat on top, then foods cooked to lower temperatures, poultry on the bottom. If
anything drips, it drips onto something that will be cooked hotter. This is **network segmentation**: the
most-trusted zone (food that won't be cooked) sits where the least-trusted zone can't reach it, and the
"firewall rules" are the shelf order, separate boards and washing hands. The Food Code's handwashing step is
at least 20 seconds total (§2-301.12, p. 39).

## Example: a stockpot of chili
You make 8 quarts of chili at 6 pm for tomorrow's party.
1. **Don't** put the full pot in the fridge. A deep pot's center can sit in the danger band for hours, and
   it warms everything around it.
2. Split it into shallow containers, about 2 inches deep, and stir it in an ice-water bath first.
3. Probe it: it must pass 70 °F by 8 pm (gate 1), then reach 41 °F by midnight (6-hour total).
4. Fridge it uncovered or loosely covered until cold (a lid traps heat), then cover and label with the date.
5. Tomorrow, reheat to 165 °F within 2 hours, then hold at 135 °F or above in a slow cooker or chafer.

## Practice
1. A chicken breast reads 160 °F. Is it safe by FSIS guidance? By the Food Code?
2. A roast is held at 140 °F. Using the Food Code table, how many minutes does it need?
3. Soup cooled from 135 °F to 70 °F in 2.5 hours. What does the Food Code say happens now?
4. You prepped tuna salad on Monday and are holding it at 41 °F. What is the last day to use it?
5. Why may a restaurant serve a rare steak but not a rare burger by default?
6. Order these on fridge shelves, top to bottom: raw chicken, cooked ham, raw salmon, raw ground beef.

*Answers:* 1 No and no: both require 165 °F for poultry (carryover heat may get it there, but probe again) · 2 12 minutes · 3 it failed the 2-hour gate, so the cooling is out of compliance even if it reaches 41 °F by hour 6 (Annex 3 gives exactly this case); the fix comes from the kitchen's written corrective action or the inspector, and discarding is the safe default · 4 Sunday (Monday is Day 1, so Day 7 is Sunday) · 5 bacteria are on the surface of intact muscle and searing kills them; grinding moves surface bacteria into the center · 6 cooked ham, raw salmon, raw ground beef, raw chicken.

## Apply it
Do a home food-safety audit with a probe thermometer and a cheap appliance thermometer.
1. Put the appliance thermometer in a glass of water on the middle fridge shelf overnight; read it in the
   morning (target 40 °F or below). Repeat in the freezer (0 °F or below).
2. Calibrate your probe in ice water stirred for a minute: it should read 32 °F. Note the offset.
3. Re-shelve your fridge by cook temperature and label anything prepped with a date.
4. Next time you cook rice, soup or a stew, log the temperature every 30 minutes as it cools and see
   whether you'd pass the 2-hour/6-hour gates.

## Bridges
The doubling math is the same exponential growth as compound interest in personal finance, and time in
the danger zone is a lot like an attacker's dwell time in security: the longer it lasts, the more damage.
Heat and cooking methods (cul.heat_transfer) explains why shallow pans cool so much faster than deep pots.

## Summary
- FDA Food Code 2026 is the model code for retail and restaurants (states adopt it on their own timelines); USDA FSIS advises home cooks.
- Kill depends on time *and* temperature: 145 °F for 4 minutes or 158 °F instantly gives the same roast lethality.
- Cook: intact meat and fish 145 °F, ground meat 155 °F/17 s (FSIS 160 °F), poultry 165 °F; reheat to 165 °F.
- Hold at 135 °F+ or 41 °F−; cool 135→70 °F in 2 hours and to 41 °F within 6 hours total; date-mark 7 days max.
- Separate raw from ready-to-eat and shelve by final cook temperature, poultry lowest.
