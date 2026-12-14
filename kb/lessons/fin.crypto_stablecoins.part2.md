---
id: lesson.fin_crypto_stablecoins.part2
topic: fin.crypto_stablecoins
part: 2
title: "Stablecoins, the new rules and securing digital assets"
est_minutes: 40
sources:
  - https://www.govinfo.gov/content/pkg/PLAW-119publ27/html/PLAW-119publ27.htm
  - https://www.everycrsreport.com/reports/IN12553.html
  - https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/markets-crypto-assets-regulation-mica
  - https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-149-entry-force-and-application
  - https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-3-definitions
  - https://www.ic3.gov/PSA/2025/PSA250226
---

## Learn
Most crypto prices swing wildly, which makes them bad for paying a supplier. A **stablecoin** is a token
designed to hold a steady value, usually one US dollar or one euro. It runs on a blockchain (part 1),
so it moves 24/7 and settles in minutes, but its value depends on **what backs it**.

### Three designs
| Type | What backs it | Main risk |
| --- | --- | --- |
| **Fiat-backed** | Cash, bank deposits, short-term government debt held by the issuer | Are the reserves really there, liquid and safe? Can holders redeem? |
| **Crypto-collateralized** | More crypto than the coins issued (over-collateralized), managed by smart contracts | Collateral crashes faster than it can be sold; contract bugs |
| **Algorithmic** | Mostly code and incentives, little or no real reserve | Confidence collapses and the coin loses its peg (a "depeg"), like a bank run with no vault |

**Analogy (banking):** a fiat-backed stablecoin is a cashier's check that circulates. It's worth a dollar
only as long as the issuer actually holds the dollar and will pay it out on demand. The reserve report is
the audited vault count.

### The rules (verified December 2026)
**United States: the GENIUS Act** (Public Law 119-27, signed July 18, 2025) regulates *payment
stablecoins*. Key points from the statute and the Congressional Research Service overview:
- Only **permitted issuers** may issue them: subsidiaries of insured banks and credit unions, and
  approved nonbank issuers (smaller ones may use a substantially similar state regime).
- **At least one dollar of reserves per coin**, limited to safe, liquid assets such as cash, insured
  deposits, short-dated Treasury bills and government money market funds.
- Issuers **publish the reserve composition monthly**, examined by a registered public accounting firm.
- Issuers must not pay holders interest or yield just for holding the coin.
- Payment stablecoins are **not securities or commodities**, and **not federally insured**.
- Issuers are treated as financial institutions under the **Bank Secrecy Act** (AML and sanctions
  programs), and must have the **technical ability to seize, freeze, burn or block transfers** when a
  lawful order requires it.
- It takes effect on the earlier of 18 months after enactment or 120 days after regulators issue final
  rules. Rulemaking was still under way when this was written: check current status before relying on
  dates.

**European Union: MiCA**, the Markets in Crypto-Assets Regulation (Regulation (EU) 2023/1114). Its
stablecoin titles applied from **30 June 2024** and the rest from **30 December 2024**. It splits
stablecoins into:
- **E-money tokens (EMTs):** reference a single official currency (a euro coin, a dollar coin).
- **Asset-referenced tokens (ARTs):** reference something else, such as a basket of currencies or a
  commodity.
Issuers need authorisation, and crypto-asset service providers (exchanges, custodians) need a licence.

### Security controls: where the real losses happen
Most large crypto losses are not broken cryptography; they are **key and operational failures**. On
February 26, 2025 the FBI attributed the theft of about **$1.5 billion** in virtual assets from the
exchange **Bybit** to North Korea (activity it calls "TraderTraitor").
| Risk | Control |
| --- | --- |
| A single stolen key empties the wallet | **Multisig** (several keys must sign) or **MPC** (the key is split so no one device holds it); keys in **HSMs** (hardware security modules) |
| Signers approve a transaction they can't read ("blind signing") | Independent verification of what is being signed, on a separate device; transaction allow-lists |
| Hot wallets online all the time | Most funds in **cold storage**, offline; withdrawal limits and time delays on hot wallets |
| Smart-contract bugs | Code audits, formal review, bug bounties, ability to pause |
| Laundering and sanctions | Blockchain analytics, KYC, the freeze ability the GENIUS Act requires |
| Scams aimed at users | **Address poisoning** (a look-alike address planted in your history), fake support, "investment" romance scams: verify full addresses, never share a seed phrase |

## Example: reading a reserve report like an auditor
A (fictional) issuer has 1,000 million coins outstanding and reports reserves of: cash 150M,
Treasury bills maturing in 60 days 800M, a loan to the issuer's parent company 80M.
1. Total reserves = 150 + 800 + 80 = **1,030M**, which looks like 103% coverage.
2. But a loan to the parent is not cash, a deposit or a short-dated Treasury. Count only safe, liquid
   assets: 150 + 800 = **950M**.
3. 950M against 1,000M outstanding is **95%**: under the one-to-one standard. If holders rushed to redeem,
   the last 5% could be stuck. That gap, not the headline number, is the risk.

## Practice
1. Which stablecoin design has little or no real reserve behind it?
2. Under the GENIUS Act, how often must issuers publish their reserve composition?
3. Under MiCA, is a token pegged to one euro an EMT or an ART?
4. Do GENIUS Act payment stablecoins have federal deposit insurance?
5. Name two controls that would stop a single stolen key from emptying an exchange's wallet.
6. An issuer reports 500M coins and reserves of 300M cash plus 250M in its own corporate bonds. What is
   the coverage counting only cash?

*Answers:* algorithmic · monthly · EMT · no · any two of multisig, MPC, HSM-held keys, cold storage, withdrawal limits and delays · 300 / 500 = 60%.

## Apply it
Find a major dollar stablecoin issuer's public transparency or reserves page (search the coin's name plus
"reserves attestation"). Using today's report, answer: total coins outstanding, total reserves, what
share is cash or Treasury bills, who examined it and what date it covers. Then write three questions you,
as the issuer's security lead, would ask about how the reserve accounts and signing keys are protected.
Research only: no purchase or account needed, and this is not investment advice.

## Bridges
Cryptography behind digital money: multisig and MPC are sec.crypto_basics put to work. Financial
compliance (KYC, AML, sanctions) now applies to stablecoin issuers directly, and fraud and risk covers the
crypto scams that the FTC reports among the costliest payment methods.

## Summary
- Stablecoins aim for a steady value; whether they hold it depends on what backs them.
- US GENIUS Act (P.L. 119-27, July 18, 2025): permitted issuers, one-to-one safe reserves, monthly reports, BSA duties, freeze ability, no yield.
- EU MiCA (Regulation (EU) 2023/1114): EMTs vs ARTs; stablecoin rules applied from 30 June 2024.
- Big losses come from key and operational failures: use multisig or MPC, HSMs, cold storage and verified signing.
