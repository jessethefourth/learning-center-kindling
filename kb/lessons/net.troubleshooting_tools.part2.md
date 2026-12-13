---
id: lesson.net_troubleshooting_tools.part2
topic: net.troubleshooting_tools
part: 2
title: "Service and performance problems"
est_minutes: 45
objectives: [cert.comptia_network_plus:5.3, cert.comptia_network_plus:5.4]
sources:
  - https://www.ieee802.org/1/
  - https://www.itu.int/rec/T-REC-G.114
  - https://www.rfc-editor.org/rfc/rfc3550
---

## Learn
### Switching problems
**STP (Spanning Tree Protocol, IEEE 802.1D)** exists because switches forward broadcasts out every port.
Wire two switches together twice and a broadcast circles forever: a **network loop**, or **broadcast
storm**, that pegs every link at 100% and takes the LAN down in seconds. STP blocks the redundant paths
so exactly one loop-free path remains.
- **Root bridge selection:** switches exchange **BPDUs** (bridge protocol data units). The switch with
  the lowest **bridge ID** wins: priority first (default 32768), then the lowest MAC address as a
  tie-break. Left on defaults, the oldest switch (lowest MAC) may become root, which is often a poor
  choice. Set a low priority on the core switch on purpose.
- **Port roles:** **root port** (each non-root switch's best path to the root), **designated port**
  (the forwarding port on each segment), and **blocked**/non-designated (RSTP calls them **alternate**
  and **backup**).
- **Port states** (802.1D): **blocking → listening → learning → forwarding**, plus **disabled**. Moving
  from blocking to forwarding takes up to 50 seconds with default timers, which is why a PC can show
  "no network" for half a minute after plugging in. RSTP (802.1w) has only discarding, learning and
  forwarding, and converges much faster.

**Incorrect VLAN assignment:** the port is in the wrong VLAN, so the PC gets an address from the wrong
scope (or none) and can't reach its own servers. Check the port's VLAN against the documentation.

**ACLs** (access control lists): rule lists on routers, switches or firewalls that permit or deny traffic.
They're read top-down, first match wins, and most end with an invisible **implicit deny**. A rule in the
wrong order, or a forgotten permit, blocks traffic that "should" work.

### Routing and addressing problems
- **Routing table:** a router picks the **most specific match** (longest prefix). A missing route means
  traffic to that network is dropped or sent the wrong way.
- **Default route** (`0.0.0.0/0`, the "gateway of last resort"): used when nothing more specific matches.
  Missing it means no internet; pointing it at the wrong next hop means traffic leaves by the wrong door.
- **Address pool exhaustion:** the DHCP scope is full. New devices get APIPA `169.254.x.x` addresses while
  existing ones work fine. Fix: shorten lease time, widen the scope, or clean up stale leases.
- **Incorrect default gateway:** local traffic works, anything off-subnet fails.
- **Incorrect IP address:** a typo puts the host in the wrong subnet. A **duplicate IP address** makes two
  hosts fight; connections drop intermittently, and the OS may warn of an address conflict.
- **Incorrect subnet mask:** the host misjudges which addresses are local. With `/16` instead of `/24`,
  it tries to ARP for hosts that are really on other subnets and never reaches them.

### Performance problems
**Bandwidth** is the pipe's rated capacity (1 Gbps). **Throughput** is what actually gets through
(maybe 940 Mbps after overhead, or far less when something's wrong). The exam's "throughput capacity"
is that real-world number.
- **Congestion/contention:** more traffic wants a link than it can carry, so devices compete and queues
  fill. Symptoms: drops and rising latency at busy times.
- **Bottleneck:** the slowest link in the path sets the speed for all of it, like one cashier on a busy
  Saturday. A 10 Gbps server behind a 1 Gbps uplink can only ever do 1 Gbps.
- **Latency:** delay, usually measured as round-trip time with `ping`. ITU-T G.114 recommends keeping
  one-way voice delay under 150 ms.
- **Packet loss:** packets that never arrive. TCP resends them (slow); voice and video just glitch.
- **Jitter:** the *variation* in latency. A steady 80 ms is fine for a call; 20 ms then 140 ms then 30 ms
  makes the voice choppy. Fix with QoS, which prioritizes voice.

Finance analogy: bandwidth is your card's credit limit; throughput is what you actually spend this
month; latency is how long a transfer takes; jitter is when some transfers take one day and others five.

### Wireless problems
- **Interference:** microwaves, Bluetooth, neighbours' Wi-Fi. **Channel overlap** is the common one: in
  2.4 GHz only channels **1, 6 and 11** don't overlap (in the US), so APs on 3 and 5 step on each other.
- **Signal degradation or loss:** walls, metal shelving, distance. Measured as RSSI in dBm (closer to 0
  is stronger: -55 dBm beats -80 dBm).
- **Insufficient coverage:** dead spots; fix with a survey and more or better-placed APs.
- **Client disassociation issues:** clients keep dropping off: weak signal, an AP kicking them, a
  mismatch in security settings, or deauthentication attacks.
- **Roaming misconfiguration:** a client walking between APs should move smoothly. Different SSIDs or
  security settings on each AP, or a "sticky" client clinging to a far AP, breaks calls mid-walk.

## Example
"The whole second floor crawled to a halt at 10:05." Using the method from Part 1:
1. **Identify:** what changed? A contractor added a small switch in a meeting room at 10:00.
2. **Theory:** a loop. Every link light on the floor switch is blinking solidly.
3. **Test:** `show interface` shows broadcast counts climbing by thousands per second; the meeting-room
   switch has two cables back to the floor switch. Confirmed.
4. **Plan and implement:** unplug one cable. Effect: the meeting room loses redundancy, acceptable.
5. **Verify:** traffic returns to normal. **Preventive:** enable STP everywhere, plus BPDU guard on
   desk ports so a rogue switch gets err-disabled instead of looping the floor.
6. **Document.**

## Practice
1. Every PC on a subnet works except new laptops, which get 169.254 addresses. Likely cause?
2. A PC can reach its local printer but not the internet. Its mask and IP are fine. What's wrong?
3. Which STP port state actually forwards frames and learns MACs?
4. Calls sound choppy, ping averages 40 ms but swings from 10 to 120 ms. Which metric is the problem?
5. Two APs sit on channels 1 and 3 in 2.4 GHz. What's the issue, and the fix?

*Answers:* DHCP pool exhaustion · incorrect (or missing) default gateway · forwarding · jitter ·
channel overlap; move them to non-overlapping channels such as 1 and 6

## Apply it
On your own network:
1. `ip route` shows your routing table and default route. Run `ip route get 1.1.1.1` and
   `ip route get 192.168.1.1` (use your own gateway): which used the default route, and which a local one?
2. `ping -c 50 192.168.1.1` over Wi-Fi from a far room, then near the router. Compare the min/avg/max/mdev
   line; `mdev` is a rough measure of jitter.
3. `nmcli dev wifi list` shows nearby networks, their channels and signal. Are your neighbours on
   overlapping 2.4 GHz channels with you? If so, move your router to 1, 6 or 11 in its admin page.

## Bridges
ACL logic (top-down, first match, implicit deny) is the same logic you'll write in firewall rules for
Security+. In OT, latency and jitter aren't comfort issues: control loops on industrial networks expect
replies within fixed time windows, and late packets can trip a process.

## Summary
- STP prevents loops: lowest bridge ID becomes root; roles are root, designated, blocked; states blocking → listening → learning → forwarding.
- Wrong VLAN, ACL order, missing routes or default route, pool exhaustion, wrong gateway/IP/mask and duplicate IPs each have a telltale symptom.
- Bandwidth is capacity, throughput is reality; the slowest link is the bottleneck.
- Latency = delay, jitter = variation in delay, packet loss = missing packets. Voice hates jitter.
- Wi-Fi: use 1/6/11 in 2.4 GHz, survey coverage, keep SSID/security consistent for roaming.
