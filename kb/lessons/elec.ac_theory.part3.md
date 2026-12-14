---
id: lesson.elec_ac_theory.part3
topic: elec.ac_theory
part: 3
title: "AC power: watts, VA, VAR and power factor"
est_minutes: 35
sources:
  - https://www.falstad.com/circuit/directions.html
---

## Learn
In DC, power is simply P = V × I. In AC, that only holds when voltage and current are in phase (a
heater, an incandescent bulb). Once a coil or capacitor shifts the current, some of the energy just
sloshes back and forth between the source and the load every cycle without doing any work.

### Three kinds of power
| Name | Symbol | Unit | What it is | Formula |
| --- | --- | --- | --- | --- |
| **Real (true) power** | P | watt (W) | Does the work: heat, light, motion | P = V × I × cos θ (or I² × R) |
| **Reactive power** | Q | volt-amp reactive (VAR) | Energy borrowed and returned each cycle by coils and capacitors | Q = V × I × sin θ (or I² × X) |
| **Apparent power** | S | volt-amp (VA) | What the wires and the source must actually carry | S = V × I |

They form the **power triangle**: P along the bottom, Q up the side, S as the long side.
**S² = P² + Q²**, the same right triangle as R, X and Z in part 2.

### Power factor
**Power factor (PF) = P ÷ S = cos θ**, a number from 0 to 1.
- PF = 1: everything you pay to deliver does work (pure resistance).
- **Lagging** PF: inductive loads (motors, transformers, older fluorescent ballasts). The most common
  kind in buildings.
- **Leading** PF: capacitive loads.
- For the same real power, a **lower PF means more current**, so bigger wires, bigger transformers and
  more heat losses. That's why utilities care about it on large commercial and industrial sites.
- **Power factor correction:** add capacitors near inductive loads. The capacitor's leading reactive
  power cancels the motor's lagging reactive power, so the supply carries less current for the same work.

**Bar analogy:** a pint of beer. The glass is apparent power (S), the beer is real power (P) and the
foam is reactive power (Q). You pay for and carry a full glass, but only the beer quenches thirst. Power
factor correction is a better pour.

### Where you've already met this: UPS ratings
A UPS (uninterruptible power supply) is usually rated in **both** VA and watts, for example a label like
"1500 VA / 900 W". The VA figure is what its electronics can carry; the watt figure is the real power it
can deliver. You must stay under **both**. Modern server and PC power supplies use *active PFC* (power
factor correction) to keep their PF close to 1.

## Example: the coil circuit, then a motor
**From part 2:** 12 V, R = 30 Ω, X_L = 40 Ω, Z = 50 Ω, I = 0.24 A, θ ≈ 53.1°, so cos θ = 30 ÷ 50 = **0.6**
and sin θ = 40 ÷ 50 = 0.8.
- S = 12 × 0.24 = **2.88 VA**.
- P = 2.88 × 0.6 = **1.728 W**. Check: I² × R = 0.0576 × 30 = 1.728 W. ✓
- Q = 2.88 × 0.8 = **2.304 VAR**. Check: I² × X = 0.0576 × 40 = 2.304 VAR. ✓
- Triangle check: √(1.728² + 2.304²) = √(2.986 + 5.308) = √8.294 ≈ 2.88 VA. ✓

**A workshop motor (on paper):** it draws 10 A at 120 V with PF 0.8.
- S = 120 × 10 = **1,200 VA**; P = 1,200 × 0.8 = **960 W**; Q = √(1,200² − 960²) = √(1,440,000 − 921,600)
  = √518,400 = **720 VAR**.
- If correction raised PF to 1.0, the same 960 W would need only 960 ÷ 120 = **8 A** instead of 10 A.

## Practice
1. A load draws 2 A at 120 V with PF 0.5. Find the apparent power and the real power.
2. What's the power factor of an electric heater (pure resistance)?
3. A load uses P = 600 W and Q = 800 VAR. Find S and the power factor.
4. A UPS is rated 1,000 VA / 600 W. You plug in equipment using 700 W at PF 0.95. Is the UPS within its ratings?
5. Which part is added to correct the lagging power factor of a motor?
6. Two loads use the same real power. One has PF 1.0, the other PF 0.7. Which draws more current?

*Answers:* 1) S = 120 × 2 = **240 VA**; P = 240 × 0.5 = **120 W**. · 2) **1.0** (current is in phase). ·
3) S = √(600² + 800²) = √1,000,000 = **1,000 VA**; PF = 600 ÷ 1,000 = **0.6**. · 4) **No.** The VA is
700 ÷ 0.95 ≈ 737 VA (under 1,000 VA), but 700 W is **over the 600 W** rating. · 5) A **capacitor**. ·
6) The **PF 0.7** load (it needs about 1.43 times the current: 1 ÷ 0.7).

## Apply it
**Simulator only:** the free Falstad circuit simulator (falstad.com/circuit).

1. Build an AC source at **60 Hz** with a peak voltage of **17 V** (that's about 12 V RMS: 12 × 1.414 ≈ 17)
   in series with a **30 Ω resistor** and a **106 mH (0.106 H) inductor**. This is the example circuit.
2. Right-click the source, choose **View in Scope**, and note the peak current. Predict: 0.24 A RMS × 1.414 ≈
   **0.34 A peak**, lagging the voltage by about 53°.
3. **Correct the power factor:** add a **42 µF capacitor** directly across the source (in parallel with the
   resistor-and-coil branch). Why 42 µF? It must supply Q = 2.304 VAR at 12 V, so X_C = V² ÷ Q = 144 ÷ 2.304
   = 62.5 Ω, and C = 1 ÷ (2π × 60 × 62.5) ≈ 42.4 µF.
4. Predict the new source current: the real part stays 0.24 × 0.6 = 0.144 A RMS and the reactive part
   cancels, so about **0.144 A RMS ≈ 0.20 A peak**, now in step with the voltage.
5. Check the scope: the source current should drop by about 40% while the resistor (the part doing the real
   work) carries exactly the same current as before.
6. Try a 20 µF and an 80 µF capacitor. Which under-corrects and which over-corrects (making the PF leading)?

## Bridges
UPS and power distribution sizing in VA and watts is everyday work in data centers and server rooms
(it.hardware, sec.security_architecture for resilience), and motors (elec.motors_controls) are where poor
power factor comes from in buildings. The history of AC (hist.electrification) explains why the grid
carries all this reactive power in the first place.

## Summary
- Real power P (W) does work; reactive power Q (VAR) sloshes back and forth; apparent power S (VA) = V × I is what the wiring carries.
- S² = P² + Q²; power factor PF = P ÷ S = cos θ.
- Inductive loads (motors) give a lagging PF; capacitors correct it.
- Low PF means more current for the same work: bigger wires, more losses.
- Size a UPS against both its VA and its watt rating.
