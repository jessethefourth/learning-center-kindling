---
id: lesson.sec_network_defense.part2
topic: sec.network_defense
part: 2
title: "Network attacks and their impact"
est_minutes: 40
objectives: [cert.comptia_network_plus:4.2]
sources:
  - https://www.rfc-editor.org/rfc/rfc826
  - https://www.rfc-editor.org/rfc/rfc2131
  - https://www.rfc-editor.org/rfc/rfc3833
  - https://standards.ieee.org/ieee/802.1Q/10323/
  - https://www.cisa.gov/news-events/news/understanding-denial-service-attacks
---

## Learn
You know attacks from the security side: the attacker's goals and the kill chain. Network+ wants the
**mechanism**: which protocol is abused, at which OSI layer, and what the network does as a result. Most
of these attacks exploit one fact: the old LAN protocols (ARP, DHCP, DNS, switch learning) were designed to
**trust whatever answer arrives first**, with no authentication.

Kitchen analogy: a busy line where any cook will act on any ticket shouted from the pass. Shout a fake
ticket and food goes to the wrong table. Most LAN attacks are a fake ticket.

**Layer 2 attacks (inside the LAN)**

| Attack | How it works | Impact |
| --- | --- | --- |
| **MAC flooding** | The switch learns which MAC address lives on which port and stores it in its **MAC address table** (also called the CAM table). The attacker sends thousands of frames with fake source MACs until the table is full. | Many switches then **fail open** and flood frames out every port like a hub, so the attacker can sniff traffic meant for others. |
| **ARP spoofing / ARP poisoning** | ARP (RFC 826) maps an IP address to a MAC address. The attacker sends forged ARP replies saying "the gateway's IP is at *my* MAC". **Spoofing** is sending the forged reply; **poisoning** is the result, a corrupted ARP cache on the victim. | Victim's traffic flows through the attacker: an on-path attack, or a DoS if the attacker drops it. |
| **VLAN hopping** | Two methods. **Switch spoofing:** the attacker's port pretends to be a switch and negotiates a **trunk** (a link carrying many VLANs). **Double tagging:** the attacker puts two 802.1Q VLAN tags on a frame; the first switch strips the outer tag (the native VLAN) and forwards the frame, which the next switch delivers to the inner tag's VLAN. | Traffic reaches a VLAN the attacker should never touch, defeating segmentation. Double tagging is one-way only. |

**Service impersonation**

| Attack | How it works | Impact |
| --- | --- | --- |
| **Rogue DHCP server** | DHCP (RFC 2131) clients take the first offer. A rogue server (malicious or a consumer router someone plugged in) answers first. | Clients get the wrong gateway or DNS server (on-path) or a bad subnet (outage). |
| **Rogue AP** | An unauthorized access point plugged into the wired network, often by an employee wanting better Wi-Fi. | A wireless back door into the LAN that bypasses the firewall and NAC. |
| **Evil twin** | A rogue AP that copies a real network's SSID (and often a stronger signal) so clients join it. | The attacker sits on-path for everything the victim sends; captive portals harvest passwords. |
| **DNS spoofing** | Forging a DNS answer so a name resolves to the attacker's IP (e.g. racing the real reply). | Users land on a fake site that looks real. |
| **DNS poisoning** | Getting a forged record *stored* in a resolver's cache (or a host's `hosts` file), so it is served to everyone until it expires. | Every user of that resolver is redirected, not just one. |

Same pattern as ARP: **spoofing** is the forged message, **poisoning** is the corrupted cache it leaves behind.

**On-path attack** (formerly "man-in-the-middle") is the *outcome* of many of the above: the attacker relays
traffic between two parties and can read or alter it. ARP poisoning, rogue DHCP, evil twins and DNS
spoofing are all ways to get on-path. TLS limits the damage, because the attacker can't present a valid
certificate for the real site.

**Denial of service.** A **DoS** exhausts a resource (bandwidth, a server's connection table, CPU) so
legitimate users can't get in. A **DDoS** comes from many sources at once, usually a **botnet** (thousands
of infected devices, often IoT). Common types: **volumetric** (flood the pipe), **protocol** (e.g. a SYN
flood fills the server's half-open TCP connection table) and **application** (expensive web requests).
**Reflection/amplification** spoofs the victim's IP in small requests to open servers (DNS, NTP) that send
much larger replies to the victim. Impact: availability, the A in CIA.

**Social engineering** attacks the person, not the protocol. **Phishing** is a fake message to get a
click or a password (by email; *vishing* by phone, *smishing* by text). **Dumpster diving** is searching
trash for printouts, sticky notes and old drives. **Shoulder surfing** is watching someone type a PIN or
password. **Tailgating** is following an authorized person through a secure door (when the employee
knowingly holds it open, it's often called *piggybacking*).

**Malware** affects the network too: **worms** spread on their own across the network and eat bandwidth;
**ransomware** encrypts shares on file servers; **bots** join a botnet for DDoS; **trojans** and remote
access tools open a back door that beacons out through the firewall.

## Example
Users on one floor say "the bank's website shows a certificate warning, but only here". Reason it through:
1. Only one floor, so suspect something local to that floor's LAN segment.
2. On an affected laptop, `ip neigh` shows the gateway `192.168.20.1` at MAC `aa:bb:cc:11:22:33`. A
   colleague's laptop on another floor shows a different MAC for its gateway, and the switch's MAC table
   puts `aa:bb:cc:11:22:33` on a desk port, not the router uplink.
3. Something on that desk port claimed the gateway's IP: **ARP poisoning**, giving an **on-path** position.
4. The certificate warning is TLS doing its job: the attacker can't present the bank's real certificate.
5. Impact: confidentiality (any unencrypted traffic is readable) and integrity (traffic can be altered).
   Part 3 covers the switch features that stop this.

## Practice
1. A switch suddenly behaves like a hub and every port sees everyone's traffic. Which attack?
2. Laptops get addresses in `192.168.0.x` though the company uses `10.10.x.x`. Which attack or mistake?
3. A coffee shop has two networks named `CafeWiFi`, one with a much stronger signal. Which attack?
4. What's the difference between DNS spoofing and DNS poisoning?
5. Which VLAN hopping technique abuses the native VLAN?

*Answers:* MAC flooding (the MAC table overflowed and the switch failed open) · a rogue DHCP server · evil twin · spoofing is forging the answer, poisoning is getting the forged record stored in a cache that serves many users · double tagging

## Apply it
On your own home network only:
1. Run `ip neigh` and write down your router's IP and MAC. This is your known-good baseline: if it ever
   changes without a new router, investigate.
2. Watch ARP for a minute: `sudo tcpdump -n -i <your-interface> arp` (find the interface with `ip link`).
   You'll see "who-has" requests and "is-at" replies: the unauthenticated chatter that ARP spoofing abuses.
3. Count DHCP servers: `sudo nmap --script broadcast-dhcp-discover`. One response (your router) is healthy;
   two means a rogue DHCP server.
4. Run `resolvectl status` (or `cat /etc/resolv.conf`) and check that the DNS server is one you chose.

## Bridges
In OT security, ARP poisoning and spoofed packets are especially dangerous because many industrial
protocols (Modbus TCP, for example) have no authentication, so an on-path attacker can change a command to
a PLC. In FinTech, evil twins and phishing are the usual first step toward stolen banking credentials.

## Summary
- LAN protocols trust the first answer: ARP, DHCP and DNS can all be forged.
- MAC flooding overflows the switch table; VLAN hopping uses switch spoofing or double tagging.
- Spoofing forges the message, poisoning corrupts the cache; both lead to on-path attacks.
- Rogue DHCP and rogue APs are unauthorized services; an evil twin impersonates a real SSID.
- DoS/DDoS hit availability; social engineering and malware target people and hosts, then ride the network.
