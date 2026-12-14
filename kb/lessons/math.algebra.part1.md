---
id: lesson.math_algebra.part1
topic: math.algebra
part: 1
title: "Solving for the unknown: rearranging formulas like Ohm's law"
est_minutes: 35
---

## Learn
Algebra is a way of finding a missing number when you know how it relates to the numbers you have.
You aced the algebra question in your skill check, so this part moves quickly and focuses on the skill
you'll use most in electrical work and IT: **rearranging a formula to solve for whichever letter you need.**

### The one rule: keep the scale balanced
An equation is a balance scale. Whatever you do to one side, you must do to the other, or it tips.
To get a letter alone, **undo** what is being done to it, using the opposite operation:

| If the letter is... | Undo it by... |
| --- | --- |
| plus a number | subtracting that number from both sides |
| minus a number | adding it to both sides |
| multiplied by something | dividing both sides by it |
| divided by something | multiplying both sides by it |
| squared | taking the square root of both sides |

Undo things in the **reverse** order they were done, like peeling layers: the last thing applied comes off first.

**Analogy (IT support):** troubleshooting a change someone made means rolling it back in reverse order:
the last config change is the first one you revert. Solving an equation is the same rollback.

### Worked steps on a plain equation
`3x + 7 = 25`. The x was multiplied by 3, *then* 7 was added. Roll back in reverse:
1. Subtract 7 from both sides: `3x = 18`
2. Divide both sides by 3: `x = 6`
3. **Check** by plugging back in: 3 × 6 + 7 = 25. Correct.

### Formulas are equations with letters for every number
Ohm's law says **V = I × R**: voltage (volts) equals current (amps) times resistance (ohms).
- Need current? Divide both sides by R: **I = V / R**
- Need resistance? Divide both sides by I: **R = V / I**

Power works the same way: **P = V × I** (watts = volts × amps), so **I = P / V** and **V = P / I**.

You can also **substitute** one formula into another. Put V = I × R into P = V × I and you get
**P = I² × R**. Solving that for I needs a square root: divide by R, then take the root:
**I = √(P / R)**.

### Units are a built-in check
Carry the units through. Volts divided by ohms gives amps; watts divided by volts gives amps.
If your units come out as "volt-ohms" when you wanted amps, you rearranged wrong.

## Example: sizing a 12 V LED strip
You have a 12 V LED strip rated at 36 W and want to know the current, and what resistance the strip
"looks like" to the supply.
1. Current: P = V × I, so I = P / V = 36 W / 12 V = **3 A**.
2. Effective resistance: V = I × R, so R = V / I = 12 V / 3 A = **4 Ω**.
3. Cross-check with the substituted formula: P = I² × R = 3² × 4 = 9 × 4 = **36 W**. Matches.

Two different routes giving the same answer is the habit that catches mistakes.

## Practice
1. Solve `5x - 4 = 21`.
2. Rearrange V = I × R to solve for R.
3. A 9 V battery drives a 450 Ω resistor. What current flows, in milliamps?
4. A 60 W load runs on a 12 V supply. What current does it draw?
5. A heater element is 2 Ω and dissipates 18 W. Using I = √(P / R), what current flows?
6. Kitchen: the formula F = (9/5) × C + 32 converts Celsius to Fahrenheit. Rearrange it for C, then
   convert 350 °F to Celsius (nearest degree).

*Answers:* x = 5 · R = V / I · 9 / 450 = 0.02 A = 20 mA · 60 / 12 = 5 A · √(18 / 2) = √9 = 3 A · C = (5/9) × (F − 32); (5/9) × 318 ≈ 177 °C.

## Apply it
Pick three devices at home with a label or power brick showing volts and watts or amps (a laptop
charger, a router's power adapter, a phone charger). For each, write the printed numbers, then use
P = V × I to calculate the missing one. Compare your result with any value printed elsewhere on the
label. Keep the list: it's a small power budget for your desk.

## Bridges
This is the algebra behind **elec.ohms_law** and the PoE power budgets in **bridge.poe_power**, where
watts, volts and amps decide whether a switch can power your access points. Part 2 applies the same
rearranging to money (**fin.time_value_money**) and to the powers of two in **net.subnetting**.

## Summary
- An equation is a balance: do the same thing to both sides.
- Undo operations in reverse order (subtract/add first, then divide/multiply, then roots last).
- Ohm's law V = I × R rearranges to I = V / R and R = V / I; power P = V × I gives I = P / V.
- Substituting formulas gives P = I² × R and I = √(P / R).
- Check every answer by plugging it back in or by a second route.
