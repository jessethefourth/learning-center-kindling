---
id: lesson.sec_threats_attacks.part2
topic: sec.threats_attacks
part: 2
title: "Threat vectors, social engineering and physical attacks"
est_minutes: 40
objectives: [cert.comptia_security_plus:2.3, cert.comptia_security_plus:2.5]
sources:
  - https://www.comptia.org/en-us/certifications/security/v8/
  - https://attack.mitre.org/techniques/T1218/
  - https://access.redhat.com/security/cve/CVE-2024-3094
---

## Learn
Part 1 was *who* attacks and *which weakness* they use. This part is **how they get in**: the **threat
vector** (the path the attack travels) and the **source** it arrives from. Objective 2.3 lists the vectors
by family, and objective 2.5 adds the social engineering and physical attacks that ride them.

Kitchen analogy: a health inspector doesn't only ask "is the food bad?" but "how did it get contaminated?":
the delivery truck (supply chain), a sick cook (human), an open back door (physical), a dirty cutting board
reused across stations (shared tools). Fix the path and you stop a whole class of problems.

### APT: the patient adversary
An **advanced persistent threat (APT)** is a well-resourced actor (often state-sponsored) that gets in
quietly and *stays* for months, using several vectors over time. Don't think of APT as one vector; think
of it as a campaign that chains the vectors below.

### Message-, image- and attachment-based vectors

| Family | Vectors on the outline | How it's abused |
| --- | --- | --- |
| **Message-based** | Email, SMS (Short Message Service), RCS (Rich Communication Services), instant messaging, collaboration tools (Teams, Slack) | Phishing links and lures; collaboration tools feel "internal", so people trust them more |
| **Image-based** | QR (quick response) codes, embedded content, CAPTCHA (Completely Automated Public Turing test to tell Computers and Humans Apart) | A QR code hides the URL from the user and from email link scanners; fake CAPTCHA pages trick users into running commands "to prove you're human" |
| **Attachment-based** | Embedded macros, RTF (Rich Text Format) documents, PDFs (Portable Document Format) | Macros run code when enabled; RTF and PDF readers have had parsing bugs that run code on open |

### Browser-, network- and remote-access vectors
- **Browser-based:** malicious **extensions** (they can read every page you visit), malicious
  **JavaScript** on a compromised site, attacks on **password managers** (fake autofill prompts, stolen
  vaults), and theft of **cookies** and **session tokens**. A stolen session token skips the password and
  the MFA (multifactor authentication) prompt, because the login already happened.
- **Network-based:** **infrastructure devices** (routers, firewalls, VPN concentrators: often unpatched
  and unmonitored), **virtualized devices** (a hypervisor or virtual appliance hosting many systems), and
  **session keys** (steal or weaken the key and you can read or hijack the encrypted session).
- **Remote access:** **remote desktop** (RDP), **VNC** (Virtual Network Computing) and **VPNs** (virtual
  private networks). Exposed RDP with weak passwords and unpatched VPN appliances are classic ransomware
  entry points.

### Endpoint-, supply-chain- and media-based vectors
- **Endpoint-based:** mobile devices, workstations, servers, tablets, **trusted devices** (an already
  enrolled laptop the network lets in without question) and the system's own tools.
  **Built-in tools** and **living-off-the-land (LOTL) tools** mean the attacker uses what's already
  installed (PowerShell, WMI, `certutil`, `bash`, `curl`) instead of bringing malware. Nothing new touches
  the disk for antivirus to catch, and the activity looks like admin work. MITRE ATT&CK tracks one form as
  T1218, System Binary Proxy Execution: running malicious content through trusted, signed system binaries.
- **Supply chain-based:** **third-party providers**, **MSPs** (managed service providers, who hold admin
  access to many customers at once), **logistics providers** (hardware tampered with in transit) and
  **SaaS** (software as a service) providers. You inherit their security. The 2024 backdoor planted in the
  `xz` compression library (CVE-2024-3094) is the textbook software example: malicious code hidden in the
  release tarballs of versions 5.6.0 and 5.6.1 of a trusted upstream project, aimed at software (such as
  `sshd` on some distributions) that loads its library. It was caught before it reached most stable releases.
- **External media-based:** a **malicious USB** device. It may carry malware, or pretend to be a keyboard
  and type commands faster than a person can.

### Human-, IoT-, OT-, physical- and signal-based vectors
- **Human-based:** **impersonation** (posing as IT, a vendor or an executive), **contractors** and
  **visitors** (legitimate physical access with less vetting), **biometric** (fooling or coercing a
  fingerprint or face check) and **watering hole** attacks (compromise a website your target group visits,
  such as a regional banking association's site, and wait for them).
- **IoT-based (Internet of Things):** cameras, sensors and printers. Rarely patched, often default
  passwords, and printers store copies of what they print.
- **OT-based (operational technology):** controllers that run physical processes. Old protocols without
  authentication, and patching may mean stopping a plant.
- **Physical-based:** **lock and key** (picked locks, copied keys), **access vestibules** (a mantrap: two
  doors where the second opens only after the first closes, to stop tailgating) and **access passes**
  (cloned or borrowed badges).
- **Signal-based:** **Bluetooth**, **RF** (radio frequency: Wi-Fi, garage remotes, badge readers) and
  **NFC** (near-field communication: tap-to-pay, badges). Attacks include eavesdropping, relaying a badge
  signal from a distance, and jamming.

### Social engineering attacks (objective 2.5)

| Attack | What it is | Indicator |
| --- | --- | --- |
| **Phishing** | Mass deceptive email | Generic greeting, urgency, look-alike domain |
| **Spear phishing** | Phishing aimed at a specific person or group, researched | Uses your real name, project, manager |
| **Whaling** | Spear phishing aimed at an executive | "CFO, please approve this wire" |
| **Smishing** | Phishing over SMS/text | "Your package is held, pay $1.99" |
| **Vishing** | Voice phishing by phone | Caller ID spoofed as the bank's fraud line |
| **Quishing** | QR-code phishing | A QR code in an email or stuck over a parking meter's real one |
| **Impersonation** | Pretending to be someone trusted | "IT here, I need your MFA code" |
| **Deepfake** | AI-generated voice or video of a real person | The CEO on a video call asks for an urgent transfer |

The defense against all of them is the same habit a bank teller learns: **verify through a second,
known channel** (call back on the number in the directory, not the one in the message).

### Physical attacks (objective 2.5)
- **Tailgating:** following an authorized person through a secured door (piggybacking when the person
  knowingly lets you in). Stopped by access vestibules and a "badge every time" culture.
- **Shoulder surfing:** watching someone type a PIN or password. Privacy screens, awareness.
- **Skimming:** a hidden reader on an ATM or card terminal copies the magnetic stripe; often paired with a
  camera or keypad overlay for the PIN. Chip (EMV) and tap payments reduce it.
- **Forced entry:** breaking a door, window or lock. Indicators: damage, alarms, camera footage.

## Example
A regional bank's incident report, mapped to vectors:
1. An employee scans a QR code in an email titled "Updated parking policy" on their phone: **image-based
   vector, quishing**. The phone isn't covered by the email gateway's link scanner.
2. The page is a copy of the company login and relays the MFA prompt in real time, capturing the **session
   cookie**: **browser-based vector** (session token theft).
3. With the cookie, the attacker opens the company's chat tool and messages the help desk as that employee:
   **message-based vector (collaboration tool)** plus **impersonation**.
4. Later, the attacker runs PowerShell and `certutil` on a workstation to download tools: **living off the
   land**.
5. Separately, a "contractor" with a clipboard follows staff through the side door: **human-based vector
   (contractor)** and **tailgating**.

Controls by stage: QR awareness training and mobile threat defense (1), phishing-resistant MFA such as
FIDO2 security keys that won't work on a look-alike domain (2), out-of-band verification at the help desk
(3), application control and PowerShell logging (4), an access vestibule and badge-every-time rule (5).

## Practice
1. An attacker compromises an industry forum that bank IT staff read, and serves malware from it. Which vector?
2. Which vector does an attacker use who signs in to an MSP's remote-management tool and pushes ransomware
   to its 40 clients?
3. A caller claiming to be from your bank's fraud team asks you to read back the code just texted to you.
   Name the attack.
4. Why does living-off-the-land activity often evade antivirus?
5. Which physical control is designed specifically to stop tailgating?
6. A video call with the "CFO" asks finance to wire funds urgently; the voice and face look right. Which
   attack, and what's the best defense?

*Answers:* watering hole (human-based vector) · supply chain-based (managed service provider) · vishing (with an MFA-bypass goal) · it uses trusted built-in tools, so no new malicious file lands for signature-based scanning, and the activity resembles normal admin work · an access vestibule (mantrap) · a deepfake; verify through a separate known channel and require dual approval for wires

## Apply it
Map your own attack surface by vector, at home:
1. Run `ss -tlnp` on your NixOS machine and list every listening service. Each one is a network-based or
   remote-access vector. Is anything listening on more than 127.0.0.1 that shouldn't be?
2. Open your browser's extension list. For each extension, note what it can read ("all sites"?). Remove
   any you don't use: each is a browser-based vector.
3. Walk your home network: list IoT devices (cameras, printers, TV) and when each last got a firmware update.
4. For one week, keep a note of every message (email, SMS, chat) that asked you to click, scan or call.
   Classify each as phishing, smishing, vishing, quishing or legitimate, and what gave it away.

## Bridges
Most payment fraud starts as social engineering (bridge.fraud_and_phishing): vishing and deepfakes are how
"authorized push payment" scams talk customers into sending money themselves (fin.fraud_risk). OT-based and
IoT-based vectors are the daily concern of OT security (sec.ot_ics), and supply chain risk becomes a formal
process in governance and third-party risk (sec.governance_risk).

## Summary
- A threat vector is the path in; APTs chain many vectors over a long, quiet campaign.
- Vectors: message, image (QR, CAPTCHA), attachment (macros, RTF, PDF), browser (extensions, cookies, session tokens), network, remote access, endpoint (LOTL), supply chain (MSPs, SaaS), USB, human, IoT, OT, physical and signal.
- Social engineering: phishing, spear phishing, whaling, smishing, vishing, quishing, impersonation, deepfakes; verify via a known second channel.
- Physical attacks: tailgating, shoulder surfing, skimming, forced entry; access vestibules and badge discipline counter them.
