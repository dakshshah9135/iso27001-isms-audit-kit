# FP-POL-02: Access Control Policy

| Document control | |
|---|---|
| Document ID | FP-POL-02 |
| Version | 1.1 |
| Classification | Internal |
| Owner | CISO |
| Approved by | CISO; ratified by ISMS Steering Committee |
| Approval date | 2026-11-18 |
| Next review | 2027-05-31 |
| ISO/IEC 27001:2022 Annex A | 5.15, 5.16, 5.17, 5.18, 6.5, 8.2, 8.3, 8.4, 8.5, 8.18 |

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-14 | First issue |
| 1.1 | 2026-11-18 | Section 6.4 added: time-limited MFA exception process. Formally approved after IA-2026-01 NC-07 found the change had been published without approval. |

---

## 1. Purpose

To make sure access to Fernleaf information and systems is authorised, appropriate to each person's role, and removed promptly when it is no longer needed.

## 2. Scope

All in-scope systems (FP-ISMS-02), including AWS accounts, GitHub, Google Workspace, the Backoffice admin console, corporate SaaS and endpoints, and all identities that use them: employees, contractors, service accounts and third parties.

## 3. Principles

1. **Least privilege.** Grant the minimum access needed for the role.
2. **Need-to-know.** Access to Restricted data needs a documented business need.
3. **Segregation of duties.** No single person can both make and approve a payout, a code change or a change to their own access.
4. **Default deny.** Access not explicitly granted is denied.
5. **Unique, attributable identities.** One person, one account. Shared accounts are not allowed, except documented break-glass accounts.
6. **Central identity.** Systems must use Google Workspace SSO where they technically can. Systems that cannot must be listed in the identity exceptions register with compensating controls.

## 4. Identity lifecycle (joiners, movers, leavers)

| Event | Requirement | SLA |
|---|---|---|
| **Joiner** | Access is provisioned from the role-based access profile once HR confirms the start date and background verification is complete (A.6.1). Anything beyond the profile needs manager and system-owner approval in the ticketing tool. | Ready on day 1 |
| **Mover** | The new manager approves the new profile. Access not needed for the new role is removed. | Within 5 business days of the move |
| **Leaver** | HRMS exit triggers an IT ticket. SSO account suspended; all non-SSO accounts (including Backoffice) disabled; tokens and keys revoked; devices returned. | **By end of the last working day.** Immediately for involuntary exits or anyone with privileged access. |
| **Contractor end** | Accounts expire automatically on the contract end date set at provisioning | Automatic |

## 5. Access requests and approval

- All access is requested through the ticketing tool. The requester's manager **and** the system owner approve it.
- Access to **production** or **Restricted data** also requires current security training (A.6.3) and CISO approval for new roles.
- Nobody may approve their own access request.

## 6. Authentication

### 6.1 Staff

- All staff access goes through **SSO with multi-factor authentication**. SMS one-time passwords are not allowed as a second factor.
- **Privileged users** (production AWS, GitHub organisation owners, Google Workspace admins, Backoffice admins) must use **phishing-resistant MFA (FIDO2 security keys)** by 31 March 2027.
- Passwords follow NIST SP 800-63B: at least 12 characters for user-chosen passwords; checked against breached-password lists; no forced periodic change unless compromise is suspected; stored only in the company password manager.

### 6.2 Customers (merchant dashboard and API)

- Dashboard: MFA is mandatory for all merchant users. Merchant admins can see their users' sessions and revoke them.
- Payout API: API keys are unique per merchant, scoped and rotatable. **IP allowlisting or mTLS** becomes mandatory for payout endpoints by 31 March 2027 (R-05).

### 6.3 Service accounts and secrets

- Service accounts have a named human owner, the minimum permissions they need, and no interactive login.
- Secrets live only in AWS Secrets Manager or the CI secret store, never in code or chat. Rotation runs at least every year, and at once if exposure is suspected.

### 6.4 MFA exceptions (added in v1.1)

A temporary MFA exception (for example, a lost security key) may be granted by the CISO for **up to 72 hours**. The exception is logged in the exceptions register, the user gets a temporary backup factor, and privileged access is suspended until it ends.

## 7. Privileged access

- Production AWS access goes through **time-bound IAM Identity Center permission sets** (8 hours at most). Standing administrator access is not allowed.
- **Break-glass accounts** (root and emergency) have credentials sealed in the password manager with dual control. Every use alerts the security team and is reviewed within one business day.
- Shell access to workloads goes only through SSM Session Manager or `kubectl exec` with the on-call role. All sessions are logged (A.8.18). SSH keys are not used.
- Privileged activity is logged centrally and monitored (A.8.15, A.8.16).

## 8. Access reviews

| Scope | Frequency | Reviewer | Evidence |
|---|---|---|---|
| Production AWS, Backoffice (all roles), GitHub org owners, Google Workspace admins, break-glass | **Quarterly**, completed within 15 days of quarter end | System owner; CISO signs off | Review campaign export and remediation tickets |
| All other in-scope SaaS | Every six months | System owner | Review export |
| Service accounts | Every six months | Service owner | Review export |

Access the reviewer does not confirm is removed within 5 business days. A review that is overdue by more than 5 days is escalated to the CTO. Completion is tracked as ISMS objective O1.

## 9. Source code and information access restriction

- GitHub requires SSO. Repository access is granted by team. Branch protection requires an independent review before merging to the main branch (A.8.4, A.8.32).
- Backoffice roles follow the role matrix. Bank account numbers are masked unless the role needs the full value (A.8.3).

## 10. Compliance

Breaches of this policy are handled under FP-POL-01, section 7. Exceptions are requested through the exceptions register.
