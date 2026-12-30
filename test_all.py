"""Make `python -m unittest` work from the repository root.

Each project is a standalone folder whose tests import their own modules, so plain
discovery finds nothing here. This runs every suite in its folder, in a separate process.
"""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SUITES = sorted({p.parent for base in ("projects", "tools")
                 for p in (ROOT / base).rglob("test_*.py")})


class AllSuites(unittest.TestCase):
    def test_every_suite(self):
        self.assertTrue(SUITES, "no test suites found")
        for folder in SUITES:
            with self.subTest(suite=str(folder.relative_to(ROOT))):
                run = subprocess.run([sys.executable, "-m", "unittest"], cwd=folder,
                                     capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)
                # Python before 3.12 exits with 0 even when no test ran.
                ran = re.search(r"^Ran (\d+) test", run.stderr, re.M)
                self.assertTrue(ran and int(ran[1]) > 0, "suite ran 0 tests")


if __name__ == "__main__":
    unittest.main()
