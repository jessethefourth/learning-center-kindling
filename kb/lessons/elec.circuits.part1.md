---
id: lesson.elec_circuits.part1
topic: elec.circuits
part: 1
title: "Series and parallel circuits"
est_minutes: 35
---

## Learn
Ohm's law (V = I × R) tells you what happens in **one** resistor. Real circuits have several, and
how they are connected decides how the voltage and current split up. There are two basic ways.

### Series: one path
Every bit of current must pass through every part, one after another.

- **Current is the same everywhere** in the loop. Measure it anywhere and you get the same number.
- **Resistances add:** R_total = R1 + R2 + R3 ...
- **Voltages add up to the source.** Each resistor "uses up" part of the voltage (a *voltage drop*),
  and the drops add up to exactly the source voltage. This is **Kirchhoff's voltage law** (KVL):
  around any closed loop, the rises equal the drops.
- The bigger resistor gets the bigger share. That's a **voltage divider**:
  V across R1 = V_source × R1 ÷ R_total.
- **One break stops everything.** Open the loop anywhere and the current is zero everywhere (the old
  holiday light strings where one dead bulb killed the whole string).

### Parallel: several paths
Each part is connected straight across the source, on its own branch.

- **Voltage is the same across every branch:** each one gets the full source voltage.
- **Branch currents add:** I_total = I1 + I2 + I3 ... This is **Kirchhoff's current law** (KCL):
  the current flowing into a junction equals the current flowing out.
- **Total resistance goes down** as you add branches, and it is always *smaller than the smallest
  branch*. More paths means more total flow for the same push.
  - Two resistors: R_total = (R1 × R2) ÷ (R1 + R2) ("product over sum").
  - n equal resistors: R_total = R ÷ n.
  - Any number: 1 ÷ R_total = 1/R1 + 1/R2 + 1/R3 ...
- **One break affects only its branch.** The others keep working. That's why homes are wired in
  parallel: switching off a lamp doesn't switch off the fridge.

### Analogy: teller windows
Think of current as customers per minute and voltage as how hard the queue pushes forward.
- **Series** is a process where every customer must visit window 1, *then* window 2, *then* window 3.
  The same number of customers per minute passes each window, and each slow window adds delay
  (resistance). Close any one window and the whole line stops.
- **Parallel** is opening more windows side by side. Each window faces the same queue pressure,
  each serves its own stream, and the total served per minute is the sum. Opening another window
  (another branch) *lowers* the total resistance of the branch, even if that window is slow.
  Close one window and the others keep serving.

| | Series | Parallel |
| --- | --- | --- |
| Current | Same through every part | Splits; branch currents add |
| Voltage | Splits; drops add to the source | Same across every branch |
| Total resistance | Sum (bigger than any one) | Smaller than the smallest branch |
| One part opens | Everything stops | Only that branch stops |

## Example: the same two resistors, wired two ways
A 12 V battery and two resistors: R1 = 100 Ω and R2 = 200 Ω.

**In series**
- R_total = 100 + 200 = **300 Ω**.
- I = 12 ÷ 300 = **0.04 A (40 mA)**, the same through both.
- V1 = 0.04 × 100 = **4 V**; V2 = 0.04 × 200 = **8 V**. Check (KVL): 4 + 8 = 12 V. ✓
- Divider check: V2 = 12 × 200 ÷ 300 = 8 V. ✓ The resistor with twice the resistance takes twice the voltage.
- Power: P1 = 4 × 0.04 = 0.16 W; P2 = 8 × 0.04 = 0.32 W; total 0.48 W = 12 × 0.04. ✓

**In parallel**
- Each branch gets the full 12 V.
- I1 = 12 ÷ 100 = **0.12 A**; I2 = 12 ÷ 200 = **0.06 A**; total = **0.18 A** (KCL).
- R_total = (100 × 200) ÷ (100 + 200) = 20,000 ÷ 300 ≈ **66.7 Ω**, smaller than 100 Ω. ✓
  Check: 12 ÷ 66.7 ≈ 0.18 A, the same as the sum of the branches. ✓
- Power: P1 = 12 × 0.12 = 1.44 W; P2 = 12 × 0.06 = 0.72 W.

Notice what changed: wiring the same parts in parallel drew **4.5 times** the current (0.18 ÷ 0.04).
And 1.44 W would cook a common 1/4 W resistor. Checking the power of each part before you build is a
habit worth having from day one.

## Practice
1. 220 Ω, 330 Ω and 470 Ω are in series. What's the total resistance?
2. A 9 V battery feeds 1 kΩ and 2 kΩ in series. What's the current, and what's the voltage across the 2 kΩ resistor?
3. What's the total resistance of two 1 kΩ resistors in parallel? Of three 300 Ω resistors in parallel?
4. 60 Ω and 30 Ω are in parallel on a 6 V battery. Find the total resistance, each branch current and the total current.
5. In a series string, one resistor burns open. How much current flows, and what voltage would a meter read across the open resistor?
6. In a parallel circuit, one branch opens. What happens to the other branches and to the total current?

*Answers:* 1) 220 + 330 + 470 = **1,020 Ω**. · 2) 9 ÷ 3,000 = **3 mA**; 0.003 × 2,000 = **6 V**
(the 1 kΩ gets the other 3 V). · 3) 1,000 ÷ 2 = **500 Ω**; 300 ÷ 3 = **100 Ω**. · 4) (60 × 30) ÷ 90 =
**20 Ω**; 6 ÷ 60 = **0.1 A** and 6 ÷ 30 = **0.2 A**; total **0.3 A** (and 6 ÷ 20 = 0.3 A ✓). · 5) **Zero
current**; the meter reads the **full source voltage** across the open, because no current means no drop
across the good resistors. · 6) The other branches **keep working** at the same voltage and current; the
total current **drops** by the lost branch's share.

## Apply it
**Battery and breadboard only.** You need a 9 V battery (with a snap connector), a breadboard, a 1 kΩ
and a 2.2 kΩ resistor, and a multimeter. (No parts? Build the same circuits in the free Falstad circuit
simulator at falstad.com/circuit: right-click an empty spot to add parts.)

1. Measure the battery voltage and each resistor's resistance on its own (resistance is always measured
   with no power connected). Write the numbers down.
2. **Predict, then build series.** With an ideal 9 V: R_total = 3,200 Ω, I = 9 ÷ 3,200 ≈ 2.81 mA,
   V across 1 kΩ ≈ 2.81 V, V across 2.2 kΩ ≈ 6.19 V. Redo the maths with *your* measured values.
3. Measure each voltage drop (meter on DC volts, probes across the resistor) and check that they add up
   to the battery voltage.
4. **Predict, then build parallel.** Ideal: 9 mA through 1 kΩ, about 4.09 mA through 2.2 kΩ, total about
   13.1 mA; R_total ≈ 688 Ω.
5. Measure the total current by breaking the circuit and putting the meter **in series** (mA setting, red
   lead in the mA jack). Never touch the probes straight across the battery in current mode: the meter is
   nearly a dead short and you'll blow its fuse.
6. Pull one resistor out of the parallel circuit and re-measure. Did the other branch's current change?

## Bridges
This is Ohm's law (elec.ohms_law) applied to more than one part, and it's the reading skill behind
electrical drawings (elec.blueprints). On the IT side, a PoE switch is a parallel circuit: every powered
port is a branch, and the branch currents add up against the switch's power budget.

## Summary
- Series: one path, same current everywhere, resistances add, voltage drops add up to the source (KVL).
- Parallel: same voltage across every branch, branch currents add (KCL), total resistance is below the smallest branch.
- Two parallel resistors: product over sum; n equal resistors: R ÷ n.
- An open in series stops everything; an open in parallel stops only its branch.
- Always check each part's power (P = V × I) before you build.
