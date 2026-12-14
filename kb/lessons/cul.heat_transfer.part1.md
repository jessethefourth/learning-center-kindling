---
id: lesson.cul_heat_transfer.part1
topic: cul.heat_transfer
part: 1
title: "Heat as a circuit: conduction, convection, radiation and choosing a method"
est_minutes: 40
---

## Learn
Every cooking method is a way of moving heat from a source into food. Once you see which way heat is
moving and what's slowing it down, you can predict results instead of following times in a recipe.

### Heat flow is Ohm's law
Heat flows from hot to cold, and the rate depends on the temperature difference and how much the path
resists it:

| Electricity | Heat |
| --- | --- |
| Voltage (potential difference) | Temperature difference (ΔT) |
| Current | Heat flow (watts) |
| Resistance | Thermal resistance (pan metal, air gap, food itself) |
| I = V / R | Heat flow = ΔT / R(thermal) |

Resistances add in series, just as in a circuit: burner → pan → oil film → surface of the steak → its
center. The slowest link controls the whole chain, and in a thick piece of meat that link is almost always
**the food itself**. Meat is mostly water and conducts heat poorly, so the inside lags far behind the
outside.

### The three ways heat moves
- **Conduction:** direct contact, molecule to molecule. Pan to steak, and surface to center inside the
  food. Searing and pan-frying are conduction-led.
- **Convection:** a moving fluid (air, water, oil, steam) carries heat. Roasting, deep-frying, boiling,
  steaming. A convection oven's fan sweeps away the thin layer of still, cooler air that clings to food
  (the *boundary layer*), so heat arrives faster at the same dial temperature.
- **Radiation:** infrared energy travels through air and is absorbed by surfaces. Broilers, grills,
  salamanders, glowing coals. It heats only what it faces, and it falls off quickly with distance, which is
  why rack position matters more than the broiler setting.

Most methods mix them: an oven roasts by convection plus radiation from the walls, and the heat then
conducts inward.

### Why the medium matters more than the number
- **Water vs air at the same temperature:** water transfers heat far faster than air. You can put your
  hand in a 212 °F oven briefly; 212 °F water scalds instantly. That's why poaching and braising liquid
  cook so gently at modest temperatures, and why a steamy oven browns less.
- **Water caps the temperature.** At sea level liquid water can't go above 212 °F (100 °C); extra energy
  goes into turning it into steam (the *latent heat of vaporization*). A wet surface is stuck near 212 °F
  until it dries, and browning reactions need much hotter than that. **Dry surface = browning; wet
  surface = steaming.** Pat meat dry, don't crowd the pan.
- **Steam** delivers a lot of energy when it condenses back to water on cooler food, which is why steaming
  is fast and why a steam burn is worse than a hot-air burn.

### Pans: conductivity vs heat capacity
Two different properties, often confused:
- **Conductivity** (how fast heat spreads): copper and aluminum spread heat quickly and evenly; stainless
  steel is a poor conductor (copper conducts more than ten times better), which is why good stainless pans
  have an aluminum or copper core. Cast iron sits in between and develops hot spots over a small burner.
- **Heat capacity / thermal mass** (how much heat it stores): thick cast iron stores a lot. Drop a cold
  steak in and the pan's temperature barely sags, so the sear continues. A thin aluminum pan reacts fast to
  the burner but drops sharply when food goes in.
Analogy: thermal mass is a UPS battery. It doesn't make the supply bigger; it rides through the sudden load.

### Thickness, time and carryover
Heat diffusing into food follows a square law: double the thickness and the time for the center to reach
temperature goes up roughly **four times**, not two. That's why a 2-inch steak isn't "twice as long" as a
1-inch one, and why the food safety rules cool food in 2-inch-deep pans.

**Carryover cooking:** when you pull a roast, its outer layers are hotter than its center, so heat keeps
flowing inward and the center climbs several degrees while it rests. Pull early, rest, then probe.

### Choosing a method: match the heat to the tissue
| Goal | Method | Why |
| --- | --- | --- |
| Tender cut, brown crust, pink center | Sear or grill hot, short | Fast surface browning before the center overcooks |
| Large tender roast, even doneness | Low oven, then a hot finish (reverse sear) | Low ΔT gives a flat temperature gradient: less overcooked gray band |
| Tough cut full of connective tissue (chuck, shank, short rib) | Braise: low, wet, long | Collagen converts to gelatin only with time at moist heat; hot and fast just squeezes the muscle fibers dry |
| Delicate fish, eggs | Poach or steam | Water's gentle, capped temperature keeps proteins from tightening |

## Example: why the reverse sear works
A 2-inch ribeye seared from cold in a ripping-hot pan: the surface is several hundred degrees above the
center, a steep gradient. By the time the center reaches medium-rare, the outer half-inch has gone gray.
Reverse sear: bake it at a low oven temperature until the center is about 10–15 °F short of target. The
small ΔT means the outside and inside rise almost together. Then dry the surface and sear hard for a
minute a side: the surface browns fast because it's already warm and dry, and the center barely moves.
Same steak, same final temperature, much thinner gray band. You changed only where the resistance and
temperature difference sat in the "circuit."

## Practice
1. Name the main heat transfer mode in: (a) a broiler, (b) deep-frying, (c) a steak on cast iron.
2. Your pan-fried mushrooms are gray and wet instead of browned. What's the physics, and two fixes?
3. Why does a 6-hour braise make chuck tender while a 6-minute sear makes it chewy?
4. A 1-inch chop takes 8 minutes to reach temperature. Roughly how long would a 2-inch chop take at the same setup?
5. Thin aluminum skillet or thick cast iron for searing four cold steaks at once? Why?
6. In the heat-as-circuit model, what plays the role of resistance inside a thick roast?

*Answers:* 1 (a) radiation, (b) convection, (c) conduction · 2 water released by crowded mushrooms keeps the surface at about 212 °F, too cool to brown; cook in batches, use higher heat, and salt later (salt draws water out) · 3 collagen needs long moist heat to become gelatin; a fast sear tightens fibers without dissolving it · 4 about 32 minutes (twice the thickness, roughly four times the time; in practice somewhat less with heat from both sides, but far more than 16) · 5 cast iron: its thermal mass rides through the load of cold meat · 6 the food itself (its low conductivity).

## Apply it
Run a two-pan experiment. Heat a thin pan and a heavy pan (cast iron or thick-bottomed) on the same burner
setting for 5 minutes. Lay one cold, patted-dry chicken thigh or a slice of halloumi in each and time how
long until a deep golden crust forms. If you have an infrared or probe thermometer, measure the pan
surface just before and 30 seconds after the food goes in. Write down the drop: that number is thermal
mass made visible.

## Bridges
Induction cooktops (bridge.induction_cooking) heat the pan itself with a changing magnetic field, so the
pan's material decides whether it works at all (it must be magnetic, like cast iron or many stainless
pans). Thermal resistance in series is also how electricians and data-center staff reason about heat
sinks, conductor ampacity and cooling.

## Summary
- Heat flow = temperature difference ÷ thermal resistance, just like current = voltage ÷ resistance; the slowest link (usually the food) controls the rate.
- Conduction (contact), convection (moving fluid), radiation (infrared); most methods mix them.
- Water caps a wet surface near 212 °F, so dry surfaces brown and wet ones steam.
- Conductivity spreads heat; thermal mass stores it. Cooking time grows with roughly the square of thickness.
- Match method to tissue: hot and fast for tender cuts, low, wet and long for collagen-rich cuts.
