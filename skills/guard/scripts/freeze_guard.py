#!/usr/bin/env python3
"""
freeze_guard.py - Manage .agents/freeze.json edit-scope locks for /guard (/freeze, /unfreeze).
Works identically across Claude Code and Antigravity via pre_tool_use_safety.py.
"""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from typing import List


def freeze_path(root: Path) -> Path:
    return root / ".agents" / "freeze.json"


def cmd_freeze(root: Path, paths: List[str], reason: str) -> int:
    clean_paths = [p.strip().lstrip("./").rstrip("/") for p in paths if p.strip()]
    if not clean_paths:
        print("[ERROR] Provide at least one relative path or glob to freeze.", file=sys.stderr)
        return 1
    fp = freeze_path(root)
    fp.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "enabled": True,
        "allowed_paths": clean_paths,
        "reason": reason or "Scoped edit lock via /guard freeze",
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    fp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"[GUARD] Freeze lock ENABLED. Allowed edit scope: {clean_paths}")
    return 0


def cmd_unfreeze(root: Path) -> int:
    fp = freeze_path(root)
    if fp.exists():
        fp.unlink()
        print("[GUARD] Freeze lock REMOVED. All workspace paths unlocked.")
    else:
        print("[GUARD] No active freeze lock found.")
    return 0


def cmd_status(root: Path) -> int:
    fp = freeze_path(root)
    if not fp.exists():
        print("[GUARD] Freeze lock: INACTIVE | Careful & Exfiltration hooks: ACTIVE")
        return 0
    data = json.loads(fp.read_text(encoding="utf-8"))
    state = "ACTIVE" if data.get("enabled") else "DISABLED"
    print(f"[GUARD] Freeze lock: {state} | Allowed: {data.get('allowed_paths', [])} | Reason: {data.get('reason', '')}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Manage /guard edit-scope freeze locks")
    parser.add_argument("--root", default=".", help="Repository root directory")
    sub = parser.add_subparsers(dest="action", required=True)

    p_freeze = sub.add_parser("freeze", help="Lock edits to specified relative paths/globs")
    p_freeze.add_argument("paths", nargs="+", help="Allowed relative paths or globs")
    p_freeze.add_argument("--reason", default="", help="Optional reason for the lock")

    sub.add_parser("unfreeze", help="Remove active freeze lock")
    sub.add_parser("status", help="Show current guard and freeze lock status")

    args = parser.parse_args()
    root = Path(args.root).resolve()

    if args.action == "freeze":
        sys.exit(cmd_freeze(root, args.paths, args.reason))
    if args.action == "unfreeze":
        sys.exit(cmd_unfreeze(root))
    sys.exit(cmd_status(root))


if __name__ == "__main__":
    main()
