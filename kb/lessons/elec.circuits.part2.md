---
id: lesson.elec_circuits.part2
topic: elec.circuits
part: 2
title: "Combination circuits and finding faults"
est_minutes: 40
---

## Learn
Most real circuits are **combination** (series-parallel) circuits: some parts in series, some in
parallel. You solve them with the two rule sets from part 1, applied one piece at a time.

### The method: reduce, then expand
1. **Find a group that is purely series or purely parallel.** Two resistors are in series only if
   nothing else branches off between them. They are in parallel only if both ends connect to the same
   two points.
2. **Replace that group with one equivalent resistor** and redraw the circuit.
3. **Repeat** until one resistor is left: that's R_total.
4. **Total current** = V_source ÷ R_total.
5. **Expand back out**, step by step: use the total current to find the voltage drops on the series
   parts, then use each group's voltage to find its branch currents.
6. **Check** with Kirchhoff: drops around each loop add up to the source (KVL), and currents into
   each junction equal currents out (KCL).

**Kitchen analogy:** it's how you prep a complicated dish. You make the sauce (a sub-recipe) first and
treat it as one ingredient, then combine the components. When something tastes wrong, you go back and
taste each sub-recipe on its own.

### Faults: opens and shorts
| Fault | What it is | In series | In a parallel branch |
| --- | --- | --- | --- |
| **Open** | A break: infinite resistance (burnt resistor, loose wire, blown fuse) | Current stops everywhere; the full source voltage appears across the open | That branch stops; the rest keep working; total current drops |
| **Short** | An unwanted path with near-zero resistance | The shorted part drops ~0 V; current rises and the other parts drop more voltage | The short sits across every parallel branch: current soars, and a fuse or breaker should open |

### Measuring with a multimeter
- **Voltage:** probes **across** the part (in parallel with it), circuit powered.
- **Current:** break the circuit and put the meter **in series**, so the current flows through it.
- **Resistance:** **power off**, and lift at least one leg of the part, or the other paths around it
  skew the reading.

### Troubleshooting is half-splitting
You know the A+ troubleshooting method: test a theory, narrow it down. In circuits the fastest way is
**half-splitting**: measure in the middle of the circuit, decide which half holds the fault, then split
that half again. It's the same move as checking whether a network fault is before or after the switch.

## Example: one resistor feeding a parallel pair
A 12 V battery feeds R1 = 100 Ω in series with a parallel pair, R2 = 300 Ω and R3 = 600 Ω.

**Reduce**
- R2 ∥ R3 = (300 × 600) ÷ (300 + 600) = 180,000 ÷ 900 = **200 Ω**.
- R_total = 100 + 200 = **300 Ω**.

**Expand**
- I_total = 12 ÷ 300 = **0.04 A (40 mA)**. All of it flows through R1.
- V1 = 0.04 × 100 = **4 V**. V across the pair = 0.04 × 200 = **8 V**. KVL: 4 + 8 = 12 V. ✓
- I2 = 8 ÷ 300 ≈ **26.7 mA**; I3 = 8 ÷ 600 ≈ **13.3 mA**. KCL: 26.7 + 13.3 = 40 mA. ✓
- Power: R1 = 4 × 0.04 = 0.16 W; R2 = 8 × 0.0267 ≈ 0.21 W; R3 = 8 × 0.0133 ≈ 0.11 W;
  total ≈ 0.48 W = 12 × 0.04. ✓

**What faults look like**
- **R3 opens:** R_total = 100 + 300 = 400 Ω, I = 12 ÷ 400 = 30 mA, V1 = 3 V, V2 = 9 V. The voltage
  across R2 *rises* from 8 V to 9 V: losing a parallel branch shifts voltage onto it.
- **R3 shorts:** the pair becomes 0 Ω, so R_total = 100 Ω, I = 120 mA, V1 = 12 V and the pair drops 0 V.
  R1 now dissipates 12 × 0.12 = 1.44 W, enough to burn a 1/4 W resistor. That's why shorts start fires.

## Practice
1. A 15 V source feeds R1 = 50 Ω in series with two 200 Ω resistors in parallel. Find R_total, the total current, V1 and the current in each 200 Ω resistor.
2. Two 1 kΩ resistors in series are placed in parallel with a 2 kΩ resistor. What's the total resistance?
3. A 24 V source feeds R1 = 20 Ω in series with 30 Ω and 60 Ω in parallel. Find R_total, the total current, V1, the voltage across the pair, and both branch currents.
4. In the worked example, the total current is zero and you read 12 V across R1. What's the fault?
5. Why does the meter go in series to measure current, and what happens if you put it straight across a battery while it's set to amps?

*Answers:* 1) 200 ∥ 200 = 100 Ω, R_total = **150 Ω**, I = 15 ÷ 150 = **0.1 A**, V1 = 0.1 × 50 = **5 V**,
the pair gets 10 V, so each 200 Ω carries **0.05 A** (0.05 + 0.05 = 0.1 ✓). · 2) The series pair is
2 kΩ, and 2 kΩ ∥ 2 kΩ = **1 kΩ**. · 3) 30 ∥ 60 = 1,800 ÷ 90 = 20 Ω, R_total = **40 Ω**, I = 24 ÷ 40 =
**0.6 A**, V1 = **12 V**, pair **12 V**, 12 ÷ 30 = **0.4 A** and 12 ÷ 60 = **0.2 A** (0.4 + 0.2 = 0.6 ✓). ·
4) **R1 is open:** no current flows, so the good parts drop nothing and the full 12 V appears across the
break. · 5) Current must flow **through** the meter to be counted. In amps mode the meter is nearly zero
ohms, so across a battery it's a **short**: a big current flows and the meter's fuse blows (or the
battery and leads get hot).

## Apply it
**9 V battery and breadboard, or the Falstad simulator.** Parts: one 1 kΩ and two 2.2 kΩ resistors, a
9 V battery, a multimeter.

1. Build R1 = 1 kΩ in series with the two 2.2 kΩ resistors in parallel.
2. **Predict first** (ideal 9 V): pair = 1.1 kΩ, R_total = 2.1 kΩ, I ≈ 4.29 mA, V1 ≈ 4.29 V, pair ≈
   4.71 V, about 2.14 mA in each 2.2 kΩ. Redo it with your measured battery voltage.
3. Measure V1 and the voltage across the pair. Do they add up to the battery voltage?
4. **Make an open:** pull one 2.2 kΩ out. Predict (R_total = 3.2 kΩ, I ≈ 2.81 mA, V1 ≈ 2.81 V, the
   remaining 2.2 kΩ ≈ 6.19 V), then measure. Did the voltage across the parallel part rise, as in the example?
5. **Make a short in the simulator only:** in Falstad, draw a wire across the pair and watch the current
   through R1 jump to about 9 mA. On the real breadboard, don't create shorts on purpose.
6. Ask a friend (or yourself, eyes closed) to pull one part, then find the fault by measuring only voltages. Half-split.

## Bridges
Electrical drawings (elec.blueprints) are combination circuits on paper, and half-splitting is the same
method as the A+ troubleshooting steps you already use (it.troubleshooting). Low-voltage and PoE work
(elec.low_voltage) relies on exactly this kind of voltage-drop reasoning over long cable runs.

## Summary
- Combination circuits: reduce series and parallel groups to one resistor, find the total current, then expand back out.
- Check every answer with KVL (loop drops = source) and KCL (current in = current out).
- An open stops current and shows the full voltage across the break; a short drops ~0 V and makes current soar.
- Voltage is measured across a part, current in series with it, resistance with the power off.
- Troubleshoot by half-splitting: measure the middle, then halve the suspect side.
