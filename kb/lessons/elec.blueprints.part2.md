---
id: lesson.elec_blueprints.part2
topic: elec.blueprints
part: 2
title: "Schedules and one-line diagrams"
est_minutes: 35
sources:
  - https://documents.epfl.ch/users/b/br/bruehlme/www/IEEE%20315%20electric-symbols.pdf
  - https://www.cisecurity.org/controls/inventory-and-control-of-enterprise-assets
---

## Learn
Part 1 showed *where* devices go. Schedules and one-line diagrams show *what feeds what* and *how big*
everything is. On a commercial job they are often the first sheets the foreman reads.

### Schedules: the spreadsheets of a plan set
A schedule is a table that a symbol on the plan points to.
- **Panel schedule:** one row per circuit. Typical columns: circuit number, description (what it serves),
  breaker rating in amps, number of **poles** (1 pole = one 120 V hot; 2 poles = both hots for a 240 V
  load in a house), load in **VA** (volt-amperes, close to watts for simple loads), and which **leg**
  (bus bar, often labelled A and B in a house) it sits on. The header gives the panel's name, voltage,
  main breaker or bus rating and where it is fed from.
- **Luminaire (light fixture) schedule:** the letter in a light symbol ("A", "C") points here for
  manufacturer, lamp type, wattage and mounting.
- **Equipment schedule:** motors, HVAC units, water heaters: voltage, phase, full-load amps, disconnect.

**Analogy (IT):** a panel schedule is the switch port map or IPAM spreadsheet for power. The plan says
"this receptacle is on A-2"; the schedule says what A-2 is, how big its breaker is and what else shares it.

### Reading leg balance in a house panel
Most US homes get **120/240 V split-phase** service: two hot legs, each 120 V to neutral and 240 V to each
other. A one-pole circuit uses one leg; a two-pole circuit uses both. Designers try to spread load evenly
over the two legs, like balancing load between two uplinks. In a typical residential panel, circuits are
numbered odd down the left and even down the right, and each *row* sits on alternating legs, which is why
a two-pole breaker always lands on one A and one B position.

### One-line (single-line) diagrams
A one-line diagram draws a whole power system with **one line per circuit path**, however many wires it
really has. It shows the order of equipment and the ratings, not the physical location:

```
Utility transformer
        |
   (M) meter
        |
  [ 200 A main disconnect ]
        |
  Panel "A"  120/240 V, 1-phase, 3-wire
     |-- branch circuits (see panel schedule)
     |-- [ 60 A 2-pole ] -- feeder --> Panel "G" (garage subpanel)
```
Symbols for breakers, transformers and meters come from the symbol standards (IEEE 315 is the classic
reference), but once again the drawing's legend decides. In larger buildings a **riser diagram** is the
vertical version: it shows panels floor by floor and the feeders between them.

**Analogy (IT):** the one-line is the logical topology diagram (ISP, firewall, core, access switches); the
floor plan is the physical cabling plan.

### Schematics and ladder diagrams (preview)
Control circuits (motor starters, HVAC controls) are drawn as **ladder diagrams**: two vertical rails
(power) with horizontal rungs, each rung a condition and an output. You will read these properly in
*Motors and motor controls* and *PLC and automation basics*.

## Example: reading a panel schedule
Panel A, 120/240 V, 1-phase. Excerpt:

| Ckt | Description | Breaker | Poles | VA | Leg |
| --- | --- | --- | --- | --- | --- |
| 1 | Kitchen countertop SA-1 | 20 A | 1 | 1500 | A |
| 2 | Kitchen countertop SA-2 | 20 A | 1 | 1500 | A |
| 3 | Bathroom receptacles | 20 A | 1 | 1500 | B |
| 4 | Bedroom 1 receptacles and lights | 15 A | 1 | 1200 | B |
| 5/7 | Dryer | 30 A | 2 | 5000 | A+B |
| 6/8 | Range | 40 A | 2 | 8000 | A+B |

A two-pole load splits half on each leg: dryer 2500 VA per leg, range 4000 VA per leg.
- Leg A: 1500 + 1500 + 2500 + 4000 = **9500 VA**
- Leg B: 1500 + 1200 + 2500 + 4000 = **9200 VA**
- Total: 9500 + 9200 = **18 700 VA** (check: 1500 + 1500 + 1500 + 1200 + 5000 + 8000 = 18 700).

Current per leg at 120 V: leg A is 9500 / 120 ≈ **79.2 A**, leg B is 9200 / 120 ≈ **76.7 A**. The legs are
within 300 VA of each other, so the panel is well balanced. (These are connected loads for reading
practice. Sizing a real service uses the NEC's load-calculation rules, which apply demand factors.)

## Practice
1. What does a "2" in the Poles column tell you about a circuit in a house panel?
2. On a one-line diagram, a feeder drawn as one line actually has four wires. Is the drawing wrong?
3. Which schedule tells you the wattage of light fixture type "B"?
4. A 240 V water heater listed at 4500 VA is added as a two-pole circuit. How many VA does it add to each leg?
5. Leg A carries 6000 VA and leg B 4800 VA. What is the current on leg A at 120 V?

*Answers:* it uses both hot legs, so it's a 240 V load · no, a one-line shows one line per circuit path
whatever the wire count · the luminaire (fixture) schedule · 2250 VA · 6000 / 120 = 50 A.

## Apply it
**Paper only.** Take the room plan you drew in part 1 and turn it into a mini plan set:
1. Write a panel schedule for the circuits you guessed (circuit number, description, a likely breaker
   size of 15 A or 20 A, poles, and an estimated VA from the nameplates of the things you plug in: look
   at the label on a lamp, a laptop charger and a fan; most list watts or volts and amps).
2. Draw a one-line diagram from "utility" to your panel to those circuits, with a legend for your symbols.
3. Balance it: put each circuit on leg A or B and total each leg. Move circuits until the legs are within
   a few hundred VA.

## Bridges
A panel schedule is an inventory, and inventories are where security starts: CIS Control 1 (asset
inventory) is the IT version of "know what every breaker feeds". In OT security (*OT and industrial
control system security*), one-line diagrams are how defenders learn which controller can switch which
piece of real equipment.

## Summary
- Schedules are the plan's spreadsheets: panel, luminaire and equipment schedules expand on the symbols.
- A panel schedule lists circuit, description, breaker, poles, load (VA) and leg.
- Split-phase homes have two legs; two-pole loads split across both; balance the legs.
- One-line diagrams show the power path with one line per circuit path; riser diagrams show it floor by floor.
