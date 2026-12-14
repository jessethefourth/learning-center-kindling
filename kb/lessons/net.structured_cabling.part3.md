---
id: lesson.net_structured_cabling.part3
topic: net.structured_cabling
part: 3
title: "Fiber, testing and certification, and the BICSI INST1 exam"
est_minutes: 40
sources:
  - https://www.thefoa.org/tech/ColCodes.htm
  - https://www.thefoa.org/tech/ref/basic/term.html
  - https://www.thefoa.org/tech/ref/testing/OTDR/OTDR.html
  - https://www.foa.org/tech/ref/premises/wiremap.html
  - https://www.flukenetworks.com/blog/cabling-chronicles/verification-qualification-certification-which-do-i-need
  - https://www.flukenetworks.com/blog/cabling-chronicles/wire-map-testing-it-s-not-all-about-color
  - https://www.bicsi.org/education-certification/certification/cabling-installation/in1
  - https://www.bicsi.org/docs/default-source/handbooks/installationhandbook09102025_1034.pdf
---

## Learn
`net.network_hardware` taught you single-mode versus multimode and the SC, LC, ST and MPO connectors.
This part covers what an installer needs on top of that: **telling fiber types apart in the field,
how fiber gets terminated, and how every link, copper or fiber, is proven good**. It ends with how the
BICSI Installer 1 exam is set up.

### Fiber types by colour
TIA-598 (summarised by the FOA) gives standard jacket colours. Other colours are allowed if the
jacket print names the fiber type, so **read the print to be sure**.

| Type | Core/cladding | Usual jacket | Notes |
| --- | --- | --- | --- |
| OM1 | 62.5/125 µm | orange | Older multimode |
| OM2 | 50/125 µm | orange | Older multimode |
| OM3 / OM4 | 50/125 µm | **aqua** | Laser-optimised multimode, common in data centres |
| OM5 | 50/125 µm | lime green | Wideband multimode |
| OS1 / OS2 | about 9 µm core, 125 cladding | **yellow** | Single-mode |

Never mix core sizes in one link: joining fibers of different sizes adds loss, and a large-to-small
joint adds a lot.

### Connector polish: UPC vs APC
Single-mode connectors come in two end-face styles, colour-coded on the connector body:
- **UPC** (ultra physical contact, flat-ish polish): **blue**.
- **APC** (angled physical contact, an 8° angle that sends reflections into the cladding): **green**.
  The FOA puts APC reflectance better than -60 dB, which is why it's chosen where reflections cause
  problems.

Never mate APC to UPC: the angled face meets the flat face with an air gap, giving high loss and
possible damage to both end faces.

### How fiber gets terminated
| Method | How it works | Where it's used |
| --- | --- | --- |
| Epoxy/polish | Fiber glued in the ferrule, then polished | Factory connectors; field multimode |
| Pre-polished splice connector | A factory-polished stub inside; the field fiber is cleaved and mechanically spliced to it | Fast field multimode |
| Fusion-spliced pigtail or splice-on connector | A factory-terminated stub is fused to the field fiber with an arc | Field single-mode; lowest loss |

The FOA's figures for scale: a good factory connector is generally under 0.3 dB of loss, and TIA's
limit for a mated connection is 0.75 dB. A **fusion splicer** costs thousands, so on small jobs
installers often buy **pre-terminated** fiber assemblies made to length.

**Clean, inspect, then connect.** Dust on a 9 µm core is like a boulder in a doorway: it causes loss
and reflection and can scratch the end face. The FOA's routine is inspect, clean, inspect again (with
a fiber scope), using lint-free wipes or a click cleaner, with dust caps on everything unused. Don't
touch the ferrule end.

**Fiber safety:** never look into a fiber or connector that might be lit (the light can be invisible
and damaging; use a scope with a filter or a power meter). Cleaved fiber ends are tiny glass splinters:
work on a dark mat, collect scraps in a labelled container, and don't eat or drink at the bench.

### Three levels of testing
Fluke Networks splits field testing into three levels. Know the difference: it's an exam favourite
and a job-site argument starter.

| Level | Question it answers | Typical tool | Good for |
| --- | --- | --- | --- |
| **Verification** | Is it wired correctly? | Wiremap tester, toner | Quick checks, troubleshooting |
| **Qualification** | Will it run a given network speed (e.g. 1 Gb/s)? | Qualification tester | Moves, adds, changes; existing cable |
| **Certification** | Does it meet the TIA or ISO limits for its category? | Certification tester (cable analyzer) | New installs and manufacturer warranties |

A **wiremap** finds five faults (FOA, Fluke):
- **Open:** a wire isn't connected at one end.
- **Short:** two conductors touch.
- **Reversed pair:** the two wires of one pair are swapped (e.g. pins 1 and 2).
- **Crossed (transposed) pair:** a whole pair lands on another pair's pins: the A-at-one-end, B-at-the-other mistake.
- **Split pair:** pin-to-pin continuity is fine, but wires from two different pairs are used as a pair.
  A DC continuity test **passes**; only a crosstalk (NEXT) measurement catches it.

**Certification** also sweeps the link across a frequency range and compares measurements such as
length, insertion loss (signal lost along the cable), NEXT (crosstalk at the near end) and return loss
(signal reflected back) against the limits for the category, then gives a pass or fail and a saved
report for each link. That report is what the customer gets, and what a cable manufacturer's
warranty depends on.

### Fiber testing: OLTS first, OTDR second
- **Tier 1** (basic) fiber certification: insertion loss measured with an **OLTS** (optical loss test
  set: a light source at one end, a power meter at the other), plus length and polarity. The FOA says
  the OLTS, not the OTDR, is the right tool for measuring loss.
- **Tier 2** (extended) adds an **OTDR** trace. Fluke notes OTDR results supplement Tier 1 and
  can't certify a link on their own; many projects only require Tier 1.

**How an OTDR works:** it fires a light pulse into one end and watches what comes back over time,
like radar. Glass scatters a little light back all along the fiber (**backscatter**), so the trace
slopes down with distance. Connectors and mechanical splices show as a step plus a **reflective
spike**; good fusion splices show as a small step or nothing at all. Time converts to distance.
- The strong pulse blinds the receiver for a short distance: the **dead zone**. A **launch cable**
  (pulse suppressor) between the OTDR and the link moves the first real connector out of the dead zone,
  and a **receive cable** at the far end lets you measure the last connector.
- Test **from both ends** and average: a splice can look like a "gainer" in one direction because the
  two fibers scatter light differently.
- The FOA says OTDRs work best on long links (more than about 250 m) or links with splices; short
  premises runs usually just need an OLTS.

### The BICSI Installer 1 (INST1) exam
From BICSI's INST1 page and handbook:
- Two parts, **hands-on** and **written (multiple choice)**, and both must be passed.
- Skill areas BICSI lists include **pulling cable, copper terminations, coax termination and basic
  copper testing**: parts 1 and 2 of this lesson plus the wiremap above.
- No prior installation experience and no BICSI training are required, though BICSI offers a course
  (IN101) and its handbook lists physical requirements such as telling colours apart.
- The written part draws on BICSI's installation methods manual (ITSIMM).
- It is an entry-level, non-renewable certificate; Installer 2 (Copper or Optical Fiber) and
  Technician come next.
- Question count, timing and fees have changed between handbook editions: check the current handbook
  before you book.

**Analogy (security):** verification is a ping, qualification is a speed test, certification is a
signed audit report. Only the audit stands up when a customer or a warranty asks for proof.

## Example: reading a failed link
A new 70 m Cat 6A link fails certification. The tester shows wiremap PASS, length 70 m, insertion loss
PASS, **NEXT FAIL at the jack end**.

1. Wiremap passes, so there's no open, short, reversed or crossed pair. But a split pair would also
   pass wiremap and fail NEXT, so check the jack's punch-down colours first.
2. The colours are right. Next suspect: too much untwist at the jack. On inspection, 1 in of the
   green pair is untwisted, double the 1/2 in rule.
3. Re-terminate the jack with the twist kept to the contacts, retest: NEXT now PASS. Save the report
   with the label `2A-B07` so the record shows the final passing result.

Same idea on fiber: a link with high loss gets an OTDR trace with a launch and receive cable. A big
reflective spike at 31 m matches a patch panel connector; inspect it with a scope, clean it, retest.

## Practice
1. A fiber cable has an aqua jacket. What type is it most likely, and what is its core size?
2. What colour is a single-mode APC connector, and why must it never be mated to a UPC connector?
3. Which testing level is needed for a new install that must carry a manufacturer warranty?
4. Which wiremap fault passes a simple continuity tester but fails NEXT?
5. Why does an OTDR need a launch cable?
6. Name the two parts of the BICSI INST1 exam.

*Answers:* OM3 or OM4 laser-optimised multimode, 50 µm core · green; the 8° angled face against a flat face leaves an air gap, giving high loss and possible end-face damage · certification · split pair · the strong test pulse creates a dead zone near the instrument, and the launch cable moves the first connector of the link out of it so it can be measured · a hands-on exam and a written multiple-choice exam, both required.

## Apply it
Make the faults on purpose and see what a cheap tester can and can't catch (low-voltage only):
1. Use the keystone and cable from part 2, the punch-down tool and your wiremap tester.
2. **Reversed pair:** re-terminate one end with the orange and white/orange wires swapped (pins 1
   and 2). Test: the tester should show 1 and 2 out of order. Write down exactly what it displays.
3. **Crossed pair:** re-terminate one end on the A row while the other stays B. Test and note the
   display (1-2 and 3-6 swapped).
4. **Split pair:** at *both* ends, swap the wires on pins 2 and 3 (orange and white/green), so every pin
   still connects straight through. Test: a basic wiremap tester will usually show all 8 lights in
   order. Write down why that's dangerous (hint: the pairs are no longer twisted together, so NEXT
   would fail on a certifier).
5. Re-terminate correctly, test once more, and update your record line with "pass, verification only".
6. If you have any fiber patch cord, look at the connector colour and jacket print and identify its
   type and polish. (Never look into the end of a connected fiber.)

## Bridges
Testing levels map straight onto `net.troubleshooting_tools` and the Network+ physical-layer
objectives. OTDR traces and saved certification reports are evidence, the same idea as logs in
`sec.incident_response`. This topic and `elec.low_voltage` together cover the BICSI INST1 skill areas,
a common pairing with Network+ for `career.overlap_low_voltage` and `career.overlap_data_center`.

## Summary
- Fiber colours: OM1/OM2 orange, OM3/OM4 aqua, OM5 lime, single-mode yellow; read the jacket print to be sure. UPC is blue, APC is green, and they never mate.
- Terminate fiber by epoxy/polish, pre-polished splice connectors or fusion-spliced pigtails; inspect, clean, inspect before connecting, and treat fiber scraps as sharps.
- Verification asks "wired right?", qualification "fast enough?", certification "meets the standard?" (needed for new installs and warranties).
- Wiremap faults: open, short, reversed, crossed, split; only a crosstalk test catches a split pair.
- Fiber: OLTS loss testing is Tier 1; the OTDR (Tier 2) locates events and needs a launch cable. INST1 is hands-on plus written, entry-level and non-renewable.
