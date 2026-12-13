---
id: lesson.net_troubleshooting_tools.part1
topic: net.troubleshooting_tools
part: 1
title: "The troubleshooting method and physical-layer problems"
est_minutes: 45
objectives: [cert.comptia_network_plus:5.1, cert.comptia_network_plus:5.2]
sources:
  - https://www.comptia.org/certifications/network
  - https://www.ieee802.org/3/
  - https://www.ieee802.org/3/bt/
---

## Learn
### The seven steps, in CompTIA's order
You know a version of this from A+. Network+ uses the same skeleton with network-specific details.
Learn the order exactly; the exam asks for it.

1. **Identify the problem.** Gather information, question users, identify symptoms, determine if
   anything has changed, duplicate the problem if possible, and approach multiple problems individually.
2. **Establish a theory of probable cause.** Question the obvious. Consider multiple approaches: work
   the OSI model **top-to-bottom or bottom-to-top**, or **divide and conquer** (start in the middle,
   e.g. ping the gateway, and go up or down depending on the result).
3. **Test the theory to determine the cause.** If it's confirmed, determine the next steps to resolve
   the problem. If not, establish a new theory or escalate.
4. **Establish a plan of action** to resolve the problem and identify potential effects.
5. **Implement the solution or escalate** as necessary.
6. **Verify full system functionality** and implement preventive measures if applicable.
7. **Document findings, actions, outcomes, and lessons learned** throughout the process.

Kitchen analogy: a sauce tastes wrong (identify). Too much salt? (theory). Taste the stock on its own
(test). Decide to add cream, knowing it'll thin the sauce (plan and effects). Do it (implement). Taste
the finished plate (verify), and change the recipe card (document).

### Cable problems
**Incorrect cable** is the first "obvious" thing to question:
- **Single-mode vs multimode fiber.** Single-mode has a tiny core (about 9 µm) and goes kilometres;
  multimode has a wider core (50 or 62.5 µm) for shorter runs. The optics at both ends must match the
  fiber type.
- **Category.** Cat 5 = 100 Mbps; Cat 5e and Cat 6 = 1 Gbps at 100 m (Cat 6 does 10 Gbps only to about
  55 m); Cat 6a and Cat 7 = 10 Gbps at 100 m; Cat 8 = 25/40 Gbps but only up to 30 m. A 10 Gbps link that
  keeps dropping to 1 Gbps may just be on Cat 5e.
- **STP vs UTP.** **Shielded** twisted pair has foil or braid to block electrical noise, and the shield
  must be grounded. **Unshielded** is the normal office cable. Next to motors or fluorescent ballasts, UTP
  can pick up noise.

**Signal degradation** has three causes:
- **Crosstalk:** signal leaking between pairs in the same cable, often from untwisting too much at the jack.
- **Interference** (EMI): noise from outside, e.g. power cables run in parallel, motors, lighting.
- **Attenuation:** signal getting weaker with distance. Copper past 100 m, or dirty/bent fiber.

**Improper termination:** wrong pin order (mixing T568A and T568B on one end), loose crimps, too much
untwisted wire. **TX/RX transposed:** on fiber, transmit must meet receive. If the two strands are
swapped, the link stays down; flip the pair.

### Interface problems: read the counters
A switch counts errors on each port. One error is noise; **increasing** counters are a clue.
| Counter | Means | Usual cause |
| --- | --- | --- |
| **CRC** (cyclic redundancy check) errors | Frame arrived damaged; its checksum didn't match | Bad cable, EMI, bad termination, duplex mismatch |
| **Runts** | Frames shorter than the 64-byte Ethernet minimum | Collisions, duplex mismatch, faulty NIC |
| **Giants** | Frames over 1518 bytes (the standard maximum) | MTU or jumbo-frame mismatch, faulty NIC |
| **Drops** | Frames discarded, often because a buffer was full | Congestion, a port overloaded |

**Port status** tells you whether the port is even trying:
- **Administratively down:** someone typed `shutdown` on it. The fix is `no shutdown`.
- **Error disabled** (err-disabled): the switch shut it down to protect itself, e.g. a port-security
  violation or BPDU guard catching a rogue switch. Fix the cause, then bounce the port.
- **Suspended:** usually a link-aggregation (port-channel) member whose settings don't match the others.

### Hardware problems
**PoE** (Power over Ethernet) powers phones, cameras and APs through the data cable:
| Standard | Name | Power at the switch port |
| --- | --- | --- |
| 802.3af | PoE | 15.4 W |
| 802.3at | PoE+ | 30 W |
| 802.3bt | PoE++ (Type 3 / Type 4) | 60 W / 90 W |

Two failure modes: **power budget exceeded** (a 370 W switch can't feed twenty 30 W cameras; the last
devices don't power on) and **incorrect standard** (a PTZ camera that needs 802.3bt on an 802.3at port
boots and reboots, or runs without its heater/motor).

**Transceivers** (SFP modules) can **mismatch** (single-mode optic on multimode fiber, 10G optic in a 1G-only
port, different wavelengths at each end) or have poor **signal strength**: received light, in dBm,
outside the optic's supported range because of dirty connectors, tight bends or too long a run.

## Example
A user's desk phone keeps rebooting, and their PC is slow.
1. **Identify:** question the user. It started Monday. What changed? Facilities installed new cameras on
   the same switch.
2. **Theory:** question the obvious. Two theories: the PoE budget is exceeded, or the cable is damaged.
3. **Test:** `show power inline` shows the switch at 368 of 370 W. Theory confirmed for the phone. For the
   PC, `show interface` shows CRC errors rising: a second problem, handled separately.
4. **Plan:** move two cameras to another PoE switch; effect: those cameras blink off for a minute.
   Replace the PC's patch cable.
5. **Implement** in a quiet moment.
6. **Verify:** the phone stays up, CRC counters stop rising. **Preventive:** set PoE priority so phones
   win over cameras.
7. **Document** it all in the ticket.

## Practice
1. Put in order: verify, theory, document, identify, plan, test, implement.
2. A fiber link stays down after install; both ends are lit. First physical thing to try?
3. Counters show rising giants after someone enabled jumbo frames on a server. Cause?
4. A port shows "administratively down". What happened?
5. An AP needs 25 W. Which is the oldest PoE standard that can power it?

*Answers:* identify → theory → test → plan → implement → verify → document · swap TX/RX (roll the
strands) · MTU mismatch (the switch port isn't set for jumbo frames) · someone shut it with
`shutdown` · 802.3at (PoE+, 30 W)

## Apply it
On your laptop's wired port (or a USB Ethernet adapter):
1. `ip -s link show <interface>` shows RX/TX errors and drops. `nix-shell -p ethtool --run 'ethtool -S <interface>'`
   shows detailed counters, and `ethtool <interface>` shows link speed and duplex.
2. Swap in an old or cheap patch cable and compare the negotiated speed and the counters.
3. Write the seven steps on a card from memory, then check them against this lesson.

## Bridges
EMI and attenuation are electrical ideas: in your electrician track you'll see why data cable must keep
its distance from power conductors. In OT plants, shielded cable and correct grounding are the norm
because motors and drives make the floor electrically noisy.

## Summary
- Identify → theory → test → plan → implement/escalate → verify → document. Learn the order exactly.
- Cable faults: wrong type (SMF/MMF, Cat rating, STP/UTP), crosstalk, interference, attenuation, bad termination, TX/RX swapped.
- Rising CRC errors and runts point to cabling or duplex; giants to MTU; drops to congestion.
- Port status: admin down = shut by a person; err-disabled = shut by the switch; suspended = bundle mismatch.
- PoE: af 15.4 W, at 30 W, bt 60/90 W. Watch the budget and the standard. Optics must match and get enough light.
