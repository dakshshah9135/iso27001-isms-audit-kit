# ISO/IEC 27001:2022 ISMS & Internal Audit Kit — Fernleaf Payments (fictional fintech)

A worked example of an **Information Security Management System (ISMS)** and a **first internal audit** for a fictional Indian B2B payments start-up, built against **ISO/IEC 27001:2022** (including Amendment 1:2024).

The kit follows one ISMS cycle from start to finish: context and scope, risk assessment, risk treatment, the Statement of Applicability, policies, internal audit, and corrective action. Every document references the others. Risks map to Annex A controls, controls map back to risks, and audit findings map to clauses, controls, risks and corrective actions. A small script checks that these links stay consistent.

> **Disclaimer:** Fernleaf Payments Pvt. Ltd. is a **fictional company**. All people, systems, incidents, metrics and audit results are invented for learning and portfolio purposes. Any resemblance to a real organisation is coincidental. This is a student portfolio project. It is not a certified implementation and is not professional advice. The ISO standard is not reproduced here: Annex A controls appear by number and title only, and every requirement is paraphrased.

---

## The scenario

| | |
|---|---|
| **Company** | Fernleaf Payments Pvt. Ltd., Bengaluru, India (founded 2021, ~140 staff) |
| **Product** | *Fernleaf Payouts*: an API and dashboard that SMEs use for vendor payouts and collections (UPI, IMPS/NEFT through a partner sponsor bank; card collections through a PCI DSS-compliant processor) |
| **Hosting** | AWS Mumbai (`ap-south-1`) for production, AWS Hyderabad (`ap-south-2`) for DR and backups |
| **Why an ISMS?** | The sponsor bank's contract requires ISO/IEC 27001 certification by mid-2027. Merchants ask for it in security questionnaires. |
| **Key obligations** | DPDP Act 2023 and DPDP Rules 2025, CERT-In Directions (April 2022), IT Act 2000, PCI DSS v4.0.1 (SAQ A scope), sponsor bank security schedule |
| **Where things stand (Dec 2026)** | ISMS operating since spring 2026. First internal audit (IA-2026-01) done in Nov 2026: **1 major and 7 minor nonconformities, 6 opportunities for improvement**. Stage 1 certification audit planned for Feb 2027. |

The full background is in [`docs/00-company-profile.md`](docs/00-company-profile.md).

## What's in the kit

| # | Deliverable | ISO/IEC 27001 clause | File |
|---|---|---|---|
| 0 | Company profile (background, not a controlled document) | — | [`docs/00-company-profile.md`](docs/00-company-profile.md) |
| 0 | Document register (document control) | 7.5 | [`docs/document-register.md`](docs/document-register.md) |
| 1 | Context of the organisation: issues, interested parties, legal register, climate change | 4.1, 4.2, 4.4 | [`FP-ISMS-01`](docs/01-context/FP-ISMS-01-context-of-the-organisation.md) |
| 2 | ISMS scope statement, boundaries, interfaces, exclusions | 4.3 | [`FP-ISMS-02`](docs/01-context/FP-ISMS-02-isms-scope.md) |
| 3 | Risk assessment & treatment methodology (5×5, acceptance criteria) | 6.1.2, 6.1.3, 8.2 | [`FP-RSK-01`](docs/02-risk-management/FP-RSK-01-risk-assessment-methodology.md) |
| 4 | Information asset inventory (20 assets) | A.5.9 | [`FP-RSK-02`](docs/02-risk-management/FP-RSK-02-asset-inventory.csv) |
| 5 | Risk register (20 risks, current and target risk) | 6.1.2, 8.2 | [`FP-RSK-03`](docs/02-risk-management/FP-RSK-03-risk-register.csv) |
| 6 | Risk treatment plan and risk acceptance | 6.1.3, 8.3 | [`FP-RSK-04`](docs/02-risk-management/FP-RSK-04-risk-treatment-plan.md) |
| 7 | Statement of Applicability: all 93 Annex A controls | 6.1.3 d) | [`FP-SOA-01` (CSV)](docs/03-statement-of-applicability/FP-SOA-01-statement-of-applicability.csv) · [summary](docs/03-statement-of-applicability/FP-SOA-01-soa-summary.md) |
| 8 | Information Security Policy, with ISMS objectives | 5.2, 6.2 | [`FP-POL-01`](docs/04-policies/FP-POL-01-information-security-policy.md) |
| 9 | Access Control Policy | A.5.15–5.18, A.8.2–8.5 | [`FP-POL-02`](docs/04-policies/FP-POL-02-access-control-policy.md) |
| 10 | Acceptable Use Policy (including generative AI tools) | A.5.10, A.6.7, A.7.7 | [`FP-POL-03`](docs/04-policies/FP-POL-03-acceptable-use-policy.md) |
| 11 | Incident Management Policy (CERT-In 6-hour reporting, DPDP breach notification) | A.5.24–5.28, A.6.8 | [`FP-POL-04`](docs/04-policies/FP-POL-04-incident-management-policy.md) |
| 12 | Supplier Security Policy | A.5.19–5.23 | [`FP-POL-05`](docs/04-policies/FP-POL-05-supplier-security-policy.md) |
| 13 | Internal audit programme (2026–2028) and audit plan for IA-2026-01 | 9.2 | [`FP-AUD-01`](docs/05-internal-audit/FP-AUD-01-audit-programme-and-plan.md) |
| 14 | Completed audit checklist (clauses 4–10 and sampled Annex A controls) | 9.2 | [`FP-AUD-02`](docs/05-internal-audit/FP-AUD-02-audit-checklist.md) |
| 15 | Internal audit report and findings | 9.2.2 | [`FP-AUD-03`](docs/05-internal-audit/FP-AUD-03-internal-audit-report.md) |
| 16 | Nonconformity and corrective action log | 10.2 | [`FP-AUD-04`](docs/05-internal-audit/FP-AUD-04-nonconformity-corrective-action-log.csv) |

## How the pieces fit together

```mermaid
flowchart LR
    A[Context & interested parties<br/>FP-ISMS-01] --> B[Scope<br/>FP-ISMS-02]
    B --> C[Asset inventory<br/>FP-RSK-02]
    C --> D[Risk register<br/>FP-RSK-03]
    M[Methodology<br/>FP-RSK-01] --> D
    D --> E[Risk treatment plan<br/>FP-RSK-04]
    E --> F[Statement of Applicability<br/>FP-SOA-01]
    F --> G[Policies & controls<br/>FP-POL-01..05]
    G --> H[Internal audit<br/>FP-AUD-01..03]
    H --> I[NC & corrective action log<br/>FP-AUD-04]
    I -->|updates| D
    I -->|updates| F
    H --> J[Management review<br/>clause 9.3]
    J -->|improvement| A
```

Traceability, in short:

- Each **risk** (`R-xx`) lists the **assets** (`A-xx`) it affects and the **Annex A controls** chosen to treat it.
- Each **SoA** row lists the risks that control treats, plus any legal (`LR`), contractual (`CO`) or best-practice (`BP`) reason for including it.
- Each **audit finding** (`NC-xx` / `OFI-xx`) cites a clause or control and the related risks. It also has a root cause and a corrective action in the log.
- Audit results were fed back into the ISMS: SoA v1.3 corrects statuses that the audit showed were overstated, and the risk register was re-reviewed.

## Checking consistency

`tools/validate.py` uses only the Python standard library. It checks that:

- the SoA has exactly the 93 Annex A controls, each once, with a justification for every inclusion and exclusion;
- every risk score equals likelihood × impact, and its rating matches the bands in the methodology;
- every control a risk names is applicable in the SoA, and the SoA's risk links match the risk register in both directions;
- every asset, risk and control ID referenced in the risk register and the NC log exists.

```bash
python tools/validate.py
```

A GitHub Actions workflow (`.github/workflows/validate.yml`) runs the same check on every push and pull request.

## Helper tools for reusing the kit

Two more standard-library scripts (Python 3.10 or newer) help reuse the kit on another company. Both are covered by tests in `tests/`, which GitHub Actions also runs.

**Start a blank kit for a new company.** Keeps the folders, CSV columns, the 93 Annex A control IDs, titles and themes, the Markdown section headings and the validator. All Fernleaf content is left out.

```bash
python tools/new_company.py --name "Acme Logistics" --prefix AC --out ../acme-isms
cd ../acme-isms && python tools/validate.py   # every error listed is a section still to fill in
```

**Import findings from a sample audit report.** Type the report's findings into a CSV (see [`examples/sample-findings.csv`](examples/sample-findings.csv)): `grade`, `clause_or_control` and `finding` are required, the NC log columns are optional. The script numbers them after the existing log and checks each one: it blocks 2013-style control numbers, controls outside Annex A, clauses outside 4 to 10, unknown risks and bad grades, and it asks questions when a finding hits a control the SoA marks Implemented or excludes, when a root cause is a symptom such as "human error", or when no risk is linked.

```bash
python tools/import_findings.py examples/sample-findings.csv --source SAMPLE-2027-01 --date 2027-01-10            # check only
python tools/import_findings.py examples/sample-findings.csv --source SAMPLE-2027-01 --date 2027-01-10 --out new-log.csv
```

Use `--append` to add the rows to this kit's NC log, then run `python tools/validate.py`. Use `--kit <folder>` to check against another kit, such as one made with `new_company.py`.

## Skills this project demonstrates

- Interpreting ISO/IEC 27001:2022 clauses 4–10 and the restructured Annex A (4 themes, 93 controls)
- Building a defensible risk method: likelihood and impact criteria, risk appetite, ownership, acceptance
- Writing a Statement of Applicability that is honest about what is only partly implemented
- Writing policies people can follow, tied to Indian regulation (DPDP, CERT-In) and to contracts
- Planning and running an internal audit in line with ISO 19011: sampling, independence, writing findings as requirement / evidence / gap
- Root cause analysis and corrective actions that fix causes, not symptoms

## Limitations and notes

- The evidence is **simulated**: screenshots, tickets and system exports are described, not attached.
- Regulatory references were correct to the best of my knowledge at the time of writing (Dec 2026). Indian rules, especially the phased DPDP Rules 2025 obligations, change over time. Check the current text before relying on any of it.
- A real ISMS would hold far more operational records (training logs, access review exports, meeting minutes). This kit includes enough of them to show how the system works.
- Clause references use ISO/IEC 27001:2022 numbering. Annex A controls are written `A.x.y`.

## Repository layout

```
.
├── README.md
├── LICENSE
├── docs/
│   ├── 00-company-profile.md
│   ├── document-register.md
│   ├── 01-context/                     # clauses 4.1–4.4
│   ├── 02-risk-management/             # clauses 6.1, 8.2, 8.3
│   ├── 03-statement-of-applicability/  # clause 6.1.3 d)
│   ├── 04-policies/                    # clause 5.2 + topic-specific policies
│   └── 05-internal-audit/              # clauses 9.2, 10.2
├── tools/
│   ├── validate.py                     # cross-reference & scoring checks
│   ├── new_company.py                  # blank kit for a new company
│   └── import_findings.py              # sample audit findings -> NC log, checked against the SoA
├── examples/sample-findings.csv        # input format for import_findings.py
├── tests/test_tools.py                 # tests for the helper tools
└── .github/workflows/validate.yml
```

## Licence

Released under the [MIT License](LICENSE). Copyright (c) 2026 Daksh Shah. You may reuse and adapt the documents, registers and script, including as templates for your own ISMS work, provided the copyright and licence notice are kept.

The licence covers only the original material in this repository. ISO/IEC 27001 itself is copyrighted by ISO and IEC and is not reproduced here; buy the standard to see the full requirement and control text.

## Author

**Daksh Shah**: aspiring GRC / information security analyst. Portfolio project 1 of a series.
