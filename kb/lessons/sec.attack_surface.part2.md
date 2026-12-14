---
id: lesson.sec_attack_surface.part2
topic: sec.attack_surface
part: 2
title: "Mitigating controls: network, email and detection"
est_minutes: 40
objectives: [cert.comptia_security_plus:4.1]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://www.rfc-editor.org/info/rfc7208
  - https://www.rfc-editor.org/info/rfc6376
  - https://www.rfc-editor.org/info/rfc9989
---

## Learn
Objective 4.1 is a "given a scenario" objective: the exam describes a problem and asks which control fits.
So learn each control as a pair: **what it stops** and **where it sits**. Part 1 listed the holes; this part
covers the controls that sit *between* the attacker and the asset. Part 3 covers controls *on* the asset
(hardening, endpoints, apps) and asset management.

Kitchen analogy: the health inspector cares about **separation** (raw meat away from salad = segmentation),
a **door policy** (who gets into the kitchen = access control and NAC), **inspection of deliveries**
(content filtering, email security), and **cameras and thermometers** (monitoring, IDS).

### Segmentation and firewalls
**Segmentation** splits the network into zones so one compromise can't spread: VLANs, subnets, a screened
subnet (DMZ) for public servers, and **microsegmentation** (rules per workload, common in data centers and
cloud). An **air gap** is the extreme: no network path at all.

| Firewall type | Decides on | Note |
| --- | --- | --- |
| Packet filter / stateless | IP, port, protocol per packet | Fast, no memory of connections |
| Stateful | Connection state (is this a reply to something we started?) | The normal baseline |
| **NGFW** (next-generation firewall) | Applications, users, content; often includes IPS | "Block Dropbox but allow OneDrive" |
| **WAF** (web application firewall) | HTTP requests to one web app | Stops SQL injection and XSS patterns at layer 7 |
| **UTM** (unified threat management) | Many functions in one box | Small-office all-in-one; single point of failure |

Rules are read top-down, first match wins, and the last rule should be **implicit deny** (anything not
allowed is blocked). Screened subnet = public servers reachable from the internet but cut off from the LAN.

### IDS and IPS
An **IDS** (intrusion detection system) watches and alerts; it is usually fed a copy of traffic (a SPAN port
or a tap), so it can't block. An **IPS** (intrusion prevention system) sits **inline** and can drop traffic,
so a false positive breaks business traffic. Detection methods: **signature-based** (known patterns, misses
zero-days), **anomaly/behavior-based** (compares against a baseline, finds new attacks but more false
positives). **NIDS/NIPS** watch the network; **HIDS/HIPS** run on one host and can see decrypted traffic and
file changes.

### Network access control (NAC)
**NAC** checks a device *before* it gets network access: is it known, patched, running endpoint protection?
Non-compliant devices go to a **quarantine/remediation VLAN**. It usually uses **802.1X** (port-based
authentication with a RADIUS server). Agents can be **persistent** (installed), **dissolvable** (run once,
then removed) or **agentless**. NAC is the direct answer to **rogue devices** from part 1.

### Content filtering
Controls what users can reach: **URL/category filtering** (block "gambling", "newly registered domains"),
**reputation** scores, **DNS filtering** (block a malicious domain at name resolution, for every app),
and a **proxy** (forward proxy for users going out; reverse proxy in front of servers). **Agent-based**
filtering on the laptop keeps working off the corporate network; **centralized** filtering at the proxy
covers every device behind it. A **secure web gateway** combines these.

### Email security
Email is the top delivery vector, and three DNS records fight spoofing:

| Record | Question it answers | Standard |
| --- | --- | --- |
| **SPF** (Sender Policy Framework) | Is this sending server allowed to send for the envelope domain? | RFC 7208 |
| **DKIM** (DomainKeys Identified Mail) | Was the message signed by the domain and left unchanged? | RFC 6376 |
| **DMARC** (Domain-based Message Authentication, Reporting and Conformance) | Do SPF/DKIM pass *and align* with the visible From domain, and what should receivers do if not (`none`, `quarantine`, `reject`)? Sends reports back | RFC 9989 (May 2026, replaced RFC 7489) |

Add an **email gateway** (filters spam, malware attachments, malicious links, often detonating attachments in
a sandbox) and **DLP** (data loss prevention) on outbound mail. Exam pattern: "attackers spoof our domain to
customers" = publish SPF and DKIM, then DMARC at `reject`.

### Sandboxing
Run something untrusted in an isolated environment where it can't touch the real system: detonating email
attachments, a browser tab's process sandbox, analyzing malware in a VM, or developers testing code.

### Deception and disruption
Bait that no legitimate user should touch, so any touch is a high-confidence alert:
**honeypot** (one fake system), **honeynet** (a fake network), **honeyfile** (a tempting fake document such as
`passwords.xlsx`), **honeytoken** (fake credentials or an API key planted in a repo or database; using it
reveals the attacker). **DNS sinkholing** answers known-bad domains with a controlled address so infected
machines can't reach their command server and reveal themselves.

### Monitoring and alerting
Controls are only as good as the alerts behind them: collect logs into a **SIEM** (security information and
event management), tune alerts to cut false positives, and watch for the deception tripwires above.
(Deeper coverage: Security+ 4.4 and the CySA+ topics.)

## Example: one phishing campaign, many controls
A credit union's members get emails "from" `support@yourcu.example` with a link to a fake login page.
1. **Email security**: the domain had SPF but no DMARC, so receivers delivered the spoofed mail. Publish DKIM
   signing, then a DMARC policy starting at `p=none` (watch reports), then `quarantine`, then `reject`.
2. **Content filtering**: the fake site's domain is two days old. A DNS filter blocking newly registered
   domains stops staff who click.
3. **Sandbox**: the email gateway detonates a second wave's PDF attachment and sees it download a payload.
4. **Deception**: a honeytoken account `svc_backup_old` is planted in the directory; a login attempt with it
   two days later reveals the attacker is now trying stolen credential lists.
5. **Segmentation and IPS**: core banking sits in its own segment behind an NGFW with IPS, so even a phished
   teller PC can't reach it directly.

## Practice
1. Which control sits inline and can drop a malicious packet: IDS or IPS? What is its main operational risk?
2. A guest's laptop plugs into a conference room jack and gets a full LAN address. Which control should have put it in quarantine?
3. A company's DMARC record says `p=none`. Do receivers block spoofed mail yet?
4. Which control would you use to block SQL injection against one public web app without changing its code?
5. An analyst plants a fake AWS key in an internal wiki page and alerts on any use of it. What is this called?
6. Malware on a PC keeps resolving `c2-bad.example`. Which DNS-level technique both blocks the connection and identifies infected hosts?

*Answers:* 1. IPS; a false positive blocks legitimate traffic. · 2. NAC (with 802.1X), which checks devices before granting access. · 3. No: `none` only monitors and reports; `quarantine` or `reject` enforce. · 4. A WAF. · 5. A honeytoken. · 6. DNS sinkholing.

## Apply it
Check your own email domain and your laptop's firewall (both yours to inspect):
1. Look up the SPF and DMARC records of your Gmail address's domain:
   `dig +short TXT gmail.com` and `dig +short TXT _dmarc.gmail.com`. Read the DMARC policy (`p=`). In
   Gmail, open any message, choose "Show original" and read the SPF, DKIM and DMARC results at the top.
2. On NixOS, see what your firewall allows: `sudo nft list ruleset | less` (or `sudo iptables -L -n` on
   older setups). Find the rules NixOS generated from `networking.firewall` in your configuration.
3. In your NixOS config, confirm `networking.firewall.enable` isn't set to `false` and that
   `allowedTCPPorts` lists only ports you can justify. Write one sentence per open port.
4. Optional: in a home lab VM, run a honeyfile: create `~/Documents/bank-passwords.txt` and watch for access
   with `sudo auditctl -w /home/$USER/Documents/bank-passwords.txt -p r` (needs `security.auditd.enable`).

## Bridges
The firewall and segmentation pieces overlap with Network+ 4.3 in sec.network_defense; email
authentication is the defense against the phishing vectors in sec.threats_attacks, and it matters most in
FinTech security, where spoofed bank emails are the classic attack.

## Summary
- Segment (VLANs, screened subnet, microsegmentation) and filter with firewalls ending in implicit deny; NGFW sees apps, WAF protects one web app.
- IDS alerts from a copy of traffic; IPS sits inline and blocks. Signature misses zero-days, anomaly brings false positives.
- NAC (802.1X + posture checks) keeps rogue and unhealthy devices off; content filters and DNS filtering stop bad destinations.
- SPF (sending servers), DKIM (signature), DMARC (alignment + policy + reports, RFC 9989) fight domain spoofing.
- Sandboxes contain the untrusted; honeypots, honeyfiles, honeytokens and DNS sinkholes turn attacker activity into alerts.
