# FP-RSK-01: Information Security Risk Assessment and Treatment Methodology

| Document control | |
|---|---|
| Document ID | FP-RSK-01 |
| Version | 1.0 |
| Classification | Internal |
| Owner | CISO |
| Approved by | ISMS Steering Committee (chair: CEO) |
| Approval date | 2026-04-10 |
| Next review | 2027-04-30 |
| ISO/IEC 27001:2022 | Clauses 6.1.1, 6.1.2, 6.1.3, 8.2, 8.3. Guidance: ISO/IEC 27005:2022 |

---

## 1. Purpose

This methodology sets out how Fernleaf identifies, analyses, evaluates and treats information security risks. Following it means that repeated assessments give **consistent, valid and comparable results** (clause 6.1.2 b).

## 2. Approach

Fernleaf uses an **event-based (scenario) approach** anchored to the **information asset inventory** (FP-RSK-02):

- Each risk is written as a scenario: *threat source + event + vulnerability/weakness → consequence for information or service*.
- Each scenario names the assets it affects, so the risk register can be checked against the asset inventory for coverage.
- Risks are analysed **qualitatively** on a 5 × 5 likelihood × impact matrix.

Two risk levels are recorded for each scenario:

| Level | Meaning |
|---|---|
| **Current risk** | Risk with the controls that are **already operating** today. This is not a theoretical "no controls" figure, which is hard to estimate consistently. |
| **Target residual risk** | Expected risk once the planned treatment actions are complete. This is what the risk owner accepts. |

## 3. Roles

| Role | Responsibility |
|---|---|
| **CISO** | Owns this methodology. Facilitates assessments. Keeps the risk register. Reports to the Steering Committee. |
| **Risk owner** | Senior person with the authority and budget to manage the risk. Approves the treatment plan and accepts the residual risk (clause 6.1.3 f). |
| **Control owner** | Implements and operates the controls named in the SoA |
| **ISMS Steering Committee** | Approves risk acceptance above the risk owner's authority. Reviews the register quarterly. |

## 4. Likelihood scale

| Score | Level | Description | Indicative frequency |
|---|---|---|---|
| 1 | Rare | Could happen only in exceptional circumstances; no known history in the industry for similar organisations | Less than once in 5 years |
| 2 | Unlikely | Could happen; has happened to similar organisations | Once in 2–5 years |
| 3 | Possible | Might well happen; precursor events seen at Fernleaf | Once in 1–2 years |
| 4 | Likely | Expected to happen; has happened at Fernleaf | Once or more a year |
| 5 | Almost certain | Happening now or expected to happen often | Monthly or more often |

When assessing likelihood, consider the **threat actor's capability and motivation**, **exposure** (internet-facing or internal), **how easy the weakness is to exploit**, and **how well existing controls work**.

## 5. Impact scale

Score impact on **each** criterion and take the **highest** score.

| Score | Level | Financial | Regulatory / contractual | Customers & reputation | Operations (platform) | Data |
|---|---|---|---|---|---|---|
| 1 | Negligible | < ₹1 lakh | No breach of obligations | No external visibility | Outage < 30 min | < 100 records, Internal data |
| 2 | Minor | ₹1–10 lakh | Minor contractual breach, no penalty | A few merchant complaints | 30 min – 2 h | 100 – 1,000 records, or Confidential data |
| 3 | Moderate | ₹10 lakh – ₹1 crore | Reportable incident (CERT-In or sponsor bank); formal warning | Local media; up to 5% of merchants affected | 2 – 8 h (breaches the 99.9% monthly SLA) | 1,000 – 50,000 records, or Restricted data |
| 4 | Major | ₹1 – 5 crore | Regulatory inquiry; sponsor bank suspends new onboarding | National media; key merchants churn | 8 – 48 h | 50,000 – 500,000 records |
| 5 | Severe | > ₹5 crore | Penalty under DPDP; sponsor bank terminates the contract | Long-term loss of trust; the business is at risk | > 48 h, or unrecoverable data loss | > 500,000 records |

## 6. Risk matrix and rating

**Risk score = Likelihood × Impact** (1–25).

| Likelihood ↓ / Impact → | 1 Negligible | 2 Minor | 3 Moderate | 4 Major | 5 Severe |
|---|---|---|---|---|---|
| **5 Almost certain** | 5 M | 10 H | 15 H | 20 C | 25 C |
| **4 Likely** | 4 L | 8 M | 12 H | 16 H | 20 C |
| **3 Possible** | 3 L | 6 M | 9 M | 12 H | 15 H |
| **2 Unlikely** | 2 L | 4 L | 6 M | 8 M | 10 H |
| **1 Rare** | 1 L | 2 L | 3 L | 4 L | 5 M |

| Rating | Score | Meaning |
|---|---|---|
| **Low (L)** | 1 – 4 | Within appetite |
| **Medium (M)** | 5 – 9 | Tolerable if managed and monitored |
| **High (H)** | 10 – 16 | Outside appetite; treatment required |
| **Critical (C)** | 20 – 25 | Unacceptable; immediate action and escalation |

## 7. Risk acceptance criteria (risk appetite)

Fernleaf has a **low appetite** for risks to the confidentiality and integrity of customer and payment data, and a **moderate appetite** for availability risks that stay within contractual SLAs.

| Target residual rating | Who may accept | Conditions |
|---|---|---|
| Low | Risk owner | Record acceptance; review annually |
| Medium | Risk owner **and** CISO | Record acceptance with rationale; review every six months |
| High | CEO, on the Steering Committee's recommendation | Only with a documented business case and a time limit (12 months at most). Treatment must continue. |
| Critical | Not acceptable | Treat, avoid, or stop the activity |

A risk owner may accept a **current** risk rated Low or Medium without further treatment (the "retain" option), on the same conditions.

## 8. Risk treatment options

Following ISO/IEC 27005 terminology:

| Option | When used | Example |
|---|---|---|
| **Modify** (mitigate) | Add or improve controls to reduce likelihood and/or impact | Enforce phishing-resistant MFA |
| **Retain** (accept) | Risk is within appetite, or the cost of treatment outweighs the benefit | Accept residual DDoS risk under AWS Shield Standard |
| **Avoid** | Stop the activity that causes the risk | Withdraw a feature that stores card data |
| **Share** (transfer) | Transfer part of the impact to a third party | Cyber insurance; card data handled by a PCI DSS Level 1 processor |

For each treated risk, the **necessary controls** are chosen and then **compared with Annex A** to make sure no necessary control has been missed (clause 6.1.3 b–c). The result is recorded in the Statement of Applicability (FP-SOA-01).

## 9. Process

```mermaid
flowchart LR
    A[1. Establish context<br/>FP-ISMS-01/02] --> B[2. Identify assets<br/>FP-RSK-02]
    B --> C[3. Identify risk scenarios<br/>workshops, threat intel,<br/>incidents, audits]
    C --> D[4. Analyse<br/>existing controls,<br/>likelihood, impact]
    D --> E[5. Evaluate<br/>vs. acceptance criteria]
    E --> F[6. Select treatment<br/>& controls; compare to Annex A]
    F --> G[7. Treatment plan<br/>owner approval<br/>FP-RSK-04]
    G --> H[8. Update SoA<br/>FP-SOA-01]
    H --> I[9. Monitor & review]
    I --> C
```

**Sources for identifying risk scenarios:** facilitated workshops with each department, the asset inventory, threat intelligence (A.5.7), incident records, penetration test and vulnerability results, internal audit findings, supplier assessments, and changes in legal requirements.

## 10. Frequency and triggers

| Activity | Frequency |
|---|---|
| Full risk assessment | Every year (next: Apr 2027) |
| Risk register review by risk owners | Every quarter |
| Steering Committee review of High and Critical risks | Every month |
| Ad hoc assessment | After a significant change (new product, new supplier handling Restricted data, architecture change), a SEV1 or SEV2 incident, a relevant audit finding, or a change in law |

## 11. Records

- Risk register: FP-RSK-03 (CSV, version controlled in Git)
- Risk treatment plan and acceptance record: FP-RSK-04
- Statement of Applicability: FP-SOA-01
- Steering Committee minutes recording approvals and acceptances
