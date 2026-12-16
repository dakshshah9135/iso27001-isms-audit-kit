# FP-RSK-04: Risk Treatment Plan and Risk Acceptance Record

| Document control | |
|---|---|
| Document ID | FP-RSK-04 |
| Version | 1.2 |
| Classification | Confidential |
| Owner | CISO |
| Approved by | Risk owners (below); ISMS Steering Committee |
| Approval date | 2026-12-10 |
| Next review | 2027-03-31 (quarterly) |
| ISO/IEC 27001:2022 | Clauses 6.1.3 e)–f), 8.3 |

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-14 | First treatment plan; acceptance by risk owners at Steering Committee |
| 1.1 | 2026-09-24 | Quarterly review: R-10, R-12, R-14, R-20 marked Implemented |
| 1.2 | 2026-12-10 | Post-audit review (IA-2026-01): R-02 and R-08 re-planned after missed dates; links to corrective actions added |

---

## 1. Summary

The source of truth is the risk register, [FP-RSK-03](FP-RSK-03-risk-register.csv). This plan summarises it for approval.

| | Low | Medium | High | Critical | Total |
|---|---|---|---|---|---|
| **Current risk** (existing controls) | 1 | 6 | 13 | 0 | 20 |
| **Target residual risk** (after treatment) | 5 | 15 | 0 | 0 | 20 |

- No risk is rated Critical.
- All 13 High risks are being treated (option: Modify). Once treatment is complete, none stays above Medium.
- Two risks are **retained** without further treatment because they already fall within appetite: R-17 (DDoS, Medium) and R-19 (physical intrusion, Low).
- Treatment status: **4 Implemented**, **12 In progress**, **2 Planned**, **2 Accepted (retained)**.

## 2. Treatment actions

Dates are target completion dates. "CA" refers to corrective actions in the NC log ([FP-AUD-04](../05-internal-audit/FP-AUD-04-nonconformity-corrective-action-log.csv)) that also move the risk treatment forward.

| Risk | Current → Target | Key actions | Annex A | Owner | Due | Status |
|---|---|---|---|---|---|---|
| R-01 Privileged cloud credential theft | 15 H → 8 M | FIDO2 keys for privileged users (60% done); just-in-time production elevation; 24×7 GuardDuty paging | 5.15, 5.17, 8.2, 8.5, 8.16, 8.18 | CTO | 2027-03-31 | In progress |
| R-02 Stale or excessive access | 16 H → 8 M | Federate Backoffice to SSO with SCIM; automated quarterly review campaigns (CA for NC-02) | 5.16, 5.18, 6.5, 8.2 | CISO | 2027-01-15 *(was 2026-09-30)* | In progress |
| R-03 Unpatched internet-facing services | 16 H → 8 M | Automated SLA tracking; owner for base images; monthly rebuilds (CA for NC-03) | 5.7, 8.8, 8.9, 8.20, 8.29 | Head of SRE | 2027-02-28 | In progress |
| R-04 Unrecoverable data destruction | 10 H → 4 L | Immutable cross-region backups (done); quarterly restore tests (1 of 4 done) | 5.30, 8.7, 8.13, 8.14 | Head of SRE | 2027-03-31 | In progress |
| R-05 Payout fraud via account takeover | 16 H → 9 M | Mandatory IP allowlist/mTLS for payout API; beneficiary cooling-off; maker-checker | 5.14, 8.5, 8.16, 8.26 | Head of Risk Ops | 2027-03-31 | In progress |
| R-06 Application access-control flaw | 15 H → 8 M | Authorisation test suite; DAST; field-level encryption (done) | 5.34, 8.3, 8.24–8.26, 8.28, 8.29 | Head of Engineering | 2027-03-31 | In progress |
| R-07 CERT-In obligations missed | 12 H → 6 M | Runbook reporting step (done); 180-day retention enforced (CA for NC-04) | 5.5, 5.24, 5.26, 5.31, 8.15, 8.17 | CISO | 2027-01-31 | In progress |
| R-08 Critical supplier failure | 12 H → 8 M | Supplier register; procurement security gate; Tier 1 due diligence; contract addenda (CA for NC-01) | 5.19–5.23 | CFO | 2027-01-31 *(was 2026-08-31)* | In progress |
| R-09 Regional cloud outage | 8 M → 6 M | Annual DR failover exercise; runbook | 5.29, 5.30, 8.6, 8.14 | CTO | 2027-03-31 | In progress |
| R-10 Secrets in source code | 12 H → 4 L | Push protection; Secrets Manager; rotation runbook | 5.17, 8.4, 8.24, 8.28 | Head of Engineering | 2026-06-30 | Implemented |
| R-11 Business email compromise | 12 H → 6 M | Training and phishing simulations (CA for NC-05); call-back verification | 5.14, 6.3, 8.7, 8.23 | CFO | 2027-01-31 | In progress |
| R-12 Lost or stolen laptop | 9 M → 3 L | 100% MDM, encryption, remote wipe, USB block | 7.9, 7.10, 8.1, 8.24 | Head of IT | 2026-07-31 | Implemented |
| R-13 Insider misuse of customer data | 8 M → 6 M | Role redesign with masking; data-access audit log; monthly review | 5.3, 5.15, 6.4, 8.3, 8.15 | Head of Customer Support | 2027-03-31 | In progress |
| R-14 Faulty change to production | 12 H → 6 M | Branch protection; CI-only deploys; migration approval | 8.19, 8.25, 8.31, 8.32 | Head of Engineering | 2026-08-31 | Implemented |
| R-15 Production data in non-production | 9 M → 3 L | Synthetic data generator; masking pipeline; purge legacy snapshots | 8.11, 8.31, 8.33 | Head of Engineering | 2027-06-30 | Planned |
| R-16 Leakage via SaaS or generative AI | 12 H → 6 M | AUP rules (done); approved enterprise AI tool; DLP; SaaS discovery (OFI-05) | 5.9, 5.10, 5.23, 6.3, 8.12 | CISO | 2027-02-28 | In progress |
| R-17 DDoS | 6 M → 6 M | **Retain**; review if attack frequency rises | 8.6, 8.20, 8.21 | Head of SRE | — | Accepted |
| R-18 Key-person dependency | 9 M → 6 M | Document reconciliation and bank integration procedures; cross-train two engineers | 5.2, 5.37 | CTO | 2027-04-30 | Planned |
| R-19 Office intrusion or theft | 4 L → 4 L | **Retain**; no production data on premises | 7.1, 7.2, 7.4 | Head of People | — | Accepted |
| R-20 Public KYC document exposure | 10 H → 5 M | SCP locks Block Public Access; CSPM alerts; bucket classification tags | 5.12, 5.23, 8.9, 8.12, 8.16 | Head of SRE | 2026-09-30 | Implemented |

## 3. Resources

The Steering Committee approved the following on 2026-05-14 (management review input 9.3.2):

| Item | Purpose | Risks |
|---|---|---|
| FIDO2 security keys (×60) | Phishing-resistant MFA | R-01 |
| CSPM and SIEM subscriptions | Configuration and monitoring | R-03, R-20 |
| Learning management system licence | Awareness tracking | R-11, R-16 |
| Enterprise generative AI licence | Approved alternative to public AI tools | R-16 |
| 0.5 FTE Platform engineer | Vulnerability SLA and base images | R-03 |
| External DR exercise facilitation | Failover test | R-09 |

## 4. Residual risk acceptance

Following FP-RSK-01 section 7, the risk owners below accept the **target residual risk** once the planned actions are complete. For risks still in progress, the current risk is tolerated in the meantime, subject to monthly Steering Committee monitoring of the risks rated High.

| Risk | Target rating | Accepted by | Date | Next review |
|---|---|---|---|---|
| R-01, R-09, R-18 | Medium | CTO + CISO | 2026-12-10 | 2027-06-10 |
| R-02, R-07, R-16 | Medium | CISO (risk owner); co-signed by CTO for independence | 2026-12-10 | 2027-06-10 |
| R-03, R-17, R-20 | Medium | Head of SRE + CISO | 2026-12-10 | 2027-06-10 |
| R-05 | Medium | Head of Risk Operations + CISO | 2026-12-10 | 2027-06-10 |
| R-06, R-14 | Medium | Head of Engineering + CISO | 2026-12-10 | 2027-06-10 |
| R-08, R-11 | Medium | CFO + CISO | 2026-12-10 | 2027-06-10 |
| R-13 | Medium | Head of Customer Support + CISO | 2026-12-10 | 2027-06-10 |
| R-04 | Low | Head of SRE | 2026-12-10 | 2027-12-10 |
| R-10, R-15 | Low | Head of Engineering | 2026-12-10 | 2027-12-10 |
| R-12 | Low | Head of IT | 2026-12-10 | 2027-12-10 |
| R-19 | Low | Head of People | 2026-12-10 | 2027-12-10 |

> **Note on R-02, R-07, R-16:** the CISO owns these risks and is also the person who would normally co-approve Medium risks. To keep approval independent, the CTO co-signs instead.

## 5. Monitoring

- Progress is reported at the monthly ISMS Steering Committee meeting.
- Risks that are overdue or re-planned (R-02, R-08 in this cycle) are escalated to the CEO and recorded as management review inputs.
- Each treatment action is checked for effectiveness at the next quarterly review. It counts as effective only when the control's evidence (SoA `evidence_reference`) shows it is operating, not just designed.
