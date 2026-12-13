---
id: lesson.net_subnetting.part3
topic: net.subnetting
part: 3
title: "IPv6 addressing and living alongside IPv4"
est_minutes: 40
objectives: [cert.comptia_network_plus:1.8]
sources:
  - https://www.rfc-editor.org/rfc/rfc4291
  - https://www.rfc-editor.org/rfc/rfc5952
  - https://www.rfc-editor.org/rfc/rfc4193
  - https://www.rfc-editor.org/rfc/rfc3849
  - https://www.rfc-editor.org/rfc/rfc4862
  - https://www.rfc-editor.org/rfc/rfc4213
  - https://www.rfc-editor.org/rfc/rfc6146
  - https://www.rfc-editor.org/rfc/rfc6147
  - https://www.rfc-editor.org/rfc/rfc6052
  - https://www.rfc-editor.org/rfc/rfc6598
  - https://www.iana.org/assignments/ipv6-address-space/ipv6-address-space.xhtml
  - https://www.nro.net/ipv4-free-pool-depleted/
---

## Learn
**Why IPv6 exists: address exhaustion.** IPv4 has 2^32, about 4.3 billion, addresses: fewer than
the number of people on Earth, never mind their phones, TVs and thermostats. IANA handed out its last
free blocks of IPv4 to the regional registries in February 2011. Networks stretched IPv4 with three
**mitigations**:
- **CIDR** (Part 2): stop wasting addresses on oversized classful networks.
- **NAT / PAT** (port address translation): a whole home or office shares one public address, with
  RFC 1918 addresses inside. Some ISPs add a second layer, **CGNAT** (carrier-grade NAT), using the
  shared range `100.64.0.0/10` (RFC 6598).
- **IPv6**: the real fix. 128 bits gives 2^128, about 3.4 × 10^38 addresses.

NAT works but breaks "every device can reach every other device", complicates VoIP and gaming, and
hides who did what in logs. IPv6 removes the need for it.

**Notation (RFC 4291, RFC 5952).** 128 bits are written as **eight groups of four hex digits**
(each group is 16 bits, sometimes called a **hextet**), separated by colons:
`2001:0db8:0000:0000:0001:0000:0000:00ab`. Two shortening rules:
1. Drop **leading zeros** in any group: `0db8` becomes `db8`, `00ab` becomes `ab`, `0000` becomes `0`.
2. Replace **one** run of consecutive all-zero groups with `::`. Only once per address, or a reader
   couldn't tell how many zeros each `::` hides. If two runs tie, compress the first; if one is longer,
   compress the longer one.

Hex is base 16: digits 0-9 then a-f (a = 10 ... f = 15). Each hex digit is exactly 4 bits, so one
group is 16 bits.

**Prefix and interface ID.** IPv6 uses CIDR-style prefixes. On almost every LAN the split is fixed:
the first **64 bits** are the network (**prefix**) and the last 64 are the **interface ID** (the host
part). An ISP typically delegates a bigger block, such as a /56 or /48, that you carve into /64s.
Hosts can build their own address with **SLAAC** (stateless address autoconfiguration, RFC 4862):
they hear the prefix from the router and make up the interface ID, either from the MAC address
(**EUI-64**: split the MAC, insert `ff:fe` in the middle, flip one bit) or, on most modern systems,
randomly for privacy. DHCPv6 is the other option.

**Address types:**

| Type | Prefix / example | What it is | IPv4 cousin |
| --- | --- | --- | --- |
| **Global unicast** | `2000::/3` (starts 2 or 3) | Public, routable on the internet | Public address |
| **Unique local** | `fc00::/7`, in practice `fd00::/8` | Private, not routed on the internet (RFC 4193) | RFC 1918 |
| **Link-local** | `fe80::/10` | Valid only on this link; every IPv6 interface has one | APIPA 169.254 |
| **Loopback** | `::1` | This machine | 127.0.0.1 |
| **Unspecified** | `::` | "No address yet" | 0.0.0.0 |
| **Multicast** | `ff00::/8`, e.g. `ff02::1` all nodes, `ff02::2` all routers | One-to-group | Class D |
| **Anycast** | No special prefix | A unicast address assigned to several devices; nearest answers | (Same idea) |
| **Documentation** | `2001:db8::/32` | For examples and books only (RFC 3849) | 192.0.2.0/24 |

There is **no broadcast** in IPv6. Jobs that used broadcast, such as ARP, are done with multicast
(Neighbor Discovery). Link-local addresses are not a failure sign the way APIPA is: they are always
there, and routers use them to talk to neighbors.

**Compatibility requirements.** The internet can't switch overnight, so IPv4 and IPv6 must coexist.
Three approaches:
- **Dual stack** (RFC 4213): devices and routers run IPv4 and IPv6 side by side, each with its own
  addresses. The host prefers IPv6 when the destination has it. Simplest and most common, but you now
  manage and secure two networks (two sets of firewall rules).
- **Tunneling:** wrap IPv6 packets inside IPv4 packets to cross a part of the network that only
  speaks IPv4 (or the reverse). Examples: **6in4** (IPv6 inside IPv4, IP protocol 41), **6to4**
  (automatic, now deprecated), **Teredo** (IPv6 inside UDP so it gets through NAT) and **ISATAP**.
  Tunnels can slip past firewalls that only inspect IPv4, so security teams watch for them.
- **NAT64** (RFC 6146): a translator lets **IPv6-only** clients reach **IPv4-only** servers. It
  works with **DNS64** (RFC 6147): when a name has only an IPv4 (A) record, DNS64 invents an IPv6
  (AAAA) answer by putting the IPv4 address inside the prefix `64:ff9b::/96` (RFC 6052). The client
  sends IPv6 to that address, and the NAT64 gateway translates it to IPv4. Many mobile carriers run
  IPv6-only phones this way.

It's like a bank handling two currencies: dual stack keeps both in the till, tunneling carries one
currency inside an envelope of the other, and NAT64 is the exchange desk.

## Example
Shorten, expand and classify like the exam does.
1. **Shorten** `2001:0db8:0000:0000:0001:0000:0000:00ab`.
   - Drop leading zeros: `2001:db8:0:0:1:0:0:ab`.
   - Two zero runs, each two groups long. They tie, so compress the first:
     **`2001:db8::1:0:0:ab`**.
2. **Expand** `2001:db8::5` back to full form.
   - Count the groups shown: `2001`, `db8`, `5` = 3. So `::` hides 8 − 3 = 5 zero groups.
   - Pad each to four digits: **`2001:0db8:0000:0000:0000:0000:0000:0005`**.
3. **Classify:** it starts with `2001:db8`, so it's the documentation range (a global-unicast-style
   address reserved for examples, never seen on the real internet).
4. **NAT64:** an IPv6-only phone looks up a site whose only address is `192.0.2.33`. Convert each
   octet to hex: 192 = c0, 0 = 00, 2 = 02, 33 = 21, giving `c000:0221`. DNS64 answers
   **`64:ff9b::c000:221`**, and the NAT64 gateway translates the traffic to `192.0.2.33`.

## Practice
1. Shorten `fe80:0000:0000:0000:0a1b:0000:0000:0001`. What type of address is it?
2. Why is `2001::1::5` invalid?
3. Name the type: `fd12:3456:789a::1`, `ff02::1`, `2600:1f18::10`, `::1`.
4. An IPv6-only network must reach an IPv4-only website. Which two technologies make it work?
5. Name three ways networks have slowed IPv4 exhaustion.

*Answers:* `fe80::a1b:0:0:1`, link-local (only the longer zero run, the first one, becomes `::`) · two `::` make the number of hidden zero groups ambiguous · unique local, multicast (all nodes), global unicast, loopback · NAT64 with DNS64 · CIDR, NAT/PAT (including CGNAT) and IPv6.

## Apply it
Run `ip -6 addr`. Find your `fe80::` link-local address and note it has `scope link`; if your ISP
gives IPv6, you'll also see `scope global` addresses (possibly several marked `temporary`, the
privacy addresses). Run `ip -6 route` to see your /64 prefix and the default route via an `fe80::`
router address. Then test dual stack: `dig AAAA nixos.org +short` and `dig A nixos.org +short`, then
`curl -6 -sI https://nixos.org` and `curl -4 -sI https://nixos.org`. If the `-6` one fails, your
network is IPv4-only; check the router admin page for an IPv6 setting. Finally,
`ping -6 -c 2 ff02::1%<your-interface>` lists the devices on your own LAN that answer the all-nodes
multicast group.

## Bridges
IPv6 is a classic security blind spot: if a firewall only has IPv4 rules but hosts have working IPv6
(dual stack), traffic can walk around it, and an unexpected tunnel can do the same. Banks and
payment networks that run dual stack must apply every control twice.

## Summary
- IPv4 ran out (IANA's free pool, 2011); CIDR, NAT/PAT and CGNAT stretched it, IPv6 (128 bits) fixes it.
- Write IPv6 as eight hex groups; drop leading zeros and replace one zero run with `::`.
- LANs are /64. Types: global 2000::/3, unique local fd00::/8, link-local fe80::/10, loopback ::1, multicast ff00::/8, anycast; no broadcast.
- Coexistence: dual stack (both at once), tunneling (one inside the other), NAT64 with DNS64 (translation via 64:ff9b::/96).
