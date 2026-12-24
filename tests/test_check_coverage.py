import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "skills/phased-development/scripts/check_coverage.py"
PROMPT = "# Phase\n1. not a requirement\n\n## 10. Requirements\n\nA. Group\n1. One.\n2. Two.\n\nB. Group\n3. Three.\n\n## 11. Scenarios\n1. x\n4. y\n"
TESTS = "def test_a():\n    pass\n\ndef test_b():\n    pass\n\n# def test_gone():\n"
HEAD = "| No. | Requirement | Test | Result |\n|---|---|---|---|\n"


class CheckCoverage(unittest.TestCase):
    def run_it(self, coverage, prompt=PROMPT, args=None, extra=None):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "tests").mkdir()
            (root / "tests/test_x.py").write_text(TESTS)
            (root / "tests/test_y.py").write_text("def test_c():\n    pass\n")
            for name, text in (extra or {}).items():
                (root / name).parent.mkdir(exist_ok=True)
                (root / name).write_text(text)
            (root / "p.md").write_text(prompt)
            (root / "c.md").write_text(coverage)
            r = subprocess.run([sys.executable, str(SCRIPT), "--root", d, *(args or ["--prompt", str(root / "p.md")]),
                                str(root / "c.md")], capture_output=True, text=True)
            return r.returncode, r.stdout + r.stderr

    def test_complete(self):
        code, out = self.run_it(HEAD + "| 1 | One | `tests/test_x.py` · `test_a` | verified |\n| 2-3 | Rest | `test_b` | verified |\n")
        self.assertEqual(code, 0, out)
        self.assertIn("3 requirements (1-3); 3 cite a test", out)

    def test_unusual_test_file_name(self):
        row = HEAD + "| 1 | One | `checks/check_z.py` · `test_z` | ok |\n| 2-3 | Rest | `test_z` | ok |\n"
        code, out = self.run_it(row, extra={"checks/check_z.py": "class Z:\n    def test_z(self):\n        pass\n"})
        self.assertEqual(code, 0, out)
        code, out = self.run_it(row, extra={"checks/check_z.py": "def test_other():\n    pass\n"})
        self.assertEqual(code, 1)
        self.assertIn("missing test test_z", out)

    def test_missing_row(self):
        code, out = self.run_it(HEAD + "| 1 | One | `test_a` | ok |\n| 3 | Three | `test_b` | ok |\n")
        self.assertEqual(code, 1)
        self.assertIn("without a row: 2", out)

    def test_row_without_test(self):
        code, out = self.run_it(HEAD + "| 1 | One | `test_a` | ok |\n| 2 | Two | by eye | ok |\n| 3 | Three | `test_b` | ok |\n")
        self.assertEqual(code, 1)
        self.assertIn("cite no test: 2", out)

    def test_invented_and_commented_tests(self):
        code, out = self.run_it(HEAD + "| 1 | One | `test_invented` | ok |\n| 2 | Two | `test_gone` | ok |\n| 3 | Three | `test_b` | ok |\n")
        self.assertEqual(code, 1)
        self.assertIn("missing test test_invented", out)
        self.assertIn("missing test test_gone", out)

    def test_wrong_and_missing_file(self):
        code, out = self.run_it(HEAD + "| 1 | One | `test_y.py` · `test_a` | ok |\n| 2 | Two | `test_z.py` · `test_b` | ok |\n| 3 | T | `test_c` | ok |\n")
        self.assertEqual(code, 1)
        self.assertIn("test_a is not in test_y.py; found in test_x.py", out)
        self.assertIn("missing file test_z.py", out)

    def test_aliases(self):
        keys = "X = [test_x.py](tests/test_x.py), Y = [test_y.py](tests/test_y.py)\n\n"
        code, out = self.run_it(keys + HEAD + "| 1 | One | X · `test_a` | ok |\n| 2 | Two | `X:test_b` | ok |\n| 3 | T | Y · `test_a` | ok |\n")
        self.assertEqual(code, 1)
        self.assertEqual(out.count("\n- "), 1, out)
        self.assertIn("test_a is not in test_y.py", out)

    def test_explicit_name(self):
        keys = "X = [test_x.py](tests/test_x.py)\n\n"
        rows = "| 1 | One | `X:helper` | ok |\n| 2 | Two | `test_x.py::nope` | ok |\n| 3 | T | `X:test_a` | ok |\n"
        code, out = self.run_it(keys + HEAD + rows)
        self.assertEqual(code, 1)
        self.assertIn("missing test helper", out)
        self.assertIn("missing test nope", out)

    def test_gap_in_prompt_and_expect(self):
        code, out = self.run_it(HEAD + "| 1 | One | `test_a` | ok |\n| 3 | T | `test_b` | ok |\n", "## Requisitos\n1. a\n3. b\n")
        self.assertEqual(code, 0, out)
        self.assertIn("skipped in the prompt's list: 2", out)
        self.assertEqual(self.run_it(HEAD + "| 1 | One | `test_a` | ok |\n", args=["--expect", "1-2"])[0], 1)

    def test_untitled_list(self):
        prompt = "Intro\n1. x\n2. y\n\nEach item is a requirement.\n" + "".join(f"{n}. r\n" for n in range(1, 7)) + "\n1. z\n"
        code, out = self.run_it(HEAD + "| 1-5 | All | `test_a` | ok |\n", prompt)
        self.assertEqual(code, 1)
        self.assertIn("without a row: 6", out)
        self.assertIn("longest numbered list (1-6)", out)

    def test_no_requirements(self):
        self.assertEqual(self.run_it(HEAD, "# Nothing\n")[0], 2)


if __name__ == "__main__":
    unittest.main()
