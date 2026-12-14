---
id: lesson.elec_solar_pv.part2
topic: elec.solar_pv
part: 2
title: "Inverters and sizing math"
est_minutes: 40
sources:
  - https://pvwatts.nrel.gov/pvwatts.php
  - https://webarchive.library.unt.edu/web/20170124203116/http://www.nrel.gov/docs/fy14osti/62641.pdf
---

## Learn
Modules make DC. Homes and the utility grid run on alternating current (AC). The **inverter**
converts one to the other, and it also does a second job: it keeps the array working at its
**maximum power point** with **MPPT** (maximum power point tracking), constantly nudging the
voltage to find where V × I is largest as light and temperature change.

### Inverter types
| Type | Where it sits | Strengths | Trade-offs |
| --- | --- | --- | --- |
| **String inverter** | One box, fed by one or more strings | Cheapest per watt, easy to service on the ground | One shaded module drags its string down |
| **Microinverters** | One small inverter behind each module | Each module works on its own; only AC leaves the roof | More parts on the roof |
| **String inverter + DC optimizers** | An optimizer behind each module, one central inverter | Per-module MPPT and monitoring | Two kinds of hardware to maintain |
| **Hybrid (battery) inverter** | Central, with a battery connection | Stores energy, can run some loads in an outage | Cost and complexity |

A **grid-tied** inverter must stop exporting power when the grid goes down. This is called
**anti-islanding**: it protects line workers who think the line is dead. A plain grid-tied system
therefore goes dark in a blackout unless it has a battery and the equipment to isolate the house.
An **off-grid** system has no utility connection at all and relies on batteries and a **charge
controller** (the small-scale version you'll meet in Part 3's Apply it).

**Analogy (banking):** the inverter is the currency exchange desk. The array earns in one currency
(DC), the house and grid spend in another (AC), and the desk converts while taking a small fee
(conversion loss, a few percent). MPPT is the teller always hunting for the best exchange rate.

### Sizing the array: energy, not power
A bill shows **energy** in kilowatt-hours (kWh). An array is rated in **power** (kW). Connect them
with **peak sun hours**: the number of hours per day of 1,000 W/m² sunlight that would deliver the
same energy as the real day. Then allow for losses (heat, dirt, wiring, inverter, shading).

**Array size (kW DC) = daily kWh ÷ (peak sun hours × loss factor)**

This lesson uses a round loss factor of **0.80** for hand math. For real estimates, NREL's free
**PVWatts** calculator uses local weather data; its version 5 manual set a default system loss of 14%,
with inverter efficiency handled separately.

### DC-to-AC ratio
Arrays rarely produce their full STC rating, so designers often pair, say, a 7.7 kW array with a
6 kW inverter (ratio about 1.28). On the brightest hours the inverter **clips** (caps) the output, but
it works closer to its rating for the rest of the day.

### String sizing: the cold-morning check
Cold raises voltage (Part 1). The string's Voc on the **coldest expected morning** must stay below the
inverter's maximum DC input voltage, or the inverter can be damaged. Datasheets give a **temperature
coefficient of Voc** in % per °C (a negative number).

**Cold Voc = Voc × (1 + coefficient × (T_cold − 25))**

The NEC requires this maximum-voltage calculation for PV systems; it's one of the first things an
inspector checks on the plans.

## Example
**Sizing.** A house uses 9,000 kWh per year. Assume 4.0 peak sun hours (check PVWatts for a real site).
- Daily use: 9,000 ÷ 365 = **24.66 kWh/day**.
- Array: 24.66 ÷ (4.0 × 0.80) = 24.66 ÷ 3.2 = **7.7 kW DC**.
- With 350 W modules: 7,700 ÷ 350 = **22 modules**.

**String check.** The module's Voc is 40.0 V with a coefficient of −0.28 %/°C. The coldest expected
morning is −20 °C, and the inverter's maximum input is 600 V.
- T_cold − 25 = −45. Coefficient × −45 = −0.28 % × −45 = **+12.6 %**.
- Cold Voc = 40.0 × 1.126 = **45.04 V** per module.
- Maximum modules per string: 600 ÷ 45.04 = 13.3, so **13**. (13 × 45.04 = 585.5 V, fine;
  14 × 45.04 = 630.6 V, too high.)
- 22 modules could be two strings of 11 (cold Voc 495.4 V each, safely under 600 V).

## Practice
1. A home uses 18 kWh per day. With 5 peak sun hours and a 0.80 loss factor, what array size (kW) is needed?
2. A 6 kW inverter is paired with a 7.2 kW array. What's the DC-to-AC ratio?
3. A module's Voc is 50 V with a coefficient of −0.30 %/°C. What's its Voc at −15 °C?
4. Using your answer to 3, how many modules fit in a string on an inverter with a 600 V maximum input?
5. Why does a grid-tied inverter shut down during a power cut?
6. A roof has one chimney that shades two modules every afternoon. Microinverters or a single string inverter?

*Answers:* 18 ÷ (5 × 0.8) = 4.5 kW · 1.2 · −40 × −0.30 % = +12 %, so 56 V · 600 ÷ 56 = 10.7, so 10 modules · anti-islanding protects line workers from a "dead" line being fed · microinverters (or optimizers), so shading on two modules doesn't drag down the rest.

## Apply it
**Calculation only (no wiring):** size an array for your own home on paper or in a spreadsheet.
1. Add up the kWh from your last 12 electric bills (your utility's online account usually has a
   12-month history). If you only have one bill, multiply by 12 and note that it's a rough guess.
2. Open NREL's PVWatts calculator, enter your town, and note the solar resource (peak sun hours per
   day) it reports.
3. Work out the array size with the formula from this lesson and the 0.80 factor, then the number of
   350 W modules.
4. Look up a real module datasheet (any manufacturer's site) and do the cold-morning check for the
   coldest temperature you remember in your town and a 600 V inverter.
5. Keep the sheet: Part 3 adds the cost and payback columns.

## Bridges
Sizing ends in money: Part 3 and bridge.solar_finance turn kWh into dollars with fin.time_value_money.
MPPT and clipping are also capacity planning, the same thinking as sizing a server or a PoE switch
budget for its peak load.

## Summary
- Inverters turn DC into AC and use MPPT to stay at the maximum power point.
- Types: string, microinverters, optimizers with a string inverter, and hybrid (battery) inverters.
- Grid-tied inverters must stop exporting when the grid fails (anti-islanding).
- Array kW = daily kWh ÷ (peak sun hours × loss factor); PVWatts gives real local estimates.
- Check the string's cold-morning Voc against the inverter's maximum input voltage.
