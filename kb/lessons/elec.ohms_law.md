---
id: lesson.elec_ohms_law
topic: elec.ohms_law
title: "Ohm's law and electrical power"
est_minutes: 40
sources:
  - https://www.nist.gov/pml/owm/metric-si/si-units
---

## Learn
Four quantities describe a simple circuit:

| Quantity | Symbol | Unit | Water-pipe picture |
| --- | --- | --- | --- |
| Voltage | V (or E) | volt (V) | Pressure pushing the water |
| Current | I | ampere (A) | How much water flows per second |
| Resistance | R | ohm (Ω) | How narrow the pipe is |
| Power | P | watt (W) | How much work the flow does |

**Ohm's law:** **V = I × R**. Rearranged: **I = V ÷ R** and **R = V ÷ I**.
Cover the one you want in this triangle and the other two show the formula:
```
    V
  -----
  I | R
```
**Power:** **P = V × I**. Substituting Ohm's law gives two more forms: **P = I² × R** and **P = V² ÷ R**.

**Series vs parallel:**
- In **series** (one path), resistances add: R = R1 + R2. The same current flows through each one.
- In **parallel** (several paths), each branch gets the full voltage, and the branch currents add.
  That's how household outlets are wired, and it's why adding appliances adds current on a circuit.

## Example
A 1,500 W space heater on a 120 V circuit:
- Current: I = P ÷ V = 1500 ÷ 120 = **12.5 A**.
- Its resistance when hot: R = V ÷ I = 120 ÷ 12.5 = **9.6 Ω**.
- On a 15 A circuit, that leaves only 2.5 A for anything else. Plug in a 1,000 W toaster too
  (about 8.3 A) and the total is about 20.8 A, so the breaker trips. That's the breaker doing its job.
- Electricians also learn the NEC rule that a **continuous** load (one running 3 hours or more)
  shouldn't use more than 80% of the circuit's rating. On a 15 A circuit that's 12 A, so this heater
  running all evening is already over it.

**The network bridge.** A PoE+ camera drawing 25 W at about 50 V pulls I = 25 ÷ 50 = **0.5 A**. Same
law, different job site.

## Practice
1. A 9 V battery across a 1,000 Ω (1 kΩ) resistor. What's the current?
2. A 60 W bulb on 120 V. Current? Resistance?
3. Two 100 Ω resistors in series on 12 V. Total resistance and current?
4. Which uses more power from a 120 V outlet: something drawing 2 A or 0.5 A? By how much?

*Answers:* 9 ÷ 1000 = 0.009 A = **9 mA** · 0.5 A and 240 Ω · 200 Ω and 0.06 A (60 mA) ·
2 A uses 240 W versus 60 W, so 180 W more.

## Apply it
**Battery voltage only:** a 9 V battery, a 1 kΩ resistor and a multimeter.
1. Measure the battery's voltage. It may be a little above or below 9 V.
2. Measure the resistor's resistance (with nothing connected to it).
3. Predict the current with I = V ÷ R.
4. Put the meter in series to measure current. Use the mA setting and move the red lead to the mA
   jack. Compare the reading to your prediction.
5. Work out the power: P = V × I. It will be tiny, about 0.08 W. That's why the resistor stays cool.

No breadboard? Use a free online circuit simulator and do the same steps.

## Bridges
Power over Ethernet budgets are Ohm's law and P = V × I applied to network gear: a switch's PoE budget in watts limits how many access points and cameras it can feed. The same habit of checking volts, amps and watts carries straight into the Network+ hardware lessons.

## Summary
- V = I × R, and P = V × I (also I²R and V²/R).
- Series resistances add. Parallel branches share the voltage, and their currents add.
- Real use: amps on a circuit = total watts ÷ volts. Size loads to the breaker, and keep continuous loads under 80%.
