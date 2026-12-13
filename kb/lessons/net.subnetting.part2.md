---
id: lesson.net_subnetting.part2
topic: net.subnetting
part: 2
title: "Subnetting, CIDR and VLSM"
est_minutes: 45
objectives: [cert.comptia_network_plus:1.7]
sources:
  - https://www.rfc-editor.org/rfc/rfc4632
  - https://www.rfc-editor.org/rfc/rfc950
  - https://www.rfc-editor.org/rfc/rfc3021
  - https://www.rfc-editor.org/rfc/rfc1918
---

## Learn
**Subnetting** means splitting one network into smaller ones. You do it to keep broadcasts contained,
to separate groups (staff, guests, cameras, servers) so a firewall can sit between them, and to avoid
wasting addresses. Think of a commercial kitchen: one big room works, but separate stations for raw
meat, pastry and plating keep cross-contamination down. Subnets are those stations.

**CIDR** (Classless Inter-Domain Routing, RFC 4632) is the rule that the network/host split can sit
at *any* bit, not just the class boundaries /8, /16 and /24. `/27` means 27 network bits and
32 − 27 = 5 host bits. CIDR also allows the reverse of subnetting, **summarization** (supernetting):
`192.168.0.0/24` and `192.168.1.0/24` can be advertised as one route, `192.168.0.0/23`.

**The one formula:** with *h* host bits, a subnet has 2^h addresses. Two are reserved: the first is
the **network address** (the subnet's name) and the last is the **broadcast address**. So:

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

(A /31 has 2 addresses and no broadcast; RFC 3021 allows it on point-to-point links between two
routers. A /32 is one single host.)

**How many subnets?** Each bit you borrow from the host part doubles the number of subnets:
borrowed bits *n* gives 2^n subnets. Splitting a /24 into /27s borrows 3 bits, so 2^3 = 8 subnets
of 32 addresses each.

**The shortcut: block size.** Find the **interesting octet** (the one where the mask is neither 255
nor 0). 256 minus that mask byte is the block size. For a /27 that's 256 − 224 = **32**, so subnets
start at .0, .32, .64, .96, .128, .160, .192, .224. To place an address, find the block it falls in.

Worked quickly: which subnet holds `192.168.10.77/27`? Block size 32; 77 sits between 64 and 95, so
network **192.168.10.64**, broadcast **192.168.10.95**, usable .65 to .94 (30 hosts, and 2^5 − 2 = 30
checks out).

The interesting octet isn't always the last one. For `/20` the mask is `255.255.240.0`, so the third
octet is interesting and the block size is 256 − 240 = 16 *in the third octet*: `172.16.0.0/20`,
`172.16.16.0/20`, `172.16.32.0/20`, and so on. Each holds 2^12 = 4,096 addresses (4,094 usable).

**VLSM** (Variable Length Subnet Masking) means the subnets cut from one block don't all have to be
the same size. A /30 for a two-router link and a /25 for a big office can come from the same /24.
Fixed-size subnets would waste hundreds of addresses on small links. The VLSM method:
1. List every subnet needed with its host count.
2. Sort **largest first**.
3. For each, pick the smallest prefix whose usable count fits (remember the − 2).
4. Assign from the start of the block, each subnet beginning right where the last one ended. Going
   largest first guarantees every subnet starts on a valid boundary for its size.
5. Record network, usable range and broadcast, and note what's left for growth.

## Example
You have `192.168.50.0/24` for a small office: **Sales 100 hosts, Engineering 50, Management 20,
and two router-to-router WAN links with 2 hosts each.** Plan it with VLSM.

1. **Sort largest first:** Sales 100, Engineering 50, Management 20, WAN A 2, WAN B 2.
2. **Pick sizes:**
   - Sales 100: /26 gives 62 (too few), /25 gives 126. Use **/25** (128 addresses).
   - Engineering 50: /27 gives 30 (too few), /26 gives 62. Use **/26** (64).
   - Management 20: /28 gives 14 (too few), /27 gives 30. Use **/27** (32).
   - Each WAN link 2: /30 gives exactly 2. Use **/30** (4).
3. **Assign in order:**

| Subnet | Network | Usable range | Broadcast |
| --- | --- | --- | --- |
| Sales | 192.168.50.0/25 | .1 - .126 | .127 |
| Engineering | 192.168.50.128/26 | .129 - .190 | .191 |
| Management | 192.168.50.192/27 | .193 - .222 | .223 |
| WAN A | 192.168.50.224/30 | .225 - .226 | .227 |
| WAN B | 192.168.50.228/30 | .229 - .230 | .231 |

4. **Check the arithmetic:** 0 + 128 = 128, 128 + 64 = 192, 192 + 32 = 224, 224 + 4 = 228,
   228 + 4 = 232. Each start is a multiple of its own block size (128, 64, 32, 4), so every boundary
   is valid.
5. **What's left:** .232 to .255 (24 addresses), usable later as `192.168.50.232/29` and
   `192.168.50.240/28`.

With fixed /25s you could only have made two subnets. VLSM fit five and kept room to grow.

## Practice
1. How many usable hosts are in a /28?
2. What's the mask for a /26?
3. Network and broadcast of `10.1.1.200/29`?
4. You need at least 50 hosts in one subnet. What's the smallest prefix that fits?
5. You split `172.16.0.0/16` into /20s. How many subnets do you get, and what is the second one?

*Answers:* 14 · 255.255.255.192 · block size 8 and 200 = 25 × 8, so network 10.1.1.200 and broadcast 10.1.1.207 · /26 (62 usable; a /27 only has 30) · 4 bits borrowed so 2^4 = 16 subnets; the second is 172.16.16.0/20.

## Apply it
Plan your home lab on paper. Take `10.10.0.0/24` and give it, with VLSM: a lab-servers subnet
for 40 hosts, a "victim VMs" subnet for 12 hosts, a management subnet for 5 hosts, and a /30 link
between two virtual routers. Write network, usable range and broadcast for each, largest first.
Then check every line with a calculator: `nix shell nixpkgs#ipcalc`, then `ipcalc 10.10.0.0/26`
(and so on). Finally run `ip -4 addr` and `ip route` and work out the network and broadcast of your
real home subnet by hand.

## Bridges
Subnet boundaries are where security controls live: PCI DSS scoping depends on segmenting the
cardholder-data network from everything else, and OT networks are split into zones so a compromised
office PC can't reach a plant controller. Electricians do the same thing with panels and branch
circuits: one fault shouldn't take down the whole building.

## Summary
- CIDR lets the prefix be any length; summarization merges neighbors (two /24s into a /23).
- Usable hosts = 2^h − 2; subnets = 2^(borrowed bits); block size = 256 − the interesting mask byte.
- Find the block an address falls in to get its network and broadcast.
- VLSM: sort largest first, pick the smallest prefix that fits, assign back to back, check boundaries.
