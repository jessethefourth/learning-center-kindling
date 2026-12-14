---
id: lesson.math_electromagnetism.part2
topic: math.electromagnetism
part: 2
title: "Induction: generators, transformers and induction cooktops"
est_minutes: 40
sources:
  - https://phet.colorado.edu/en/simulations/faradays-electromagnetic-lab
---

## Learn
Part 1 showed that current makes a magnetic field. This part runs it the other way: **a changing
magnetic field makes a voltage.** That's **electromagnetic induction**, and the word that matters is
*changing*. A magnet sitting still inside a coil does nothing; move it, or vary the current in a nearby
coil, and a voltage appears.

### Faraday's law and Lenz's law
**Magnetic flux** (Φ, measured in webers, Wb) is how much field passes through a coil: field strength
times the area it threads.
- **Faraday's law:** the induced voltage = number of turns × how fast the flux changes.
  In symbols, V = N × ΔΦ ÷ Δt. More turns, a stronger magnet or faster motion gives more voltage.
- **Lenz's law:** the induced current always flows in the direction that **opposes the change** that
  caused it. Push a magnet into a coil and the coil pushes back. Nature resists change, which is why
  induction never gives energy for free.

### Generators
A **generator** is a motor run backwards: spin a coil in a magnetic field (or a magnet inside coils) and
the changing flux induces a voltage. Because each side of the coil moves up then down through the
field, the voltage naturally alternates. That's **AC (alternating current)**. Power stations, wind
turbines and a car's alternator all work this way. In North America the grid completes 60 cycles a
second (60 Hz).

A spinning motor also acts as a generator. It produces a **back EMF** (EMF, electromotive force, is
another name for an induced voltage) that opposes the supply. At full speed the back EMF is large and
the current is modest; at start-up, or if the motor stalls, there's no back EMF, so the current is much
higher. That's why motors draw a big **inrush current** when they start, and why a jammed motor
overheats.

### Transformers
A **transformer** is two coils wound on one iron core. AC in the first coil (the *primary*) makes a
changing flux in the core, which induces a voltage in the second coil (the *secondary*).
- **Voltage follows the turns ratio:** Vs ÷ Vp = Ns ÷ Np.
- **Power in ≈ power out** (good transformers are very efficient), so if the voltage goes down, the
  current goes up by the same factor, and vice versa.
- **Transformers need AC.** Steady DC makes a steady flux, and an unchanging flux induces nothing.

The grid uses step-up transformers to send power at high voltage (less current, so less energy lost
heating the lines) and step-down transformers near homes. Doorbells, thermostats and many power
adapters use small step-down transformers to get a safe low voltage.

### Induction cooktops, eddy currents and inductive kick
- An **induction cooktop** has a coil under the glass driven with fast-changing AC. The changing field
  induces swirling **eddy currents** in the pan's base, and the pan's own resistance turns them into
  heat. The pan heats; the glass only gets warm from the pan. The base must be magnetic (ferromagnetic)
  iron or steel: if a fridge magnet sticks firmly to the base, it will generally work. Aluminium,
  copper and glass pans won't, unless they have a magnetic plate in the base.
- **Inductive kick:** switch off a coil (a relay, a motor, a solenoid valve) suddenly and its collapsing
  field induces a large voltage spike that resists the change (Lenz again). Electronics protect against
  it with a **flyback diode** across relay coils, and contacts that switch big motors are designed to
  handle the resulting arcs.

**Analogy (kitchen):** a transformer is like a pair of meshed gears. The big gear turning slowly with
lots of force drives a small gear turning fast with less force: you trade speed for force, and the
work going through stays about the same. Volts and amps trade the same way, with the turns ratio as
the gear ratio.

## Example: a step-down transformer
A transformer has 240 turns on the primary and 24 on the secondary. The primary is fed 120 V AC.
1. Turns ratio Ns ÷ Np = 24 ÷ 240 = 1/10.
2. Vs = 120 × 1/10 = **12 V**.
3. The secondary supplies 1 A to a load: power out = 12 × 1 = 12 W.
4. Power in ≈ 12 W, so the primary current ≈ 12 ÷ 120 = **0.1 A**. Ten times less voltage on the
   secondary means ten times more current there.

Faraday check: a 100-turn coil whose flux changes by 0.02 Wb in 0.1 s produces
V = 100 × 0.02 ÷ 0.1 = 100 × 0.2 = **20 V**.

## Practice
1. A magnet rests motionless inside a coil connected to a meter. What does the meter read, and why?
2. A transformer has 100 primary turns and 500 secondary turns, with 12 V AC in. What's the output
   voltage? Is it step-up or step-down?
3. You need 24 V from a 120 V supply, and the primary has 1,000 turns. How many secondary turns?
4. Why won't a transformer work on a car battery's steady 12 V DC?
5. Your aluminium pan does nothing on an induction hob, but your cast-iron skillet heats fast. Why?
6. Why does a motor draw much more current at the instant it starts than when running at full speed?

*Answers:* zero: induction needs a *changing* flux · 12 × 500 ÷ 100 = 60 V, step-up · 1,000 × 24 ÷ 120 = 200 turns · steady DC makes a constant flux, and a constant flux induces no voltage · the cooktop's changing field induces eddy currents that heat ferromagnetic pans well; aluminium isn't magnetic and has low resistance, so it barely heats · there's no back EMF yet to oppose the supply; it builds as the motor speeds up.

## Apply it
1. Take a fridge magnet round your kitchen and test the base of every pan. Sort them into
   "induction-ready" and "not": you've just tested for ferromagnetism.
2. Open PhET's free *Faraday's Electromagnetic Lab* simulation (phet.colorado.edu) in a browser. Move
   the bar magnet through the pickup coil quickly, then slowly, then hold it still, and watch the light
   bulb. Add turns to the coil and repeat. Then find the transformer and generator setups and predict
   what will happen before you change each setting. Note any prediction that surprised you.

## Bridges
Induction cooking (cul.heat_transfer) is this physics in the kitchen: see the "How induction cooktops
work" bridge. Transformers, motors and back EMF lead into elec.ac_theory and elec.motors_controls on
the electrician path, and the inrush and inductive-kick ideas explain why industrial control systems
(sec.ot_ics) use contactors, motor starters and surge protection.

## Summary
- A changing magnetic flux induces a voltage: V = N × ΔΦ ÷ Δt (Faraday); the induced current opposes the change (Lenz).
- Generators spin coils in fields to make AC; a running motor makes back EMF, so starting current is high.
- Transformers need AC; voltage follows the turns ratio and current changes the opposite way, with power roughly constant.
- Induction cooktops induce eddy currents in a magnetic pan base; collapsing coil fields cause voltage spikes that flyback diodes absorb.
