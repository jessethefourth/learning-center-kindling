---
id: lesson.net_network_services.part2
topic: net.network_services
part: 2
title: "Name resolution and time: DNS, NTP, PTP and NTS"
est_minutes: 45
objectives: [cert.comptia_network_plus:3.4]
sources:
  - https://www.rfc-editor.org/rfc/rfc1034
  - https://www.rfc-editor.org/rfc/rfc1035
  - https://www.rfc-editor.org/rfc/rfc4033
  - https://www.rfc-editor.org/rfc/rfc7858
  - https://www.rfc-editor.org/rfc/rfc8484
  - https://www.rfc-editor.org/rfc/rfc5905
  - https://www.rfc-editor.org/rfc/rfc8915
  - https://standards.ieee.org/ieee/1588/6825/
---

## Learn
### DNS: "what's the address for this name?" (RFC 1034/1035, port 53)
DNS turns names into addresses, like a phone book. Queries normally use UDP 53; large answers and
**zone transfers** (copying a whole zone between servers) use TCP 53.

Your computer asks a **recursive resolver** (your router, your ISP, or `1.1.1.1`). A **recursive** query
means "go find the full answer for me". The resolver then does the legwork: it asks a root server,
which points it to the `.com` servers, which point it to the domain's own **authoritative** server, which
gives the real answer. The resolver **caches** that answer for its **TTL** (time to live, in seconds).

- An **authoritative** answer comes from a server that holds the zone itself.
- A **non-authoritative** answer comes from a cache somewhere else. `nslookup` literally prints
  "Non-authoritative answer:" when your resolver answered from cache. That's normal, not an error.

A **zone** is the part of the namespace one set of servers is responsible for (e.g. `example.com`).
- **Primary** server: holds the editable master copy of the zone.
- **Secondary** server: holds a read-only copy pulled from the primary by zone transfer, for redundancy.
  Both are authoritative.
- **Forward zone:** name → address (A, AAAA, and friends).
- **Reverse zone:** address → name, using PTR records under special domains: `in-addr.arpa` for IPv4
  (written backwards: `10.2.0.192.in-addr.arpa` for `192.0.2.10`) and `ip6.arpa` for IPv6.

| Record | Maps | Example use |
| --- | --- | --- |
| **A** | name → IPv4 address | `www` → `192.0.2.10` |
| **AAAA** | name → IPv6 address | `www` → `2001:db8::10` |
| **CNAME** | name → another name (an alias) | `shop` → `www.example.com` |
| **MX** | domain → its mail servers, with a preference number (lower wins) | `10 mail.example.com` |
| **TXT** | free text | email security (SPF, DKIM, DMARC), proving you own a domain |
| **NS** | which servers are authoritative for a zone | `ns1.example.com` |
| **PTR** | address → name (reverse lookup) | mail servers check that a sender's IP has one |

### The **hosts file**
Before asking DNS, most systems check a local file: `/etc/hosts` on Linux and macOS,
`C:\Windows\System32\drivers\etc\hosts` on Windows. A line like `192.168.1.5 nas` overrides DNS on that
machine only. Handy for testing, and a favourite of malware that redirects banking sites. On NixOS you
set it declaratively with `networking.hosts` rather than editing the file.

### Securing DNS
Classic DNS is plain text and unauthenticated. Three fixes, which solve different problems:
- **DNSSEC** (RFC 4033–4035) adds **digital signatures** (RRSIG records, checked with DNSKEY and DS
  records) so a resolver can prove an answer really came from the zone owner and wasn't altered.
  It gives **integrity and authenticity, not privacy**: anyone can still read the query.
- **DoT, DNS over TLS** (RFC 7858): wraps DNS in TLS on **TCP 853**. Private, but the dedicated port is
  easy for a network admin to spot or block.
- **DoH, DNS over HTTPS** (RFC 8484): DNS inside ordinary HTTPS on **443**. Private, and blends in with
  web traffic, which is great for users and a headache for corporate filtering.

Banking analogy: DNSSEC is the bank's tamper-evident seal on a statement (you know it's genuine, but the
envelope is clear plastic). DoT and DoH are the opaque envelope (no one can read it in transit).

### Time protocols
Clocks drift. Time matters more than it looks: TLS certificates have validity dates, Kerberos logins
fail with too much clock skew, and logs from different machines can't be lined up during an incident.
- **NTP** (RFC 5905, **UDP 123**): syncs clocks to within milliseconds over normal networks. Sources are
  arranged in **strata**: stratum 0 is the reference clock (atomic or GPS), stratum 1 servers are
  wired straight to it, stratum 2 syncs from stratum 1, and so on.
- **PTP, Precision Time Protocol** (IEEE 1588): for sub-microsecond accuracy, using **hardware
  timestamps** in network cards and switches. Used in trading systems, telecom and power-grid and
  industrial control networks.
- **NTS, Network Time Security** (RFC 8915): adds authentication to NTP so an attacker can't feed you a
  fake time. A TLS handshake (NTS-KE, TCP 4460) hands out keys, then normal NTP packets carry proof
  they're genuine.

## Example
Email from `example.com` is bouncing. Work through the records with `dig`:
1. `dig example.com MX` returns `10 mail.example.com`. Good: mail has somewhere to go.
2. `dig mail.example.com A` returns nothing. **That's the fault:** the MX points to a name with no
   address. (An MX must point to a name with an A/AAAA record, never to a CNAME.)
3. After the admin adds the A record `198.51.100.25`, `dig -x 198.51.100.25` checks the **PTR** in the
   reverse zone, because receiving servers often reject mail from IPs with no matching PTR.
4. `dig example.com TXT` shows `v=spf1 ...`, the SPF record listing who may send mail for the domain.
5. Your resolver may still serve the old empty answer until the TTL runs out. `dig @ns1.example.com
   mail.example.com` asks the **authoritative** server directly and skips the cache.

## Practice
1. Which record would you add to make `files.example.com` an alias of `nas.example.com`?
2. Which DNS security option stops tampering but not eavesdropping?
3. Which port does DoT use? And DoH?
4. A server holds a read-only copy of a zone received by zone transfer. What is it?
5. A substation relay needs time accurate to under a microsecond. NTP or PTP?

*Answers:* CNAME · DNSSEC · TCP 853 · 443 · a secondary (and still authoritative) server · PTP

## Apply it
On NixOS (`nix-shell -p dnsutils` gives `dig` and `nslookup`):
1. `nslookup example.com`, then `dig example.com NS`, then `dig @<one of those NS servers> example.com`.
   Compare: which answer was non-authoritative, and which had the `aa` (authoritative answer) flag?
2. `dig +dnssec cloudflare.com` shows RRSIG records. `dig +dnssec @1.1.1.1 cloudflare.com` should show
   the `ad` (authenticated data) flag, meaning the resolver validated the signatures.
3. `dig -x 1.1.1.1` for a reverse lookup. Note the `in-addr.arpa` name in the question section.
4. `timedatectl timesync-status` shows your NTP server, stratum and offset.
5. Read `/etc/hosts`. Where on NixOS would you add an entry so it survives a rebuild?

## Bridges
DNS is the first thing an attacker poisons or tunnels data through, so DNS logs are gold for CySA+
analysts. PTP is critical in OT: power utilities rely on precise, shared time stamps to compare
measurements across a grid, and a spoofed clock there is a physical-world problem.

## Summary
- Recursive resolvers chase the answer; authoritative servers own it; cached answers are non-authoritative.
- Primary holds the master zone, secondary a transferred copy. Forward = name→IP, reverse = IP→name (PTR, in-addr.arpa).
- Know A, AAAA, CNAME, MX, TXT, NS, PTR. The hosts file overrides DNS locally.
- DNSSEC = signed answers (integrity); DoT (853) and DoH (443) = encrypted queries (privacy).
- NTP (UDP 123) for ms accuracy, PTP (IEEE 1588) for sub-µs with hardware timestamps, NTS for authenticated NTP.
