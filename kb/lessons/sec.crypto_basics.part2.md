---
id: lesson.sec_crypto_basics.part2
topic: sec.crypto_basics
part: 2
title: "Hashing, salting, digital signatures and PKI certificates"
est_minutes: 40
objectives: [cert.comptia_security_plus:1.3]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions
  - https://www.rfc-editor.org/rfc/rfc6151
  - https://www.rfc-editor.org/rfc/rfc5280
  - https://www.rfc-editor.org/rfc/rfc6960
  - https://letsencrypt.org/2025/08/06/ocsp-service-has-reached-end-of-life.html
  - https://groups.google.com/a/groups.cabforum.org/g/servercert-wg/c/bvWh5RN6tYI
---

## Learn
Part 1 kept data secret. This part proves things: that data hasn't changed (hashing), that a password check
can't be reversed (salting), who signed something (digital signatures) and whose public key is whose (PKI).

### Hashing algorithms
A **hash** function turns any input into a fixed-size **digest**. It's one-way (you can't get the input back),
deterministic (same input, same digest) and shows an **avalanche effect** (change one bit and about half the
output bits flip). A good hash is **collision-resistant**: finding two inputs with the same digest is
infeasible.

| Algorithm | Digest | Status |
| --- | --- | --- |
| **MD5** | 128-bit | Broken for collisions (RFC 6151). OK only as a non-security checksum. |
| **SHA-1** | 160-bit | Practical collisions exist. NIST says to stop using it where collision resistance matters (signatures, time stamps) and plans to phase it out entirely by the end of 2030. |
| **SHA-2** (SHA-256, SHA-384, SHA-512) | 256–512-bit | Current standard for signatures, certificates and file integrity |
| **SHA-3** | 224–512-bit | Newer design, a different internal construction; an alternative if SHA-2 is ever weakened |

Hashing alone gives **integrity** but not authenticity: an attacker who swaps a download can swap the
published hash too. Two fixes: publish the hash over a trusted channel, or use an **HMAC** (hash-based message
authentication code), which mixes a shared secret key into the hash, or a digital signature.

Encryption vs hashing is a favorite trap: encryption is two-way (with the key you get the data back); hashing
is one-way. Passwords should be **hashed**, never encrypted.

### Salting and key stretching
If two users pick `Summer2026!`, they get the same plain hash, and an attacker can precompute hashes of
common passwords (a **rainbow table**). A **salt** is a random value, unique per password, stored next to the
hash and mixed in before hashing. Now identical passwords have different hashes, and precomputed tables are
useless. The salt is not secret. It only has to be unique and random.

Salting doesn't slow a GPU guessing one password. **Key stretching** does: algorithms such as **PBKDF2**,
**bcrypt**, **scrypt** and **Argon2** run the hash thousands of times or use lots of memory on purpose, so each
guess is expensive. Kindling's encrypted backup does exactly this: scrypt plus a random 16-byte salt per
backup (see `backend/app/services/backup.py`).

Kitchen analogy: salting a password is like each cook seasoning the same stock differently. Two pots that
started identical no longer taste the same, so a taster's cheat sheet ("this taste = chicken stock") stops
working.

### Digital signatures
To sign: hash the message, then encrypt the hash with the signer's **private key**. To verify: decrypt with
the signer's **public key** and compare with your own hash of the message.

| Signature gives you | Because |
| --- | --- |
| **Integrity** | Any change breaks the hash match |
| **Authentication** of the sender | Only the matching private key could have made it |
| **Non-repudiation** | The signer can't credibly deny it (if only they hold the key) |
| Not **confidentiality** | Anyone with the public key can verify, and the message itself isn't encrypted |

Key-use rule worth memorizing: **encrypt with the recipient's public key; sign with your own private key.**
Common signature algorithms are RSA, ECDSA and EdDSA (Ed25519). Code signing, signed email (S/MIME),
signed software updates and DNSSEC all use them.

### PKI: who vouches for a public key?
A public key is just a number. **PKI** (public key infrastructure) binds it to an identity with an
**X.509 certificate** (RFC 5280): subject name, public key, validity dates, issuer and the issuer's signature.

- **Public key / private key:** the pair from part 1. The certificate publishes the public key; the private
  key never leaves its owner (ideally an HSM or TPM).
- **Certificate authority (CA):** signs certificates after checking the requester. **Third-party** (public)
  CAs such as Let's Encrypt or DigiCert are trusted by browsers and operating systems. An **internal CA** (for
  example Active Directory Certificate Services) is trusted only by devices you configure.
- **Root of trust:** the chain has to start somewhere. Your OS and browser ship a **root store** of trusted
  root CA certificates. Roots are kept offline and sign **intermediate CAs**, which sign server certificates.
  A browser verifies leaf → intermediate → root. Hardware roots of trust (a TPM) apply the same idea to
  booting.
- **Self-signed:** issuer = subject, signed by its own key. The encryption works, but nothing vouches for the
  identity, so browsers warn. Fine for a lab; also, every root CA certificate is self-signed.
- **CSR (certificate signing request) generation:** you generate a key pair, then a CSR that contains your
  public key and requested names, signed with your private key to prove you hold it. You send the CSR (never
  the private key) to the CA, which returns the certificate.
- **Wildcard:** `*.example.com` covers `www.example.com` and `mail.example.com` but not `example.com` itself
  or `a.b.example.com` (one label only). It's convenient, but one stolen key compromises every subdomain. The
  alternative is listing names in the **SAN** (subject alternative name) field.
- **Key escrow:** a trusted third party (or an internal recovery agent) holds a copy of the **encryption**
  keys, so data can be recovered if an employee leaves or loses a key. Never escrow **signing** keys: a copy
  held by someone else would undermine non-repudiation.

### Revocation: CRL and OCSP
A certificate can become untrustworthy before it expires (the key leaked, the employee left).
- **CRL (certificate revocation list):** a signed list of revoked serial numbers that the CA publishes on a
  schedule. Clients download it. It's simple, but the list can be large and is only as fresh as its last
  update.
- **OCSP (Online Certificate Status Protocol, RFC 6960):** the client asks the CA's responder about one
  certificate and gets "good", "revoked" or "unknown". It's real-time, but it leaks which sites you visit to
  the CA. **OCSP stapling** has the *server* fetch a signed OCSP response and attach it to the TLS handshake,
  which fixes the privacy and speed problems.
- **Industry direction (good to know, not exam trivia):** Let's Encrypt shut down its OCSP service on
  2025-08-06 and now publishes revocation only through CRLs, citing privacy. The CA/Browser Forum's ballot
  SC-081 is shrinking the maximum public TLS certificate lifetime in steps: 200 days from 2026-03-15,
  100 days from 2027-03-15 and 47 days from 2029-03-15. Short-lived certificates plus automation (ACME)
  reduce how much revocation matters.

## Example: issuing a certificate for a credit union's member portal
1. The admin generates an ECDSA P-256 key pair on the web server (or in an HSM) and creates a **CSR** for
   `portal.cu-example.org`, with `www.portal.cu-example.org` as a SAN.
2. A **third-party CA** validates domain control and returns a certificate signed by its intermediate. The
   server is configured to send the leaf and the intermediate.
3. A member's browser checks the chain up to a root in its root store (**root of trust**), checks the
   hostname and validity dates, then checks revocation (a CRL, or a stapled OCSP response).
4. In the TLS 1.3 handshake the server **signs** the handshake transcript with its private key. That proves it
   holds the key for the certificate, and the ephemeral ECDHE from part 1 creates the session keys.
5. Member passwords on the portal are stored as **Argon2** hashes, each with its own **salt**.
6. Six months later, a misconfigured backup exposes the private key. The admin **revokes** the certificate,
   generates a **new** key pair and CSR (reusing the old key would be pointless) and installs the new
   certificate.

## Practice
1. A file's SHA-256 digest matches the one on the vendor's website, but the website itself was compromised.
   Is the file trustworthy? What would be better?
2. Two users have the same password, but their stored hashes differ. What explains it?
3. Alice wants to send Bob a confidential, signed message. Which key encrypts it and which key signs it?
4. A browser shows a certificate warning on an internal wiki whose issuer and subject are identical. What kind
   of certificate is it, and what's the proper fix for a company?
5. A company wants to recover employees' encrypted files after they leave. What PKI concept is this?
6. Which revocation method lets the web server deliver proof of a certificate's status in the TLS handshake?

*Answers:* 1. no: the attacker could replace both. A vendor digital signature (code signing) verified
against a trusted certificate is better · 2. salting (a unique random salt per password) · 3. encrypt with
Bob's public key; sign with Alice's private key · 4. self-signed; issue it from an internal CA whose root is
deployed to company devices (or use a public CA) · 5. key escrow (of encryption keys, not signing keys) ·
6. OCSP stapling

## Apply it
All local, about 25 minutes. Run `nix shell nixpkgs#openssl` first if `openssl` isn't installed.
1. **Avalanche effect:** `echo -n "kindling" | sha256sum` and `echo -n "Kindling" | sha256sum`. Compare.
2. **Salting:** `openssl passwd -6 'Summer2026!'` twice. The two outputs differ because each has a new salt
   (the part between the second and third `$`). This is the SHA-512-crypt format Linux uses in
   `/etc/shadow`.
3. **Your own mini PKI:** create a key and CSR, then self-sign it:
   ```bash
   openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes \
     -keyout lab.key -out lab.csr -subj "/CN=lab.home.arpa"
   openssl req -in lab.csr -noout -text | head -15
   openssl x509 -req -in lab.csr -signkey lab.key -days 30 -out lab.crt
   openssl x509 -in lab.crt -noout -subject -issuer -dates
   ```
   Subject and issuer are the same, so it's self-signed.
4. **Sign and verify a file:**
   `openssl dgst -sha256 -sign lab.key -out note.sig note.txt` (create `note.txt` first), then
   `openssl dgst -sha256 -verify <(openssl x509 -in lab.crt -pubkey -noout) -signature note.sig note.txt`.
   Change one character in `note.txt` and verify again: it fails.
5. **A real chain:**
   `openssl s_client -connect example.com:443 -showcerts </dev/null 2>/dev/null | grep -E "s:|i:"`.
   Each `i:` (issuer) should match the next certificate's `s:` (subject).

Delete `lab.key` when you're done. It's a private key.

## Bridges
Hashing and ECC signatures are the building blocks of blockchains (bridge.crypto_math links this topic to
fin.crypto_stablecoins). Certificates and revocation come back in sec.network_defense (TLS, 802.1X with
EAP-TLS) and sec.iam (certificate-based and smart card authentication).

## Summary
- Hashes (SHA-2, SHA-3) prove integrity; MD5 and SHA-1 are broken for collisions. HMACs and signatures add authenticity.
- Salt every password hash, and use a slow function (bcrypt, scrypt, Argon2, PBKDF2) for key stretching.
- Sign with your private key, encrypt with the recipient's public key. Signatures give integrity, authentication and non-repudiation.
- PKI: CSR → CA → certificate; chains end at a trusted root (root of trust); self-signed means nobody vouches; wildcards cover one label.
- Revoke with CRLs or OCSP (stapling fixes OCSP's privacy problem); escrow encryption keys, never signing keys.
