---
id: lesson.sec_governance_risk.part3
topic: sec.governance_risk
part: 3
title: "Third-party risk and security compliance"
est_minutes: 40
objectives: [cert.comptia_security_plus:5.3, cert.comptia_security_plus:5.4]
sources:
  - https://lecbyo.files.cmp.optimizely.com/download/77f3bd3223ac11f180820e495f189928
  - https://www.federalregister.gov/documents/2023/06/09/2023-12340/interagency-guidance-on-third-party-relationships-risk-management
  - https://www.occ.gov/news-issuances/news-releases/2023/nr-ia-2023-53.html
  - https://www.law.cornell.edu/cfr/text/16/314.4
  - https://www.pcisecuritystandards.org/faq/articles/Frequently_Asked_Question/how-is-an-entity-s-pci-dss-compliance-impacted-by-using-third-party-service-providers-tpsps
  - https://www.aicpa-cima.com/cpe-learning/publication/soc-2-reporting-on-an-examination-of-controls-at-a-service-organization-relevant-to-security-availability-processing-integrity-confidentiality-or-privacy
  - https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - https://www.federalreserve.gov/frrs/regulations/frequently-asked-questions-about-regulation-p.htm
  - https://www.sec.gov/spotlight/fcpa/fcpa-resource-guide.pdf
---

## Learn
A modern FinTech is mostly other companies: a cloud provider, a card processor, a KYC (know your customer)
identity-check service, a core banking platform. Each one holds your data or runs your business, so each one
is your risk. In June 2023 the three US federal banking regulators (the Federal Reserve, FDIC and OCC) issued
the **Interagency Guidance on Third-Party Relationships: Risk Management**. It describes a life cycle:
**planning, due diligence and third-party selection, contract negotiation, ongoing monitoring, and
termination**. Security+ 5.3 follows the same path.

### Vendor selection (objective 5.3)
| Term | What it is |
| --- | --- |
| **EOI (expression of interest)** | Vendors signal they want to be considered; used to build a shortlist |
| **RFI (request for information)** | "Tell us what you offer": capabilities, no prices yet |
| **RFP (request for proposal)** | "Propose a solution to our requirements": the full answer, including security requirements and price |
| **RFQ (request for quote)** | "Price this exact thing": the requirements are already known |
| **Due diligence** | Checking the vendor before signing: financial health, security program, breach history, certifications, sanctions screening, references |
| **Conflict of interest** | Someone choosing the vendor gains personally (owns shares, a relative works there): must be disclosed and removed from the decision |

Think of a bank's loan underwriting: due diligence on a vendor is underwriting a borrower who will hold
your customers' data instead of your money.

### Agreement types
| Agreement | Purpose |
| --- | --- |
| **MSA (master services agreement)** | The umbrella contract: legal terms, liability, confidentiality, right to audit, breach notification. Signed once |
| **SOW (statement of work)** | One specific project under the MSA: deliverables, timeline, cost |
| **SLA (service-level agreement)** | The measurable promise with penalties: "99.95% monthly uptime, or service credits" |
| **SLO (service-level objective)** | An internal target behind the SLA ("aim for 99.99%"); missing an SLO warns you before you breach the SLA |
| **NDA (non-disclosure agreement)** | Keeps shared information confidential, often signed before due diligence starts |
| **MOU (memorandum of understanding)** | A statement of shared intent; usually not legally binding |
| **MOA (memorandum of agreement)** | More formal than an MOU: specific responsibilities each party agrees to; may be binding |

### Vendor monitoring
- **Right to audit:** a contract clause letting you (or your auditor) inspect the vendor's controls. Without
  it, you can only ask nicely.
- **Service-level monitoring:** measuring the vendor against its SLA every month.
- **Vendor registry:** the inventory of all vendors, what data and services each touches, the owner and the
  risk tier. PCI DSS, for example, expects a list of third-party service providers and monitoring of their
  PCI DSS compliance status.
- **Vendor assessment:** questionnaires, evidence reviews and on-site visits, more often for higher tiers.
- **Compliance attestation:** an independent statement that the vendor meets a standard, such as a **SOC 2**
  report (an AICPA attestation on controls for security, availability, processing integrity, confidentiality
  or privacy; **Type 1** looks at control design at a point in time, **Type 2** at whether the controls
  operated effectively over a period) or a PCI DSS Attestation of Compliance.
- **Penetration testing:** testing the vendor's service, or requiring the vendor's own test reports.

The GLBA Safeguards Rule (16 CFR 314.4(f)) requires covered institutions to oversee service providers and to
periodically assess them based on the risk they present.

### Limitations and constraints
Third-party risk work runs into **staffing limitations** (one analyst, 400 vendors), **resource
availability**, the **environment** (a cloud SaaS vendor won't let you scan its shared platform),
**legal and regulatory factors**, **geography/jurisdiction** (data stored in another country falls under its
laws), **financial/ROI** (the most secure vendor may cost too much), **vendor lock-in** (proprietary formats
make leaving expensive, which weakens your leverage) and **assurance mechanisms** (often you must rely on a
SOC 2 report because you can't audit a hyperscaler yourself).

### Rules of engagement
Before any security testing that involves a vendor, both sides agree in writing on scope, targets, dates
and times, allowed techniques, contacts, how to stop a test and how findings are handled. Testing a vendor's
system without that written permission is unauthorized access, even if you're its customer.

### Security compliance (objective 5.4)
**Compliance training:** staff learn the rules that apply to their jobs. Security+ names three:
- **Data handling:** how to label, store, transmit and destroy data of each classification.
- **AML/CTF (anti-money laundering / counter-terrorism financing):** spotting and escalating suspicious
  activity (structuring, unusual wires); in the US this comes from the Bank Secrecy Act.
- **Anti-bribery:** no gifts or payments to influence decisions. In the US the FCPA (Foreign Corrupt
  Practices Act) bans offering anything of value to foreign officials to win business.

**Compliance monitoring:** **acknowledgements** (the employee confirms they read the policy) and
**attestations** (a person formally states that controls are in place, as when a manager attests that their
team's access was reviewed, or when SOX section 404 has management assess internal control over financial
reporting).

**Consequences of non-compliance:** **reputational damage**, **financial** (fines, lost revenue),
**legal** (lawsuits, prosecution), **contractual** (a card brand or partner bank ends the contract or
charges penalties), **sanctions** (regulatory enforcement actions and restrictions) and **loss of license**
(a regulator can revoke the license a money transmitter or lender needs to operate).

### Privacy
| Concept | Meaning | Where you see it |
| --- | --- | --- |
| **Controller vs processor** | The controller decides why and how personal data is processed; the processor processes it on the controller's behalf | GDPR Article 4. Keystone Pay is the controller; its cloud and email vendors are processors |
| **Ownership** | The data subject's data; inside the company, a data owner (a business role) is accountable for each data set | Data classification policy |
| **Right to be forgotten** | The right to have personal data erased in set circumstances | GDPR Article 17 (right to erasure) |
| **Data correction** | The right to have inaccurate data fixed | GDPR Article 16 (rectification) |
| **Processing restrictions** | Limit processing (store but don't use), e.g. while a dispute is checked | GDPR Article 18 |
| **Processing prevention** | Stop a processing purpose entirely, e.g. objecting to direct marketing | GDPR Article 21 (right to object) |
| **Opt-in vs opt-out** | Opt-in: nothing happens until the person agrees. Opt-out: it happens unless the person says no | GLBA privacy rules give US consumers the right to **opt out** of most sharing of their nonpublic personal information with nonaffiliated third parties |

### Legal compliance
- **Legal hold:** when litigation or an investigation is expected, normal deletion stops for the relevant
  data, overriding the retention schedule.
- **Legal orders:** subpoenas, warrants and court orders that require producing or preserving data.
- **Data retention requirements:** laws and contracts that set minimum (and sometimes maximum) times to keep
  records. Retention policy = the longest legal minimum that applies, then disposal.

## Example
Keystone Pay wants a new KYC identity-verification vendor.
1. **EOI/RFI** go to six vendors; three are shortlisted. An **RFP** asks for their approach, security
   controls and price. Everyone on the selection team signs a **conflict-of-interest** disclosure; one
   engineer whose brother works at a bidder steps aside.
2. **Due diligence:** each finalist sends a SOC 2 Type 2 report and a pen-test summary under an **NDA**.
   One vendor stores ID images only in a country whose laws would let local authorities demand them:
   a **geography/jurisdiction** constraint. It's dropped.
3. **Contract:** an **MSA** with right to audit, 24-hour breach notification and data deletion at
   termination; an **SOW** for the integration; an **SLA** of 99.9% uptime per month.
4. **Monitoring:** the vendor goes into the **vendor registry** as tier 1 (it holds customer IDs). Its SLA is
   reviewed monthly and its SOC 2 report yearly.
5. **Compliance:** the vendor is a **processor**; Keystone Pay is the **controller** and still answers to
   customers. When a customer is sued and Keystone Pay gets a **legal hold** notice, the vendor is told to
   suspend deletion of that customer's records.

## Practice
1. Keystone Pay knows exactly which 500 hardware tokens it wants and only needs a price. RFI, RFP or RFQ?
2. A cloud provider refuses on-site audits but offers a yearly independent report on its controls over a
   12-month period. What is that report, and what limitation does this illustrate?
3. Which agreement sets the umbrella legal terms, and which one covers a single project under it?
4. A customer asks Keystone Pay to fix a misspelled address. Which privacy right is this?
5. Litigation is announced; the retention schedule says to delete last year's chat logs next week. What
   happens?
6. Your email marketing vendor sends campaigns using the customer list you give it. Controller or processor?

*Answers:* 1. RFQ · 2. A SOC 2 Type 2 report (a compliance attestation); the limitation is assurance
mechanisms (and the environment: you can't test a shared platform yourself) · 3. MSA; SOW · 4. Data
correction (rectification) · 5. A legal hold suspends deletion of the relevant logs · 6. Processor (Keystone
Pay is the controller)

## Apply it
Do a mini third-party review of the services you rely on most. Pick three (for example your bank's app,
Gmail and your password manager) and fill in a small vendor registry: what data each holds, what would
happen if it failed or leaked (tier 1–3), whether it publishes a security page, a SOC 2 or ISO/IEC 27001
attestation, a `security.txt` (try `curl -s https://<domain>/.well-known/security.txt`) and a privacy notice.
Then read one privacy notice and find: how to opt out of sharing, how to correct your data and how long they
keep it. Only read public pages; don't scan or test anyone's systems.

## Bridges
Third-party risk is a core FinTech job because banks hold their FinTech partners to the interagency guidance,
and **financial compliance** (fin.compliance) supplies the AML/CTF and PCI DSS detail behind the training
topics here. **Payments rails** (fin.payments_rails) show why processors and networks become your highest-tier
vendors.

## Summary
- Vendor selection: EOI → RFI → RFP → RFQ, with due diligence and conflict-of-interest checks.
- Agreements: MSA (umbrella), SOW (project), SLA (promise with penalties), SLO (internal target), NDA, MOU
  (intent), MOA (formal duties).
- Monitor with right to audit, SLA monitoring, a vendor registry, assessments, attestations (SOC 2, PCI AOC)
  and pen tests, within limits like staffing, jurisdiction, lock-in and ROI; always set rules of engagement.
- Compliance: training (data handling, AML/CTF, anti-bribery), acknowledgements and attestations;
  consequences range from reputation to loss of license.
- Privacy and legal: controller vs processor, erasure, correction, restriction, prevention, opt-in/opt-out;
  legal holds override retention schedules.
