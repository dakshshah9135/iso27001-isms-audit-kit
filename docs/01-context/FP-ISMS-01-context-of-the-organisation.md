# FP-ISMS-01: Context of the Organisation

| Document control | |
|---|---|
| Document ID | FP-ISMS-01 |
| Version | 1.1 |
| Classification | Internal |
| Owner | CISO |
| Approved by | ISMS Steering Committee (chair: CEO) |
| Approval date | 2026-12-08 |
| Next review | 2027-06-30, or sooner after a significant change |
| ISO/IEC 27001:2022 | Clauses 4.1, 4.2, 4.4 (incl. Amd 1:2024) |

| Version | Date | Change | Author |
|---|---|---|---|
| 1.0 | 2026-03-20 | First issue | GRC Analyst |
| 1.1 | 2026-12-08 | Climate change rationale documented (IA-2026-01 OFI-06); generative AI added as an internal issue; DPDP Rules 2025 status updated | GRC Analyst |

---

## 1. Purpose

This document records the internal and external issues that affect Fernleaf Payments' ability to achieve the intended outcomes of its ISMS (clause 4.1), the interested parties and their requirements (clause 4.2), and how the ISMS processes interact (clause 4.4). It is an input to the scope (FP-ISMS-02) and the risk assessment (FP-RSK-01).

**Intended outcomes of the ISMS:**

1. Protect the confidentiality, integrity and availability of merchant, beneficiary and transaction data.
2. Meet legal, regulatory and contractual security obligations, including those of the sponsor bank.
3. Achieve and keep ISO/IEC 27001 certification, so the company can win and keep business.
4. Keep payment processing reliable enough to meet merchant SLAs (99.9% monthly API availability).

## 2. Internal issues

| # | Issue | Effect on the ISMS |
|---|---|---|
| I-1 | **Fast growth.** Headcount roughly doubled between 2024 and 2026, so many staff are new and processes are informal. | Awareness gaps; controls that rely on "people know what to do" are weak. |
| I-2 | **Small security team** (CISO + 3). | Automation and clear ownership outside the security team are essential. |
| I-3 | **Cloud-native, infrastructure-as-code platform.** | Strong base for configuration control; misconfiguration is still a main risk. |
| I-4 | **Legacy internal admin console ("Backoffice")** built before SSO was adopted. | Identity and access controls are inconsistent across systems. |
| I-5 | **Key-person dependency** in payout reconciliation and the bank integration. | Resilience and knowledge-transfer risk. |
| I-6 | **Strong engineering culture** (code review, CI/CD). | Change management and secure development controls are relatively mature. |
| I-7 | **Staff use of generative AI tools** to boost productivity. | Risk that confidential data leaks to unapproved services; needs clear rules and approved tools. |
| I-8 | **Investor and board focus on profitability** in 2026–27. | Security spending must be prioritised by risk. |

## 3. External issues

| # | Category | Issue | Effect on the ISMS |
|---|---|---|---|
| E-1 | Regulatory | **DPDP Act 2023** and **DPDP Rules 2025**, notified Nov 2025, with obligations phased in over the following 18 months | Consent, notice, breach notification, retention and processor obligations; see the legal register |
| E-2 | Regulatory | **CERT-In Directions (28 Apr 2022)**: report specified incidents within 6 hours, keep logs for 180 days within India, synchronise clocks to approved sources | Incident response and logging design |
| E-3 | Regulatory / contractual | RBI requirements on banks for outsourcing and IT/cyber security, passed down through the **sponsor bank** contract | Right to audit, incident notification, data localisation, ISO certification deadline |
| E-4 | Industry | **PCI DSS v4.0.1**; Fernleaf scope minimised to SAQ A through hosted fields | Integrity of payment page scripts; supplier assurance |
| E-5 | Threat landscape | Phishing and business-email-compromise against finance teams; credential theft aimed at cloud consoles; payout fraud through account takeover; ransomware | Main risk scenarios in FP-RSK-03 |
| E-6 | Market | Merchants and enterprise prospects ask for ISO 27001 certification and fill in security questionnaires | Business driver for certification |
| E-7 | Technology | Dependence on AWS, Google Workspace and a small number of payment partners | Supplier and concentration risk |
| E-8 | Environmental | **Climate change** (see section 4) | Assessed as relevant in a limited way |

## 4. Climate change (Amd 1:2024 to clause 4.1)

**Determination:** climate change **is a relevant issue**, but with **limited** effect on the ISMS.

**Rationale:**

- Fernleaf runs no data centre. Production runs in AWS `ap-south-1` with a copy in `ap-south-2`, so the physical climate risk to processing facilities is managed by the cloud provider and reduced by having two regions.
- Extreme weather in Bengaluru (urban flooding during heavy monsoon rain, heatwaves) can stop staff from reaching the office and can disrupt local power and internet. Remote-working capability (A.6.7) and laptop-based operation (A.8.1) reduce this.
- Severe weather affecting Mumbai could affect `ap-south-1` availability. This is covered by risk R-09 (regional outage) and DR planning (A.5.30).
- No interested party currently has an information-security requirement related to climate change. The sponsor bank's ESG questionnaire (2026) asks only about emissions, which is outside the ISMS.

**Action:** re-assess at the annual context review, or if the hosting or office arrangements change.

## 5. Interested parties and their requirements (clause 4.2)

The last column records whether the ISMS addresses each requirement, as clause 4.2 c) requires.

| Interested party | Relevant requirements | Addressed through the ISMS? | How |
|---|---|---|---|
| **Sponsor bank** | ISO 27001 certification by 30 Jun 2027; notify incidents within 2 hours; right to audit; data stored in India; annual VAPT; background checks for staff with production access | Yes | Certification project; FP-POL-04; A.5.20; A.6.1; A.8.8 |
| **Merchants (customers)** | Confidentiality of their data and their beneficiaries' data; 99.9% availability; breach notification under the DPA; security questionnaire responses | Yes | Risk register; A.5.30, A.8.14; FP-POL-04 |
| **Beneficiaries and merchant users (Data Principals)** | Personal data protected and processed lawfully; told about breaches; rights under DPDP | Yes | A.5.34; FP-POL-04 |
| **CERT-In** | Specified incidents reported within 6 hours; logs kept 180 days; points of contact designated | Yes | FP-POL-04; A.8.15, A.8.17; A.5.5 |
| **Data Protection Board of India** | Personal data breaches notified as the DPDP Rules require | Yes | FP-POL-04 |
| **Card payment processor** | Hosted-fields integration kept intact; PCI DSS SAQ A attested annually | Yes | A.8.26, A.8.32; supplier review |
| **Employees and contractors** | Clear policies; privacy of employee data; a safe way to report concerns | Yes | FP-POL-03; A.6.x; A.6.8 |
| **Investors and board** | Security risk reported quarterly; no serious breach; certification on schedule | Yes | Management review; steering committee reporting |
| **Certification body** | Evidence of an operating ISMS before Stage 1 and Stage 2 | Yes | Internal audit; management review |
| **Suppliers (AWS, Google, SaaS vendors)** | Compliance with their acceptable-use and shared-responsibility terms | Yes | A.5.23; supplier register |
| **Office landlord** | Compliance with building access and fire rules | Partly | A.7.1–7.2. Building fire safety is the landlord's responsibility (outside the ISMS). |
| **Tax and corporate authorities** | Retention of financial records | Partly | A.5.33 retention schedule. Financial reporting itself is outside the ISMS. |

## 6. Legal, regulatory and contractual register (summary)

The full register is kept by Legal Counsel and reviewed every six months (A.5.31).

| Ref | Source | Key security-related obligations | Controls |
|---|---|---|---|
| L-01 | Digital Personal Data Protection Act 2023 and DPDP Rules 2025 | Reasonable security safeguards; notify personal data breaches to the Board and affected Data Principals; erase data once its purpose is served; contracts with processors | A.5.34, A.5.24–5.26, A.8.10, A.5.20 |
| L-02 | CERT-In Directions under s.70B(6) IT Act (Apr 2022) | Report specified incidents within 6 hours; keep ICT logs for a rolling 180 days within India; synchronise clocks; name a point of contact | A.5.5, A.5.24, A.8.15, A.8.17 |
| L-03 | Information Technology Act 2000 (s.43A, s.72A) and SPDI Rules 2011 (until superseded by DPDP) | Reasonable security practices; protect sensitive personal data | A.5.34 |
| L-04 | Sponsor bank Master Services Agreement, Information Security Schedule | ISO 27001 by Jun 2027; notify the bank within 2 hours; right to audit; data localisation; background checks | A.5.20, A.5.35, A.6.1, A.5.24 |
| L-05 | Merchant Terms of Service and Data Processing Addendum | Confidentiality; notify breaches without undue delay; process only on instructions; flow down to sub-processors | A.5.34, A.5.20, A.5.14 |
| L-06 | PCI DSS v4.0.1 (SAQ A) | Manage payment page scripts; supplier compliance; annual self-assessment | A.8.26, A.5.19 |
| L-07 | Companies Act 2013 and tax law | Retain books of account and records | A.5.33 |
| L-08 | Copyright Act 1957 and software licence terms | Use licensed software; comply with open-source licences | A.5.32 |

## 7. ISMS processes and their interactions (clause 4.4)

| Process | Owner | Key inputs | Key outputs | Related clauses |
|---|---|---|---|---|
| Context and scope management | CISO | Business strategy, legal register, interested-party feedback | FP-ISMS-01, FP-ISMS-02 | 4.1–4.3 |
| Risk management | CISO, with risk owners | Asset inventory, threat intelligence, incidents, audit results | Risk register, treatment plan, SoA | 6.1, 8.2, 8.3 |
| Policy and document management | GRC Analyst | Risk treatment, legal register | Approved policies, document register | 5.2, 7.5 |
| Competence and awareness | Head of People, with CISO | Role requirements, incidents | Training records, awareness campaigns | 7.2, 7.3 |
| Operations (security controls) | Control owners named in the SoA | Policies, procedures | Control records, logs, tickets | 8.1 |
| Incident management | CISO | Alerts, reports | Incident records, post-incident reviews | A.5.24–5.28 |
| Supplier management | CFO (process), CISO (security requirements) | Purchase requests | Supplier register, assessments, contracts | A.5.19–5.23 |
| Performance evaluation | CISO | Metrics, audit results | Objective dashboards, audit reports | 9.1, 9.2 |
| Management review | CEO | Clause 9.3.2 inputs | Decisions, actions, resource changes | 9.3 |
| Improvement | CISO | Nonconformities, opportunities for improvement | Corrective action log, lessons learned | 10.1, 10.2 |

```mermaid
flowchart TD
    CTX[Context & scope] --> RISK[Risk management]
    RISK --> POL[Policies & documents]
    RISK --> OPS[Operational controls]
    POL --> OPS
    OPS --> INC[Incident management]
    OPS --> SUP[Supplier management]
    OPS --> PERF[Performance evaluation<br/>metrics + internal audit]
    INC --> IMP[Improvement]
    PERF --> MR[Management review]
    PERF --> IMP
    MR --> CTX
    IMP --> RISK
```
