#!/usr/bin/env python3
"""
spec_loop_runner.py - Scaffold SDD specs (SPEC.md + TASKS.json) and run bounded verification loops.
"""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
from typing import Any, Dict


def cmd_init(root: Path, slug: str, verify_cmd: str) -> int:
    spec_dir = root / "specs" / slug
    spec_dir.mkdir(parents=True, exist_ok=True)

    spec_md = spec_dir / "SPEC.md"
    if not spec_md.exists():
        spec_md.write_text(
            f"# Spec: {slug}\n\n"
            "## Goal\n- <1-sentence verifiable outcome>\n\n"
            "## Constraints & Non-Goals\n- <explicit boundaries>\n\n"
            f"## Verification Command\n```bash\n{verify_cmd}\n```\n",
            encoding="utf-8",
        )

    tasks_json = spec_dir / "TASKS.json"
    if not tasks_json.exists():
        payload = {
            "slug": slug,
            "verify_cmd": verify_cmd,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "tasks": [
                {"id": "T1", "title": "Implement core vertical slice", "status": "pending"},
                {"id": "T2", "title": "Add automated verification tests", "status": "pending"},
            ],
        }
        tasks_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"[SPEC-LOOP] Initialized SDD workspace at {spec_dir}")
    return 0


def cmd_run(spec_dir: Path, max_iterations: int, cwd: Path) -> int:
    tasks_path = spec_dir / "TASKS.json"
    if not tasks_path.is_file():
        print(f"[ERROR] Missing {tasks_path}", file=sys.stderr)
        return 1

    data: Dict[str, Any] = json.loads(tasks_path.read_text(encoding="utf-8"))
    verify_cmd = str(data.get("verify_cmd", "")).strip()
    if not verify_cmd:
        print("[ERROR] TASKS.json missing 'verify_cmd'", file=sys.stderr)
        return 1

    for attempt in range(1, max(1, max_iterations) + 1):
        res = subprocess.run(verify_cmd, shell=True, cwd=str(cwd), capture_output=True, text=True, check=False)
        if res.returncode == 0:
            print(f"[SPEC-LOOP] PASS on iteration {attempt}/{max_iterations}: `{verify_cmd}`")
            return 0
        print(f"[SPEC-LOOP] FAIL iteration {attempt}/{max_iterations} (exit {res.returncode})", file=sys.stderr)

    print(f"[SPEC-LOOP] Exhausted max_iterations={max_iterations}. Stop and Attack the Premise.", file=sys.stderr)
    return 1


def main() -> None:
    parser = argparse.ArgumentParser(description="SDD + bounded Ralph verification loop runner")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Scaffold specs/<slug>/SPEC.md and TASKS.json")
    p_init.add_argument("--root", default=".")
    p_init.add_argument("--slug", required=True)
    p_init.add_argument("--verify-cmd", required=True)

    p_run = sub.add_parser("run", help="Run bounded verification command from TASKS.json")
    p_run.add_argument("--spec-dir", required=True)
    p_run.add_argument("--max-iterations", type=int, default=3)
    p_run.add_argument("--cwd", default=".")

    args = parser.parse_args()
    if args.cmd == "init":
        sys.exit(cmd_init(Path(args.root).resolve(), args.slug, args.verify_cmd))
    sys.exit(cmd_run(Path(args.spec_dir).resolve(), args.max_iterations, Path(args.cwd).resolve()))


if __name__ == "__main__":
    main()
