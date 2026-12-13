---
id: lesson.ai_ethics_policy.part1
topic: ai.ethics_policy
part: 1
title: "AI ethics and policy: bias, privacy, the EU AI Act and the NIST AI RMF"
est_minutes: 40
sources:
  - https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
  - https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai
  - https://www.nist.gov/itl/ai-risk-management-framework
  - https://airc.nist.gov/airmf-resources/airmf/3-sec-characteristics/
---

## Learn
AI ethics asks **who gets hurt when a model is wrong, and who is responsible**. Policy is how societies
turn those answers into rules. This lesson covers the four big ethical questions, then the two documents you
will meet most often in security and compliance work: the EU's AI Act (a law) and NIST's AI Risk Management
Framework (a voluntary guide).

### Four ethical questions
| Question | What goes wrong | Example |
| --- | --- | --- |
| **Bias and fairness** | A model repeats or amplifies unfair patterns in its training data | A hiring model trained on past hires that were mostly one group learns to prefer that group |
| **Privacy** | Personal data is collected, inferred or leaked without real consent | A model infers health or finances from shopping history; staff paste customer records into a chatbot |
| **Labour** | Work changes faster than people can adapt; decisions about who benefits | Tasks automated without retraining; workers monitored by algorithm |
| **Accountability and transparency** | Nobody can explain a decision or is answerable for it | A loan is refused and the bank can only say "the model said no" |

**Proxy variables** are the subtle bias trap. Removing "race" or "sex" from the features doesn't make a model
fair if another feature (ZIP code, first name, gaps in employment) stands in for it. You learned in
ai.ml_basics that a model finds *any* pattern that predicts the label, and that includes unfair ones.

**Analogy (banking):** a loan officer who quietly turns down applicants from one neighbourhood is
discriminating even if they never mention race. A credit model that leans on ZIP code can do the same thing at
the scale of millions of applications, with nobody noticing, unless someone tests the outcomes.

### The EU AI Act: a law, sorted by risk
The AI Act (Regulation (EU) 2024/1689) is the first comprehensive AI law. It sorts AI by risk, and the
obligations grow with the risk:
| Tier | Examples (from the European Commission) | What applies |
| --- | --- | --- |
| **Unacceptable (banned)** | Social scoring; harmful manipulation; untargeted scraping of faces for recognition databases; emotion recognition at work or school; most real-time remote biometric ID by police in public; apps that generate non-consensual sexual images | Prohibited |
| **High risk** | CV sorting for hiring, credit scoring, exam scoring, AI safety parts of critical infrastructure, robot-assisted surgery, visa application review | Risk management, quality data to limit discrimination, logging, technical documentation, information for users, human oversight, robustness, accuracy and cybersecurity, then post-market monitoring and incident reporting |
| **Transparency risk** | Chatbots, generative AI, deepfakes | Tell people they're talking to a machine; make AI-generated content identifiable; label deepfakes |
| **Minimal** | Spam filters, AI in video games | No specific rules (most AI falls here) |

General-purpose AI models (the large models behind chatbots) have their own transparency and copyright
duties, and the most capable ones must also assess and mitigate systemic risks.

**The timeline, as amended.** In 2026 the EU passed the "Digital Omnibus on AI" (Regulation (EU) 2026/1744,
in force from 27 July 2026), which pushed back the high-risk deadlines:
| Date | What starts applying |
| --- | --- |
| 1 August 2024 | The AI Act enters into force |
| 2 February 2025 | Prohibited practices banned; AI literacy obligations |
| 2 August 2025 | Rules for general-purpose AI models; governance |
| 2 August 2026 | General application, enforcement and transparency rules (content marking for systems already on the market before then: 2 December 2026) |
| 2 December 2026 | Ban on "nudification" and abuse-image apps, added by the Omnibus |
| 2 December 2027 | High-risk rules for stand-alone uses (Annex III: hiring, credit, education...) |
| 2 August 2028 | High-risk rules for AI built into regulated products (Annex I: machinery, medical devices...) |

Dates in this area keep moving, so check the Commission's page before relying on one.

### The NIST AI Risk Management Framework: a voluntary playbook
NIST published the AI RMF 1.0 in January 2023 as **guidance for voluntary use**: no fines, no inspectors. It
organises the work into four functions:
- **Govern:** policies, roles and accountability; a culture of managing AI risk. It runs through the other three.
- **Map:** understand the context: what the system is for, who it affects, what could go wrong.
- **Measure:** test and track those risks with numbers and evaluations (bias tests, error rates, red-teaming).
- **Manage:** prioritise and act: mitigate, accept, transfer or stop using the system; monitor over time.

It also defines seven characteristics of trustworthy AI: **valid and reliable; safe; secure and resilient;
accountable and transparent; explainable and interpretable; privacy-enhanced; fair with harmful bias
managed**. NIST stresses that these trade off against each other (a perfectly secure system can still be
unfair). NIST updates the framework from time to time, so check its AI RMF page for the current version before
relying on details.

**Analogy (kitchen):** the AI Act is the health code: mandatory, inspected, with penalties, and stricter for
riskier operations (a sushi bar faces more rules than a bakery). The NIST AI RMF is a well-run kitchen's own
food-safety system: nobody forces it on you, but it's how good operators stay out of trouble and pass
inspection.

## Example: sorting a bank's AI projects
A European bank lists five AI projects. Using the Commission's examples:
1. **Credit scoring model** for loan applications: **high risk**. Needs documentation, bias-aware data,
   logging and human oversight, from 2 December 2027.
2. **Customer chatbot** on the website: **transparency risk**. Customers must be told it's a bot.
3. **Spam filter** on staff email: **minimal risk**. No specific rules.
4. **CV-screening tool** for hiring tellers: **high risk** (recruitment).
5. A proposal to **score customers' trustworthiness from their social media** and use it everywhere:
   this is social scoring, **banned**. The project stops.

Then the NIST lens on project 1: *Govern* names an owner for the model; *Map* lists who is affected (applicants,
including people who are refused) and the risks (proxy bias via ZIP code); *Measure* compares approval rates
across groups and tracks drift; *Manage* sets a threshold that triggers retraining and a human review path
for refused applicants.

## Practice
1. Removing "sex" from a hiring model's features didn't remove the bias. What's the likely cause?
2. Under the EU AI Act, which tier is a chatbot on a travel website?
3. Which tier is AI that recognises employees' emotions at work?
4. Is the NIST AI RMF a law with fines?
5. Which NIST function covers testing a model's error rates across different groups of people?
6. After the Digital Omnibus, when do the high-risk rules for stand-alone uses such as credit scoring apply?

*Answers:* 1. A proxy variable (another feature correlated with sex) still carries the pattern · 2. Transparency risk (users must be told it's AI) · 3. Unacceptable, banned · 4. No, it's voluntary guidance · 5. Measure · 6. 2 December 2027.

## Apply it
Write a one-page AI policy for yourself, using the NIST functions. It's the same exercise a GRC
(governance, risk and compliance) analyst does for a company.
1. **Map:** list every AI tool you use (chatbots, Claude Code, Gmail's spam filter and smart replies, your
   bank's fraud alerts). For each, note what data of yours it sees.
2. **Measure:** for the two you use most, open their privacy or data settings and find out whether your
   conversations are used for training and how long they're kept. Write down what you find.
3. **Manage:** change at least one setting, or set a rule such as "no client data, passwords or bank
   details in chatbots."
4. **Govern:** put a review date on the page (for example, every six months) and save it next to your
   other notes.

## Bridges
For FinTech security, credit scoring is a named high-risk use, so AI governance sits next to KYC, AML and PCI
work in fin.compliance. William Gibson and later dystopian fiction still frame these debates
(`bridge.fiction_named_cyberspace`, lit.tech_fiction), and the security controls the AI Act requires connect
to ai.ai_security.

## Summary
- The four big ethical questions are bias and fairness, privacy, labour, and accountability and transparency; proxy variables let bias survive deleted features.
- The EU AI Act is a law that sorts AI into banned, high-risk, transparency and minimal tiers; credit scoring and hiring are high risk.
- After the 2026 Digital Omnibus, stand-alone high-risk rules apply from 2 December 2027 and product-embedded ones from 2 August 2028.
- The NIST AI RMF is voluntary: Govern, Map, Measure, Manage, plus seven trustworthy-AI characteristics that trade off against each other.
- Both change often: check the primary source before quoting a date.
