---
id: lesson.elec_plc_basics.part3
topic: elec.plc_basics
part: 3
title: "Timers, counters and securing the PLC"
est_minutes: 40
sources:
  - https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-335a
  - https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-097a
---

## Learn
Contacts and coils react to *now*. Real machines also need *how long* and *how many*: sound a horn for
5 seconds before a conveyor moves, stop after 12 boxes. That's timers and counters.

### Timers
An IEC 61131-3 timer is a function block with an input **IN**, a preset time **PT**, an output **Q**
(the "done" bit) and the elapsed time **ET**.

| Timer | Behaviour | Typical use |
| --- | --- | --- |
| **TON** (on-delay) | Q turns on after IN has been true for PT; resets the moment IN goes false | Start warning, "pressure must stay high for 3 s before we trust it" |
| **TOF** (off-delay) | Q turns on with IN; turns off PT after IN goes false | Run a cooling fan for 2 minutes after a motor stops |
| **TP** (pulse) | Q gives one pulse of exactly PT when IN rises | A fixed-length squirt of glue |
| **RTO** (retentive, Rockwell) | Like TON but keeps its elapsed time when IN goes false; needs a separate reset | Run-hour meters for maintenance |

Some PLCs set a timer's preset as a count of a **time base**: with a 0.01 s base, a preset of 500
means 500 × 0.01 = 5 s. Always check which base a timer uses.

**Analogy (kitchen):** TON is "the sauce must hold at a simmer for 10 minutes before it's done": if it
drops off the simmer, the clock starts again. RTO is the oven's total-hours counter that tells you when
to service it.

### Counters
| Counter | Behaviour |
| --- | --- |
| **CTU** (count up) | Each false-to-true change of CU adds 1 to CV; Q is on when CV reaches PV |
| **CTD** (count down) | Each pulse subtracts 1; Q is on when CV reaches 0 |
| **CTUD** | Both, e.g. cars entering and leaving a car park |

Counters count **edges** (the moment an input goes from 0 to 1), not how long it stays on, and they
need a **reset** input to start again. A sensor pulse shorter than a scan can be missed (part 1).

### Securing the PLC
Everything above is just numbers and bits in memory. Whoever can write to that memory or download a
new program controls the machine. That's the core of **OT (operational technology) security**, the
security of systems that move physical things.

Why PLCs are exposed:
- Many industrial protocols were designed for closed, trusted networks. Classic **Modbus** has no
  authentication at all: any device that can reach the PLC can read and write its values.
- PLCs live for decades and are hard to patch, because patching means stopping production.
- Default passwords, remote-access modems and internet-exposed devices are common.

Two real US government advisories show what this looks like:
- **CISA AA23-335A** (first published December 2023): IRGC-affiliated actors got into Unitronics PLCs
  that were reachable from the internet and used default or no passwords, many at water utilities.
  They replaced the ladder logic and defaced the HMI screens.
- **CISA AA26-097A** (April 2026, updated July 2026): Iranian-affiliated actors connected to
  internet-exposed PLCs from several major brands, took copies of project files, **modified logic and
  disabled shutdown and alarm logic**, and changed what HMI and SCADA screens displayed.

Picture that in this lesson's terms: an attacker changes a TON preset so the warning horn sounds for
0 s, or removes an overload input from a seal-in rung, or makes the HMI show "normal" while a tank
overfills. That's why electrical knowledge changes the threat model.

Defences, drawn from those advisories and standard OT practice:
- **Keep PLCs off the internet.** Remote access goes through a firewall or secure gateway with MFA.
- **Segment** the OT network from IT; allow only the traffic you need (CISA suggests watching
  industrial ports such as 502 for Modbus/TCP and 44818 for EtherNet/IP).
- **Change default passwords**, and use the PLC's run/program key switch or program protection so logic
  can't be downloaded remotely while running.
- **Keep offline backups** of known-good logic and **compare** the running program against them.
- Keep safety functions (emergency stops, safety relays) independent of the ordinary program.

**Analogy (banking):** a PLC project file is like a bank's payment rules engine. If someone can
quietly change one threshold, the screens still look normal while money (or water) flows the wrong way.
You protect it with access control, change detection against a known-good baseline, and separation of
duties.

## Example: a conveyor with a start warning and a batch counter
Requirements: when Start is pressed, a horn sounds for 5 s, then the conveyor runs. A photo-eye
counts boxes; after 12 boxes the conveyor stops and a "batch done" lamp lights until Reset.

```
1 Run_Req := Stop_OK AND (Start OR Run_Req) AND NOT Batch_Done;   (* seal-in request *)
2 Warn(IN := Run_Req, PT := T#5s);                                 (* TON timer *)
3 Horn     := Run_Req AND NOT Warn.Q;                               (* horn during the 5 s *)
4 Conveyor := Run_Req AND Warn.Q AND OL_OK;                          (* motor after 5 s *)
5 Boxes(CU := Photo_Eye, R := Reset, PV := 12);                      (* CTU counter *)
6 Batch_Done := Boxes.Q;
```
(This is Structured Text; `(* ... *)` marks a comment. The same thing in ladder is six rungs.)

Walk-through:
- Press Start: Run_Req seals in. The TON starts timing; Warn.Q is 0, so the horn sounds.
- After 5 s Warn.Q goes to 1: the horn stops and the conveyor runs.
- Each box breaking the photo-eye beam adds 1. If a box arrives every 2.5 s, 12 boxes take
  12 × 2.5 = **30 s** of running (check: 30 ÷ 2.5 = 12 ✔).
- At CV = 12, Batch_Done goes on, which breaks rung 1: the conveyor stops. Reset clears the counter.

## Practice
1. Which timer would keep an exhaust fan running for 2 minutes after a machine stops?
2. A TON with PT = 10 s has IN true for 7 s, then false. Does Q ever turn on?
3. A timer uses a 0.1 s time base. What preset gives 4 seconds?
4. A CTU has PV = 20 and CV = 19. A sensor input stays on for a whole minute. What is CV now?
5. Classic Modbus: does it authenticate who is writing to the PLC?
6. Name three defences from the CISA advisories against attacks on PLCs.

*Answers:* TOF (off-delay) · no; a TON resets as soon as IN goes false · 40 (40 × 0.1 = 4 s) ·
20; it counts one rising edge, however long the input stays on · no · for example: take PLCs off the
internet behind a firewall or gateway, change default passwords and use MFA for remote access, segment
OT from IT, keep offline backups and compare running logic to them, use program protection or the
run key switch.

## Apply it
**Simulator only.** In the free OpenPLC Editor:
1. Build the Example program (in ladder or Structured Text) and run it in the simulator. Force Start,
   watch the horn for 5 s, then the conveyor. Toggle Photo_Eye true and false 12 times and confirm the
   conveyor stops and Batch_Done lights. Force Reset.
2. **Security drill.** Save a copy of the project folder as your "known-good" baseline. Play attacker:
   change PT from 5 s to 0 s and PV from 12 to 120, and save. Then compare the two folders with
   `diff -r baseline/ current/` in your terminal. Write two sentences on what a plant would need to
   catch this change before it reached a real conveyor.

## Bridges
This lesson is the hinge between elec and sec: you already know OT security concepts (sec.ot_ics), and
now you can read the logic attackers change. Change detection against a known-good baseline is the
same idea as file integrity monitoring in Security+ and CySA+, and the Boolean rungs are
math.logic_boolean again. Building automation (the "Smart buildings" bridge) uses the same timers
and counters for HVAC and lighting.

## Summary
- TON delays on, TOF delays off, TP gives a fixed pulse, RTO keeps its time until reset.
- Counters (CTU, CTD, CTUD) count rising edges toward a preset and need a reset.
- PLC logic is just memory: whoever can write to it controls the machine, and protocols like classic Modbus don't authenticate.
- CISA advisories AA23-335A and AA26-097A describe attackers changing PLC logic and HMI displays on internet-exposed devices.
- Defend with no internet exposure, segmentation, strong passwords and MFA, program protection, and backups compared against running logic.
