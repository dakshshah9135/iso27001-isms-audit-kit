#!/usr/bin/env python3
"""Consistency checks for the Fernleaf ISMS kit.

Standard library only. Exit code 0 = all checks passed, 1 = errors found.

Checks:
  * SoA contains exactly the 93 ISO/IEC 27001:2022 Annex A controls, once each
  * every SoA row has a justification; exclusions are 'Not applicable'
  * risk scores = likelihood x impact and ratings match FP-RSK-01 bands
  * risk -> control links point to applicable SoA controls, and the SoA's
    linked_risks column matches the risk register exactly (both directions)
  * asset and risk IDs referenced anywhere exist
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ASSETS = DOCS / "02-risk-management" / "FP-RSK-02-asset-inventory.csv"
RISKS = DOCS / "02-risk-management" / "FP-RSK-03-risk-register.csv"
SOA = DOCS / "03-statement-of-applicability" / "FP-SOA-01-statement-of-applicability.csv"
NCLOG = DOCS / "05-internal-audit" / "FP-AUD-04-nonconformity-corrective-action-log.csv"

ANNEX_A = (
    [f"5.{i}" for i in range(1, 38)]
    + [f"6.{i}" for i in range(1, 9)]
    + [f"7.{i}" for i in range(1, 15)]
    + [f"8.{i}" for i in range(1, 35)]
)
THEMES = {"5": "Organizational", "6": "People", "7": "Physical", "8": "Technological"}
RISK_STATUSES = {"Planned", "In progress", "Implemented", "Accepted"}
SOA_STATUSES = {"Implemented", "Partially implemented", "Planned", "Not applicable"}
REASONS = {"RT", "LR", "CO", "BP"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def load(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split(value: str) -> list[str]:
    return [v.strip() for v in value.split(";") if v.strip()]


def rating(score: int) -> str:
    if score <= 4:
        return "Low"
    if score <= 9:
        return "Medium"
    if score <= 16:
        return "High"
    return "Critical"


# ------------------------------------------------------------------ assets
assets = load(ASSETS)
asset_ids = {a["asset_id"] for a in assets}
if len(asset_ids) != len(assets):
    err("Asset inventory: duplicate asset_id values")

# ------------------------------------------------------------------ risks
risks = load(RISKS)
risk_ids = {r["risk_id"] for r in risks}
if len(risk_ids) != len(risks):
    err("Risk register: duplicate risk_id values")

risk_to_controls: dict[str, set[str]] = {}
used_assets: set[str] = set()
for r in risks:
    rid = r["risk_id"]
    for prefix in ("current", "target"):
        L, I = int(r[f"{prefix}_likelihood"]), int(r[f"{prefix}_impact"])
        if not (1 <= L <= 5 and 1 <= I <= 5):
            err(f"{rid}: {prefix} likelihood/impact out of range 1-5")
        if int(r[f"{prefix}_score"]) != L * I:
            err(f"{rid}: {prefix}_score {r[f'{prefix}_score']} != {L}x{I}")
        if r[f"{prefix}_rating"] != rating(L * I):
            err(f"{rid}: {prefix}_rating '{r[f'{prefix}_rating']}' should be '{rating(L * I)}'")
    if int(r["target_score"]) > int(r["current_score"]):
        err(f"{rid}: target risk is higher than current risk")
    if r["target_rating"] == "Critical":
        err(f"{rid}: Critical target risk cannot be accepted (FP-RSK-01 s.7)")
    if r["treatment_option"] == "Retain" and r["current_score"] != r["target_score"]:
        err(f"{rid}: 'Retain' risks should have target = current")
    if r["treatment_status"] not in RISK_STATUSES:
        err(f"{rid}: unknown treatment_status '{r['treatment_status']}'")
    for field in ("target_date", "last_reviewed"):
        if not DATE.match(r[field]):
            err(f"{rid}: {field} '{r[field]}' is not YYYY-MM-DD")
    for a in split(r["assets"]):
        used_assets.add(a)
        if a not in asset_ids:
            err(f"{rid}: unknown asset {a}")
    risk_to_controls[rid] = set(split(r["annex_a_controls"]))
    if not risk_to_controls[rid]:
        err(f"{rid}: no Annex A controls listed")

# ------------------------------------------------------------------ SoA
soa = load(SOA)
soa_by_id = {}
for row in soa:
    cid = row["control_id"]
    if cid in soa_by_id:
        err(f"SoA: duplicate control {cid}")
    soa_by_id[cid] = row

missing = [c for c in ANNEX_A if c not in soa_by_id]
extra = [c for c in soa_by_id if c not in ANNEX_A]
if missing:
    err(f"SoA: missing controls {missing}")
if extra:
    err(f"SoA: unknown controls {extra}")

for cid, row in soa_by_id.items():
    if cid in ANNEX_A and row["theme"] != THEMES[cid.split(".")[0]]:
        err(f"SoA {cid}: theme '{row['theme']}' should be '{THEMES[cid.split('.')[0]]}'")
    if not row["justification"].strip():
        err(f"SoA {cid}: missing justification")
    if row["implementation_status"] not in SOA_STATUSES:
        err(f"SoA {cid}: unknown status '{row['implementation_status']}'")
    if row["applicable"] == "No":
        if row["implementation_status"] != "Not applicable":
            err(f"SoA {cid}: excluded control must be 'Not applicable'")
        if row["linked_risks"]:
            err(f"SoA {cid}: excluded control cannot treat risks")
    elif row["applicable"] == "Yes":
        codes = set(split(row["inclusion_reasons"]))
        if not codes or not codes <= REASONS:
            err(f"SoA {cid}: inclusion_reasons must be from {sorted(REASONS)}")
        if ("RT" in codes) != bool(row["linked_risks"]):
            err(f"SoA {cid}: 'RT' reason and linked_risks must go together")
        if row["implementation_status"] == "Not applicable":
            err(f"SoA {cid}: applicable control marked 'Not applicable'")
    else:
        err(f"SoA {cid}: applicable must be Yes/No")

# both directions: risk register <-> SoA linked_risks
expected: dict[str, set[str]] = {}
for rid, ctrls in risk_to_controls.items():
    for c in ctrls:
        expected.setdefault(c, set()).add(rid)
        if c not in soa_by_id:
            err(f"{rid}: control {c} is not an Annex A control")
        elif soa_by_id[c]["applicable"] != "Yes":
            err(f"{rid}: control {c} is excluded in the SoA")
for cid, row in soa_by_id.items():
    listed = set(split(row["linked_risks"]))
    if listed != expected.get(cid, set()):
        err(f"SoA {cid}: linked_risks {sorted(listed)} != risk register {sorted(expected.get(cid, set()))}")

# ------------------------------------------------------------------ NC log
ncs = load(NCLOG)
for n in ncs:
    fid = n["finding_id"]
    if n["grade"] not in {"Major", "Minor", "OFI"}:
        err(f"{fid}: unknown grade '{n['grade']}'")
    for rid in split(n["linked_risks"]):
        if rid not in risk_ids:
            err(f"{fid}: unknown risk {rid}")
    if n["grade"] != "OFI" and (not n["root_cause"].strip() or n["root_cause"].startswith("n/a")):
        err(f"{fid}: nonconformities need a root cause")
    if n["status"].startswith("Closed") and not n["completion_date"]:
        err(f"{fid}: closed finding without completion_date")
    for field in ("date_raised", "due_date"):
        if not DATE.match(n[field]):
            err(f"{fid}: {field} '{n[field]}' is not YYYY-MM-DD")

# ------------------------------------------------------------------ report
applicable = [r for r in soa if r["applicable"] == "Yes"]
print("Fernleaf ISMS kit - consistency check")
print(f"  Assets: {len(assets)} ({len(asset_ids - used_assets)} not referenced by any risk)")
print(f"  Risks:  {len(risks)}")
print("    current:", dict(Counter(r["current_rating"] for r in risks)))
print("    target: ", dict(Counter(r["target_rating"] for r in risks)))
print(f"  SoA:    {len(soa)} controls, {len(applicable)} applicable, {len(soa) - len(applicable)} excluded")
print("    status:", dict(Counter(r["implementation_status"] for r in soa)))
print(f"  Audit findings: {dict(Counter(n['grade'] for n in ncs))}")

if errors:
    print(f"\nFAILED - {len(errors)} problem(s):")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("\nAll checks passed.")
