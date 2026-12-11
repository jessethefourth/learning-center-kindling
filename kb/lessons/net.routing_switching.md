---
id: lesson.net_routing_switching
topic: net.routing_switching
title: "Routing and switching: VLANs, routes and NAT"
est_minutes: 45
sources:
  - https://www.ieee802.org/1/
  - https://www.rfc-editor.org/rfc/rfc3022
  - https://www.rfc-editor.org/rfc/rfc2328
  - https://www.rfc-editor.org/rfc/rfc4271
---

## Learn
### VLANs: several networks on one switch
A **VLAN** (virtual LAN, IEEE 802.1Q) splits one physical switch into separate layer-2 networks. Cameras
on VLAN 20 can't talk directly to office PCs on VLAN 10, even when they're plugged into the same switch.
It's like separate circuits in one panel: the same box, isolated loads.
- An **access port** belongs to one VLAN. That's what a PC or camera plugs into.
- A **trunk port** carries many VLANs between switches, or to a router. Each frame gets a small 802.1Q
  **tag** saying which VLAN it belongs to. VLAN IDs run from 1 to 4094.
- Traffic between VLANs must go through a **router** (or a layer-3 switch), where firewall rules can
  decide what's allowed. That's the security payoff: **segmentation**.

### Routing: how a packet finds its way
Every router (and your PC) has a **routing table**: "to reach network X, send to next hop Y." It picks
the **most specific match**, meaning the longest prefix. If nothing matches, it uses the **default
route** `0.0.0.0/0`, which is the "everything else" route. On your PC, that next hop is the gateway.
- **Static routes** are typed in by hand. They're simple and predictable, but they don't adapt when a
  link fails.
- **Dynamic routing protocols** let routers share routes and recover from failures automatically:
  - **OSPF** (RFC 2328) is a *link-state* protocol used inside an organization. Each router maps the
    whole network and picks the shortest path.
  - **BGP** (RFC 4271) is a *path-vector* protocol used between organizations. It's the internet's routing.
  - **RIP** is an old *distance-vector* protocol that counts hops. You'll mostly see it on exams.

### NAT: sharing one public address
Private addresses (10/8, 172.16/12, 192.168/16) aren't routed on the internet. **NAT** (RFC 3022) lets a
router swap a private source address for its public one on the way out, and swap it back on the way in.
**PAT** (port address translation, also called NAT overload) lets a whole house share one public IP by
tracking each connection by port number. Your home router does this.

## Example
Your PC is `192.168.1.50/24` and its gateway is `192.168.1.1`.
- Sending to `192.168.1.80`: that's on the same /24, so it goes straight there over layer 2. No router is needed.
- Sending to `93.184.215.14`: that's not local. The default route says to send it to `192.168.1.1`. The
  home router NATs it to its public address and forwards it to the ISP, and BGP between ISPs gets it
  the rest of the way.

## Practice
1. A camera and a PC are on different VLANs on the same switch. What has to happen for them to talk?
2. A routing table has `10.0.0.0/8` and `10.1.2.0/24`. Which one is used to reach `10.1.2.9`, and why?
3. What does `0.0.0.0/0` mean?
4. OSPF or BGP, for routing inside one company's campus?

*Answers:* traffic goes through a router or layer-3 switch, where rules can allow or block it · /24,
because the longest (most specific) prefix wins · the default route ("everything else") · OSPF.

## Apply it
Run `ip route` and find your default route and its gateway. Then run `ip route get 1.1.1.1` and
`ip route get 127.0.0.1` and compare which route each one uses. Finally, look at your home router's
admin page (if you can log in) for a NAT or "port forwarding" section. Note whether any ports are
forwarded in from the internet. Every forwarded port is an open door.

## Summary
- VLANs (802.1Q) split a switch into isolated networks. Access ports carry one VLAN; trunks carry many,
  with tags. Traffic between VLANs goes through a router, which is where segmentation is enforced.
- Routing uses the longest-prefix match, then the default route. Static routes are fixed. OSPF works
  inside an organization and BGP between them.
- NAT and PAT let many private addresses share one public address.
