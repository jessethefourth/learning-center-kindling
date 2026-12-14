---
id: lesson.sec_iam.part1
topic: sec.iam
part: 1
title: "Identity lifecycle, account types and access control models"
est_minutes: 40
objectives: [cert.comptia_security_plus:4.5]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://csrc.nist.gov/pubs/sp/800/63/a/4/final
  - https://pages.nist.gov/800-63-4/sp800-63a.html
---

## Learn
Identity and access management (**IAM**) answers three questions for every account: **who is this** (identity
and authentication), **what may it do** (authorization), and **is that still true** (review and removal).
Objective 4.5 is scenario-based: expect "a user changed departments and can still reach payroll; what went
wrong?" This part covers the life of an account and how permissions are decided. Part 2 covers passwords, MFA,
SSO and federation.

Banking analogy: opening an account (identity proofing, provisioning), deciding who may sign on it
(authorization), the annual review of signers (access review), and closing it when the customer leaves
(deprovisioning). A bank that never removes old signers gets robbed by an ex-partner.

### Identity proofing
Before an account is created, confirm the person is who they claim to be: check ID documents, verify them
against an authoritative source, and confirm the person in front of you matches the evidence. NIST
SP 800-63A-4 (final, July 2025) sets three **identity assurance levels (IAL)**: IAL1 (some confidence the
identity is real and linked to the applicant), IAL2 (adds stronger evidence validation and verification;
remote or in person), and IAL3 (adds an in-person, attended session with a trained representative and
collection of a biometric). Help-desk **password resets** are a form of re-proofing, and a weak reset process
is a classic social-engineering hole.

### Provisioning and deprovisioning
- **Provisioning**: create the account and grant access from the person's role, ideally automatically from
  the HR system (a "joiner").
- **Movers**: when someone changes jobs, *remove* the old role's rights as well as adding the new ones.
  Forgetting the removal causes **privilege creep** (rights pile up over time).
- **Deprovisioning** ("leavers"): disable access promptly on departure, including SSO, VPN, cloud apps, API
  keys and shared secrets the person knew. Disable first, delete later (keep data and audit trails).

### Account types
| Type | Risk and rule |
| --- | --- |
| **User** | Normal day-to-day account, least privilege |
| **Administrator / privileged** | Separate from the user account; used only for admin tasks; strongest MFA |
| **Service account** | Used by applications, not people; no interactive login, long random secret or managed identity, owned by a named person |
| **Shared / generic** | Several people use one login, so actions can't be traced to a person: breaks **non-repudiation** and accountability. Avoid |
| **Guest / temporary** | Disabled by default; time-limited when needed |
| **Default / built-in** | Rename or disable, change the default password |

### Permission assignments and their implications
- **Least privilege**: only what the job needs, for only as long as needed.
- **Separation of duties**: no single person can complete a sensitive process alone (one creates a vendor,
  another approves payment).
- **Privilege creep** from job moves; **orphaned accounts** from missed deprovisioning; group nesting that
  hides who really has access; direct grants to individuals instead of groups (hard to audit).

### Access control models
| Model | Who decides | Example and exam clue |
| --- | --- | --- |
| **DAC** (discretionary) | The **owner** of the resource | You share your own file with a coworker; NTFS/Linux permissions |
| **MAC** (mandatory) | The **system**, from labels (classification) and clearances | "Top Secret" data, SELinux; users can't override |
| **RBAC** (role-based) | Permissions attach to **job roles** | "All tellers get the teller role" |
| **Rule-based** | Admin-set **rules** that apply to everyone | Firewall ACLs; "no logins outside 7am to 7pm" |
| **ABAC** (attribute-based) | Policy on **attributes** of user, resource, action and environment | "Managers in Finance, on a company device, from the US, during work hours" |

**Time-of-day restrictions** and location limits are rule-based or ABAC conditions. ABAC is the most
fine-grained and the usual answer when a scenario lists several conditions at once.

### Access management for privileged accounts
**PAM** (privileged access management) tools protect admin access:
- **Just-in-time (JIT)** permissions: admin rights granted for a short window after approval, then removed.
- **Password vaulting**: the vault stores and rotates admin credentials; admins check them out, and sessions
  can be recorded.
- **Ephemeral credentials**: short-lived secrets created for one task and expiring on their own.

### Access review
Periodic **access reviews** (recertification): managers or resource owners confirm each person's access is
still needed. Also review **after events** (job change, incident). Reviews catch privilege creep, orphaned
accounts and dormant accounts. Log and monitor account activity, such as logins from new locations or
**impossible travel** (two logins too far apart for the time between them).

## Example: a teller becomes a loan officer
Dana was a teller for three years and moves to loan officer.
1. **Mover process**: HR's change triggers removal of the `teller` role and addition of `loan_officer`.
   Without the removal, Dana could both open accounts and approve loans: a separation-of-duties violation.
2. **Least privilege**: the loan system needs read access to credit reports, not the ability to change
   interest rate tables, so the role grants read-only there.
3. **ABAC rule**: loan approvals over a limit require a manager attribute and a company-managed device.
4. **Privileged task**: when Dana's manager needs admin rights to fix a workflow, PAM grants them just in time
   for two hours, with the session recorded.
5. **Quarterly access review**: the manager confirms Dana's access; the review also finds a shared
   `branch_scanner` account that three people log into, which is replaced with individual accounts.

## Practice
1. A file owner decides who can read a spreadsheet. Which access control model is this?
2. Government documents are labelled Secret and users have clearances; users can't change labels. Which model?
3. An employee who worked in three departments still has access from all three. What is this called, and which process catches it?
4. Why is a shared `frontdesk` login a problem even if its password is strong?
5. Admins get domain admin rights only after approval, for four hours at a time. Name the technique.
6. A policy allows access only to HR staff, on managed laptops, during business hours, from inside the country. Which model fits best?

*Answers:* 1. DAC. · 2. MAC. · 3. Privilege creep; access review (recertification) and a proper mover process. · 4. Actions can't be traced to one person, so there's no accountability or non-repudiation. · 5. Just-in-time (JIT) permissions, part of PAM. · 6. ABAC.

## Apply it
Run an access review on your own NixOS machine and accounts:
1. List human and system accounts: `getent passwd | awk -F: '$3 >= 1000 && $3 < 60000 {print $1}'` for
   people, and look at the rest to see service accounts created by NixOS modules.
2. Check who has admin rights: `getent group wheel`. Each member should be justified.
3. In your NixOS config, check `users.mutableUsers` and `users.users`: are accounts declared (provisioned as
   code) or created by hand?
4. Do a personal "leaver" review: open your Google account's security page and list third-party apps with
   access to your account. Remove any you no longer use.

## Bridges
Separation of duties and access reviews are core controls in banking and FinTech compliance (for example, the
person who creates a payee must not approve the payment). In OT security, shared operator accounts on HMIs are
common and are a known weakness.

## Summary
- Identity proofing (IAL1–IAL3 in NIST SP 800-63A-4) comes before the account; help-desk resets are re-proofing.
- Joiners, movers, leavers: provision by role, remove old rights on a move, disable promptly on departure.
- Separate admin and user accounts; service accounts have owners and no interactive login; avoid shared accounts.
- DAC = owner decides, MAC = labels, RBAC = roles, rule-based = global rules, ABAC = many attributes.
- PAM (JIT, vaulting, ephemeral credentials) and periodic access reviews stop privilege creep and orphaned accounts.
