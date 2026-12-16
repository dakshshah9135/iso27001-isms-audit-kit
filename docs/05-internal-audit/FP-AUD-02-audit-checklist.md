# FP-AUD-02: Internal Audit Checklist (completed working paper), IA-2026-01

| | |
|---|---|
| Audit | IA-2026-01, 9–13 November 2026 |
| Auditors | Lead Auditor (LA), Co-Auditor (CA) |
| Criteria | ISO/IEC 27001:2022 incl. Amd 1:2024; Fernleaf ISMS documents; SoA v1.2 |
| Classification | Confidential (audit working paper) |

**Result key:** **C** = conforms · **NC-Maj** / **NC-Min** = major / minor nonconformity · **OFI** = opportunity for improvement · **N/T** = not tested this cycle

> Requirements are **paraphrased**. They are not quotations of the standard. Evidence is described, not attached, because this is a fictional scenario.

---

## Part 1: Management system clauses 4–10

| Ref | Requirement (paraphrased) | Audit test performed | Evidence examined | Result | Finding |
|---|---|---|---|---|---|
| 4.1 | External and internal issues relevant to the ISMS are determined; whether climate change is relevant is determined | Reviewed context document; asked CISO how issues are kept current | FP-ISMS-01 v1.0; Steering Committee minutes Mar & Sep 2026 | C / OFI | OFI-06 (climate change marked "not relevant" with no rationale) |
| 4.2 | Interested parties, their relevant requirements, and which of these the ISMS addresses are determined | Compared interested-party table with sponsor bank MSA and merchant DPA | FP-ISMS-01 s.5; bank MSA security schedule | C | — |
| 4.3 | Scope determined, considering issues, requirements and interfaces; available as documented information | Checked scope against org chart, AWS account list, SaaS list; reviewed exclusion of marketing site | FP-ISMS-02; AWS Organizations export; SSO app list | C | — |
| 4.4 | ISMS established, including the processes needed and how they interact | Reviewed process table and confirmed owners know their processes | FP-ISMS-01 s.7; interviews with 4 process owners | C | — |
| 5.1 | Top management shows leadership: policy and objectives compatible with strategy, resources, communication, direction | Interviewed CEO on priorities, budget decisions and ISMS role | Board deck Q3 2026; budget approval 2026-05-14; CEO all-hands security message | C | — |
| 5.2 | Information security policy appropriate, includes objectives framework and commitments, communicated | Reviewed policy; checked acknowledgement rate | FP-POL-01 v1.0; acknowledgement report (134/140 = 96%) | C | — |
| 5.3 | Roles and responsibilities assigned and communicated; ISMS performance reported to top management | Checked RACI; sampled 3 risk owners' awareness of their role | FP-POL-01 s.6; interviews (CTO, CFO, Head of SRE) | C | — |
| 6.1.1 | Risks and opportunities affecting intended outcomes determined; actions planned | Asked how opportunities are considered | Risk register; Steering Committee minutes | C | — |
| 6.1.2 | Risk assessment process defined with acceptance criteria and criteria for assessing risk; gives consistent, valid and comparable results; risk owners identified | Reviewed methodology; re-performed scoring for 5 risks | FP-RSK-01; FP-RSK-03 (R-01, R-05, R-08, R-12, R-17) - scores reproduced | C | — |
| 6.1.3 | Treatment options selected; necessary controls determined and compared to Annex A; SoA produced with justifications and implementation status; plan approved and residual risk accepted by risk owners | Traced 6 risks to controls and SoA; checked SoA statuses against operating evidence; checked acceptance records | FP-RSK-04 v1.1; SoA v1.2; minutes 2026-05-14 | **NC-Maj** (part of) | NC-01 (SoA v1.2 showed A.5.19/5.20 Implemented with no operating evidence); OFI-02 |
| 6.2 | Objectives set at relevant functions; measurable; monitored; planned (what, resources, who, when, how evaluated) | Reviewed objectives and plans; requested latest measurements | FP-POL-01 s.4; Q2/Q3 metrics pack | C (planning) | Measurement gap raised under 9.1 (NC-08) |
| 6.3 | Changes to the ISMS are carried out in a planned manner | Asked how the July 2026 re-organisation was reflected | SoA v1.1 owner update; Steering Committee minutes 2026-07-02 | C | — |
| 7.1 | Resources needed for the ISMS determined and provided | Compared approved resources with delivery | Budget approval; FIDO2 purchase order; Platform engineer hire (Sep 2026) | C | — |
| 7.2 | Competence of people affecting security performance determined and ensured; evidence kept | Sampled competence records for security team and 5 engineers with production access | Job descriptions; certificates; LMS records | **NC-Min** | NC-05 (production-access engineers without current training) |
| 7.3 | People are aware of the policy, their contribution and the implications of not conforming | Asked 6 staff in walkthrough about reporting and data classification; reviewed training completion | Interviews; LMS report (115/140 = 82%) | **NC-Min** | NC-05 |
| 7.4 | Internal and external communication determined | Reviewed communication matrix | FP-ISMS-01 s.7; FP-POL-04 s.7 | C | — |
| 7.5 | Documented information created, updated and controlled (identification, review and approval, version, access, change control) | Compared published policies with document register; checked approval records | Document register; Confluence page histories for FP-POL-01 to 05 | **NC-Min** | NC-07 (FP-POL-02 v1.1 published without approval) |
| 8.1 | Operational processes planned, implemented and controlled; externally provided processes controlled | Followed supplier onboarding process end to end | Procurement emails; supplier contracts (6) | **NC-Maj** (part of) | NC-01 |
| 8.2 | Risk assessments performed at planned intervals or on significant change; results retained | Checked quarterly review; asked if new KYC vendor (Jul 2026) triggered assessment | Risk register history (Git log); minutes 2026-09-24 | C | Note: new KYC vendor not assessed (covered under NC-01) |
| 8.3 | Risk treatment plan implemented; results retained | Checked progress of 6 treatment actions against evidence | FP-RSK-04; Jira epics; FIDO2 rollout report | C | Slippage on R-02/R-08 noted (see NC-01, NC-02) |
| 9.1 | What is monitored and measured, methods, when, who, when analysed; results retained and evaluated | Requested Q3 measurement results for all 7 objectives | Metrics pack Q3 2026 | **NC-Min** | NC-08 (O2, O6 never measured) |
| 9.2 | Internal audit programme planned and implemented; criteria and scope defined; auditors objective; results reported | (Self-assessment of programme by LA; to be confirmed by certification body) | FP-AUD-01 | C | — |
| 9.3 | Management review at planned intervals considering required inputs; outputs include decisions on improvement and changes | First review scheduled 2026-12-08; reviewed draft agenda | Calendar invite; draft agenda | C / OFI | OFI-03 (agenda missing "changes in needs of interested parties") |
| 10.1 | Continual improvement of suitability, adequacy and effectiveness | Looked for improvements made since launch | Post-pentest improvements (Aug 2026); SCP for S3 (R-20) | C | — |
| 10.2 | Nonconformities: react, evaluate need for action (root cause), implement action, review effectiveness, update ISMS; retain records | Checked how nonconformities from incidents and pentest were handled | Incident tracker; INC-2026-014 record; pentest remediation tracker | **NC-Min** | NC-06 (no root cause or corrective action for INC-2026-014) |

## Part 2: Annex A controls (2026 sample)

| Control | Audit test performed | Evidence examined | Result | Finding |
|---|---|---|---|---|
| A.5.1 Policies | Policies approved, published, acknowledged, reviewed | FP-POL-01 to 05; intranet; acknowledgement report | C | — |
| A.5.2 Roles | Control owners named for all applicable SoA controls | SoA v1.2 owner column (92/92) | C | — |
| A.5.7 Threat intelligence | How is information collected, analysed and acted on? | #sec-intel Slack channel; no triage record | OFI | OFI-01 |
| A.5.9 Inventory | Compared inventory with SSO app list and expense reports (Jun–Oct) | FP-RSK-02; SSO export; 214 expense lines | OFI | OFI-05 (3 SaaS tools not inventoried) |
| A.5.12 Classification | Classification scheme defined and applied to S3 buckets and Drive | FP-POL-03 s.4; bucket tag report (47/47 tagged) | C | — |
| A.5.14 Information transfer | Methods for sending payout reports and bank files | SFTP/mTLS config; INC-2026-014 (report emailed to wrong merchant) | C | Covered by NC-06 |
| A.5.15 Access control | Policy defined and aligned to business needs | FP-POL-02 | C | — |
| A.5.16 Identity management | Unique IDs; lifecycle; non-SSO systems | IdP export; Backoffice user list | **NC-Min** | NC-02 |
| A.5.17 Authentication information | Password manager use; secrets storage | Password manager admin report; Secrets Manager; GitHub secret scanning (0 open alerts) | C | — |
| A.5.18 Access rights | Requests approved (10 sampled); quarterly reviews; leavers (15 sampled) | Tickets: 10/10 approved; Q2 review complete; **Q3 review not done**; **2/15 leavers active in Backoffice** | **NC-Min** | NC-02 |
| A.5.19 Supplier relationships | Supplier register; tiering; due diligence for Tier 1 (6) | **No register; 4/6 Tier 1 without due diligence** | **NC-Maj** | NC-01 |
| A.5.20 Supplier agreements | Security clauses in Tier 1 contracts (6) | **2/6 contracts (SMS gateway, KYC vendor) lack security and breach-notification terms** | **NC-Maj** | NC-01 |
| A.5.21 ICT supply chain | Dependency scanning; sub-processor flow-down | CI scan reports; contract review | C (partial, as SoA states) | — |
| A.5.22 Supplier monitoring | Evidence of review of supplier services | None (first cycle not due until Q1 2027 per policy) | **NC-Maj** (part of) | NC-01. No monitoring of suppliers onboarded before policy. |
| A.5.23 Cloud services | Cloud service register; shared responsibility; exit plans | Register (AWS, Google); no exit strategy | C (partial, as SoA states) | — |
| A.5.24 Incident planning | Policy, roles, runbooks, on-call | FP-POL-04; on-call rota; CERT-In runbook step | C | — |
| A.5.25 Assessment of events | Severity assigned consistently (3 incidents + 10 events) | Incident tracker | C | — |
| A.5.26 Response | Response followed playbooks; notification deadlines met | INC-2026-009 (SEV2, leaked API key): CERT-In report at 4 h 10 min; bank at 1 h 35 min | C | Good practice |
| A.5.27 Learning from incidents | PIRs for SEV1/SEV2 within 10 business days | 3 incidents: 2 PIRs complete; **INC-2026-014 no PIR** | **NC-Min** | NC-06 |
| A.5.28 Evidence | Chain-of-custody form used; logs preserved | INC-2026-009 evidence folder | C | — |
| A.5.30 ICT readiness for BC | BIA; RTO/RPO; DR plan; testing | BIA; DR plan; backup restore test Oct 2026; failover exercise planned Mar 2027 | C (partial, as SoA states) | — |
| A.5.31 Legal requirements | Legal register current; obligations mapped to controls | Legal register (reviewed 2026-09) | C | Linked: logging retention under A.8.15 |
| A.5.34 Privacy and PII | DPDP gap assessment; processing register; notices | Gap assessment Jun 2026; processing register | C | — |
| A.5.37 Documented procedures | Runbooks for critical operations | Runbook index; reconciliation procedure missing (known, R-18) | C (partial, as SoA states) | — |
| A.6.1 Screening | Background checks completed before start (10 joiners) | BGV reports: 10/10 completed before start date | C | — |
| A.6.3 Awareness and training | Completion; role-based training | LMS: 82%; 6 production engineers incomplete | **NC-Min** | NC-05 |
| A.6.5 After termination | Exit obligations communicated; access removed | Exit letters 15/15; access: see A.5.18 | **NC-Min** | NC-02 |
| A.7.1 / 7.2 Perimeter and entry | Card access; visitor process (observed) | Visitor log; tailgating observation (none) | C | — |
| A.7.7 Clear desk and screen | Walkthrough of office floor | 2 unlocked unattended screens; 1 payout reconciliation printout in printer tray | OFI | OFI-04 |
| A.7.14 Secure disposal | Disposal certificates for retired laptops | 6 certificates (Jul 2026 batch) | C | — |
| A.8.1 Endpoints | MDM, encryption, EDR coverage | MDM: 152/152 enrolled, 152 encrypted; EDR 152/152 | C | — |
| A.8.2 Privileged access | Time-bound production access; break-glass usage | IAM Identity Center config (8 h max); break-glass used 1× (reviewed) | **NC-Min** | NC-02 (Backoffice admin roles not reviewed) |
| A.8.5 Secure authentication | MFA coverage; FIDO2 progress | IdP report: 100% MFA; FIDO2 for 31/52 privileged users (60%) | C (in progress per plan) | — |
| A.8.8 Vulnerabilities | Remediation within SLA (12 critical sampled) | Scanner exports; **3/12 late (22, 31, 40 days), no exception** | **NC-Min** | NC-03 |
| A.8.12 DLP | DLP rules active; testing | Workspace DLP rule for account number patterns (tested live, blocked) | C | — |
| A.8.13 Backup | Backup config; immutability; restore test | AWS Backup plan; vault lock; restore test 2026-10-14 (RTO 2 h 40 min, RPO 5 min) | C | Good practice |
| A.8.15 Logging | Logs collected and protected; retention meets legal register (11 log groups) | **4/11 log groups at 90-day retention** vs 180-day requirement | **NC-Min** | NC-04 |
| A.8.16 Monitoring | Alerts reviewed and actioned | SIEM alerts Oct 2026: 23 high, all triaged < 30 min | C | — |
| A.8.24 Cryptography | TLS config; KMS; field-level encryption | TLS scan (A rating); KMS key policies; FLE design doc | C | — |
| A.8.25 Secure SDLC | SDLC standard; threat models for high-risk changes | 2 threat models (payout v2, KYC upload) | C | — |
| A.8.32 Change management | 20 PRs: independent review, CI pass, deploy via pipeline | 20/20 reviewed by non-author; 20/20 CI passed; deploys via pipeline only | C | Good practice |

## Auditor sign-off

| | Name / role | Date |
|---|---|---|
| Lead Auditor | Contracted internal auditor | 2026-11-13 |
| Co-Auditor | Finance Analyst | 2026-11-13 |
