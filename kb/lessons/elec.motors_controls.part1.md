---
id: lesson.elec_motors_controls.part1
topic: elec.motors_controls
part: 1
title: "Motor types, speed and the nameplate"
est_minutes: 35
---

## Learn
A motor turns electrical energy into rotation. Every motor works on the same idea: magnetic fields
push and pull on each other. The stationary part is the **stator**, the spinning part is the **rotor**,
and the job of the design is to keep the rotor's field always being "chased" by the stator's field.

### The main motor families
| Type | Power | How it keeps turning | Where you meet it |
| --- | --- | --- | --- |
| **Brushed DC** | DC | Carbon **brushes** rub on a **commutator** that flips the current every half turn | Toys, car wipers, cordless drills |
| **Brushless DC (BLDC)** | DC via electronics | A controller switches the coils in sequence; no brushes to wear | PC fans, drones, newer tools |
| **Single-phase induction** | AC, one phase | Needs a helper (start winding, often with a **capacitor**) to get going, then runs on its own | Furnace blowers, fridge compressors, bench grinders |
| **Three-phase induction** ("squirrel cage") | AC, three phases | Three phases make a **rotating magnetic field**; the rotor is dragged along | Pumps, fans, conveyors, nearly all industry |
| **Synchronous** | AC | Rotor locks to the field and turns at exactly its speed | Clocks, big compressors, some servo motors |
| **Stepper / servo** | DC pulses via a driver | Moves in precise steps or to a commanded position | 3D printers, CNC, robots |

The **three-phase induction motor** is the workhorse an electrician sees most. It has no brushes and
often no electrical connection to the rotor at all: the stator's rotating field *induces* current in
bars in the rotor (the "squirrel cage"), and that induced current makes the rotor's own field.

### Speed: synchronous speed and slip
The stator field spins at the **synchronous speed**:

**Ns = 120 × f ÷ P**  (Ns in RPM, f = supply frequency in Hz, P = number of poles)

The US grid runs at 60 Hz; Spain and most of Europe at 50 Hz. So a 4-pole motor's field turns at
120 × 60 ÷ 4 = **1800 RPM** in the US and 120 × 50 ÷ 4 = **1500 RPM** in Spain.

An induction rotor never quite catches the field: if it did, there would be no relative motion, no
induced current and no push. The gap is called **slip**:

**slip % = (Ns − actual RPM) ÷ Ns × 100**

Slip grows a little as the load grows. Typical full-load slip is a few percent.

**Analogy (kitchen):** the stator field is the expo calling tickets around the pass at a steady pace,
and the rotor is the line cook chasing them. The cook always runs slightly behind; the more tickets
(load), the further behind. If the cook ever caught up exactly, nothing would be pushing them.

### Reversing
- Brushed DC: swap the two supply leads.
- Three-phase: swap **any two** of the three supply leads; the field now rotates the other way.

### Starting current
At the instant a motor starts, the rotor is still, so slip is 100% and the motor draws a large
**inrush** (locked-rotor) current, several times its running current, for a moment. That is why
lights can dim when a big motor starts, and why motor protection (part 2) must tell a normal start
apart from a real overload.

### The nameplate
Every industrial motor carries a nameplate. The fields you'll use most:
| Field | Meaning |
| --- | --- |
| **HP** or **kW** | Mechanical output power. 1 hp ≈ 746 W |
| **V** | Rated voltage (often two, e.g. for two wiring arrangements) |
| **FLA** | Full-load amps: current at rated load. Overloads are set from this |
| **RPM** | Speed at full load (already includes slip) |
| **Hz**, **PH** | Frequency and phases |
| **SF** | Service factor: how far above rated HP it can run continuously (1.15 = 15% more) |
| **Insulation class**, **Enclosure** | Heat the windings tolerate; e.g. ODP (open drip-proof) or TEFC (totally enclosed fan-cooled) |

## Example: reading a nameplate
A nameplate says: 3 PH, 60 Hz, 1750 RPM, 5 HP.

1. **Poles.** The actual speed sits just under a synchronous speed. Candidates at 60 Hz: 3600 (2-pole),
   1800 (4-pole), 1200 (6-pole). 1750 is just under 1800, so it's a **4-pole** motor.
   Check: 120 × 60 ÷ 4 = 7200 ÷ 4 = 1800. ✔
2. **Slip.** (1800 − 1750) ÷ 1800 = 50 ÷ 1800 = 0.0278, about **2.8%**.
   Check: 2.8% of 1800 ≈ 50 RPM. ✔
3. **Output power.** 5 × 746 = **3730 W**, about 3.7 kW. Check: 3730 ÷ 746 = 5. ✔
4. **Same motor in Spain (50 Hz):** synchronous speed 120 × 50 ÷ 4 = **1500 RPM**, so it would run
   just under 1500. (Changing frequency changes speed, which is exactly what a variable frequency
   drive does; see part 2.)

## Practice
1. Synchronous speed of a 2-pole motor on 60 Hz?
2. A 60 Hz motor's nameplate says 1140 RPM. How many poles, and what's the slip?
3. Synchronous speed of an 8-pole motor on 60 Hz?
4. How do you reverse a three-phase induction motor?
5. Why does a motor draw much more current at the moment it starts than when running?
6. Roughly how many watts is a 2 hp motor's output?

*Answers:* 3600 RPM (120 × 60 ÷ 2) · 6 poles (Ns = 1200); slip = 60 ÷ 1200 = 5% · 900 RPM (7200 ÷ 8) ·
swap any two of the three supply leads · the rotor is stopped, so slip is 100% and induced current is
at its highest (inrush / locked-rotor current) · about 1492 W (2 × 746).

## Apply it
**Battery and paper only.**
1. If you have a small DC hobby motor (from a toy or a starter electronics kit), connect it to a
   2×AA battery holder (3 V). Note the direction, then swap the two leads and watch it reverse.
   With a multimeter on DC volts across the battery, compare the reading with the motor
   disconnected and while it runs, then while you gently pinch the shaft to slow it: the voltage
   sags as the current rises, the same thing that makes lights dim when a big motor starts.
2. Search the web for a manufacturer's datasheet for any small three-phase motor. From its
   listed RPM and frequency, work out the pole count, synchronous speed and slip, and do each
   calculation twice.

## Bridges
Three-phase power from elec.ac_theory is what makes the rotating field possible, and the formula
Ns = 120f/P is plain algebra (math.algebra). In OT security (sec.ot_ics), knowing that a drive can
change a motor's speed just by changing frequency explains why attackers target drives: Kindling's
"Securing the physical world" bridge.

## Summary
- Motor families: brushed DC, brushless DC, single-phase induction, three-phase induction, synchronous, stepper/servo.
- Synchronous speed Ns = 120 × f ÷ P; induction motors run slightly slower, and the gap is slip.
- Reverse DC by swapping the leads; reverse three-phase by swapping any two supply leads.
- Starting (inrush) current is several times running current, which protection must allow for.
- The nameplate gives HP, volts, FLA, RPM, Hz, phase, service factor and enclosure; FLA sets the overload.
