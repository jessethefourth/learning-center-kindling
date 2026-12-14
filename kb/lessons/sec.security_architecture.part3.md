---
id: lesson.sec_security_architecture.part3
topic: sec.security_architecture
part: 3
title: "Protecting data: types, states, classifications and protection methods"
est_minutes: 35
objectives: [cert.comptia_security_plus:3.3]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - https://csrc.nist.gov/pubs/sp/800/88/r2/final
---

## Learn
Every architecture decision in parts 1 and 2 exists to protect data. Objective 3.3 asks you to name
the kind of data, where it is (its state), how sensitive it is, who is responsible for it, and which
method protects it best in a given situation.

**Analogy (banking):** a bank treats cash differently in the vault (at rest), in the armoured truck
(in transit) and in the teller's drawer while counting it (in use). Each state needs its own control,
and the teller's drawer, where the money is out in the open, is the hardest to protect.

### Data types
- **Regulated:** governed by law or industry rules: personal data (GDPR), health records (HIPAA in the
  US), cardholder data (PCI DSS).
- **Trade secrets:** valuable because they are secret (a recipe, an algorithm). Protection relies on
  keeping them secret, so a leak can destroy the value permanently.
- **Intellectual property (IP):** patents, copyrights, trademarks: legally protected creations.
- **Legal information:** contracts, litigation records, material under legal hold.
- **Financial information:** account numbers, transactions, earnings before they are published.
- **Human-readable vs non-human-readable:** a document vs a binary file, barcode or database blob.
  Data loss prevention (DLP) tools inspect human-readable formats easily; non-human-readable data
  needs decoding first, so it can slip past naive filters.

### Data classifications
Organizations label data so handling rules follow the label. Common labels on the exam:
**public** (no harm if released), **private** (internal or personal, limited harm), **sensitive**
(harm if released, such as PII, personally identifiable information), **confidential** (serious harm;
need-to-know), **restricted** (the most tightly controlled, often regulated or contract-bound), and
**critical** (needed for operations; the concern is availability as much as secrecy). Labels differ by
organization; government schemes use top secret, secret, confidential, unclassified.

### Data states
| State | Example | Main protections |
| --- | --- | --- |
| **At rest** | Database file, backup tape, laptop disk | Full-disk or database encryption, permissions, physical security |
| **In transit** (in motion) | HTTPS request, file transfer, replication link | TLS, IPsec, SSH; VPN tunnels |
| **In use** | Data in RAM or CPU while being processed | Access controls, memory protection, secure enclaves / trusted execution environments |

Data in use is the hardest: it must be decrypted to be processed, which is why memory-scraping
malware targets point-of-sale terminals.

### Location: sovereignty and geolocation
- **Data sovereignty:** data is subject to the laws of the country where it is stored. EU personal
  data moved to another country must meet GDPR's transfer rules, which is why cloud customers choose
  storage regions deliberately.
- **Geolocation:** using a user's or device's location as an access factor or a restriction.

### Methods used to secure data
- **Geographic restrictions:** block or allow access by location (geofencing, region-locked storage).
- **Encryption:** reversible with the key; protects confidentiality in every state that the key
  is not exposed in.
- **Hashing:** one-way; proves integrity and stores passwords (with salts), but you can't get the data back.
- **Masking:** hides part of the value for display (`***-**-6789`); the real data still exists behind it.
- **Tokenization:** replaces the value with a random token; the real value sits in a secured token
  vault. A stolen token is useless elsewhere, which shrinks PCI DSS scope for card numbers.
- **Obfuscation:** making data or code hard to understand (an umbrella term; masking and tokenization
  are forms of it).
- **Segmentation:** keep sensitive data on separate systems or networks.
- **Permission restrictions:** least privilege on files, databases and storage buckets.

Encryption vs tokenization: an encrypted card number can be decrypted by anyone with the key; a token
has no mathematical link to the card number at all.

### Data protection roles
- **Data owner:** a senior business person accountable for the data; sets its classification.
- **Data controller:** decides *why and how* personal data is processed (GDPR Article 4 definitions).
- **Data processor:** processes personal data *on behalf of* the controller (for example a payroll
  provider or a cloud host).
- **Data custodian:** IT staff who implement the controls day to day (backups, permissions).
- **Data steward:** keeps the data accurate and well defined (quality, metadata, labels).
- **Data subject:** the person the data is about.

### Data handling and the data management life cycle
Data moves through a life cycle: **create/collect → store → use → share → archive → destroy**. Handling
rules apply at each step: collect only what is needed (data minimization), label it, encrypt it, share
it only with approved parties, and keep it only as long as the retention policy says. At the end it is
sanitized. NIST SP 800-88 Rev. 2 (2025) describes three sanitization methods: **clear**, **purge** and
**destroy**, matched to how sensitive the data is; cryptographic erase (destroying the encryption key)
is a common purge method for encrypted drives. A **legal hold** suspends deletion when records may be
needed for litigation.

### Data compliance
Regulations set the floor: GDPR gives data subjects rights such as erasure (Article 17) and requires
notifying the supervisory authority of a personal data breach, where feasible within 72 hours of
becoming aware of it (Article 33). HIPAA and PCI DSS set similar duties for health and card data.
Non-compliance means fines, contract loss and reputational damage, so compliance requirements often
decide which protection method and storage location you must use.

## Example: a payment app's customer table
A FinTech startup stores customer name, email, card number, date of birth and support notes.
1. **Classify:** card number = restricted (PCI DSS); date of birth and email = sensitive PII; support
   notes = confidential.
2. **Card number:** tokenize at checkout; only the payment processor's vault holds real numbers.
   The app keeps the token and the last four digits for display (masking).
3. **At rest:** database encryption with keys in a key management service; backups encrypted too.
4. **In transit:** TLS 1.2 or later everywhere, including between internal services.
5. **Roles:** the startup is the controller for EU customers; its cloud host is a processor under a
   data processing agreement. Storage region set to the EU for sovereignty.
6. **Life cycle:** delete closed accounts after the retention period; cryptographic erase on retired disks.

## Practice
1. A help-desk screen shows only the last four digits of an SSN. Which method is this?
2. Why does tokenization reduce PCI DSS scope more than encryption does?
3. Which data state is hardest to protect, and why?
4. A US company stores EU citizens' data in a US cloud region. Which concept raises legal questions?
5. A payroll company processes salaries for a retailer. Which one is the controller and which the processor?
6. Which role sets the classification of a dataset: the owner or the custodian?

*Answers:* masking · a token has no mathematical relationship to the card number, so systems holding only tokens can fall out of scope, while encrypted data can still be decrypted with the key · data in use, because it must be decrypted in memory to be processed · data sovereignty · the retailer is the controller; the payroll company is the processor · the data owner (the custodian implements the controls).

## Apply it
Classify Kindling's data. Make a small table with these rows: `kb/` lesson files, `kb/placement_results.yaml`,
the progress database `data/kindling.sqlite`, and backups in `data/backups/`. For each, write its
classification (public, private, sensitive...), its state(s), and its protection. Check the at-rest
control yourself: `stat -c '%a %n' data/kindling.sqlite data/backups/*` should show `600` (owner-only).
Note which backups are encrypted (`make backup-encrypted` files end in `-encrypted.json`) and decide
which data you'd be comfortable syncing to a cloud drive unencrypted (hint: the lessons, not your progress).

## Bridges
*Cryptography basics* explains the hashing and encryption used here. FinTech security and
*Financial compliance* rely on tokenization and data roles every day (bridge: payment security), and
*Governance, risk and compliance* picks up retention policies and the legal side.

## Summary
- Data types: regulated, trade secret, IP, legal, financial; human-readable vs non-human-readable.
- Classify (public → restricted, plus critical) so handling rules follow the label.
- Protect every state: at rest (encryption, permissions), in transit (TLS/IPsec), in use (hardest; enclaves, access control).
- Masking hides for display, tokenization substitutes with a vault, hashing is one-way, encryption is reversible with a key.
- Roles: owner (accountable), controller (decides why/how), processor (acts for controller), custodian (implements), steward (quality).
