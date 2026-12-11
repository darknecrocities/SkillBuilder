#!/usr/bin/env python3
"""Tests for the Claude Code hook scripts using real Claude Code stdin payloads."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOKS = Path(__file__).resolve().parent.parent / "hooks"
REPO = HOOKS.parent.parent


def run_hook(script: str, payload: dict) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(HOOKS / script)],
        input=json.dumps(payload), capture_output=True, text=True, timeout=10,
    )


def bash_payload(command: str) -> dict:
    return {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": command}}


class PreToolUseSafetyTests(unittest.TestCase):
    def test_blocks_home_directory_deletion(self):
        result = run_hook("pre_tool_use_safety.py", bash_payload("rm -rf ~"))
        self.assertEqual(result.returncode, 2)
        self.assertIn("SECURITY INTERCEPT", result.stderr)

    def test_blocks_database_drop(self):
        result = run_hook("pre_tool_use_safety.py", bash_payload("psql -c 'DROP TABLE users'"))
        self.assertEqual(result.returncode, 2)

    def test_blocks_force_push_to_main(self):
        result = run_hook("pre_tool_use_safety.py", bash_payload("git push " + "--force origin main"))
        self.assertEqual(result.returncode, 2)

    def test_allows_ordinary_commands(self):
        result = run_hook("pre_tool_use_safety.py", bash_payload("ls -la && npm test"))
        self.assertEqual(result.returncode, 0)

    def test_allows_feature_branch_push(self):
        result = run_hook("pre_tool_use_safety.py", bash_payload("git push -u origin feat/x"))
        self.assertEqual(result.returncode, 0)


class LineGuardTests(unittest.TestCase):
    def _write(self, directory: str, name: str, lines: int) -> str:
        path = Path(directory) / name
        path.write_text("x = 1\n" * lines, encoding="utf-8")
        return str(path)

    def _run(self, path: str) -> subprocess.CompletedProcess:
        return run_hook("post_tool_use_line_guard.py",
                        {"hook_event_name": "PostToolUse", "tool_name": "Write", "tool_input": {"file_path": path}})

    def test_blocks_source_file_over_500_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self._run(self._write(tmp, "big.py", 600))
            self.assertEqual(result.returncode, 2)
            self.assertIn("VIOLATION", result.stderr)

    def test_warns_between_350_and_500_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self._run(self._write(tmp, "mid.py", 400))
            self.assertEqual(result.returncode, 0)
            self.assertIn("WARN", result.stderr)

    def test_small_file_is_silent(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self._run(self._write(tmp, "small.py", 50))
            self.assertEqual((result.returncode, result.stderr), (0, ""))

    def test_markdown_is_not_counted(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self._run(self._write(tmp, "big.md", 900)).returncode, 0)


class SessionStartTests(unittest.TestCase):
    def test_reports_version_and_skill_count(self):
        result = run_hook("session_start_health.py", {"hook_event_name": "SessionStart"})
        manifest = json.loads((REPO / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(result.returncode, 0)
        self.assertIn(f"v{manifest['version']}", result.stdout)
        self.assertIn("51 skills", result.stdout)

    def test_writes_nothing_into_repo(self):
        before = {p for p in REPO.rglob(".backups")}
        run_hook("session_start_health.py", {})
        self.assertEqual(before, {p for p in REPO.rglob(".backups")})


class ManifestTests(unittest.TestCase):
    def test_plugin_and_marketplace_agree(self):
        plugin = json.loads((REPO / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((REPO / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "skillbuilder")
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        self.assertEqual(market["plugins"][0]["version"], plugin["version"])

    def test_hooks_json_uses_claude_code_tool_names(self):
        hooks = json.loads((REPO / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
        self.assertEqual(hooks["PreToolUse"][0]["matcher"], "Bash")
        self.assertEqual(hooks["PostToolUse"][0]["matcher"], "Write|Edit")
        self.assertIn("SessionStart", hooks)


if __name__ == "__main__":
    unittest.main()
