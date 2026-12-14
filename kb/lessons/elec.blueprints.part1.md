---
id: lesson.elec_blueprints.part1
topic: elec.blueprints
part: 1
title: "Reading electrical floor plans: symbols, legends and circuits"
est_minutes: 35
sources:
  - https://cedreo.com/blog/electrical-symbols/
  - https://documents.epfl.ch/users/b/br/bruehlme/www/IEEE%20315%20electric-symbols.pdf
---

## Learn
An electrical drawing is a set of instructions written in symbols. Electricians spend a large part of
every job reading them: before work starts (to plan material and labour), during it (to put each device in
the right spot) and at inspection (to show the work matches what was approved).

### Kinds of drawings you will meet
| Drawing | What it shows | Where you see it |
| --- | --- | --- |
| **Floor plan (electrical plan)** | Where devices sit in the building, drawn over the architect's floor plan | Houses, offices, every building job |
| **Schematic** | How parts are connected electrically, with no regard for where they physically sit | Equipment, controls, circuit boards |
| **Wiring diagram** | Actual terminals and wire runs between parts, close to how it looks inside | Appliances, control panels |
| **One-line (single-line) diagram** | How power flows from the utility through the main equipment, one line per circuit path | Services, commercial buildings (part 2) |
| **Schedules** | Tables: panel contents, light fixture types, equipment ratings | Every commercial set (part 2) |

This part covers the floor plan, the drawing a residential electrician reads most.

### The legend comes first
Symbol standards exist (IEEE 315 covers graphic symbols for schematic-style diagrams, and US plan symbols
are standardized too), but architects and engineers bend them. **Every plan set has a legend (symbol
list), and the legend on the sheet wins.** Read it before anything else, the same way you read a network
diagram's key before assuming a cylinder means a router.

### Common floor-plan symbols (typical US usage)
| Symbol | Meaning |
| --- | --- |
| Circle with two short parallel lines through it | Duplex receptacle (two sockets) |
| Same circle with one line | Single receptacle |
| Receptacle with a note such as **GFCI**, **WP** or **DW** | GFCI-protected, weatherproof, or a dedicated outlet for a named appliance (DW = dishwasher, REF = refrigerator) |
| **S** | Single-pole switch (one switch controls the light) |
| **S3** | Three-way switch (two switches control one light, e.g. top and bottom of stairs) |
| **S4** | Four-way switch (added between two three-ways for a third control point) |
| **SD** or **D** | Dimmer |
| Circle on the ceiling, often with a letter | Ceiling light; the letter points to the fixture schedule |
| Circle labelled **R** or **REC** | Recessed light |
| Circle or half-circle attached to a wall | Wall light (sconce) |
| Rectangle, often labelled | Panelboard |

### Lines that connect things
- A **curved line** (often dashed) from a switch to lights shows **which switch controls which lights**.
  It is a control relationship, not the cable route. The electrician decides the actual route in the field.
- A short line with an **arrowhead** and a number, such as "A-7", is a **home run**: this circuit runs back
  to panel A, circuit 7. Extra tick marks on the line can show how many conductors are in the run; the
  legend says how they are drawn.
- Devices with the same circuit number are on the **same branch circuit**, like hosts in the same VLAN.

### Notes, scale and revisions
- **General notes** apply to the whole sheet ("all bathroom receptacles GFCI protected").
- **Keyed notes** are numbered tags (a number in a hexagon or circle) that point to one specific item.
- **Scale** (e.g. 1/4" = 1'-0") lets you measure distances. Always check the written dimension first; prints
  get copied at other sizes.
- The **title block** names the project, sheet number (E-101 is a common electrical sheet number style) and
  **revision**. Working from an old revision is like patching the wrong server: careful work, wrong target.

**Analogy (IT):** an electrical plan is a network diagram for power. The legend is the diagram key, the
circuit number is the switch port or VLAN tag, a home run is the uplink back to the core, and the
switch-to-light curve is a logical link, not a cable path.

## Example: reading a bedroom plan
The plan shows a 12 ft by 14 ft bedroom. You see:
- four duplex receptacle symbols on the walls, each tagged "2";
- one ceiling light labelled "A" with a dashed curve to an **S** symbol next to the door;
- a home run arrow from one receptacle marked "A-2";
- a keyed note "3" next to the window wall: "Receptacle below window, centred."

Reading it: all four receptacles are on panel A, circuit 2. The ceiling light is fixture type A (check the
fixture schedule) and is controlled by one single-pole switch by the door. Its circuit number isn't shown,
so a general note or the light's circuit tag elsewhere must say which circuit feeds it; if nothing does,
that's a question for the designer (an RFI, request for information), not a guess.

## Practice
1. What do you read first on any unfamiliar plan set?
2. A switch symbol shows **S3**. How many of them would you expect to control one light?
3. A dashed curve runs from a switch to three recessed lights. Does it show the cable route?
4. A home run is marked "B-14". What does that tell you?
5. A light symbol carries the letter "C". Where do you find out what fixture that is?

*Answers:* the legend (symbol list) and general notes · two (three-way switches work in pairs) · no, only
which switch controls them · the circuit goes back to panel B, circuit 14 · the fixture (luminaire)
schedule.

## Apply it
**Paper only.** Draw an electrical floor plan of one room in your home, roughly to scale on graph paper
(one square = 1 ft). Without opening anything, mark every receptacle, switch and light you can see using
the symbols above, and add a small legend in the corner. Draw dashed curves from each switch to what it
controls (flip the switches to find out). Guess which devices share a circuit and give them the same
number in pencil. Keep the sheet: in part 2 you'll turn it into a panel schedule and a one-line diagram.

## Bridges
Reading a plan is the same skill as reading a network diagram in *Switches, routers, access points and
cabling*: a key, logical links and labels you must trust only after checking. Low-voltage plans for PoE
cameras and access control (*Low-voltage systems*) use the same sheet conventions.

## Summary
- Plan sets include floor plans, schematics, wiring diagrams, one-line diagrams and schedules.
- Read the legend first: symbols vary between offices, and the sheet's legend wins.
- Switch curves show control, not cable routes; home run arrows name the panel and circuit.
- Check scale, notes and the revision in the title block before you act on a drawing.
