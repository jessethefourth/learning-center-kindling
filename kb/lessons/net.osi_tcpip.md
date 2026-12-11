---
id: lesson.net_osi_tcpip
topic: net.osi_tcpip
title: "The OSI and TCP/IP models: how data moves, layer by layer"
est_minutes: 45
sources:
  - https://www.iso.org/standard/20269.html
  - https://www.rfc-editor.org/rfc/rfc1122
  - https://www.rfc-editor.org/rfc/rfc9293
---

## Learn
A network model splits "send this message" into **layers**. Each layer has one job and only talks to
the layers right above and below it. Think of a restaurant order: the server takes it, the ticket
system routes it, the line cooks it, the runner carries the plate. Nobody does every job.

**The OSI model** (ISO/IEC 7498-1) has 7 layers. Learn them bottom-up, with *"Please Do Not Throw
Sausage Pizza Away"*:

| # | Layer | Job | Examples | Unit of data |
| --- | --- | --- | --- | --- |
| 1 | Physical | Signals on the wire or in the air | Cables, voltages, radio | Bits |
| 2 | Data link | Delivery on the local network, by MAC address | Ethernet, Wi-Fi, switches | Frame |
| 3 | Network | Delivery across networks, by IP address | IP, routers, ICMP | Packet |
| 4 | Transport | Getting data to the right program, reliably or quickly | TCP, UDP, ports | Segment (TCP) / datagram (UDP) |
| 5 | Session | Keeping a conversation open | (often part of the app) | Data |
| 6 | Presentation | Formats, encoding and encryption | TLS, character sets | Data |
| 7 | Application | What the program asks for | HTTP, DNS, SSH | Data |

**The TCP/IP model** (RFC 1122) is what the internet actually runs. It has 4 layers: **Link** (OSI 1–2),
**Internet** (OSI 3), **Transport** (OSI 4) and **Application** (OSI 5–7). Exams and troubleshooting
use OSI numbers ("that's a layer 2 problem"), so learn both.

**Encapsulation:** on the way down, each layer wraps the data in its own header, like envelopes inside
envelopes. Your browser's HTTP request is put in a TCP segment (with ports), then in an IP packet (with
IP addresses), then in an Ethernet frame (with MAC addresses), then sent as bits. The receiver unwraps
them in reverse order.

**TCP vs UDP** (layer 4):
- **TCP** is reliable. It sets up a connection with a **three-way handshake** (SYN → SYN-ACK → ACK,
  RFC 9293), numbers every byte, and resends anything lost. Used by web, email and SSH.
- **UDP** is fire-and-forget: no handshake and no resending, so it's faster. Used by DNS lookups, voice,
  video and games, where late data is useless anyway.

## Example
You visit `https://kindling.example`. Troubleshooting by layer, bottom up, as you would at the help desk:
1. **Physical:** is the cable plugged in, and is the link light on?
2. **Data link:** does the switch see your MAC address? Is Wi-Fi associated?
3. **Network:** do you have an IP address? Can you `ping` the gateway?
4. **Transport:** is the server's port 443 reachable?
5–7. **Application:** does DNS resolve the name? Is the certificate valid? Does the server answer?

## Practice
1. Which layer does a switch work at? A router?
2. Name the unit of data at layers 2, 3 and 4.
3. Which TCP/IP layer covers OSI layers 5, 6 and 7?
4. Why would a video call use UDP instead of TCP?

*Answers:* 2 and 3 · frame, packet, segment or datagram · Application · resent late audio is
useless, so speed beats reliability.

## Apply it
Run `ss -tun` to list your machine's open connections (read-only). Pick one TCP line and one UDP line
if you have them. For each, name the layer-4 protocol, the port (layer 4) and the IP address (layer 3).
Then run `ip link` and find a MAC address (layer 2).

## Summary
- OSI has 7 layers, bottom-up: Physical, Data link, Network, Transport, Session, Presentation, Application.
- TCP/IP has 4 layers: Link, Internet, Transport, Application.
- Encapsulation: each layer adds a header on the way down and removes it on the way up.
- TCP is reliable (handshake, resends). UDP is fast (no handshake).
