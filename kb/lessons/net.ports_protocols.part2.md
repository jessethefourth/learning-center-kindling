---
id: lesson.net_ports_protocols.part2
topic: net.ports_protocols
part: 2
title: "How the protocols behave, and thinking in ports"
est_minutes: 45
objectives: [cert.comptia_network_plus:1.4]
sources:
  - https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml
  - https://www.rfc-editor.org/rfc/rfc959
  - https://www.rfc-editor.org/rfc/rfc1350
  - https://www.rfc-editor.org/rfc/rfc4511
  - https://www.rfc-editor.org/rfc/rfc4513
  - https://www.rfc-editor.org/rfc/rfc3414
  - https://www.rfc-editor.org/rfc/rfc5424
  - https://www.rfc-editor.org/rfc/rfc5425
  - https://www.rfc-editor.org/rfc/rfc3261
  - https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3
  - https://nmap.org/book/man-port-scanning-basics.html
---

## Learn
Part 1 was the phone book. This part is how each caller actually talks, because the exam (and real
troubleshooting) asks "why does this break behind a firewall?", not just "what number is it?".

**FTP, active vs passive (RFC 959).** FTP uses two connections: a **control** connection to TCP 21
for commands and logins, and a separate **data** connection for each file or directory listing.
- **Active mode:** the client tells the server "connect back to me on port X" (the `PORT` command).
  The server opens the data connection *from its port 20 to the client*. A client behind NAT or a
  firewall usually blocks that incoming connection, so active mode often fails at home.
- **Passive mode:** the client sends `PASV`, the server replies "connect to me on port Y", and the
  *client* opens both connections. This works through client-side NAT, but the server's firewall must
  allow a range of passive data ports.
Either way, FTP sends usernames, passwords and files in clear text.

**TFTP (RFC 1350)** is FTP stripped to the bone: UDP 69, no login, no directory listing, no
encryption. It survives because it is tiny enough to live in firmware: network boot (PXE), and
switches, routers and IP phones pulling configs or firmware. After the first request the transfer
moves to other UDP ports chosen by each side. Keep TFTP servers on a management network and turn them
off when the job is done.

**SMB (TCP 445)** is Windows file and printer sharing. Old Windows ran SMB over NetBIOS on ports
137-139; modern SMB talks directly on 445. **SMBv1** is obsolete and was the door used by the
EternalBlue exploit behind the 2017 WannaCry ransomware, so Microsoft recommends disabling it. SMB 3
can encrypt traffic. TCP 445 should never be reachable from the internet.

**LDAP (TCP 389) and LDAPS (TCP 636).** LDAP queries a **directory**: the database of users, groups
and computers (Active Directory is the famous one). Logging in to LDAP is called a **bind**. A
"simple bind" on plain 389 sends the password readable on the wire. Two fixes: **LDAPS** on 636 wraps
the whole session in TLS from the first byte, or **StartTLS** upgrades a 389 connection to TLS before
the bind (RFC 4513).

**SNMP (UDP 161 and 162).** A monitoring server (the **manager**) polls each device's **agent** on
UDP **161** to read values such as interface traffic or CPU, organized in a **MIB** (management
information base). The device can also push an unrequested alert, a **trap**, to the manager on UDP
**162**. Versions matter more than ports here:
- **v1 and v2c** "authenticate" with a **community string**, a shared password sent in clear text.
  Factory defaults like `public` and `private` are a classic finding.
- **v3** adds real usernames, message authentication and encryption (RFC 3414). Use v3.

**Syslog (UDP 514).** Devices send log lines to a central collector, often feeding a SIEM (security
information and event management system). Each message has a **severity** from 0 to 7: 0 Emergency,
1 Alert, 2 Critical, 3 Error, 4 Warning, 5 Notice, 6 Informational, 7 Debug (RFC 5424). Lower number
means worse. Classic syslog on UDP 514 is unencrypted and lost messages are never resent; syslog over
TLS uses TCP 6514 (RFC 5425) when logs must be reliable and private.

**SQL Server (TCP 1433).** Microsoft SQL Server's default instance listens on 1433. A database holds
the crown jewels (customer records, card data), so 1433 belongs only on an internal network, reachable
from the application servers that need it and nothing else.

**RDP (TCP 3389, also UDP 3389).** Full graphical remote control of a Windows machine. Exposed RDP is
one of the most common ways ransomware gangs get in, by guessing passwords or using stolen ones. Put
it behind a VPN or a remote desktop gateway, require **NLA** (Network Level Authentication, which
makes users log in before a session is built) and use MFA.

**SIP (5060 and 5061, RFC 3261)** sets up, changes and ends voice and video calls. It is only the
**signalling**: "ring, answered, hung up". The audio itself travels separately, usually as **RTP**
over a range of dynamic UDP ports. 5060 is unencrypted (UDP or TCP); 5061 is SIP over TLS. Because
media uses separate ports, VoIP is a frequent firewall and NAT headache.

**Thinking in ports, like a defender.** A firewall rule is an IT support version of a bank vault
log: who may open which door, from where, and why.
- **Default deny:** block everything, then allow only ports with a business reason. Every exception
  is documented.
- **Least functionality:** turn off services you don't use, so the port closes completely.
- **Ports are a convention, not a guarantee.** Anything can run on 443. Moving SSH to 2222 cuts log
  noise but is not security. Next-generation firewalls inspect the application, not just the number.
- **Filter outbound too (egress filtering):** workstations have no reason to send SMTP on 25 or SMB
  on 445 to the internet; blocking those stops spam bots and data leaks.
- **Read scans correctly.** A scanner like `nmap` reports a port as **open** (something answered),
  **closed** (the host replied that nothing listens) or **filtered** (no reply, so a firewall likely
  dropped it).
- **Prefer secure versions** (Part 1 pairs) and bind internal services to `127.0.0.1` or a management
  network.

## Example
You scan your own home router from your laptop and get:

```
PORT     STATE    SERVICE
22/tcp   open     ssh
23/tcp   open     telnet
53/tcp   open     domain
80/tcp   open     http
443/tcp  open     https
445/tcp  filtered microsoft-ds
```

Work through it as a defender:
1. **23 open:** Telnet admin login in clear text. Turn it off in the router settings; use SSH (22)
   or the HTTPS page.
2. **80 and 443 open:** the admin web page. Fine on the LAN if 80 just redirects to 443. Make sure
   "remote administration" from the internet is off.
3. **53 open:** the router is your DNS forwarder. Expected.
4. **445 filtered:** no answer at all, so something drops it. Expected; nothing to fix.
5. UDP needs its own scan (`-sU`): if **161** turns up open, check whether SNMP is on with the
   default `public` community, and disable it if you don't use it.

## Practice
1. A client behind home NAT can log in to an FTP server but directory listings hang. Which mode
   should it switch to?
2. Which SNMP port receives traps, and which SNMP version encrypts?
3. Syslog severity 3 or severity 6: which is more serious, and what are they called?
4. A VoIP phone shows "registered" but calls have no audio. SIP worked; what traffic is probably
   blocked?
5. An app server needs a Microsoft SQL Server database. Which port do you allow, and from where?

*Answers:* passive mode · traps go to 162; SNMPv3 encrypts · 3 (Error) is more serious than 6 (Informational) · the RTP media streams on dynamic UDP ports · TCP 1433, only from the app server's address.

## Apply it
Scan only devices you own. Install nmap for one session with `nix shell nixpkgs#nmap`, then run
`nmap -sV <your-router-ip>` (find the router with `ip route | grep default`). The `-sV` flag asks
each open port what service it runs. Then try `sudo nmap -sU -p 53,67,69,123,161,514 <router-ip>`
for the UDP services from this lesson. Write down every open port, its protocol, whether it has a
secure alternative, and whether you need it. Turn off anything on your list you don't use (Telnet,
UPnP, SNMP, remote admin) in the router's admin page, then scan again to confirm it closed.

## Bridges
SNMP, syslog and SQL Server are the bread and butter of a security operations center: logs and
device data flow in on 514 and 161/162, and a CySA+ analyst reads them. In OT, many building and
plant controllers still answer SNMPv1 with default community strings, a top finding in OT
assessments.

## Summary
- FTP: control on 21, data on 20 (active, server connects back) or a server-chosen port (passive, client connects). TFTP is UDP 69 with no login.
- SMB 445 (disable SMBv1), LDAP 389 vs LDAPS 636 (or StartTLS), SQL Server 1433, RDP 3389: keep all of them off the internet.
- SNMP polls on 161 and traps on 162; v3 is the secure version. Syslog is UDP 514 with severities 0 (Emergency) to 7 (Debug).
- SIP 5060/5061 is call signalling only; audio rides RTP on other ports.
- Default deny, close unused services, filter outbound, and remember a port number is a convention, not proof.
