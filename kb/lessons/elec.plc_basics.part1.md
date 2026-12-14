---
id: lesson.elec_plc_basics.part1
topic: elec.plc_basics
part: 1
title: "What a PLC is: inputs, outputs and the scan cycle"
est_minutes: 35
sources:
  - https://control.com/technical-articles/plc-ladder-logic-on-an-arduino-introduction-to-openplc/
  - https://edge.autonomylogic.com/docs/openplc-editor/building-deploying/simulator
---

## Learn
A **PLC (programmable logic controller)** is a rugged industrial computer that reads switches and
sensors, runs a program, and switches outputs such as contactor coils, valves and lamps. It replaced
panels full of relays: instead of rewiring a cabinet to change how a machine behaves, you change the
program.

Think of it as the relay ladder from elec.motors_controls part 3, moved into software. The buttons
and the contactor stay; the logic between them becomes code.

### The hardware
| Part | Job |
| --- | --- |
| **Power supply** | Powers the PLC and often the field devices (24 V DC is very common) |
| **CPU** | Runs the program, holds memory, talks on the network |
| **Input modules** | Turn field signals into bits or numbers the program can read |
| **Output modules** | Turn program bits or numbers into real signals that drive loads |
| **Communications** | Ethernet or serial ports to a laptop, an HMI or other PLCs |

Small PLCs ("micro" or "nano") put all of this in one box. Larger ones are **modular**: a rack or
rail of separate cards you pick to suit the job.

### Inputs and outputs (I/O)
- **Discrete (digital) inputs:** on/off. Push buttons, limit switches, proximity sensors, float switches,
  the auxiliary contact of a contactor, the overload's contact.
- **Discrete outputs:** on/off. Contactor and relay coils, solenoid valves, pilot lights, horns.
  Output types include **relay** outputs (a real contact, slower, any voltage within its rating) and
  **transistor** outputs (fast, DC only).
- **Analog inputs:** a range of values. A pressure or level sensor sending **4–20 mA** or **0–10 V**,
  where the low end means 0% of the range and the top means 100%.
- **Analog outputs:** a range out, such as a speed reference to a variable frequency drive.

Why 4 mA and not 0 for "empty"? Because a broken wire reads **0 mA**, which the PLC can tell apart
from a real zero. "Live zero" is a fail-safe idea again.

Important: the PLC usually **doesn't carry the motor's current**. Its output energizes the contactor
coil; the contactor carries the motor current, exactly as the push button did before.

### The scan cycle
A PLC runs its program in an endless loop called the **scan**:
1. **Read inputs:** copy every input's state into memory (the "input image").
2. **Execute the program:** solve the logic top to bottom, rung by rung, using that copy.
3. **Update outputs:** write the results to the real outputs all at once.
4. **Housekeeping:** communications, diagnostics. Then start again.

A scan typically takes a few milliseconds, so it looks instant to a person. Consequences worth knowing:
- An input that changes *during* step 2 isn't seen until the next scan.
- A pulse shorter than one scan can be **missed entirely** (fast counters need special high-speed inputs).
- If two rungs write the same output, the **last one wins**, because outputs only go out in step 3.
- A **watchdog** timer faults the PLC if a scan takes too long, rather than letting it hang silently.

**Analogy (kitchen):** the expo works in rounds. Read every ticket on the rail (inputs), decide what
each station should fire (program), then call it all out at once (outputs). A ticket that arrives
while the expo is mid-decision waits for the next round.

**Analogy (IT):** it's a polling loop, like a monitoring agent that checks every host, evaluates its
rules, and then fires alerts, over and over.

### Modes
PLCs have **Run** and **Program** (or Stop) modes, often selected by a key switch or a software
setting. In Run, the program controls the machine; in Program, you can download new logic. That
switch matters for security (part 3).

### Where it fits
- **HMI (human-machine interface):** the touch screen on the machine, showing status and taking commands.
- **SCADA:** software that supervises many PLCs over a site or a region (water plants, pipelines).
- **Building automation:** controllers running HVAC, lighting and access are close cousins of PLCs.

Safety circuits such as emergency stops are commonly built with safety-rated relays or safety PLCs,
not left to ordinary program logic alone.

## Example: scaling an analog input
A tank level sensor sends 4–20 mA for 0–10 m of water. The PLC reads **12 mA**. How full is it?

1. The span of the signal is 20 − 4 = **16 mA**; the span of the level is 10 m.
2. Subtract the live zero: 12 − 4 = **8 mA** above empty.
3. Fraction of full scale: 8 ÷ 16 = **0.5**, so 0.5 × 10 m = **5 m**.
4. Check the other way: 5 m is half of 10 m; half of 16 mA is 8 mA; 4 + 8 = 12 mA. ✔

The general formula: **value = (mA − 4) ÷ 16 × range**. A reading of 0 mA means a broken wire, not an
empty tank, and the program should raise an alarm.

## Practice
1. Name the four steps of the scan, in order.
2. Is a limit switch an input or an output? A solenoid valve?
3. Same sensor (4–20 mA = 0–10 m). What level does 16 mA mean?
4. What does 4 mA mean for that sensor? And 0 mA?
5. Two rungs both write output Q0. The first sets it on, the second off. What does the real output do?
6. Why does the PLC output usually drive a contactor coil rather than the motor directly?

*Answers:* read inputs, execute program, update outputs, housekeeping · input; output ·
(16 − 4) ÷ 16 × 10 = 12 ÷ 16 × 10 = 7.5 m · 4 mA = empty (0 m); 0 mA = a fault such as a broken wire ·
it stays off, because the last write in the scan wins · the PLC's output is rated for a small coil
current; the contactor is built to switch the motor's large current.

## Apply it
**Simulator only, free software.** Install the free, open-source **OpenPLC Editor** (from the OpenPLC
project site; it has a built-in simulator, and newer versions run the simulator inside the editor).
1. Create a new project and open a Ladder Diagram program.
2. Declare one input variable (e.g. `Button`) and one output (e.g. `Lamp`).
3. Draw one rung: a normally open contact `Button` driving a coil `Lamp`.
4. Start the simulator, then force `Button` true and false and watch `Lamp` follow.
5. Write down in your own words which scan step each thing happens in.

If you have an Arduino Uno and a breadboard, OpenPLC can also upload the same program to it: a push
button and an LED with a resistor, powered from USB (5 V). Either version is enough.

## Bridges
A PLC is a computer with a very specific job, so your A+ knowledge (CPU, memory, I/O, firmware) carries
straight over. The scan loop is the polling pattern used by monitoring tools, and the "live zero" of
4–20 mA is fail-safe design again. In sec.ot_ics, the PLC is the device the whole threat model revolves
around (Kindling's "Securing the physical world" and "Smart buildings" bridges).

## Summary
- A PLC is an industrial computer: power supply, CPU, input modules, output modules, communications.
- Inputs: buttons, switches, sensors (discrete or analog). Outputs: coils, valves, lamps, speed references.
- The scan cycle repeats: read inputs, run the program, update outputs, housekeeping.
- 4–20 mA uses a live zero so a broken wire (0 mA) can't be mistaken for an empty tank.
- PLC outputs drive contactor coils; the contactor carries the motor current.
