---
id: lesson.sec_fundamentals.part2
topic: sec.fundamentals
part: 2
title: "Change management and its impact on security"
est_minutes: 35
objectives: [cert.comptia_security_plus:1.2]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://nixos.org/manual/nixos/stable/
---

## Learn
Most outages, and many breaches, start with a change: a firewall rule opened "just for testing", a patch
that broke authentication, a server nobody knew a payment app depended on. **Change management** is the
process that makes every change planned, approved, tested, reversible and documented. Objective 1.2 is a
"given a scenario" objective, so expect a story about a change and a question about which step was missed.

Kitchen analogy: a restaurant doesn't swap its fryer oil supplier in the middle of Saturday dinner service.
The chef approves it, the new oil is tested on a slow Tuesday, someone owns the switch, the old supplier's
number stays on the wall in case it goes wrong, and the recipe cards get updated.

### Business processes
| Process | What it means | Security angle |
| --- | --- | --- |
| **Approval process** | A formal sign-off before the change goes in, often by a **CAB (change advisory board)**: managers, technical leads and security together | Stops unreviewed changes that open holes |
| **Ownership** | One named person is accountable for the change from request to close | Someone answers for it if it breaks |
| **Stakeholders** | Everyone affected: users, app owners, the help desk, compliance, sometimes customers | Hidden stakeholders are how a "small" change breaks payroll |
| **Impact analysis** | What could go wrong, how badly, and what the risk of *not* changing is | Includes security impact: new ports, new privileges, new data flows |
| **Test results** | Evidence that the change worked in a test or staging environment first | Catches broken auth or a disabled control before production |
| **Backout planning** | Written, tested steps to return to the previous state | A failed change becomes a short delay, not an incident |
| **Fail forward** | When rollback is impossible or riskier, fix the problem with a further change instead | Used when a database migration can't be reversed; must be planned, not improvised |
| **Maintenance window** | An agreed time with the least business impact for changes | Reduces downtime; emergency changes still follow a faster version of the process |
| **SOPs (standard operating procedures)** | Step-by-step instructions for routine, pre-approved work | Repeatable, low-risk changes (a "standard change") can skip a full CAB review |

Change types you'll see in scenarios: a **standard** change is routine and pre-approved (adding a user to a
group by SOP); a **normal** change goes through the CAB; an **emergency** change (patching an actively
exploited flaw) is approved quickly by a smaller group and documented afterward. It is never skipped.

### Technical implications
| Implication | What to check |
| --- | --- |
| **Allow lists / deny lists** | A new app version may have a new file hash or path that your application allow list blocks, or a new port the firewall denies. Update the lists *as part of* the change, not after the help desk calls. |
| **Restricted activities** | Limit the change to its approved scope: the engineer patching the web server doesn't also "tidy up" firewall rules. Out-of-scope work is unapproved change. |
| **Downtime** | How long the service is unavailable, and whether that fits the window and the SLA (service level agreement). |
| **Service restart** | Restarting a service (a daemon such as `sshd`) can drop sessions or fail to come back if the config is wrong. |
| **Application restart** | Restarting an app can clear caches, lose in-memory sessions or start it with new, untested settings. |
| **Legacy applications** | Old apps may break with new TLS versions, OS patches or libraries. Often nobody fully understands them, so test carefully. |
| **Dependencies** | Other systems rely on the one you change: DNS, authentication servers, certificates, shared libraries. Changing one piece can break another. |

### Documentation and version control
- **Updating diagrams**: network and data-flow diagrams must show the new state, or the next incident
  responder works from a false map.
- **Updating policies/procedures**: if the change alters how something is done (a new MFA method), the SOP
  and any related policy change with it.
- **Version control** records every version of configs, scripts and documents, with who changed what and
  when, and lets you restore any earlier version. Git is the usual tool. On NixOS your whole system is a
  versioned config file, and every `nixos-rebuild switch` makes a new **generation** you can boot back into:
  version control plus a built-in backout plan.

## Example: a firewall firmware upgrade at a bank branch
The network team must upgrade the branch firewall's firmware to fix a VPN vulnerability.

1. **Request and ownership:** Dana, a network engineer, owns the change ticket.
2. **Impact analysis:** VPN users, the ATM network and the card terminals depend on this firewall
   (dependencies). The upgrade requires a reboot (downtime of about 10 minutes). Risk of not changing: the
   flaw is being exploited in the wild.
3. **Stakeholders:** the branch manager, the help desk, the card processing team and compliance (PCI DSS).
4. **Testing:** the firmware is loaded on a lab firewall with a copy of the config. Test results show that
   one legacy ATM monitoring app uses an old TLS version the new firmware disables by default. The team adds a
   temporary exception, documented with an expiry date (a compensating control), and plans to replace the app.
5. **Approval:** the CAB approves for Sunday 02:00–04:00 (maintenance window).
6. **Backout plan:** the old firmware image and a config backup are saved off-box. Rollback takes 15 minutes.
7. **Implementation:** Dana follows the SOP, changes only the firmware (restricted activities), and confirms
   VPN, ATM and card traffic afterward.
8. **Documentation:** the firmware version on the network diagram is updated, the config is committed to Git
   (version control) and the ticket is closed with results.

What if the reboot had failed halfway and the old image wouldn't load? That is when the team would
**fail forward**: fix the new install rather than going back, following a plan written in advance.

## Practice
1. A sysadmin patches a web server and, while logged in, also disables an "unused" service. The next morning
   the monitoring agent is down. Which change-management element was ignored?
2. After an upgrade, users can't launch the new version of a PDF tool. The old version ran fine. What
   technical implication was missed?
3. A schema migration deletes a column, so it can't be undone safely. Which approach applies if the change
   causes problems?
4. Which group reviews and approves normal changes?
5. A critical, actively exploited vulnerability must be patched tonight. Does change management still apply?
6. Six months later an incident responder finds that the network diagram doesn't show a new VPN tunnel. Which
   step was skipped?

*Answers:* 1. restricted activities (out-of-scope work) and dependencies (the agent relied on that service) ·
2. allow list: the application allow list still trusts only the old version's hash or path · 3. fail
forward · 4. the CAB (change advisory board) · 5. yes, as an emergency change: quick approval by a smaller
group, documented afterward · 6. documentation: updating diagrams

## Apply it
Run one small change on your NixOS machine through a full mini change-management process (about 25 minutes):
1. **Request:** pick a harmless change in `~/nixos-config`, for example adding one package (such as `tree`)
   or enabling `programs.htop.enable`. Write a 5-line change record in a text file: owner (you), reason,
   impact, test plan, backout plan.
2. **Version control:** `cd ~/nixos-config && git status` (start clean), then make the edit and look at
   `git diff`.
3. **Test:** `nixos-rebuild build --flake .#$(hostname)` builds without activating anything. Then
   `sudo nixos-rebuild test --flake .#$(hostname)` activates it without making it the boot default. (If your
   flake's host name differs from `hostname`, use the name under `hosts/`.)
4. **Implement:** `sudo nixos-rebuild switch --flake .#$(hostname)`, then `git commit -am "..."`.
5. **Backout drill:** list generations with
   `sudo nix-env --list-generations --profile /nix/var/nix/profiles/system`, roll back with
   `sudo nixos-rebuild switch --rollback`, confirm, then switch forward again.
6. **Close:** note the result in your change record. Which steps would a CAB have wanted to see?

## Bridges
Change management is where IT operations meets compliance: PCI DSS and bank examiners expect a change record
for systems in scope (see sec.network_defense). It's also the first line of defense in incident response
(sec.incident_response), because "what changed recently?" is often the first question in an investigation.

## Summary
- Every change needs an owner, stakeholders, an impact analysis, test results, approval (CAB) and a backout plan.
- Fail forward is a planned fix-ahead when rolling back is impossible or riskier.
- Maintenance windows limit downtime; standard changes follow SOPs; emergency changes are fast-tracked, never skipped.
- Technical checks: allow/deny lists, restricted scope, downtime, service and app restarts, legacy apps, dependencies.
- Update diagrams and procedures, and keep configs in version control. NixOS generations give you a built-in rollback.
