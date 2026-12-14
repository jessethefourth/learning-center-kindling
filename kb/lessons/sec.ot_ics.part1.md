---
id: lesson.sec_ot_ics.part1
topic: sec.ot_ics
part: 1
title: "How OT differs from IT: ICS, SCADA, PLCs and the Purdue model"
est_minutes: 35
objectives: [cert.comptia_cysa_plus:1.1]
sources:
  - https://csrc.nist.gov/pubs/sp/800/82/r3/final
  - https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf
  - https://www.isa.org/documents/d/isa-public/isagca-quick-start-guide
  - https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml
  - https://www.comptia.org/en-us/certifications/cybersecurity-analyst/v4/
---

## Learn
CySA+ objective 1.1 lists **critical infrastructure concepts: operational technology (OT), industrial
control systems (ICS) and supervisory control and data acquisition (SCADA)**. As an analyst you won't
program a PLC, but you must know why the same alert means something very different on a plant network.

NIST SP 800-82 Rev. 3, *Guide to Operational Technology (OT) Security* (September 2023), defines OT as
programmable systems or devices that interact with the physical environment, or manage devices that do.
That covers factories and utilities, but also building automation, transportation, physical access
control and environmental monitoring. In IT, an attack costs data; in OT, it can move a valve, stop a
pump or disable a safety system.

### The cast of characters
| Term | What it is | IT analogy |
| --- | --- | --- |
| **PLC** (programmable logic controller) | Rugged computer that reads sensors and drives actuators (motors, valves) in a tight loop | A dedicated appliance running one program forever |
| **RTU** (remote terminal unit) | Field controller at a remote site, built for telemetry over long links | Branch-office router plus data logger |
| **IED** (intelligent electronic device) | Smart field device such as a protective relay in a substation | A sensor with its own brain |
| **HMI** (human-machine interface) | The operator's screen: values, alarms, buttons | The front-end dashboard |
| **Engineering workstation** | PC that programs and configures controllers | The admin's jump box, and a top attacker target |
| **Data historian** | Database of process values over time; often shared with business users | The reporting database that bridges IT and OT |
| **SCADA** | Supervises *dispersed* assets (pipelines, grids, water) from a control center | A WAN-wide monitoring and control platform |
| **DCS** (distributed control system) | Controls a process within *one site* (a refinery, a plant) | A campus-scale system |
| **SIS** (safety instrumented system) | Independent system that brings the process to a safe state when limits are exceeded | The circuit breaker of the process: last line of defense |

### Why OT is different (NIST SP 800-82r3, Table 1)
| | IT | OT |
| --- | --- | --- |
| Priority | Confidentiality and integrity of data | **Human safety first**, then protection of the process |
| Timing | Delay and jitter often acceptable | Real-time; delay can be unacceptable |
| Availability | Rebooting is a normal fix | Reboots may not be acceptable; outages are planned days or weeks ahead |
| Change | Patches rolled out quickly, often automated | Changes thoroughly tested, deployed incrementally, often by the vendor; unsupported OSs are common |
| Resources | Room to add agents and security tools | Devices may lack memory and CPU for security software |
| Lifetime | About 3 to 5 years | About 10 to 15 years |
| Location | Local and easy to reach | Can be remote, isolated and hard to reach |

The ISA Global Cybersecurity Alliance's guide puts it as **SIAC** (safety, integrity, availability,
confidentiality) instead of CIA: the order of priorities is flipped.

Analogy (kitchen): IT is the office that does the restaurant's payroll; if it's down for an hour you
catch up later. OT is the walk-in cooler and the gas range: you can't "reboot" the cooler during
service, and a wrong setting is a food safety or fire problem, not a data problem.

### Protocols built for trust
Industrial protocols such as **Modbus** and **DNP3** (Distributed Network Protocol 3) were designed for
closed serial networks. NIST notes that many Level 0 devices and protocols **cannot authenticate**, which
leaves data open to replay, modification or spoofing. Anyone who can reach a controller on the network can
often send it valid commands. Network position is the security boundary, which is why segmentation
matters so much.

### The Purdue model: a map of levels
NIST SP 800-82r3 suggests organizing OT network segmentation with an industry model such as the
**Purdue model** (or ISA-95 levels). Commonly described levels:
- **Level 0:** field I/O: sensors and actuators.
- **Level 1:** basic control: PLCs, RTUs.
- **Level 2:** supervisory control: HMIs, SCADA servers, engineering workstations.
- **Level 3:** site operations: historians, plant-wide servers.
- **DMZ (often called 3.5):** the enforcement boundary between plant and business.
- **Levels 4–5:** enterprise IT: email, ERP, the internet.

NIST's rule of thumb: firewall rules should only permit connections between **adjacent** levels, so a
Level 4 business PC never talks directly to Level 2, 1 or 0 devices.

## Example: one alert, two worlds
A SIEM (security information and event management) rule fires: "Host 10.20.1.15 made 400 TCP connections
to port 502 in one minute."
- On an office network: likely a scanner or misbehaving app; isolate the host and investigate.
- On a plant network: port 502 is Modbus/TCP. 10.20.1.15 is the engineering workstation at Level 2,
  polling PLCs. Is this its normal polling, or a new pattern? Before isolating it, check with operations:
  pulling the HMI or engineering station offline can cost operators their **view** of the process. The
  analyst's first move is to compare against the OT baseline and call the control room, not to pull the cable.

## Practice
1. Which system's job is to bring a process to a safe state when limits are exceeded?
2. SCADA or DCS: a water utility monitoring 60 pump stations across a county?
3. Per NIST SP 800-82r3, what comes first in OT risk management?
4. Why can't many OT devices simply get an endpoint security agent?
5. Under Purdue-style segmentation, should a Level 4 ERP server talk directly to a Level 1 PLC?
6. Which OT asset bridges plant data to business users and so is a common pivot point?

*Answers:* the SIS (safety instrumented system) · SCADA (dispersed assets) · human safety, followed by protection of the process · they often lack memory and CPU, run proprietary or unsupported OSs, and changes must be vendor-tested · no, only adjacent levels should communicate, through the DMZ · the data historian.

## Apply it
Paper exercise, no equipment: pick a building you know (an office, a school or a hospital kitchen) and
draw its likely OT on one page using Purdue levels. Include at least: HVAC controllers and sensors
(Levels 0–1), the building management system workstation (Level 2), a historian or energy-reporting server
(Level 3), a DMZ, and the corporate network (Level 4). Draw only the arrows that should exist between
adjacent levels, and circle any device you think would be most valuable to an attacker (hint: the
engineering workstation). Keep the drawing: Part 2 turns it into zones and conduits.

## Bridges
This is where the electrician path and the security path meet (bridge "Securing the physical world"):
knowing how a motor starter or PLC output actually moves equipment changes how seriously you take an
"unauthorized write" alert. Building automation (bridge "Smart buildings") is the OT most IT staff meet first.

## Summary
- OT = programmable systems that interact with the physical world: ICS (SCADA, DCS, PLCs), building automation, access control.
- OT priorities flip: human safety, then the process; availability and real-time behavior beat confidentiality.
- OT changes slowly: long lifetimes (10–15 years), tested vendor patches, limited resources for security tools.
- Legacy protocols like Modbus and DNP3 often lack authentication, so network position is the boundary.
- The Purdue model maps levels 0 (field) to 4–5 (enterprise); traffic should only flow between adjacent levels via a DMZ.
