"""testsmells against fixture files whose expected findings are marked inline.

Run with: python -m unittest discover -s skills/engineering/testing/tests -v
"""

import importlib.machinery
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "testsmells"
FIXTURES = HERE / "fixtures" / "python"
LOADER = importlib.machinery.SourceFileLoader("testsmells_under_test", str(SCRIPT))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
testsmells = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = testsmells
LOADER.exec_module(testsmells)

EXPECT_RE = re.compile(r"#\s*expect:\s*(T\d{3})")


def expected_findings(path: Path) -> list[tuple[int, str]]:
    return [
        (number, match.group(1))
        for number, line in enumerate(path.read_text().splitlines(), start=1)
        if (match := EXPECT_RE.search(line))
    ]


def actual_findings(path: Path) -> list[tuple[int, str]]:
    findings = testsmells.check_file(path, testsmells.guess_internal(FIXTURES))
    return sorted((f.line, f.code) for f in findings)


class FixtureTest(unittest.TestCase):
    def test_slop_fixture_flags_exactly_the_marked_lines(self):
        path = FIXTURES / "test_slop.py"
        self.assertEqual(actual_findings(path), expected_findings(path))

    def test_clean_fixture_has_no_findings(self):
        self.assertEqual(actual_findings(FIXTURES / "test_clean.py"), [])


class InternalPackagesTest(unittest.TestCase):
    def test_guesses_packages_src_modules_and_project_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "pyproject.toml").write_text('[project]\nname = "order-service"\n')
            (root / "src" / "orders").mkdir(parents=True)
            (root / "src" / "orders" / "__init__.py").touch()
            (root / "src" / "settings.py").touch()
            (root / "tests").mkdir()
            (root / "tests" / "__init__.py").touch()
            (root / "scripts").mkdir()

            self.assertEqual(testsmells.guess_internal(root), {"orders", "settings", "order_service"})


class CliTest(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, check=False
        )

    def test_exits_1_with_findings_and_0_without(self):
        self.assertEqual(self.run_cli("--root", str(FIXTURES), str(FIXTURES / "test_slop.py")).returncode, 1)
        self.assertEqual(self.run_cli("--root", str(FIXTURES), str(FIXTURES / "test_clean.py")).returncode, 0)

    def test_directory_scan_finds_test_files_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "helpers.py").write_text("def test_like_helper():\n    pass\n")
            (root / "test_a.py").write_text("def test_a():\n    pass\n")
            (root / "b_test.py").write_text("def test_b():\n    pass\n")

            result = self.run_cli("--format", "json", "--root", tmp, tmp)

        paths = sorted(Path(f["path"]).name for f in json.loads(result.stdout)["findings"])
        self.assertEqual(paths, ["b_test.py", "test_a.py"])

    def test_internal_flag_replaces_the_guess(self):
        with tempfile.TemporaryDirectory() as tmp:
            test = Path(tmp) / "test_x.py"
            test.write_text('from unittest import mock\n\n@mock.patch("billing.charge")\ndef test_x(c):\n    assert c\n')

            result = self.run_cli("--internal", "billing", "--root", tmp, str(test))

        self.assertIn("T006", result.stdout)


if __name__ == "__main__":
    unittest.main()
