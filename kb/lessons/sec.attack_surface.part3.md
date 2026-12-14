---
id: lesson.sec_attack_surface.part3
topic: sec.attack_surface
part: 3
title: "Hardening endpoints and managing assets"
est_minutes: 40
objectives: [cert.comptia_security_plus:4.1, cert.comptia_security_plus:4.2]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://www.cisecurity.org/cis-benchmarks-overview
  - https://csrc.nist.gov/pubs/sp/800/88/r2/final
---

## Learn
Part 2 put controls *around* systems. This part hardens the systems themselves (the rest of objective 4.1)
and then covers objective 4.2: you can't harden, patch or wipe an asset you don't know you own.

Banking analogy: hardening is the vault itself (thick door, time lock, two-person rule). Asset management is
the bank's ledger of every vault, safe-deposit box and key: who holds it, what's inside, and how it is
destroyed when retired.

### Hardening
**Hardening** = removing what isn't needed and locking down what is. The standard moves:
- Change **default passwords** and disable default/guest accounts.
- Remove unneeded software, disable unused **services and ports**, close unused physical ports (USB).
- Apply **patches** and firmware updates on a schedule.
- Follow a **secure baseline** such as a **CIS Benchmark** (consensus-built configuration guides from the
  Center for Internet Security, with Level 1 and Level 2 profiles) or a vendor guide, and check for **drift**.
- Encrypt disks, enable host firewalls, log centrally.
Specific targets the exam likes: mobile devices, workstations, switches and routers (disable Telnet, use SSH,
secure the management interface), cloud infrastructure, servers, ICS/SCADA (often can't patch: segment them),
embedded systems and RTOS (real-time operating systems), and IoT (change defaults, isolate).

### Operating system security
- **Group Policy** (Windows domains) pushes settings to many machines at once: password policy, USB block,
  firewall rules.
- **SELinux** (Security-Enhanced Linux) and AppArmor enforce **mandatory access control** on Linux: even root
  processes are confined by policy labels. SELinux modes: enforcing, permissive (log only), disabled.
- Least-privilege local accounts, secure boot, and full-disk encryption (BitLocker, LUKS).

### Endpoint security
| Tool | Job |
| --- | --- |
| **Antivirus / anti-malware** | Signature scanning for known malware |
| **EDR** (endpoint detection and response) | Records process, file and network behavior; detects suspicious behavior; lets analysts isolate a host remotely |
| **XDR** (extended detection and response) | EDR plus network, email, identity and cloud telemetry correlated together |
| **HIDS/HIPS** | Host-based intrusion detection/prevention |
| **FIM** (file integrity monitoring) | Alerts when critical files change (hash comparison) |
| **Host firewall** | Per-device filtering, even on hostile networks |

### Mobile device management (MDM)
MDM enrolls phones and tablets and enforces policy: screen lock, encryption, remote wipe, app restrictions,
**geofencing**, and blocking jailbroken or rooted devices. Deployment models: **BYOD** (bring your own device,
the user owns it), **COPE** (corporate-owned, personally enabled), **CYOD** (choose your own device from an
approved list). **Containerization** separates work data from personal data, so a remote wipe can remove only
the work container.

### Application control
**Allow list** (only approved programs run; strong but needs upkeep) versus **deny list** (block known-bad;
easy but misses new threats). Allow lists can match on file hash, publisher signature or path. On the exam,
"a kiosk that should only ever run one app" = allow list.

### Application security and repositories
- **Input validation** (server-side), **secure cookies** (`Secure`, `HttpOnly`, `SameSite`), **code signing**
  (proves who published code and that it wasn't changed).
- **Static analysis** (SAST: read the source without running it) and **dynamic analysis** (DAST: test the
  running app); **fuzzing** sends random or malformed input to find crashes.
- **Repositories**: use trusted package sources, pin versions with lock files, verify signatures, scan for
  secrets and vulnerable dependencies, and restrict who can push. Kindling does this: `backend/uv.lock` and
  `frontend/package-lock.json` pin exact dependency versions, and `make audit` checks them.

### Access controls
On the asset itself: **ACLs** (access control lists) and file permissions (`chmod` on Linux, NTFS permissions on
Windows), least privilege, and removing local admin rights. The models (RBAC, MAC and so on) are in sec.iam.

### Asset management life cycle (objective 4.2)
| Stage | What happens | Security point |
| --- | --- | --- |
| **Planning/scoping** | Decide what's needed and what data it will touch | Security requirements set before purchase |
| **Acquisition/procurement** | Buy from approved vendors through an approved process | Stops shadow IT; check vendor support life and supply chain |
| **Assignment/accounting** | Record an **owner**, a **classification** (how sensitive) and where it lives | Someone is accountable for every asset |
| **Monitoring/asset tracking** | Keep an **inventory**; **enumerate** (discover by scanning) to catch what the inventory missed | Finds unmanaged and rogue devices |
| **Disposal/decommissioning** | Sanitize, destroy, certify, respect retention rules | Data must not leave on old drives |

**Disposal** details. NIST SP 800-88 Rev. 2 (September 2025) names three sanitization methods:
**clear** (overwrite through normal read/write commands; stops simple recovery), **purge** (stronger, device-level
techniques such as block erase or **cryptographic erase**, which destroys the encryption key so the data is
unreadable) and **destroy** (shred, pulverize, incinerate, so the media can't be reused). After sanitizing, get a
**certificate** of destruction or sanitization (essential when a vendor does it). **Data retention**: some data
must be kept for a legal period before it may be destroyed, and data under a **legal hold** must not be destroyed at all.

## Example: retiring a branch's file server
A bank branch replaces its file server.
1. **Assignment check**: the inventory lists the owner (branch IT lead) and classification (confidential:
   customer records). That decides the disposal method.
2. **Retention**: compliance confirms which records must be kept; they're migrated to the new server first.
   One folder is under legal hold, so it's preserved, not wiped.
3. **Decommission**: remove the server from DNS, monitoring, backups and the firewall rules that allowed it,
   and disable its service account (otherwise those become stale surface, as in part 1).
4. **Sanitize**: the SSDs were encrypted, so cryptographic erase (a purge method) is used, then the drives are
   shredded because the data is confidential.
5. **Certify**: the shredding vendor issues a certificate of destruction listing serial numbers, which is filed
   with the asset record, and the asset is marked disposed.

## Practice
1. A point-of-sale terminal should run only the POS app. Which application-control approach fits?
2. Which endpoint tool lets an analyst remotely isolate a laptop and replay the process tree of an attack?
3. An employee's personal phone gets corporate email. HR wants to remove company data on termination without erasing personal photos. Which MDM feature makes that possible?
4. Name the NIST SP 800-88 sanitization method for "destroy the encryption key so the data on the encrypted drive is unreadable".
5. A network scan finds 14 devices that aren't in the inventory. Which 4.2 stage found them, and which part 1 weakness are they likely to be?
6. Why remove a decommissioned server's firewall rules and service account, not just power it off?

*Answers:* 1. Allow list. · 2. EDR. · 3. Containerization (separating work data), allowing a selective wipe. · 4. Cryptographic erase, a purge technique. · 5. Monitoring/asset tracking (enumeration); unmanaged or rogue devices. · 6. Leftover rules and accounts are stale attack surface that someone could reuse.

## Apply it
Harden one thing and inventory everything on your home network (your devices only):
1. Check that your laptop's disk is encrypted: `lsblk -f` should show `crypto_LUKS`.
2. Check AppArmor status if you enable it in NixOS (`security.apparmor.enable = true;`), then
   `sudo aa-status`. Read what it confines.
3. Inventory: list every device on your home network from the router's DHCP lease table. For each, record
   owner, purpose, and whether it still gets updates. Compare with an enumeration scan of your own subnet,
   for example `nix shell nixpkgs#nmap -c sudo nmap -sn 192.168.1.0/24` (replace with your subnet).
4. Pick one device with no updates or no owner and decide: patch, isolate (guest network) or retire.

## Bridges
Your NixOS `configuration.nix` is a hardened baseline you can read and diff, so drift is visible in version
control (bridge.nix_hardening). Asset inventory feeds vulnerability scanning in sec.vuln_mgmt, and the
legal-hold and retention ideas come back in incident response (sec.incident_response).

## Summary
- Harden: remove defaults and unused services, patch, follow a CIS Benchmark baseline, watch for drift.
- OS and endpoint: Group Policy, SELinux/AppArmor, EDR/XDR, FIM, host firewall; MDM with containerization for BYOD/COPE/CYOD.
- Allow lists beat deny lists for fixed-purpose systems; secure repositories with lock files, signatures and secret scanning.
- Asset life cycle: plan, procure, assign (owner + classification), track (inventory + enumeration), dispose.
- NIST SP 800-88 Rev. 2: clear, purge (incl. cryptographic erase), destroy; get a certificate and honor retention and legal holds.
