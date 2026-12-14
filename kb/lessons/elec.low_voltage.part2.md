---
id: lesson.elec_low_voltage.part2
topic: elec.low_voltage
part: 2
title: "Structured cabling and PoE: where the cable trade meets the network"
est_minutes: 40
sources:
  - https://thefoa.org/tech/ref/premises/design.html
  - https://ethernetalliance.org/wp-content/uploads/2019/12/WP_EA_Overview8023bt_V2p1_FINAL.pdf
  - https://developerhelp.microchip.com/xwiki/bin/view/applications/ethernet/poe/standards/
  - https://cablinginstall.com/standards/article/14276764/revisions-to-cable-requirements-in-the-2023-national-electrical-code
  - https://www.bicsi.org/education-certification/certification/cabling-installation/in1
  - https://www.bicsi.org/docs/default-source/handbooks/installationhandbook09102025_1034.pdf
---

## Learn
Part 1 covered the small power circuits in a building. This part covers the biggest low-voltage
system in most offices: the **structured cabling** that carries the network, and the **Power over
Ethernet (PoE)** that now powers cameras, access points, phones and even lights over that same cable.

### Structured cabling: a planned system, not a pile of cables
"Structured" means the cabling follows a standard design (the TIA-568 series in North America) so any
jack can serve any device and moves don't need new cable. The pieces:

| Piece | What it is |
| --- | --- |
| **Entrance facility** | Where outside cables (ISP fiber, phone, coax) enter the building |
| **Equipment room / telecom room** | Racks, patch panels and switches (the MDF and IDFs from Network+) |
| **Backbone** | Cable between rooms and floors, often fiber |
| **Horizontal cabling** | From the telecom room's patch panel to each wall jack |
| **Work area** | The jack and the patch cord to the device |

The copper length rule you know from Network+ comes from here: up to **90 m** of installed horizontal
cable (the **permanent link**) plus up to **10 m** of patch and equipment cords makes the **100 m
channel**. Installers terminate both ends to the same wiring scheme (**T568A** or **T568B**) and then
**certify** each link with a tester that checks wiremap, length and signal quality, handing the
customer a report.

**Cable jackets matter for fire safety.** Communications cables are listed by where they may go:
**plenum** (CMP, for air-handling spaces), **riser** (CMR, between floors) and general-purpose (CM). In
the 2023 NEC those listings live in Chapter 8 (Article 800), and the power-limited cable rules in
Article 722.

### PoE: Ohm's law on a network port
The switch port (the **PSE**, power sourcing equipment) sends DC power down the twisted pairs to the
device (the **PD**, powered device). Some power is lost as heat in the cable, so the device gets less
than the port sends:

| IEEE standard | Common name | Per port at the PSE | Guaranteed at the PD |
| --- | --- | --- | --- |
| 802.3af (Type 1) | PoE | 15.4 W | 12.95 W |
| 802.3at (Type 2) | PoE+ | 30 W | 25.5 W |
| 802.3bt Type 3 | PoE++ / 4PPoE | 60 W | 51 W |
| 802.3bt Type 4 | PoE++ / 4PPoE | 90 W | 71.3 W |

Two numbers matter when you plan: each **port's** type, and the switch's **total PoE budget** (a
24-port switch rarely has enough budget to give every port its maximum). Higher-power PoE also heats
**bundles** of cable, which is why the code and cable makers care about bundle size and cable gauge.

**Analogy (kitchen):** the PoE budget is the kitchen's circuit capacity on a busy night. Each station
(port) has a max, but if every fryer, oven and mixer runs flat out at once, the total is what trips
first. You plan the line around the total, not the per-station rating.

### Careers and certs
This is the work of a **low-voltage / structured cabling technician**, and it pairs naturally with
Network+: Network+ teaches what the cable carries; cabling certs teach how to install it. The
**BICSI Installer 1 (INST1)** is an entry-level certificate with a two-part exam (hands-on tasks and a
written multiple-choice test, both must be passed); BICSI requires no prior experience or BICSI training
to sit it. Check BICSI's current handbook for question count and fees.

## Example: powering a small camera system
A shop wants 6 cameras (each needs 12.9 W at the device, so 802.3af is enough per port) and 2 Wi-Fi APs
(each needs 22 W at the device, so they need 802.3at / PoE+ ports).

Budget the switch by what the **ports send** (PSE side), worst case:
- Cameras: 6 × 15.4 W = **92.4 W**
- APs: 2 × 30 W = **60 W**
- Total: 92.4 + 60 = **152.4 W**

A switch with a 120 W PoE budget is too small. One with a 190 W budget fits with about 37 W
(190 − 152.4 = 37.6 W) of headroom. Then check every cable run: each camera's horizontal run must be
90 m or less, and any run through the return-air ceiling must be plenum (CMP) cable.

## Practice
1. What is the maximum horizontal permanent link length in a copper structured cabling channel?
2. A PoE+ port sends 30 W. How much is guaranteed to reach the device?
3. Which side of a PoE link is the PSE?
4. A switch has a 370 W PoE budget. How many 802.3at ports can run at their full 30 W at the same time?
5. A cable will run above a drop ceiling used for return air. Which cable listing do you need?
6. Name the BICSI entry-level installer certificate and its two exam parts.

*Answers:* 90 m (plus up to 10 m of cords for a 100 m channel) · 25.5 W · the switch or injector (power sourcing equipment) · 12 (370 ÷ 30 = 12.3, so 12) · plenum (CMP) · BICSI Installer 1 (INST1): hands-on tasks and a written multiple-choice test.

## Apply it
Plan a home PoE upgrade on paper (and build it only with low-voltage gear you already have):
1. Pick 2–4 PoE devices you might want (cameras, an AP, a doorbell camera on PoE) and find each one's
   datasheet: note the PoE class or standard and the maximum watts.
2. Find a real switch's datasheet and note its PoE budget and how many ports are PoE+.
3. Do the budget math at the PSE side, as in the Example, and pick a switch with at least 20% headroom.
4. Sketch the runs: from where the switch sits to each device, with estimated lengths (stay under 90 m),
   and mark any run that would cross an air-handling space.
5. If you own a cable tester and a patch cable, test the cable and note the wiremap result.
Add the result to the low-voltage table you started in part 1.

## Bridges
This topic is bridge.poe_power in action: PoE sizing is watts, volts and amps (elec.ohms_law) applied
to network gear (net.network_hardware). The cabling side continues in net.structured_cabling, and both
feed the career.overlap_low_voltage and data center paths, where Network+ plus BICSI INST1 is a common
pairing.

## Summary
- Structured cabling follows a standard design: entrance, equipment/telecom rooms, backbone, horizontal, work area.
- Copper channel: 90 m permanent link + 10 m of cords = 100 m; terminate to one scheme and certify every link.
- Cable listings set where cable can go: plenum (CMP), riser (CMR), general (CM).
- PoE: 802.3af 15.4 W, at 30 W, bt 60/90 W at the port; the device gets less. Plan per port and against the switch's total budget.
- BICSI INST1 is the entry-level installer certificate (hands-on + written) and pairs with Network+.
