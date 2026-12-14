---
id: lesson.math_electromagnetism.part1
topic: math.electromagnetism
part: 1
title: "Magnetic fields, electromagnets and motors"
est_minutes: 35
---

## Learn
Electricity and magnetism are two sides of one force. The key fact of this part: **a current flowing
through a wire creates a magnetic field around it.** Motors, relays, contactors, solenoid valves,
speakers and hard-drive heads all depend on it.

### Magnetic fields
A **magnetic field** is the region around a magnet where other magnets and iron feel a force. We draw
it as **field lines** that leave the north pole and loop round into the south pole; where the lines
are closer together, the field is stronger. Like poles repel and unlike poles attract. A compass
needle is a small magnet that lines up with the field it's sitting in. Field strength is measured in
**teslas (T)**.

### Current makes a field
- A straight wire carrying current has circular field lines wrapped around it. **Right-hand grip
  rule:** point your right thumb along the current (conventional current, + to −) and your curled
  fingers show the field's direction.
- Wind the wire into a **coil** (a *solenoid*) and the loops' fields add up into one strong field
  through the middle, just like a bar magnet with a north and a south end.
- Put an **iron core** inside the coil and the field becomes much stronger, because the iron itself
  becomes magnetized. That's an **electromagnet**.

An electromagnet gets stronger with **more current**, **more turns** of wire, or a **better iron core**,
and unlike a permanent magnet it switches off when the current stops. A **relay** (or its big
industrial cousin, the **contactor**) uses a small coil current to pull a switch closed, so a
low-power control circuit can switch a high-power load.

### A field pushes on a current: the motor effect
A wire carrying current inside a magnetic field feels a force. For a wire at right angles to the
field:

**F = B × I × L** (force in newtons = field in teslas × current in amps × length of wire in the field in metres)

The force is at right angles to both the field and the current. Bend the wire into a loop on an axle
and the two sides are pushed in opposite directions, so the loop **turns**. That's a motor. In a
simple DC motor, a **commutator** (a split ring with brushes) flips the current in the loop every half
turn so it keeps spinning the same way. More current, a stronger field or more turns gives more
**torque** (turning force).

**Analogy (security):** an electromagnet is like an access badge that's only valid while the system
is powered: revoke power and access drops instantly. A permanent magnet is a physical key that works
until someone takes it away. Maglocks on doors use exactly this, which is why fire codes care about
whether a door fails locked or unlocked when power is lost.

## Example: force on a motor wire
A motor's loop has a side 0.1 m long sitting in a 0.5 T field and carrying 2 A.
1. F = B × I × L = 0.5 × 2 × 0.1.
2. 0.5 × 2 = 1; 1 × 0.1 = **0.1 N** on that side of the loop.
3. Double the current to 4 A and the force doubles to 0.2 N. Wind 50 turns instead of one and each turn
   adds its own push: 50 × 0.1 = 5 N. That's why motors use coils of many turns and why a motor working
   harder draws more current.

## Practice
1. Name three ways to make an electromagnet stronger.
2. You hold a wire with current flowing straight up, away from the floor. Using the right-hand grip
   rule, do the field lines circle clockwise or anticlockwise when you look down from above?
3. A wire 0.2 m long in a 0.3 T field carries 5 A at right angles to the field. What force does it feel?
4. What job does the commutator do in a simple DC motor?
5. Why can a small switch on a control panel turn on a large motor through a contactor?

*Answers:* more current, more turns, an iron core · anticlockwise (thumb up, fingers curl anticlockwise seen from above) · F = 0.3 × 5 × 0.2 = 0.3 N · it reverses the current every half turn so the loop keeps turning the same way · the switch only powers the contactor's coil; the coil's magnetic field pulls the heavy contacts closed, so the high current never passes through the small switch.

## Apply it
Build a nail electromagnet: wrap 30 turns of thin insulated wire around a large iron or steel nail,
strip the ends and hold them on the terminals of a single AA battery (a battery holder makes it easier).
Count how many paperclips it lifts. Then wrap a second layer to get 60 turns and count again.
Disconnect after a few seconds each time: the wire is nearly a short circuit, so it warms up and drains
the battery quickly. Finally, lay a straight piece of the wire over a compass, connect it briefly, and
watch the needle swing. That's the experiment that first showed current makes a magnetic field.

## Bridges
This is the physics under elec.motors_controls (motors, relays and contactors) and the coils you meet
in elec.ac_theory. In OT security (sec.ot_ics), the relays and motor starters a PLC switches are
electromagnets; an attacker who controls the PLC moves real machinery.

## Summary
- Current through a wire makes a circular magnetic field; the right-hand grip rule gives its direction.
- A coil concentrates the field, and an iron core makes it far stronger: an electromagnet you can switch.
- More current, more turns and a better core make a stronger electromagnet; relays and contactors use one to switch big loads.
- A current in a magnetic field feels a force (F = B × I × L); a loop on an axle plus a commutator makes a DC motor.
