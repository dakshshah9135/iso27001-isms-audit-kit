# FP-SOA-01: Statement of Applicability (summary)

| Document control | |
|---|---|
| Document ID | FP-SOA-01 |
| Version | 1.3 |
| Classification | Confidential (may be shared with the certification body and the sponsor bank under NDA) |
| Owner | CISO |
| Approved by | CEO |
| Approval date | 2026-12-10 |
| Next review | 2027-03-31, and after any change to the risk treatment plan |
| ISO/IEC 27001:2022 | Clause 6.1.3 d) |

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-14 | First issue against ISO/IEC 27001:2022 Annex A |
| 1.1 | 2026-07-02 | Owners updated after re-organisation |
| 1.2 | 2026-09-30 | Statuses updated after quarterly risk review |
| 1.3 | 2026-12-10 | **Statuses corrected after internal audit IA-2026-01.** A.5.19 and A.5.20 changed from Implemented to Partially implemented (NC-01); A.5.18, A.8.2, A.8.8, A.8.15 and A.6.3 annotated with findings. New rule: no control may be marked Implemented without an evidence reference. |

---

## How to read the SoA

The full SoA is the CSV file [`FP-SOA-01-statement-of-applicability.csv`](FP-SOA-01-statement-of-applicability.csv). It covers all **93 controls** of ISO/IEC 27001:2022 Annex A. The columns are:

| Column | Content |
|---|---|
| `control_id`, `control_title`, `theme` | Annex A reference (number and title only; the control text is not reproduced) |
| `applicable` | Yes / No |
| `inclusion_reasons` | **RT** risk treatment · **LR** legal/regulatory · **CO** contractual · **BP** business need / good practice |
| `justification` | Why the control is included, or the reason for excluding it |
| `linked_risks` | Risks in FP-RSK-03 that this control treats. Generated from the risk register, so the two always match. |
| `implementation_status` | Implemented · Partially implemented · Planned · Not applicable |
| `implementation_summary`, `evidence_reference` | How the control is met and where the evidence is |
| `control_owner` | Role accountable for the control operating |

## Overview

| Theme | Controls | Implemented | Partially | Planned | Not applicable |
|---|---|---|---|---|---|
| 5 Organizational | 37 | 22 | 14 | 1 | 0 |
| 6 People | 8 | 6 | 2 | 0 | 0 |
| 7 Physical | 14 | 14 | 0 | 0 | 0 |
| 8 Technological | 34 | 22 | 9 | 2 | 1 |
| **Total** | **93** | **64 (69%)** | **25 (27%)** | **3 (3%)** | **1 (1%)** |

**92 of 93 controls are applicable.** 61 of these are included at least partly for risk treatment. The rest are included for legal, contractual or good-practice reasons. All Physical controls are applicable even though there is no data centre: they protect the office, endpoints and network equipment, and controls at the hosting sites are inherited from AWS (assurance via its ISO 27001 and SOC 2 reports).

## Exclusion

| Control | Justification |
|---|---|
| **A.8.30 Outsourced development** | Fernleaf does not outsource system development. All development is done by employees and individual contractors working under Fernleaf terms, on Fernleaf-managed devices and repositories, under the Fernleaf SDLC. The agency-built marketing website is outside the ISMS scope (FP-ISMS-02). *To be re-assessed before any outsourced mobile app contract (IA-2026-01 OFI-02).* |

## Controls not yet fully implemented

These are the open items that the certification auditor is most likely to probe. Each has an owner and a date in the risk treatment plan or the NC log.

| Control | Status | Gap | Tracked in |
|---|---|---|---|
| A.5.7 Threat intelligence | Partial | Informal gathering; no triage process | OFI-01 |
| A.5.9 Inventory of assets | Partial | SaaS discovery gaps | OFI-05, R-16 |
| A.5.13 Labelling | Partial | Legacy files not labelled | — (low priority) |
| A.5.14 Information transfer | Partial | Payout reports still emailed to some merchants | R-05, R-11, INC-2026-014 |
| A.5.16 Identity management | Partial | Backoffice not on SSO | NC-02, R-02 |
| A.5.18 Access rights | Partial | Q3 review missed | NC-02, R-02 |
| A.5.19 Supplier relationships | Partial | Due diligence not done for most Tier 1 suppliers | **NC-01 (Major)**, R-08 |
| A.5.20 Supplier agreements | Partial | Security clauses missing in 2 contracts | **NC-01 (Major)**, R-08 |
| A.5.21 ICT supply chain | Partial | No SBOM; no flow-down to sub-processors | R-08 |
| A.5.22 Supplier monitoring | Planned | First annual review cycle Q1 2027 | NC-01, R-08 |
| A.5.23 Cloud services | Partial | No exit strategy for critical cloud services | R-08, R-16, R-20 |
| A.5.27 Learning from incidents | Partial | Post-incident review not done | NC-06 |
| A.5.30 ICT readiness for BC | Partial | Failover never exercised | R-04, R-09 |
| A.5.34 Privacy and PII | Partial | Phased DPDP Rules obligations | R-06 |
| A.5.37 Documented operating procedures | Partial | Reconciliation procedure undocumented | R-18 |
| A.6.3 Awareness and training | Partial | 82% completion | NC-05 |
| A.6.5 Responsibilities after termination | Partial | Late Backoffice deprovisioning | NC-02 |
| A.8.2 Privileged access rights | Partial | FIDO2 rollout; Backoffice admin review | NC-02, R-01 |
| A.8.3 Information access restriction | Partial | Masking in support views | R-06, R-13 |
| A.8.5 Secure authentication | Partial | FIDO2 rollout 60% | R-01, R-05 |
| A.8.8 Technical vulnerabilities | Partial | SLA breaches | NC-03, R-03 |
| A.8.10 Information deletion | Partial | Automated KYC deletion not built | — (DPDP, LR) |
| A.8.11 Data masking | Planned | — | R-15 |
| A.8.12 Data leakage prevention | Partial | Controls for AI tools | R-16, R-20 |
| A.8.15 Logging | Partial | Retention fixed; verification pending | NC-04, R-07 |
| A.8.26 Application security requirements | Partial | Payout API hardening | R-05, R-06 |
| A.8.29 Security testing | Partial | DAST not yet in place | R-03, R-06 |
| A.8.33 Test information | Planned | — | R-15 |

## Approval

| Role | Decision | Date |
|---|---|---|
| CISO | Prepared and reviewed | 2026-12-09 |
| CEO | Approved | 2026-12-10 |
