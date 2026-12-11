---
id: lesson.net_troubleshooting_tools
topic: net.troubleshooting_tools
title: "Network troubleshooting tools"
est_minutes: 45
sources:
  - https://www.rfc-editor.org/rfc/rfc792
  - https://www.rfc-editor.org/rfc/rfc4443
  - https://www.tcpdump.org/
  - https://www.wireshark.org/docs/
---

## Learn
You already know the troubleshooting *method* from A+: identify the problem, form a theory, test it,
make a plan, fix it, verify, and document. These are the network tools that test theories. Work
**bottom-up through the layers**.

| Tool | Layer | Answers | Example |
| --- | --- | --- | --- |
| Cable tester / link lights | 1 | Is the cable good? Are all pairs wired right? | Check before blaming software |
| `ip link`, `ip addr` | 2–3 | Is the interface up? Do I have an address? | A 169.254 address means DHCP failed |
| `ping` | 3 | Can I reach that IP? How fast? | `ping -c 4 192.168.1.1` |
| `traceroute` / `tracepath` (`tracert` on Windows) | 3 | Where along the path does it stop? | `tracepath 1.1.1.1` |
| `ss` (or `netstat`) | 4 | What's listening? What's connected? | `ss -tlnp` |
| `dig`, `nslookup` | 7 | Does the name resolve? | `dig example.com` |
| `curl -v` | 7 | Does the web server answer, and what does it say? | `curl -v https://example.com` |
| `tcpdump`, Wireshark | 2–7 | What is actually on the wire? | `sudo tcpdump -i any port 53` |

**How they work:**
- **ping** sends ICMP **Echo Request** messages and waits for **Echo Reply** (RFC 792; ICMPv6 for IPv6
  is RFC 4443). No reply doesn't always mean "down": many hosts and firewalls block ping.
- **traceroute** sends probes with a **TTL** (time to live) of 1, then 2, then 3, and so on. Each router
  that drops a probe because its TTL hit 0 sends back an ICMP **Time Exceeded** message, which reveals
  that hop. Rows of `* * *` mean a hop didn't answer. If the trace stops there, that's where to look.
- **Packet capture** records actual frames. It's the ground truth when every other tool disagrees. Only
  capture on networks you own or are allowed to monitor.

## Example
"Websites won't load." Bottom-up:
1. `ip addr`: you have `192.168.1.50/24`, so layers 1–3 are configured locally.
2. `ping -c 4 192.168.1.1`: replies come back, so the LAN and gateway are fine.
3. `ping -c 4 1.1.1.1`: replies come back, so the internet path is fine.
4. `dig example.com`: it times out, so **DNS** is broken.
5. `resolvectl status` shows a DNS server that no longer exists. Fix the setting, then verify and document.

Each test cut the problem space in half. That's the whole skill.

## Practice
1. `ping` to the gateway fails but the link light is on. What do you check next?
2. A traceroute shows replies through hop 4, then `* * *` forever. What does that suggest?
3. Which tool shows whether a service is listening on port 443 on *this* machine?
4. Why might `ping` fail even though a web server is working fine?

*Answers:* the IP configuration (`ip addr`), then the ARP/neighbor table (`ip neigh`) and the cable
· the problem is likely at or just past hop 5, or those routers don't answer probes · `ss -tlnp` · the
server or a firewall blocks ICMP.

## Apply it
On your own machine:
1. Run `tracepath 1.1.1.1` and count the hops to the internet. Which hop is your home router?
2. Run `nix-shell -p tcpdump --run 'sudo tcpdump -i any -c 10 port 53'` in one terminal. In another,
   run `dig example.com`. Find your query and its answer in the capture.
3. Write the 5-step bottom-up check from the Example as your own checklist.

## Summary
- Test bottom-up: link, address, gateway, internet, DNS, application.
- ping uses ICMP echo; a missing reply isn't proof something is down. traceroute uses rising TTLs and
  ICMP Time Exceeded.
- `ss` shows listeners, `dig` tests DNS, `curl -v` tests the application, and packet captures are ground
  truth (on networks you're allowed to monitor).
