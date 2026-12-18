#!/usr/bin/env python3
"""Unit tests for /retro git_retro.py."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "git_retro.py"


class TestGitRetro(unittest.TestCase):
    def test_retro_counts_commits_and_test_ratio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.email", "dev@example.com"], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.name", "Dev"], check=True)

            (repo / "app.py").write_text("print('hi')\n", encoding="utf-8")
            (repo / "test_app.py").write_text("assert True\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "."], check=True)
            subprocess.run(["git", "-C", str(repo), "commit", "-q", "-m", "feat: init"], check=True)

            res = subprocess.run(
                [sys.executable, str(SCRIPT), "--repo", str(repo), "--days", "7", "--json"],
                capture_output=True, text=True, check=True,
            )
            data = json.loads(res.stdout)
            self.assertEqual(data["commits"], 1)
            self.assertEqual(data["insertions"], 2)
            self.assertEqual(data["test_touch_ratio_pct"], 50.0)


if __name__ == "__main__":
    unittest.main()
