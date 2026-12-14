---
id: lesson.elec_motors_controls.part2
topic: elec.motors_controls
part: 2
title: "Relays, contactors, starters and overloads"
est_minutes: 35
sources:
  - https://www.se.com/us/en/faqs/FA87530/
  - https://www.ecmag.com/section/codes-standards/motors-motor-circuits-and-controllers-article-430
---

## Learn
You could start a motor with a big switch, but industry almost never does. A motor needs to be
started from a push button 30 metres away, by a pressure switch or by a PLC, and it needs protecting
from overheating. That is the job of the **motor controller**.

### Two circuits: control and power
Motor control always has **two separate circuits**:
- The **power circuit** carries the motor's full current from the supply to the motor.
- The **control circuit** carries a small current through buttons, switches and a **coil**. It is
  often at a lower voltage than the motor, supplied by a small control transformer or a DC supply.

The link between them is an electromagnet: a small current in the coil pulls a set of heavy contacts
closed in the power circuit.

**Analogy (IT):** the control circuit is the management network, the power circuit is the data plane.
A tiny command on the management side (energize the coil) makes the heavy-traffic side move, and the
two are deliberately kept separate.

### Relays and contactors
A **relay** is a coil plus one or more contacts. When the coil is energized, every contact changes state:
- **NO (normally open)** contacts close.
- **NC (normally closed)** contacts open.

"Normally" means *with the coil de-energized*, the way it sits on the shelf.

A **contactor** is a heavy-duty relay built for power loads: several **poles** (one per phase, so three
for a three-phase motor), contacts rated for motor inrush, and arc-quenching to cope with breaking
large currents. Contactors also carry small **auxiliary contacts** (NO or NC) used back in the control
circuit, for example to hold the contactor in or to light a "running" lamp.

| | Relay | Contactor |
| --- | --- | --- |
| Switches | Signals, small loads | Motors, heaters, lighting banks |
| Poles | Often 1–4 small contacts | Usually 3 power poles + auxiliaries |
| Typical home | Control panels, PLC outputs | Motor starters, HVAC units |

### Overloads: protecting the motor from heat
A motor that is jammed, overworked or running on a lost phase draws more than its FLA and slowly
cooks its insulation. An **overload relay** watches the motor current and trips if it stays too high
for too long. Two common kinds:
- **Thermal (bimetal or melting alloy):** motor current heats an element; heat bends a strip that
  opens a contact. It naturally "remembers" heat, like a motor does.
- **Electronic:** current transformers measure each phase; it can also detect phase loss and imbalance.

The overload's trip contact is an **NC contact wired into the control circuit**, in series with the
coil. When it trips, the coil drops out and the contactor opens the motor. It does not open the power
lines itself. After it trips it must be reset (manually or automatically, depending on setting).

**Trip class** tells you how fast it trips. Per Schneider Electric's explanation of the classes: at
600% (six times) the current setting, a **Class 10** overload trips in 10 seconds or less, **Class 20**
in 20 s or less, **Class 30** in 30 s or less. Class 10 is common with IEC-style equipment, Class 20
with NEMA-style; Class 30 suits loads that take a long time to get up to speed.

### Two different protections
| Protection | Protects against | Speed | Device |
| --- | --- | --- | --- |
| **Short-circuit and ground-fault** | Faults: huge currents in a fraction of a second | Instant | Fuses or circuit breaker ahead of the starter |
| **Overload** | Sustained moderate overcurrent that cooks the motor | Seconds to minutes, on a time curve | Overload relay in the starter |

An overload relay deliberately *ignores* a normal start's inrush (it's brief) and cannot clear a short
circuit. A breaker sized for faults deliberately *doesn't* trip on a slow overload. You need both.

**Analogy (security):** the fuse is the firewall rule that drops a packet flood immediately. The
overload is the account-lockout policy: one failed login is tolerated, but a sustained pattern trips
the lockout, which then needs a reset.

In the US, motor circuits, their protection and their controllers are covered by **Article 430 of the
NEC (NFPA 70)**. Sizing those parts is a licensed electrician's job using the code itself.

### Starters
A **motor starter** = contactor + overload relay, as one unit.
- **Manual starter:** a switch with built-in overload, operated by hand. Small motors.
- **Magnetic (full-voltage, "across-the-line") starter:** contactor + overload, controlled remotely by
  buttons, sensors or a PLC. The motor gets full voltage at once, so full inrush current.
- **Reversing starter:** two contactors, one of which swaps two phases (part 1), with interlocks so both
  can never close at once (part 3).
- **Reduced-voltage starting:** soft starters (electronics ramp the voltage up) or wye-delta
  arrangements cut the inrush and the mechanical jolt on large motors.
- **Variable frequency drive (VFD):** electronics that change the supply frequency, and so the speed
  (Ns = 120f/P from part 1). Drives also soft-start, and most have overload protection built in.

## Example: what happens when you press Start, and when it trips
A conveyor motor has FLA 8 A; the overload is set to 8 A, Class 20.

1. Operator presses **Start**. The control circuit is complete through Stop (NC), Start (NO), the coil
   and the overload's NC contact. The contactor coil energizes.
2. The three main poles close: the motor gets power and draws its inrush for a moment, then settles
   near 8 A. The overload sees a brief spike and doesn't trip.
3. A box jams the belt. Current climbs and stays high. At 600% of the setting, that's 6 × 8 = **48 A**
   (check: 48 ÷ 8 = 6 ✔), and a Class 20 relay would trip within 20 s. At smaller overloads it takes
   longer, following its trip curve.
4. The overload trips: its NC contact opens, the coil loses power, the contactor drops out and the motor stops.
5. Someone clears the jam, finds *why* it jammed, resets the overload, and presses Start again.

The repair itself (opening the panel) would be done under lockout/tagout (elec.safety). This is
described, not something to try.

## Practice
1. In which circuit is the contactor coil: control or power?
2. A relay's NC contact: open or closed when the coil is energized?
3. Which device clears a short circuit: the overload relay or the fuse/breaker?
4. A Class 10 overload is set to 12 A. What current is "600%," and how fast must it trip at that current?
5. Name two things that make up a magnetic motor starter.
6. Which kind of starter lets you change a pump's speed?

*Answers:* control · open · the fuse or breaker · 72 A (6 × 12); within 10 seconds · a contactor and an
overload relay · a variable frequency drive (VFD).

## Apply it
**Simulator only.** Open Paul Falstad's free browser circuit simulator (falstad.com/circuit).
1. Build a control circuit: a 12 V DC source, a switch, and a **relay** coil in series.
2. Use one of the relay's contacts to switch a separate lamp circuit (the lamp stands in for the motor)
   from its own source. Flip the switch and watch a small coil circuit control a separate load.
3. Add a second switch in series with the coil, closed by default, and label it "OL" (overload).
   Open it while the "motor" runs: the coil drops out and the lamp goes off, just as a real overload
   trip does.
4. Write one sentence on why the overload contact goes in the control circuit, not in the motor leads.

## Bridges
The overload's time-based trip is the same idea as rate limiting and account lockout in security, and
reading which way a contact sits "normally" is the NOT gate from math.logic_boolean. Contactors are
exactly what PLC outputs drive (elec.plc_basics), and in sec.ot_ics an attacker who can energize a
contactor coil can start real machinery.

## Summary
- Motor control has a low-current control circuit (coil, buttons) and a high-current power circuit (contacts, motor).
- Relays and contactors use a coil to change NO and NC contacts; contactors are built for motor loads.
- A starter is a contactor plus an overload relay; its NC overload contact drops the coil on a sustained overcurrent.
- Trip classes 10/20/30 mean tripping within 10/20/30 s at 600% of the setting.
- Fuses or breakers handle short circuits; overloads handle slow overheating. You need both.
