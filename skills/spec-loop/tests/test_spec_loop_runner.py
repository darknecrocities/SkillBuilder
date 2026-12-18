#!/usr/bin/env python3
"""Unit tests for /spec-loop spec_loop_runner.py."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "spec_loop_runner.py"


class TestSpecLoopRunner(unittest.TestCase):
    def test_init_and_bounded_pass_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(
                [sys.executable, str(SCRIPT), "init", "--root", str(root), "--slug", "demo", "--verify-cmd", "python3 -c \"assert 1 == 1\""],
                check=True,
            )
            spec_dir = root / "specs" / "demo"
            self.assertTrue((spec_dir / "SPEC.md").is_file())
            self.assertTrue((spec_dir / "TASKS.json").is_file())

            res_ok = subprocess.run(
                [sys.executable, str(SCRIPT), "run", "--spec-dir", str(spec_dir), "--max-iterations", "2", "--cwd", str(root)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(res_ok.returncode, 0, res_ok.stderr)

            # Mutate verify_cmd to failing command and ensure bounded stop
            data = json.loads((spec_dir / "TASKS.json").read_text(encoding="utf-8"))
            data["verify_cmd"] = "python3 -c \"import sys; sys.exit(1)\""
            (spec_dir / "TASKS.json").write_text(json.dumps(data), encoding="utf-8")

            res_fail = subprocess.run(
                [sys.executable, str(SCRIPT), "run", "--spec-dir", str(spec_dir), "--max-iterations", "2", "--cwd", str(root)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(res_fail.returncode, 1)
            self.assertIn("Exhausted max_iterations=2", res_fail.stderr)


if __name__ == "__main__":
    unittest.main()
