---
id: lesson.net_routing_switching.part1
topic: net.routing_switching
part: 1
title: "Routing: static, dynamic and how a route is chosen"
est_minutes: 40
objectives: [cert.comptia_network_plus:2.1]
sources:
  - https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html
  - https://www.rfc-editor.org/rfc/rfc2328
  - https://www.rfc-editor.org/rfc/rfc4271
  - https://www.rfc-editor.org/rfc/rfc7868
  - https://www.rfc-editor.org/rfc/rfc2453
---

## Learn
Every router (and your PC) has a **routing table**: "to reach network X, send to next hop Y." When
nothing more specific matches, it uses the **default route** `0.0.0.0/0`, the "everything else" route.
On your PC, that next hop is the gateway.

### Static vs dynamic routing
- **Static routes** are typed in by hand. They're simple, predictable and use no bandwidth, but they
  don't adapt when a link fails. Good for small sites and for the default route to the ISP.
- **Dynamic routing protocols** let routers tell each other about networks and reroute around failures
  automatically. The cost is CPU, some bandwidth and more to secure.

### The three protocols on the exam
| Protocol | Type | Where it's used | Metric (how it scores paths) |
| --- | --- | --- | --- |
| **OSPF** (RFC 2328) | Link-state | Inside one organization | **Cost**, based on link bandwidth |
| **EIGRP** (RFC 7868) | Advanced distance-vector | Inside one organization, mostly Cisco networks | Bandwidth and delay (by default) |
| **BGP** (RFC 4271) | Path-vector | Between organizations; the internet | Path attributes, such as the list of networks (AS path) a route crossed |

- **Link-state** (OSPF): every router learns the whole map of the network and works out the shortest
  path itself, like everyone holding the same city map.
- **Distance-vector** (RIP, and EIGRP in an improved form): routers only hear "I can reach X at
  distance N" from their neighbours, like following road signs. EIGRP was Cisco-only for years; Cisco
  published it as an informational RFC in 2016. **RIP** (RFC 2453) just counts hops, max 15.
- **Path-vector** (BGP): each route carries the list of **autonomous systems** (AS: one organization's
  network, like an ISP or bank) it passed through. BGP is about policy ("prefer this ISP") more than speed.
  *eBGP* runs between organizations; *iBGP* runs inside one.

### Route selection: three tie-breakers, in order
A router may learn the same destination from several places. It decides like this:

1. **Prefix length (longest match) first.** The most specific route wins, whatever protocol it came
   from. To reach `10.1.2.9`, a route to `10.1.2.0/24` beats `10.0.0.0/8`, which beats `0.0.0.0/0`.
2. **Administrative distance (AD)** next, only between routes with the *same* prefix. AD is how much
   the router trusts the source. Lower is better. Cisco's defaults:

| Source | AD |
| --- | --- |
| Directly connected | 0 |
| Static route | 1 |
| eBGP | 20 |
| EIGRP (internal) | 90 |
| OSPF | 110 |
| RIP | 120 |
| EIGRP (external) | 170 |
| iBGP | 200 |
| Unknown / unusable | 255 (never installed) |

3. **Metric** last, only between routes from the *same* protocol. The lowest OSPF cost, EIGRP metric
   or RIP hop count wins. If metrics tie, many routers share the load across the equal paths.

**Analogy (banking):** picking a route is like picking which advice to follow about your money.
First, use the advice that's most specific to your exact situation (longest prefix). If two sources
give equally specific advice, trust the more reliable source: your own statement (connected) beats
your planner's note (static), which beats a forum post (RIP). Among posts from the same forum, take the
one with the best track record (metric).

A **floating static route** uses this on purpose: a backup static route given a *higher* AD (say 130)
than OSPF, so it only appears in the table if the OSPF route disappears.

## Example
A router has these routes to choose from for a packet to `172.16.5.20`:

| Route | Learned by | AD | Metric |
| --- | --- | --- | --- |
| 172.16.0.0/16 | static | 1 | 0 |
| 172.16.5.0/24 | OSPF | 110 | 20 |
| 172.16.5.0/24 | RIP | 120 | 2 |
| 0.0.0.0/0 | static | 1 | 0 |

1. **Prefix length:** all four match `172.16.5.20`, but the /24s are longest. The /16 and default lose,
   even though their AD is lower.
2. **AD:** between the two /24s, OSPF (110) beats RIP (120). The RIP route is not installed.
3. **Metric** isn't needed: there's only one OSPF /24 left. Traffic goes via the OSPF route.

## Practice
1. A static route and an OSPF route both point to `10.9.0.0/16`. Which goes in the table?
2. Routes to `10.9.0.0/16` (static) and `10.9.8.0/24` (OSPF). Which carries traffic to `10.9.8.1`?
3. Which protocol is path-vector and runs between ISPs?
4. What AD would you give a backup static route so OSPF is preferred while it's up?
5. Which routing protocol uses cost based on bandwidth and keeps a full map of the network?

*Answers:* the static route (AD 1 beats 110) · the OSPF /24 (longest prefix is checked before AD) ·
BGP · anything above 110, such as 130 (a floating static route) · OSPF.

## Apply it
Run `ip route` and find your default route. Then run `ip route get 1.1.1.1` and
`ip route get 192.168.1.1` (use an address on your own LAN) and compare which route each picks: the
local /24 is more specific than the default. Bonus: add a test route that you then remove,
`sudo ip route add 10.99.0.0/16 via <your gateway>`, check it with `ip route get 10.99.1.1`, and delete
it with `sudo ip route del 10.99.0.0/16`. (It vanishes on reboot anyway; NixOS keeps permanent routes
in `networking` config.) For OSPF and BGP hands-on, a simulator like GNS3 or Packet Tracer lets you
build three routers and watch them learn routes.

## Bridges
BGP hijacks, where someone announces a bank's or exchange's prefix, have diverted traffic and stolen
cryptocurrency; RPKI route signing is the defense, and it matters in FinTech security.

## Summary
- Static = by hand, predictable; dynamic = automatic, adapts to failures.
- OSPF: link-state, cost. EIGRP: advanced distance-vector, bandwidth and delay. BGP: path-vector, between organizations.
- Route selection: longest prefix first, then lowest AD, then lowest metric.
- Key ADs: connected 0, static 1, eBGP 20, EIGRP 90, OSPF 110, RIP 120, iBGP 200.
