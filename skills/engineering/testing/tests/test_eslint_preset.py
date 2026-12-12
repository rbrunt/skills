"""The ESLint preset against fixture files whose expected reports are marked inline.

Installs ESLint and the plugins from npm into a temporary directory, so it is
opt-in:

  TESTING_SKILL_NODE=1 python -m unittest discover -s skills/engineering/testing/tests -v
"""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRESET = HERE.parent / "templates" / "eslint-tests.mjs"
FIXTURES = HERE / "fixtures" / "typescript"
PACKAGES = ["eslint@9", "@vitest/eslint-plugin@1", "eslint-plugin-testing-library@7"]
EXPECT_RE = re.compile(r"//\s*expect:\s*(.+)$")
CONFIG = """\
import testRules from "./eslint-tests.mjs";
export default [
  { languageOptions: { parserOptions: { ecmaFeatures: { jsx: true } } } },
  ...testRules,
];
"""


def expected_reports(path: Path) -> list[tuple[int, str]]:
    reports = []
    for number, line in enumerate(path.read_text().splitlines(), start=1):
        if match := EXPECT_RE.search(line):
            reports.extend((number, rule) for rule in match.group(1).split())
    return sorted(reports)


@unittest.skipUnless(os.environ.get("TESTING_SKILL_NODE") and shutil.which("npm"), "set TESTING_SKILL_NODE=1")
class EslintPresetTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        (cls.dir / "package.json").write_text('{"type": "module", "private": true}')
        subprocess.run(
            ["npm", "install", "--silent", "--no-audit", "--no-fund", *PACKAGES], cwd=cls.dir, check=True
        )
        shutil.copy(PRESET, cls.dir / PRESET.name)
        (cls.dir / "eslint.config.mjs").write_text(CONFIG)
        for fixture in FIXTURES.iterdir():
            shutil.copy(fixture, cls.dir / fixture.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def lint(self, name: str) -> list[tuple[int, str]]:
        result = subprocess.run(
            ["npx", "eslint", "--format", "json", name], cwd=self.dir, capture_output=True, text=True, check=False
        )
        messages = json.loads(result.stdout)[0]["messages"]
        return sorted((m["line"], m["ruleId"]) for m in messages)

    def test_slop_fixture_reports_exactly_the_marked_lines(self):
        self.assertEqual(self.lint("slop.test.jsx"), expected_reports(FIXTURES / "slop.test.jsx"))

    def test_clean_fixture_has_no_reports(self):
        self.assertEqual(self.lint("clean.test.jsx"), [])


if __name__ == "__main__":
    unittest.main()
