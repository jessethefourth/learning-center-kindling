---
id: lesson.net_troubleshooting_tools.part3
topic: net.troubleshooting_tools
part: 3
title: "The troubleshooting toolkit"
est_minutes: 45
objectives: [cert.comptia_network_plus:5.5]
sources:
  - https://www.rfc-editor.org/rfc/rfc792
  - https://www.rfc-editor.org/rfc/rfc4443
  - https://www.tcpdump.org/
  - https://www.wireshark.org/docs/
  - https://nmap.org/book/man.html
  - https://www.ieee802.org/1/
  - https://iperf.fr/
---

## Learn
Part 1 gave you the method; these are the tools that **test theories** (step 3). Work bottom-up through
the layers, or divide and conquer from the middle.

### Software tools
| Tool | Layer | Answers | Example |
| --- | --- | --- | --- |
| `ip` (Linux), `ifconfig` (old Linux/macOS), `ipconfig` (Windows) | 2–3 | Is the interface up? What's my address, mask, gateway? | `ip addr`, `ipconfig /all` |
| `arp` / `ip neigh` | 2–3 | Which MAC answers for that IP? | `arp -a`; two IPs with one MAC, or one IP flipping MACs, hints at a duplicate IP or spoofing |
| `ping` | 3 | Can I reach that IP? How fast? | `ping -c 4 192.168.1.1` |
| `traceroute` / `tracepath` (`tracert` on Windows) | 3 | Where along the path does it stop? | `tracepath 1.1.1.1` |
| `netstat` (or its Linux successor `ss`) | 4 | What's listening? What's connected? | `ss -tlnp`, `netstat -an` |
| `nslookup`, `dig` | 7 | Does the name resolve? Which server answered? | `dig example.com` |
| `nmap` | 3–7 | Which hosts are up, which ports open, which services? | `nmap -sV 192.168.1.10` |
| `tcpdump`, protocol analyzer (Wireshark) | 2–7 | What is actually on the wire? | `sudo tcpdump -i any port 53` |
| LLDP / CDP | 2 | What switch and port am I plugged into? | `show lldp neighbors` |
| Speed tester (`iperf3`, web speed tests) | 4 | What throughput do I really get? | `iperf3 -c <server>` |

**How the key ones work:**
- **ping** sends ICMP **Echo Request** messages and waits for **Echo Reply** (RFC 792; ICMPv6 for IPv6
  is RFC 4443). No reply doesn't always mean "down": many hosts and firewalls block ping.
- **traceroute** sends probes with a **TTL** (time to live) of 1, then 2, then 3, and so on. Each router
  that drops a probe because its TTL hit 0 sends back an ICMP **Time Exceeded** message, which reveals
  that hop. Rows of `* * *` mean a hop didn't answer. If the trace stops there, that's where to look.
- **nslookup vs dig:** both query DNS. `nslookup` is everywhere, including Windows; `dig` shows the
  full answer with flags and TTLs and is the tool of choice on Linux.
- A **protocol analyzer** (Wireshark) captures and *decodes* packets into readable fields; `tcpdump` is
  its command-line cousin. Packet capture is ground truth when every other tool disagrees. Only capture
  on networks you own or are allowed to monitor.
- **nmap** scans for hosts and open ports. It's a legitimate admin tool and an attacker's favourite, so
  only scan what you own or have written permission to scan.
- **LLDP** (Link Layer Discovery Protocol, IEEE 802.1AB, vendor-neutral) and **CDP** (Cisco Discovery
  Protocol, Cisco-only) let neighbouring devices announce their name, model, port and VLAN. Great for
  "where does this cable go?" without leaving your desk.

### Hardware tools
| Tool | Use |
| --- | --- |
| **Toner** (tone generator and probe) | Put a tone on a cable at one end, find which wire at the patch panel "sings". Traces unlabeled cables. |
| **Cable tester** | Checks each pair for opens, shorts and miswiring (and, on better models, length and certification). |
| **Tap** | Inline device that copies all traffic on a link to a monitoring port. Unlike a switch's port mirror, it doesn't drop frames when busy. |
| **Wi-Fi analyzer** | Shows SSIDs, channels, signal strength and noise; finds channel overlap and dead spots. |
| **Visual fault locator** (VFL) | Shines a bright red visible laser into fiber; light leaking out shows breaks, tight bends and bad connectors. |

### Device commands (Cisco-style)
| Command | Shows | Use it when |
| --- | --- | --- |
| `show mac-address-table` (`show mac address-table` on newer IOS) | Which MAC is learned on which port and VLAN | Finding where a device is plugged in |
| `show route` (`show ip route`) | The routing table, including the default route | Traffic goes the wrong way or nowhere |
| `show interface` | Up/down state, speed, duplex, CRC/runt/giant/drop counters | Physical and performance faults |
| `show config` (`show running-config`) | The active configuration | Checking ACLs, VLANs, helper addresses |
| `show arp` (`show ip arp`) | IP-to-MAC mappings the device knows | Duplicate IPs, wrong gateway |
| `show vlan` (`show vlan brief`) | VLANs and which ports belong to each | Incorrect VLAN assignment |
| `show power` (`show power inline`) | PoE use per port and remaining budget | PoE devices not powering on |

Electrician analogy: the multimeter, clamp meter and circuit tracer each answer one question about a
circuit. Network tools are the same: pick the one that answers *your* current theory.

## Example
"Websites won't load." Bottom-up:
1. `ip addr`: you have `192.168.1.50/24`, so layers 1–3 are configured locally.
2. `ping -c 4 192.168.1.1`: replies come back, so the LAN and gateway are fine.
3. `ping -c 4 1.1.1.1`: replies come back, so the internet path is fine.
4. `dig example.com`: it times out, so **DNS** is broken.
5. `resolvectl status` shows a DNS server that no longer exists. Fix the setting, then verify and document.

Each test cut the problem space in half. That's the whole skill.

## Practice
1. `ping` to the gateway fails but the link light is on. What do you check next?
2. A traceroute shows replies through hop 4, then `* * *` forever. What does that suggest?
3. Which tool shows whether a service is listening on port 443 on *this* machine?
4. Thirty unlabeled cables arrive at a patch panel. Which hardware tool finds the one from office 12?
5. Which switch command tells you which port a given MAC address is on?

*Answers:* the IP configuration (`ip addr`), then the ARP/neighbor table (`ip neigh` or `arp -a`) and
the cable · the problem is likely at or just past hop 5, or those routers don't answer probes ·
`ss -tlnp` (or `netstat`) · a toner (tone generator and probe) · `show mac-address-table`

## Apply it
On your own machine and home network only:
1. Run `tracepath 1.1.1.1` and count the hops to the internet. Which hop is your home router?
2. Run `nix-shell -p tcpdump --run 'sudo tcpdump -i any -c 10 port 53'` in one terminal. In another,
   run `dig example.com`. Find your query and its answer in the capture.
3. `ip neigh` (or `arp -a`): match your router's IP to its MAC.
4. `nix-shell -p nmap --run 'nmap -sn 192.168.1.0/24'` (use your own subnet) lists the live devices on
   your LAN. Can you name every one? An unknown device is worth investigating.
5. Write the bottom-up check from the Example as your own checklist.

## Bridges
nmap, tcpdump and Wireshark are core Security+ and CySA+ tools: the same capture that finds a DNS fault
finds data being exfiltrated. Taps are standard in OT networks, because passive monitoring can't
disturb the controllers on the wire.

## Summary
- Test bottom-up: link, address, gateway, internet, DNS, application.
- ping uses ICMP echo; a missing reply isn't proof something is down. traceroute uses rising TTLs and ICMP Time Exceeded.
- `ip`/`ipconfig`, `arp`, `netstat`/`ss`, `nslookup`/`dig`, `nmap`, `tcpdump`/Wireshark, LLDP/CDP, iperf each answer one question.
- Hardware: toner traces, cable tester verifies, tap copies traffic, Wi-Fi analyzer maps RF, VFL finds fiber breaks.
- `show` commands: mac-address-table, route, interface, config, arp, vlan, power.
