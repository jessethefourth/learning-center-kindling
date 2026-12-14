---
id: lesson.net_structured_cabling.part2
topic: net.structured_cabling
part: 2
title: "Terminating copper: T568A/B, punch-down, keystones, patch panels and labels"
est_minutes: 40
sources:
  - https://en.wikipedia.org/wiki/ANSI/TIA-568
  - https://www.thefoa.org/tech/ref/premises/install.html
  - https://www.foa.org/tech/ref/premises/wiremap.html
  - https://www.flukenetworks.com/blog/cabling-chronicles/wire-map-testing-it-s-not-all-about-color
  - https://www.bradyid.com/resources/tia-606-c
  - https://houstontx.gov/sites/default/files/migrated/hits/dc-standards/270553-IDENTIFICATION-FOR-COMMUNICATIONS-SYSTEMS.pdf
  - https://www.bicsi.org/education-certification/certification/cabling-installation/in1
---

## Learn
Part 1 got the cable to both ends undamaged. Now you **terminate** it (attach it to a jack, panel or
plug) and **label** it so the next technician can find it. These two jobs are most of the BICSI
Installer 1 hands-on exam, whose skill areas include copper terminations and basic copper testing.

### T568A and T568B: two wiring patterns, one rule
A 4-pair cable has four colour-coded pairs: **pair 1 blue, pair 2 orange, pair 3 green, pair 4 brown**.
Each pair is a solid colour plus a white wire striped with that colour. The two schemes:

| Pin | T568A | T568B |
| --- | --- | --- |
| 1 | white/green | white/orange |
| 2 | green | orange |
| 3 | white/orange | white/green |
| 4 | blue | blue |
| 5 | white/blue | white/blue |
| 6 | orange | green |
| 7 | white/brown | white/brown |
| 8 | brown | brown |

The only difference is that **pairs 2 and 3 swap places**. Electrically both work equally well. TIA's
standard prefers T568A for horizontal cabling and allows T568B mainly to match older installations,
but many sites use B out of habit. The rule that matters: **pick one scheme for the whole site and use
it at both ends of every link.** A at one end and B at the other gives a **crossed pair** fault.

Notice pins 3 and 6 carry one pair, straddling the blue pair on 4 and 5. That's why you can't just
wire "pair by pair left to right": the split layout is what the jack and plug are built around.

### Keeping the twist: the half-inch rule
Twists cancel crosstalk (signal leaking from one pair into another). At the termination you must
untwist a little to land the wires, but the FOA's installation guide keeps that untwisted length
**within 1/2 inch (13 mm)** of the termination. Strip only as much jacket as you need, keep pairs
twisted right up to the jack, and keep the jacket close to the termination.

### Punch-down: how jacks and panels grab the wire
Keystone jacks and patch panels use **IDC** (insulation displacement contacts): a forked metal slot
that cuts through the insulation as the wire is pressed in, gripping the copper. A **punch-down tool**
pushes the wire in and (with the cutting side facing out) trims the excess in one stroke.

The steps for a keystone jack:
1. Strip about 1–2 in of jacket (you can trim later); cut off the rip cord and any spline (the plastic
   separator in Cat 6).
2. Hold the jack so the colour label for **your scheme** (A or B) faces you. Most jacks print both.
3. Lay each pair into its slots, keeping the twist to within 1/2 in of the contacts.
4. Punch each wire down with the blade facing the waste side, so it cuts the tail, not the cable.
5. Check that the jacket reaches the jack body, snap on the cap, and fit the jack in its plate.

**Watch out for the split-pair trap.** The FOA notes split pairs usually come from punching a jack
using colour codes meant for older punch-down blocks. Follow the jack's own A/B label. A split pair
passes a simple continuity test but fails crosstalk badly, which part 3 will make you feel.

### Patch panels and plugs
- A **patch panel** is a row of jacks on a rack. Horizontal cables punch down on the back; short patch
  cords connect the front to the switch. Dress the cables to the back of the panel in neat groups,
  using the rack's cable management bars, and support them so the weight doesn't pull on the IDCs.
- **Field-terminated plugs** (RJ45 crimped onto solid cable): usually horizontal cable ends on a jack
  or panel, and factory patch cords do the plugging. Where a device needs a plug right on the cable
  (a camera or AP), use a plug designed for solid cable of that category.
- **Coax** still shows up (CCTV, cable TV). INST1 includes coax termination as a skill area: strip with
  a coax stripper set for the cable and fit a compression connector, so no braid strands touch the
  centre conductor.

### Labeling: TIA-606 in plain words
TIA-606 is the **administration** standard: how you name and record every part of the cabling
system. Its main ideas, summarised from Brady's TIA-606 guide and public building specs:
- **Label both ends** of every cable, and the panel port and the wall plate, with the same identifier.
  Labels must be legible and permanent (printed, not handwritten).
- **Every label has a matching record** (usually a spreadsheet or database). The label is the key; the
  record says where it goes, what it was tested to, and what it's connected to.
- **Classes** scale the scheme with the site: Class 1 is a single telecom room, Class 2 several rooms in
  one building, Class 3 a campus, Class 4 multiple sites.
- **Identifiers** are built from location codes. A common pattern from public specs: the telecom room
  (floor number + room letter), then the panel, then the port, so `1A-B07` could mean floor 1, room A,
  panel B, port 07. Ports are zero-padded to the panel size (01–48 on a 48-port panel).

Your site's spec decides the exact format; what matters is that it's **consistent, unique and
recorded**.

**Analogy (banking):** labels and records are the general ledger of the cabling. Every jack is an
account number; the record is the account history. An unlabelled cable is a transaction with no
reference number: it still moved money, but nobody can reconcile it later.

## Example: terminating and labeling one desk drop
The office from part 1 uses T568B and the label format `<room>-<panel><port>`.

1. At the telecom room, the cable arrives at panel **B**, port **07**. Strip, keep pairs twisted to
   within 1/2 in, punch down on the back of the port following the panel's **B** colour row.
2. At the desk, terminate a keystone jack the same way, using the **B** row on the jack.
3. Print two cable labels reading `2A-B07` (floor 2, room A, panel B, port 07) and wrap one around each
   end of the cable near the termination. Label the wall plate and the panel port `2A-B07` too.
4. In the record spreadsheet: `2A-B07 | Desk 214 north | Cat 6A | T568B | length 61 m | tested:
   pass (date)`. The test result comes in part 3.
5. Test the link with a wiremap tester before you leave. If it shows pins 1-2 and 3-6 crossed, one end
   was punched on the A row: re-terminate that end.

## Practice
1. Which pairs swap places between T568A and T568B?
2. Under T568B, what colours are on pins 1 and 2?
3. One end of a link is T568A and the other is T568B. What fault does a wiremap tester show?
4. What is the FOA's maximum untwisted length at a termination?
5. A tech punches a jack using an old punch-block colour order instead of the jack's A/B label. A
   simple continuity tester shows all 8 wires connected. What fault is likely hiding, and what test
   catches it?
6. Name two things TIA-606 requires of labels besides being on the cable.

*Answers:* pairs 2 (orange) and 3 (green) · white/orange and orange · crossed pair (pairs 2 and 3 crossed) · 1/2 inch (13 mm) · a split pair; a crosstalk (NEXT) test on a qualification or certification tester catches it · any two of: on both ends, legible and permanent, with a matching record for every identifier, consistent identifier format.

## Apply it
Terminate and test a keystone jack (all low-voltage, no power involved):
1. Get a short piece of Cat 5e or Cat 6 solid cable (an offcut or a cheap 3–5 ft length), a keystone jack,
   a punch-down tool (many cheap jacks come with a plastic one) and a basic cable tester (a two-piece
   wiremap tester, typically under $20).
2. Terminate one end into the keystone on the **B** row, following the steps above. Keep the twist
   within 1/2 in and keep the jacket close to the jack.
3. Put an RJ45 plug or a second keystone on the other end, or use a short patch cord from the jack to
   the tester's remote unit if your tester has a jack adapter.
4. Run the wiremap test. If any light is out of sequence, find the pin, re-terminate and test again.
5. Label both ends with a made-up identifier (e.g. `HOME-A01`) and add a line to the notes file from
   part 1: identifier, location, scheme, length, test result.
Keep this jack: part 3's Apply it uses it.

## Bridges
Wiremap faults are the physical-layer end of `net.troubleshooting_tools`, and the A/B swap is the
same swap that made crossover cables in older Ethernet (`net.network_hardware`). TIA-606 records are an
asset inventory, the same discipline as `sec.vuln_mgmt` and `sec.governance_risk`: you can't protect
or fix what you can't find.

## Summary
- Pairs: 1 blue, 2 orange, 3 green, 4 brown; T568A and T568B differ only in swapping pairs 2 and 3. One scheme, both ends.
- Keep pair untwist within 1/2 in (13 mm) at every termination; strip only what you need.
- Punch down with the jack's own A/B label; the cutting side faces the waste. Wrong colour orders cause split pairs.
- Horizontal cable ends on jacks and patch panels; patch cords do the plugging.
- TIA-606: label both ends, plate and port with one consistent identifier, and keep a record for every label.
