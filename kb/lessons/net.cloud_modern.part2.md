---
id: lesson.net_cloud_modern.part2
topic: net.cloud_modern
part: 2
title: "Modern networks: SDN, VXLAN, zero trust and infrastructure as code"
est_minutes: 45
objectives: [cert.comptia_network_plus:1.8]
sources:
  - https://www.rfc-editor.org/rfc/rfc7426
  - https://www.rfc-editor.org/rfc/rfc7348
  - https://csrc.nist.gov/pubs/sp/800/207/final
  - https://www.gartner.com/en/information-technology/glossary/secure-access-service-edge-sase
  - https://git-scm.com/book/en/v2
  - https://nixos.org/manual/nixos/stable/
---

## Learn
The common thread: networks are becoming **software that is managed centrally and described in files**.
You already live this. Your NixOS laptop is defined by a config file in git; you change the file, rebuild,
and the machine matches it. Modern networks work the same way at scale.

**SDN (software-defined networking)** separates a device's jobs into planes (RFC 7426):
- **Data plane:** actually forwards packets (fast, in hardware).
- **Control plane:** decides *where* packets should go (routing tables, MAC learning).
- **Management plane:** how admins configure and monitor the device.

In SDN, a central **controller** runs the control plane for many switches and pushes forwarding decisions
down to them. You change policy once, in one place, instead of logging in to 200 switches.

**SD-WAN** applies SDN to the **WAN** (the links between sites and to the internet). Four features to know:
- **Application aware:** it recognizes the application (video calls, card payments, backups) and picks the
  best link for each, e.g. calls on the lowest-latency link, backups on the cheapest.
- **Zero-touch provisioning:** a new branch box is shipped unconfigured; someone plugs it in, it phones home
  to the controller and downloads its config. No engineer on site.
- **Transport agnostic:** it uses any link (MPLS, broadband, LTE/5G) and builds encrypted tunnels over
  all of them, so you can mix cheap and premium circuits.
- **Central policy management:** one console sets rules for every site.

**VXLAN (virtual extensible LAN, RFC 7348)** solves two data center problems. Ordinary VLANs have a
12-bit ID, so at most 4094 usable VLANs; VXLAN uses a 24-bit ID (the VNI), about 16 million segments, enough
for cloud multitenancy. And it does **layer 2 encapsulation**: it wraps a whole Ethernet frame inside a UDP
packet (destination port 4789) so it can cross a routed layer 3 network. That makes **DCI (data center
interconnect)** possible: stretching the same layer 2 segment between two data centers so a VM can move
between them and keep its IP address.

**Zero trust architecture (ZTA, NIST SP 800-207)**: "never trust, always verify". Being inside the
network grants nothing. Every request is checked:
- **Policy-based authentication:** the decision uses context, not just a password: who the user is, the
  device's health, location, time and behavior.
- **Authorization:** checked per request and per resource, continuously, not once at login.
- **Least privilege access:** access to the one app needed, not the whole network (unlike a classic VPN).

**SASE (secure access service edge)** delivers networking and security together from the cloud, close to
the user wherever they are: SD-WAN plus cloud security services such as a secure web gateway (URL and
content filtering), a cloud firewall, a CASB (controls use of SaaS apps) and **ZTNA** (zero trust network
access, the replacement for VPN). **SSE (security service edge)** is the security half of SASE without
the SD-WAN networking.

**Infrastructure as code (IaC)** means network and server setups are written as text files and applied by
tools, instead of clicked or typed by hand.
- **Automation:** a tool applies the files to many devices the same way every time.
- **Playbooks / templates / reusable tasks:** a **playbook** (Ansible's term) is an ordered list of
  tasks; a **template** is a config with blanks (hostname, IP) filled per device; a **reusable task** is
  written once and used everywhere. Your NixOS modules are reusable pieces.
- **Configuration drift / compliance:** **drift** is when a device's live config no longer matches the
  file, usually because someone changed it by hand. IaC tools detect drift and put it back, and the files
  prove compliance to an auditor.
- **Upgrades:** change a version number in the file, test, roll out to all devices; roll back to the old
  file if it fails (like booting a previous NixOS generation).
- **Dynamic inventories:** instead of a hand-kept list of devices, the tool asks the cloud API or a
  database "what exists right now?", so new servers are managed automatically.

**Source control** is how the IaC files are managed, almost always with git:
- **Version control:** every change is recorded with who, when and why, and can be undone.
- **Central repository:** one shared copy (on GitHub, GitLab or a company server) that everyone pulls
  from and pushes to: the single source of truth.
- **Branching:** make changes on a separate line of work, test, then merge into the main branch.
- **Conflict identification:** if two people change the same lines, git stops and marks the conflict
  for a human to resolve, so one change never silently overwrites another.

## Example
A bank's network team needs to block a new malicious domain at 40 branches.
1. Old way: an engineer logs in to 40 firewalls by hand. Two get typos; one is forgotten. That is drift.
2. IaC way: create a branch `block-bad-domain` in the central repository.
3. Edit the shared URL-filter template once, adding the domain.
4. Open a merge request; a colleague reviews it. Git reports a **conflict**: someone else edited the same
   list today. Resolve it by keeping both entries.
5. Merge to main. Automation runs the playbook against the **dynamic inventory**, which already includes the
   branch that opened yesterday through **zero-touch provisioning**.
6. The SD-WAN controller's **central policy** pushes it to every site; a nightly drift check confirms all 40
   match, which is the evidence for the auditor.

## Practice
1. Which SD-WAN feature lets a new branch router configure itself when plugged in?
2. How many bits is a VXLAN network identifier, and what does VXLAN carry inside UDP?
3. Someone fixed a switch by hand at 2 a.m. and never updated the repository. What's the term?
4. SASE minus SD-WAN is called what?
5. In zero trust, a user on the office LAN asks for the payroll app. Does being on the LAN help?

*Answers:* zero-touch provisioning · 24 bits; whole layer 2 Ethernet frames · configuration drift · SSE · no: every request is authenticated and authorized on its own context

## Apply it
Your NixOS setup is infrastructure as code. In your config repository (`~/nixos-config`):
1. `git log --oneline | head` is your version history; `git status` and `git diff` show uncommitted
   changes, which is drift between the repository and your running system.
2. Make a branch: `git switch -c try-change`. Make a harmless edit (add a package), then run
   `sudo nixos-rebuild build` (builds the result but does not activate it). Switch back with
   `git switch -` and delete the test branch with `git branch -D try-change` if you don't want it.
3. Practice conflict identification safely in a scratch repository: `mkdir /tmp/conflict && cd /tmp/conflict && git init`,
   commit a file, change the same line on two branches, merge, and read the `<<<<<<<` markers git adds.
4. List your NixOS generations (`sudo nix-env --list-generations --profile /nix/var/nix/profiles/system`):
   these are your upgrade rollback points.

## Bridges
Zero trust and SASE are the direction FinTech security teams are moving, replacing "trusted office LAN"
VPN models with per-app, per-request checks. In OT, IaC and drift detection give an auditable record of
every change to industrial network configs, which matters when a wrong change can stop a production line.

## Summary
- SDN centralizes the control plane; SD-WAN is application aware, zero-touch, transport agnostic, centrally managed.
- VXLAN wraps layer 2 frames in UDP (port 4789) with 24-bit IDs, enabling data center interconnect.
- Zero trust: policy-based authentication, per-request authorization, least privilege. SASE = SD-WAN + SSE.
- IaC: automation, playbooks/templates, drift detection, safe upgrades, dynamic inventories.
- Source control: version history, central repository, branching, conflict identification.
