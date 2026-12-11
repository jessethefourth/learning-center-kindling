---
id: lesson.net_ports_protocols
topic: net.ports_protocols
title: "Ports and common protocols"
est_minutes: 35
sources:
  - https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml
  - https://www.rfc-editor.org/rfc/rfc6335
---

## Learn
An IP address gets data to the right **computer**. A **port** gets it to the right **program** on
that computer. Think of a building's street address (IP) and the apartment numbers inside it (ports).
Ports are numbered from 0 to 65535 and come in three ranges (RFC 6335):
- **0–1023, well-known (system) ports:** standard services. On Linux, a program needs special
  permission to listen on one.
- **1024–49151, registered ports.**
- **49152–65535, dynamic (ephemeral) ports:** your computer picks one of these temporarily for its side
  of each outgoing connection.

IANA keeps the official list. These are the ones to know cold:

| Port | Protocol | What it does | Transport |
| --- | --- | --- | --- |
| 20, 21 | FTP | File transfer (unencrypted) | TCP |
| 22 | SSH / SFTP | Encrypted remote shell and file transfer | TCP |
| 23 | Telnet | Remote shell, **unencrypted**: avoid it | TCP |
| 25 | SMTP | Sending mail between servers | TCP |
| 53 | DNS | Name lookups | UDP and TCP |
| 67, 68 | DHCP | Handing out IP addresses (server 67, client 68) | UDP |
| 80 | HTTP | Web, unencrypted | TCP |
| 110 | POP3 | Downloading mail | TCP |
| 123 | NTP | Time sync | UDP |
| 143 | IMAP | Reading mail on the server | TCP |
| 161, 162 | SNMP | Monitoring devices (162 is for alerts, called traps) | UDP |
| 389 | LDAP | Directory lookups | TCP |
| 443 | HTTPS | Web over TLS | TCP (and UDP for HTTP/3) |
| 445 | SMB | Windows file sharing | TCP |
| 3389 | RDP | Windows Remote Desktop | TCP |

**Why it matters for security:** every listening port is a door. *Attack surface* is the count of open
doors. Unencrypted protocols (Telnet, FTP, HTTP) send passwords that anyone on the path can read, so
prefer the secure version: SSH instead of Telnet, SFTP instead of FTP, HTTPS instead of HTTP. Firewalls
work by allowing or blocking ports.

## Example
Kindling itself: `make api` listens on **TCP port 8000** and `make web` on **5173**. Both are in the
registered range, and both are bound to `127.0.0.1`, so only your own machine can knock on those doors.
`ss -tlnp` shows exactly that.

## Practice
1. You can SSH to a server but the web page won't load. Which port would you check first, 22 or 443?
2. A device on the network is still using port 23. What's the risk, and what should replace it?
3. Which two services use UDP 67/68 and UDP 123?
4. Your browser connects out from port 51734. Which range is that, and why that number?

*Answers:* 443 · Telnet sends passwords in clear text; replace it with SSH (22) · DHCP and NTP ·
dynamic or ephemeral: the OS picked it for this one connection.

## Apply it
Run `ss -tlnp` (TCP listeners) and `ss -ulnp` (UDP). For every listening port, write down the program
and whether it's bound to `127.0.0.1` (local only) or `0.0.0.0` / `*` (reachable from the network).
Any network-facing port you can't explain is worth asking about. That's a real security habit.

## Summary
- An IP address picks the computer; a port picks the program. Ports run 0–65535, and 0–1023 are well-known.
- Know the table above. Prefer encrypted versions: SSH over Telnet, HTTPS over HTTP.
- Every open port is attack surface. `ss` shows what's listening.
