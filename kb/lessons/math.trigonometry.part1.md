---
id: lesson.math_trigonometry.part1
topic: math.trigonometry
part: 1
title: "Right triangles: Pythagoras, sine, cosine and tangent"
est_minutes: 35
---

## Learn
Trigonometry ("triangle measuring") lets you find a missing side or angle of a triangle from the parts
you can measure. Technicians use it for cable runs, ladder and ramp angles, conduit bends and, in part 2,
AC power. Everything here uses **right triangles**: triangles with one 90° corner.

### Name the sides from the angle you care about
Pick one of the two non-square angles and call it θ ("theta"). Then:
- **Hypotenuse:** the longest side, opposite the 90° corner.
- **Opposite:** the side across from θ.
- **Adjacent:** the side touching θ that isn't the hypotenuse.

### Pythagoras: sides only
For any right triangle, **a² + b² = c²**, where c is the hypotenuse. A 3-4-5 triangle works:
9 + 16 = 25. Rearranged (algebra part 1): c = √(a² + b²), and a = √(c² − b²).

### SOH CAH TOA: sides and angles
| Ratio | Formula | Memory hook |
| --- | --- | --- |
| sine | sin θ = opposite / hypotenuse | **SOH** |
| cosine | cos θ = adjacent / hypotenuse | **CAH** |
| tangent | tan θ = opposite / adjacent | **TOA** |

These are just fixed ratios: every right triangle with a 30° angle has opposite / hypotenuse = 0.5,
however big it is.

- **Know the angle, want a side:** multiply or divide. Opposite = hypotenuse × sin θ.
- **Know two sides, want the angle:** use the **inverse** function on a calculator: θ = sin⁻¹(opp / hyp),
  cos⁻¹, or tan⁻¹ (also written asin, acos, atan).

Set your calculator to **degrees** (DEG), not radians. Python's `math` module works in radians, so wrap
it: `math.degrees(math.atan(3/12))`.

**Analogy (kitchen):** a recipe ratio stays the same whether you make one loaf or ten. Sine, cosine and
tangent are ratios like that: scale the triangle up or down and the angle's ratio doesn't change.

### Conduit offsets: trig in the trade
An electrician bends conduit to step around an obstacle using two equal bends (an *offset*). The pipe
between the bends is the hypotenuse, and the depth of the offset is the side opposite the bend angle.
So the distance between bend marks = depth / sin θ. Trade tables call 1 / sin θ the **multiplier**:

| Bend angle | 1 / sin θ (multiplier) |
| --- | --- |
| 22.5° | ≈ 2.6 |
| 30° | 2.0 |
| 45° | ≈ 1.414 |
| 60° | ≈ 1.155 |

Because the pipe travels on a slant, it also "uses up" some length along the run. That loss, called
**shrink**, is hypotenuse − adjacent = depth / sin θ − depth / tan θ. At 30° it works out to about
0.27 per unit of depth, which trades round to roughly a quarter inch per inch of offset.

## Example: a 10-inch offset with 30° bends
Conduit must step up 10 inches to clear a beam.
1. Distance between bends: 10 / sin 30° = 10 / 0.5 = **20 inches** (multiplier 2 × 10).
2. Horizontal distance covered: adjacent = 10 / tan 30° = 10 / 0.577 ≈ **17.32 inches**.
3. Shrink: 20 − 17.32 ≈ **2.68 inches**, so the bends start about 2.7 inches earlier than you'd guess.
4. Check with Pythagoras: √(10² + 17.32²) = √(100 + 300) = √400 = 20. Matches step 1.

## Practice
1. A ceiling AP is 3 m above desk height, and a laptop is 4 m away horizontally. How far is the
   straight-line path from AP to laptop?
2. A 20 ft ladder's foot is 5 ft from the wall. What angle does it make with the floor (nearest degree)?
3. A ramp rises 3 inches over 12 inches of run. What is its angle (nearest degree)?
4. Using the multiplier table, what's the distance between bends for a 6-inch offset with 45° bends
   (one decimal)?
5. A 6 m cable runs up at 30° from horizontal. How much height does it gain?

*Answers:* √(9 + 16) = 5 m · cos⁻¹(5/20) ≈ 76° · tan⁻¹(3/12) ≈ 14° · 6 × 1.414 ≈ 8.5 inches · 6 × sin 30° = 3 m.

## Apply it
Find a ramp, a staircase or a sloped driveway at home. Measure the rise and the run with a tape
measure (for stairs, one step's height and depth), then calculate the angle with tan⁻¹(rise / run)
on your phone calculator in degree mode or with `python3 -c "import math; print(math.degrees(math.atan(RISE/RUN)))"`.
If your phone has a level or measure app, check its angle reading against yours.

## Bridges
Conduit bending is a core skill on the electrician path (**elec.residential_wiring**), and the same
right-triangle thinking estimates cable lengths and AP coverage for **net.wireless**. Part 2 turns these
triangles into the **power triangle** of **elec.ac_theory**.

## Summary
- Right triangles: hypotenuse (longest), opposite and adjacent (named from angle θ).
- Pythagoras: a² + b² = c² for sides only.
- SOH CAH TOA links sides and angles; inverse functions find the angle.
- Conduit offset: distance between bends = depth / sin θ (the multiplier); shrink = hypotenuse − adjacent.
- Keep the calculator in degrees.
