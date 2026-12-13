---
id: lesson.net_subnetting.part1
topic: net.subnetting
part: 1
title: "IPv4 addresses: binary, classes and special ranges"
est_minutes: 40
objectives: [cert.comptia_network_plus:1.7]
sources:
  - https://www.rfc-editor.org/rfc/rfc791
  - https://www.rfc-editor.org/rfc/rfc1918
  - https://www.rfc-editor.org/rfc/rfc3927
  - https://www.rfc-editor.org/rfc/rfc1122
  - https://www.rfc-editor.org/rfc/rfc6890
  - https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml
---

## Learn
An IPv4 address (RFC 791) is **32 bits**, written as four bytes in decimal separated by dots:
`192.168.1.77`. Each byte is called an **octet** (8 bits) and can hold 0 to 255. Every address has
two parts. The **network** part says which street. The **host** part says which house on that
street. Routers only care about the street; the last hop cares about the house.

**Binary in one table.** Subnetting is easy once binary is easy, and there are only eight place
values to remember. Each bit in an octet is worth double the one to its right:

| Bit value | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 192 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 168 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 77 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 |

To convert decimal to binary, walk left to right: if the place value fits into what's left, write 1
and subtract it; otherwise write 0. For 77: 64 fits (13 left), 32 no, 16 no, 8 fits (5 left), 4 fits
(1 left), 2 no, 1 fits. So 77 = `01001101`. To go back, add up the place values under the 1s. It's
the same as making change at a till: largest bill first, then smaller ones.

**Which bits are the network?** A **subnet mask** marks them: 1s for network bits, 0s for host bits.
`255.255.255.0` is 24 ones then 8 zeros, so the first three octets are the network. **CIDR notation**
writes the same thing as a slash and a count: `/24`. Part 2 turns this into real subnetting.

**IPv4 address classes.** Before 1993, the first few bits of an address fixed how big its network
was. This **classful** system is obsolete (CIDR replaced it), but the exam still asks, and the
**default masks** still show up in tools and old configs.

| Class | First bits | First octet | Default mask | Used for |
| --- | --- | --- | --- | --- |
| A | 0 | 1-126 | 255.0.0.0 (/8) | Huge networks: about 16.7 million hosts each |
| B | 10 | 128-191 | 255.255.0.0 (/16) | Medium: 65,534 hosts each |
| C | 110 | 192-223 | 255.255.255.0 (/24) | Small: 254 hosts each |
| D | 1110 | 224-239 | none | **Multicast** groups |
| E | 1111 | 240-255 | none | Experimental / reserved |

The first octet 0 means "this network" and 127 is loopback, which is why Class A hosts run 1-126.
Trick for remembering: the leading-bit patterns are 0, 10, 110, 1110, 1111, one more 1 each time.

**Public vs private.** A **public** address is unique on the whole internet and is routed there. A
**private** address (RFC 1918) can be reused inside any organization, is never routed on the
internet, and reaches the outside through **NAT** (network address translation, usually done by your
router). The three private blocks:

| Block | Range | In class terms |
| --- | --- | --- |
| `10.0.0.0/8` | 10.0.0.0 - 10.255.255.255 | One Class A network |
| `172.16.0.0/12` | 172.16.0.0 - 172.31.255.255 | 16 Class B networks |
| `192.168.0.0/16` | 192.168.0.0 - 192.168.255.255 | 256 Class C networks |

The `172.16.0.0/12` block is the one people get wrong: 172.15.x.x and 172.32.x.x are **public**.

**Other special addresses to recognize:**
- **APIPA** (Automatic Private IP Addressing), `169.254.0.0/16` (RFC 3927, also called IPv4
  link-local): a machine gives itself one when it asks DHCP for an address and gets no answer. It can
  talk to neighbors on the same link but not beyond the router. Seeing one is a troubleshooting clue:
  "DHCP failed".
- **Loopback / localhost**, `127.0.0.0/8`: "this machine". Traffic never leaves the computer.
  `localhost` usually resolves to `127.0.0.1`. Kindling lives there.
- **Limited broadcast**, `255.255.255.255`: "everyone on this local network".

## Example
Classify `172.20.5.9` fully, as you would on a ticket.
1. **Binary:** 172 = 128 + 32 + 8 + 4 = `10101100`. 20 = 16 + 4 = `00010100`. 5 = `00000101`.
   9 = `00001001`. Full address: `10101100.00010100.00000101.00001001`.
2. **Class:** the first bits are `10`, and 172 is in 128-191, so **Class B**, default mask
   `255.255.0.0` (/16).
3. **Public or private:** 172.20 is between 172.16 and 172.31, so it's inside `172.16.0.0/12`:
   **private** (RFC 1918). It needs NAT to reach the internet.
4. **Special?** Not 127 (loopback), not 169.254 (APIPA), not 224-239 (multicast). It's an ordinary
   private host address.

## Practice
1. Convert 200 to 8-bit binary.
2. Convert `10110000` to decimal.
3. What class is `130.5.1.1`, and is it public or private?
4. Is `172.32.1.1` private?
5. A laptop has `169.254.10.20` and `224.0.0.5` appears in a packet capture. Name each.

*Answers:* `11001000` (128 + 64 + 8) · 176 (128 + 32 + 16) · Class B, public · no, the private block ends at 172.31.255.255 · APIPA (DHCP failed); Class D multicast.

## Apply it
Run `ip -4 addr` and write your laptop's IPv4 address in binary by hand, octet by octet. Say which
class its first octet falls in, whether it's RFC 1918 private, and what the `/` number after it
means. Then run `ip route | grep default` to find your router, and check its address the same way.
Finally `ping -c 2 127.0.0.1` and notice the replies come back instantly: loopback never touches the
network card.

## Bridges
Security alerts constantly hinge on this: a login to an online banking portal from an RFC 1918 address
means it came from inside the network, while a public address means the internet. In OT networks,
APIPA addresses on a controller often mean a device lost its DHCP server and silently dropped off the
control network.

## Summary
- IPv4 is 32 bits in four octets; place values are 128, 64, 32, 16, 8, 4, 2, 1.
- Classes by first octet: A 1-126, B 128-191, C 192-223, D 224-239 (multicast), E 240-255 (experimental). Classful is obsolete but tested.
- Private (RFC 1918): 10/8, 172.16/12 (to 172.31), 192.168/16; they reach the internet through NAT.
- 169.254/16 is APIPA (DHCP failed); 127/8 is loopback (localhost).
