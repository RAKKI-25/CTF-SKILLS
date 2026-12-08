#!/usr/bin/env python3
"""Query the Awesome OSINT Arsenal catalog bundled with osint-agent-skills."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DEFAULT_CATALOG = Path(__file__).resolve().parent.parent / "tools" / "awesome-osint-arsenal.json"


def load_catalog(path: Path) -> list[dict]:
    """Load tool entries from awesome-osint-arsenal.json."""
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if isinstance(data, dict) and "tools" in data:
        return data["tools"]
    if isinstance(data, list):
        return data
    raise ValueError(f"Unsupported catalog structure in {path}")


def filter_tools(
    tools: list[dict],
    query: str | None = None,
    category: str | None = None,
    method: str | None = None,
    tag: str | None = None,
) -> list[dict]:
    """Filter tools by case-insensitive substring/exact criteria."""
    q = query.lower() if query else None
    cat = category.lower() if category else None
    meth = method.lower() if method else None
    tg = tag.lower() if tag else None

    matches = []
    for tool in tools:
        if cat and (tool.get("category") or "").lower() != cat:
            continue
        install_method = ((tool.get("install") or {}).get("method") or "").lower()
        if meth and install_method != meth:
            continue
        tags = [str(x).lower() for x in (tool.get("tags") or [])]
        if tg and tg not in tags:
            continue
        if q:
            haystack = " ".join(
                [
                    str(tool.get("id") or ""),
                    str(tool.get("name") or ""),
                    str(tool.get("description") or ""),
                    str(tool.get("category") or ""),
                    str(tool.get("url") or ""),
                    " ".join(tags),
                    " ".join(str(x) for x in (tool.get("sections_seen") or [])),
                ]
            ).lower()
            if q not in haystack:
                continue
        matches.append(tool)
    return matches


def main() -> int:
    parser = argparse.ArgumentParser(description="Search the Awesome OSINT Arsenal catalog.")
    parser.add_argument("-q", "--query", help="Keyword to search across name, description, URL, tags.")
    parser.add_argument("-c", "--category", help="Exact category filter (use --list-categories to inspect).")
    parser.add_argument("-m", "--method", help="Install method filter (web, pip, go, apt, git, docker, manual).")
    parser.add_argument("-t", "--tag", help="Exact tag filter.")
    parser.add_argument("-l", "--limit", type=int, default=25, help="Maximum results to print (default: 25).")
    parser.add_argument("--list-categories", action="store_true", help="Print category counts and exit.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG, help="Path to catalog JSON.")
    args = parser.parse_args()

    if not args.catalog.exists():
        print(f"Catalog not found: {args.catalog}", file=sys.stderr)
        return 1

    tools = load_catalog(args.catalog)

    if args.list_categories:
        counts: dict[str, int] = {}
        for t in tools:
            c = t.get("category") or "unknown"
            counts[c] = counts.get(c, 0) + 1
        if args.json:
            print(json.dumps(dict(sorted(counts.items())), indent=2))
        else:
            for c, n in sorted(counts.items()):
                print(f"{c}: {n}")
        return 0

    matches = filter_tools(tools, args.query, args.category, args.method, args.tag)
    shown = matches[: args.limit] if args.limit > 0 else matches

    if args.json:
        print(json.dumps({"total_matches": len(matches), "tools": shown}, indent=2, ensure_ascii=False))
        return 0

    print(f"Matches: {len(matches)} (showing {len(shown)})")
    for t in shown:
        inst = t.get("install") or {}
        method = inst.get("method") or "unknown"
        cmd = inst.get("kali") or inst.get("raw") or t.get("url") or ""
        url = t.get("url") or ""
        print(f"- {t.get('name')} [{t.get('category')} | {method}]")
        print(f"  {t.get('description')}")
        if url:
            print(f"  URL: {url}")
        if cmd and cmd != url:
            print(f"  Install/Ref: {cmd}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
