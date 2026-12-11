---
id: lesson.net_network_hardware
topic: net.network_hardware
title: "Switches, routers, access points and cabling"
est_minutes: 40
sources:
  - https://www.ieee802.org/3/
  - https://www.ieee802.org/11/
---

## Learn
Each box on a network works at a particular OSI layer, and that tells you what it can "see":

| Device | Layer | Looks at | Job |
| --- | --- | --- | --- |
| Hub (obsolete) | 1 | Nothing: just repeats signals | Sends every frame out of every port |
| **Switch** | 2 | MAC addresses | Learns which MAC is on which port and sends frames only there |
| **Router** | 3 | IP addresses | Moves packets *between* networks; your home "gateway" |
| **Access point (AP)** | 2 | MAC addresses, over radio | Bridges Wi-Fi clients onto the wired network (IEEE 802.11) |
| Firewall | 3–7 | Addresses, ports, sometimes content | Allows or blocks traffic by rule |

**How a switch learns:** whenever a frame arrives, the switch notes "MAC X is on port 4" in its
**MAC address table**. When a frame is for a MAC it doesn't know yet, it sends it out every port
(called *flooding*) and learns the answer from the reply. Your home "router" is really a router,
a switch, an AP and a firewall in one box.

**Cabling (IEEE 802.3, Ethernet):**
- **Twisted pair copper:** Cat5e handles 1 Gb/s, and Cat6/6A handle 10 Gb/s over shorter or full runs.
  The usual maximum channel length is **100 m**. The pairs are twisted to cancel interference.
- **Fiber:** light instead of electricity. It goes farther, isn't affected by electrical interference
  and is safe between buildings, but it costs more. *Single-mode* fiber is for long runs and
  *multimode* for short ones.
- **Straight-through** cables connect unlike devices (PC to switch). Modern ports detect the cable type
  automatically (auto-MDI-X), so crossover cables are rarely needed now.

**PoE (Power over Ethernet)** sends DC power down the same cable, to run APs, cameras and phones without
an outlet. The device supplying power is the **PSE** (power sourcing equipment, usually a switch) and the
device receiving it is the **PD** (powered device). The standards set power budgets per port:
- 802.3af (PoE): about 15.4 W at the switch port
- 802.3at (PoE+): about 30 W
- 802.3bt (PoE++): up to about 60 W or 90 W

A switch also has a **total** PoE budget. Add up your devices before you buy.

## Example
**This is where electrical meets networking.** PoE is low-voltage DC, around 44–57 V. Power is
P = V × I (Ohm's-law family). A PoE+ camera drawing 25 W at about 50 V pulls roughly 0.5 A.
Twenty of them need about 500 W from the switch's PoE budget, plus room to spare. Long or thin cable
loses some power as heat, which is one reason the 100 m limit exists.

## Practice
1. A frame arrives for a MAC the switch hasn't seen. What does the switch do?
2. Which device separates your home network from the internet?
3. You need to connect two buildings 300 m apart. Copper or fiber?
4. A switch has a 370 W PoE budget. How many 25 W cameras can it power, in theory?

*Answers:* floods it out every port, then learns from the reply · the router (gateway) · fiber
(copper channels max out around 100 m) · 14 (370 ÷ 25 = 14.8), but leave headroom.

## Apply it
Look at your own network gear: the home router's label, or its admin page if you can log in. List which
of the jobs in the table it does. On your computer, run `ip neigh` to see the MAC addresses it has
learned for nearby IP addresses. (Your computer keeps its own small table, called the **ARP cache**.)

## Summary
- A switch is layer 2 and uses MAC addresses. A router is layer 3 and uses IP addresses between networks.
  An AP bridges Wi-Fi onto the wired network.
- Copper twisted pair is limited to about 100 m. Fiber goes farther and ignores electrical interference.
- PoE carries DC power to devices. Budget by the watt, per port and for the whole switch.
