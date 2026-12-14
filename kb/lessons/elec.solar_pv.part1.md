---
id: lesson.elec_solar_pv.part1
topic: elec.solar_pv
part: 1
title: "Cells, modules and strings: how a solar array makes power"
est_minutes: 35
---

## Learn
A solar (photovoltaic, PV) system turns sunlight straight into **direct current (DC)** electricity.
It builds up in layers, the same way a network builds from ports to switches to a whole LAN:

| Layer | What it is | Rough size |
| --- | --- | --- |
| **Cell** | A thin silicon wafer. Light knocks electrons loose and the cell's built-in electric field pushes them one way, so current flows. | About 0.5–0.7 V each, no matter how big the cell is |
| **Module** (panel) | Many cells wired in series, sealed behind glass in a frame | Tens of volts, a few hundred watts |
| **String** | Several modules wired in series | Hundreds of volts DC |
| **Array** | All the strings together | The whole system |

### Four numbers on every module label
Datasheets rate modules at **standard test conditions (STC)**: 1,000 W/m² of sunlight and a cell
temperature of 25 °C. Four values matter most:
- **Voc** (open-circuit voltage): the voltage with nothing connected. The highest voltage the module makes.
- **Isc** (short-circuit current): the current with the leads shorted together. The highest current.
- **Vmp** and **Imp**: the voltage and current at the **maximum power point**, where V × I is largest.
  Pmax = Vmp × Imp.

A PV module is a **current source limited by light**. Dim the light and current drops almost in
proportion; voltage barely moves. Heat does the opposite: a hotter module has *lower* voltage, and a
cold one has *higher* voltage. That's why designers check the coldest morning of the year (part 2).

### Series and parallel
- **Series** (plus of one to minus of the next): **voltages add**, current stays the same.
- **Parallel** (plus to plus, minus to minus): **currents add**, voltage stays the same.
These are the same rules you used for batteries and resistors in the Ohm's law lesson.

### Shading and bypass diodes
In a series string, the same current must flow through every cell. One shaded cell becomes a
bottleneck and can even heat up (a *hot spot*). Modules include **bypass diodes**, usually one per
group of cells, which let current route around a shaded section. You lose that section's voltage,
not the whole module.

**Analogy (kitchen):** a string is a line of cooks passing plates down the pass. Every cook adds
something (voltage), but plates can only move as fast as the slowest cook (current). Put one cook in
the shade, so to speak, and the whole line slows, unless a runner (the bypass diode) carries plates
around them.

## Example
A module's datasheet says: Voc 40.0 V, Isc 11.2 A, Vmp 33.5 V, Imp 10.5 A.
- Module Pmax = 33.5 × 10.5 = **351.75 W** (sold as a "350 W" module).
- **Ten modules in series** (one string): Voc = 10 × 40.0 = **400 V**; Vmp = 335 V; current stays
  10.5 A; power = 335 × 10.5 = **3,517.5 W**, about 3.5 kW.
- **Two of those strings in parallel:** voltage stays 335 V, current adds to 21 A, power about
  **7.0 kW** (335 × 21 = 7,035 W).

Notice the open-circuit voltage: 400 V DC from a string sitting in the sun, even with nothing
connected. That's why a rooftop array is dangerous whenever light hits it, and why part 3 covers
rapid shutdown.

## Practice
1. Twenty cells at 0.6 V each are wired in series. What's the total voltage?
2. A string of 8 modules, each Vmp 31 V and Imp 9 A. What are the string's Vmp, Imp and power?
3. You wire two identical modules (Vmp 18 V, Imp 5.5 A) in parallel. What voltage and current do you get?
4. A cloud halves the sunlight. Which falls most: the module's current or its voltage?
5. On a frosty morning, is the module's Voc higher or lower than on its datasheet?

*Answers:* 12 V · 248 V, 9 A, 2,232 W · 18 V and 11 A · current (it falls roughly in half; voltage barely changes) · higher (cold raises voltage).

## Apply it
**Low-voltage only:** a small "12 V" solar panel (5–20 W; its Voc is usually around 20 V) and a
multimeter, or a free online circuit simulator if you don't have a panel.
1. Write down the panel's label values: Voc, Isc, Vmp, Imp.
2. In direct sun, set the meter to DC volts and measure across the panel's leads with nothing
   connected. That's Voc.
3. Set the meter to its 10 A DC range (move the red lead to the 10 A jack) and touch the leads
   across the panel's output for a couple of seconds. That's Isc. A small panel is safe to short
   briefly; never try this with a battery.
4. Repeat in shade, then cover one third of the panel with cardboard. Record each reading in a table.
5. Compare: which value changed most with shade, voltage or current? Does your table match the lesson?
Put the meter back on volts and the lead back in the V jack when you're done.

## Bridges
This is Ohm's law and P = V × I from elec.ohms_law at a larger scale, and Part 2 turns it into sizing
math. Bridge to finance: the bridge.solar_finance link (fin.time_value_money) asks whether all these
watts pay for themselves, which Part 3 begins to answer.

## Summary
- Cells (about 0.5–0.7 V) → modules → strings → array. Each module is rated at STC (1,000 W/m², 25 °C).
- Voc and Isc are the maximums; Vmp × Imp is the most power the module can make.
- Series adds voltage, parallel adds current. Light sets current; temperature sets voltage (cold = higher).
- Shading one cell limits the whole string; bypass diodes reduce the damage.
- A string in sunlight is energized even with nothing connected.
