#!/usr/bin/env python3
"""Import audit findings typed from a sample audit report into the NC log format,
and check each one against the Statement of Applicability and risk register.

Standard library only.

Input: a CSV you type from the report. Required columns: grade, clause_or_control,
finding. Optional columns: root_cause, correction, corrective_action, action_owner,
due_date, status, linked_risks. Grade is Major, Minor or OFI. Separate several
references with ";" (e.g. "A.8.5; Cl. 9.2").

Usage:
  python tools/import_findings.py findings.csv --source SAMPLE-2027-01 --date 2027-01-10
      checks the findings and prints the NC log rows (nothing is changed)
  python tools/import_findings.py findings.csv --source SAMPLE-2027-01 --date 2027-01-10 --out new-log.csv
      writes the checked rows to a new CSV in NC log format
  python tools/import_findings.py findings.csv --source SAMPLE-2027-01 --date 2027-01-10 --append
      appends them to this kit's NC log (then run tools/validate.py)

Exit code 0 = no problems, 1 = problems that block a clean import, 2 = bad input.
Warnings (such as a finding against a control the SoA marks Implemented) do not
block the import: they are the questions to ask about the report.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ANNEX_A = set(
    [f"5.{i}" for i in range(1, 38)]
    + [f"6.{i}" for i in range(1, 9)]
    + [f"7.{i}" for i in range(1, 15)]
    + [f"8.{i}" for i in range(1, 35)]
)
GRADES = {"major": "Major", "minor": "Minor", "ofi": "OFI"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
WEAK_ROOT_CAUSES = ("human error", "staff forgot", "oversight", "negligence", "lack of awareness")
CONTROL_REF = re.compile(r"^A\.?\s*(\d{1,2})\.(\d{1,2})(?:\.\d+)?$", re.I)
CLAUSE_REF = re.compile(r"^(?:Cl(?:ause)?\.?\s*)(\d{1,2})((?:\.\d+)*)(?:\s*[a-z]\))?$", re.I)


def find_one(pattern: str, kit: Path) -> Path:
    hits = sorted((kit / "docs").rglob(pattern))
    if len(hits) != 1:
        raise SystemExit(f"error: expected one file matching {pattern} in {kit}/docs, found {len(hits)}")
    return hits[0]


def load(path: Path) -> tuple[list[str], list[dict]]:
    with path.open(newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def split(value: str) -> list[str]:
    return [v.strip() for v in (value or "").split(";") if v.strip()]


def check_reference(ref: str, soa: dict, problems: list, warnings: list, label: str) -> None:
    m = CONTROL_REF.match(ref)
    if m:
        theme, num = int(m.group(1)), int(m.group(2))
        cid = f"{theme}.{num}"
        if theme not in (5, 6, 7, 8):
            problems.append(
                f"{label}: {ref} is not ISO 27001:2022 numbering (looks like 2013 Annex A); "
                "map it to a 2022 control first"
            )
            return
        if cid not in ANNEX_A:
            problems.append(f"{label}: {ref} is not one of the 93 Annex A controls")
            return
        row = soa.get(cid)
        if row is None:
            problems.append(f"{label}: control {cid} is missing from the SoA")
        elif row.get("applicable") == "No":
            warnings.append(
                f"{label}: control {cid} is EXCLUDED in the SoA; either the finding is out of "
                "scope or the exclusion needs re-assessing"
            )
        elif row.get("implementation_status") == "Implemented":
            warnings.append(
                f"{label}: SoA marks {cid} 'Implemented'; if the finding stands, the SoA status "
                "may be overstated (clause 6.1.3 d)"
            )
        return
    m = CLAUSE_REF.match(ref)
    if m:
        main_clause = int(m.group(1))
        if not 4 <= main_clause <= 10:
            problems.append(f"{label}: {ref}: only clauses 4 to 10 contain requirements")
        return
    problems.append(f"{label}: cannot read reference '{ref}'; write controls as A.x.y and clauses as Cl. x.y")


def next_number(existing_ids: list[str], kind: str) -> int:
    nums = [int(m.group(1)) for i in existing_ids if (m := re.fullmatch(rf"{kind}-(\d+)", i))]
    return max(nums, default=0) + 1


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("findings", help="CSV typed from the audit report")
    p.add_argument("--source", required=True, help="audit reference, e.g. SAMPLE-2027-01")
    p.add_argument("--date", required=True, help="date the findings were raised, YYYY-MM-DD")
    p.add_argument("--kit", default=str(ROOT), help="kit folder to check against (default: this repo)")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--out", help="write the NC log rows to this new CSV file")
    g.add_argument("--append", action="store_true", help="append to the kit's NC log")
    a = p.parse_args(argv)

    if not DATE.match(a.date):
        p.error("--date must be YYYY-MM-DD")
    kit = Path(a.kit).resolve()
    soa_path = find_one("*-SOA-01-statement-of-applicability.csv", kit)
    risk_path = find_one("*-RSK-03-risk-register.csv", kit)
    log_path = find_one("*-AUD-04-nonconformity-corrective-action-log.csv", kit)

    soa = {r["control_id"]: r for r in load(soa_path)[1]}
    risk_ids = {r["risk_id"] for r in load(risk_path)[1]}
    log_fields, log_rows = load(log_path)

    try:
        in_fields, findings = load(Path(a.findings))
    except FileNotFoundError:
        print(f"error: {a.findings} not found", file=sys.stderr)
        return 2
    missing_cols = {"grade", "clause_or_control", "finding"} - set(in_fields)
    if missing_cols:
        print(f"error: input is missing columns {sorted(missing_cols)}", file=sys.stderr)
        return 2
    if not findings:
        print("error: input has no findings", file=sys.stderr)
        return 2

    existing = [r["finding_id"] for r in log_rows]
    next_nc, next_ofi = next_number(existing, "NC"), next_number(existing, "OFI")
    problems: list[str] = []
    warnings: list[str] = []
    out_rows: list[dict] = []

    for line_no, f in enumerate(findings, start=2):
        label = f"line {line_no}"
        grade = GRADES.get((f.get("grade") or "").strip().lower())
        if grade is None:
            problems.append(f"{label}: grade '{f.get('grade')}' must be Major, Minor or OFI")
            grade = (f.get("grade") or "").strip()
            fid = f"??-{line_no}"
        elif grade == "OFI":
            fid, next_ofi = f"OFI-{next_ofi:02d}", next_ofi + 1
        else:
            fid, next_nc = f"NC-{next_nc:02d}", next_nc + 1
        label = f"{fid} ({label})"

        if not (f.get("finding") or "").strip():
            problems.append(f"{label}: finding text is empty")
        refs = split(f.get("clause_or_control", ""))
        if not refs:
            problems.append(f"{label}: no clause or control cited")
        for ref in refs:
            check_reference(ref, soa, problems, warnings, label)

        root = (f.get("root_cause") or "").strip()
        if grade == "OFI":
            root = root or "n/a (opportunity for improvement)"
        elif not root:
            warnings.append(f"{label}: no root cause yet; a nonconformity needs one before it can be closed")
        elif any(w in root.lower() for w in WEAK_ROOT_CAUSES):
            warnings.append(f"{label}: root cause '{root}' describes a symptom; ask why until you reach a process, owner or tool gap")
        if grade != "OFI" and not (f.get("corrective_action") or "").strip():
            warnings.append(f"{label}: no corrective action yet")

        links = split(f.get("linked_risks", ""))
        for rid in links:
            if rid not in risk_ids:
                problems.append(f"{label}: risk {rid} is not in the risk register")
        if not links and grade != "OFI":
            warnings.append(f"{label}: not linked to any risk; check whether a risk is missing from the register")

        due = (f.get("due_date") or "").strip()
        if due and not DATE.match(due):
            problems.append(f"{label}: due_date '{due}' is not YYYY-MM-DD")

        row = {k: "" for k in log_fields}
        row.update({
            "finding_id": fid,
            "source": a.source,
            "date_raised": a.date,
            "grade": grade,
            "clause_or_control": "; ".join(refs),
            "finding": (f.get("finding") or "").strip(),
            "root_cause": root,
            "correction": (f.get("correction") or "").strip() or ("n/a" if grade == "OFI" else ""),
            "corrective_action": (f.get("corrective_action") or "").strip(),
            "action_owner": (f.get("action_owner") or "").strip(),
            "due_date": due or a.date,
            "status": (f.get("status") or "").strip() or "Open",
            "linked_risks": ";".join(links),
        })
        out_rows.append(row)

    counts = {g: sum(1 for r in out_rows if r["grade"] == g) for g in ("Major", "Minor", "OFI")}
    print(f"Imported {len(out_rows)} finding(s) from {a.findings}: {counts}")
    print(f"Checked against {soa_path.relative_to(kit)} and {risk_path.relative_to(kit)}")
    if warnings:
        print(f"\nQuestions to ask ({len(warnings)}):")
        for w in warnings:
            print("  ?", w)
    if problems:
        print(f"\nProblems ({len(problems)}), fix these in the input first:")
        for e in problems:
            print("  -", e)
        print("\nNothing was written.")
        return 1

    due_defaulted = [r["finding_id"] for r, f in zip(out_rows, findings) if not (f.get("due_date") or "").strip()]
    if due_defaulted:
        print(f"\nNote: due_date set to {a.date} for {', '.join(due_defaulted)}; replace with real dates.")

    if a.append:
        with log_path.open("a", newline="", encoding="utf-8") as fh:
            csv.DictWriter(fh, fieldnames=log_fields).writerows(out_rows)
        print(f"\nAppended {len(out_rows)} row(s) to {log_path.relative_to(kit)}. Now run: python tools/validate.py")
    elif a.out:
        out = Path(a.out)
        if out.exists():
            print(f"error: {out} already exists; choose a new file name", file=sys.stderr)
            return 2
        with out.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=log_fields)
            w.writeheader()
            w.writerows(out_rows)
        print(f"\nWrote {len(out_rows)} row(s) to {out}")
    else:
        print("\nNC log rows (dry run, nothing written):")
        w = csv.DictWriter(sys.stdout, fieldnames=log_fields)
        w.writeheader()
        w.writerows(out_rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
