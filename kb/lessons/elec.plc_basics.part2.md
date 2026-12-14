---
id: lesson.elec_plc_basics.part2
topic: elec.plc_basics
part: 2
title: "Ladder logic: contacts, coils and Boolean thinking"
est_minutes: 40
sources:
  - https://webstore.iec.ch/en/publication/68533
  - https://www.controldesign.com/control/control-software/article/11326311/iec-61131-3-specifies-syntax-and-semantics-for-a-unified-suite-of-programming-resource
  - https://control.com/technical-articles/plc-ladder-logic-on-an-arduino-introduction-to-openplc/
---

## Learn
PLC **ladder logic** looks like the relay ladders from elec.motors_controls, but every symbol is now an
instruction that reads or writes a bit (a 1 or 0) in the PLC's memory.

### The basic instructions
| Symbol | Common names | Means |
| --- | --- | --- |
| `-| |-` | NO contact, **XIC** ("examine if closed") | True when the bit is **1** |
| `-|/|-` | NC contact, **XIO** ("examine if open") | True when the bit is **0** |
| `-( )-` | Coil, **OTE** ("output energize") | Writes 1 if the rung is true, 0 if not |
| `-(S)-` / `-(L)-` | Set / latch (**OTL**) | Writes 1 when the rung is true; leaves it alone otherwise |
| `-(R)-` / `-(U)-` | Reset / unlatch (**OTU**) | Writes 0 when the rung is true |

XIC, XIO, OTE, OTL and OTU are Rockwell (Allen-Bradley) names you'll see in US plants; IEC-style
software such as OpenPLC just calls them contacts and coils, with S and R for set and reset.

### The big gotcha: contacts examine bits, not buttons
A ladder contact doesn't know how the button is wired. It only asks "is this bit 1?"

A real **Stop** button is wired **NC** (fail-safe, from the motors lesson). So when nobody touches it,
current flows into the input and the bit is **1**. Pressing it makes the bit **0**. Therefore the program
uses a **NO contact (XIC)** for the Stop input: the rung is true while the stop circuit is healthy, and
false when someone presses Stop *or* the wire breaks.

| Physical button | Input bit at rest | Bit when pressed | Instruction to use for "keep running while not pressed" |
| --- | --- | --- | --- |
| Start, wired NO | 0 | 1 | (for "pressed") NO contact |
| Stop, wired NC | 1 | 0 | **NO contact** |

Beginners often draw an NC contact for Stop because "stop buttons are NC". That double-negates it: the
motor would only run while Stop is held down. Ask "what's the bit?", not "what's the button?".

**Analogy (security):** it's the difference between the policy and the log entry. The program reads
the log entry (the bit), so you have to know how the event was recorded before you write the rule.

### Boolean, again
Ladder is a drawing of Boolean logic (math.logic_boolean):
- Contacts in series = **AND**, in parallel = **OR**, an NC contact = **NOT**.
- **Structured Text (ST)**, a typed language that looks like Pascal or Python, writes the same thing as
  a line of code.

### The standard: IEC 61131-3
IEC 61131-3 is the international standard for PLC programming languages. The languages it is known for:
- **Ladder Diagram (LD):** graphical, descended from relay drawings; dominant in North America.
- **Function Block Diagram (FBD):** graphical boxes wired together; common in process industries.
- **Structured Text (ST):** text, high-level, good for maths and data handling.
- **Sequential Function Chart (SFC):** steps and transitions, for organizing machine sequences.
- **Instruction List (IL):** an old assembly-like text language, deprecated in recent editions.

Real plants mix them: ladder for interlocks electricians need to read at 3 a.m., ST for calculations.

### Latches: use carefully
Set/reset (latch/unlatch) coils **remember** their state even after the rung goes false, and in many
PLCs through a power cycle. That's useful for "a fault happened, keep the alarm until someone
acknowledges it", but a latched *motor* output might restart machinery after power returns. For motors,
the seal-in pattern is usually preferred because it drops out on power loss (three-wire behaviour).

### One coil, one place
Each output should be written by **one** OTE coil in the program. If two rungs write the same coil, the
last one in the scan wins (part 1), and the program becomes very hard to troubleshoot.

## Example: the start/stop seal-in, PLC style
Wiring: Start (NO) → input `Start`; Stop (NC) → input `Stop_OK`; overload NC contact → input `OL_OK`;
output `Motor` → contactor coil M.

```
 |                                                    |
1|--| |--------+---| |--------+---| |------( Motor )---|
 |  Stop_OK    |   Start      |   OL_OK               |
 |             +---| |--------+                       |
 |                 Motor                              |
```

Every contact here is a **NO contact (XIC)**, even for the NC-wired buttons, because the bits are 1 when
healthy. The same rung in Structured Text:

```
Motor := Stop_OK AND (Start OR Motor) AND OL_OK;
```

Truth check (S = Stop_OK, St = Start, M = Motor before the scan, O = OL_OK):
| Case | S | St | M | O | Result | Meaning |
| --- | --- | --- | --- | --- | --- | --- |
| Idle | 1 | 0 | 0 | 1 | 1 AND 0 AND 1 = **0** | Stays off |
| Press Start | 1 | 1 | 0 | 1 | 1 AND 1 AND 1 = **1** | Starts |
| Release Start | 1 | 0 | 1 | 1 | 1 AND 1 AND 1 = **1** | Sealed in |
| Press Stop | 0 | 0 | 1 | 1 | 0 AND 1 AND 1 = **0** | Stops |
| Overload trips | 1 | 0 | 1 | 0 | 1 AND 1 AND 0 = **0** | Stops |

## Practice
1. An XIC (NO) contact is true when its bit is what?
2. The Stop button is wired NC. Which instruction do you use for it so the motor runs while Stop is not pressed?
3. Write the rung `Lamp = (A OR B) AND NOT C` in Structured Text.
4. Which IEC 61131-3 language is best suited to organizing a machine's steps and transitions?
5. Why is a latch (set) coil risky for a motor output?
6. Evaluate `Motor := Stop_OK AND (Start OR Motor) AND OL_OK` for Stop_OK = 1, Start = 0, Motor = 0, OL_OK = 1.

*Answers:* 1 · a NO contact (XIC), because the bit is 1 while the healthy NC circuit is closed ·
`Lamp := (A OR B) AND NOT C;` · Sequential Function Chart (SFC) · it can keep its state through a power
loss, so the motor might restart on its own when power returns · 0 (1 AND 0 AND 1), the motor stays off.

## Apply it
**Simulator only.** In the free OpenPLC Editor:
1. Declare inputs `Start`, `Stop_OK`, `OL_OK` and output `Motor`.
2. Build the seal-in rung from the Example using NO contacts for all three inputs.
3. In the simulator, set `Stop_OK` and `OL_OK` true (the "healthy NC circuit" state). Force `Start`
   true then false: `Motor` should stay on. Force `Stop_OK` false: it should drop out.
4. Now deliberately make the beginner's mistake: change `Stop_OK` to an NC contact. Retest and describe
   what goes wrong.
5. Add a second start station (`Start2`) in parallel with `Start`, and test it.

(Optional, Arduino-class: if you have an Arduino Uno, upload it with buttons and an LED for `Motor`,
powered over USB at 5 V.)

## Bridges
This is math.logic_boolean in daily use: series = AND, parallel = OR, NC = NOT, the same AND you use
to apply a subnet mask (the "Binary shows up everywhere" bridge). Structured Text is just a small
programming language, so the Python basics you already know carry over. Reading ladder logic is also
a core skill for sec.ot_ics analysts who need to spot logic that has been tampered with.

## Summary
- NO contact (XIC) = true when the bit is 1; NC contact (XIO) = true when the bit is 0; a coil (OTE) writes the rung's result.
- Contacts examine bits, not buttons: an NC-wired Stop button is programmed with a NO contact.
- Ladder is Boolean logic; Structured Text writes the same rung as `Motor := Stop_OK AND (Start OR Motor) AND OL_OK;`.
- IEC 61131-3 covers ladder, function block, structured text and SFC (IL is deprecated).
- Prefer a seal-in over latches for motors, and write each output coil in only one place.
