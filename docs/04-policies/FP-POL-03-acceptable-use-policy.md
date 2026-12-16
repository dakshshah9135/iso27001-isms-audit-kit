# FP-POL-03: Acceptable Use Policy

| Document control | |
|---|---|
| Document ID | FP-POL-03 |
| Version | 1.0 |
| Classification | Internal |
| Owner | Head of People (content: CISO) |
| Approved by | CISO; ratified by ISMS Steering Committee |
| Approval date | 2026-05-14 |
| Next review | 2027-05-14 |
| ISO/IEC 27001:2022 Annex A | 5.10, 5.12, 5.13, 5.14, 6.7, 7.7, 7.9, 7.10, 8.1, 8.12 |

---

## 1. Purpose and who this applies to

This policy explains how to use Fernleaf information, devices and services safely. It applies to everyone with a Fernleaf account. Every user acknowledges it when they join and every year after that.

**In short:** use company devices and approved tools; treat customer data as if it were your own money; ask before you share; report anything odd straight away.

## 2. Company devices

- Use only **Fernleaf-managed laptops** for Fernleaf work. Personal computers must not be used to access Fernleaf systems.
- Do not disable or interfere with MDM, encryption, EDR, DNS filtering or automatic updates.
- Lock your screen whenever you step away (it locks automatically after 5 minutes).
- Install software only from the MDM self-service catalogue, or with IT approval.
- USB storage is blocked. Use Google Drive to share files.
- Report a lost or stolen device to IT **at once** (within 1 hour) so it can be locked and wiped.

**Mobile phones:** you may get Fernleaf email, calendar and Slack on a personal phone only through the managed work profile. Do not store Restricted data on a phone.

## 3. Accounts and passwords

- Never share your password, MFA codes or security key with anyone, including IT or security staff.
- Use the company password manager. Do not reuse your Fernleaf password anywhere else.
- Never approve an MFA prompt you did not start. Report it.

## 4. Information classification and handling

| Class | Examples | Handling rules |
|---|---|---|
| **Public** | Marketing site, published API docs | No restrictions |
| **Internal** | Policies, org charts, internal wiki | Fernleaf staff and approved contractors only |
| **Confidential** | Transaction data, merchant contracts, source code, HR records | Need-to-know; share only through approved tools; label documents; never put in public tools |
| **Restricted** | KYC documents, beneficiary bank details, secrets and keys, security logs | Strict need-to-know; only in approved systems; no download to laptops unless approved; **never send by email or chat**; encrypted at rest and in transit |

If you are unsure of a classification, treat the information as **Confidential** and ask the data owner.

## 5. Email, chat and information transfer

- Send Confidential information outside Fernleaf only through approved channels: the merchant portal, the bank SFTP or mTLS API, or Google Drive shares restricted to named recipients. Payout and settlement reports must be shared through the portal.
- Check recipients before sending. Mis-sent information is an incident: report it (FP-POL-04).
- Be alert to phishing. For **any request to change bank details or make an urgent payment**, verify it by calling a number already on file, not one given in the message.

## 6. Cloud services, SaaS and generative AI

- Use only **approved SaaS tools** listed in the cloud service register. New tools, **including free ones and ones paid by expense claim**, must go through procurement so they can be checked for security (FP-POL-05).
- **Generative AI:**
  - You may use the **company-approved enterprise AI assistant**, which does not train on our data, for Internal and Confidential information.
  - **Never** enter Restricted data (KYC, bank account details, secrets, customer personal data) into any AI tool, including approved ones, unless the use case has been approved by the CISO and the Privacy Lead.
  - Do not paste source code into public AI tools.
  - Review AI output before you rely on it. You remain responsible for your work.

## 7. Remote working

- Work from a private space where others cannot see your screen or overhear calls about customer data.
- On public Wi-Fi, use the always-on device protections and avoid Restricted data.
- Do not print Fernleaf documents at home or in public print shops.
- Working from outside India needs prior approval from your manager and the CISO, because of data localisation and contract requirements.

## 8. Office: clear desk and clear screen

- Do not leave Confidential or Restricted papers on desks or printers. Use secure print release where it is available and collect printouts immediately.
- Put sensitive paper in the locked shred bins.
- Escort visitors at all times and do not let anyone tailgate through access doors.

## 9. Monitoring and privacy

To protect information and meet legal duties, Fernleaf monitors the use of its systems and devices (for example security logs, EDR telemetry and email filtering), within the limits of applicable law. Monitoring is proportionate, access to monitoring data is restricted, and it is not used to track individual productivity.

## 10. Prohibited activities

- Accessing customer data without a business need, including looking up friends, family or public figures
- Bypassing security controls, or testing systems for vulnerabilities without written authorisation
- Using Fernleaf systems for illegal, harassing or offensive content, or for personal commercial activity
- Moving Fernleaf data to personal accounts, devices or storage

## 11. Reporting and consequences

Report security events, suspected phishing or policy breaches to **security@** or **#security-report** (see FP-POL-04). Reports made in good faith are never penalised. Breaches of this policy may lead to disciplinary action (A.6.4) and, where the law requires, referral to the authorities.
