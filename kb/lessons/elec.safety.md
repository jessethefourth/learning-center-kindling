---
id: lesson.elec_safety
topic: elec.safety
title: "Electrical safety and lockout/tagout"
est_minutes: 40
sources:
  - https://www.osha.gov/control-hazardous-energy
  - https://www.ecfr.gov/current/title-29/section-1910.147
  - https://www.ecfr.gov/current/title-29/section-1910.333
  - https://www.nfpa.org/
---

## Learn
Electricity hurts people in three main ways:
- **Shock:** current flows through the body. **Current** is what does the harm, not voltage on its own,
  and the path matters (hand to hand across the chest is the worst). Roughly: about 1 mA is barely
  felt; somewhere around 10–20 mA, muscles can lock so you **can't let go**; around 100 mA or more
  across the heart can cause **ventricular fibrillation**, which is often fatal. Wet skin lowers the
  body's resistance, so the same voltage drives more current.
- **Arc flash and arc blast:** a short through the air releases extreme heat, light and pressure in a
  fraction of a second. It causes severe burns, blindness and hearing damage, and it can throw people.
  That's why qualified workers wear arc-rated PPE (personal protective equipment) sized to the hazard.
- **Secondary injuries:** falls from ladders after a shock, and fires.

**The rules.** In US workplaces, OSHA sets the law:
- 29 CFR **1910.333** covers electrical safety-related work practices.
- 29 CFR **1910.147** covers lockout/tagout, the control of hazardous energy.

**NFPA 70E** (Standard for Electrical Safety in the Workplace) is the consensus standard for how to do
it: approach boundaries, risk assessments, and choosing PPE. The core principle in all of them is to
**work de-energized**. Working live is the rare exception, and it needs justification, a permit and
qualified people.

### Lockout/tagout (LOTO)
LOTO makes sure equipment can't be switched back on while someone is working on it.
1. **Prepare:** know every energy source: electrical, plus stored energy such as capacitors, springs,
   pressure and gravity.
2. **Notify** everyone affected.
3. **Shut down** the equipment normally.
4. **Isolate:** open the disconnect or breaker.
5. **Lock and tag:** each worker puts **their own lock** on the isolation point and keeps the key. The
   tag says who, when and why. A tag alone is a warning, not a barrier.
6. **Release stored energy:** discharge capacitors, bleed pressure, block parts that could move.
7. **Verify zero energy:** try to start the equipment, then **test before you touch** with a meter using
   **live-dead-live**: prove the meter works on a known live source, test the circuit (dead), then
   prove the meter on the known source again.

Removal reverses this. Only the person who applied a lock removes it.

## Example
A technician needs to replace a motor contactor in a panel. They:
- notify the line operator and stop the machine
- open the disconnect and attach their personal lock and tag
- try the start button (nothing happens)
- check their meter on a known live source, measure the contactor terminals (0 V), and check the
  meter on the known source again

Only then do they open the panel. A second technician who joins adds their own lock. The equipment
can't restart until both locks are off.

*This is described so you know what correct practice looks like. Mains-voltage work belongs to
trained, qualified electricians, and it isn't something to try from a lesson.*

## Practice
1. Which does the damage in a shock, voltage or current?
2. Why does every worker put on their own lock?
3. What does "live-dead-live" prove, and why test the meter twice?
4. Name two kinds of stored energy LOTO must deal with.

*Answers:* current (voltage pushes it) · so no one can re-energize equipment while another person is
still working on it · that the circuit is dead *and* the meter was working when it said so ·
for example capacitors, springs, hydraulic or air pressure, gravity.

## Apply it
**Low voltage only.**
1. Practice live-dead-live with a multimeter and a 9 V battery. Measure the battery (live), measure a
   disconnected wire or the meter's leads touched together (dead), then measure the battery again.
2. Write a one-page LOTO procedure for a piece of equipment you know, such as a commercial mixer or a
   dish machine from a kitchen. List its energy sources, isolation points, how to verify zero energy,
   and who is notified.

## Bridges
Safety only works if every person on the crew understands it, so job-site Spanish (see *Job-site Spanish*) is a safety skill, not just a language one. Lockout/tagout also mirrors IT change control: nobody works on a system until it is isolated, labelled and verified.

## Summary
- Current through the body causes the harm. Arc flash burns and blasts. Work de-energized whenever possible.
- OSHA 1910.333 and 1910.147 are the law. NFPA 70E says how to work safely.
- LOTO: prepare, notify, shut down, isolate, lock and tag, release stored energy, verify (live-dead-live).
