---
id: lesson.math_trigonometry.part2
topic: math.trigonometry
part: 2
title: "Sine waves, phase angles and the power triangle"
est_minutes: 40
---

## Learn
Alternating current (AC) rises and falls in a smooth wave, and that wave is literally the sine function
from part 1. Trig is how you describe it, compare two waves, and work out how much power a load really uses.

### From triangle to circle to wave
Picture a point going round a circle of radius 1. Its **height** at angle θ is sin θ, and its
**horizontal position** is cos θ. Plot the height as the point goes round and you draw a sine wave:
0 at 0°, peak (1) at 90°, back to 0 at 180°, lowest (−1) at 270°, and 0 again at 360°. One trip round
the circle = one **cycle** of the wave.

Angles past 90° work fine on a calculator: sin 150° = 0.5, sin 270° = −1.

### Degrees and radians
Engineers often measure angles in **radians**: one full turn = 360° = 2π radians (≈ 6.283).
Convert: radians = degrees × π / 180. So 90° = π/2 ≈ 1.571 rad. Python's `math.sin` expects radians.

### Frequency and time
North American power is 60 Hz: 60 cycles per second, so one cycle (360°) takes 1/60 s ≈ 16.67 ms,
and 90° of the wave takes a quarter of that, about 4.17 ms. A wave's voltage at time t is
v = V_peak × sin(360° × f × t).

**Peak vs RMS:** meters show the **RMS** value (the steady DC value that would heat a resistor the same
amount). For a sine wave, V_peak = √2 × V_RMS ≈ 1.414 × V_RMS. A 24 V AC thermostat transformer peaks at
about 34 V.

### Phase angle
Two waves of the same frequency can be shifted in time. The shift, measured in degrees, is the
**phase angle**. In a purely resistive load (a heater) current and voltage peak together: 0°. In an
inductive load (a motor, a transformer) current **lags** voltage; in a capacitive load it **leads**.
Three-phase power uses three waves spaced 120° apart.

### The power triangle
When current is out of phase, not all of it does useful work. Three powers form a right triangle:
- **Apparent power S** (VA, volt-amperes) = V_RMS × I_RMS: the hypotenuse, what the wiring and UPS must carry.
- **Real power P** (W, watts) = S × cos θ: the adjacent side, the work actually done.
- **Reactive power Q** (VAR) = S × sin θ: the opposite side, energy sloshing back and forth.

**Power factor** = P / S = cos θ. Pythagoras holds: S² = P² + Q².

The **impedance triangle** has the same shape: resistance R (adjacent), reactance X (opposite) and
impedance Z = √(R² + X²) (hypotenuse), with θ = tan⁻¹(X / R).

**Analogy (kitchen, a classic one):** a mug of beer. The whole mug is apparent power, the beer is real
power and the foam is reactive power. You paid to fill the whole mug, but only the beer quenches thirst.
Power factor is the fraction that's beer.

## Example: sizing a UPS for a server
A small server draws 400 W at a power factor of 0.8. UPSes are rated in both VA and W.
1. Apparent power: S = P / PF = 400 / 0.8 = **500 VA**.
2. Phase angle: θ = cos⁻¹(0.8) ≈ **36.87°**.
3. Reactive power: Q = S × sin θ = 500 × 0.6 = **300 VAR**.
4. Check with Pythagoras: √(400² + 300²) = √(160,000 + 90,000) = √250,000 = 500. Matches.

So the UPS must handle at least 500 VA *and* 400 W, with headroom on both.

## Practice
1. What is sin 90°? What is cos 90°?
2. Convert 180° to radians.
3. A 24 V RMS sine wave: what is its peak voltage (one decimal)?
4. A load draws 1,000 VA at a 36.87° phase angle. Find real power and reactive power.
5. A circuit has R = 30 Ω and X = 40 Ω. Find Z and the phase angle (nearest degree).
6. At 60 Hz, how many milliseconds does one full cycle take (two decimals)?

*Answers:* 1 and 0 · π (≈ 3.142) · 24 × 1.414 ≈ 33.9 V · P = 800 W, Q = 600 VAR · Z = 50 Ω, θ ≈ 53° · 16.67 ms.

## Apply it
Simulator only, no mains: open the free Falstad circuit simulator in a browser (search "Falstad circuit
simulator"), choose an example with an AC source, a resistor and an inductor, and turn on the scope to
show voltage and current together. Read the time gap between their peaks, convert it to degrees with
gap / period × 360, and compute cos θ. Then change the inductor value and watch the phase angle and
power factor move.

## Bridges
This is the math of **elec.ac_theory** (reactance, phase and power factor) and **elec.motors_controls**,
where inductive motors pull power factor down. For IT and data centers, the VA vs W split is why UPS
and PDU sizing in **net.network_hardware** needs both numbers.

## Summary
- A sine wave is the height of a point going round a circle; one cycle = 360° = 2π radians.
- At 60 Hz a cycle takes about 16.67 ms; V_peak = √2 × V_RMS.
- Phase angle = the shift between voltage and current; inductive loads lag, capacitive loads lead.
- Power triangle: P = S cos θ, Q = S sin θ, S² = P² + Q²; power factor = cos θ.
- Size UPSes and wiring for apparent power (VA), not just watts.
