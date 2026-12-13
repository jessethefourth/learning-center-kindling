---
id: lesson.sec_network_defense.part3
topic: sec.network_defense
part: 3
title: "Network defenses: hardening, NAC, rules and zones"
est_minutes: 45
objectives: [cert.comptia_network_plus:4.3]
sources:
  - https://standards.ieee.org/ieee/802.1X/7345/
  - https://www.rfc-editor.org/rfc/rfc3748
  - https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
  - https://csrc.nist.gov/pubs/sp/800/41/r1/final
  - https://csrc.nist.gov/pubs/sp/800/123/final
---

## Learn
Part 2 was the attacks. This part is the matching defenses, and Network+ scenario questions usually
give you the attack and ask for the control. Think of a restaurant at closing: lock the doors you don't
use, change the alarm code the installer left, check IDs at the staff door, and keep the walk-in fridge
(the valuables) behind a second door.

**Device hardening** shrinks the attack surface of each switch, router, AP and server:
- **Disable unused ports and services.** Shut down switch ports with nothing plugged in (or put them in an
  unused "parking" VLAN). Turn off services you don't use: Telnet (23), HTTP management (80), unused SNMP.
  Use SSH (22) and HTTPS (443) for management instead.
- **Change default passwords.** Default credentials for nearly every device model are published online.
  Change them before the device touches the network. Botnets of IoT devices were built largely from
  devices still using defaults.
- Also part of hardening: patch firmware, and on trunk links set the native VLAN to an unused VLAN and turn
  off automatic trunk negotiation (defeats VLAN hopping).

**NAC (network access control)** decides whether a device may join the network at all, and often which
VLAN it lands in. A NAC system can also run a **posture check** (is the antivirus current? is the OS
patched?) and put failing devices in a quarantine VLAN.

| NAC tool | How it works | Strength |
| --- | --- | --- |
| **802.1X** | Port-based authentication. Three roles: the **supplicant** (the client), the **authenticator** (switch or AP) and the **authentication server** (usually RADIUS). The port passes only authentication traffic (EAP, RFC 3748) until the server says yes. | Strong: it's identity-based (certificate or credentials). WPA2/WPA3-Enterprise Wi-Fi is 802.1X. |
| **Port security** | The switch allows only a set number of MAC addresses on a port (or specific ones) and shuts the port down or drops frames on a violation. | Stops **MAC flooding** and casual unauthorized devices. |
| **MAC filtering** | An allow-list or block-list of MAC addresses, often on Wi-Fi. | Weak: a MAC is easy to spoof by copying an allowed one. A speed bump, not a lock. |

Related switch features you'll meet in practice (named in Security+ and vendor docs, not this objective):
**DHCP snooping** marks only the uplink as trusted for DHCP offers (stops rogue DHCP), and **dynamic ARP
inspection** checks ARP replies against what DHCP handed out (stops ARP poisoning).

**Key management** is the lifecycle of cryptographic keys: generate, distribute, store, use, rotate,
revoke and destroy (NIST SP 800-57). Encryption is only as good as the keys' protection: keep private keys
off shared drives, store high-value keys in a **hardware security module** (HSM), rotate Wi-Fi pre-shared
keys and VPN keys when staff leave, and revoke certificates when a device is lost.

**Security rules** filter traffic:
- **ACL (access control list):** an ordered list of permit/deny rules on a router, firewall or cloud
  network, matching on source and destination IP, protocol and port. Rules are read **top-down and the
  first match wins**, and almost every ACL ends with an **implicit deny**: anything not permitted is
  dropped. So put specific rules above general ones.
- **URL filtering:** allow or block web requests by the address or its category ("gambling",
  "known malware").
- **Content filtering:** inspects what's *inside* the traffic (file types, keywords, malware signatures,
  data-loss patterns like card numbers), whatever the URL.

**Zones** group networks by trust. **Trusted** is your internal LAN; **untrusted** is the internet (and
guest Wi-Fi). Traffic crossing between zones goes through a firewall with rules for that direction. A
**screened subnet** (formerly called a DMZ) is a middle zone for servers the public must reach, like a web
or mail server. The internet may reach the screened subnet on specific ports; the screened subnet may
reach the internal LAN only for narrow, named needs; and the internet never reaches the LAN directly. If
the web server is compromised, the attacker is still outside the trusted zone.

| Attack (Part 2) | Defense (this part) |
| --- | --- |
| MAC flooding | Port security |
| VLAN hopping | Disable auto-trunking, unused native VLAN, shut unused ports |
| Rogue DHCP, ARP poisoning | DHCP snooping, dynamic ARP inspection, 802.1X |
| Rogue AP, unknown laptops | 802.1X / NAC, disabled unused ports |
| Default-credential botnets | Change default passwords, disable unused services |
| Phishing sites, malware downloads | URL and content filtering |

## Example
Write the inbound ACL for the firewall interface facing the internet. The screened subnet holds a web server
at `203.0.113.10` (HTTPS only) and you want everything else blocked. Ordered rules:

```
1  permit tcp any        host 203.0.113.10 eq 443   # public HTTPS to the web server
2  deny   tcp any        host 203.0.113.10 eq 22    # no SSH from the internet (explicit, for logging)
3  deny   ip  any        any                        # matches the implicit deny, written out for logs
```

Step by step:
1. A visitor's HTTPS request matches rule 1 and is permitted. Processing stops there.
2. An attacker scanning port 22 skips rule 1 (wrong port) and matches rule 2: denied and logged.
3. Anything else falls to rule 3. Even without it, the implicit deny would drop it.
4. The trap: if rule 3 were moved to the top, it would match *everything* first and the website would go
   dark. Order matters.
5. Admin SSH reaches the server from the internal management VLAN through a different interface and ACL,
   ideally with TACACS+ logging.

## Practice
1. Which 802.1X role does a switch play?
2. An auditor says MAC filtering on the warehouse Wi-Fi isn't enough. Why?
3. An ACL has `permit tcp any any eq 80` as rule 1 and `deny tcp host 198.51.100.7 any eq 80` as rule 2.
   Is 198.51.100.7 blocked from port 80?
4. Where should a public-facing mail server go?
5. A laptop fails its NAC posture check because antivirus is out of date. What usually happens?

*Answers:* the authenticator (the RADIUS server is the authentication server) · MAC addresses are easy to spoof, so use 802.1X (WPA2/WPA3-Enterprise) · no: rule 1 matches first and permits it, so the deny must move above it · in the screened subnet · it's placed in a quarantine or remediation VLAN until it updates

## Apply it
Harden your NixOS laptop and home router:
1. Run `ss -tulpn` to list every listening port and the program behind it. For each one, decide: needed?
   If not, disable it in your NixOS config (`services.<name>.enable = false;`) and rebuild.
2. Check your firewall: `sudo nft list ruleset` (or `sudo iptables -L -n`). In your config, confirm
   `networking.firewall.enable = true;` and that `allowedTCPPorts` lists only what you meant.
3. From another device you own, run `nmap <laptop-ip>` and compare with step 1. Only intended ports
   should answer.
4. On the router admin page: confirm the admin password is not the default, turn off WPS and remote (WAN)
   administration if you don't use them, and put IoT gear on the guest network: your own trusted vs
   untrusted zones.

## Bridges
A screened subnet is exactly how FinTech companies separate public web and API servers from the systems
holding cardholder data, which PCI DSS expects. In OT, the same idea becomes an industrial DMZ between the
business network and the control network, so no traffic passes straight from email to a PLC.

## Summary
- Harden every device: disable unused ports and services, change default passwords, patch.
- 802.1X (supplicant, authenticator, RADIUS server) is strong NAC; port security stops MAC flooding; MAC filtering is weak.
- Key management covers the whole lifecycle of keys, from generation to destruction.
- ACLs read top-down, first match wins, implicit deny at the end; URL and content filtering govern web traffic.
- Trusted vs untrusted zones, with public servers in a screened subnet between them.
