---
id: lesson.sec_network_defense.part1
topic: sec.network_defense
part: 1
title: "Network security concepts: identity, encryption and segmentation"
est_minutes: 45
objectives: [cert.comptia_network_plus:4.1]
sources:
  - https://www.rfc-editor.org/rfc/rfc5280
  - https://www.rfc-editor.org/rfc/rfc2865
  - https://www.rfc-editor.org/rfc/rfc8907
  - https://www.rfc-editor.org/rfc/rfc4511
  - https://www.rfc-editor.org/rfc/rfc6238
  - https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf
  - https://www.pcisecuritystandards.org/standards/pci-dss/
  - https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - https://csrc.nist.gov/pubs/sp/800/82/r3/final
---

## Learn
You already know these words from security. Network+ asks a narrower question: **where in the network
does each idea live, and which protocol carries it?** Think of a bank branch. The vault, the cameras, the
teller who checks your ID, the rule that tellers can't open the vault alone: each control sits at a
specific spot. Networks work the same way.

**The vocabulary.** A **vulnerability** is a weakness (an unpatched router). A **threat** is someone or
something that could use it. An **exploit** is the actual code or technique that uses it. **Risk** is
likelihood times impact: how likely it is to happen and how bad it would be. Everything is measured against
the **CIA triad**: **confidentiality** (only the right people read it), **integrity** (nobody changed it)
and **availability** (it's there when needed).

**Encryption.** **Data in transit** moves across a wire or the air: TLS for HTTPS, SSH, IPsec VPNs, WPA3
on Wi-Fi. **Data at rest** sits on a disk: full-disk encryption like LUKS on your NixOS laptop, or an
encrypted database. You need both, because they defend against different thieves (one sniffs, one steals
the drive).

**Certificates** prove a public key belongs to a name. In a **PKI** (public key infrastructure, RFC 5280)
a trusted **certificate authority** (CA) signs the certificate, and your browser trusts the CA. A
**self-signed** certificate is signed by its own key, so nothing vouches for it. That's why your router's
admin page throws a browser warning: the encryption works, but the identity is unproven.

**IAM (identity and access management)** splits into two steps. **Authentication** asks "who are you?".
**Authorization** asks "what may you do?".

| Authentication tool | What it does | Network detail |
| --- | --- | --- |
| **MFA** | Two or more factor types: something you know, have, are (plus somewhere you are) | A code plus a password, not two passwords |
| **Time-based authentication** | A one-time code that changes every 30 seconds (TOTP, RFC 6238), or logins allowed only in set hours | Needs accurate clocks, so NTP matters |
| **SSO** | Log in once, reach many apps | Built on a federation protocol like SAML |
| **SAML** | XML "assertions" a trusted identity provider hands to an app to say "this user is authenticated" | Web apps, cloud SaaS |
| **LDAP** | Protocol for querying a directory of users and groups (Active Directory speaks it) | TCP 389; **LDAPS** (over TLS) is 636 |
| **RADIUS** | Central AAA server for *network access*: Wi-Fi, VPN, 802.1X switch ports | UDP 1812 (auth) and 1813 (accounting); encrypts only the password |
| **TACACS+** | Central AAA for *device administration*: who may log in to a switch and which commands they may run | TCP 49; encrypts the whole message body; separates authentication, authorization and accounting |

**AAA** means authentication, authorization and accounting (logging what was done). Memory hook:
RADIUS lets **users onto** the network; TACACS+ lets **admins into** the devices.

**Authorization** rules: **least privilege** gives each account only what its job needs. **RBAC**
(role-based access control) attaches permissions to roles ("help desk", "network admin") and puts people in
roles, so you never grant rights one person at a time. **Geofencing** uses location (GPS or IP region) as
a condition: block logins from outside the country, or disable a phone's work apps when it leaves the site.

**Physical security** still counts: **cameras** detect and record, **locks** (key, badge, biometric) on
wiring closets and server rooms prevent. Someone with a console cable and five minutes beats most firewalls.

**Deception technologies** are bait. A **honeypot** is one fake system that looks valuable; a **honeynet**
is a whole fake network of them. Nobody legitimate should ever touch them, so any connection is a
high-quality alert.

**Audits and regulatory compliance.** **PCI DSS** is the card industry's standard for anyone who stores,
processes or transmits cardholder data; it requires, among much else, network segmentation around card
systems, encryption and logging. **GDPR** is the EU's law on personal data of people in the EU, and it
reaches companies outside the EU too. **Data locality** (or data residency) means some data must be stored
or processed inside a particular country or region, which decides where your servers and cloud regions can be.

**Network segmentation enforcement** splits the network so a compromise in one zone can't reach another:

| Segment | Why it is separated |
| --- | --- |
| **IoT / IIoT** | Cameras, thermostats and industrial sensors are rarely patched |
| **SCADA / ICS / OT** | Industrial control systems run physical processes; availability and safety come first, and many protocols have no authentication at all |
| **Guest** | Visitors get internet only, never the internal LAN |
| **BYOD** | Personal phones and laptops the company doesn't manage get limited access |

## Example
A small credit union asks you to review its new branch network. Walk the concepts:
1. **Risk:** card terminals sit on the same flat network as the lobby guest Wi-Fi. Threat: a guest.
   Vulnerability: no segmentation. Impact: cardholder data exposed. High risk.
2. **Compliance:** PCI DSS applies, and segmentation shrinks the part of the network an auditor must check.
   Put terminals in their own segment, guest Wi-Fi in another with internet only.
3. **IAM:** staff log in to the core banking app through SSO with MFA. Network admins log in to switches
   through TACACS+, so every command is logged. Staff Wi-Fi uses RADIUS.
4. **Authorization:** tellers get the "teller" role; only the "network admin" role reaches switch configs.
5. **Encryption:** the site-to-site link to headquarters runs over an IPsec VPN (in transit); the branch
   server's disks are encrypted (at rest).
6. **Physical:** the wiring closet gets a badge lock and a camera on the door.
7. **Deception:** a honeypot that looks like a file server sits in the server segment. Any login attempt
   is an alarm.

## Practice
1. Which AAA protocol would you choose to log every command an admin types on a core switch?
2. A browser warns that your printer's admin page certificate "is not trusted", yet the padlock shows
   encryption. Why?
3. A user enters a password and then a 6-digit code from an authenticator app. Which two concepts are in use?
4. An attacker breaks into a smart TV. Which control stops them reaching the payroll server?
5. A company may keep German customers' records only in EU data centers. Which term describes that?

*Answers:* TACACS+ (TCP 49, per-command authorization and accounting) · the certificate is self-signed, so the link is encrypted but no CA vouches for the identity · MFA and time-based authentication (TOTP) · network segmentation (an IoT segment) · data locality (driven by GDPR)

## Apply it
On your NixOS laptop and home network:
1. Run `lsblk -f`. If your root partition shows `crypto_LUKS`, your data at rest is encrypted.
2. Run `openssl s_client -connect example.com:443 -servername example.com </dev/null | head -20` and read
   the certificate chain: the site, then the intermediate CA, then the root your system trusts.
3. Open your router's admin page over HTTPS (if it offers it). Note the warning and click to view the
   certificate: issuer and subject will be the same, which is what self-signed means.
4. List every device on your home network and sort it into trusted, IoT and guest. Does your router have a
   guest network you could move the IoT devices to?

## Bridges
PCI DSS segmentation is daily work in FinTech security: the smaller the cardholder data environment, the
smaller the audit. In OT security, SCADA and ICS segments are protected because a compromise there can move
a physical valve or breaker, not just leak a file.

## Summary
- Vulnerability is the weakness, threat the actor, exploit the method, risk is likelihood times impact.
- Encrypt in transit (TLS, IPsec, WPA3) and at rest (LUKS); PKI certificates prove identity, self-signed ones don't.
- RADIUS (UDP 1812/1813) is network access; TACACS+ (TCP 49) is device admin; LDAP 389, LDAPS 636; SAML powers SSO.
- Least privilege, RBAC and geofencing decide what an authenticated user may do.
- Segment IoT, OT/ICS, guest and BYOD; PCI DSS, GDPR and data locality shape where data and networks live.
