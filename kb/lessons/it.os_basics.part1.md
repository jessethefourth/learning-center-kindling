---
id: lesson.it_os_basics.part1
topic: it.os_basics
part: 1
title: "Three operating systems, one model: boot, processes, files and network settings"
est_minutes: 35
---

## Learn
A+ taught you where the buttons are in Windows, macOS and Linux. This refresher goes one level down:
every operating system (OS) does the same five jobs, and once you see them side by side you can
support any of them, and you know exactly where Network+ settings live on each.

### The five jobs of an OS
1. **Boot:** get from power-on to a running system.
2. **Run programs:** schedule processes and services, isolate them from each other.
3. **Manage storage:** file systems, permissions.
4. **Talk to hardware:** drivers.
5. **Talk to the network:** IP settings, DNS resolver, firewall.

### Boot, step by step
| Stage | What happens | Typical failure |
| --- | --- | --- |
| Firmware (UEFI) | Tests hardware (POST), finds a boot entry on the EFI system partition | No boot device, Secure Boot blocks an unsigned loader |
| Boot loader | Windows Boot Manager, systemd-boot or GRUB on Linux, Apple's loader on a Mac | Broken entry after a dual-boot install |
| Kernel | Loads drivers, mounts the root file system | Missing storage driver, "inaccessible boot device" |
| Init / service manager | systemd (Linux), launchd (macOS), the Service Control Manager (Windows) starts services | A service hangs the boot or fails silently |
| Login | User session, startup apps | Slow logon from too many startup items or a bad profile |

Knowing the stage tells you which tool to reach for: UEFI setup for stage 1, a recovery USB for 2 and
3, safe mode or the previous NixOS generation for 4 and 5.

### Side by side
| Job | Windows | macOS | Linux |
| --- | --- | --- | --- |
| Native file system | NTFS | APFS | ext4, Btrfs, XFS |
| Services | `services.msc`, `Get-Service` | `launchctl` | `systemctl` |
| Processes | Task Manager, `Get-Process` | Activity Monitor, `ps` | `ps`, `top`, `htop` |
| Logs | Event Viewer | Console app, `log show` | `journalctl` |
| Drivers | Device Manager | Mostly built in | Kernel modules, `lsmod` |
| IP settings | `ipconfig /all`, `Get-NetIPConfiguration` | `ifconfig`, `networksetup` | `ip addr`, `ip route`, `nmcli` |
| DNS cache | `ipconfig /flushdns` | `dscacheutil -flushcache` (plus restarting mDNSResponder) | `resolvectl flush-caches` (systemd-resolved) |
| Hosts file | `C:\Windows\System32\drivers\etc\hosts` | `/etc/hosts` | `/etc/hosts` |
| Firewall | Windows Defender Firewall | Application firewall, `pf` | nftables (front ends: firewalld, ufw, NixOS `networking.firewall`) |

### Beyond A+: the Network+ view of an OS
When a user "has no internet", the OS holds four answers. Ask for them in this order:
1. **IP address and mask:** a 169.254.x.x address (APIPA, automatic private addressing) means the
   client never heard back from DHCP.
2. **Default gateway:** the router for anything off the local subnet.
3. **DNS servers:** if `ping 1.1.1.1` works but names don't resolve, it's DNS.
4. **Hosts file and DNS cache:** both answer before the DNS server does, so a stale entry or a
   malicious one (a classic malware trick) can send a name to the wrong address.

**Analogy (banking):** the OS is the bank branch's back office. The boot process is opening the
branch (alarm off, vault timer, tellers log in), services are the departments running all day, the
file system is the records room with its access rules, and network settings are the branch's routing
number and phone list. Different banks, same back office jobs.

## Example: "Outlook works but websites don't"
A Windows user can get email but no website loads.
1. `ipconfig /all`: address 192.168.10.57/24, gateway 192.168.10.1, DNS 192.168.10.1. Looks fine.
2. `ping 192.168.10.1` works; `ping 1.1.1.1` works. So the IP path to the internet is fine.
3. `nslookup example.com` works too. DNS is fine.
4. Browsers still fail. Settings, Network and internet, Proxy shows a manual proxy the user didn't set.
   Email works because the mail client doesn't use the system proxy.
5. Remove the proxy, browsers work. Because an unexpected proxy is a common malware sign, run a full
   scan and check the hosts file too, then document it.
The model (IP, gateway, DNS, then OS-level redirects like hosts, proxy and cache) narrowed it down in
five minutes.

## Practice
1. A laptop shows the address 169.254.33.9. What failed?
2. Which file on all three OSes can override DNS for a name, and why do attackers like it?
3. What is the Linux equivalent of Windows Event Viewer?
4. A Linux service failed at boot. Which command shows its status, and which shows its logs?
5. Which native file system does macOS use, and which does Windows use?
6. `ping 8.8.8.8` works but `ping example.com` doesn't. Which of the four network settings do you check next?

*Answers:* DHCP: the client got no lease and assigned itself an APIPA address · the hosts file; entries there win before DNS, so malware can redirect banking or update sites · `journalctl` · `systemctl status <name>` and `journalctl -u <name>` · APFS and NTFS · DNS (servers, then the cache and hosts file).

## Apply it
On your NixOS machine, map the five jobs to real output:
1. Boot: `systemd-analyze` and `systemd-analyze blame | head` show how long boot took and which
   services were slowest.
2. Services: `systemctl --failed` should list nothing.
3. Storage: `df -hT` shows each file system and its type.
4. Drivers: `lsmod | head` lists loaded kernel modules.
5. Network: `ip addr`, `ip route` and `resolvectl status` (or `cat /etc/resolv.conf`) give you the
   IP, gateway and DNS. Then `cat /etc/hosts`.
Write the four network answers down (IP/mask, gateway, DNS, hosts entries). If you have access to a
Windows or Mac, find the same four on it with the commands in the table.

## Bridges
The four network answers are the start of every Network+ problem (net.network_services covers DHCP
and DNS in depth), and linux.systemd_services goes deep on the Linux service manager. A tampered hosts
file or a rogue proxy is also a Security+ indicator of compromise (sec.incident_response).

## Summary
- Every OS boots, runs processes, manages storage, drives hardware and talks to the network; only the tools differ.
- Boot stages: UEFI, boot loader, kernel, service manager, login. The failing stage tells you the fix.
- Logs: Event Viewer, `log show`, `journalctl`. Services: `services.msc`, `launchctl`, `systemctl`.
- For "no internet", check IP/mask, gateway, DNS, then hosts file, DNS cache and proxy.
- An APIPA (169.254.x.x) address means DHCP failed.
