---
id: lesson.sec_security_architecture.part2
topic: sec.security_architecture
part: 2
title: "Securing the infrastructure: placement, failure modes, secure access and zero trust"
est_minutes: 40
objectives: [cert.comptia_security_plus:3.2]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://csrc.nist.gov/pubs/sp/800/207/final
---

## Learn
Objective 3.2 is a "given a scenario" objective: the exam describes a network and asks where a control
goes, how it should fail, or which access method fits. You know firewalls, VLANs, 802.1X and IDS/IPS
from *Network defense*; this part is about **choosing and placing** them.

**Analogy (banking):** a branch puts the guard at the door (inline, can stop people), the cameras on
the ceiling (passive, only watch), the vault in the back zone with its own lock, and a rule that if
the vault's time lock fails, it stays **shut**. Infrastructure design is the same set of decisions.

### Infrastructure considerations
- **Device placement:** put controls at the boundaries between zones: a firewall at the internet edge
  and between internal zones, a WAF in front of web servers, sensors where the traffic you care about
  actually flows.
- **Security zones:** group systems by trust and sensitivity (internet, screened subnet/DMZ, user LAN,
  server zone, management network, OT zone). Traffic between zones goes through a policy point.
- **Attack surface:** every open port, exposed service, API and account. Good architecture shrinks it:
  fewer internet-facing services, admin interfaces only on a management network.
- **Connectivity:** how zones and sites link (VPN, SD-WAN, direct cloud links), and what happens if a link fails.

### Device attributes: active vs passive, inline vs tap
| | Inline (in the traffic path) | Tap / monitor (copy of the traffic) |
| --- | --- | --- |
| Can block? | Yes (active: IPS, firewall) | No (passive: IDS, sensor) |
| If it fails or is slow | Traffic stops or slows | Traffic is unaffected; you just lose visibility |
| Gets traffic from | Sits between two segments | A network TAP or a switch SPAN (port mirror) |

### Failure modes: fail-open vs fail-closed
- **Fail-closed (fail-secure):** when the device fails, traffic is blocked. Protects confidentiality and
  integrity at the cost of availability. Right for a firewall protecting cardholder data.
- **Fail-open:** when it fails, traffic flows unchecked. Protects availability at the cost of security.
  Right where an outage is worse than a missed inspection (an IPS in front of a hospital's patient
  monitoring, or a door that must unlock in a fire, which is a life-safety rule).
The exam clue is the priority: "must stay available" → fail-open; "must never pass uninspected" → fail-closed.

### Network appliances (quick placement guide)
- **Jump server (jump box):** a hardened host in the management zone; admins connect to it first, then
  to servers. One place to log, patch and enforce MFA.
- **Proxy server:** forward proxy for users going out (filtering, caching, logging); reverse proxy in
  front of servers coming in (hides servers, terminates TLS).
- **Load balancer:** spreads traffic across servers (availability), can do TLS offload and health checks.
- **IDS/IPS and sensors:** IPS inline at chokepoints; IDS or sensors on taps where you want visibility.
- **Firewall types:** layer 4 (ports and addresses), layer 7 / **NGFW** (next-generation firewall:
  application aware, user aware, often with IPS built in), **WAF** (web application firewall: HTTP
  attacks like SQL injection), **UTM** (unified threat management: many functions in one small-office box,
  cheap but a single point of failure).
- **Port security:** 802.1X with EAP on switch ports, so an unknown device on a wall jack gets nothing.

### Secure communication and access
- **VPN:** an encrypted tunnel. *Site-to-site* links networks; *remote access* links a user. IPsec
  works at layer 3; TLS VPNs work through a browser or client over 443.
- **Tunneling:** wrapping one protocol in another (IPsec ESP, TLS, SSH). Full tunnel sends all traffic
  through the company (more control); split tunnel sends only company traffic (less load, less visibility).
- **SD-WAN** (software-defined WAN): steers branch traffic over several links (broadband, LTE, MPLS)
  by policy, often straight to the cloud.
- **SASE** (secure access service edge, "sassy"): SD-WAN plus cloud-delivered security (secure web
  gateway, CASB, firewall as a service, zero trust network access) at an edge near the user.

### Identity management in the architecture
Once users and apps live everywhere, **identity becomes the perimeter**. A central identity provider
(IdP) with single sign-on (SSO), MFA and conditional access (rules such as "managed device and normal
location, or deny") decides access for every app. Architecture questions often hinge on this: an
unmanaged laptop with a valid password should still be refused or limited.

### Zero trust architecture (NIST SP 800-207)
Zero trust assumes **no implicit trust** from network location: every request is authenticated and
authorized, per session, based on identity, device and context. SP 800-207 splits it into two planes:

**Control plane (decides):**
- **Policy engine (PE):** makes the grant/deny decision using policy plus signals (identity, device
  health, threat intel, behaviour).
- **Policy administrator (PA):** acts on that decision: sets up or tears down the session, issues
  tokens or credentials to the enforcement point.
- Together PE + PA form the **policy decision point (PDP)**.
- Exam phrases: **adaptive identity** (trust adjusted by context, such as location or device health),
  **threat scope reduction** (give only what is needed, so a compromise reaches little), **policy-driven
  access control** (decisions come from written policy, not network position).

**Data plane (enforces):**
- **Subject/system:** the user or device asking for access.
- **Policy enforcement point (PEP):** the gatekeeper in the traffic path that allows or blocks the
  session on the PA's instruction.
- **Implicit trust zone:** the small area *behind* the PEP where traffic is trusted; zero trust tries to
  make it as small as possible (ideally just the resource itself).

Memory hook: the PE is the loan committee that decides, the PA is the officer who writes up the
approval, and the PEP is the teller window that pays out only with that approval.

### Selecting effective controls
Choose controls that match the scenario's priority (availability vs confidentiality), sit where the
traffic is, and fail in the right direction. Defense in depth means layers, not duplicates.

## Example: a medical clinic redesign
A clinic has one flat network: front desk PCs, an EHR (electronic health record) server, Wi-Fi
cameras and a guest Wi-Fi.
1. **Zones:** guest (internet only), staff LAN, server zone (EHR), IoT zone (cameras), management.
2. **Edge:** NGFW, **fail-closed**, because patient records must never pass uninspected.
3. **Infusion pump network:** IDS on a SPAN port rather than an inline IPS, because a false positive
   that blocks pump traffic is worse than a delayed alert.
4. **Remote doctors:** no flat VPN onto the LAN. They reach the EHR through a zero trust access
   broker: the PE checks identity, MFA and device health; the PEP in front of the EHR admits only that session.
5. **Admins:** reach servers only through a jump server on the management zone.

## Practice
1. An IPS is inline in front of a stock trading platform where outages cost millions per minute. Which
   failure mode is likely chosen, and what is the trade-off?
2. Which device gets traffic from a SPAN port, an IDS or an IPS? Why can't it block?
3. In zero trust, which component makes the decision and which one enforces it?
4. A branch office wants internet traffic inspected in the cloud without backhauling to HQ. Which
   architecture fits?
5. What does a reverse proxy protect, and what does a forward proxy protect?
6. Why does zero trust try to shrink the implicit trust zone?

*Answers:* fail-open; availability is kept but traffic may pass uninspected during a failure · an IDS; it only sees a copy of the traffic, not the live path · the policy engine decides (with the policy administrator acting on it); the policy enforcement point enforces · SASE (SD-WAN plus cloud-delivered security) · a reverse proxy protects servers receiving inbound traffic; a forward proxy protects and controls users going outbound · anything inside it is trusted without checks, so a smaller zone limits how far an attacker can move.

## Apply it
Draw your home network as security zones on paper or in a text file: internet, router, trusted
devices, IoT (TV, smart plugs), guest, and your NixOS machine. Mark where each control sits (router
firewall, NixOS firewall in `networking.firewall`) and whether it is inline or passive, and decide how
it should fail. Then check Kindling's own zero-trust-style choice: with Kindling running, run
`ss -tlnp | grep -E ':8000|:5173'` and confirm it listens only on `127.0.0.1`, so the implicit trust
zone is a single machine. Note one change that would shrink your home's trust zones (for example,
moving IoT devices to the guest network).

## Bridges
*Network defense* covered the devices (firewalls, NAC, IDS/IPS); this part is where to put them and
how they fail. *OT/ICS security* is the classic home of fail-open decisions, and FinTech security uses
zero trust and segmentation to shrink PCI DSS scope.

## Summary
- Place controls at zone boundaries; shrink the attack surface by exposing fewer services.
- Inline/active devices can block but can stop traffic if they fail; tap/passive devices only watch.
- Fail-closed favours security, fail-open favours availability; read the scenario's priority.
- VPN, tunneling, SD-WAN and SASE secure connections; identity (IdP, SSO, MFA, conditional access) is the new perimeter.
- Zero trust: control plane (policy engine + policy administrator) decides, data plane (PEP) enforces, implicit trust zones stay tiny.
