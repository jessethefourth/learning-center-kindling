---
id: lesson.net_network_services
topic: net.network_services
title: "Network services: DNS, DHCP and NTP"
est_minutes: 40
sources:
  - https://www.rfc-editor.org/rfc/rfc1034
  - https://www.rfc-editor.org/rfc/rfc1035
  - https://www.rfc-editor.org/rfc/rfc2131
  - https://www.rfc-editor.org/rfc/rfc5905
---

## Learn
Three quiet services make every network usable. When they break, *everything* looks broken.

### DHCP: "here's your address" (RFC 2131, UDP 67/68)
A new device has no IP address, so it shouts for one. The exchange is **DORA**:
1. **Discover:** the client broadcasts "any DHCP servers out there?"
2. **Offer:** a server offers an address.
3. **Request:** the client asks for that address.
4. **Acknowledge:** the server confirms, and **leases** it for a set time.

The lease includes more than the address. It also carries the **subnet mask**, the **default gateway**
(the router) and the **DNS servers**. If no server answers, the client falls back to a `169.254.x.x`
address, which is your clue.

### DNS: "what's the address for this name?" (RFC 1034/1035, port 53)
DNS turns names into addresses, like a phone book. Your computer asks a **resolver**. The resolver asks
the root servers, then the `.com` servers, then the domain's own **authoritative** server, and
**caches** the answer for its **TTL** (time to live). Record types to know:

| Record | Maps |
| --- | --- |
| A | name → IPv4 address |
| AAAA | name → IPv6 address |
| CNAME | name → another name (an alias) |
| MX | domain → its mail servers |
| PTR | address → name (reverse lookup) |
| TXT | free text (used for email security: SPF, DKIM, DMARC) |
| NS | which servers are authoritative for a zone |

### NTP: "what time is it?" (RFC 5905, UDP 123)
Clocks drift. NTP keeps them in sync with accurate sources arranged in **strata**: stratum 0 is the
reference clock (atomic or GPS), stratum 1 servers are connected directly to it, and so on down.
Time matters more than it looks:
- TLS certificates have validity dates, so a wrong clock breaks HTTPS.
- Kerberos logins fail with too much clock skew.
- Logs from different machines can't be lined up during an incident if their clocks disagree.

## Example
A help-desk call: "The internet is down." You check:
1. `ip addr` shows `169.254.20.7`, so **DHCP** failed. Check the cable or Wi-Fi, then the DHCP server.
2. The address is fine, and `ping 1.1.1.1` works, but `ping example.com` fails. That's **DNS**: check
   which resolver the machine uses.
3. Some sites show certificate errors and the clock reads 2019. That's **NTP**.

## Practice
1. Put DORA in order and say who sends each step.
2. Which record would you check if email isn't arriving at a domain?
3. Pinging an IP works but pinging the name fails. Which service?
4. Why can a wrong clock break HTTPS?

*Answers:* Discover (client), Offer (server), Request (client), Acknowledge (server) · MX · DNS ·
certificates are only valid between two dates.

## Apply it
- `resolvectl status` (or `cat /etc/resolv.conf`) shows which DNS servers your machine uses.
- `dig example.com A`, `dig example.com MX` and `dig -x 1.1.1.1` show forward, mail and reverse lookups.
  On NixOS, `nix-shell -p dnsutils` provides `dig`.
- `timedatectl` shows whether your clock is synced by NTP.

Write one sentence for each: what you saw, and what would break if it were wrong.

## Summary
- DHCP hands out address, mask, gateway and DNS through DORA (UDP 67/68). A 169.254 address means it failed.
- DNS turns names into addresses (port 53). Know A, AAAA, CNAME, MX, PTR, TXT and NS.
- NTP keeps clocks right (UDP 123). Bad time breaks certificates, logins and incident timelines.
