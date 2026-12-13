---
id: lesson.net_network_operations.part1
topic: net.network_operations
part: 1
title: "Documentation, life cycle and change control"
est_minutes: 40
objectives: [cert.comptia_network_plus:3.1]
sources:
  - https://www.comptia.org/certifications/network
---

## Learn
Running a network is less about clever fixes and more about **knowing what you have and changing it
carefully**. Objective 3.1 is the paperwork that makes the rest possible.

### Documentation
- **Physical vs logical diagrams.** A **physical** diagram shows real things and where they are: which
  switch sits in which rack, which cable runs to which wall jack. A **logical** diagram shows how traffic
  flows: subnets, VLANs, routing, firewalls, regardless of where the boxes sit.
- **Rack diagram:** a front (and sometimes rear) view of each rack, unit by unit (**U**, 1.75 inches),
  showing what is mounted where, plus power and patch panels.
- **Cable maps and diagrams:** which patch-panel port goes to which jack, switch port and room. With a
  good cable map you don't need the toner.
- **Network diagrams by layer:**
  - **Layer 1:** physical media and connections (copper, fiber, which ports are cabled together).
  - **Layer 2:** switches, VLANs, trunks, STP root, MAC-level relationships.
  - **Layer 3:** subnets, IP addressing, routers and routing between networks.
- **Asset inventory:** a list of everything you own:
  - **Hardware** (model, serial, location),
  - **Software** (what's installed, which version),
  - **Licensing** (how many seats, when they expire),
  - **Warranty support** (when vendor support and replacements end).
- **IPAM (IP address management):** a tool or database that tracks which subnets exist, which addresses
  are used, by what, and which are free. It often ties into DHCP and DNS. A spreadsheet is the poor
  man's IPAM; duplicate-IP problems are the price.
- **SLA (service-level agreement):** a contract stating what a provider promises, e.g. 99.9% uptime,
  4-hour response to faults, and what happens (often service credits) if they miss it.
- **Wireless survey / heat map:** walking the site with a Wi-Fi analyzer and plotting signal strength on a
  floor plan. Red-to-blue colours show coverage and dead spots. Done before installing APs (to plan) and
  after (to verify).

### Life-cycle management
Every device has a life: buy, deploy, run, patch, retire.
- **EOL (end-of-life):** the vendor stops *selling* (and eventually making) the product.
- **EOS (end-of-support):** the vendor stops *supporting* it: no more patches, fixes or help. An EOS
  device is a growing security risk, because new vulnerabilities in it will never be fixed.
- **Software management:**
  - **Patches and bug fixes:** small updates to fix flaws, many of them security fixes.
  - **Operating system (OS):** upgrading the device's main software version (e.g. a switch OS release).
  - **Firmware:** low-level software inside hardware (NIC, AP, BIOS). Updating it can brick a device if
    power fails mid-flash, so it's scheduled and tested.
- **Decommissioning:** retiring a device safely: remove it from documentation, IPAM, DNS and monitoring,
  revoke its credentials and certificates, **wipe or destroy its storage** (configs hold passwords and
  keys), and record the disposal.

### Change management
Uncontrolled changes cause most outages. **Change management** is a formal process: someone submits a
**change request** (what, why, risk, rollback plan, when), it's reviewed and approved (often by a change
advisory board), carried out in a maintenance window, and closed. **Request process tracking / service
requests** means every change and request has a ticket you can follow from start to finish.

### Configuration management
Keeping device configurations known and recoverable:
- **Production configuration:** what is running on the device right now.
- **Backup configuration:** a saved copy, ideally automatic and off the device, so a dead switch can be
  replaced and restored in minutes.
- **Baseline / golden configuration:** the approved standard template (hardened settings, logging, NTP,
  banners) that every device of that type should match. Comparing production to the golden config
  reveals **drift**: changes no one approved.

Cooking analogy: the golden config is the restaurant's master recipe card; the production config is what
the line cook is actually making tonight; the backup is the photocopy in the office. Change management is
the chef signing off before anyone changes the recipe.

## Example
A branch office asks to replace its 8-year-old core switch.
1. **Inventory and life cycle:** the asset record shows the model went **EOS** last year, so no more
   security patches. That's the business case.
2. **Change request:** ticket raised with the plan, risk (branch offline for 30 minutes), rollback
   (re-cable the old switch), and a Saturday window. Approved.
3. **Configuration:** the new switch is built from the **golden config**, then the old switch's
   **backup config** supplies site-specific VLANs and port descriptions.
4. **Documentation:** the rack diagram, physical and L2 diagrams, and IPAM entry for the management IP
   are updated.
5. **Decommissioning:** the old switch is wiped, removed from monitoring and DNS, and its disposal noted.

## Practice
1. Which diagram would show subnets and routers but not rack positions?
2. A vendor will no longer release security patches for a firewall. Is that EOL or EOS?
3. Which document defines 99.95% uptime and penalties if missed?
4. You compare every switch's running config with the approved template. What is the template called?
5. Name two things to do before a decommissioned router leaves the building.

*Answers:* a logical (Layer 3) diagram · EOS · the SLA · the baseline/golden configuration · wipe or
destroy its storage, and remove it from documentation/IPAM/DNS/monitoring (also revoke its credentials)

## Apply it
Document your own home network:
1. Draw a **physical** diagram (modem, router, switch, APs, which device is in which room) and a
   **logical** one (your subnet from `ip -4 addr`, gateway from `ip route`, any guest network).
2. Build a mini **asset inventory** and **IPAM** sheet: `nix-shell -p nmap --run 'nmap -sn 192.168.1.0/24'`
   (your subnet) lists live hosts; record name, MAC, IP, and firmware version from each device's admin page.
3. Check your router vendor's site: is your model past EOL or EOS? When did it last get firmware?
4. Back up your router's configuration from its admin page. Your NixOS `configuration.nix` in git is
   already a golden config with change tracking.

## Bridges
FinTech auditors (PCI DSS, SOX) ask first for asset inventories, change tickets and config baselines,
so this "paperwork" is what passes an audit. In OT, EOS controllers often stay in service for years,
which is exactly why OT security leans on segmentation and monitoring instead of patching.

## Summary
- Physical diagrams show where things are; logical diagrams show how traffic flows. Know L1, L2 and L3 diagrams, rack diagrams and cable maps.
- Asset inventory covers hardware, software, licensing and warranty; IPAM tracks addresses; SLAs set provider promises; heat maps show Wi-Fi coverage.
- EOL = no longer sold; EOS = no longer supported (no patches). Decommission by wiping and removing from every record.
- Change management: request, review, approve, schedule, track. Configuration management: production, backup, and golden baseline to catch drift.
