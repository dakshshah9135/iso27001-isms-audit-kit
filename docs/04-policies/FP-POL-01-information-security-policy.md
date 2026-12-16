# FP-POL-01: Information Security Policy

| Document control | |
|---|---|
| Document ID | FP-POL-01 |
| Version | 1.0 |
| Classification | Internal (may be shared with customers on request) |
| Owner | CISO |
| Approved by | CEO |
| Approval date | 2026-05-14 |
| Next review | 2027-05-14 |
| ISO/IEC 27001:2022 | Clauses 5.1, 5.2, 5.3, 6.2. Annex A 5.1, 5.2, 5.4 |

---

## 1. Statement of commitment

Fernleaf Payments moves money for thousands of businesses and the people they pay. Our customers, our sponsor bank and our regulators trust us to keep that money and the data behind it safe. Information security is therefore part of how we run the business, not an add-on.

As CEO, I commit Fernleaf to:

- setting information security objectives that support our business strategy and reviewing them at least once a year;
- meeting the security requirements of our customers, partners, regulators and the law;
- giving the ISMS the people, budget and tools it needs;
- **continually improving** the ISMS, based on risk, incidents, audits and feedback.

*Signed: Chief Executive Officer, 14 May 2026*

## 2. Purpose and scope

This policy sets out Fernleaf's direction and principles for information security and the framework for its information security objectives. It applies to:

- all employees, contractors, interns and third parties with access to Fernleaf information or systems;
- all information and systems within the ISMS scope (FP-ISMS-02), wherever they are located.

## 3. Information security principles

1. **Risk-based.** We protect information in proportion to its value and the risks it faces, using the method in FP-RSK-01.
2. **Least privilege and need-to-know.** People and systems get only the access they need, for only as long as they need it.
3. **Secure by design.** Security and privacy requirements are part of product and architecture decisions from the start.
4. **Defence in depth.** No single control should be the only thing protecting important data.
5. **Accountability.** Every information asset, risk and control has a named owner.
6. **Transparency.** We report incidents promptly, internally and externally, and we learn from them without blame.
7. **Compliance.** We meet our legal, regulatory and contractual obligations (FP-ISMS-01, section 6).

## 4. Information security objectives (clause 6.2)

| # | Objective | Measure and target | Owner | How we will achieve it | Reporting |
|---|---|---|---|---|---|
| O1 | Keep access appropriate | 100% of quarterly production and Backoffice access reviews completed within 15 days of quarter end | CISO | Automated review campaigns; SSO federation (R-02) | Quarterly |
| O2 | Close critical vulnerabilities quickly | ≥ 95% of critical vulnerabilities fixed within 15 days, or covered by an approved exception | Head of SRE | SLA dashboard; owned base images (R-03) | Quarterly |
| O3 | Build a security-aware workforce | 100% of staff complete annual awareness training within 30 days of assignment; phishing simulation click rate < 5% | CISO | LMS with escalation; quarterly simulations (R-11) | Quarterly |
| O4 | Be able to recover | Quarterly restore test meets RTO 4 h and RPO 15 min | Head of SRE | Immutable backups; restore runbook (R-04) | Quarterly |
| O5 | Meet regulatory reporting duties | 100% of CERT-In reportable incidents reported within 6 hours | CISO | Incident runbook; on-call (R-07) | Per incident; quarterly |
| O6 | Manage supplier risk | 100% of Tier 1 suppliers assessed before contract and every year after | CFO | Procurement security gate (R-08) | Quarterly |
| O7 | Earn certification | ISO/IEC 27001 certification achieved by 30 June 2027 | CEO | Certification project plan | Monthly |

Progress against these objectives is a standing agenda item for the ISMS Steering Committee and an input to management review.

## 5. Policy framework

This policy sits at the top of a hierarchy of documents:

| Level | Documents | Approved by |
|---|---|---|
| Policy | FP-POL-01 Information Security Policy (this document) | CEO |
| Topic-specific policies | FP-POL-02 Access Control · FP-POL-03 Acceptable Use · FP-POL-04 Incident Management · FP-POL-05 Supplier Security | CISO, ratified by Steering Committee |
| Standards and procedures | e.g. Cryptography Standard, Logging Standard, Secure SDLC Standard, Vulnerability Management Standard, runbooks | Control owner, with CISO review |
| Records | Logs, tickets, review evidence, training records | n/a |

All documents are controlled under the document register (clause 7.5).

## 6. Roles and responsibilities

| Role | Responsibilities |
|---|---|
| **CEO (top management)** | Owns this policy; chairs the ISMS Steering Committee; provides resources; leads management review; accepts High risks where justified |
| **ISMS Steering Committee** | Oversees the ISMS; approves the risk treatment plan and topic-specific policies; monitors objectives |
| **CISO** | Leads the ISMS; maintains the risk register and SoA; reports ISMS performance to top management (clause 5.3 b); leads incident response |
| **Risk owners** | Approve risk treatment and accept residual risk for their risks |
| **Control owners** | Implement and operate controls; keep evidence; carry out quarterly self-checks |
| **Managers** | Make sure their teams understand and follow policies and complete training |
| **All staff** | Follow policies; protect the information they handle; report events and weaknesses promptly |
| **Internal auditor** | Independently assesses conformity and effectiveness (clause 9.2) |

## 7. Compliance and exceptions

- Compliance is checked through control self-checks, monitoring, internal audit and independent review.
- Breaches of policy may lead to disciplinary action under the HR disciplinary policy (A.6.4).
- **Exceptions** must be requested in the exceptions register, explaining the business reason and compensating controls. The CISO approves them for up to 12 months. Exceptions that create High risk also need risk owner and CEO approval.

## 8. Communication and review

- This policy is published on the intranet, included in onboarding, and acknowledged by all staff every year.
- A summary is available to customers and interested parties on request.
- It is reviewed at least once a year, and after significant changes to the business, the threat landscape or legal requirements.
