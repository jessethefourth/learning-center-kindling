---
id: lesson.elec_motors_controls.part3
topic: elec.motors_controls
part: 3
title: "Control circuits and ladder diagrams"
est_minutes: 40
---

## Learn
Control circuits are drawn as **ladder diagrams**: two vertical **rails** (the control supply, often
labelled L1 and L2) with horizontal **rungs** between them. Each rung is one path for current, read
left to right. Conditions (contacts, buttons, switches) go on the left; the thing being energized
(a coil, a light) goes on the right, usually with the overload contact just before the right rail.

We'll draw ladders in text using the usual symbols:
- `-| |-` a normally open contact or button
- `-|/|-` a normally closed contact or button
- `-( )-` a coil or a load (`M` = motor contactor coil, `OL` = overload contact)

Every contact with a coil's name belongs to that coil: an `M` contact changes state when coil `M`
energizes, wherever it appears on the drawing.

### Series and parallel are AND and OR
- Contacts in **series**: current flows only if *all* are closed. That's **AND**.
- Contacts in **parallel**: current flows if *any* is closed. That's **OR**.
- An **NC** contact passes current when its device is *not* operated. That's **NOT**.

So a ladder rung is a Boolean expression you can read out loud.

### Two-wire control
A maintained switch (thermostat, float switch, toggle) simply closes and opens the coil circuit.
If power fails and comes back, the motor **restarts by itself** as soon as power returns. This is
called **low-voltage release**. Fine for a sump pump, dangerous for a meat slicer.

### Three-wire control and the seal-in contact
The standard start/stop station uses two *momentary* buttons, which spring back when released:

```
 L1                                                   L2
  |                                                    |
1 |--|/|------+---| |-------+---------( M )----|/|-----|
  |  STOP     |   START     |                   OL     |
  |           |             |                          |
  |           +---| |-------+                          |
  |               M (aux, seal-in)                     |
  |                                                    |
2 |--| |----------------------------( RUN LAMP )-------|
  |   M                                                |
```

- Rung 1: press **Start** and coil M energizes. Its auxiliary NO contact **M**, wired in parallel with
  Start, closes and keeps the rung complete after you let go. That is the **seal-in** (or holding)
  contact.
- Press **Stop** (NC, so pressing *opens* it): the rung breaks, M drops out, and the seal-in contact
  opens. The motor stays off until someone presses Start again.
- If power fails, M drops out and the seal-in opens, so the motor does **not** restart when power
  returns. This is **low-voltage protection**, and it's why three-wire control is used on machines
  people stand next to.
- Rung 2: a second M contact lights a "running" lamp.

As Boolean: **M = (START OR M) AND NOT STOP AND NOT OL_TRIPPED.**

### Why stop buttons are NC
If a stop wire breaks or a terminal works loose, an NC stop circuit opens, and the machine **stops**.
A NO stop button with a broken wire would silently do nothing when pressed. This is **fail-safe**
design: a failure must leave the machine in its safe state.

**Analogy (security):** fail-safe wiring is "default deny." A firewall that fails closed blocks traffic
when it breaks; an NC stop circuit stops the machine when it breaks.

### Several stations
To control one motor from two places: put the **Stop buttons in series** (any one can stop it:
NOT STOP1 AND NOT STOP2) and the **Start buttons in parallel** (any one can start it: START1 OR START2),
with the single seal-in contact across the starts.

### Forward and reverse with interlocks
A reversing starter has two contactors, F and R. If both closed together, two phases would be shorted
through the swapped contacts. Three layers stop that:
- **Electrical interlock:** an NC contact of R in the F rung, and an NC contact of F in the R rung.
  While one runs, the other's coil can't energize.
- **Mechanical interlock:** a physical bar between the two contactors.
- **Push-button interlock** (optional): each start button also has an NC contact in the other rung.

### Jog
**Jog** (inching) runs the motor only while the button is held, for lining up a machine. The jog
circuit bypasses the seal-in so it can't latch.

## Example: reading a forward/reverse ladder
```
 L1                                                          L2
1 |--|/|----+--| |-----+---|/|-------( F )-----|/|---------|
  |  STOP   |  FWD     |    R                   OL         |
  |         +--| |-----+                                   |
  |             F                                          |
2 |--|/|----+--| |-----+---|/|-------( R )-----|/|---------|
  |  STOP   |  REV     |    F                   OL         |
  |         +--| |-----+                                   |
  |             R                                          |
```
(In a real drawing the Stop and OL are shared; they are repeated here to keep each rung readable.)

Walk through it:
1. Press **FWD**: rung 1 is complete (Stop closed, FWD pressed, R's NC contact closed, OL closed).
   F energizes and its seal-in contact holds it.
2. F's **NC** contact in rung 2 now opens. Pressing **REV** does nothing: R can't energize.
3. Press **Stop**: F drops out, its NC contact in rung 2 recloses.
4. Press **REV**: R energizes and seals in, and R's NC contact in rung 1 locks out F.

Boolean check for rung 1: F = (FWD OR F) AND NOT STOP AND NOT R AND NOT OL_TRIPPED.

## Practice
1. In a ladder diagram, does the coil go on the left or the right of the rung?
2. Which contact keeps a three-wire circuit running after the Start button is released?
3. Power blinks off and on. Which control (two-wire or three-wire) restarts the motor by itself?
4. Two stop buttons for one motor: series or parallel?
5. Why is the stop button normally closed?
6. Write rung 1 of the start/stop circuit as a Boolean expression.

*Answers:* the right · the seal-in (holding) auxiliary contact of M, wired in parallel with Start ·
two-wire (low-voltage release) · series · so a broken wire or loose terminal stops the machine
(fail-safe) · M = (START OR M) AND NOT STOP AND NOT OL_TRIPPED.

## Apply it
**Simulator only.** In Paul Falstad's free browser simulator (falstad.com/circuit), using a 12 V DC
source:
1. Build the three-wire start/stop rung: a push switch for Start, a push switch wired normally closed
   (or an ordinary switch left closed) for Stop, a relay coil, and one of the relay's own contacts
   wired in parallel with Start as the seal-in. Use a second relay contact to light a lamp ("motor").
2. Press Start and release it: the lamp should stay on. Press Stop: it should go off and stay off.
3. Turn the 12 V source off and on again while the lamp is lit. Does it restart? Explain why in terms
   of low-voltage protection.
4. Stretch goal: add a second relay for reverse and wire the electrical interlocks so both can never
   be on at once. Try pressing both starts.

## Bridges
Every rung here is the Boolean logic from math.logic_boolean (series = AND, parallel = OR, NC = NOT),
and in elec.plc_basics you'll rebuild this exact seal-in in software. Fail-safe design maps straight
onto "fail closed" and default deny in security, and in sec.ot_ics interlocks are the safety logic an
attacker would most want to defeat.

## Summary
- Ladder diagrams: two rails, rungs read left to right, conditions on the left, one coil or load on the right.
- Series = AND, parallel = OR, NC = NOT: every rung is a Boolean expression.
- Three-wire control uses momentary Start/Stop and a seal-in contact; it won't restart after a power loss.
- Stops are NC and in series (fail-safe); starts are NO and in parallel.
- Reversing starters use electrical and mechanical interlocks so both contactors can never close together.
