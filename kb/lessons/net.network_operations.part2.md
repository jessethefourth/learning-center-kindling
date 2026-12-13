---
id: lesson.net_network_operations.part2
topic: net.network_operations
part: 2
title: "Network monitoring: SNMP, flows, logs and SIEM"
est_minutes: 45
objectives: [cert.comptia_network_plus:3.2]
sources:
  - https://www.rfc-editor.org/rfc/rfc3411
  - https://www.rfc-editor.org/rfc/rfc3414
  - https://www.rfc-editor.org/rfc/rfc3416
  - https://www.rfc-editor.org/rfc/rfc1901
  - https://www.rfc-editor.org/rfc/rfc7011
  - https://www.rfc-editor.org/rfc/rfc5424
---

## Learn
You can't fix what you can't see. Monitoring answers three questions: **is it up**, **is it healthy**,
and **is anything strange happening**.

### SNMP (Simple Network Management Protocol, UDP 161/162)
The classic way to read numbers from network devices.
- A **manager** (the monitoring server) **polls** an **agent** on each device, asking "what's your CPU?
  how many bytes on port 3?" Polls go to the agent on **UDP 161**.
- A **trap** is the agent speaking first: "port 3 just went down!" Traps go to the manager on **UDP 162**.
  Traps mean you hear about problems immediately, not at the next poll.
- The **MIB (management information base)** is the catalogue of everything a device can report. Each
  item has an **OID** (object identifier), a long dotted number like `1.3.6.1.2.1.1.3.0` (system uptime).
- **Versions:**
  - **v2c** authenticates with a **community string**, basically a shared password sent in **plain
    text**. The infamous defaults are `public` (read-only) and `private` (read-write). Change them, or
    better, don't use v2c.
  - **v3** adds real **authentication** (usernames with hashed message checks such as SHA) and
    **encryption** (privacy, e.g. AES). Its security levels: noAuthNoPriv, authNoPriv, authPriv. Use
    authPriv.

### Other monitoring methods
- **Flow data** (NetFlow, IPFIX (RFC 7011), sFlow): summaries of conversations, like a phone bill. Who
  talked to whom, on which ports, how many bytes, when. No contents. Great for "what's eating the
  bandwidth?" and for spotting unusual connections.
- **Packet capture:** the full contents, like a recording of the call. Detailed but huge; used for
  deep troubleshooting and forensics.
- **Baseline metrics:** what "normal" looks like (CPU 20%, uplink 300 Mbps at 10:00 on weekdays). You
  can't call something abnormal without a baseline.
- **Anomaly alerting/notification:** alerts when metrics stray from the baseline or cross a threshold,
  sent by email, chat, SMS or a ticket.
- **Log aggregation:** collecting logs from every device in one place.
  - A **syslog collector** receives syslog messages (**UDP 514**, RFC 5424) from devices. Syslog has
    severity levels **0 Emergency** to **7 Debug** (0 Emergency, 1 Alert, 2 Critical, 3 Error,
    4 Warning, 5 Notice, 6 Informational, 7 Debug). Lower number = worse.
  - A **SIEM (security information and event management)** collects logs too, but also **correlates**
    them across sources ("failed VPN logins from one IP, then a successful one, then a new admin
    account"), alerts, and keeps them for investigation and compliance.
- **API integration:** modern devices and cloud services expose an **API** (application programming
  interface: a structured way for programs to ask for data or make changes, usually over HTTPS with JSON).
  Monitoring tools pull data from it, or push alerts into ticketing systems.
- **Port mirroring** (SPAN on Cisco): the switch copies traffic from one port or VLAN to another port
  where a capture tool or IDS listens. Cheaper than a tap, but it can drop copies when busy.

### Monitoring solutions
- **Network discovery:** finding what's on the network. **Ad hoc** = run when needed (a quick scan after
  an incident). **Scheduled** = runs regularly to catch new or rogue devices.
- **Traffic analysis:** what kinds of traffic, from whom, to where (flows and captures).
- **Performance monitoring:** latency, jitter, loss, utilization, CPU and memory over time.
- **Availability monitoring:** is it up? Pings, SNMP polls and service checks, reported as uptime %
  against the SLA.
- **Configuration monitoring:** detecting config changes and drift from the golden config (Part 1).

Banking analogy: availability monitoring is "is the ATM online?"; performance is "how long do
withdrawals take?"; flow data is the transaction ledger; the SIEM is the fraud team correlating a card
used in two countries in an hour.

## Example
Monday 09:12 a trap arrives: `linkDown` on the core switch's uplink to building B.
1. **Availability monitoring** turns building B's switch red: unreachable.
2. **Syslog collector** shows, at 09:11, severity 3 (Error) messages about the uplink transceiver.
3. **Flow data** shows building B's traffic dropped to zero at 09:11; nothing unusual before. Not an attack.
4. A technician replaces the optic; the trap `linkUp` arrives at 09:40.
5. **Performance monitoring** shows utilization back to its **baseline**. The SIEM correlation rules
   didn't fire, which fits a hardware fault. The incident is documented with the timeline from the logs
   (which only lines up because every device uses NTP).

## Practice
1. Which UDP port does an SNMP manager listen on for traps?
2. Why is SNMPv2c considered insecure?
3. You want to know which host used the most bandwidth yesterday, without storing packet contents. Which method?
4. Which syslog severity is worse: 2 or 5?
5. A tool runs every night to find new devices on the LAN. Ad hoc or scheduled discovery?

*Answers:* 162 · community strings travel in plain text and there's no encryption · flow data (NetFlow/IPFIX/sFlow) ·
2 (Critical) · scheduled

## Apply it
On your NixOS laptop:
1. `journalctl -p 3 -b` shows this boot's log entries at severity Error (3) or worse. `journalctl -p 4`
   adds warnings. These are the same 0–7 levels syslog uses.
2. Set a baseline: run `ping -c 100 <your router>` at a quiet time and write down avg and mdev. Repeat
   during an evening of streaming. That's baseline vs load.
3. If your router supports SNMP, enable **v3 only** for your laptop, then
   `nix-shell -p net-snmp --run 'snmpwalk -v3 -l authPriv -u <user> -a SHA -A <authpass> -x AES -X <privpass> <router-ip> 1.3.6.1.2.1.1'`
   reads its system group. Turn it off afterwards if you won't use it.

## Bridges
The SIEM is the CySA+ analyst's main screen: this lesson is the plumbing that feeds it. OT networks rely
heavily on passive monitoring (port mirrors, taps, flow data) because actively polling old controllers
can upset them.

## Summary
- SNMP: manager polls agents on UDP 161, agents send traps to UDP 162; MIBs define OIDs. v2c uses plain-text community strings; v3 adds authentication and encryption.
- Flow data = who talked to whom (metadata); packet capture = full contents; port mirroring copies traffic to a monitor port.
- Baselines make anomaly alerts possible. Syslog (UDP 514) severities run 0 Emergency to 7 Debug; a SIEM correlates and alerts across logs.
- APIs connect tools. Discovery can be ad hoc or scheduled. Monitor traffic, performance, availability and configuration.
