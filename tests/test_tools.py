"""Tests for tools/new_company.py and tools/import_findings.py (standard library only).

Run from the repository root:  python -m unittest discover -s tests -v
"""
import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "sample-findings.csv"
HEADER = "grade,clause_or_control,finding,root_cause,correction,corrective_action,action_owner,due_date,status,linked_risks\n"


def run(script: Path, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-I", str(script), *args],
        cwd=cwd or ROOT, capture_output=True, text=True, timeout=60,
    )


class KitCopy(unittest.TestCase):
    """Each test works on a throwaway copy of the kit, so the real files never change."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.kit = self.tmp / "kit"
        shutil.copytree(ROOT, self.kit, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write_input(self, body: str) -> Path:
        p = self.tmp / "findings.csv"
        p.write_text(HEADER + body, encoding="utf-8")
        return p

    def importer(self, *args: str) -> subprocess.CompletedProcess:
        return run(self.kit / "tools" / "import_findings.py", *args, "--kit", str(self.kit))


class TestValidator(KitCopy):
    def test_kit_passes(self):
        r = run(self.kit / "tools" / "validate.py")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("All checks passed.", r.stdout)


class TestNewCompany(KitCopy):
    def test_creates_blank_kit(self):
        out = self.tmp / "acme"
        r = run(self.kit / "tools" / "new_company.py", "--name", "Acme Logistics", "--prefix", "ac", "--out", str(out))
        self.assertEqual(r.returncode, 0, r.stderr)
        soa = out / "docs" / "03-statement-of-applicability" / "AC-SOA-01-statement-of-applicability.csv"
        with soa.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 93)
        self.assertTrue(all(r["control_title"] and r["theme"] for r in rows))
        self.assertTrue(all(r["applicable"] == "" and r["linked_risks"] == "" for r in rows))
        for reg in ("02-risk-management/AC-RSK-02-asset-inventory.csv",
                    "02-risk-management/AC-RSK-03-risk-register.csv",
                    "05-internal-audit/AC-AUD-04-nonconformity-corrective-action-log.csv"):
            lines = (out / "docs" / reg).read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), 1, reg)  # header only
        for p in (out / "docs").rglob("*"):
            if p.is_file():
                self.assertNotIn("Fernleaf", p.read_text(encoding="utf-8"), p)
                self.assertNotIn("FP-", p.name)
        md = (out / "docs" / "04-policies" / "AC-POL-05-supplier-security-policy.md").read_text(encoding="utf-8")
        self.assertTrue(md.startswith("# AC-POL-05: Supplier Security Policy"))
        self.assertIn("TODO", md)

    def test_new_kit_validator_lists_todos_without_crashing(self):
        out = self.tmp / "acme"
        run(self.kit / "tools" / "new_company.py", "--name", "Acme", "--prefix", "AC", "--out", str(out))
        r = run(out / "tools" / "validate.py", cwd=out)
        self.assertEqual(r.returncode, 1)
        self.assertIn("Acme ISMS kit", r.stdout)
        self.assertIn("SoA 5.1: missing justification", r.stdout)
        self.assertNotIn("Traceback", r.stderr)

    def test_refuses_non_empty_folder_and_bad_prefix(self):
        out = self.tmp / "busy"
        out.mkdir()
        (out / "keep.txt").write_text("x")
        r = run(self.kit / "tools" / "new_company.py", "--name", "A", "--prefix", "AC", "--out", str(out))
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(sorted(p.name for p in out.iterdir()), ["keep.txt"])
        r = run(self.kit / "tools" / "new_company.py", "--name", "A", "--prefix", "A1", "--out", str(self.tmp / "x"))
        self.assertNotEqual(r.returncode, 0)

    def test_refuses_output_inside_repo(self):
        r = run(self.kit / "tools" / "new_company.py", "--name", "A", "--prefix", "AC", "--out", str(self.kit / "acme"))
        self.assertNotEqual(r.returncode, 0)
        self.assertFalse((self.kit / "acme").exists())


class TestImportFindings(KitCopy):
    ARGS = ("--source", "SAMPLE-2027-01", "--date", "2027-01-10")

    def test_dry_run_numbers_after_existing_log(self):
        r = self.importer(str(EXAMPLE), *self.ARGS)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("NC-09,SAMPLE-2027-01", r.stdout)
        self.assertIn("NC-10,", r.stdout)
        self.assertIn("OFI-07,", r.stdout)
        self.assertIn("nothing written", r.stdout)
        self.assertIn("SoA marks 5.17 'Implemented'", r.stdout)

    def test_append_keeps_kit_valid(self):
        r = self.importer(str(EXAMPLE), *self.ARGS, "--append")
        self.assertEqual(r.returncode, 0, r.stdout)
        v = run(self.kit / "tools" / "validate.py")
        self.assertEqual(v.returncode, 0, v.stdout)
        self.assertIn("'Major': 2", v.stdout)

    def test_out_writes_new_file_only(self):
        out = self.tmp / "new-log.csv"
        r = self.importer(str(EXAMPLE), *self.ARGS, "--out", str(out))
        self.assertEqual(r.returncode, 0, r.stdout)
        with out.open(newline="", encoding="utf-8") as f:
            self.assertEqual(len(list(csv.DictReader(f))), 3)
        r = self.importer(str(EXAMPLE), *self.ARGS, "--out", str(out))
        self.assertEqual(r.returncode, 2)

    def test_2013_numbering_blocks_import(self):
        p = self.write_input('Minor,A.9.2.1,"User registration not done",Process gap,,Fix,CISO,2027-02-01,Open,R-02\n')
        r = self.importer(str(p), *self.ARGS, "--append")
        self.assertEqual(r.returncode, 1)
        self.assertIn("2013", r.stdout)
        self.assertIn("Nothing was written", r.stdout)

    def test_excluded_control_and_weak_root_cause_are_flagged(self):
        p = self.write_input('Minor,A.8.30,"Agency code not reviewed",Human error,,Fix,CTO,2027-02-01,Open,R-14\n')
        r = self.importer(str(p), *self.ARGS)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("EXCLUDED in the SoA", r.stdout)
        self.assertIn("describes a symptom", r.stdout)

    def test_unknown_risk_bad_grade_and_bad_clause_block(self):
        p = self.write_input(
            'Minor,A.8.8,"x",Cause,,Fix,SRE,2027-02-01,Open,R-99\n'
            'Severe,A.8.8,"y",Cause,,Fix,SRE,2027-02-01,Open,R-03\n'
            'Minor,Cl. 2,"z",Cause,,Fix,SRE,2027-02-01,Open,R-03\n'
        )
        r = self.importer(str(p), *self.ARGS)
        self.assertEqual(r.returncode, 1)
        self.assertIn("R-99 is not in the risk register", r.stdout)
        self.assertIn("must be Major, Minor or OFI", r.stdout)
        self.assertIn("only clauses 4 to 10", r.stdout)

    def test_missing_column_is_bad_input(self):
        p = self.tmp / "bad.csv"
        p.write_text("grade,finding\nMinor,x\n", encoding="utf-8")
        r = self.importer(str(p), *self.ARGS)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
