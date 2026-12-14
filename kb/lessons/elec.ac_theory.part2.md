---
id: lesson.elec_ac_theory.part2
topic: elec.ac_theory
part: 2
title: "Reactance and impedance: coils and capacitors in AC"
est_minutes: 40
sources:
  - https://www.falstad.com/circuit/directions.html
---

## Learn
A resistor opposes current the same way at any frequency, and its current rises and falls exactly in
step with the voltage (**in phase**). Two other parts behave differently with AC.

### Inductors (coils) resist *change* in current
An **inductor** is a coil of wire: motor windings, transformer windings, the coils in a fluorescent
ballast. When current through it changes, its magnetic field pushes back against the change. The
faster the current changes (the higher the frequency), the harder it pushes back.

- Its opposition is **inductive reactance**, in ohms: **X_L = 2π × f × L** (L in henries, H).
- X_L **rises** with frequency. At DC (0 Hz) an ideal coil is just a wire.
- In a pure inductor, **current lags voltage by 90°**.

**Kitchen analogy:** a heavy cast-iron pan. It's slow to heat up and slow to cool down: it resists
*changes* in temperature. Ask it to swing hot-cold-hot quickly and it barely follows.

### Capacitors resist *change* in voltage
A **capacitor** is two plates separated by an insulator. It stores charge, a bit like a tiny
rechargeable battery. You've met them on motherboards and in power supplies, smoothing out ripple
(and bulging when they fail).

- Its opposition is **capacitive reactance**: **X_C = 1 ÷ (2π × f × C)** (C in farads, F; real parts
  are usually microfarads, µF = 0.000001 F).
- X_C **falls** with frequency. At DC a capacitor **blocks** current completely once it's charged.
- In a pure capacitor, **current leads voltage by 90°**.

Memory aid: **ELI the ICE man**. In an inductor (L), voltage (E) comes before current (I): ELI.
In a capacitor (C), current comes before voltage: ICE.

### Impedance: total opposition
**Impedance (Z)**, in ohms, is the total opposition of resistance and reactance together. You can't just
add R and X, because their voltages peak at different times (90° apart). They combine like the sides
of a right triangle:

- Series R and X: **Z = √(R² + X²)**
- Phase angle between voltage and current: **θ = arctan(X ÷ R)** (arctan is the "inverse tangent"
  button on a calculator).
- Ohm's law still works with Z: **I = V ÷ Z**.
- If a circuit has both a coil and a capacitor in series, they partly cancel: net X = X_L − X_C. When
  X_L = X_C the circuit is at **resonance** and only R is left. That's how radio tuners pick one station.

| Part | Opposition | With higher frequency | Current vs voltage |
| --- | --- | --- | --- |
| Resistor | R | unchanged | in phase |
| Inductor | X_L = 2πfL | rises | lags 90° |
| Capacitor | X_C = 1 ÷ (2πfC) | falls | leads 90° |

## Example: a resistor and a coil in series
A 12 V RMS, 60 Hz source feeds R = 30 Ω in series with a coil whose X_L = 40 Ω at 60 Hz.
(That coil is about 106 mH: L = 40 ÷ (2π × 60) = 40 ÷ 377 ≈ 0.106 H.)

- Z = √(30² + 40²) = √(900 + 1,600) = √2,500 = **50 Ω**.
- I = 12 ÷ 50 = **0.24 A**.
- V_R = 0.24 × 30 = **7.2 V**; V_L = 0.24 × 40 = **9.6 V**.
- Surprise: 7.2 + 9.6 = 16.8 V, more than the 12 V source! The drops peak at different times, so they
  add like triangle sides: √(7.2² + 9.6²) = √(51.84 + 92.16) = √144 = **12 V**. ✓
- θ = arctan(40 ÷ 30) ≈ **53.1°**: current lags voltage by about 53°.

And one capacitor: a 10 µF capacitor at 60 Hz has X_C = 1 ÷ (2π × 60 × 0.00001) = 1 ÷ 0.00377 ≈
**265 Ω**. Double the frequency to 120 Hz and X_C halves to about **133 Ω**.

## Practice
1. What's the inductive reactance of a 0.5 H coil at 60 Hz?
2. You double the frequency. What happens to X_L? To X_C?
3. R = 6 Ω and X_L = 8 Ω are in series on 20 V AC. Find Z and the current.
4. What does a capacitor do to steady DC once it has charged, and why (in terms of X_C)?
5. In a capacitor, does current lead or lag voltage, and by how much?
6. A series circuit has R = 10 Ω, X_L = 50 Ω and X_C = 50 Ω. What's its impedance?

*Answers:* 1) 2π × 60 × 0.5 ≈ 377 × 0.5 ≈ **188.5 Ω**. · 2) X_L **doubles**; X_C **halves**. ·
3) Z = √(36 + 64) = √100 = **10 Ω**; I = 20 ÷ 10 = **2 A**. · 4) It **blocks** it: at 0 Hz, X_C =
1 ÷ 0 is effectively infinite. · 5) **Leads by 90°** (ICE). · 6) Net X = 50 − 50 = 0, so Z = **10 Ω**
(resonance).

## Apply it
**Simulator only:** the free Falstad circuit simulator (falstad.com/circuit).

1. Build an AC voltage source (right-click an empty area to add it, then right-click it, **Edit**: AC,
   peak voltage **10 V**, **60 Hz**) in series with a **100 Ω resistor** and a **0.1 H (100 mH) inductor**.
2. Right-click the resistor and choose **View in Scope** (its voltage is in step with the circuit current),
   then do the same for the source. Compare where the two waves peak.
3. **Predict at 60 Hz:** X_L = 2π × 60 × 0.1 ≈ 37.7 Ω, Z = √(100² + 37.7²) ≈ 106.9 Ω, peak current ≈
   10 ÷ 106.9 ≈ 93.6 mA, lag ≈ arctan(0.377) ≈ 20.7°.
4. Change the frequency to **159 Hz**. Now X_L ≈ 2π × 159 × 0.1 ≈ 99.9 Ω, about equal to R:
   Z ≈ 141 Ω, peak current ≈ 70.7 mA and the lag is about **45°**.
5. Change it to **1,000 Hz**. X_L ≈ 628 Ω, Z ≈ 636 Ω, peak current ≈ 15.7 mA, lag ≈ 81°. Watch the
   current wave shrink and slide further behind the voltage at each step.
6. Swap the inductor for a **10 µF capacitor** and repeat at 60 Hz and 1,000 Hz. This time the current
   should *grow* with frequency and *lead* the voltage.

## Bridges
Motors and transformers (elec.motors_controls) are big inductors, so everything about lagging current
starts here. In IT hardware (it.hardware), the capacitors that smooth a power supply's output and the
filters on network cables use the same reactance maths, and the phase-angle triangle is straight
trigonometry (math.trigonometry).

## Summary
- Inductors: X_L = 2πfL, rises with frequency, current lags voltage 90°.
- Capacitors: X_C = 1 ÷ (2πfC), falls with frequency, blocks DC, current leads voltage 90° (ELI the ICE man).
- Impedance Z = √(R² + X²); I = V ÷ Z; phase angle θ = arctan(X ÷ R).
- Voltage drops in AC add like triangle sides, not plain numbers.
- When X_L = X_C (resonance), they cancel and only R remains.
