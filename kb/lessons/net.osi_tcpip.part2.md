---
id: lesson.net_osi_tcpip.part2
topic: net.osi_tcpip
part: 2
title: "IP protocol types and traffic types"
est_minutes: 40
objectives: [cert.comptia_network_plus:1.4]
sources:
  - https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml
  - https://www.rfc-editor.org/rfc/rfc792
  - https://www.rfc-editor.org/rfc/rfc9293
  - https://www.rfc-editor.org/rfc/rfc768
  - https://www.rfc-editor.org/rfc/rfc2784
  - https://www.rfc-editor.org/rfc/rfc4301
  - https://www.rfc-editor.org/rfc/rfc4302
  - https://www.rfc-editor.org/rfc/rfc4303
  - https://www.rfc-editor.org/rfc/rfc7296
  - https://www.rfc-editor.org/rfc/rfc3948
  - https://www.rfc-editor.org/rfc/rfc4291
  - https://www.rfc-editor.org/rfc/rfc4786
---

## Learn
Every IP packet header has a **Protocol** field (called "Next Header" in IPv6) that says what is
inside the packet. IANA assigns the numbers. These are the **IP types** on the exam:

| Protocol | IP protocol number | One-line job |
| --- | --- | --- |
| ICMP | 1 | Error and status messages for IP (ping, unreachable) |
| TCP | 6 | Reliable, ordered, connection-based delivery |
| UDP | 17 | Fast, connectionless delivery with no guarantees |
| GRE | 47 | Wraps one packet inside another (a tunnel) |
| ESP (IPSec) | 50 | Encrypts and authenticates the payload |
| AH (IPSec) | 51 | Authenticates, but does **not** encrypt |

Note these are *protocol* numbers, not ports. Ports live inside TCP and UDP. ICMP, GRE, ESP and AH
have no ports at all, which matters when you write firewall rules.

**ICMP** (Internet Control Message Protocol, RFC 792) is IP's messenger. It carries `ping` (echo
request and echo reply), "destination unreachable" and "time exceeded", which `traceroute` relies
on. It sits at layer 3 alongside IP. Blocking all ICMP breaks troubleshooting and some path
features, so firewalls usually allow the useful types and limit the rest.

**TCP** (Transmission Control Protocol, RFC 9293) is **connection-oriented**: before any data moves,
the two sides agree to talk with the **three-way handshake**:
1. Client sends **SYN** ("synchronize: here is my starting sequence number").
2. Server answers **SYN-ACK** ("got it, here is mine").
3. Client sends **ACK** ("got yours"). Now data flows.

Then TCP makes delivery **reliable**: it numbers every byte (**sequence numbers**), the receiver
sends **acknowledgments**, and anything not acknowledged in time is **retransmitted**. It also puts
data back in order and slows down when the network is congested (**flow control** and **congestion
control**). A connection ends politely with **FIN** messages, or abruptly with **RST** (reset).
Used by web, email, SSH and file transfer, where every byte must arrive.

**UDP** (User Datagram Protocol, RFC 768) is **connectionless**: no handshake, no acknowledgments,
no resends, no ordering. Its header is only 8 bytes. That makes it fast and light. Used by DNS
lookups, DHCP, NTP, voice, video and games, where a late answer is as bad as none, or where the
application handles retries itself.

Banking analogy: TCP is a certified letter with a signed receipt, and the bank resends if no receipt
comes back. UDP is a text alert: cheap and instant, and if one is lost, the next one will do.

**GRE** (Generic Routing Encapsulation, RFC 2784) builds a **tunnel**: it puts a whole packet inside
a new IP packet so two distant routers act as if they were directly linked. GRE can carry things
plain IPsec tunnels historically could not, such as multicast and routing protocol traffic. GRE
**does not encrypt**. For privacy it is often run inside IPSec ("GRE over IPSec").

**IPSec** (Internet Protocol Security, RFC 4301) is a framework that protects IP traffic at layer 3,
so every application above it benefits without changes. It is the classic **site-to-site VPN**
(virtual private network). Three parts to know:
- **AH** (Authentication Header, RFC 4302): proves who sent the packet and that it was not changed
  (**integrity** and **authentication**). **No encryption.** Because it also protects parts of the
  outer IP header, it breaks when NAT rewrites addresses.
- **ESP** (Encapsulating Security Payload, RFC 4303): **encrypts** the payload for confidentiality
  and can also provide integrity and authentication. This is what almost every VPN uses.
- **IKE** (Internet Key Exchange, IKEv2 in RFC 7296): the negotiation step. The peers authenticate
  each other and agree on keys and algorithms, creating **security associations** (SAs, the agreed
  settings for one direction of traffic). IKE runs on **UDP 500**, and on **UDP 4500** when NAT is
  in the path (NAT traversal, RFC 3948).

IPSec has two modes. **Transport mode** protects only the payload and keeps the original IP header
(host to host). **Tunnel mode** wraps the entire original packet inside a new one (gateway to
gateway, the usual site-to-site VPN).

**Traffic types** describe how many receivers a packet is for:

| Type | Sent to | Example |
| --- | --- | --- |
| **Unicast** | One specific host | Loading a web page |
| **Broadcast** | Every host on the local network segment | DHCP Discover, ARP request; IPv4 `255.255.255.255` |
| **Multicast** | Hosts that joined a group | Video streaming to subscribers, routing protocols; IPv4 `224.0.0.0/4`, IPv6 `ff00::/8` |
| **Anycast** | The *nearest* of several hosts sharing one address | DNS root servers, public resolvers, CDNs |

Routers do not forward broadcasts, so a broadcast stays inside its **broadcast domain** (one VLAN or
subnet). **IPv6 has no broadcast at all**; it uses multicast instead (RFC 4291). Anycast works
because routing picks the shortest path to an address that is advertised from many places
(RFC 4786).

## Example
Trace one web visit through the IP types:
1. You `ping` the router first: an **ICMP** echo request, IP protocol 1, **unicast**.
2. Your laptop needs the router's MAC address: an ARP request, a **broadcast** on the LAN.
3. It asks DNS for the site's address: **UDP** to port 53, unicast, and the resolver it reaches may
   be **anycast** (the same address served from many cities).
4. It opens the page: **TCP** handshake SYN, SYN-ACK, ACK to port 443, then data with
   acknowledgments.
5. If you were at a branch office, the packet could leave through an **IPSec tunnel**: IKE on
   UDP 500 sets up keys, then each packet travels inside **ESP** (protocol 50).

## Practice
1. Which IPSec part encrypts the data: AH, ESP or IKE?
2. A firewall rule allows "port 47" but the GRE tunnel still fails. Why?
3. Put the TCP handshake in order: ACK, SYN, SYN-ACK.
4. Which traffic type does IPv6 drop entirely, and what replaces it?
5. One address, many servers worldwide, and you reach the closest. Which traffic type?

*Answers:* ESP · GRE is IP protocol 47, not a port; the rule must allow protocol 47 · SYN, SYN-ACK, ACK · broadcast; multicast · anycast.

## Apply it
Watch the handshake on your own laptop. In one terminal run
`sudo tcpdump -n -i any 'tcp[tcpflags] & (tcp-syn|tcp-fin) != 0'`. In another run
`curl -sI https://nixos.org`. You should see a SYN (`[S]`), a SYN-ACK (`[S.]`) and later FIN
packets (`[F.]`). Then run `sudo tcpdump -n -i any icmp` while you `ping -c 3` your own router and
spot echo request and echo reply. Finally run `ip maddr` to list the multicast groups your interfaces
have joined (for example `224.0.0.1` and `ff02::1`, the all-hosts groups).

## Bridges
IPSec with ESP is how banks and payment processors link offices and data centers; PCI DSS requires
strong cryptography for cardholder data sent over open, public networks, and an IPSec VPN is one
common way to meet that. In OT networks, many industrial protocols use multicast or broadcast discovery, which
is one reason plants keep them in separate, tightly controlled segments.

## Summary
- IP protocol numbers: ICMP 1, TCP 6, UDP 17, GRE 47, ESP 50, AH 51. They are not ports.
- TCP: handshake (SYN, SYN-ACK, ACK), sequence numbers, acks, retransmission. UDP: none of that, so faster.
- GRE tunnels without encryption; IPSec protects at layer 3: AH authenticates, ESP encrypts, IKE (UDP 500/4500) negotiates keys.
- Unicast is one, broadcast is all on the segment, multicast is a joined group, anycast is the nearest of many. IPv6 has no broadcast.
