---
id: lesson.net_network_hardware.part2
topic: net.network_hardware
part: 2
title: "Transmission media, transceivers and connectors"
est_minutes: 40
objectives: [cert.comptia_network_plus:1.5]
sources:
  - https://www.ieee802.org/3/
  - https://www.ieee802.org/11/
  - https://www.fibrechannel.org/
---

## Learn
**Transmission media** are what the bits travel through: radio, copper or glass. A **transceiver**
(transmitter + receiver) is the part that turns bits into that signal and back.

### Wireless media
- **802.11 (Wi-Fi):** local radio, covered in the wireless topic. a (5 GHz), b and g (2.4 GHz),
  n / Wi-Fi 4 (2.4 and 5 GHz), ac / Wi-Fi 5 (5 GHz), ax / Wi-Fi 6 (2.4 and 5 GHz; Wi-Fi 6E adds 6 GHz).
- **Cellular:** 4G LTE and 5G from a mobile carrier. Good as a backup internet link or for remote sites.
- **Satellite:** reaches anywhere with a view of the sky. Geostationary satellites sit about
  36,000 km up, so a request and reply add roughly half a second of delay. Low-earth-orbit
  constellations fly much lower and have far less delay.

### Wired media
**802.3** is the IEEE Ethernet family. The names tell you the speed and medium: `1000BASE-T` is
1 Gb/s on twisted pair copper, `10GBASE-SR` is 10 Gb/s on short-range multimode fiber, `10GBASE-LR` is
10 Gb/s on long-range single-mode fiber.

**Twisted pair cable speeds** (all with a 100 m channel unless noted):

| Category | Typical top Ethernet speed |
| --- | --- |
| Cat5e | 1 Gb/s |
| Cat6 | 1 Gb/s at 100 m; 10 Gb/s on shorter runs (about 55 m) |
| Cat6A | 10 Gb/s |
| Cat8 | 25 or 40 Gb/s, but only about 30 m (data center use) |

**Fiber** carries light, so it ignores electrical interference and goes much farther than copper.
- **Single-mode** has a tiny core (about 9 µm) and a laser. One path for the light, so it runs for
  kilometres. Used between buildings and by carriers.
- **Multimode** has a wider core (50 or 62.5 µm). Light bounces along many paths, which smears the
  signal, so runs are limited to hundreds of metres. Cheaper optics; used inside buildings and data centers.

**Coaxial cable** has one centre conductor inside a shield. You know it from cable TV and cable
modems (RG-6). **Twinaxial** cable has *two* inner conductors and is used for **DAC** (direct attach
copper): a short cable with transceivers molded onto each end, for linking a server to a switch a
few metres away in the same rack. Cheaper and lower power than fiber optics for short hops.

**Plenum vs non-plenum.** The *plenum* is the air space above a drop ceiling or under a raised floor
that the HVAC uses to move air. Cable run there must be **plenum-rated** (CMP): its jacket resists
flame and makes less toxic smoke. Ordinary PVC (non-plenum) cable is cheaper but not allowed in
air-handling spaces, because a fire would spread smoke through the building's air.

### Transceivers
A switch with empty cages lets you plug in the optic you need. **Form factors:**
- **SFP** (small form-factor pluggable): one lane, 1 Gb/s; **SFP+** does 10 Gb/s, SFP28 25 Gb/s.
- **QSFP** (quad SFP): four lanes in one module, e.g. QSFP+ 40 Gb/s, QSFP28 100 Gb/s.

The transceiver also speaks a **protocol**: **Ethernet** for normal networks, or **Fibre Channel
(FC)**, the protocol SANs use to carry disk traffic. An FC optic won't work in an Ethernet port. Both
ends must also match in fiber type and wavelength (an SR optic can't talk to an LR optic).

### Connectors

| Connector | Medium | How to recognise it |
| --- | --- | --- |
| **SC** (subscriber) | Fiber | Square, push-pull |
| **LC** (local) | Fiber | Small, latch like RJ45; usual on SFPs |
| **ST** (straight tip) | Fiber | Round, bayonet twist-lock; older |
| **MPO** (multi-fiber push on) | Fiber | One wide plug holding 12 or more fibers; for QSFP links |
| **RJ11** | Copper | Small phone jack, 6 positions, usually 2 or 4 wires |
| **RJ45** | Copper | 8-position Ethernet jack |
| **F-type** | Coax | Screw-on; cable TV and cable modems |
| **BNC** | Coax | Bayonet twist-lock; old 10BASE2 Ethernet, CCTV and test gear |

**Power over Ethernet (PoE)** sends DC power down twisted pair to run APs, cameras and phones. The
**PSE** (power sourcing equipment, usually the switch) supplies it and the **PD** (powered device)
receives it. 802.3af gives about 15.4 W per port, 802.3at (PoE+) about 30 W and 802.3bt up to about
60 or 90 W. The switch also has a *total* budget, so add up your devices.

**Analogy (kitchen):** media are like cookware. Copper is the cast-iron pan: cheap, sturdy, fine for
everyday distances. Fiber is the induction hob: costs more, but fast and unaffected by the noise around
it. The transceiver is the adapter plate that lets the pan work on that hob, and it must match both.

## Example
A small office needs: (a) 10 Gb/s from a server to the switch in the same rack, (b) a link to a
second building 2 km away, (c) Wi-Fi APs on the ceiling.
1. (a) The run is under 3 m in one rack, so use a **SFP+ DAC (twinax)** cable: cheapest and lowest power.
2. (b) 2 km is far past copper's 100 m and multimode's reach, so use **single-mode fiber** with
   **10GBASE-LR SFP+** optics and **LC** connectors at both ends.
3. (c) The cable runs above a drop ceiling used for return air, so it must be **plenum-rated Cat6A**,
   and the APs take PoE+ from the switch. Check the switch's total PoE budget.

## Practice
1. Which fiber type for a 5 km link?
2. A cable modem connects with which coax connector?
3. Which form factor holds four lanes for 40 or 100 Gb/s?
4. Cable must run through the return-air space above a drop ceiling. What rating?
5. A switch has a 370 W PoE budget. How many 25 W cameras can it power, in theory?

*Answers:* single-mode · F-type · QSFP · plenum (CMP) · 14 (370 ÷ 25 = 14.8), but leave headroom.

## Apply it
Run `ethtool <interface>` (find the name with `ip link`; on NixOS run it with `nix-shell -p ethtool`
if it's missing). Read "Speed", "Duplex" and "Supported link modes" for your wired port. Then look at
the cable itself: the jacket text prints its category and often a rating like CM, CMR or CMP. Finally,
look at the back of your cable modem or ONT and name each connector.

## Bridges
For an electrician, low-voltage cabling (Cat6A, fiber, PoE) is a growing trade specialty, and the NEC
sets the plenum and riser cable rules. In OT plants, fiber is preferred near motors and drives because
it ignores the electrical noise they make.

## Summary
- Cat5e = 1 Gb/s, Cat6A = 10 Gb/s, both 100 m; Cat8 = 25/40 Gb/s at 30 m.
- Single-mode fiber goes kilometres; multimode goes hundreds of metres. DAC (twinax) is for in-rack hops.
- SFP/SFP+ = one lane, QSFP = four. The optic's protocol (Ethernet or Fibre Channel) and type must match on both ends.
- Fiber connectors: SC, LC, ST, MPO. Copper: RJ11, RJ45. Coax: F-type, BNC. Use plenum cable in air spaces.
