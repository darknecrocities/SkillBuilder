#!/usr/bin/env python3
"""
session_start_health.py - Dual-Harness (Antigravity + Claude Code) SessionStart health check.
Verifies backup manifest readiness, active skill count, and /guard freeze status.

Author: Arron Kian Parejas (@darknecrocities)
"""

import json
from pathlib import Path
import sys


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent.parent
    manifest_path = repo_root / ".backups" / "backup_manifest.json"

    if not manifest_path.exists():
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps({"version": "1.0", "backups": {}}, indent=2) + "\n", encoding="utf-8")

    skills_dir = repo_root / "skills"
    skill_count = len([d for d in skills_dir.iterdir() if d.is_dir() and (d / "SKILL.md").exists()]) if skills_dir.exists() else 0

    freeze_note = ""
    freeze_path = Path.cwd() / ".agents" / "freeze.json"
    if freeze_path.is_file():
        try:
            fdata = json.loads(freeze_path.read_text(encoding="utf-8"))
            if fdata.get("enabled"):
                freeze_note = f" | FREEZE ACTIVE: {fdata.get('allowed_paths', [])}"
        except (OSError, json.JSONDecodeError):
            pass

    print(f"[DarkNecroStack v5.0.0] {skill_count} skills ready (Antigravity + Claude Code dual-harness){freeze_note}.")
    sys.exit(0)


if __name__ == "__main__":
    main()
