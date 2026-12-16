# FP-POL-04: Information Security Incident Management Policy

| Document control | |
|---|---|
| Document ID | FP-POL-04 |
| Version | 1.0 |
| Classification | Internal |
| Owner | CISO |
| Approved by | CISO; ratified by ISMS Steering Committee |
| Approval date | 2026-05-14 |
| Next review | 2027-05-14 |
| ISO/IEC 27001:2022 Annex A | 5.5, 5.24, 5.25, 5.26, 5.27, 5.28, 6.8 |

---

## 1. Purpose

To detect, report, assess, respond to and learn from information security incidents in a consistent way, so that harm is kept to a minimum and **legal and contractual notification deadlines are met**.

## 2. Definitions

| Term | Meaning |
|---|---|
| **Security event** | An observed occurrence that may indicate a breach of policy or a failed control (e.g. a GuardDuty alert, a suspicious email) |
| **Security incident** | One or more events that are likely to compromise business operations or the confidentiality, integrity or availability of information |
| **Personal data breach** | Any unauthorised processing, accidental disclosure, acquisition, sharing, use, alteration, destruction or loss of access to personal data (DPDP Act 2023) |
| **Reportable incident (CERT-In)** | An incident of a type listed in the CERT-In Directions of April 2022 (e.g. compromise of critical systems, unauthorised access to IT systems or data, data breaches, attacks on applications) |

## 3. Severity levels

| Severity | Criteria (any one is enough) | Examples | Response |
|---|---|---|---|
| **SEV1 Critical** | Confirmed breach of Restricted data; payout integrity compromised; platform down more than 2 h; attacker active in production | Data exfiltration; fraudulent payouts via platform flaw | Incident Commander within 15 min; CEO informed; 24×7 until contained |
| **SEV2 High** | Confidential data exposed to unauthorised party; single-merchant account compromise; significant control failure | Report emailed to wrong merchant; leaked API key used | IC within 1 h; CISO informed |
| **SEV3 Medium** | Contained malware; policy breach with no data exposure; phishing with credential entry but MFA held | Malware blocked by EDR after execution | Business hours |
| **SEV4 Low** | Event with no impact | Phishing reported, not clicked | Triage and close |

Severity can be raised or lowered as facts emerge. If in doubt, go higher.

## 4. Roles

| Role | Responsibility |
|---|---|
| **Reporter** (anyone) | Report immediately. Do not investigate alone or destroy evidence. |
| **On-call security engineer** | Triage events, set severity, open the incident record (A.5.25) |
| **Incident Commander (IC)** | Leads the response, makes decisions, assigns tasks; normally the CISO or a delegate for SEV1/SEV2 |
| **Communications lead** | Internal updates; customer, bank and regulator notifications (with Legal) |
| **Legal Counsel / Privacy Lead** | Decide on legal notification duties and approve external wording |
| **Technical responders** | Contain, eradicate and recover |

## 5. Reporting an event (A.6.8)

Report **as soon as you notice, and within 1 hour at the latest**, through any of:

- the **Report phish** button in email;
- **#security-report** on Slack;
- **security@** email;
- the on-call security phone number (on the intranet) for anything urgent outside working hours.

## 6. Response process

```mermaid
flowchart LR
    A[Detect / report] --> B[Triage & classify<br/>severity, data, reportable?]
    B --> C[Contain]
    C --> D[Eradicate & recover]
    D --> E[Notify<br/>per section 7]
    E --> F[Post-incident review<br/>within 10 business days]
    F --> G[Corrective actions<br/>risk register update]
    B -.->|start notification clock| E
```

1. **Triage.** Confirm whether it is an incident, set severity, and decide if it is personal-data related and/or CERT-In reportable. **Record the time Fernleaf became aware**, because notification clocks start then.
2. **Contain.** Use the playbooks: account takeover, leaked credential, data exposure, malware, cloud compromise, payout fraud.
3. **Preserve evidence.** Follow the evidence handling procedure (A.5.28): snapshot affected resources before changing them, export logs to write-once storage, keep a chain-of-custody record.
4. **Eradicate and recover.** Remove the cause, restore from trusted backups, and watch closely for recurrence.
5. **Close.** An incident is closed only when recovery is confirmed **and**, for SEV1/SEV2, the post-incident review is complete.

## 7. External notification

| Recipient | When | Deadline | Who decides / sends |
|---|---|---|---|
| **CERT-In** | Incident of a reportable type | **Within 6 hours** of noticing it | CISO, using the CERT-In reporting format |
| **Sponsor bank** | Any SEV1/SEV2, or any incident affecting bank-related data or payout processing | **Within 2 hours** of noticing it (contract) | CISO, via the bank's security contact |
| **Data Protection Board of India** | Personal data breach where Fernleaf is the Data Fiduciary | Initial intimation **without delay**; detailed report **within 72 hours** (or as the DPDP Rules require) | Privacy Lead with Legal |
| **Affected Data Principals** | Personal data breach where Fernleaf is the Data Fiduciary | Without delay, in clear language, with recommended protective steps | Privacy Lead |
| **Merchants (as Data Fiduciaries)** | Breach affecting beneficiary data Fernleaf processes for them | Without undue delay, as the DPA requires, to support their own duties | Communications lead with Legal |
| **Card processor** | Suspected compromise of the payment page or integration | Without delay | Head of Engineering |
| **Police / cyber crime cell** | Fraud or criminal activity | As advised by Legal | Legal Counsel |

Contact details are kept in the authority contact register (A.5.5) and tested every six months.

## 8. Learning from incidents (A.5.27)

- A **blameless post-incident review (PIR)** is required for every SEV1 and SEV2 incident, **within 10 business days** of closure of the technical response. It records the timeline, root cause, what went well, what to improve, and corrective actions with owners.
- Corrective actions go into the NC & corrective action log (FP-AUD-04) or the engineering backlog with a "security" label.
- The CISO reviews incident trends every quarter and feeds them into the risk assessment and awareness training.

## 9. Testing

- At least **one tabletop exercise a year**, covering a scenario with CERT-In and sponsor bank notification
- Playbooks reviewed every year and after each SEV1/SEV2

## 10. Records

Incident records, evidence and PIRs are kept for at least **5 years** in the incident tracker and restricted storage.
