#!/usr/bin/env python3
"""
session_start_health.py - SessionStart health check for Claude Code and Antigravity.
Reports the SkillBuilder version and skill count. Writes nothing: when run as a Claude Code
plugin the install directory is replaced on update, so state must never be stored there.

Author: Arron Kian Parejas (@darknecrocities)
Part of SkillBuilder Antigravity Automation Engine
"""

import json
import sys
from pathlib import Path


def read_version(repo_root: Path) -> str:
    """Reads the suite version from the plugin manifest, falling back to 'unknown'."""
    for candidate in (repo_root / ".claude-plugin" / "plugin.json", repo_root / "plugin.json"):
        try:
            return json.loads(candidate.read_text(encoding="utf-8")).get("version", "unknown")
        except (OSError, json.JSONDecodeError):
            continue
    return "unknown"


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent.parent
    skills_dir = repo_root / "skills"
    skill_count = len([d for d in skills_dir.iterdir() if (d / "SKILL.md").is_file()]) if skills_dir.exists() else 0

    print(f"[SkillBuilder v{read_version(repo_root)}] Session initialized. {skill_count} skills available. Type /skillbuilder to route a task.")
    sys.exit(0)


if __name__ == "__main__":
    main()
