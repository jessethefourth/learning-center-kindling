---
id: lesson.elec_solar_pv.part3
topic: elec.solar_pv
part: 3
title: "PV safety, rapid shutdown, payback and the NABCEP PV Associate"
est_minutes: 40
sources:
  - https://iaeimagazine.org/electrical-fundamentals/nec-rapid-shutdown-requirements-and-ul-3741/
  - https://www.ecmweb.com/national-electrical-code/article/55236056/five-ways-the-2023-nec-is-impacting-the-electrified-home
  - https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-act-obbb
  - https://www.nabcep.org/certifications/associate-program/
  - https://www.nabcep.org/wp-content/uploads/2026/04/PVA-JTA-V.2026.2-FINAL.pdf
---

## Learn
### Why PV is different
Most electrical work starts with "turn it off". A PV array can't be turned off: **any light makes
voltage**. A string can hold hundreds of volts DC (Part 1), and DC arcs don't self-extinguish at a
zero crossing the way AC arcs tend to, so a loose connector can arc and start a fire. Add roofs, heat
and heavy modules, and the hazards are:
- **Falls** from roofs, ladders and roof openings.
- **Shock and arc flash** from energized DC conductors and from the AC side.
- **Heat, weather, lifting** and, for ground mounts, **digging**.

### Rapid shutdown (NEC 690.12)
Firefighters cut holes in roofs. **Rapid shutdown** lets anyone at the ground turn the roof's PV wiring
down to a safe level quickly. Under the 2017 NEC and kept in the 2020 and 2023 editions (summarized
from IAEI Magazine, January 2023):
- The **array boundary** is 1 foot from the array in every direction.
- **Outside** the boundary (and more than 3 feet into the building): conductors drop to **30 V or less
  within 30 seconds** of initiation.
- **Inside** the boundary: conductors drop to **80 V or less within 30 seconds**, or the system is a
  listed **PV hazard control system** (tested to **UL 3741**).
- An **initiation device** (often a labeled switch near the service, or the AC disconnect itself)
  starts it.

Because a typical module can exceed 40 V on a cold morning, the 80 V limit usually means **module-level
electronics** (microinverters or optimizers that drop to a safe voltage). Your municipality enforces
the code edition it adopted, so the exact rule depends on where the job is.

**Analogy (security):** rapid shutdown is incident-response containment. You can't remove the threat
(the sun), so you isolate it into small segments that can't hurt the responders.

### Disconnects and interconnection (described, not assigned)
PV systems need **disconnecting means** that open all ungrounded conductors at once, show on/off,
and lock if they're out of sight (the 2023 NEC clarified this in 690.15). Connecting to a home's
electrical system (**interconnection**, NEC Article 705) is licensed electrician work, done with
a permit and the utility's approval; the utility often swaps the meter for one that also counts exported energy.

### Does it pay? Incentives and payback
- **Federal credit (changed):** the residential clean energy credit (section 25D) that paid part of
  home solar costs is **not allowed for expenditures made after December 31, 2025**, under Public Law
  119-21 (IRS fact sheet FS-2025-05, August 21, 2025). Treat any older article promising "30% back"
  as out of date. State, utility and local programs vary; check them for the year you'd buy.
- **Simple payback = installed cost ÷ yearly savings.** It ignores the time value of money,
  panel degradation and rate changes, so finance people also compute net present value (NPV).

### The NABCEP PV Associate
NABCEP's **PV Associate (PVA)** is the entry-level solar credential (see `kb/certifications.yaml`).
Routes (checked 2026-12-13): a course with a NABCEP Associate Registered Training Provider, who
registers you for the exam; or about six months of documented full-time PV work; or converting an
older Entry Level award. Its 2026 job task analysis (v.2026) weights the exam:

| Domain | Share |
| --- | --- |
| Safety | 20% |
| Core knowledge | 20% |
| Design | 18.3% |
| Installation | 18.3% |
| Operations and maintenance | 13.3% |
| Sales and economics | 10% |

A scaled score of 65 passes. This three-part lesson touches every domain, but the exam goes deeper:
use the JTA as a checklist.

## Example
A 7.7 kW system (Part 2) costs **$21,000** installed in this example, with no federal credit.
It makes about 9,000 kWh a year, and electricity costs **$0.18 per kWh** (example rate; read yours off
your bill, including delivery charges).
- Yearly savings: 9,000 × 0.18 = **$1,620**.
- Simple payback: 21,000 ÷ 1,620 = **13.0 years**.
- If the same system had cost $14,700 (for example, through a state rebate), payback would be
  14,700 ÷ 1,620 = **9.1 years**.
Is 13 years good? It depends on how long the system lasts, how rates change and what else the
money could earn. That's the NPV question in fin.time_value_money.

## Practice
1. Why can't you make a rooftop array safe just by opening the inverter's AC disconnect?
2. Under rapid shutdown, conductors outside the array boundary must drop to what voltage, and how fast?
3. A system costs $18,000 and saves $1,500 per year. What's the simple payback?
4. Can a homeowner claim the federal 25D credit for panels installed in 2026?
5. Which NABCEP PVA domains are each 20% of the 2026 exam?

*Answers:* the modules still make DC voltage in light, so the roof wiring stays energized · 30 V or less within 30 seconds · 12 years · no; 25D isn't allowed for expenditures after December 31, 2025 · safety and core knowledge.

## Apply it
**12 V battery system on a bench:** a small "12 V" panel (10–20 W), a small PWM or MPPT charge
controller made for it, a 12 V sealed lead-acid or LiFePO4 battery (7–20 Ah), an inline fuse holder
with a fuse sized to the controller's manual, and a multimeter.
1. Read the controller manual. Most require connecting the **battery first**, then the panel; follow it.
2. Put the fuse in the positive lead close to the battery. A short across a battery can deliver a huge
   current even at 12 V, so keep tools and rings away from the terminals.
3. Cover the panel with a towel, connect the panel leads, then uncover it. Measure panel voltage and
   battery voltage, and note the controller's charging indicator.
4. Log battery voltage every 30 minutes for one sunny afternoon. Add a 12 V LED strip as a load in the
   evening and log again.
5. Disconnect in reverse order (cover the panel, panel off, then battery). Write down: what did the
   controller do when the battery got full? That's the same job, much smaller, as a hybrid inverter.

## Bridges
Payback is a time-value-of-money problem: bridge.solar_finance links this to fin.time_value_money.
Rapid shutdown and inverter monitoring also matter in OT security (sec.ot_ics): networked inverters
are internet-connected control devices that need the same patching and segmentation as any IoT fleet.

## Summary
- PV is always energized in light; falls, DC arcs and shock are the main hazards.
- Rapid shutdown (NEC 690.12, 2017–2023 editions): 30 V outside the 1 ft boundary and 80 V inside it
  within 30 s, or a UL 3741 listed hazard control system.
- Interconnection, disconnects and permits are licensed work, with utility approval.
- The federal 25D credit ended for expenditures after December 31, 2025; simple payback = cost ÷ yearly savings.
- NABCEP PV Associate: training-provider or experience route; 2026 exam weights safety and core knowledge 20% each.
