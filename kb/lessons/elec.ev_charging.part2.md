---
id: lesson.elec_ev_charging.part2
topic: elec.ev_charging
part: 2
title: "Load calculations, load management and the EVITP path"
est_minutes: 40
sources:
  - https://www.ecmweb.com/national-electrical-code/article/21277122/the-apprentices-guide-to-article-625
  - https://www.ecmweb.com/national-electrical-code/article/55236056/five-ways-the-2023-nec-is-impacting-the-electrified-home
  - https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-act-obbb
  - https://evitp.org/frequently-asked-questions/
  - https://evitp.org/training/
---

## Learn
A Level 2 charger is often the **largest load in a house**, and it runs for hours. Before one goes in,
an electrician answers two questions: can the **branch circuit** carry it, and can the **service**
(the whole home's supply from the utility) carry it on top of everything else?

### Question 1: the circuit (continuous load)
A **continuous load** is one expected to run at full current for **3 hours or more**. EV charging is
treated as continuous. The NEC (Article 625, section 625.41) requires the overcurrent protection
(the breaker or fuse) for EV equipment to be sized at **125% of the equipment's maximum load**.
Flip it around and you get the familiar rule of thumb: the charger may use only **80%** of the
breaker's rating.

| EVSE continuous current | × 1.25 | Minimum breaker |
| --- | --- | --- |
| 16 A | 20 A | 20 A |
| 32 A | 40 A | 40 A |
| 40 A | 50 A | 50 A |
| 48 A | 60 A | 60 A |

The wire is then sized for that breaker, so a bigger charger means heavier wire.

### Question 2: the service (load calculation)
A **load calculation** (NEC Article 220) adds up the home's loads, applies **demand factors** (not
everything runs at once) and compares the result with the service rating. The 2023 NEC added
**220.57**: an EVSE counts as **7,200 VA or its nameplate rating, whichever is larger**. (7,200 VA is a
30 A, 240 V circuit.) Volt-amperes (VA) work like watts for this purpose.

Service capacity in VA = service amps × 240 V for a typical single-phase home: 100 A → 24,000 VA;
200 A → 48,000 VA.

### When the numbers don't fit
- **Load management:** an automatic system that throttles or pauses the charger when other big loads
  run (or shares one circuit between two chargers). Where one is used, the load the code counts is the
  maximum the system allows.
- A **smaller charger setting**: many EVSE units let the installer set a lower maximum current.
- A **service upgrade**: the expensive option, involving the utility.

**Analogy (IT):** a PoE switch has a power budget. You can't plug in a 60 W device just because a port
is free; you add up the budget, use power management to prioritize ports, or buy a bigger switch.
Same three choices.

### Money: the federal credit ended
The federal alternative fuel refueling property credit (section 30C), which covered part of a home
charger, is **not allowed for property placed in service after June 30, 2026** (IRS fact sheet
FS-2025-05, August 21, 2025). Utilities and states sometimes run their own rebates; check the current
year's terms.

### The EVITP credential
EVITP (Electric Vehicle Infrastructure Training Program; see `kb/certifications.yaml`, checked
2026-12-13) is a **20-hour online course plus a live-proctored exam** (70% passes; $350 for training at
the time of checking). It covers site assessment, load calculations, the NEC, jobsite safety and DC fast
chargers. It's **for electricians only**: a state license or certification, or, where a state has no
license, 8,000 documented hours of electrical construction work. **Pennsylvania has no statewide
electrician license**; licensing is set by each municipality, so a PA electrician should ask EVITP how it
treats a municipal license. Certification lasts three years. In Kindling's plan it comes late, after
journeyman-level experience.

## Example
**Circuit.** A 40 A EVSE: 40 × 1.25 = **50 A** breaker minimum. Its power: 240 × 40 = 9,600 VA.

**Service, house A:** 200 A service (48,000 VA). The existing calculated load (after demand factors)
is 32,000 VA.
- Add the EVSE at its nameplate, 9,600 VA (larger than 7,200): 32,000 + 9,600 = **41,600 VA**.
- 41,600 ÷ 240 = **173.3 A**, under 200 A. It fits.

**Service, house B:** 100 A service (24,000 VA), existing calculated load 19,000 VA. The owner wants a
small 16 A (3,840 VA) unit.
- 220.57 counts it at **7,200 VA** (larger than 3,840): 19,000 + 7,200 = 26,200 VA.
- 26,200 ÷ 240 = **109.2 A**, over 100 A. Options: a load management system, or a service upgrade.

(Real load calculations follow the edition and method your municipality adopted; this shows the idea.)

## Practice
1. An EVSE draws 32 A continuously. What's the minimum breaker size?
2. Why is EV charging treated as a continuous load?
3. Under the 2023 NEC's 220.57, how is a 5,000 VA (nameplate) EVSE counted?
4. A 200 A service has a calculated load of 40,000 VA. Can it take a 9,600 VA EVSE without load management?
5. Can a home charger installed in August 2026 qualify for the federal 30C credit?
6. Can a Pennsylvania homeowner with no electrical background take the EVITP course?

*Answers:* 40 A · it usually runs 3 hours or more at full current · at 7,200 VA (the larger value) · no: 49,600 VA ÷ 240 = 206.7 A, over 200 A · no, 30C isn't allowed for property placed in service after June 30, 2026 · no; it's only for licensed or certified electricians, or those with 8,000 documented hours where there's no state license.

## Apply it
**12 V battery bench, no house wiring:** a 12 V battery (a 7–12 Ah sealed lead-acid or LiFePO4 pack),
an inline fuse holder with a few blade fuses (for example 3 A, 5 A, 7.5 A), two or three small 12 V loads
(an LED strip, a 12 V computer fan, a 12 V lamp), and a multimeter.
1. Keep the fuse in the positive lead next to the battery for every step.
2. Measure each load's current on its own: meter in series on the 10 A range.
3. Treat every load as "continuous". Add the currents for all loads together, multiply by 1.25 and pick
   the smallest fuse that's at least that size. That's your mini 625.41.
4. Now pretend the budget is only the next fuse size down. Plan "load management": which two loads
   could run together, and which one must wait? Test your plan by measuring the total.
5. Write it up as a one-page "load calc" with a table: load, measured amps, × 1.25, fuse chosen.

## Bridges
Load management is the same budgeting used for PoE switches (bridge.poe_power) and UPS sizing in data
centers. Smart load management and networked EVSE also connect to building automation and sec.ot_ics,
where the controller deciding who gets power is a device worth securing.

## Summary
- EV charging is a continuous load: breaker at least 125% of the EVSE's maximum (charger uses 80% of it).
- Service load calcs add loads with demand factors; the 2023 NEC counts EVSE at 7,200 VA or nameplate, whichever is larger.
- If it doesn't fit: load management, a lower charger setting, or a service upgrade.
- The federal 30C home-charger credit ended for property placed in service after June 30, 2026.
- EVITP is for electricians only (20-hour course, proctored exam, 3 years); PA licensing is municipal.
