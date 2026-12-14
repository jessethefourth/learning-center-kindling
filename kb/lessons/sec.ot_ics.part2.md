---
id: lesson.sec_ot_ics.part2
topic: sec.ot_ics
part: 2
title: "Defending OT: ISA/IEC 62443 zones, conduits and security levels"
est_minutes: 40
objectives: [cert.comptia_cysa_plus:1.1]
sources:
  - https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards
  - https://www.isa.org/documents/d/isa-public/isagca-quick-start-guide
  - https://csrc.nist.gov/pubs/sp/800/82/r3/final
  - https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf
  - https://wiki.wireshark.org/SampleCaptures
  - https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml
---

## Learn
Two documents shape OT defense, and both show up in job postings and CySA+-style scenarios:
- **ISA/IEC 62443:** a series of consensus standards for securing industrial automation and control
  systems (IACS) across their whole life cycle. It is developed mainly by the ISA99 committee and adopted
  by both ISA and the IEC, so the content is the same whichever publishes it.
- **NIST SP 800-82 Rev. 3** (*Guide to Operational Technology (OT) Security*, 2023): free US guidance
  that maps OT onto the NIST risk management and Cybersecurity Framework approach.

### ISA/IEC 62443: the shape of the series
The ISA Global Cybersecurity Alliance's quick start guide arranges the documents in four groups:
| Group | Example parts | Main audience |
| --- | --- | --- |
| 1. General | 1-1 Terminology, concepts and models | Everyone |
| 2. Policies and procedures | 2-1 security program for asset owners; 2-3 patch management; 2-4 requirements for service providers | Asset owners, service providers |
| 3. System | 3-2 security risk assessment for system design; 3-3 system security requirements and security levels | Asset owners, integrators, system suppliers |
| 4. Component | 4-1 secure product development life cycle; 4-2 technical requirements for components | Product suppliers |

It assigns responsibility to **roles**: the **asset owner** (accountable for the IACS and operates it),
**product suppliers**, **integration service providers** and **maintenance service providers**. Security
is shared, much like the cloud shared-responsibility model you know.

### Zones and conduits
- A **zone** groups assets (logical or physical) that share security requirements, based on risk,
  criticality, function, location or ownership.
- A **conduit** is a logical grouping of the communication channels that connect two or more zones and
  share security requirements. Think "the controlled pipe between rooms".
Part 3-2's risk assessment partitions the system under consideration into zones and conduits and assigns
each a **target security level**.

Analogy (bank branch): zones are the lobby, the teller line and the vault; conduits are the doors and the
pneumatic tube between them. You protect each room to its own level and control what passes through each door.

### Security levels (SL)
A security level measures confidence that a zone, conduit or component is free of vulnerabilities and
works as intended, defined by the attacker it should withstand:
| SL | Protects against |
| --- | --- |
| 1 | Casual or coincidental violation |
| 2 | Intentional violation with simple means, low resources, generic skills, low motivation |
| 3 | Intentional violation with sophisticated means, moderate resources, IACS-specific skills, moderate motivation |
| 4 | Intentional violation with sophisticated means, extended resources, IACS-specific skills, high motivation |

Three flavours: **SL-T** (target, from the risk assessment), **SL-C** (capability a product or system can
provide when properly configured) and **SL-A** (achieved, measured once it is running). The goal is
SL-A ≥ SL-T, using products whose SL-C supports it.

### The seven foundational requirements (FRs)
FR 1 Identification and authentication control · FR 2 Use control · FR 3 System integrity · FR 4 Data
confidentiality · FR 5 Restricted data flow · FR 6 Timely response to events · FR 7 Resource availability.

One more 62443 idea matters to an analyst: **essential functions** (the safety function, the control
function, and the operator's ability to view and manipulate the process). Losing them is called loss of
protection, loss of control and loss of view. Security measures must not block essential functions; for
example, access control must not stop operation, and a denial of service on the control or SIS network
must not stop safety functions from acting.

### NIST SP 800-82r3 defenses an analyst should know
- **Segmentation** by levels, tiers or zones, with a **DMZ** between IT and OT; firewall rules only between
  adjacent levels, and outbound rules as strict as inbound.
- **Unidirectional gateways (data diodes):** hardware that physically permits traffic in one direction
  only, for example historian data flowing *out* to IT with nothing able to come back in.
- **Passive monitoring first:** passive scanning watches existing traffic (SPAN ports or taps) and adds
  nothing to the network, which suits fragile devices. It can't see silent devices or encrypted traffic
  and may take days. **Active scanning** can make devices unstable or disturb the process, so NIST advises
  extreme caution and scheduling it during planned outages. Never point an aggressive scanner at a live PLC.
- **Centralized logging** and OT-aware IDS signatures for protocols such as Modbus and DNP3.

## Example: zoning a small water plant
- **Zone A, Enterprise** (Level 4): office PCs, email. SL-T 2.
- **Zone B, Plant DMZ**: historian replica, patch server, remote-access jump host with MFA.
- **Zone C, Control** (Levels 1–2): HMI, engineering workstation, PLCs. SL-T 3, because a skilled attacker
  here could change chemical dosing.
- **Zone D, Safety**: SIS, its own zone with the strictest conduit.
- **Conduits:** A↔B allows only HTTPS to the replica and the jump host; B↔C allows only historian
  collection and jump-host sessions to the engineering workstation; C↔D is read-only status, ideally
  through a data diode. No conduit links A directly to C.

## Practice
1. In 62443 terms, what is the pipe that carries traffic between two zones called?
2. A risk assessment says a zone needs SL 3; a PLC's datasheet claims SL 2 capability. Which SL types are being compared, and what's the gap?
3. Which foundational requirement does a firewall between zones mostly implement?
4. An analyst wants an asset inventory of a running plant without risking any device. Passive or active?
5. Which 62443 part covers secure product development for suppliers?
6. Name the three losses that correspond to the essential functions.

*Answers:* a conduit · SL-T (3) versus SL-C (2): the product alone can't meet the target, so compensating countermeasures are needed · FR 5 Restricted data flow · passive · Part 4-1 · loss of protection, loss of control and loss of view.

## Apply it
Simulator-and-capture work only, nothing connected to real equipment. Download two public DNP3 sample
captures from the Wireshark wiki (wiki.wireshark.org/SampleCaptures, DNP3 section) into an empty folder:
`dnp3_write.pcap` and `dnp3_select_operate.pcap`. Then read them offline:

```bash
nix shell nixpkgs#wireshark-cli -c tshark -r dnp3_select_operate.pcap
nix shell nixpkgs#wireshark-cli -c tshark -r dnp3_select_operate.pcap -Y dnp3 -V | grep -iE "function code|object"
```
Answer in your notes: which TCP port does DNP3 use here (IANA lists 20000)? Which function codes appear
(Select, Operate, Write)? What object does Select/Operate act on (a control relay output block, meaning
a command to switch an output)? Is there any field proving *who* sent the command? Then add zones and
conduits to your Part 1 building drawing and write one sentence on where these commands should be
allowed to come from.

## Bridges
Control relay outputs are the digital side of the relays and motor starters in elec.motors_controls
(bridge "Securing the physical world"). The zone-and-conduit habit is the same segmentation you used in
sec.network_defense, applied with safety as the top priority.

## Summary
- ISA/IEC 62443 is a four-group series (general, policies and procedures, system, component) built on shared roles: asset owner, product supplier, integrator, maintenance provider.
- Zones group assets with common security requirements; conduits are the controlled channels between them.
- Security levels 1–4 scale with the attacker's means, resources, skills and motivation; SL-T, SL-C and SL-A are target, capability and achieved.
- Seven FRs organize the technical requirements, from identification and authentication to resource availability.
- NIST SP 800-82r3: segment with a DMZ, consider data diodes, monitor passively, and treat active scanning on live OT with extreme caution.
