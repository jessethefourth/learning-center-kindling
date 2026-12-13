---
id: lesson.net_network_hardware.part1
topic: net.network_hardware
part: 1
title: "Network appliances, applications and functions"
est_minutes: 40
objectives: [cert.comptia_network_plus:1.2]
sources:
  - https://www.ieee802.org/3/
  - https://www.ieee802.org/11/
  - https://www.rfc-editor.org/rfc/rfc791
  - https://www.rfc-editor.org/rfc/rfc2474
  - https://www.rfc-editor.org/rfc/rfc5415
  - https://www.rfc-editor.org/rfc/rfc3720
---

## Learn
Each box on a network works at a particular OSI layer, and that tells you what it can "see". An
**appliance** is a box (or a piece of software) built to do one network job well.

| Appliance | Layer | Looks at | Job |
| --- | --- | --- | --- |
| Hub (obsolete) | 1 | Nothing: just repeats signals | Sends every frame out of every port |
| **Switch** | 2 | MAC addresses | Learns which MAC is on which port and sends frames only there |
| **Router** | 3 | IP addresses | Moves packets *between* networks; your home "gateway" |
| **Firewall** | 3–7 | Addresses, ports, sometimes content | Allows or blocks traffic by rule |
| **IDS / IPS** | 3–7 | Packet contents and patterns | Spots attacks; an IPS also blocks them |
| **Load balancer** | 4–7 | Connections and requests | Spreads clients across several servers |
| **Proxy** | 7 | Whole requests (web, mostly) | Makes requests on someone else's behalf |
| **Access point (AP)** | 2 | MAC addresses, over radio | Bridges Wi-Fi clients onto the wired network (IEEE 802.11) |
| **Wireless controller** | 2–3 | AP status and settings | Manages many APs from one place |

**How a switch learns:** whenever a frame arrives, the switch notes "MAC X is on port 4" in its
**MAC address table**. When a frame is for a MAC it doesn't know yet, it sends it out every port
(called *flooding*) and learns the answer from the reply. Your home "router" is really a router,
a switch, an AP and a firewall in one box.

**IDS vs IPS.** An **intrusion detection system** watches a *copy* of the traffic (from a mirror port
or a network tap) and raises alerts, like a smoke detector. An **intrusion prevention system** sits
*inline*, so every packet passes through it, and it can drop the bad ones, like a sprinkler. Inline
means it can stop attacks, but if it fails or misfires, it can also stop good traffic.

**Load balancer.** Clients connect to one address, and the load balancer hands each connection to a
healthy server in a pool. It checks each server's health and stops sending work to dead ones.

**Proxy.** A **forward proxy** sits in front of *users* and fetches web pages for them (for filtering,
logging and caching). A **reverse proxy** sits in front of *servers* and receives requests from the
internet for them. Many load balancers are reverse proxies.

**Storage on the network:**
- **NAS** (network-attached storage) is a file server box. Clients see *files and folders* over SMB
  or NFS. Your home media server is a NAS.
- **SAN** (storage area network) is a separate high-speed network that gives servers *raw disk
  blocks*, which look like a local drive. It runs on Fibre Channel or iSCSI (SCSI over IP, RFC 3720).

**Wireless: AP and controller.** In a small site, each AP is configured on its own. In a big one, a
**wireless LAN controller (WLC)** pushes settings, channels and security to dozens of APs, usually
over CAPWAP (RFC 5415). Part 1 of the wireless topic goes deeper.

**Physical vs virtual.** Every appliance above can be a physical box or software in a virtual machine
or cloud. A **virtual firewall** or virtual router is quick to deploy and easy to copy, but it shares
the host's CPU and has no ports you can unplug.

**Applications and functions:**
- **CDN** (content delivery network): copies of a website's files on servers around the world, so
  users download from one nearby. It speeds pages up and soaks up traffic floods.
- **VPN** (virtual private network): an encrypted tunnel across an untrusted network. *Site-to-site*
  joins two offices. *Client-to-site* (remote access) joins one laptop to the office.
- **QoS** (quality of service): rules that give some traffic priority. Voice calls break up with
  delay, so they go first and backups wait. Packets are often marked with a DSCP value (RFC 2474) so
  every device along the way can treat them the same.
- **TTL** (time to live) means two things. In an **IP header** (RFC 791) it's a hop counter: each
  router lowers it by 1 and drops the packet at 0, so a routing loop can't circulate a packet forever.
  In **DNS** it's how many seconds a cached answer may be reused.

**Analogy (banking):** the firewall is the bank's front door guard checking IDs against a list. The IDS
is the camera system someone reviews; the IPS is the guard who can tackle. The load balancer is the
queue manager sending you to the next free teller, and the SAN is the vault in the basement that only
the tellers (servers) can reach.

## Example
A small online shop wants its website fast and safe. Trace one customer request:
1. The customer's browser gets the images from the **CDN** node in their city.
2. The page request reaches the shop's **firewall**, which allows only TCP 443 inbound.
3. An **IPS** inline behind the firewall checks the request for known attack patterns.
4. A **load balancer** (acting as a reverse proxy) picks the healthiest of three web servers.
5. The web server reads product photos from the **NAS** and its database files live on the **SAN**.
6. The staff's phones in the office use **QoS** so calls stay clear while the backup runs, and the
   owner works from home over a **VPN**.

## Practice
1. Which device sees a copy of traffic and only alerts: IDS or IPS?
2. Clients see a shared drive as folders over SMB. NAS or SAN?
3. A packet is caught in a routing loop. What stops it circulating forever?
4. A server farm sits behind a device that receives every request from the internet and passes it
   inward. What kind of proxy is that?

*Answers:* IDS · NAS · the IP TTL reaches 0 and a router drops it · a reverse proxy (often also the load balancer).

## Apply it
Run `ip -4 addr` and `ip route` to find your gateway, then log in to your home router's admin page.
List which appliance jobs from the table it does (routing, switching, AP, firewall, maybe QoS or VPN).
Then run `tracepath 1.1.1.1` (or `traceroute`) and watch the hop list: each hop is a router lowering
the TTL. Finally, run `dig example.com` and read the number before `IN A`: that's the DNS TTL in seconds.

## Bridges
A firewall plus an IDS is the core of network defense in Security+ and CySA+. In OT security, the
same appliances (often "industrial firewalls") guard the boundary between office and plant networks.

## Summary
- Switch = layer 2 (MAC), router = layer 3 (IP). A home router is several appliances in one box.
- IDS watches a copy and alerts; IPS sits inline and blocks. Load balancers spread work; proxies act on someone's behalf.
- NAS shares files; a SAN shares disk blocks over Fibre Channel or iSCSI. A WLC manages many APs.
- CDN = nearby copies, VPN = encrypted tunnel, QoS = priority, TTL = hop limit (IP) or cache time (DNS).
