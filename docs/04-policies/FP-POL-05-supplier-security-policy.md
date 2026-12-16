# FP-POL-05: Supplier Security Policy

| Document control | |
|---|---|
| Document ID | FP-POL-05 |
| Version | 1.1 |
| Classification | Internal |
| Owner | CISO (policy); CFO (process owner) |
| Approved by | CISO; ratified by ISMS Steering Committee |
| Approval date | 2026-12-08 |
| Next review | 2027-02-28 (brought forward: effectiveness check for NC-01) |
| ISO/IEC 27001:2022 Annex A | 5.19, 5.20, 5.21, 5.22, 5.23 |

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-14 | First issue |
| 1.1 | 2026-12-08 | CFO named as process owner; tiering made mandatory before any PO or sign-up, including expensed tools (corrective action for IA-2026-01 NC-01 and OFI-05) |

---

## 1. Purpose

To make sure information security risks from suppliers, including cloud and SaaS providers, are identified, agreed in contracts, and monitored for the whole life of the relationship.

## 2. Scope

Any third party that accesses, processes, stores or transmits Fernleaf information, or provides a service the platform depends on. This includes free tools and tools paid by expense claim.

## 3. Supplier tiering

Every supplier is given a tier **before** a purchase order, contract or sign-up.

| Tier | Criteria | Examples |
|---|---|---|
| **Tier 1 (Critical)** | Processes Restricted data, **or** an outage would stop payouts or collections | AWS, Google Workspace, KYC verification provider, SMS/WhatsApp gateway, card processor, SIEM provider |
| **Tier 2 (Important)** | Processes Confidential data or personal data, **or** has privileged access to Fernleaf systems | HRMS, ticketing tool, background verification provider, penetration testing firm |
| **Tier 3 (Low)** | Internal or Public data only, with no system access | Diagramming tool, office supplies, event venues |

## 4. Due diligence before contract

| Requirement | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Entry in supplier register with owner and tier | ✔ | ✔ | ✔ |
| Independent assurance reviewed (ISO 27001 certificate **with scope checked**, or SOC 2 Type II report) | ✔ | ✔ (or questionnaire) | — |
| Security questionnaire (Fernleaf standard, ~40 questions) | ✔ | ✔ if no assurance report | — |
| Data location confirmed (India, where the contract or law requires) | ✔ | ✔ | — |
| Privacy review (DPDP processor obligations) | ✔ if personal data | ✔ if personal data | — |
| Exit plan (data return, deletion, alternative supplier) | ✔ | — | — |
| **CISO sign-off** | ✔ | ✔ | — |

Findings are rated using FP-RSK-01. A supplier with an unresolved High risk may be approved only through risk acceptance under FP-RSK-01, section 7.

## 5. Contract requirements (A.5.20)

Tier 1 and Tier 2 contracts must include the Fernleaf **Information Security Schedule** and, where personal data is processed, the **Data Processing Addendum**. Together these cover:

- confidentiality obligations, and processing only on Fernleaf's documented instructions;
- minimum security controls (access control, encryption, logging, vulnerability management, staff screening);
- **incident notification to Fernleaf within 24 hours**, or sooner where Fernleaf's own deadlines require it (2 hours for incidents affecting payout services);
- data localisation where required, and approval of sub-processors with obligations flowed down to them (A.5.21);
- Fernleaf's right to audit or receive assurance reports, as also required by the sponsor bank;
- return and certified deletion of data at the end of the contract;
- business continuity commitments that support Fernleaf's RTO and RPO.

## 6. Cloud services (A.5.23)

- Cloud services are recorded in the cloud service register with the **shared-responsibility split** documented.
- Fernleaf-side configuration of cloud services must meet Fernleaf's standards (e.g. SSO, MFA, logging, data region).
- Tier 1 cloud services need a documented **exit strategy**.

## 7. Monitoring and review (A.5.22)

| Activity | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Review of assurance reports and security posture | Every year | Every 2 years | — |
| Performance and incident review with the supplier | Every quarter | Every year | — |
| Review of the supplier's significant changes (new sub-processor, new data location, acquisition) | When notified | When notified | — |

## 8. Offboarding

When a relationship ends: remove all supplier access, recover or securely delete data (with a deletion certificate for Tier 1 and 2), revoke shared credentials and keys, and update the register.

## 9. Responsibilities

| Role | Responsibility |
|---|---|
| **CFO (process owner)** | Makes sure no supplier is engaged without tiering and the due diligence required for its tier; owns the supplier register |
| **Business owner** | Requests the supplier, completes tiering, owns the relationship |
| **CISO** | Defines requirements; reviews and signs off Tier 1 and 2 security due diligence |
| **Legal Counsel** | Makes sure the security schedule and DPA are included in contracts |
| **Privacy Lead** | Reviews personal data processing |
