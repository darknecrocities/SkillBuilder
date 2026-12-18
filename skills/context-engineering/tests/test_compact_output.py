#!/usr/bin/env python3
"""Unit tests for /context-engineering compact_output.py."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import compact_output as co  # noqa: E402


class TestCompactOutput(unittest.TestCase):
    def test_compresses_noise_and_preserves_errors(self) -> None:
        lines = ["\x1b[32mStarting build...\x1b[0m"]
        lines += ["Compiling [1/200] crate_a"] * 40
        lines += [f"INFO step {i} ok" for i in range(120)]
        lines.append("ERROR: AssertionError in test_auth_login line 42")
        lines += [f"INFO cleanup {i}" for i in range(40)]
        lines.append("FAILED (1 error)")
        raw = "\n".join(lines)

        out, before, after = co.compress_text(raw, max_lines=40)
        self.assertIn("AssertionError in test_auth_login", out)
        self.assertIn("FAILED (1 error)", out)
        self.assertNotIn("\x1b[32m", out)
        self.assertLess(after, before * 0.45)


if __name__ == "__main__":
    unittest.main()
