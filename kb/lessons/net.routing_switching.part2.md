---
id: lesson.net_routing_switching.part2
topic: net.routing_switching
part: 2
title: "NAT, PAT, gateway redundancy and subinterfaces"
est_minutes: 40
objectives: [cert.comptia_network_plus:2.1]
sources:
  - https://www.rfc-editor.org/rfc/rfc3022
  - https://www.rfc-editor.org/rfc/rfc1918
  - https://www.rfc-editor.org/rfc/rfc9568
  - https://www.rfc-editor.org/rfc/rfc2281
  - https://www.ieee802.org/1/pages/802.1Q.html
---

## Learn
### NAT: swapping addresses at the border
Private addresses (10/8, 172.16/12, 192.168/16, RFC 1918) aren't routed on the internet. **NAT**
(network address translation, RFC 3022) lets a router rewrite addresses as packets cross it, and keep
a **translation table** so replies can be swapped back.

| Kind | Mapping | Typical use |
| --- | --- | --- |
| **Static NAT** | One private ↔ one public, permanently | A server that must be reachable from the internet |
| **Dynamic NAT** | Private addresses borrow from a *pool* of public ones | Rare now; runs out when the pool is used up |
| **PAT** (port address translation, "NAT overload") | Many private → *one* public, told apart by port number | Every home router and most offices |

**How PAT keeps track:** your laptop `192.168.1.50:51000` and your phone `192.168.1.60:51000` both
browse the web. The router sends them out as `203.0.113.7:40001` and `203.0.113.7:40002`. When replies
come back to port 40001, the table says "that's the laptop". **Port forwarding** is a manual static
entry that sends inbound traffic on one public port to one inside host.

NAT hides inside addresses, but it is *not* a firewall rule set. It just happens that unsolicited
inbound traffic has no table entry, so it's dropped.

### FHRP: no single point of failure for the gateway
Every PC has exactly one default gateway configured. If that router dies, the whole subnet is cut off,
even if a second router sits right beside it. A **first hop redundancy protocol (FHRP)** makes two or
more routers share one **virtual IP (VIP)** and a virtual MAC address. PCs use the VIP as their
gateway. One router is **active** and answers for the VIP; the other is **standby**. They send each
other hello messages, and if the active one goes quiet, the standby takes over the VIP within seconds.
PCs never notice, because their gateway address didn't change.

| FHRP | Who makes it | Notes |
| --- | --- | --- |
| **HSRP** | Cisco (RFC 2281 describes it) | Active/standby |
| **VRRP** (RFC 9568) | Open standard | Active/backup (older docs say "master"); works across vendors |
| **GLBP** | Cisco | Also shares the load between routers |

The term **VIP** also appears with load balancers: clients connect to one virtual IP, and the load
balancer spreads them across real servers behind it. Same idea: an address that isn't tied to one box.

### Subinterfaces: one port, many networks
A **subinterface** is a logical interface carved out of one physical router port, each with its own IP
address and VLAN. The classic use is **router on a stick**: one router port connects to a switch trunk
carrying several VLANs, and each subinterface handles one VLAN, tagged with 802.1Q:

```
interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
```

`.10` and `.20` are just labels; the `encapsulation dot1Q` line binds each one to a VLAN tag. Now the
router is the gateway for both VLANs over a single cable, and it routes (and filters) traffic between
them. Part 3 covers VLANs and tagging in detail.

**Analogy (IT support):** the FHRP VIP is like a help desk phone number. Callers always dial the same
number; whichever technician is on shift picks it up. NAT is the company switchboard: outsiders see one
main number, and extensions (ports) route calls to the right desk.

## Example
An office has 40 PCs on `10.0.0.0/24`, two routers and one public IP `198.51.100.10`.
1. Router A is `10.0.0.2`, Router B is `10.0.0.3`. They run **VRRP** sharing the **VIP** `10.0.0.1`.
   Router A has higher priority, so it is the active router.
2. DHCP hands every PC the gateway `10.0.0.1`.
3. A PC at `10.0.0.25` opens a web page. Router A **PATs** it: source becomes `198.51.100.10:40123`,
   recorded in its table.
4. Router A's power supply fails. Router B stops hearing hellos, becomes active and answers for
   `10.0.0.1`. PCs keep the same gateway setting. Open connections may need to restart, because the
   NAT table lived in Router A (stateful failover features exist to fix that).

## Practice
1. Which NAT type lets a whole house share one public IP?
2. What do PCs use as their default gateway in an FHRP setup?
3. Which FHRP is an open standard?
4. You need one public address permanently mapped to an inside web server. Which NAT type?
5. What command line binds subinterface `Gi0/0.30` to VLAN 30 on a Cisco router?

*Answers:* PAT (NAT overload) · the virtual IP (VIP) · VRRP · static NAT (or a port forward for just one port) · `encapsulation dot1Q 30`.

## Apply it
Log in to your home router's admin page. Find the WAN (public) address it shows, then on your laptop
run `curl -4 https://ifconfig.me` (or open a "what is my IP" page) and compare. If they match, your
router does the PAT. If the router's WAN address is in `100.64.0.0/10` or is private, your ISP is doing
another layer of NAT (carrier-grade NAT). Then open the port-forwarding page and remove any forward you
don't recognise.

## Bridges
In OT security, NAT is often used to hide identically numbered machines on many production lines, and
FHRP keeps a plant's control network gateway alive when one router fails.

## Summary
- Static NAT = 1:1, dynamic NAT = pool, PAT = many to one by port. Port forwarding is a static inbound entry.
- NAT hides addresses but isn't a firewall policy.
- FHRP (HSRP, VRRP, GLBP) lets routers share a virtual IP so the gateway survives a failure.
- A VIP is an address not tied to one box: used by FHRPs and load balancers.
- Subinterfaces split one router port into several logical ones, each tagged for a VLAN (router on a stick).
