---
id: lesson.net_wireless.part1
topic: net.wireless
part: 1
title: "Wi-Fi bands, channels, SSIDs and access points"
est_minutes: 45
objectives: [cert.comptia_network_plus:2.3]
sources:
  - https://www.ieee802.org/11/
  - https://www.cisco.com/c/en/us/support/docs/wireless-mobility/80211/200069-Overview-on-802-11h-Transmit-Power-Cont.pdf
  - https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-16/config-guide/b_wl_17_16_cg/m_config_band_select_ewlc.html
  - https://www.fcc.gov/document/fcc-opens-6-ghz-band-wi-fi-and-other-unlicensed-uses-0
  - https://www.rfc-editor.org/rfc/rfc5415
---

## Learn
Wi-Fi (IEEE 802.11) is radio. Picking bands and channels well matters more than buying a faster AP.

### Frequency options
| Band | Range | Strengths | Weaknesses |
| --- | --- | --- | --- |
| **2.4 GHz** | Longest | Passes walls well; every device supports it | Only 3 non-overlapping channels; crowded (microwaves, Bluetooth, neighbours) |
| **5 GHz** | Medium | Many more channels, faster | Weaker through walls; some channels need radar checks (DFS) |
| **6 GHz** | Shortest | Wide, clean spectrum; Wi-Fi 6E and 7 only | Needs new devices; shortest reach; WPA3 required |

In the US, the FCC opened **5.925–7.125 GHz** (1,200 MHz) to Wi-Fi in 2020, room for up to fourteen
80 MHz or seven 160 MHz channels.

**Band steering** is an AP feature that nudges dual-band clients onto 5 or 6 GHz (for example by
answering their 2.4 GHz probes slowly), leaving 2.4 GHz for older devices.

### Channels
A **channel** is a slice of a band. In 2.4 GHz, channels are numbered 1–11 in the US (1–13 in much
of the world), but their centres are only 5 MHz apart while each signal is about 20 MHz wide. So
neighbouring channels overlap and interfere. The **non-overlapping channels are 1, 6 and 11**. Use only
those, and give neighbouring APs different ones.

**Channel width:** 20 MHz is the base. Bonding channels into 40, 80 or 160 MHz (and 320 MHz in Wi-Fi 7
on 6 GHz) gives more speed but uses up more of the band, so fewer APs can sit side by side without
overlapping. In a busy office, narrower is often faster overall. On 2.4 GHz, stick to 20 MHz.

**Regulatory impacts:** each country decides which channels and transmit power are legal, so APs are
set to a country code. Parts of 5 GHz are shared with weather and military **radar**. **802.11h** adds
two features for those channels:
- **DFS** (dynamic frequency selection): the AP listens for radar and moves off the channel if it hears it.
- **TPC** (transmit power control): the AP and clients lower their power to the minimum needed.

A DFS event is a real troubleshooting clue: "Wi-Fi drops for a minute near the airport" can be the AP
leaving a channel because it heard radar.

### Names: SSID, BSSID, ESSID
- **SSID** (service set identifier): the network name people see, like `HomeNet`.
- **BSSID** (basic SSID): the MAC address of one AP radio broadcasting that SSID. Every radio has its own.
- **ESSID** (extended SSID): one SSID shared by many APs, so clients roam between them. A building
  with 20 APs all called `CorpWiFi` is one ESS with 20 BSSIDs.

### Network types
- **Infrastructure:** clients connect through an AP. Almost every network.
- **Ad hoc** (IBSS): devices connect straight to each other with no AP. Rare; a security risk on
  corporate laptops.
- **Mesh:** APs link to each other by radio and relay traffic, so only one needs a cable. Home "mesh
  systems" do this.
- **Point to point:** a wireless bridge linking two sites (two buildings) with directional antennas.

### Antennas
- **Omnidirectional:** radiates in all directions horizontally, like a lamp without a shade. Ceiling APs.
- **Directional** (Yagi, patch, parabolic dish): focuses energy one way, like a torch beam, for long
  point-to-point links or covering a hallway. More **gain** (in dBi) means more focus, not more power.

### Autonomous vs lightweight APs
- **Autonomous** (standalone): each AP holds its own configuration. Fine for one or two APs, painful
  for fifty.
- **Lightweight:** APs are managed by a **wireless LAN controller** (WLC), usually through CAPWAP
  (RFC 5415). The controller handles channel and power planning, security settings and roaming for all
  of them at once. Cloud-managed APs are a modern twist on the same idea.

**Analogy (kitchen):** the band is the size of the kitchen, channels are the burners. In a 2.4 GHz
kitchen there are only three burners far enough apart (1, 6, 11) to cook without bumping elbows.
Channel width is using a giant pan across two burners: faster for one dish, but it blocks a neighbour.

## Example
Plan a small office with three APs in a row on 2.4 and 5 GHz:
1. **2.4 GHz:** AP1 channel 1, AP2 channel 6, AP3 channel 11, all 20 MHz wide. No two neighbours overlap.
2. **5 GHz:** use 40 or 80 MHz channels, with each AP on a different one. Include DFS channels only
   if no radar is nearby, and enable 802.11h.
3. All three broadcast the SSID `Office`: one **ESS**, three **BSSIDs** per band.
4. Turn on **band steering** so laptops prefer 5 GHz.
5. Omnidirectional APs on the ceiling. With three APs, a cloud or controller-managed (lightweight)
   design saves configuring each by hand.

## Practice
1. Which three 2.4 GHz channels don't overlap?
2. What does the BSSID identify?
3. Which 802.11h feature moves an AP off a channel when radar is heard?
4. You need to link two buildings 400 m apart without cable. Which network type and antenna?
5. Fifty APs need consistent settings. Autonomous or lightweight?

*Answers:* 1, 6 and 11 · one AP radio (its MAC address) · DFS · point to point with directional antennas · lightweight, managed by a controller.

## Apply it
On your laptop run `nmcli -f SSID,BSSID,CHAN,FREQ,RATE,SIGNAL,SECURITY dev wifi list`. Find your own
network: note its BSSIDs, band and channel. If your router has both bands under one name, you'll see
two BSSIDs. Then count how many neighbours use 2.4 GHz channels other than 1, 6 and 11. Finally run
`iw dev` and `iw dev <interface> link` to see the channel width you're connected at. (Listing networks
is passive and fine; only connect to or change your own.)

## Bridges
In OT and building automation, wireless sensors share 2.4 GHz with Wi-Fi, so channel planning also
keeps plant telemetry reliable. Security+ builds on BSSIDs: spotting a known SSID with an unknown BSSID
is how rogue APs get caught (Part 2).

## Summary
- 2.4 GHz reaches farthest but has only 1, 6 and 11 clear; 5 GHz has many channels; 6 GHz is wide and clean but short-range.
- Wider channels are faster per client but fewer fit. Regulations set legal channels; 802.11h adds DFS and TPC.
- SSID = name, BSSID = one radio's MAC, ESSID = one name across many APs.
- Infrastructure, ad hoc, mesh, point to point. Omni antennas cover areas; directional ones aim.
- Autonomous APs stand alone; lightweight APs are run by a controller.
