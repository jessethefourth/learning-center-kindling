---
id: lesson.elec_residential_wiring.part3
topic: elec.residential_wiring
part: 3
title: "Grounding, bonding, GFCI and AFCI"
est_minutes: 40
sources:
  - https://www.osha.gov/etools/construction/electrical-incidents/ground-fault-circuit-interrupters
  - https://ecmweb.com/national-electrical-code/code-basics/article/21280067/nec-requirements-for-gfcis-and-afcis
  - https://library.e.abb.com/public/e67ba6516f3e499592397a995c1e95fb/The%202023%20NEC%20and%20what%20it%20means%20for%20residential%20ID.%201TQC110000E0005%20Rev.A_April%202023.pdf
  - https://www.mikeholt.com/files/PDF/23CC_Summaries.pdf
---

## Learn
Parts 1 and 2 covered how power gets to a device. This part covers what keeps people alive and houses
unburnt when something goes wrong. As before, it is **described, not assigned**.

### Grounding and bonding are different jobs
NEC **Article 250** (Grounding and Bonding, 2023) is long because these ideas get mixed up. In plain words:
- **Grounding (earthing)** connects the electrical system to the earth through a **grounding electrode**
  (ground rods, a metal water pipe, rebar in the foundation). It helps with lightning and utility surges
  and keeps system voltage steady relative to earth. The earth is a **poor** conductor, so it is **not** what
  trips a breaker during a fault.
- **The equipment grounding conductor** (the bare or green wire) is a low-resistance path from every metal
  box, appliance frame and receptacle ground pin back to the panel. If a hot wire touches a metal case, this
  path lets a large current flow, which trips the breaker in a fraction of a second instead of leaving the
  case live.
- **Bonding** connects metal parts together (pipes, boxes, frames) so they sit at the same voltage. No
  voltage difference means no shock between two things you touch at once.
- **Neutral and ground meet once:** at the service equipment, through the main bonding jumper. Downstream,
  in subpanels and at devices, they are kept separate, so normal neutral current never flows on metal parts
  or grounding wires.

**Analogy (security):** the equipment grounding conductor is the incident escalation path, there so the
alarm reaches the right place fast. Bonding is putting every system in the same trust zone so nothing
can be leveraged against another. Tying neutral to ground in more than one place is like duplicating a
route: traffic (current) takes paths it was never meant to.

### GFCI: a reconciliation check for current
A **ground-fault circuit interrupter** compares current going out on the hot with current coming back on
the neutral. They should match. If some current is missing, it's leaking somewhere else, possibly through
a person to ground. OSHA describes GFCIs as tripping when the difference is about **5 mA**, in as little
as 1/40 of a second.

**Analogy (banking):** every dollar that leaves an account must reconcile with a dollar arriving. A GFCI
runs that reconciliation continuously and freezes the account (opens the circuit) the moment a few
milliamps go unaccounted for.

Limits: a GFCI does **not** protect against current that goes out on the hot and back on the neutral
through you (touching hot and neutral at once looks like a normal load), and it does not replace the
breaker's overload protection.

Forms: a **GFCI receptacle** (TEST and RESET buttons on its face) protects itself and any receptacles wired
after it on its load side; a **GFCI breaker** protects the whole circuit from the panel on. Either must be
readily accessible.

**Where (NFPA 70 2023, 210.8(A), dwellings, summarized):** bathrooms, garages and accessory buildings,
outdoors, crawl spaces, basements, **all** kitchen receptacles (new in 2023: no longer only countertop
ones), areas with a sink and food or drink preparation, within 6 ft of a sink or of a tub or shower,
laundry areas, boathouses and indoor damp or wet locations, with a few listed exceptions. The 2023 edition
also requires GFCI protection for a list of specific appliances, such as dishwashers, ranges, dryers and
microwave ovens, whether they plug in or are hard-wired.

### AFCI: an intrusion detector for arcing
An **arc-fault circuit interrupter** watches the current's waveform for the signature of an **arc**: a
spark across a loose connection, a nail through a cable, or a crushed cord behind a bed. Arcs can start
fires without drawing enough current to trip an ordinary breaker. AFCIs look for that pattern and open the
circuit, much like an IDS matching traffic against attack signatures rather than just counting bytes.

**Where (NFPA 70 2023, 210.12(B), dwellings, summarized):** 120 V, 15 A and 20 A branch circuits feeding
kitchens, family, dining and living rooms, bedrooms, dens, sunrooms, recreation rooms, closets, hallways,
laundry areas and similar rooms. When existing circuits in those areas are extended or modified, AFCI
protection generally has to be added too.

| | GFCI | AFCI |
| --- | --- | --- |
| Protects | People (shock) | Property (fire) |
| Detects | Imbalance between hot and neutral (about 5 mA) | Arcing patterns in the waveform |
| Typical places | Wet, damp, outdoor, kitchen | Living and sleeping areas |
| Recognize it by | TEST/RESET buttons on a receptacle or breaker | Usually a breaker with a TEST button; AFCI receptacles also exist |

Combination devices (dual-function GFCI/AFCI) exist where both are required.

### Permits and inspection in Pennsylvania
New wiring work generally needs a permit and an inspection; the inspector checks it against the code
edition the jurisdiction has adopted. Who may do the work (and whether an electrician must be licensed) is
decided **by each municipality** in Pennsylvania; there is no statewide electrician license. Ask the local
code office before assuming anything.

## Example: will the GFCI trip?
A space heater plugged into a bathroom receptacle draws 8.000 A on the hot. A damaged cord lets some current
reach a grounded metal towel rail, and the neutral carries 7.993 A back.
- Difference: 8.000 − 7.993 = 0.007 A = **7 mA**.
- 7 mA is more than the ~5 mA threshold, so the GFCI **trips**.
- The ordinary 20 A breaker wouldn't notice: 8 A is well within its rating. That's why a GFCI exists.

Now the same heater, undamaged, draws 8.000 A out and 8.000 A back: difference 0, no trip, even though
8 A is a lot of current. GFCIs don't measure *how much*, only *whether it all came home*.

## Practice
1. Which conductor makes a breaker trip when a hot wire touches a metal appliance case?
2. Where are neutral and ground connected together in a properly wired house?
3. Hot carries 5.000 A and neutral carries 4.990 A. How many mA are missing, and should a GFCI trip?
4. Which device targets fires from loose connections and damaged cables?
5. Under the 2023 NEC, does GFCI protection in a dwelling kitchen apply only to countertop receptacles?
6. Name one shock a GFCI cannot prevent.

*Answers:* the equipment grounding conductor · only at the service equipment (main bonding jumper) ·
10 mA; yes, it's over about 5 mA · AFCI · no, it covers all kitchen receptacles · touching hot and neutral
at the same time (the current returns on the neutral, so nothing is missing).

## Apply it
**Look, don't touch: identify by sight only.** Take the room plans from earlier lessons and walk the house.
Without removing any cover or pressing anything:
1. Find every **GFCI receptacle** (TEST and RESET buttons) and mark it on your plan with "GFCI".
2. Look for small "GFCI Protected" stickers on plain receptacles: those are on the load side of a GFCI
   elsewhere. Draw an arrow from each to the GFCI you think protects it.
3. Note receptacles marked **TR** (tamper-resistant: shutters behind the slots).
4. Compare with the 2023 list above: which wet or kitchen locations in your home have no visible GFCI? (A
   GFCI breaker may protect them, or the house may predate the rule; an older home is judged by the code
   that applied when it was wired.) Write the questions you'd ask a licensed electrician or home inspector.

## Bridges
GFCI logic is the same reconciliation idea as double-entry bookkeeping in *Accounting basics*, and the
AFCI is signature-based detection, the idea behind the IDS rules you'll study for Security+ and CySA+.
Grounding and bonding come back in *Low-voltage systems*, where PoE and network racks need proper bonding
too.

## Summary
- Grounding ties the system to earth; the equipment grounding conductor clears faults; bonding equalizes voltage.
- Neutral and ground join only at the service equipment.
- A GFCI trips on about 5 mA of imbalance between hot and neutral: it protects people.
- An AFCI trips on arcing patterns: it protects against fire.
- NFPA 70 2023 extended GFCI to all dwelling kitchen receptacles; PA licensing and code adoption are local.
