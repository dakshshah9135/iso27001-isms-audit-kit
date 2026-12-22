#!/usr/bin/env python3
"""Create a blank ISMS kit for a new company from this repository's structure.

Standard library only. The new kit keeps the folder layout, the CSV columns,
the 93 Annex A control IDs, titles and themes, the Markdown section headings
and a copy of validate.py. All Fernleaf content is left out.

Usage:
  python tools/new_company.py --name "Acme Logistics" --prefix AC --out ../acme-isms

Then run, inside the new folder:
  python tools/validate.py
The first run fails on purpose: every error is something still to fill in.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OLD_PREFIX = "FP-"
OLD_NAMES = ("Fernleaf Payments Pvt. Ltd.", "Fernleaf Payments", "Fernleaf")

# CSVs whose rows are wiped (header kept)
EMPTY_REGISTERS = [
    "02-risk-management/FP-RSK-02-asset-inventory.csv",
    "02-risk-management/FP-RSK-03-risk-register.csv",
    "05-internal-audit/FP-AUD-04-nonconformity-corrective-action-log.csv",
]
SOA = "03-statement-of-applicability/FP-SOA-01-statement-of-applicability.csv"
SOA_KEEP = ("control_id", "control_title", "theme")
WORKFLOW = """name: Validate ISMS registers

on:
  push:
  pull_request:

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Run consistency checks
        run: python tools/validate.py
"""


def rename(text: str, prefix: str, name: str) -> str:
    text = text.replace(OLD_PREFIX, f"{prefix}-")
    for old in OLD_NAMES:
        text = text.replace(old, name)
    return text


def blank_register(src: Path, dst: Path) -> int:
    with src.open(newline="", encoding="utf-8") as f:
        header = next(csv.reader(f))
    with dst.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(header)
    return 0


def blank_soa(src: Path, dst: Path) -> int:
    with src.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)
    with dst.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: (r[k] if k in SOA_KEEP else "") for k in fields})
    return len(rows)


def blank_markdown(src: Path, dst: Path, prefix: str, name: str) -> None:
    """Keep the title and section headings; replace everything else with TODOs."""
    out: list[str] = []
    for line in src.read_text(encoding="utf-8").splitlines():
        if re.match(r"^#{1,6} ", line):
            heading = rename(line, prefix, name)
            if out:
                out.append("")
            out.append(heading)
            out.append("")
            if line.startswith("# "):
                out.append(f"_Document owner, version, approver and approval date: TODO for {name}._")
            else:
                out.append(f"_TODO: write this section for {name}._")
    dst.write_text("\n".join(out) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--name", required=True, help='company name, e.g. "Acme Logistics"')
    p.add_argument("--prefix", required=True, help="2-4 capital letters for document IDs, e.g. AC")
    p.add_argument("--out", required=True, help="folder to create (must not exist or be empty)")
    a = p.parse_args(argv)

    prefix = a.prefix.strip().upper()
    if not re.fullmatch(r"[A-Z]{2,4}", prefix):
        p.error("--prefix must be 2 to 4 letters, e.g. AC")
    name = a.name.strip()
    if not name:
        p.error("--name must not be empty")
    out = Path(a.out).resolve()
    if out == ROOT or ROOT in out.parents:
        p.error("--out must be outside this repository")
    if out.exists() and any(out.iterdir()):
        p.error(f"{out} already exists and is not empty")

    (out / "docs").mkdir(parents=True, exist_ok=True)
    made: list[str] = []
    for src in sorted(DOCS.rglob("*")):
        if src.is_dir():
            continue
        rel = src.relative_to(DOCS).as_posix()
        dst = out / "docs" / rename(rel, prefix, name)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if rel in EMPTY_REGISTERS:
            blank_register(src, dst)
        elif rel == SOA:
            n = blank_soa(src, dst)
            if n != 93:
                print(f"warning: source SoA has {n} rows, expected 93", file=sys.stderr)
        elif src.suffix == ".md":
            blank_markdown(src, dst, prefix, name)
        else:
            continue
        made.append(dst.relative_to(out).as_posix())

    # validator, with file names and the kit name changed
    (out / "tools").mkdir(exist_ok=True)
    v = (ROOT / "tools" / "validate.py").read_text(encoding="utf-8")
    v = v.replace(OLD_PREFIX, f"{prefix}-").replace("Fernleaf ISMS kit", f"{name} ISMS kit")
    (out / "tools" / "validate.py").write_text(v, encoding="utf-8")
    made.append("tools/validate.py")

    (out / ".github" / "workflows").mkdir(parents=True, exist_ok=True)
    (out / ".github" / "workflows" / "validate.yml").write_text(WORKFLOW, encoding="utf-8")
    made.append(".github/workflows/validate.yml")

    (out / "README.md").write_text(
        f"# {name}: ISO/IEC 27001:2022 ISMS\n\n"
        f"Blank ISMS kit created from the structure of the Fernleaf example kit.\n\n"
        "Fill it in this order: company profile, context and scope, asset inventory, "
        "risk method, risk register, SoA, treatment plan, policies, internal audit, "
        "NC log, document register.\n\n"
        "Run `python tools/validate.py` after every change to a CSV. "
        "Until the registers are filled in, every error it prints is a to-do item.\n",
        encoding="utf-8",
    )
    made.append("README.md")

    print(f"Created blank kit for {name} in {out}")
    print(f"  {len(made)} files, document prefix {prefix}-")
    print("  SoA: 93 controls with IDs, titles and themes; all other columns blank")
    print("Next: fill docs/00-company-profile.md, then run python tools/validate.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
