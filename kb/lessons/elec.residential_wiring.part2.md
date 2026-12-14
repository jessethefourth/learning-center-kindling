---
id: lesson.elec_residential_wiring.part2
topic: elec.residential_wiring
part: 2
title: "Cables, boxes and devices: how switches and receptacles are connected"
est_minutes: 40
sources:
  - https://www.mikeholt.com/files/PDF/23CC_Summaries.pdf
  - https://www.falstad.com/circuit/
---

## Learn
Part 1 traced power from the street to a branch circuit. This part looks at what a branch circuit is made of
and how switches control lights. It is still **description only**: the point is to understand what you see
on a plan and on a job site, not to work on house wiring.

### Cable and its label
Most US houses are wired with **non-metallic sheathed cable** (often called by a brand name, Romex). Its
label tells you what's inside:
- **14/2 with ground:** two insulated 14 AWG conductors (black hot, white neutral) plus a bare grounding
  conductor. Typical of a 15 A circuit.
- **12/2 with ground:** the same in 12 AWG, for 20 A circuits.
- **14/3 or 12/3 with ground:** three insulated conductors (black, red, white) plus ground. Used where an
  extra conductor is needed, such as between three-way switches or for a split receptacle.

Other wiring methods exist (metal conduit with individual wires, armoured cable), and some cities require
them. The plan or local code decides.

### Boxes
Every splice, switch and receptacle lives in a **box**. Boxes contain sparks and heat if something fails,
protect the connections, and keep them accessible later. NEC **Article 314** (2023: Boxes, Conduit Bodies
and Handhole Enclosures) covers them, including **box fill**: a box has a volume limit, and every
conductor, device and clamp inside uses up part of it. An overstuffed box is like an overloaded rack: hot,
cramped and impossible to service.

### Devices
- **Receptacle:** brass screws take the hot, silver screws take the neutral, green screw takes the grounding
  conductor. On a common 15 A receptacle the taller slot is the neutral. Receptacles are covered by NEC
  **Article 406** (2023: Receptacles, Attachment Plugs and Flanged Inlets).
- **Switch:** NEC **Article 404** (Switches). A switch interrupts the **hot**, never only the neutral, so a
  switched-off light fixture isn't left with a live conductor at the lamp.

### How switching works
| Arrangement | Switch type | How it works |
| --- | --- | --- |
| One place | **Single-pole** (SPST: single-pole, single-throw) | Opens or closes the hot to the light |
| Two places | Two **three-way** switches (each SPDT: single-pole, double-throw) | Two **travelers** run between them. Each switch connects its common terminal to one traveler or the other. The light is on when both choose the same traveler |
| Three or more places | Two three-ways with one or more **four-way** switches between | A four-way (a DPDT, double-pole double-throw, wired as a crossover) either passes the travelers straight through or swaps them |

**Analogy (logic):** two three-way switches form an **XNOR** gate if you call each switch position 0 or 1:
the light is on when both inputs match. Flip either switch and the output changes, which is exactly what you
want at the top and bottom of a staircase. In a kitchen: two cooks share one burner knob from either end of
the line, and whoever turns it last decides.

### Daisy chains and home runs
Receptacles on one circuit are usually chained: power enters a box, feeds the device, and continues to the
next box. The first box nearest the panel is the **home run** end (part 1 of *Reading electrical drawings*).
A loose connection early in the chain kills everything after it, like a failed switch upstream taking out
every port behind it. That's also why a GFCI receptacle can protect the receptacles after it (part 3).

## Example: tracing a three-way circuit on a plan
A stairway plan shows a ceiling light with dashed curves to an **S3** at the bottom and an **S3** at the top.
Reading it:
1. Power (hot) arrives at the bottom switch's **common** terminal.
2. Between the two switches runs a 3-conductor cable: the red and black are the two **travelers**.
3. The top switch's **common** sends the hot on to the light; the light's neutral returns to the panel.

Truth table (A = bottom switch, B = top switch; 0 = traveler 1, 1 = traveler 2):

| A | B | Light |
| --- | --- | --- |
| 0 | 0 | On |
| 0 | 1 | Off |
| 1 | 0 | Off |
| 1 | 1 | On |

Adding a third control point in the middle landing means adding an **S4** between the two S3s.

## Practice
1. What does "12/2 with ground" contain?
2. Why must a switch interrupt the hot rather than the neutral?
3. How many three-way switches does a two-location light use, and how many four-ways does a four-location light use?
4. Which NEC article covers box fill?
5. A three-way pair is set so the light is off. You flip one switch. What happens?

*Answers:* two insulated 12 AWG conductors (black and white) plus a bare grounding conductor · so the
fixture has no live conductor when it is switched off · two three-ways; two three-ways and two four-ways ·
Article 314 · the light turns on (either switch toggles it).

## Apply it
**Battery or simulator only.** Build a three-way switching circuit at low voltage:
- **Breadboard version:** a 9 V battery, two SPDT slide or toggle switches, one LED and a 470 Ω resistor
  in series with it (about 15 mA, safe for a standard LED). Connect the battery to the common pin of switch
  A, run two "traveler" jumpers between the outer pins of A and B, and take switch B's common pin through
  the resistor and LED back to the battery. Check every row of the truth table above.
- **Simulator version:** in the Falstad circuit simulator (falstad.com/circuit, free in a browser), draw the
  same circuit with two SPDT switches, a battery and a lamp, then add a DPDT crossover in the middle to make
  a four-way.
Draw your circuit with plan symbols (S3, S4) next to the schematic, so you can see one design in both notations.

## Bridges
Three-way switching is an XNOR gate, which you'll meet in *Logic, Boolean algebra and binary*, and relay and
switch logic leads straight into the ladder diagrams of *PLC and automation basics*. Box fill and cable
choice are the electrical cousins of rack and cable management in *Switches, routers, access points and cabling*.

## Summary
- Cable labels give conductor count and size: 14/2 with ground = black, white and bare 14 AWG.
- Every connection sits in a box; Article 314 limits how full a box may be.
- Receptacles: brass = hot, silver = neutral, green = ground. Switches break the hot.
- Two locations need two three-ways; each extra location adds a four-way between them.
