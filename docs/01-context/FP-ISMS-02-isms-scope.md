# FP-ISMS-02: ISMS Scope Statement

| Document control | |
|---|---|
| Document ID | FP-ISMS-02 |
| Version | 1.0 |
| Classification | Internal (the scope statement in section 2 may be shared externally) |
| Owner | CISO |
| Approved by | CEO, on behalf of the ISMS Steering Committee |
| Approval date | 2026-03-20 |
| Next review | 2027-03-31 |
| ISO/IEC 27001:2022 | Clause 4.3 |

---

## 1. Basis for the scope

The scope was set by considering:

- the **external and internal issues** in FP-ISMS-01, sections 2–4;
- the **requirements of interested parties** in FP-ISMS-01, section 5, above all the sponsor bank's requirement to certify the platform that processes its customers' payments;
- the **interfaces and dependencies** between Fernleaf's activities and those of other organisations (section 5 below).

## 2. Scope statement

> The Information Security Management System of **Fernleaf Payments Pvt. Ltd.** covers the people, processes, information and technology used to **design, develop, operate and support the Fernleaf Payouts platform** (payout, collection and reconciliation services for business customers). This includes the supporting corporate functions of information technology, human resources, finance and procurement, legal and risk operations. It is delivered from the **Bengaluru head office** and by **remote staff located in India**, using cloud infrastructure hosted in **AWS ap-south-1 (Mumbai) and ap-south-2 (Hyderabad)**, in accordance with the **Statement of Applicability FP-SOA-01, current version**.

## 3. Boundaries

| Dimension | In scope |
|---|---|
| **Organisational** | All Fernleaf employees and individual contractors (~140), all departments |
| **Physical** | Bengaluru head office (one leased floor, including the network communications cupboard). Remote working locations in India, to the extent covered by A.6.7 and the AUP. |
| **Logical / technical** | AWS Organization (production, staging, development, security/logging and DR accounts); GitHub organisation; Google Workspace tenant; Backoffice admin console; corporate SaaS (HRMS, ticketing, Jira, Confluence, Slack); company-managed endpoints; office network |
| **Information** | Merchant KYC, beneficiary data, transaction and settlement data, merchant user accounts, employee data, source code, credentials and keys, security logs |
| **Processes** | Product development and change management, platform operations, customer onboarding (KYC), payout operations and fraud monitoring, customer support, joiner-mover-leaver, procurement, incident management |

## 4. Exclusions from scope

| Excluded | Justification | Interface control |
|---|---|---|
| **Marketing website** (www) and its content management system | Built and hosted by a third-party agency on a separate hosting platform. Holds no customer, transaction or personal data beyond a contact form, which feeds the CRM. Not technically connected to the platform. | The domain's DNS is managed inside scope (A.8.20). The contact form processor is listed in the supplier register (A.5.19). |
| **Fernleaf Foundation CSR activities** | A separate initiative that processes no Fernleaf customer data | None needed |

These exclusions do not affect Fernleaf's ability to protect the information within scope, because neither excluded item processes in-scope information or connects to in-scope systems.

## 5. Interfaces and dependencies

| External party / service | What it provides | Security responsibility |
|---|---|---|
| **AWS** | IaaS/PaaS hosting | Shared responsibility: AWS secures the physical data centres and hypervisor; Fernleaf secures configuration, identity, data and applications. Assurance from AWS ISO 27001 and SOC 2 reports (A.5.23). |
| **Google Workspace** | Email, documents, identity provider | Shared responsibility; tenant configuration in scope |
| **Sponsor bank** | Settlement of payouts (UPI, IMPS, NEFT) | Interface over mutually authenticated TLS APIs and SFTP; the bank's own systems are out of scope |
| **Card payment processor** | Card acceptance (hosted fields) | Processor holds PCI DSS Level 1 AOC; Fernleaf keeps the integration intact |
| **KYC verification provider** | Business and identity document verification | Tier 1 supplier (FP-POL-05) |
| **SMS / WhatsApp notification gateway** | OTPs and transaction alerts | Tier 1 supplier |
| **Background verification provider** | Pre-employment screening | Tier 2 supplier |
| **Office landlord** | Building perimeter, reception, fire safety, power | Physical controls partly inherited (A.7.1, A.7.5, A.7.11) |

## 6. Related documents

- FP-ISMS-01 Context of the Organisation
- FP-RSK-02 Information Asset Inventory
- FP-SOA-01 Statement of Applicability
