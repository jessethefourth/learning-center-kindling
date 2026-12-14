---
id: lesson.sec_security_architecture.part1
topic: sec.security_architecture
part: 1
title: "Architecture models and their security trade-offs"
est_minutes: 35
objectives: [cert.comptia_security_plus:3.1]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://csrc.nist.gov/pubs/sp/800/145/final
  - https://csrc.nist.gov/pubs/sp/800/82/r3/final
---

## Learn
Security+ objective 3.1 asks you to **compare and contrast** architecture models: not "which one is
secure" but "what does each one change about who protects what, what can break, and what it costs".
You met the cloud service models (IaaS, PaaS, SaaS) and SDN in *Cloud and modern networks*; here we
look at them through a security lens.

**Analogy (kitchens):** owning your restaurant (on-premises) means you fix the walk-in cooler
yourself. Renting a commissary kitchen (IaaS) means the landlord keeps the building and power on, but
your food safety is still yours. Ordering from a caterer (SaaS) hands over almost everything, except
choosing who is allowed to place orders on your account. The risk never disappears; it moves.

### Cloud: the responsibility matrix
NIST SP 800-145 defines three service models (IaaS, PaaS, SaaS) and four deployment models
(public, private, community, hybrid). The **shared responsibility model** (or *responsibility matrix*)
splits the work:

| Layer | On-prem | IaaS | PaaS | SaaS |
| --- | --- | --- | --- | --- |
| Physical, power, hypervisor | You | Provider | Provider | Provider |
| Operating system, patching | You | **You** | Provider | Provider |
| Application code | You | You | **You** | Provider |
| Data, identities, access settings | You | You | You | **You** |

The bottom row never moves: **you always own your data and who can reach it.** Most cloud breaches
are customer misconfigurations (a public storage bucket, an over-permissive role), not provider failures.

- **Hybrid** (on-prem plus cloud) adds a *connection* to secure and two sets of tools and policies that
  must stay consistent; identity federation between them becomes critical.
- **Third-party vendors** (a SaaS app, a managed service provider) bring supply-chain risk: you inherit
  their weaknesses, so contracts, audits (for example SOC 2 reports) and right-to-audit clauses matter.

### Infrastructure as code, serverless, microservices
- **Infrastructure as code (IaC):** servers, networks and firewall rules described in files and built
  by tools (Terraform, Ansible, or your own NixOS configuration). Security win: reviewable, repeatable,
  no drift between "what we think is deployed" and reality. Risk: a mistake or a leaked secret in the
  template is copied everywhere at once.
- **Serverless** (functions as a service): you upload a function; the provider runs it on demand.
  No OS for you to patch, but you lose visibility (no host to put an agent on), and the risk shifts to
  function permissions, event inputs and dependencies.
- **Microservices:** an app split into small services talking over APIs. Each can be scaled, updated
  and isolated separately (a breach of one need not be a breach of all), but the attack surface grows:
  many APIs, service-to-service authentication, and more logs to correlate. Compare a **monolith**,
  one big application: fewer moving parts, but one flaw can expose everything.

### Network infrastructure
- **Physical isolation / air gap:** no network path at all to other networks. Strongest separation,
  but data still crosses on USB drives (the classic air-gap bypass) and updates are painful.
- **Logical segmentation:** VLANs, subnets and firewall rules on shared hardware. Cheaper and flexible,
  but only as good as its configuration.
- **Software-defined networking (SDN):** a central controller (control plane) programs the switches
  (data plane). Consistent policy everywhere, but the controller becomes a high-value target.

### On-premises, centralized vs decentralized
- **On-premises:** full control and visibility, data stays in your building (helpful for sovereignty),
  but you pay for everything up front and own all patching, power and physical security.
- **Centralized** (one data center, one identity system, one SIEM): easier to manage and monitor, but
  a single point of failure and a single prize. **Decentralized** (many sites, edge computing,
  blockchain-style systems): more resilient and closer to users, but harder to keep consistent.

### Virtualization and containers
- **Virtualization:** a hypervisor runs full virtual machines (VMs), each with its own OS. Strong
  isolation; risks are **VM escape** (breaking out to the hypervisor) and **VM sprawl** (forgotten,
  unpatched VMs).
- **Containers** (Docker, Podman): share the host's kernel and package only the app and its libraries.
  Lighter and faster, but isolation is weaker than a VM: a kernel flaw affects every container, and
  images pulled from public registries may carry vulnerabilities or malware. Scan images, run as
  non-root, keep them minimal.

### IoT, ICS/SCADA, RTOS and embedded systems
- **IoT** (Internet of Things: cameras, smart plugs): weak default credentials, rare updates, often
  cloud-dependent. Put them on their own segment.
- **ICS/SCADA** (industrial control systems / supervisory control and data acquisition, covered in
  *OT/ICS security* and NIST SP 800-82): availability and safety come first; patching may need a
  plant shutdown, so compensating controls (segmentation, monitoring) carry the load.
- **RTOS** (real-time operating system: medical pumps, car brakes, PLCs): must respond within strict
  time limits, so heavy security software may be impossible.
- **Embedded systems:** a computer built into a product, often with firmware that cannot be patched.

### The considerations the exam names
For any model, weigh: **availability, resilience, cost, responsiveness, scalability, ease of
deployment, risk transference** (moving risk to a provider or insurer), **ease of recovery, patch
availability, inability to patch, power and compute**. V8 groups these as *technical* considerations
(patching, compute, power, scalability) and *business* considerations (cost, risk transference,
deployment speed). Example: an IoT sensor scores well on cost and power but badly on patch
availability; serverless scores well on scalability and patching but poorly on visibility.

## Example: choosing a model for a small credit union app
A credit union wants a member-facing loan calculator and a back-end loan-approval system.
1. **Loan calculator** (public data, spiky traffic): serverless in a public cloud. Scales with demand,
   no OS to patch; the team must lock down the function's permissions and validate its inputs.
2. **Loan approval** (regulated financial data, steady load): IaaS VMs in a private or hybrid setup,
   or on-prem. The team keeps control of OS hardening, logging and where the data lives; the
   responsibility matrix says they patch the OS.
3. **Branch ATMs and cameras** (embedded/IoT): separate segments, no internet access except to their
   management servers, because firmware updates are slow and sometimes impossible.
4. **Build it all with IaC**, with templates reviewed like code and secrets kept out of the repo.
The trade-off they accepted: more vendors (supply-chain risk) in exchange for less patching work.

## Practice
1. In PaaS, who patches the operating system? Who controls user access to the data?
2. A team finds that a template copied a wide-open firewall rule to 40 servers at once. Which model's
   risk is this?
3. Why are containers considered less isolated than VMs?
4. A water plant's PLCs can't be patched until next year's shutdown. Name the consideration and one
   compensating control.
5. Which network approach gives the strongest separation, and what is its classic bypass?
6. Centralized SIEM and identity: name one benefit and one drawback.

*Answers:* the provider patches the OS; you (the customer) control access to data · infrastructure as code (a flaw in one template is replicated everywhere) · they share the host kernel, so a kernel flaw affects all containers · inability to patch; segmentation or monitoring (other valid answers: allow-listing, strict remote access) · an air gap; removable media such as USB drives · easier to manage and monitor; single point of failure and a single high-value target.

## Apply it
Write a one-page "architecture card" for Kindling. Read `docs/ARCHITECTURE.md`, then answer:
which model is it (on-prem, single host, centralized)? Who is responsible for each row of the
responsibility table above (hint: you are every column)? Which of the exam's considerations is it
strong on (cost, ease of recovery thanks to `make backup`) and weak on (availability: one machine)?
Then do the same for your NixOS configuration: which parts are infrastructure as code, and what would
a mistake in it affect?

## Bridges
*Cloud and modern networks* taught the service models; this part adds the security split. *OT/ICS
security* goes deeper on the plants and buildings where "inability to patch" is normal, and FinTech
security leans on the third-party vendor ideas when banks adopt SaaS.

## Summary
- The responsibility matrix moves OS and app duties to the provider as you go IaaS → PaaS → SaaS; data and access stay yours.
- IaC, serverless and microservices trade patching work for new risks: template errors, lost visibility, more APIs.
- Air gaps isolate best (bypassed by removable media); logical segmentation and SDN are cheaper but rely on configuration.
- Containers share a kernel; VMs isolate more strongly but sprawl.
- IoT, ICS/SCADA, RTOS and embedded systems often can't be patched, so compensating controls carry the load.
