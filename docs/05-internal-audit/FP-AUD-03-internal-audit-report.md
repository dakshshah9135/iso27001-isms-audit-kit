# FP-AUD-03: Internal Audit Report, IA-2026-01

| Document control | |
|---|---|
| Document ID | FP-AUD-03 |
| Version | 1.0 (final) |
| Classification | Confidential |
| Prepared by | Lead Auditor (contracted internal auditor); Co-Auditor (Finance Analyst) |
| Distribution | CEO, ISMS Steering Committee, CISO, auditees |
| Draft issued | 2026-11-18 |
| Final issued | 2026-11-20 |
| ISO/IEC 27001:2022 | Clause 9.2.2 c) |

---

## 1. Executive summary

Fernleaf Payments asked for a full-system internal audit of its ISMS against ISO/IEC 27001:2022 ahead of the Stage 1 certification audit planned for February 2027. The audit took place from 9 to 13 November 2026 under plan FP-AUD-01.

**Overall conclusion:** the ISMS is **established and largely implemented**. Leadership commitment is clear, the risk methodology is sound and gives repeatable results, and the technical controls in change management, backup, endpoint security and incident response are **mature for an organisation of this size and age**. The audit found **1 major and 7 minor nonconformities** and **6 opportunities for improvement**.

The **major nonconformity (NC-01, supplier security)** is a systemic gap. A policy was approved but the process was never put into operation, and the SoA recorded the controls as implemented. **Fernleaf should not proceed to Stage 1 until NC-01 has been corrected and verified.** The planned follow-up audit in early February 2027 will check this.

Several minor nonconformities share one root cause: **controls that depend on one person or a manual reminder, with no escalation path** (NC-02, NC-03, NC-05, NC-06). The corrective actions therefore focus on automation and clear accountability, not on reminding people.

| Grade | Count | IDs |
|---|---|---|
| Major nonconformity | 1 | NC-01 |
| Minor nonconformity | 7 | NC-02 to NC-08 |
| Opportunity for improvement | 6 | OFI-01 to OFI-06 |

**Readiness for Stage 1 (Feb 2027):** *Conditionally ready*, subject to closure and verification of NC-01 and evidence of progress on NC-02 to NC-08.

## 2. Audit details

| Item | Detail |
|---|---|
| Objectives | Conformity with criteria; effectiveness of implementation; certification readiness; improvement opportunities |
| Scope | Full ISMS scope (FP-ISMS-02); clauses 4–10; 42 Annex A controls sampled (see FP-AUD-02) |
| Criteria | ISO/IEC 27001:2022 incl. Amd 1:2024; Fernleaf ISMS documentation; legal and contractual requirements (FP-ISMS-01 s.6) |
| Dates and location | 9–13 Nov 2026; Bengaluru office and remote |
| Auditees | CEO, CTO, CISO, CFO, Head of SRE, Head of Engineering, Head of IT, Head of People, Legal Counsel, Privacy Lead, GRC Analyst, security engineers, 6 staff interviewed during walkthrough |
| Method | Interviews, document review, observation, record sampling (populations and samples in FP-AUD-01 B2) |

**Limitations:** audit findings are based on samples and may not reveal every nonconformity. Physical controls at the AWS data centres were not audited; reliance was placed on AWS's ISO/IEC 27001 certificate and SOC 2 report. The audit programme (clause 9.2) cannot be audited independently by its own auditor, so the certification body will assess it.

## 3. Positive observations

- **Change management (A.8.32):** 20 of 20 sampled production changes had independent review, passing CI checks, and pipeline-only deployment. This is strong, automated enforcement.
- **Backup and recovery (A.8.13):** immutable cross-region backups with vault lock. The October restore test met RTO (2 h 40 min against a 4 h target) and RPO (5 min against 15 min).
- **Incident response (A.5.26):** for INC-2026-009 (leaked API key), CERT-In was notified within 4 h 10 min and the sponsor bank within 1 h 35 min, both inside their deadlines. Evidence was preserved with a chain-of-custody record.
- **Endpoint security (A.8.1):** 100% of 152 laptops enrolled in MDM, encrypted and running EDR.
- **Leadership (5.1):** the CEO spoke confidently about ISMS priorities and budget, and security metrics appear in board reporting.
- **Risk methodology (6.1.2):** the auditor re-scored 5 risks and got the same scores, which shows the criteria are clear enough to give consistent results.

## 4. Findings

Each nonconformity is written as **requirement → evidence → nonconformity**. Root causes and actions are in the NC & corrective action log, [FP-AUD-04](FP-AUD-04-nonconformity-corrective-action-log.csv).

### NC-01 (Major): Supplier security process not implemented

| | |
|---|---|
| **Requirement** | ISO/IEC 27001:2022 clause 8.1 (externally provided processes controlled) and clause 6.1.3 d) (SoA states implementation status). Annex A 5.19, 5.20, 5.22 as included in the SoA. FP-POL-05 s.3–5 (tiering and due diligence before contract; security schedule in Tier 1 contracts). |
| **Evidence** | No supplier register existed. Of the **6 Tier 1 suppliers**, 4 were onboarded or renewed after FP-POL-05 was approved (May 2026), including the **KYC verification provider (Jul 2026)**, and none of the 4 had security due diligence or CISO sign-off. **2 of 6 Tier 1 contracts** (SMS gateway, KYC provider) contain no security requirements or breach-notification terms. **SoA v1.2 recorded A.5.19 and A.5.20 as "Implemented"**, based on policy approval alone. |
| **Nonconformity** | The supplier security process defined by Fernleaf is not operating, and the SoA misstated the implementation status of supplier controls. |
| **Grade rationale** | **Major**: a systemic failure across all new Tier 1 suppliers, affecting suppliers that process Restricted KYC data (risk R-08), together with an inaccurate SoA. This raises significant doubt that the ISMS achieves its intended outcome for supplier risk. |

### NC-02 (Minor): Access reviews missed and late leaver deprovisioning

| | |
|---|---|
| **Requirement** | Annex A 5.18, 8.2, 6.5; FP-POL-02 s.4 (leaver access removed by end of last working day) and s.8 (quarterly review within 15 days of quarter end). |
| **Evidence** | The Q3 2026 review of production AWS and Backoffice (due 15 Oct 2026) had not been done at the time of audit. Of **15 leavers sampled**, 2 still had active **Backoffice** accounts **9 and 23 days** after leaving. Google SSO accounts were suspended on time for all 15. The Backoffice audit log showed no logins after the exit dates. |
| **Nonconformity** | Access rights were not reviewed as required, and leaver access was not removed within the required time. |
| **Grade rationale** | **Minor**: the process is defined and mostly works (SSO deprovisioning effective, Q2 review completed), no misuse occurred, and the failure is limited to one non-SSO system and one review cycle. |

### NC-03 (Minor): Critical vulnerabilities remediated outside SLA without exception

| | |
|---|---|
| **Requirement** | Annex A 8.8; Vulnerability Management Standard (critical: 15 days, or an approved exception). |
| **Evidence** | **3 of 12** sampled critical findings, all in shared container base images, were fixed in **22, 31 and 40 days**. No exception or risk acceptance was recorded. |
| **Nonconformity** | Technical vulnerabilities were not handled in line with the defined timescales or exception process. |
| **Grade rationale** | **Minor**: 9 of 12 within SLA; the gap is limited to images with no owner. |

### NC-04 (Minor): Log retention below legal requirement

| | |
|---|---|
| **Requirement** | Annex A 8.15, 5.31; legal register L-02 (CERT-In Directions: 180-day rolling retention); Logging Standard. |
| **Evidence** | **4 of 11** production CloudWatch log groups, including **Backoffice application logs**, had a 90-day retention setting. CloudTrail and VPC flow logs were retained correctly (1 year). |
| **Nonconformity** | Logs were not retained for the period required by a legal obligation that Fernleaf itself identified. |
| **Grade rationale** | **Minor**: isolated configuration gap; main security logs compliant. *Corrected the day after the audit closed (14 Nov 2026).* |

### NC-05 (Minor): Mandatory awareness training incomplete

| | |
|---|---|
| **Requirement** | Clauses 7.2, 7.3; Annex A 6.3; FP-POL-01 objective O3 (100% within 30 days). |
| **Evidence** | Completion of the 2026 annual training was **82% (115 of 140)**. Of the 25 who had not completed it, **6 are engineers with production access**. There was no evidence of reminders or escalation after the initial email. |
| **Nonconformity** | Fernleaf has not ensured that all persons doing work under its control have completed required awareness training, including persons in privileged roles. |
| **Grade rationale** | **Minor**: programme exists and most staff completed it; enforcement is the gap. |

### NC-06 (Minor): Post-incident review not completed

| | |
|---|---|
| **Requirement** | Clause 10.2 (react to nonconformity, determine causes, take action); Annex A 5.27; FP-POL-04 s.8 (PIR within 10 business days for SEV1/SEV2). |
| **Evidence** | **INC-2026-014** (SEV2, 19 Aug 2026: a payout report containing beneficiary names and partial account numbers was emailed to the wrong merchant). The incident was closed after the recipient confirmed deletion. **No PIR, root cause or corrective action was recorded.** The other 2 SEV1/SEV2 incidents had PIRs on time. |
| **Nonconformity** | Causes of the incident were not determined, and no action was taken to prevent recurrence. |
| **Grade rationale** | **Minor**: 1 of 3 incidents; the process works elsewhere. |

### NC-07 (Minor): Uncontrolled policy change

| | |
|---|---|
| **Requirement** | Clause 7.5.2 (review and approval) and 7.5.3 (version and change control). |
| **Evidence** | The Access Control Policy on Confluence showed **v1.1**, with a new MFA exception clause added in Sep 2026, while the document register listed **v1.0** as the approved version. No approval record existed for v1.1. |
| **Nonconformity** | A controlled document was changed and published without approval or version control. |
| **Grade rationale** | **Minor**: single document; the content of the change was reasonable. |

### NC-08 (Minor): ISMS objectives not measured

| | |
|---|---|
| **Requirement** | Clause 9.1 (determine what is measured, when, by whom; analyse and evaluate results) and 6.2 d) (objectives monitored). |
| **Evidence** | The Q3 2026 metrics pack reported O1, O3, O4, O5 and O7. **O2 (vulnerability SLA) and O6 (supplier assessments) had no results since approval in May 2026.** No data source or calculation method was defined for either. |
| **Nonconformity** | Performance against two ISMS objectives was not monitored or evaluated. |
| **Grade rationale** | **Minor**: measurement exists for most objectives. |

### Opportunities for improvement

| ID | Area | Observation | Suggestion |
|---|---|---|---|
| OFI-01 | A.5.7 | Threat intelligence is shared in Slack with no triage or follow-up | Define sources, triage criteria and hand-off to vulnerability management |
| OFI-02 | 6.1.3 / A.8.30 | Exclusion of 8.30 is valid now, but a 2027 mobile app RFP may outsource development | Add an SoA review step to the RFP |
| OFI-03 | 9.3 | Draft management review agenda did not list "changes in needs and expectations of interested parties" | Use a standard agenda covering all 9.3.2 inputs |
| OFI-04 | A.7.7 | 2 unlocked unattended screens (new laptops without lock profile); 1 payout reconciliation printout in printer tray | Apply lock profile at enrolment; secure print release |
| OFI-05 | A.5.9 / A.5.23 | 3 expensed SaaS tools (diagramming, survey, AI transcription) not inventoried or assessed | Quarterly SaaS discovery; route all SaaS through procurement |
| OFI-06 | 4.1 (Amd 1) | Climate change recorded as "not relevant" with no rationale | Document determination and rationale |

## 5. Follow-up of previous audits

Not applicable: this is the first internal audit.

## 6. Recommendations to management

1. **Treat NC-01 as a gate for Stage 1.** Name the CFO as the supplier process owner and add a security step to the procurement process that cannot be skipped.
2. **Remove single points of failure in recurring controls.** Every periodic control (access reviews, PIRs, SLA tracking, training) needs an accountable owner, a deputy and automated escalation.
3. **Require evidence before a control is marked Implemented in the SoA**, so that policy approval is not mistaken for operation.
4. **Federate the Backoffice to SSO.** This one change addresses NC-02, part of R-02 and part of R-13.

## 7. Auditee acknowledgement

The findings were presented at the closing meeting on 13 November 2026 and accepted by the CEO and CISO. No findings were disputed.

| Role | Acknowledged | Date |
|---|---|---|
| CEO | Yes | 2026-11-20 |
| CISO | Yes | 2026-11-20 |
| Lead Auditor | Report issued | 2026-11-20 |
