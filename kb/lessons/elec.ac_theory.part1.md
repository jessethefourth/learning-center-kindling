---
id: lesson.elec_ac_theory.part1
topic: elec.ac_theory
part: 1
title: "The sine wave: frequency, peak, RMS and phase"
est_minutes: 35
sources:
  - https://www.worldstandards.eu/electricity/plug-voltage-by-country/
  - https://www.falstad.com/circuit/directions.html
---

## Learn
A battery gives **direct current (DC)**: the voltage pushes one way, steadily. The grid supplies
**alternating current (AC)**: the voltage rises, falls, reverses, and repeats, many times a second.

### Where the sine wave comes from
A generator spins a coil past magnets. As it turns through one full circle (360 degrees), the voltage
traces a smooth wave called a **sine wave**: zero at 0°, a positive peak at 90°, back to zero at 180°,
a negative peak at 270°, and zero again at 360°. Then the next turn starts.

You don't need much trigonometry. **sin(angle)** is just "how high is a point on a circle of radius 1,
at that angle": sin 0° = 0, sin 30° = 0.5, sin 90° = 1, sin 180° = 0, sin 270° = −1. The voltage at
any instant is:

v = V_peak × sin(angle)

### Frequency and period
- **Frequency (f)** is cycles per second, in **hertz (Hz)**: the same unit as your CPU clock speed,
  just billions of times slower.
- **Period (T)** is the time for one cycle: **T = 1 ÷ f**.
- The US grid runs at **60 Hz** (T ≈ 16.7 ms). Spain and most of Europe run at **50 Hz** (T = 20 ms).

### Three ways to state "how big"
| Measure | Meaning | Relation |
| --- | --- | --- |
| **Peak** (V_p) | Top of the wave, from zero | |
| **Peak-to-peak** (V_pp) | Top to bottom | V_pp = 2 × V_p |
| **RMS** (root mean square) | The DC voltage that would heat a resistor the same amount | V_rms = V_p × 0.707 (that's V_p ÷ √2); V_p = V_rms × 1.414 |

When anyone states an AC voltage without saying which (outlet voltage, a meter on AC volts), they mean
**RMS**. So the US "120 V" outlet actually swings to about **170 V peak** each way, and Spain's 230 V
reaches about **325 V peak**. (A plain multimeter shows a correct RMS for clean sine waves; a
"true-RMS" meter stays accurate for distorted waves too.)

**Banking analogy:** RMS is like an *effective annual rate*. Loans that compound in different ways
are hard to compare until you convert each to one effective rate. RMS converts a wave that is always
changing into one number you can compare straight to DC and plug into P = V × I.

### Phase
Two waves with the same frequency can be shifted in time. The shift is measured in degrees of one
cycle and called the **phase** difference. If wave A reaches its peak before wave B, A **leads** and
B **lags**. At 60 Hz, a 90° shift (a quarter cycle) is 16.7 ÷ 4 ≈ 4.2 ms. In the next parts you'll see
that coils and capacitors make current lead or lag voltage, and that drives everything about AC power.

## Example: US and Spanish outlets on paper
(This is arithmetic only. Outlet wiring is work for a licensed electrician.)

**US: 120 V RMS, 60 Hz**
- Peak: 120 × 1.414 ≈ **169.7 V**. Peak-to-peak ≈ **339 V**.
- Period: 1 ÷ 60 ≈ **0.0167 s = 16.7 ms**.
- At 30° into the cycle: v = 169.7 × 0.5 ≈ **84.9 V**.
- Check backwards: 169.7 × 0.707 ≈ 120 V. ✓

**Spain: 230 V RMS, 50 Hz**
- Peak: 230 × 1.414 ≈ **325 V**. Period: 1 ÷ 50 = **20 ms**.
- Travel tip from the same maths: a phone or laptop charger labelled "100–240 V, 50/60 Hz" handles both
  grids and needs only a plug adapter. A device labelled for 120 V only does not belong in a Spanish socket.

## Practice
1. What's the period of a 60 Hz wave? Of a 1 kHz wave?
2. A small transformer outputs 24 V RMS. What's the peak voltage?
3. An oscilloscope shows a sine wave 10 V peak. What are its RMS and peak-to-peak values?
4. For a 10 V peak wave, what is the instantaneous voltage at 90°, 180° and 270°?
5. Wave B reaches its peak a quarter cycle after wave A. What's the phase difference, and which one leads?

*Answers:* 1) 1 ÷ 60 ≈ **16.7 ms**; 1 ÷ 1,000 = **1 ms**. · 2) 24 × 1.414 ≈ **33.9 V**. ·
3) 10 × 0.707 ≈ **7.07 V RMS**; **20 V** peak-to-peak. · 4) **+10 V**, **0 V**, **−10 V**. ·
5) **90°**; **A leads** (B lags).

## Apply it
**Simulator only** (free, in the browser): the Falstad circuit simulator at falstad.com/circuit.

1. Clear the sample circuit, then right-click an empty area to add a voltage source, then right-click it, choose **Edit**, and set it to AC with frequency **60 Hz** and a peak
   (maximum) voltage of **10 V**.
2. Add a **1 kΩ resistor** across the source with wires to close the loop.
3. Right-click the resistor and choose **View in Scope**. Count how many cycles fit on the screen and
   read the time scale: does one cycle take about 16.7 ms?
4. Predict: peak current = 10 ÷ 1,000 = **10 mA**; RMS current ≈ **7.07 mA**. Hover over the resistor
   and watch the values swing between about +10 mA and −10 mA.
5. Change the frequency to 50 Hz and confirm the period is now 20 ms. Note that the resistor's peak
   current doesn't change: a resistor doesn't care about frequency. (Part 2 shows parts that do.)
6. Bonus with real hardware: set your multimeter to AC volts and touch it to a 9 V battery. It reads near
   zero (some meters show a small stray number), because DC has no alternating part. Now you know why the meter has separate modes.

## Bridges
The war of the currents (hist.electrification) is the story of why the grid chose AC: transformers can
step AC voltage up for long-distance lines and back down for homes. The sine itself is trigonometry
(math.trigonometry), and the 50 Hz / 230 V numbers matter on any trip to Spain (es.travel_spain).

## Summary
- AC follows a sine wave: v = V_peak × sin(angle), one cycle per 360°.
- Frequency (Hz) is cycles per second; period T = 1 ÷ f. US 60 Hz, Spain 50 Hz.
- RMS = peak × 0.707; peak = RMS × 1.414; quoted AC voltages are RMS.
- Phase is the time shift between two waves, in degrees; the earlier one leads.
