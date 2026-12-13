---
id: lesson.net_routing_switching.part3
topic: net.routing_switching
part: 3
title: "Switching: VLANs, trunks, link aggregation and spanning tree"
est_minutes: 45
objectives: [cert.comptia_network_plus:2.2]
sources:
  - https://www.ieee802.org/1/pages/802.1Q.html
  - https://standards.ieee.org/ieee/802.1AX/6768/
  - https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/lan-wan/b-lan-wan/m_lsw-span-tree-prot.html
---

## Learn
### VLANs: several networks on one switch
A **VLAN** (virtual LAN, IEEE 802.1Q) splits one physical switch into separate layer-2 networks.
Cameras on VLAN 20 can't talk directly to office PCs on VLAN 10, even when they're plugged into the
same switch. It's like separate circuits in one panel: the same box, isolated loads. Traffic between
VLANs must go through a router or layer-3 switch, where rules decide what's allowed. That's the
security payoff: **segmentation**.

- **VLAN database:** the switch's list of VLANs that exist (on Cisco gear, stored in a file called
  `vlan.dat`). A VLAN must be created in the database before ports can use it.
- **SVI** (switch virtual interface): a virtual layer-3 interface for a VLAN on a switch, e.g.
  `interface vlan 10` with IP `192.168.10.1`. It's how a layer-3 switch routes between VLANs, and how
  you give a switch a management address.

### Interface configuration
- **Access port:** belongs to one VLAN. A PC or camera plugs in and never sees a tag.
- **Trunk port:** carries many VLANs between switches, or to a router. **802.1Q tagging** inserts a
  4-byte tag into each frame, holding a 12-bit VLAN ID. 12 bits give 4096 values; 0 and 4095 are
  reserved, so usable IDs are **1–4094**.
- **Native VLAN:** the one VLAN on a trunk whose frames travel *untagged*. It's VLAN 1 by default and
  must match on both ends. Security habit: set it to an unused VLAN, because attackers can abuse the
  native VLAN for **VLAN hopping** (double tagging).
- **Voice VLAN:** an access port can carry a second, tagged VLAN for an IP phone. The PC plugged into
  the phone's pass-through port stays untagged on the data VLAN, while the phone tags its calls into
  the voice VLAN, where QoS gives them priority.
- **Link aggregation:** bundle several physical links into one logical link for more bandwidth and
  redundancy (IEEE 802.1AX, originally 802.3ad). **LACP** negotiates the bundle. Four 1 Gb/s links act
  as one 4 Gb/s channel, and one cable can fail without an outage. A single conversation still uses one
  link, so it's "more lanes", not "a faster lane".
- **Speed and duplex:** *full duplex* sends and receives at the same time; *half duplex* takes turns.
  Both ends should auto-negotiate, or both be set by hand to the same values. A **duplex mismatch**
  (one side full, one half) still "works" but slowly, with collisions and CRC errors on the half side.

### Spanning tree: stopping loops
Two switches joined by two cables give redundancy, but Ethernet frames have no TTL. A broadcast loops
forever and multiplies, a **broadcast storm** that takes the network down within seconds.
**Spanning Tree Protocol (STP, originally IEEE 802.1D)** prevents this:
1. Switches swap BPDUs (bridge protocol data units) and elect a **root bridge**: the lowest bridge ID
   (priority, then MAC address).
2. Each switch finds its best path to the root.
3. Redundant ports are put into **blocking**. If an active link fails, a blocked port starts forwarding.

**RSTP** (rapid STP, 802.1w, now part of 802.1Q) does the same but recovers in about a second instead of
30–50 seconds. Two habits: set the root bridge's priority deliberately (so a cheap desk switch can't
become root), and use **BPDU guard** on user ports to shut a port that suddenly sends BPDUs.

### MTU and jumbo frames
The **MTU** (maximum transmission unit) is the largest payload a frame carries: **1500 bytes** on
standard Ethernet. **Jumbo frames** raise it to around 9000 bytes, so big transfers (storage, backups,
iSCSI) need fewer frames and less CPU. Every device on the path must agree: if one link only takes 1500,
bigger frames are dropped or fragmented, a classic "small pings work, big transfers hang" fault.

**Analogy (kitchen):** VLANs are separate prep stations (raw chicken never touches the salad), the
trunk is the shared hallway with colour-coded trays (tags), and STP is the rule that the hallway only
has one open door to each station, so trays can't go round in circles.

## Example
Configure one switch port for a desk with an IP phone and a PC, plus an uplink (Cisco-style):
```
vlan 10
 name DATA
vlan 110
 name VOICE
vlan 999
 name UNUSED_NATIVE
interface Gi1/0/5
 switchport mode access
 switchport access vlan 10
 switchport voice vlan 110
 spanning-tree portfast
 spanning-tree bpduguard enable
interface Gi1/0/48
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,110
```
1. VLANs 10, 110 and 999 are created in the **VLAN database** first.
2. Port 5 is an **access** port on VLAN 10; the phone tags calls into **voice VLAN** 110.
3. *Portfast* lets the desk port forward immediately; **BPDU guard** disables it if someone plugs a switch in.
4. Port 48 is the **trunk**, with the **native VLAN** moved to unused 999 and only needed VLANs allowed.

## Practice
1. What range of VLAN IDs can you use?
2. Frames on which VLAN cross a trunk without a tag?
3. Two switches are cabled together twice and the network melts down. What should have prevented it?
4. One side of a link is set to full duplex, the other to half. What symptoms appear?
5. What's the standard Ethernet MTU, and roughly what do jumbo frames use?

*Answers:* 1–4094 · the native VLAN (VLAN 1 by default) · spanning tree (STP/RSTP), blocking the
redundant link · slow throughput, collisions and CRC errors · 1500 bytes; about 9000 bytes.

## Apply it
Run `ip link` and note your wired interface's `mtu`. Then run `ethtool <interface>` and read its
speed, duplex and whether auto-negotiation is on. Next, test the MTU of your path to the router:
`ping -M do -s 1472 <gateway>` (1472 + 28 bytes of headers = 1500) should work; `-s 1473` should fail
with "message too long". For VLANs, NixOS can create a tagged interface in a test VM or simulator
(`ip link add link eth0 name eth0.10 type vlan id 10`); GNS3 or Packet Tracer let you build trunks and
watch STP block a port.

## Bridges
In OT security, VLANs separate PLCs from office PCs, and a broadcast storm on a plant network can halt
production, so STP and segmentation are safety issues, not just IT tidiness.

## Summary
- VLANs (802.1Q) segment a switch. The VLAN database holds them; an SVI gives a VLAN a layer-3 address.
- Access = one untagged VLAN; trunk = many tagged VLANs; native VLAN = untagged on a trunk; voice VLAN = tagged phone traffic on an access port.
- Link aggregation (LACP) bundles links. Speed and duplex must match on both ends.
- STP elects a root bridge and blocks redundant paths to stop loops; RSTP is the fast version.
- MTU 1500 is standard; jumbo frames (~9000) must be supported end to end.
