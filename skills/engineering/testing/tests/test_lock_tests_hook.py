"""lock-tests-hook run as Claude Code would run it: JSON on stdin, exit code out.

Run with: python -m unittest discover -s skills/engineering/testing/tests -v
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parents[1] / "scripts" / "lock-tests-hook"

LOCKS = """\
# approved for the bulk discount feature
tests/acceptance/*
tests/test_pricing.py  # case table from the plan
"""

CASES = [
    # (name, tool, file under the project, file exists, expected exit code)
    ("locked file by exact path", "Edit", "tests/test_pricing.py", True, 2),
    ("locked file under a directory glob", "Write", "tests/acceptance/orders/test_bulk.py", True, 2),
    ("locked notebook", "NotebookEdit", "tests/acceptance/cases.ipynb", True, 2),
    ("unlocked test", "Edit", "tests/test_cart.py", True, 0),
    ("production code", "Edit", "src/pricing.py", True, 0),
    ("new file under a locked glob", "Write", "tests/acceptance/test_new.py", False, 0),
]


class LockTestsHookTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / ".claude").mkdir()
        (self.root / ".claude" / "locked-tests").write_text(LOCKS)

    def tearDown(self):
        self.tmp.cleanup()

    def run_hook(self, tool, relative, *, absolute=True):
        key = "notebook_path" if tool == "NotebookEdit" else "file_path"
        target = str(self.root / relative) if absolute else relative
        event = {"tool_name": tool, "tool_input": {key: target}, "cwd": str(self.root)}
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.root)}
        return subprocess.run(
            [sys.executable, str(HOOK)], input=json.dumps(event), capture_output=True, text=True, env=env
        )

    def touch(self, relative):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()

    def test_cases(self):
        for name, tool, relative, exists, expected in CASES:
            with self.subTest(name):
                if exists:
                    self.touch(relative)
                self.assertEqual(self.run_hook(tool, relative).returncode, expected)

    def test_block_message_names_the_file_and_the_glob(self):
        self.touch("tests/test_pricing.py")

        result = self.run_hook("Edit", "tests/test_pricing.py")

        self.assertIn("tests/test_pricing.py", result.stderr)
        self.assertIn("'tests/test_pricing.py' in .claude/locked-tests", result.stderr)

    def test_relative_path_resolves_against_project_root(self):
        self.touch("tests/test_pricing.py")

        self.assertEqual(self.run_hook("Edit", "tests/test_pricing.py", absolute=False).returncode, 2)

    def test_no_lock_file_allows_everything(self):
        (self.root / ".claude" / "locked-tests").unlink()
        self.touch("tests/test_pricing.py")

        self.assertEqual(self.run_hook("Edit", "tests/test_pricing.py").returncode, 0)


if __name__ == "__main__":
    unittest.main()
