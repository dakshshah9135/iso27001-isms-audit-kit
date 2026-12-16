# Company profile: Fernleaf Payments Pvt. Ltd. (fictional)

> This page is background for the scenario. It is **not** a controlled ISMS document. Fernleaf Payments is fictional; any resemblance to a real company is coincidental.

## At a glance

| Item | Detail |
|---|---|
| Legal entity | Fernleaf Payments Pvt. Ltd. (private limited company, India) |
| Founded | 2021 |
| Head office | Leased floor in a multi-tenant office building, Bengaluru, Karnataka |
| Staff | ~140 (hybrid: office 2–3 days a week, otherwise remote within India) |
| Customers | ~1,800 SME merchants (manufacturers, distributors, marketplaces) |
| Volume | ~2.1 million payout and collection transactions a month |
| Funding | Series A (2024) |

## What Fernleaf does

**Fernleaf Payouts** is a B2B platform that lets SMEs:

1. **Pay vendors and contractors in bulk.** Merchants upload or send payout instructions by API. Fernleaf validates them, screens them against fraud rules, and sends them to a **partner sponsor bank** over UPI, IMPS or NEFT.
2. **Collect payments** through UPI and payment links. Card payments go through a **PCI DSS Level 1 third-party processor** using hosted payment fields, so card numbers never touch Fernleaf systems (PCI DSS SAQ A scope).
3. **Reconcile.** Fernleaf matches bank settlement files against payout instructions and shows the results in a merchant dashboard.

Fernleaf is a **technology service provider to the sponsor bank**. It does not hold an RBI licence itself. The bank's regulatory obligations reach Fernleaf through the bank's outsourcing and IT security contract schedule, which includes the right to audit and a requirement for **ISO/IEC 27001 certification by 30 June 2027**.

## Data handled

| Data | Examples | Classification |
|---|---|---|
| Merchant KYC | Business PAN, GSTIN, incorporation documents, director identity documents | Restricted |
| Beneficiary data | Vendor names, bank account numbers, IFSC codes, UPI IDs, phone numbers | Restricted |
| Transaction data | Payout instructions, statuses, settlement files, reconciliation reports | Confidential |
| Merchant user accounts | Names, work emails, phone numbers, login and audit trails | Confidential |
| Employee data | HR records, payroll, background verification results | Confidential |

Under the **DPDP Act 2023**, Fernleaf is a **Data Fiduciary** for merchant users' and employees' personal data. For beneficiary data it is a **Data Processor**, acting for its merchants.

## Technology

| Layer | Technology (illustrative) |
|---|---|
| Cloud | AWS. Production in `ap-south-1` (Mumbai); DR and backup copies in `ap-south-2` (Hyderabad). Separate AWS accounts for production, staging, development, security/logging and DR under AWS Organizations. |
| Platform | Containerised microservices on Amazon EKS; PostgreSQL on Amazon RDS (Multi-AZ); Amazon S3 for documents; AWS KMS and Secrets Manager |
| Edge | Amazon CloudFront, AWS WAF, AWS Shield Standard |
| Identity | Google Workspace as identity provider (SSO) for staff SaaS and AWS IAM Identity Center. Internal "Backoffice" admin console uses its own local accounts (see audit finding NC-02). |
| Engineering | GitHub (source code, Actions CI/CD), Terraform, Jira, Confluence |
| Corporate | Google Workspace, Slack, a SaaS HRMS, a SaaS customer-support ticketing tool |
| Endpoints | Company-issued macOS and Windows laptops, managed by MDM, with full-disk encryption and an EDR agent |
| Security tooling | Cloud SIEM, Amazon GuardDuty, cloud security posture management (CSPM), container image and dependency scanning, secret scanning |

## Organisation (roles used throughout the kit)

```
CEO (top management)
├── CTO
│   ├── Head of Engineering (≈45 engineers)
│   ├── Head of SRE / Platform (≈8)
│   └── Head of IT (corporate IT, endpoints)
├── CISO (security team: 2 security engineers, 1 GRC analyst)
├── CFO (finance, procurement)
├── Head of Risk Operations (fraud & payment operations, ≈18)
├── Head of Customer Support (≈12)
├── Head of Product
├── Head of People (HR, admin/office management)
├── Legal Counsel
└── Privacy Lead (part-time role held within Legal)
```

The **ISMS Steering Committee** is the CEO (chair), CTO, CISO, CFO, Head of Risk Operations, Head of People and Legal Counsel. It meets monthly.

## ISMS timeline

| Date | Milestone |
|---|---|
| Jan 2026 | ISMS project started; CISO appointed as ISMS lead |
| Mar 2026 | Context and scope approved (FP-ISMS-01, FP-ISMS-02 v1.0) |
| Apr–May 2026 | First risk assessment; SoA v1.0; core policies approved |
| Aug 2026 | Annual third-party penetration test |
| Sep 2026 | Risk register review; SoA v1.2 |
| 9–13 Nov 2026 | First internal audit (IA-2026-01) |
| 20 Nov 2026 | Internal audit report issued |
| 8 Dec 2026 | First management review |
| Dec 2026 | SoA v1.3 and risk register updated after the audit |
| Feb 2027 (planned) | Stage 1 certification audit |
| Apr 2027 (planned) | Stage 2 certification audit |
