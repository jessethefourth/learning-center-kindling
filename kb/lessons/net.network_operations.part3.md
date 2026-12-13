---
id: lesson.net_network_operations.part3
topic: net.network_operations
part: 3
title: "Disaster recovery and remote access"
est_minutes: 45
objectives: [cert.comptia_network_plus:3.3, cert.comptia_network_plus:3.5]
sources:
  - https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final
  - https://csrc.nist.gov/pubs/sp/800/77/r1/final
  - https://www.rfc-editor.org/rfc/rfc4253
---

## Learn
### Disaster recovery metrics
**Disaster recovery (DR)** is how you get the network and its services back after something big: a fire,
flood, ransomware, a failed data centre. Four numbers frame every DR plan:
| Metric | Question it answers | Example |
| --- | --- | --- |
| **RPO** (recovery point objective) | How much **data** can we afford to lose, measured in time? | RPO 1 hour → back up at least hourly |
| **RTO** (recovery time objective) | How long can we be **down** before it's unacceptable? | RTO 4 hours → service back within 4 h |
| **MTTR** (mean time to repair) | On average, how long does a fix take? | Swapping a failed switch takes 2 h |
| **MTBF** (mean time between failures) | On average, how long does it run between failures? | A power supply rated at 100,000 h |

Memory hook: RP**O** looks back at the last good copy (**p**oint in the past); RT**O** looks forward to the
**t**ime you're back. MTBF is about reliability (higher is better); MTTR is about repair (lower is better).

Banking analogy: RPO is "how many hours of transactions could we lose and re-key?" (for a bank, close to
zero); RTO is "how long can the ATMs be dark?"

### DR sites
| Site | What's there | Time to switch over | Cost |
| --- | --- | --- | --- |
| **Cold site** | Space, power, cooling, maybe connectivity. No equipment or data. | Days to weeks | Lowest |
| **Warm site** | Equipment installed, data not current (restored from backups). | Hours to days | Middle |
| **Hot site** | Fully equipped, data replicated live or near-live. | Minutes | Highest |

Pick the cheapest site that still meets your RTO and RPO.

### High-availability approaches
- **Active-active:** two (or more) systems share the load all the time. If one fails, the others carry
  everything. No idle hardware, but each must have spare capacity, or a failure overloads the survivors.
- **Active-passive:** one system works, a standby waits and takes over on failure. Simpler, but the
  standby sits idle, and failover takes a moment.

### Testing the plan
- **Tabletop exercise:** people sit around a table and talk through a scenario ("the main site has
  flooded; what do you do at hour 1?"). Cheap, finds gaps in roles and communication, touches no systems.
- **Validation tests:** actually exercise the plan: restore backups and check the data, fail over to the
  DR site, confirm RTO and RPO are really met. An untested backup is a hope, not a plan.

### Remote access and management (objective 3.5)
A **VPN** (virtual private network) builds an encrypted tunnel across an untrusted network.
- **Site-to-site VPN:** connects whole networks, e.g. branch office router to head-office firewall,
  usually with IPsec. Users don't run anything; it's always on between the gateways.
- **Client-to-site VPN** (remote access): one user's device connects to the company network with VPN
  client software.
  - **Clientless VPN:** no installed client; the user logs in to a web portal over HTTPS (TLS) and
    reaches specific internal web apps through the browser.
  - **Full tunnel:** *all* the user's traffic, internet included, goes through the VPN. Company security
    sees and filters everything; but it uses more company bandwidth.
  - **Split tunnel:** only traffic for company networks uses the VPN; everything else goes straight out
    the user's home connection. Faster and lighter, but internet traffic bypasses company security.

**Connection methods** for managing devices:
- **SSH** (TCP 22): encrypted command line. The standard. (Never Telnet, port 23, which is plain text.)
- **GUI** (graphical user interface): the device's web admin page, ideally over HTTPS.
- **API:** programs (scripts, automation tools) configure devices through a structured interface,
  which is how large networks are managed at scale.
- **Console:** a direct serial connection to the device's console port, with a console (rollover) or USB
  cable. Works even when the device has no network configuration at all.

**Jump box / jump host:** a single hardened server admins must log in to first, and *from which* they
reach management interfaces. One place to enforce MFA, log every session, and keep management ports
closed to everyone else.

**In-band vs out-of-band management:**
- **In-band:** you manage the device over the same network it serves. If the network breaks, you lose
  access exactly when you need it.
- **Out-of-band (OOB):** a separate path: a dedicated management network, a console server, or a
  cellular modem plugged into console ports. You can fix a router even when the production network is down.

## Example
A small FinTech firm writes its DR and access plan:
1. The payments database has **RPO 5 minutes** and **RTO 1 hour**, so nightly backups to a **cold site**
   won't do. They choose a **hot site** with continuous replication, run **active-passive**.
2. The marketing website has RTO 2 days: backups and a **warm** setup are enough.
3. A **tabletop** reveals nobody knows who declares a disaster. Fixed. A quarterly **validation test**
   fails over to the hot site and times it: 40 minutes, within RTO.
4. Staff use a **client-to-site, full-tunnel** VPN so all traffic passes company filtering. The branch
   uses a **site-to-site** IPsec VPN.
5. Admins reach switches only via **SSH from a jump box** with MFA; each core device also has a console
   server on a cellular link for **out-of-band** access.

## Practice
1. The business can lose at most 15 minutes of data. Which metric is that?
2. Which DR site has hardware ready but needs data restored from backup?
3. Two firewalls both pass traffic and share the load. Active-active or active-passive?
4. A remote worker's Netflix traffic goes straight to the internet while company traffic uses the VPN. Which tunnel mode?
5. Which management method still works when the device has no IP configuration?

*Answers:* RPO · warm site · active-active · split tunnel · console (out-of-band, serial)

## Apply it
On your NixOS laptop and home gear:
1. Write a one-page DR plan for your own data: what's your RPO for photos and documents? Your RTO for the
   laptop itself? Does your NixOS config in git (plus backups of `/home`) meet them?
2. Run a mini **validation test**: restore one file from your backup and open it.
3. `ss -tlnp | grep :22` shows whether your laptop runs an SSH server. If it does, check your NixOS
   `services.openssh` settings: is password login disabled and key login used?
4. If you have a VPN (WireGuard, Tailscale or similar), run `ip route` with it on: is it full tunnel
   (default route via the VPN interface) or split tunnel (only some prefixes)?

## Bridges
RPO and RTO come straight from banking regulation and business-continuity planning, and Security+ tests
them again. Jump boxes and out-of-band access are the standard way into OT networks, where nothing on the
plant floor should be reachable directly from the office or internet.

## Summary
- RPO = acceptable data loss (time); RTO = acceptable downtime; MTTR = average repair time; MTBF = average time between failures.
- Cold site = space only; warm = equipment, stale data; hot = ready with live data. Active-active shares load; active-passive keeps a standby.
- Tabletop exercises talk through a scenario; validation tests actually restore and fail over.
- Site-to-site joins networks; client-to-site joins a user (clientless via browser). Full tunnel sends everything through the VPN; split tunnel only company traffic.
- Manage via SSH, GUI, API or console; funnel admins through a jump box; out-of-band access survives a network outage.
