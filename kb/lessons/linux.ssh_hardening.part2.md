---
id: lesson.linux_ssh_hardening.part2
topic: linux.ssh_hardening
part: 2
title: "Host hardening: fewer services, a default-deny firewall and fail2ban"
est_minutes: 40
sources:
  - https://wiki.nftables.org/wiki-nftables/index.php/Simple_ruleset_for_a_workstation
  - https://man7.org/linux/man-pages/man8/ss.8.html
  - https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html
  - https://search.nixos.org/options?query=networking.firewall
  - https://search.nixos.org/options?query=services.fail2ban
  - https://nixos.org/manual/nixos/stable/
---

## Learn
Part 1 locked the front door (SSH). Host hardening asks the wider question: **what can reach this
machine at all, and what happens when someone keeps trying?** Three layers, in order of value:
1. **Don't run it**: a service that isn't running can't be attacked.
2. **Don't expose it**: a host firewall drops everything you didn't explicitly allow.
3. **Watch and react**: log refused and failed attempts, and ban repeat offenders.

**Analogy (security, banking):** a bank branch locks the doors it doesn't use (fewer services), has one
staffed entrance with a guard checking a list (default-deny firewall with allow rules), and the guard
remembers anyone who tried the wrong badge three times and turns them away for a while (fail2ban).

### Layer 1: what's listening?
```bash
sudo ss -tulpn
```
`ss` lists sockets: `-t` TCP, `-u` UDP, `-l` listening only, `-p` the owning process, `-n` numbers
instead of names. Read the **Local Address** column carefully:

| Local address | Reachable from |
| --- | --- |
| `127.0.0.1:8000` or `[::1]:8000` | This machine only (loopback), like Kindling's API |
| `0.0.0.0:22` or `[::]:22` or `*:22` | Every interface: the network can reach it unless a firewall stops it |
| `192.168.1.20:631` | Only via that one address |

For anything listening that you don't need: stop it and keep it off. Classic distros:
`systemctl disable --now cups`, or `systemctl mask` to make sure. NixOS: set the module's
`enable = false` (e.g. `services.printing.enable = false;`) and rebuild; the service is simply gone.

`systemd-analyze security` scores each running service on how much it's sandboxed (from "OK" to
"UNSAFE"); `systemd-analyze security sshd` explains one in detail. It's a good map of where systemd's
hardening options (`ProtectSystem=`, `PrivateTmp=`, `NoNewPrivileges=`) could help.

### Layer 2: a host firewall
A host firewall filters packets on the machine itself. On modern Linux the engine is **nftables** (the
successor to iptables); `ufw` and `firewalld` are friendlier front ends over it. A sane inbound policy is
the same everywhere:

```text
table inet filter {
  chain input {
    type filter hook input priority 0; policy drop;   # default: drop everything inbound
    ct state established,related accept               # replies to connections WE started
    ct state invalid drop
    iif "lo" accept                                   # loopback: the machine talking to itself
    meta l4proto { icmp, ipv6-icmp } accept           # ping and IPv6 neighbour discovery
    tcp dport 22 accept                               # the one service we chose to expose
  }
}
```
`ct state established,related` is what makes it **stateful**: you can browse the web without an
inbound rule for every website, because the replies belong to a connection you opened. Everything else
inbound hits `policy drop`.

### The NixOS way
NixOS ships this model already:

| Option | Default | Meaning |
| --- | --- | --- |
| `networking.firewall.enable` | `true` | A stateful firewall blocks unallowed inbound TCP/UDP |
| `networking.firewall.allowedTCPPorts` | `[ ]` | Ports open on every interface |
| `networking.firewall.interfaces.<name>.allowedTCPPorts` | | Ports open on one interface only |
| `networking.firewall.logRefusedConnections` | `false` | Log refused connections to the kernel log (`journalctl -k`) |
| `networking.nftables.enable` | `false` | Use the nftables backend instead of iptables |
| `services.openssh.openFirewall` | `true` | Enabling sshd also opens its port |

Your own config already uses the per-interface form for the lab's management network
(`networking.firewall.interfaces."virbr-mgmt"`): opening a port on one interface instead of all of them
is exactly the least-exposure habit this lesson is about. To expose SSH only on a lab network, set
`services.openssh.openFirewall = false;` and add 22 under that interface instead.

### Layer 3: fail2ban
**fail2ban** reads logs, and when one address fails too often in a time window, it adds a firewall rule
banning that address for a while. On NixOS:

```nix
services.fail2ban = {
  enable = true;      # default false
  maxretry = 3;       # the NixOS default: failures before a ban
  bantime = "1h";     # the default is "10m"
};
```
NixOS includes a default `sshd` jail (a *jail* is one filter plus one ban action), and sets sshd's
`LogLevel` to `VERBOSE` so fail2ban can see failed attempts. fail2ban is noise reduction: with
passwords off (part 1) brute force can't succeed anyway, but bans cut log spam and slow scanners.

## Example: who is knocking?
A small VPS (rented cloud server) with SSH exposed. Its journal is full of lines like
`Failed password for invalid user admin from 203.0.113.7 port 51514 ssh2`. Rank the sources with the
pipeline from shell scripting part 3:
```bash
journalctl -u sshd --since today --no-pager \
  | grep -E 'Failed|Invalid user' \
  | grep -oE 'from [0-9a-f.:]+' | cut -d' ' -f2 \
  | sort | uniq -c | sort -rn | head
```
```text
    412 203.0.113.7
     96 198.51.100.23
     11 192.0.2.44
```
Then the hardening checklist: passwords off and `AllowUsers` set (part 1); `ss -tulpn` shows only sshd
on a public address; the firewall allows 22 and nothing else; fail2ban enabled; after a day, the same
pipeline shows the attempts dropping off as addresses get banned (`sudo fail2ban-client status sshd`
lists them).

## Practice
1. `ss -tulpn` shows `0.0.0.0:5432 postgres`. Who can reach it if there's no firewall?
2. Why does a stateful firewall need `ct state established,related accept`?
3. On NixOS, how do you allow TCP 8080 on interface `wg0` only?
4. You enabled `services.openssh` on a laptop and never touched the firewall. Is port 22 open?
5. With `PasswordAuthentication no`, what does fail2ban still add?
6. Which tool scores how well each systemd service is sandboxed?

*Answers:* anything that can route to the machine, on every interface · so replies to connections you started get back in while the default policy drops everything else · `networking.firewall.interfaces.wg0.allowedTCPPorts = [ 8080 ];` · yes: `services.openssh.openFirewall` defaults to true · it bans noisy addresses, cutting log spam and slowing scanners (it doesn't add a new way to stop a correct key) · `systemd-analyze security`.

## Apply it
Audit your daily driver (read-only, 20–30 minutes):
1. `sudo ss -tulpn`. For each line, write: program, address (loopback or all interfaces), and "need it?".
   Kindling's `make serve` should appear on `127.0.0.1:8000` only if it's running.
2. `sudo nft list ruleset | less` (or `sudo iptables -S` if you haven't enabled nftables). Find the
   rules NixOS generated from `allowedTCPPorts` and your per-interface lab rules.
3. From your lab VM (or another device on your LAN), run `nmap -Pn <laptop-ip>` and compare with step 1:
   anything listening on all interfaces but not open from outside is the firewall doing its job.
4. `systemd-analyze security | head -20`: note the three most exposed services.
Write a five-line "attack surface" note for your machine. It's a perfect first entry for a hardening
log, and the raw material for the sec.attack_surface topic.

## Bridges
This is the "your own machine as a lab" bridge in action: NixOS options are declarative hardening, so
your config file *is* your firewall policy and service inventory. It feeds sec.attack_surface and
sec.network_defense directly, and default-deny plus stateful filtering is the same model you'll see in
Network+ firewall and ACL questions.

## Summary
- Harden in layers: don't run it, don't expose it, watch and react.
- `ss -tulpn` shows what listens; `0.0.0.0`/`[::]` means every interface, `127.0.0.1` means local only.
- Host firewall: default-drop inbound, allow established/related, loopback, ICMP, then only chosen ports.
- NixOS: firewall on by default; `allowedTCPPorts` (or per-interface); `openssh.openFirewall` defaults true.
- fail2ban bans repeat offenders (NixOS: `services.fail2ban.enable`, default sshd jail, maxretry 3, bantime 10m).
