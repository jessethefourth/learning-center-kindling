---
id: lesson.net_osi_tcpip.part1
topic: net.osi_tcpip
part: 1
title: "The OSI and TCP/IP models: how data moves, layer by layer"
est_minutes: 40
objectives: [cert.comptia_network_plus:1.1]
sources:
  - https://www.iso.org/standard/20269.html
  - https://www.rfc-editor.org/rfc/rfc1122
  - https://www.rfc-editor.org/rfc/rfc9293
---

## Learn
A network model splits "send this message" into **layers**. Each layer has one job and only talks to
the layers right above and below it. Think of a restaurant order: the server takes it, the ticket
system routes it, the line cooks it, the runner carries the plate. Nobody does every job, and if a
dish goes wrong you can ask "which station failed?" instead of blaming the whole kitchen. That is
exactly how layers help troubleshooting.

**The OSI model** (Open Systems Interconnection, ISO/IEC 7498-1) has 7 layers. It is a *reference*
model: a shared vocabulary, not software you install. Learn the layers bottom-up with *"Please Do Not
Throw Sausage Pizza Away"*, or top-down with *"All People Seem To Need Data Processing"*.

| # | Layer | Job | Examples (protocols, devices) | Unit of data (PDU) |
| --- | --- | --- | --- | --- |
| 1 | Physical | Turn bits into signals on copper, glass or radio | Cables, connectors, hubs, repeaters, transceivers | Bits |
| 2 | Data link | Delivery on the local network, by **MAC address** | Ethernet, Wi-Fi (802.11), switches, bridges, NICs, wireless access points | Frame |
| 3 | Network | Delivery across networks, by **IP address**; picking a path | IPv4, IPv6, ICMP, routers, layer 3 switches | Packet |
| 4 | Transport | Getting data to the right program (**ports**), reliably or quickly | TCP, UDP | Segment (TCP) / datagram (UDP) |
| 5 | Session | Opening, keeping and closing a conversation between two programs | RPC, NetBIOS sessions (often built into the app) | Data |
| 6 | Presentation | Formats, encoding, compression and encryption | Character sets (ASCII, UTF-8), JPEG, TLS is often placed here | Data |
| 7 | Application | The network service a program asks for | HTTP, DNS, SSH, SMTP | Data |

A **PDU** (protocol data unit) is just "the name for the chunk of data at this layer". Exams love the
bits, frame, packet, segment ladder.

A few layer details worth knowing:
- **Layer 1** problems are physical: a bad cable, a dead port, interference, the wrong transceiver.
  A hub is a layer 1 device because it repeats signals to every port without reading any address.
- **Layer 2** splits into the **MAC** sublayer (addresses, access to the medium) and the **LLC**
  (logical link control) sublayer. A frame ends with a **trailer** called the FCS (frame check
  sequence), a checksum the receiver uses to throw away damaged frames.
- **Layer 3** is where **routing** happens: a router reads the destination IP address and picks the
  next hop. Each router strips the old frame and builds a new one for the next link, but the IP packet
  inside travels end to end.
- **Layer 4** adds **port numbers** so the right program gets the data. TCP and UDP are the two big
  choices; Part 2 covers them in depth.
- **Layers 5-7** are blurred together in real software. A web browser handles session, format and
  application work itself.

Devices are often described by the highest layer they read: a switch is "layer 2", a router "layer 3".
Firewalls and load balancers can work at layer 3-4 (addresses and ports) or up to layer 7 (they
understand the application, for example blocking a specific URL).

**The TCP/IP model** (RFC 1122) is what the internet actually runs. It has 4 layers:

| TCP/IP layer | OSI layers it covers | Examples |
| --- | --- | --- |
| Application | 5, 6, 7 | HTTP, DNS, SSH |
| Transport | 4 | TCP, UDP |
| Internet | 3 | IP, ICMP |
| Link (network access) | 1, 2 | Ethernet, Wi-Fi |

Some books show a 5-layer version that splits Link back into Physical and Data link. Exams and
help-desk tickets use OSI numbers ("that's a layer 2 problem"), so learn both and the mapping.

**Encapsulation:** on the way down, each layer wraps the data from the layer above in its own
**header** (and at layer 2, a trailer), like envelopes inside envelopes. Your browser's HTTP request
goes into a TCP segment (adding ports), then into an IP packet (adding IP addresses), then into an
Ethernet frame (adding MAC addresses and the FCS), then onto the wire as bits. The receiver does
**de-encapsulation**: it unwraps in reverse order, and each layer reads only its own header. The
**payload** is whatever is inside a given header.

## Example
You visit `https://kindling.example` and it fails. Troubleshoot by layer, bottom up, as you would at
the help desk:
1. **Physical:** is the cable plugged in, and is the link light on? Is Wi-Fi radio on?
2. **Data link:** does the switch see your MAC address? Is Wi-Fi associated with the access point?
3. **Network:** do you have an IP address? Can you `ping` the default gateway?
4. **Transport:** is the server's TCP port 443 reachable, or does a firewall drop it?
5. **Session / Presentation:** does the TLS session set up, and is the certificate valid?
6. **Application:** does DNS resolve the name? Does the web server answer with a page or an error?

Each "yes" lets you climb one layer. The first "no" is where you dig.

## Practice
1. Which layer does a switch work at? A router? A hub?
2. Name the unit of data at layers 2, 3 and 4.
3. Which TCP/IP layer covers OSI layers 5, 6 and 7? Which covers OSI 1 and 2?
4. A file arrives but shows garbled characters because the two programs disagree on character
   encoding. Which OSI layer's job went wrong?
5. On the way down the stack, which header is added last before the bits go on the wire?

*Answers:* 2, 3 and 1 · frame, packet, segment (TCP) or datagram (UDP) · Application; Link · layer 6, Presentation · the layer 2 frame header (plus the FCS trailer).

## Apply it
See encapsulation on your own laptop. Run `ip link` and note your interface name and MAC address
(layer 2). Then run `sudo tcpdump -i <interface> -e -n -c 5` while you browse a page. The `-e` flag
prints the Ethernet header. In each line, find the MAC addresses (layer 2), the IP addresses (layer 3)
and the port numbers after the last dot of each address (layer 4). If you have Wireshark, open the
same traffic and expand one packet: the panes stack Frame, Ethernet II, Internet Protocol, TCP and the
application, exactly the encapsulation order.

## Bridges
Security tools are described by layer too: a port-blocking firewall works at layers 3-4, while a web
application firewall reads layer 7, which is why it can stop attacks the first one never sees. In OT,
the Purdue model uses the same "levels with one job each" idea to separate plant floor from business
network.

## Summary
- OSI has 7 layers, bottom-up: Physical, Data link, Network, Transport, Session, Presentation, Application.
- PDUs: bits (1), frame (2), packet (3), segment or datagram (4).
- Switches are layer 2 (MAC), routers layer 3 (IP), hubs layer 1; ports live at layer 4.
- TCP/IP has 4 layers: Link (OSI 1-2), Internet (3), Transport (4), Application (5-7).
- Encapsulation adds a header per layer on the way down; de-encapsulation removes them on the way up.
