---
id: lesson.elec_residential_wiring.part1
topic: elec.residential_wiring
part: 1
title: "How a house is wired: service, panel and branch circuits"
est_minutes: 40
sources:
  - https://www.mikeholt.com/files/PDF/23_UNEC1_210.52.pdf
  - https://eepower.com/technical-articles/national-electrical-code-basics-sizing-and-protecting-branch-circuit-conductors/
  - https://www.ul.com/thecodeauthority/knowledge/coordination-between-model-codes-standards09
  - https://open-exam-prep.com/study-guides/mi-electrician/branch-circuits-outlets/dwelling-receptacle-spacing
  - https://link.nfpa.org/free-access/publications/70/2026
---

## Learn
This topic is **concepts only**. It explains how a house is wired so you can read plans, talk to
electricians and understand what an inspector checks. Working on household wiring is for trained,
qualified people with permits; nothing here asks you to open a box or touch house wiring.

### Which rulebook?
In the US the wiring rules come from **NFPA 70, the National Electrical Code (NEC)**. It is a model code:
it only becomes law when a state or local government adopts it, often with amendments, and different
places run different editions. This lesson summarizes the **2023 edition**; the 2026 edition was issued in
August 2025, and an inspector enforces whichever edition their jurisdiction has adopted. In Pennsylvania,
electrician licensing is set **by each municipality**, not the state, so both the license you'd need and the
local rules depend on where the work is. Always ask the local code office.

The NEC text is copyrighted; this lesson summarizes rules in plain words and names section numbers so you
can look them up (NFPA offers free online read-only access).

### From the street to the receptacle
1. **Service:** the utility's transformer feeds the house through an overhead drop or underground lateral.
   Most US homes get **120/240 V split-phase**: two hot conductors (each 120 V to neutral, 240 V between
   them) plus a neutral.
2. **Meter:** the utility's billing point (the bank statement of the house).
3. **Service equipment / main disconnect:** one main breaker that can switch off the whole house.
4. **Panelboard (panel):** bus bars carry power to **circuit breakers**. Each breaker protects one
   **branch circuit**.
5. **Branch circuit:** the wiring from a breaker out to the receptacles, lights and appliances it feeds.

**Analogy (IT):** the service is the ISP handoff, the main disconnect is the edge firewall's kill switch,
the panel is the core switch, and each branch circuit is a port with its own rate limit (the breaker).

### Three jobs, three kinds of conductor
| Conductor | Usual insulation colour | Job |
| --- | --- | --- |
| **Hot (ungrounded)** | Black or red | Carries current out from the breaker |
| **Neutral (grounded conductor)** | White or grey | Normal return path back to the panel |
| **Equipment grounding conductor** | Green or bare copper | Safety path only; carries current only during a fault (part 3) |

A 120 V circuit uses one hot and the neutral. A 240 V appliance (range, dryer, water heater) uses both hots.

### Breaker size matches wire size
The breaker protects the **wire**, not the appliance. Thin wire overheats at lower current, so the NEC
(2023, section 240.4(D)) caps the breaker for small copper conductors: **14 AWG on a 15 A breaker, 12 AWG on
20 A, 10 AWG on 30 A**. Remember AWG runs backwards: smaller number, thicker wire. A 20 A breaker on 14 AWG
wire is a classic fire-risk defect an inspector looks for.

### Circuits a dwelling must have (NFPA 70, 2023)
- **Small-appliance circuits** (210.11(C)(1) and 210.52(B)): at least two **20 A** circuits feed the
  receptacles in the kitchen, pantry, breakfast room and dining room, and they may not feed lights or
  receptacles in other rooms. Kitchens draw the heaviest plug-in loads (kettles, toasters, mixers).
- **Bathroom circuit** (210.11(C)(3)): at least one **20 A** circuit for bathroom receptacles.
- **Laundry circuit** (210.11(C)(2)): at least one **20 A** circuit for the laundry receptacles.
- Fixed appliances (range, dryer, water heater) get their own individual circuits; the plan says which.
- **General circuits** (often 15 A) feed bedroom and living-room receptacles and lights.

### Where receptacles go (210.52, 2023)
- **Wall spaces** (210.52(A)): in living spaces such as bedrooms, living rooms and kitchens, receptacles
  are spaced so that **no point along the floor line of a wall is more than 6 ft from a receptacle**. Any
  wall section **2 ft or wider** counts. The goal: no need for extension cords.
- **Kitchen countertops** (210.52(C)): no point along a countertop wall more than **2 ft** from a receptacle.
- **Bathrooms** (210.52(D)): at least one receptacle within **3 ft** of the outside edge of each sink.

## Example: laying out one wall
A bedroom wall runs 14 ft between two doorways, so both ends are breaks in the wall space.
- One receptacle covers at most 6 ft each way: 12 ft of wall. 14 ft > 12 ft, so **one is not enough**.
- Try receptacles at 6 ft and 12 ft from the left doorway. Left end (0 ft) is 6 ft from the first: OK.
  Right end (14 ft) is 14 − 12 = 2 ft from the second: OK. The point halfway between them (9 ft) is 3 ft
  from each: OK.
- So this wall needs **two** receptacles. A 12 ft wall between doorways could manage with exactly one,
  placed dead centre (6 ft from each end).

## Practice
1. What does the breaker on a branch circuit primarily protect?
2. What is the largest breaker allowed on 12 AWG copper branch-circuit wire?
3. Which two conductors does a 120 V circuit use for normal current flow?
4. A wall section between two doors is 1 ft 6 in wide. Does the 6 ft spacing rule require a receptacle on it?
5. How many 20 A small-appliance circuits must at least serve a dwelling's kitchen and dining area?
6. Who sets electrician licensing in Pennsylvania?

*Answers:* the wire (conductors), against overheating · 20 A · the hot and the neutral · no, wall spaces
under 2 ft don't count · two · each municipality (there is no statewide PA license).

## Apply it
**Paper and tape measure only; don't open or remove anything.** Pick one room and draw its walls to scale
on graph paper. Measure each wall section along the floor and mark doorways and other breaks. Mark the
receptacles you can see. Then check the room against the 6 ft rule: shade any stretch of wall more than
6 ft from a receptacle. Note whether the house was likely wired before the rule's current form, and remember
an older house is judged by the code in force when it was built, not today's.

## Bridges
Breaker sizing is *Ohm's law and electrical power* at work: more current through the same wire resistance
means more heat (P = I²R). Reading these rules off a plan is the floor-plan skill from *Reading electrical
drawings*, and finding them in the code book is the next topic, *Navigating the National Electrical Code*.

## Summary
- The NEC (NFPA 70) is a model code; local adoption decides which edition applies. PA licensing is municipal.
- Power flows: utility, meter, main disconnect, panel, breaker, branch circuit, device.
- Hot carries current out, neutral brings it back, the grounding conductor is for faults only.
- Breakers protect wire: 14 AWG/15 A, 12 AWG/20 A, 10 AWG/30 A.
- Dwellings need two 20 A small-appliance circuits, a 20 A bathroom circuit and receptacles at most 6 ft from any point on a wall.
