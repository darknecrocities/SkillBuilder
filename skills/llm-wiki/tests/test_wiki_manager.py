#!/usr/bin/env python3
"""Unit tests for /llm-wiki wiki_manager.py."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "wiki_manager.py"


class TestWikiManager(unittest.TestCase):
    def test_init_reindex_and_lint_broken_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "kb"
            subprocess.run([sys.executable, str(SCRIPT), "init", "--root", str(root)], check=True)
            self.assertTrue((root / "raw").is_dir())
            self.assertTrue((root / "SCHEMA.md").is_file())

            (root / "wiki" / "concepts" / "auth.md").write_text(
                "# Auth\n\nUses [[tokens]] and [[missing-page]].\n", encoding="utf-8"
            )
            (root / "wiki" / "concepts" / "tokens.md").write_text(
                "# Tokens\n\nShort-lived JWT rotation.\n", encoding="utf-8"
            )

            subprocess.run([sys.executable, str(SCRIPT), "reindex", "--root", str(root)], check=True)
            idx = (root / "wiki" / "index.md").read_text(encoding="utf-8")
            self.assertIn("[[auth]]", idx)
            self.assertIn("[[tokens]]", idx)

            res = subprocess.run(
                [sys.executable, str(SCRIPT), "lint", "--root", str(root), "--json"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            self.assertEqual(len(report["broken_links"]), 1)
            self.assertEqual(report["broken_links"][0]["missing_target"], "missing-page")
            self.assertEqual(report["unindexed_pages"], [])


if __name__ == "__main__":
    unittest.main()
