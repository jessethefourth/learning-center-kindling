---
id: lesson.net_wireless.part2
topic: net.wireless
part: 2
title: "Securing Wi-Fi: WPA2, WPA3, guests and fake access points"
est_minutes: 40
objectives: [cert.comptia_network_plus:2.3, cert.comptia_network_plus:4.2]
sources:
  - https://www.wi-fi.org/discover-wi-fi/security
  - https://documentation.meraki.com/MR/Encryption_and_Authentication/WPA3_Encryption_and_Configuration_Guide
  - https://www.cisco.com/c/en/us/products/collateral/wireless/catalyst-9100ax-access-points/wpa3-dep-guide-og.html
  - https://www.rfc-editor.org/rfc/rfc8110
  - https://www.rfc-editor.org/rfc/rfc8952
---

## Learn
Radio goes through walls, so anyone nearby can receive your Wi-Fi frames. Wireless security is about
two questions: **who is allowed on** (authentication) and **can eavesdroppers read it** (encryption).

### Encryption: WPA2 vs WPA3
| | **WPA2** | **WPA3** |
| --- | --- | --- |
| Based on | IEEE 802.11i | Wi-Fi Alliance program (2018) |
| Encryption | AES-CCMP | AES (CCMP; GCMP-256 in the 192-bit mode) |
| Password handshake | 4-way handshake with a PSK | **SAE** (simultaneous authentication of equals) |
| Weak spot | A captured handshake can be guessed offline, as fast as the attacker's hardware allows | Each guess needs a live exchange with the AP, so offline guessing doesn't work |
| Forward secrecy | No: learn the password later and old captures can be decrypted | Yes: old traffic stays safe |
| Protected management frames | Optional | Required, which blocks spoofed "disconnect" (deauthentication) frames |

WEP and the original WPA (TKIP) are broken and should never be used. WPA3 is required on 6 GHz.
*Transition mode* lets WPA2 and WPA3 clients share one SSID while old devices are replaced, at the
cost of WPA2's weaknesses remaining for those clients.

### Authentication: PSK vs Enterprise
- **PSK** (pre-shared key; "Personal" mode): everyone types the same password. Simple, ideal for a
  home. But one leaked password means changing it on every device, and you can't tell users apart.
- **Enterprise** (802.1X): each user signs in with their own credentials or a certificate. The AP
  (the *authenticator*) passes the login to a **RADIUS** server, which checks it against the directory
  using **EAP** (extensible authentication protocol). One person leaving means disabling one account,
  and logs show who connected. Clients must be set to **validate the RADIUS server's certificate**, or
  they'll hand their credentials to a fake AP.

### Guest networks and captive portals
A **guest network** gives visitors internet access while keeping them away from internal systems:
- its own SSID mapped to its own VLAN, with firewall rules allowing internet only;
- **client isolation**, so guests can't reach each other's devices;
- often bandwidth limits.

A **captive portal** is the web page that appears before a guest gets online (hotel or café Wi-Fi):
accept the terms, enter a code or sign in. The network blocks everything until the portal says yes
(RFC 8952 describes the architecture). A portal is *access control*, not encryption: an open network
with a portal still sends traffic unencrypted over the air unless it uses **Enhanced Open** (OWE,
RFC 8110), which encrypts each client's link without a password.

### Wireless attacks (objective 4.2)
- **Rogue AP:** an access point plugged into your network without permission, often by a well-meaning
  employee wanting better signal. It's a hole around the firewall and the 802.1X controls. Defenses:
  wireless intrusion prevention (controllers scan for unknown BSSIDs), switch port security or 802.1X
  on wired ports, and walking the building.
- **Evil twin:** an attacker's AP broadcasting *your* SSID (often stronger, or after flooding
  deauthentication frames to knock users off), so clients connect to it. The attacker is then an
  on-path attacker: they can capture credentials from a fake captive portal or watch unencrypted
  traffic. Defenses: WPA3 with protected management frames, 802.1X with strict server certificate
  checking, wireless IPS, and users treating unexpected login prompts with suspicion.

Rogue AP = **unauthorized hardware on your network**. Evil twin = **a fake copy of your network**
built to lure your users.

**Analogy (banking):** PSK is a single shared vault key that every teller copies; Enterprise is each
teller's own badge, logged and revocable. An evil twin is a fake branch with your bank's sign above the
door, and the captive portal is the friendly greeter asking for your card PIN.

## Example
A café owner asks for staff Wi-Fi, a card terminal and guest Wi-Fi.
1. **Staff SSID:** WPA3-Personal (or WPA2/WPA3 transition if old tablets remain), a strong passphrase,
   on the staff VLAN.
2. **Card terminal:** ideally wired. If wireless, its own SSID and VLAN, allowed only to the payment
   processor, as PCI DSS expects cardholder systems to be segmented from the rest.
3. **Guest SSID:** separate VLAN, internet only, client isolation, a **captive portal** with terms of use,
   and Enhanced Open if the APs support it.
4. Turn on the AP's rogue AP / evil twin detection and check it monthly for unknown BSSIDs advertising
   the café's SSIDs.

## Practice
1. Which WPA3 feature stops attackers guessing the password offline from a captured handshake?
2. Twenty staff share one Wi-Fi password, and one is fired. Which authentication mode would avoid
   changing it on every device?
3. Does a captive portal encrypt guest traffic?
4. An employee plugs a cheap AP into a desk port. Rogue AP or evil twin?
5. Your laptop sees your company SSID with a BSSID that isn't one of your APs. What might it be?

*Answers:* SAE · Enterprise (802.1X with RADIUS) · no, it only controls access; Enhanced Open (OWE) or WPA encrypts · rogue AP · an evil twin.

## Apply it
Log in to your home router's wireless settings. Check: security mode (pick WPA3-Personal, or WPA2/WPA3
transition if an old device needs it; never WEP, WPA or "open"), whether WPS is off (it's an old,
weak PIN pairing method), and whether a guest network exists that is isolated from your LAN. Then run
`nmcli -f SSID,BSSID,SECURITY dev wifi list` and confirm your SSID shows only *your* router's BSSIDs.
Write those BSSIDs down: they're your baseline for spotting an evil twin later.

## Bridges
FinTech security: PCI DSS requires wireless networks near card data to be inventoried and scanned for
rogue APs. Security+ and CySA+ build directly on this: evil twins are a classic on-path attack, and
802.1X with RADIUS is the same pattern used for wired network access control.

## Summary
- WPA2 uses a PSK 4-way handshake that can be cracked offline; WPA3 uses SAE, forward secrecy and required management frame protection.
- PSK = one shared password; Enterprise = per-user 802.1X login via RADIUS, revocable and logged.
- Guest networks: own VLAN, internet only, client isolation. Captive portals control access but don't encrypt.
- Rogue AP = unauthorized AP on your network; evil twin = fake copy of your SSID to lure users.
