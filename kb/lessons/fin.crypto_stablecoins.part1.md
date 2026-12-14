---
id: lesson.fin_crypto_stablecoins.part1
topic: fin.crypto_stablecoins
part: 1
title: "How blockchains work: hashes, signatures, consensus and keys"
est_minutes: 35
---

## Learn
You already know hashing and public-key cryptography from security. A blockchain is mostly those two
tools arranged into a shared ledger that nobody has to trust a single bank to keep. This part explains
the machine; part 2 covers stablecoins, the law and the risks. Nothing here is investment advice: the
goal is to understand the technology well enough to secure it and to spot fraud built on it.

### The ledger
A **ledger** is a list of who paid whom. In a bank, one institution keeps it and everyone trusts that
institution. In a public blockchain, thousands of computers (**nodes**) each keep a full copy and agree
on new entries by following the same rules.

### Three building blocks
| Building block | What it does | You already know it as |
| --- | --- | --- |
| **Hash** (e.g. SHA-256) | Turns any data into a fixed-size fingerprint; change one bit and the fingerprint changes completely | File integrity checks, password hashing |
| **Digital signature** | Proves the holder of a private key approved a message, without revealing the key | Code signing, TLS certificates, SSH keys |
| **Consensus** | A rule for which new block everyone accepts, so the copies stay the same | (new) |

**Chaining.** Transactions are grouped into **blocks**. Each block stores the hash of the previous block.
Change an old transaction and that block's hash changes, which breaks the link in the next block, and
the next, all the way to the end. Tampering is obvious to every node.

**Consensus.** Someone has to choose the next block.
- **Proof of work** (Bitcoin): computers race to find a number that makes the block's hash start with
  enough zeros. It costs real electricity, so rewriting history means out-spending everyone else.
- **Proof of stake** (Ethereum since 2022): validators lock up coins as a deposit and are chosen to
  propose blocks; cheating can cost them that deposit.

### Keys are the account
There is no username or password reset. An **address** is derived from a **public key**. Whoever holds
the matching **private key** can sign transactions that move the coins. A **wallet** is software or
hardware that stores keys and signs; the coins themselves live on the ledger.
- **Self-custody:** you hold the key (often backed up as a 12 or 24-word **seed phrase**). Lose it and the
  funds are gone; leak it and anyone can take them.
- **Custodial:** an exchange holds the keys for you, like a bank. You now depend on its security and
  honesty, and it does KYC on you.

**Analogy (banking):** the private key is a bearer bond with no name on it. No branch can reissue it,
and whoever holds the paper owns the money. Transactions are also usually **irreversible**: there is no
chargeback desk.

**Smart contracts** are small programs stored on some blockchains (Ethereum is the best known) that run
exactly as written when called. A bug in one is like a bug in a vault's lock that anyone in the world
can test, all day.

## Example: build a three-block chain by hand
Run this in a terminal (Python is on your NixOS system; use `nix shell nixpkgs#python3` if not):
```python
import hashlib

def h(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]   # first 16 hex chars, for readability

b1 = "prev=0000 | Alice pays Bob 5"
b2 = f"prev={h(b1)} | Bob pays Carol 2"
b3 = f"prev={h(b2)} | Carol pays Dan 1"
print(h(b1), h(b2), h(b3))

# Now tamper: Alice "only" paid Bob 1
b1_fake = "prev=0000 | Alice pays Bob 1"
print("block 2 still says prev =", h(b1), "but block 1 now hashes to", h(b1_fake))
```
The fake block's hash no longer matches what block 2 recorded, so every honest node rejects the change.
To get away with it the attacker would have to redo blocks 2 and 3 as well, faster than the rest of the
network keeps adding new ones.

## Practice
1. What does each block store that links it to the one before?
2. Why is changing an old transaction on a proof-of-work chain so expensive?
3. In proof of stake, what can a validator lose if it cheats?
4. Your friend lost their hardware wallet and their seed phrase. Who can restore their funds?
5. Custodial or self-custody: which one puts an exchange's security between you and your coins?
6. Which security concept from Security+ is the seed phrase closest to?

*Answers:* the hash of the previous block · you'd have to redo the work for that block and every later block, faster than everyone else · its staked deposit · nobody; without the key the funds are unrecoverable · custodial · a private key (or a master key backup): it must be protected like the most sensitive secret you own.

## Apply it
Run the Example script, then extend it: write a loop that checks a list of blocks and prints "BROKEN at
block N" when a stored `prev=` value doesn't match the real hash of the block before. Then, on a public
block explorer for Bitcoin, open any recent block and find its "previous block hash" field: that's the
same link your script checks. Look, don't buy: no account or wallet is needed.

## Bridges
Cryptography behind digital money: blockchains are built from the hashing and public-key cryptography in
sec.crypto_basics. History of money: a public ledger is a new answer to the old question of who keeps the
books and why anyone should trust them.

## Summary
- A blockchain is a shared ledger copied across many nodes, with blocks chained by hashes.
- Digital signatures prove who approved a transaction; the private key is the account.
- Consensus (proof of work or proof of stake) decides which block is next and makes rewriting history costly.
- Self-custody means no password reset; custodial means trusting an exchange's security.
- Transactions are usually irreversible, which shapes both fraud and security controls.
