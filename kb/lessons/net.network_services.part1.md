---
id: lesson.net_network_services.part1
topic: net.network_services
part: 1
title: "Dynamic addressing: DHCP and SLAAC"
est_minutes: 40
objectives: [cert.comptia_network_plus:3.4]
sources:
  - https://www.rfc-editor.org/rfc/rfc2131
  - https://www.rfc-editor.org/rfc/rfc2132
  - https://www.rfc-editor.org/rfc/rfc3046
  - https://www.rfc-editor.org/rfc/rfc4861
  - https://www.rfc-editor.org/rfc/rfc4862
  - https://www.rfc-editor.org/rfc/rfc8415
---

## Learn
A few quiet services make every network usable. When they break, *everything* looks broken. This part
covers the first one: how a device gets its address without anyone typing it in. (Part 2 covers DNS and
time.)

### DHCP: "here's your address" (RFC 2131, UDP 67/68)
A new device has no IP address, so it shouts for one. The server listens on UDP **67**, the client on
UDP **68**. The exchange is **DORA**:
1. **Discover:** the client broadcasts "any DHCP servers out there?"
2. **Offer:** a server offers an address.
3. **Request:** the client asks for that address (also broadcast, so other servers know their offers lost).
4. **Acknowledge:** the server confirms, and **leases** it for a set time.

If no server answers, the client falls back to a `169.254.x.x` (APIPA) address, which is your clue.

### The words you configure on a DHCP server
| Term | Meaning |
| --- | --- |
| **Scope** | The pool of addresses the server may hand out for one subnet, e.g. `192.168.1.100`–`192.168.1.200`, plus that subnet's settings. |
| **Exclusions** | Addresses inside the scope the server must never hand out, because something has them set by hand (a printer, a server). |
| **Reservations** | A fixed address for one device, tied to its MAC address. The device still uses DHCP, but always gets the same address. |
| **Lease time** | How long the client may keep the address. The client tries to renew at 50% of the lease (T1) and, failing that, at 87.5% (T2). |
| **Options** | Extra settings sent with the address. The common ones: **option 3** default gateway (router), **option 6** DNS servers, **option 15** domain name, **option 51** lease time (RFC 2132). |

Exclusion vs reservation trips people up. An **exclusion** says "never give this address to anyone".
A **reservation** says "give this address to this one MAC address, and only to it".

Lease time is a trade-off. Short leases free addresses quickly on a busy guest Wi-Fi where phones come and
go. Long leases mean less DHCP chatter on an office LAN where the same PCs sit all day. If the scope
runs out of free addresses, new devices get nothing (that's **address pool exhaustion**, a
troubleshooting topic in a later lesson).

### DHCP relay (IP helper)
DORA starts with a **broadcast**, and routers do not forward broadcasts. So one DHCP server can't serve
ten VLANs on its own. The fix is a **DHCP relay agent**: the router interface on each VLAN catches the
broadcast and forwards it as a **unicast** (a packet to one specific address) to the DHCP server. It fills
in the `giaddr` (gateway address) field so the server knows which scope to pick. On Cisco routers the
command is `ip helper-address <server-ip>`, which is why the exam says "relay/IP helper". Relays can also
add **option 82** (RFC 3046) to say which switch port the request came from.

Analogy from banking: the bank's central loan office (the DHCP server) doesn't take walk-ins at every
branch. Each branch teller (the relay) takes your request, writes the branch number on it (`giaddr`) and
sends it to head office, which replies with terms suitable for that branch.

### SLAAC: IPv6 addresses without a server (RFC 4862)
IPv6 can do something IPv4 can't: hosts can build their own address. **SLAAC** (stateless address
autoconfiguration) works like this:
1. The host makes a **link-local** address (`fe80::/64`) for itself and checks no one else has it
   (**duplicate address detection**, DAD).
2. It sends a **Router Solicitation** (ICMPv6 type 133) asking "any routers here?"
3. A router answers with a **Router Advertisement** (RA, ICMPv6 type 134, RFC 4861) carrying the network
   **prefix**, e.g. `2001:db8:1:1::/64`, and itself as the default gateway.
4. The host adds its own 64-bit **interface ID** (random, for privacy, on most modern systems) to the
   prefix, runs DAD again, and is online.

"Stateless" means no server keeps a list of who has which address. Flags in the RA tell hosts whether to
also use **DHCPv6** (RFC 8415): the **M** (managed) flag says "get your address from DHCPv6", the **O**
(other) flag says "use SLAAC for the address but get extras such as DNS from DHCPv6". RAs can also carry
DNS servers directly (the RDNSS option).

## Example
A small office has three VLANs and one DHCP server at `10.0.99.10`. The new VLAN 30 (`10.0.30.0/24`)
gets no addresses: every laptop shows `169.254.x.x`.
1. **Scope:** a scope for `10.0.30.0/24` exists, `10.0.30.50`–`10.0.30.250`, so the pool is fine.
2. **Options:** option 3 = `10.0.30.1`, option 6 = `10.0.99.10`. Fine.
3. **Path:** the server is on VLAN 99. The laptops' Discover broadcasts stop at the router. Its VLAN 30
   interface has no `ip helper-address 10.0.99.10`. Add it.
4. Retest: laptops now get `10.0.30.50` and up.
5. The printer at `10.0.30.60` (set by hand) now clashes with a laptop. Add an **exclusion** for `.60`,
   or better, delete the manual setting and make a **reservation** for the printer's MAC.

## Practice
1. Which DHCP message is sent by the server second in DORA?
2. A camera must always have `192.168.1.20`, but it only supports DHCP. Exclusion or reservation?
3. DHCP works on the server's own VLAN but not on any other. What's missing?
4. Which RA flag tells an IPv6 host to get its address from DHCPv6?
5. A client has a 24-hour lease. When does it first try to renew?

*Answers:* Acknowledge (Offer is the server's first) · reservation · a DHCP relay / `ip helper-address`
on the other VLANs' router interfaces · M (managed) · after 12 hours (50%, T1)

## Apply it
On your NixOS laptop and home router:
1. `journalctl -b | grep -i dhcp` (or `journalctl -u NetworkManager | grep -i dhcp`) shows your last
   lease: the address, the server and the lease time.
2. Watch DORA live: `nix-shell -p tcpdump --run 'sudo tcpdump -i any -n port 67 or port 68'`, then in
   another terminal reconnect Wi-Fi (`nmcli radio wifi off; nmcli radio wifi on`). Find all four messages.
3. Log in to your router's admin page and find its DHCP scope, lease time and any reservation settings.
   Reserve an address for one of your own devices.
4. `ip -6 addr` and `ip -6 route`: if you have a global IPv6 address and a default route via `fe80::...`,
   your router is sending RAs and you used SLAAC.

## Bridges
Rogue DHCP servers and DHCP starvation (exhausting the pool with fake MACs) are classic LAN attacks;
switches defend with **DHCP snooping**, which comes up again in Security+. In OT networks, PLCs usually
get reservations or static addresses, because a controller changing address can stop a production line.

## Summary
- DHCP hands out address, mask, gateway and DNS through DORA (UDP 67 server, 68 client). A 169.254 address means it failed.
- Scope = the pool; exclusion = never hand out; reservation = always this MAC; options carry gateway (3) and DNS (6).
- Routers block broadcasts, so other subnets need a relay (`ip helper-address`).
- SLAAC: IPv6 hosts build an address from the router's RA prefix; M and O flags point them to DHCPv6.
