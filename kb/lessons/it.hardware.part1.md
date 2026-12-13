---
id: lesson.it_hardware.part1
topic: it.hardware
part: 1
title: "PC hardware refresher: from the motherboard to the network port"
est_minutes: 35
sources:
  - https://support.microsoft.com/en-us/windows/windows-11-system-requirements-86c11283-ea52-4782-9efd-7674389a7ba3
---

## Learn
You passed A+, so this is a fast refresher. The aim is to see each part the way a Network+ or
security person does: what it does for the data, what it says about the machine, and how you check it
from a shell without opening the case.

### The data path, in one table
| Part | Job | Bottleneck or failure you'll meet |
| --- | --- | --- |
| **CPU** | Runs instructions; cores run work in parallel | Thermal throttling (dust, dried thermal paste), missing virtualization support |
| **RAM** | Fast, volatile working space | Too little means swapping to disk; bad sticks mean random crashes |
| **Storage** (SATA SSD, NVMe SSD, HDD) | Keeps data when power is off | HDDs fail mechanically; SSDs wear out with writes. NVMe sits on PCIe lanes and is much faster than SATA |
| **Motherboard and chipset** | Connects everything; holds the firmware (UEFI) | Bad capacitors, BIOS/UEFI settings, slot sharing (one M.2 slot can disable a SATA port) |
| **PCIe slots** | Expansion: GPUs, NICs, NVMe, HBAs | Card in a slot with fewer lanes than it needs runs slower |
| **PSU** | Turns wall AC into the DC voltages the board uses | Under-sized or failing PSU causes reboots under load |
| **NIC** | Puts frames on the wire or the air | Wrong speed or duplex, bad cable, driver issues |

### What's beyond A+: server and security features
These show up in Network+ (data centres), Security+ and in your home lab:
- **ECC RAM** (error-correcting code): detects and fixes single-bit memory errors. Servers use it
  because silent corruption in a database is worse than a crash. Needs CPU and board support.
- **Redundant PSUs and hot-swap drives:** a server keeps running when one part dies, and you replace
  it without shutting down. Pair with **RAID** (1 = mirror, 5/6 = parity, 10 = mirror plus stripe).
  RAID is availability, **not** a backup: deleting a file deletes it on every disk.
- **TPM** (trusted platform module): a chip (or firmware feature) that stores keys and measures the
  boot process. BitLocker and LUKS can bind disk keys to it. Windows 11 requires TPM 2.0 and UEFI with
  Secure Boot support.
- **UEFI Secure Boot:** firmware checks that the boot loader is signed by a trusted key before running
  it, which blocks boot-level malware (bootkits).
- **Virtualization extensions** (Intel VT-x, AMD-V, plus IOMMU for passing devices to a VM): must be
  enabled in UEFI for hypervisors like KVM or Hyper-V to run well.
- **Out-of-band management** (a BMC, sold as iDRAC, iLO or IPMI): a tiny computer inside a server
  with its own network port, so you can power-cycle and see the console remotely. It is a high-value
  target: keep it on a separate management network.

### Network hardware inside the box
- A NIC has a **MAC address** burned in (but changeable in software), a link speed and duplex.
- Server and switch ports often use **SFP/SFP+ cages**: a slot where you plug in a transceiver module
  for fiber or copper. The module must match the fiber type and speed at both ends, which is a
  Network+ troubleshooting classic.
- Wi-Fi cards and Bluetooth often sit on the same M.2 card and share antennas.

**Analogy (kitchen):** the CPU is the line cook, RAM is the counter space, storage is the walk-in
fridge, PCIe lanes are the doors between them, and the PSU is the gas line. A great cook with a tiny
counter still waits on trips to the walk-in, which is what swapping feels like.

### Check it from Linux
| Command | Shows |
| --- | --- |
| `lscpu` | CPU model, cores, threads, virtualization flags |
| `free -h` | RAM and swap use |
| `lsblk -o NAME,SIZE,TYPE,MODEL` | Disks and partitions |
| `lspci` | PCIe devices (GPU, NIC, NVMe controller) |
| `lsusb` | USB devices |
| `ip link` | NICs and their MAC addresses |
| `sudo dmidecode -t memory` | RAM sticks, speed, whether ECC is reported |
| `sudo smartctl -a /dev/nvme0` | Drive health (from the smartmontools package) |

## Example: why is the new NAS slow?
A friend builds a file server: an old desktop, two HDDs in RAID 1 and a new 2.5 Gbps NIC. Copies over
the network top out far below what they expected.
1. `lspci` shows the NIC. `ethtool enp3s0` shows the link at 1000 Mb/s, not 2500: the switch port is
   only gigabit. That's one cap.
2. `lsblk` and `smartctl` show both disks healthy, but HDDs in RAID 1 write only as fast as one disk.
3. `free -h` shows plenty of RAM; `lscpu` and `top` show the CPU mostly idle during copies.
Conclusion: the network link and the spinning disks are the bottlenecks, not the CPU or RAM. A
2.5 Gbps switch helps only if the disks can keep up, so an SSD for active files is the next upgrade.

## Practice
1. A server must keep running when one power supply fails. What feature do you look for?
2. Is RAID 1 a backup? Why or why not?
3. Which chip lets a disk-encryption tool release the key only if the boot chain wasn't tampered with?
4. A hypervisor refuses to start VMs with hardware acceleration. What UEFI setting do you check first?
5. Which Linux command lists PCIe devices such as the NIC and NVMe controller?
6. Two switches are linked with fiber, but the link stays down. Both SFP modules are fine on their own. What hardware mismatch should you suspect?

*Answers:* redundant (hot-swap) PSUs · no: it copies deletions and corruption to both disks instantly; it protects against disk failure only · the TPM · virtualization extensions (VT-x / AMD-V) · `lspci` · the transceivers don't match each other or the fiber (single-mode vs multimode, or speed).

## Apply it
Make a hardware inventory of your NixOS machine in 15 minutes. Run `lscpu`, `free -h`,
`lsblk -o NAME,SIZE,TYPE,MODEL`, `lspci`, `ip link` and (if smartmontools is installed, or with
`nix shell nixpkgs#smartmontools`) `sudo smartctl -a` on your main drive. Write one line per part:
model, size or speed, and health. Then check: are virtualization flags (`vmx` or `svm`) present in
`lscpu`? Is Secure Boot on (`bootctl status` on systemd-boot)? Keep the note: it's the start of your
lab's asset inventory, which Security+ treats as the first security control.

## Bridges
This feeds directly into Network+ (net.network_hardware: NICs, transceivers, PoE) and into your home
lab. Security+ and CySA+ build on TPM, Secure Boot and asset inventory. For the electrician path,
PSU sizing is a power-budget problem, the same thinking as elec.ohms_law.

## Summary
- CPU, RAM, storage, PCIe, PSU and NIC each cap performance in their own way; find the bottleneck before buying parts.
- Server features: ECC RAM, redundant PSUs, hot-swap drives, RAID (availability, not backup) and out-of-band management.
- TPM and UEFI Secure Boot protect keys and the boot chain; Windows 11 requires TPM 2.0.
- SFP transceivers must match the fiber and speed at both ends.
- `lscpu`, `free`, `lsblk`, `lspci`, `ip link` and `smartctl` inventory a Linux box without opening it.
