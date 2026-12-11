---
id: lesson.net_subnetting
topic: net.subnetting
title: "IP addressing, subnetting and CIDR"
est_minutes: 45
sources:
  - https://www.rfc-editor.org/rfc/rfc791
  - https://www.rfc-editor.org/rfc/rfc4632
  - https://www.rfc-editor.org/rfc/rfc1918
  - https://www.rfc-editor.org/rfc/rfc3927
  - https://www.rfc-editor.org/rfc/rfc4291
---

## Learn
An IPv4 address is 32 bits, written as four bytes: `192.168.1.77`. Every address has two parts. The
**network** part says which street. The **host** part says which house on that street.

**CIDR notation** (RFC 4632) says how many bits belong to the network: `/24` means the first 24 bits
are network and the remaining 8 are hosts. The **subnet mask** says the same thing in dotted form: 24
ones, then zeros, gives `255.255.255.0`.

**The one formula:** with *h* host bits, a subnet has 2^h addresses. Two of them are reserved: the first
is the **network address** and the last is the **broadcast address**. So:

> usable hosts = 2^h − 2

| CIDR | Mask | Host bits | Addresses | Usable |
| --- | --- | --- | --- | --- |
| /24 | 255.255.255.0 | 8 | 256 | 254 |
| /25 | 255.255.255.128 | 7 | 128 | 126 |
| /26 | 255.255.255.192 | 6 | 64 | 62 |
| /27 | 255.255.255.224 | 5 | 32 | 30 |
| /28 | 255.255.255.240 | 4 | 16 | 14 |
| /29 | 255.255.255.248 | 3 | 8 | 6 |
| /30 | 255.255.255.252 | 2 | 4 | 2 |

**The shortcut: block size.** 256 minus the interesting mask byte gives the block size. For a /27 that's
256 − 224 = **32**, so the subnets start at 0, 32, 64, 96, 128 and so on. To place an address, find the
block it falls in.

**Special ranges to recognize:**
- **Private** addresses, not routed on the internet (RFC 1918): `10.0.0.0/8`, `172.16.0.0/12` and `192.168.0.0/16`.
- **Link-local (APIPA)** `169.254.0.0/16` (RFC 3927): what a machine gives itself when DHCP fails. Seeing
  one is a troubleshooting clue.
- **Loopback** `127.0.0.0/8`: "this machine". Kindling lives on `127.0.0.1`.

**IPv6** (RFC 4291) is 128 bits, written as eight groups of hex digits: `2001:0db8:0000:0000:0000:0000:0000:0001`.
- Leading zeros in a group can be dropped.
- One run of all-zero groups can be replaced with `::`, so that address becomes `2001:db8::1`.
- Most LANs are `/64`. Addresses starting `fe80::` are link-local, and `::1` is loopback.

## Example
Which subnet is `192.168.10.77/27` in?
1. A /27 has block size 32. The blocks are .0, .32, .64, .96...
2. 77 falls between 64 and 95, so the **network is 192.168.10.64**.
3. **Broadcast** is the last address in the block: **192.168.10.95**.
4. **Usable hosts** are .65 to .94, which is 30 addresses, and 2^5 − 2 = 30 checks out.

## Practice
1. How many usable hosts are in a /28?
2. What's the mask for a /26?
3. Network and broadcast of `10.1.1.200/29`?
4. You need at least 50 hosts in one subnet. What's the smallest prefix that fits?
5. Shorten `fe80:0000:0000:0000:0a1b:0000:0000:0001`.

*Answers:* 14 · 255.255.255.192 · block size 8, so network 10.1.1.200 and broadcast 10.1.1.207 ·
/26 (62 usable; a /27 only has 30) · `fe80::a1b:0:0:1` (only one `::` is allowed).

## Apply it
Run `ip -4 addr` and `ip -6 addr`. For your IPv4 address, work out the network, broadcast and usable
range by hand from its `/` number. Check the network part against `ip route`. Then find your IPv6
`fe80::` link-local address and say why every interface has one.

## Summary
- Usable hosts = 2^h − 2. Block size = 256 − the mask byte.
- Private ranges are 10/8, 172.16/12 and 192.168/16. A 169.254 address means DHCP failed. 127/8 is loopback.
- IPv6 is 128 bits in hex. `::` replaces one run of zeros. LANs are usually /64.
