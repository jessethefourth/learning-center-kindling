---
id: lesson.net_ports_protocols.part1
topic: net.ports_protocols
part: 1
title: "Ports and common protocols"
est_minutes: 40
objectives: [cert.comptia_network_plus:1.4]
sources:
  - https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml
  - https://www.rfc-editor.org/rfc/rfc6335
  - https://www.rfc-editor.org/rfc/rfc8314
  - https://www.pcisecuritystandards.org/document_library/
---

## Learn
An IP address gets data to the right **computer**. A **port** gets it to the right **program** on
that computer. Think of a building's street address (IP) and the apartment numbers inside it (ports).
Ports belong to layer 4: TCP and UDP each have their own set. They are numbered from 0 to 65535 and
come in three ranges (RFC 6335):
- **0-1023, well-known (system) ports:** standard services. On Linux, a program needs special
  permission to listen on one.
- **1024-49151, registered ports.**
- **49152-65535, dynamic (ephemeral) ports:** your computer picks one of these temporarily for its side
  of each outgoing connection.

A server **listens** on a known port; a client connects *to* it *from* an ephemeral one. IANA keeps
the official list. Here are the 20 Network+ entries grouped by purpose, so you learn families instead
of a random string of numbers.

**Remote access and administration**

| Port | Protocol | What it does | Transport |
| --- | --- | --- | --- |
| 22 | SSH (Secure Shell) | Encrypted remote command line | TCP |
| 23 | Telnet | Remote command line, **unencrypted** | TCP |
| 3389 | RDP (Remote Desktop Protocol) | Windows remote desktop (graphical) | TCP (UDP too) |

**File transfer and sharing**

| Port | Protocol | What it does | Transport |
| --- | --- | --- | --- |
| 20, 21 | FTP (File Transfer Protocol) | File transfer, unencrypted; 21 = commands, 20 = data | TCP |
| 22 | SFTP (SSH File Transfer Protocol) | File transfer inside an SSH session | TCP |
| 69 | TFTP (Trivial FTP) | Tiny, no-login file transfer (device configs, network boot) | UDP |
| 445 | SMB (Server Message Block) | Windows file and printer sharing | TCP |

**Web and email**

| Port | Protocol | What it does | Transport |
| --- | --- | --- | --- |
| 80 | HTTP | Web, unencrypted | TCP |
| 443 | HTTPS | Web over TLS (encrypted) | TCP (UDP for HTTP/3) |
| 25 | SMTP (Simple Mail Transfer Protocol) | Sending mail, server to server | TCP |
| 587 | SMTPS (as listed by CompTIA) | Mail submission from a client, protected with TLS | TCP |

**Core network services**

| Port | Protocol | What it does | Transport |
| --- | --- | --- | --- |
| 53 | DNS (Domain Name System) | Turns names into IP addresses | UDP and TCP |
| 67, 68 | DHCP | Hands out IP addresses (server 67, client 68) | UDP |
| 123 | NTP (Network Time Protocol) | Keeps clocks in sync | UDP |

**Monitoring and management**

| Port | Protocol | What it does | Transport |
| --- | --- | --- | --- |
| 161, 162 | SNMP (Simple Network Management Protocol) | Reading device stats (161); alerts called **traps** (162) | UDP |
| 514 | Syslog | Sending log messages to a central server | UDP |

**Directory, database and voice**

| Port | Protocol | What it does | Transport |
| --- | --- | --- | --- |
| 389 | LDAP (Lightweight Directory Access Protocol) | Looking up users and groups in a directory such as Active Directory | TCP |
| 636 | LDAPS | LDAP inside TLS | TCP |
| 1433 | SQL Server | Microsoft SQL Server database connections | TCP |
| 5060, 5061 | SIP (Session Initiation Protocol) | Setting up voice/video calls; 5060 plain, 5061 over TLS | UDP/TCP; 5061 TCP |

A note on 587: CompTIA lists SMTPS as 587, so answer 587 on the exam. In the IANA registry, 587 is
"submission" (a mail client sending through its server, usually upgraded to TLS with a command called
STARTTLS), and RFC 8314 also assigns 465 for mail submission over TLS from the first byte.

You will also meet mail-reading ports that are not on this list: POP3 110 and IMAP 143 (and their TLS
versions, 995 and 993).

**Secure vs insecure pairs.** The exam likes "which should replace X?". Learn these as pairs:

| Insecure (clear text) | Secure replacement | Why |
| --- | --- | --- |
| Telnet 23 | SSH 22 | Telnet sends passwords readable on the wire |
| FTP 20/21 | SFTP 22 | FTP logins and files are unencrypted |
| TFTP 69 | SFTP 22 | TFTP has no login and no encryption at all |
| HTTP 80 | HTTPS 443 | TLS encrypts and proves the server's identity |
| SMTP 25 | SMTPS 587 | Protects mail submission with TLS |
| LDAP 389 | LDAPS 636 | Directory logins carry real passwords |
| SIP 5060 | SIP 5061 (TLS) | Protects call setup signalling |
| SNMP v1/v2c 161/162 | SNMPv3, same ports | v3 adds login and encryption; the port does not change |

Notice the trick in the last row: sometimes "secure" means a new *version*, not a new port.

**Why it matters for security:** every listening port is a door, and **attack surface** is the total
of those doors. Knowing which port belongs to which service is how you read a firewall rule or a scan.

## Example
Kindling itself: `make api` listens on **TCP port 8000** and `make web` on **5173**. Both are in the
registered range, and both are bound to `127.0.0.1`, so only your own machine can knock on those
doors. Running `ss -tlnp` shows exactly that.

Now a help-desk ticket: "Users can browse the web but can't send email from their mail app, and the
new IP phones won't register." Step by step:
1. Web works, so 53 (DNS) and 443 (HTTPS) are fine.
2. Mail *sending* from a client uses submission: check TCP **587** on the firewall.
3. IP phones register with SIP: check **5060** (or **5061** if the phones use TLS).
4. You found a firewall change last night that only allowed 80 and 443 outbound. Add the two rules.

## Practice
1. You can SSH to a server but the web page won't load. Which port would you check first, 22 or 443?
2. A device on the network is still using port 23. What's the risk, and what should replace it?
3. Which services use UDP 67/68, UDP 123 and UDP 514?
4. Your browser connects out from port 51734. Which range is that, and why that number?
5. What is the secure partner of LDAP 389?

*Answers:* 443 · Telnet sends passwords in clear text; replace it with SSH (22) · DHCP, NTP and syslog · dynamic or ephemeral: the OS picked it for this one connection · LDAPS 636.

## Apply it
Run `ss -tlnp` (TCP listeners) and `ss -ulnp` (UDP). For every listening port, write down the program
and whether it's bound to `127.0.0.1` (local only) or `0.0.0.0` / `*` / `[::]` (reachable from the
network). Look up any number you don't know with `grep -w <port> /etc/services` (NixOS ships IANA's
list there). Any network-facing port you can't explain is worth asking about. That's a real
security habit.

## Bridges
In FinTech, PCI DSS expects every allowed port and protocol to have a documented business reason, so
a table like the one above is literally audit evidence. In OT plants, Telnet, FTP and TFTP still show
up on older controllers, which is why OT security leans on network segmentation when the device
itself can't be upgraded.

## Summary
- An IP address picks the computer; a port picks the program. Ports run 0-65535; 0-1023 are well-known, 49152-65535 ephemeral.
- Learn the 20 list entries in families: remote access, files, web and mail, core services, monitoring, directory/database/voice.
- Secure pairs: Telnet 23 to SSH 22, FTP/TFTP to SFTP 22, HTTP 80 to HTTPS 443, SMTP 25 to 587, LDAP 389 to LDAPS 636, SIP 5060 to 5061.
- Every open port is attack surface. `ss` shows what's listening.
