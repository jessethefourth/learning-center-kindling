---
id: lesson.sec_crypto_basics.part1
topic: sec.crypto_basics
part: 1
title: "Encryption: algorithms, keys, key exchange and where to encrypt"
est_minutes: 40
objectives: [cert.comptia_security_plus:1.3]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
  - https://www.rfc-editor.org/rfc/rfc8446
  - https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
  - https://cryptography.io/en/latest/fernet/
---

## Learn
Objective 1.3 asks you to *choose the right cryptographic solution*. Exam questions describe a need (protect a
stolen laptop, let two strangers agree on a key, prove a file wasn't changed) and offer four tools that all
sound plausible. This part covers encryption. Part 2 covers hashing, signatures and PKI (public key
infrastructure).

### Symmetric vs asymmetric
| | **Symmetric** | **Asymmetric** (public key) |
| --- | --- | --- |
| Keys | One shared secret key encrypts and decrypts | A key pair: a **public key** anyone may have, a **private key** only the owner holds |
| Speed | Fast: good for bulk data | Slow: used for small things (keys, signatures) |
| Problem | How do you share the key safely? | Proving that a public key really belongs to someone (solved by PKI) |
| Algorithms | **AES** (Advanced Encryption Standard; 128/192/256-bit keys), **ChaCha20** (fast on phones without AES hardware) | **RSA**, **ECC** (elliptic-curve cryptography: ECDSA for signatures, ECDH for key agreement), **Diffie-Hellman** |
| Legacy, avoid | DES, 3DES, RC4 | Short RSA keys (1024-bit and below) |

Banking analogy: symmetric is the vault combination. It's fast to use, but you have to whisper it to every
teller. Asymmetric is a night-deposit slot. Anyone can drop money in (encrypt with the public key), but only
the branch with the key (the private key) can open the box.

Real systems are **hybrid**: asymmetric crypto agrees on or protects a random **session key**, and symmetric
crypto (AES or ChaCha20) encrypts the actual data. TLS, SSH, PGP and S/MIME all work this way.

**Block vs stream:** AES is a block cipher (it works on 128-bit blocks) and needs a **mode**. **GCM**
(Galois/Counter Mode) gives encryption plus integrity in one step; this is called AEAD (authenticated
encryption with associated data). ECB mode encrypts identical blocks identically and leaks patterns, so never
use it. ChaCha20 is a stream cipher, usually paired with Poly1305 for integrity.

### Key length
A longer key means more possible keys to brute-force. You can't compare key lengths *across* algorithm
families, though. NIST SP 800-57 Part 1 Rev 5 rates them by **security strength**:

| Security strength | Symmetric | RSA / DH | ECC |
| --- | --- | --- | --- |
| 112 bits | 3DES (legacy) | 2048-bit | 224-bit |
| 128 bits | AES-128 | 3072-bit | 256-bit |
| 256 bits | AES-256 | 15360-bit | 512-bit and up |

That's why a 256-bit ECC key matches a 3072-bit RSA key, and why phones and IoT devices like ECC: smaller
keys, less CPU and battery for the same strength.

**Quantum note:** a large quantum computer would break RSA, DH and ECC, and would weaken symmetric keys less
(the usual advice is to prefer AES-256). In August 2024 NIST published the first post-quantum standards:
FIPS 203 (ML-KEM, key encapsulation), FIPS 204 (ML-DSA, signatures) and FIPS 205 (SLH-DSA, a backup signature
scheme).

### Key exchange
How do two parties who have never met agree on a symmetric key over a network that someone is watching?
- **Diffie-Hellman (DH)** and its elliptic-curve version **ECDH**: each side combines its own secret with
  the other's public value, and both arrive at the same shared secret. An eavesdropper who sees only the public
  values can't compute it. DH alone doesn't prove *who* you're talking to, so it's paired with certificates
  and signatures to stop an on-path attacker.
- **Ephemeral** DH (DHE/ECDHE) uses a fresh key pair for every session. That gives **perfect forward
  secrecy (PFS)**: if the server's long-term private key is stolen later, recorded past sessions still can't
  be decrypted.
- **RSA key transport** (the client encrypts the session key with the server's RSA public key) has no forward
  secrecy. **TLS 1.3 (RFC 8446) removed it**: every TLS 1.3 handshake uses ephemeral (EC)DHE, and only AEAD
  ciphers are allowed.

### Encryption levels: where you encrypt decides what you protect
| Level | What's encrypted | Protects against | Doesn't protect against |
| --- | --- | --- | --- |
| **Full disk** (FDE: LUKS, BitLocker, FileVault) | The whole drive, including the OS and swap | A stolen or lost powered-off device, a disposed drive | Anything once the machine is booted and unlocked: malware, a logged-in thief |
| **Partition** | One partition (e.g. only `/home`) | Theft of that partition's data | Data on other partitions |
| **Volume** | A logical volume, which may span disks (LVM on LUKS, a BitLocker data volume, an encrypted cloud volume) | Theft of the storage underneath | Access through the mounted volume |
| **File** | Individual files (GPG, `age`, EFS) | A file copied, emailed or synced elsewhere | Metadata such as file name and size; the open file in memory |
| **Database** | The whole database (TDE: transparent data encryption) | Stolen database files and backups | Anyone who can run queries: the DB decrypts for them |
| **Record** | Single rows or columns (a card number, an SSN) | DBAs and app users without the column key | More key management, harder searching |

Exam rule of thumb: the **finer** the level, the more it protects against insiders and the more key management
it needs. FDE is for lost laptops; record-level encryption is for "the DBA must not see card numbers".

### Transport/communication encryption and protocols
Data in transit is protected by protocols, not by disk tools: **TLS** (HTTPS, SMTPS/IMAPS, LDAPS),
**IPsec** (site-to-site and remote-access VPNs; ESP encrypts, AH only authenticates), **SSH** (admin access and
SFTP), **WPA3** (Wi-Fi), and **S/MIME** or PGP for email bodies. Choose the protocol that matches the channel.
Disable obsolete versions (SSL, TLS 1.0 and 1.1) and weak suites.

### Tools that protect keys
Encryption is only as strong as the place the key lives.
- **TPM (Trusted Platform Module):** a chip on the motherboard. It stores keys, measures the boot process and
  releases a disk key only if the boot chain hasn't changed (BitLocker uses this). One per device.
- **HSM (hardware security module):** a hardened, tamper-resistant appliance or card that generates and uses
  keys without ever exporting them. Banks use them for PIN processing and CAs (certificate authorities) for
  signing keys. Enterprise-scale and certified.
- **KMS (key management system/service):** centrally creates, rotates, stores and audits keys. Cloud KMS
  services are usually backed by HSMs.
- **Secure enclave:** an isolated processor area (Apple Secure Enclave, Intel SGX-style enclaves) that keeps
  keys and biometrics away from even the main OS.

### Obfuscation
Obfuscation hides data rather than mathematically protecting it with a key:
- **Steganography** hides a message inside another file (an image, audio, even network timing). Attackers use
  it to sneak data out or hide malware commands.
- **Tokenization** replaces sensitive data with a random token; the real value sits in a separate, guarded
  token vault. Card payments (Apple Pay, stored cards) use it, and it can take systems out of PCI DSS scope
  because they never hold the real card number.
- **Data masking** shows only part of the data: `****-****-****-4821`. Good for support screens and test data.

## Example: Kindling's encrypted backup
Kindling's `make backup-encrypted` (see `backend/app/services/backup.py`) is a real hybrid of these ideas:
1. You type a passphrase. Humans pick weak secrets, so the code stretches it into a 256-bit key with
   **scrypt**, a deliberately slow, memory-hungry function, plus a random 16-byte **salt** (part 2 explains
   both).
2. The backup is sealed with **Fernet**, which per its specification is **AES-128 in CBC mode** for
   confidentiality plus an **HMAC-SHA256** tag for integrity (an HMAC is a hash mixed with a secret key). It's
   symmetric: the same passphrase encrypts and decrypts.
3. Level: this is **file-level** encryption. It protects the backup when it's copied to a USB stick or a
   cloud drive, even though your laptop already has LUKS full-disk encryption (which stops protecting the file
   once it leaves the disk).
4. Change one bit of the file and the HMAC check fails, so the import refuses it: integrity, not just secrecy.

## Practice
1. A sales team's laptops are often lost in taxis. Which encryption level fits best?
2. A database administrator must manage the payroll DB but must not see employees' bank account numbers.
   Which level?
3. Which offers more security strength: RSA 2048 or ECC 256?
4. An auditor wants recorded TLS traffic to stay safe even if the server's private key leaks next year. What
   property is needed, and what provides it?
5. An online shop never wants to store real card numbers but must charge returning customers. Which technique?
6. A CA needs its root signing key generated and used in tamper-resistant hardware that never exports it.
   TPM or HSM?

*Answers:* 1. full-disk encryption (FDE) · 2. record (column) level · 3. ECC 256 (128-bit strength vs 112-bit
for RSA 2048) · 4. perfect forward secrecy, from ephemeral Diffie-Hellman (ECDHE), which TLS 1.3 requires ·
5. tokenization · 6. HSM

## Apply it
On your NixOS laptop (about 25 minutes, all local):
1. **FDE:** `lsblk -f` and `sudo cryptsetup luksDump /dev/<your-luks-partition> | head -20`. Note the cipher
   (often `aes-xts-plain64`) and key size.
2. **TPM:** `ls /dev/tpm*` and `systemd-cryptenroll --tpm2-device=list`. Do you have a TPM? (Just look. Don't
   enroll anything.)
3. **File level:** `echo "secret" > note.txt && gpg --symmetric --cipher-algo AES256 note.txt`, then
   `gpg --decrypt note.txt.gpg`. You can use `nix shell nixpkgs#gnupg` if gpg isn't installed.
4. **Transport and key exchange:** run `nix shell nixpkgs#openssl` if `openssl` isn't installed, then
   `openssl s_client -connect example.com:443 -tls1_3 </dev/null 2>/dev/null | grep -E "Protocol|Cipher|group|Temp Key"`.
   The group (or temp key) line names the ephemeral key exchange. Plain `X25519` is ECDHE: forward secrecy
   in action. A recent OpenSSL may show `X25519MLKEM768` instead: a hybrid that runs ECDHE and the
   post-quantum ML-KEM together, so the session stays safe as long as either one holds.
5. **Kindling:** run `make backup-encrypted`, open the JSON file and find the `kdf`, `salt` and `token` fields
   the example above describes.

## Bridges
The same hybrid design protects card payments: tokenization and HSMs are daily tools in FinTech security, and
the blockchain topics (bridge.crypto_math, fin.crypto_stablecoins) rely on ECC key pairs. Transport protocols
(TLS, IPsec, SSH) connect straight to net.* topics and sec.network_defense.

## Summary
- Symmetric (AES, ChaCha20) is fast for bulk data; asymmetric (RSA, ECC, DH) solves key sharing and signatures. Real systems are hybrid.
- Compare key lengths by security strength: RSA 3072 ≈ ECC 256 ≈ AES-128 (NIST SP 800-57).
- Ephemeral (EC)DHE gives perfect forward secrecy; TLS 1.3 requires it and removed RSA key transport.
- Encryption level matches the threat: FDE for lost devices, file for data that travels, database/record for insiders.
- Keys live in TPMs, HSMs, KMSs and secure enclaves; tokenization, masking and steganography hide data without a key.
