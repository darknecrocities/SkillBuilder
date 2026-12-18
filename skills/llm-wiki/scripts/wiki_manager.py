#!/usr/bin/env python3
"""
wiki_manager.py - CLI for Karpathy's 3-layer LLM Wiki pattern (init, reindex, lint).
Detects broken [[wikilinks]], orphaned pages, missing index entries, and stale pages.
"""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Set

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")


def cmd_init(root: Path) -> int:
    (root / "raw").mkdir(parents=True, exist_ok=True)
    for sub in ("concepts", "entities", "summaries"):
        (root / "wiki" / sub).mkdir(parents=True, exist_ok=True)

    schema = root / "SCHEMA.md"
    if not schema.exists():
        schema.write_text(
            "# LLM Wiki Schema\n\n- `raw/`: immutable sources (read-only)\n"
            "- `wiki/`: agent-compiled interlinked Markdown pages\n"
            "- `wiki/index.md`: master catalog read first on every query\n"
            "- `wiki/log.md`: append-only ingestion and lint log\n",
            encoding="utf-8",
        )
    index = root / "wiki" / "index.md"
    if not index.exists():
        index.write_text("# Wiki Index\n\n_Run `wiki_manager.py reindex` after ingesting pages._\n", encoding="utf-8")
    log = root / "wiki" / "log.md"
    if not log.exists():
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        log.write_text(f"# Wiki Log\n\n- {today} | INIT | Initialized 3-layer LLM Wiki vault\n", encoding="utf-8")

    print(f"[LLM-WIKI] Initialized vault at {root}")
    return 0


def _collect_wiki_pages(wiki_dir: Path) -> Dict[str, Path]:
    pages: Dict[str, Path] = {}
    if not wiki_dir.exists():
        return pages
    for md in sorted(wiki_dir.rglob("*.md")):
        if md.name in {"index.md", "log.md"} and md.parent == wiki_dir:
            continue
        pages[md.stem] = md
    return pages


def _extract_summary(path: Path) -> str:
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    in_fm = False
    for line in lines:
        s = line.strip()
        if s == "---":
            in_fm = not in_fm
            continue
        if in_fm or not s or s.startswith("#"):
            continue
        return s[:120]
    return "Compiled wiki page"


def cmd_reindex(root: Path) -> int:
    wiki_dir = root / "wiki"
    pages = _collect_wiki_pages(wiki_dir)
    lines = ["# Wiki Index", "", f"_Total compiled pages: {len(pages)}_", ""]
    for slug, path in sorted(pages.items()):
        rel = path.relative_to(wiki_dir).as_posix()
        summary = _extract_summary(path)
        lines.append(f"- [[{slug}]] (`{rel}`) — {summary}")
    (wiki_dir / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[LLM-WIKI] Reindexed {len(pages)} pages into {wiki_dir / 'index.md'}")
    return 0


def cmd_lint(root: Path, stale_days: int, as_json: bool) -> int:
    wiki_dir = root / "wiki"
    pages = _collect_wiki_pages(wiki_dir)
    index_path = wiki_dir / "index.md"
    index_text = index_path.read_text(encoding="utf-8", errors="ignore") if index_path.exists() else ""
    indexed_slugs: Set[str] = set(WIKILINK_RE.findall(index_text))

    inbound: Dict[str, int] = {slug: 0 for slug in pages}
    broken_links: List[Dict[str, str]] = []
    stale_pages: List[str] = []
    now = datetime.now(timezone.utc).timestamp()

    for slug, path in pages.items():
        text = path.read_text(encoding="utf-8", errors="ignore")
        for target in WIKILINK_RE.findall(text):
            t_slug = target.strip()
            if t_slug in pages:
                inbound[t_slug] += 1
            else:
                broken_links.append({"source": slug, "missing_target": t_slug})

        age_days = (now - path.stat().st_mtime) / 86400.0
        if age_days > stale_days:
            stale_pages.append(f"{slug} ({int(age_days)}d old)")

    unindexed = sorted(slug for slug in pages if slug not in indexed_slugs)
    orphans = sorted(slug for slug, count in inbound.items() if count == 0 and slug not in indexed_slugs)

    report: Dict[str, Any] = {
        "total_pages": len(pages),
        "broken_links": broken_links,
        "unindexed_pages": unindexed,
        "orphan_pages": orphans,
        "stale_pages": stale_pages,
        "healthy": not broken_links and not unindexed,
    }

    if as_json:
        print(json.dumps(report, indent=2))
    else:
        print(f"[LLM-WIKI LINT] Pages: {report['total_pages']} | Broken links: {len(broken_links)} | Unindexed: {len(unindexed)} | Orphans: {len(orphans)} | Stale(>{stale_days}d): {len(stale_pages)}")
        for bl in broken_links:
            print(f"  [BROKEN] {bl['source']} -> [[{bl['missing_target']}]]")
        for u in unindexed:
            print(f"  [UNINDEXED] {u}")

    return 0 if report["healthy"] else 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Karpathy LLM Wiki vault manager")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Scaffold raw/, wiki/, SCHEMA.md")
    p_init.add_argument("--root", default="knowledge")

    p_reidx = sub.add_parser("reindex", help="Rebuild wiki/index.md from compiled pages")
    p_reidx.add_argument("--root", default="knowledge")

    p_lint = sub.add_parser("lint", help="Lint broken [[wikilinks]], unindexed, orphan, and stale pages")
    p_lint.add_argument("--root", default="knowledge")
    p_lint.add_argument("--stale-days", type=int, default=30)
    p_lint.add_argument("--json", action="store_true")

    args = parser.parse_args()
    root = Path(args.root).resolve()

    if args.cmd == "init":
        sys.exit(cmd_init(root))
    if args.cmd == "reindex":
        sys.exit(cmd_reindex(root))
    sys.exit(cmd_lint(root, args.stale_days, args.json))


if __name__ == "__main__":
    main()
