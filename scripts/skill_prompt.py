#!/usr/bin/env python3
"""
Universal Cross-Model Skill Prompt Exporter (Standard Library Only)
Exports one or more SKILL.md modules (plus AGENTS.md rules and optional references)
into a clean system prompt for DeepSeek, OpenAI/Codex API, Gemini API, Ollama, or web chat.
"""

import argparse
import sys
from pathlib import Path
from typing import Dict, List


def find_skill_roots(repo_root: Path) -> List[Path]:
    home = Path.home()
    roots = [
        repo_root / "skills",
        Path.cwd() / ".agents" / "skills",
        home / ".agents" / "skills",
        home / ".codex" / "skills",
        home / ".gemini" / "config" / "plugins" / "ctf-suite" / "skills",
        home / ".gemini" / "config" / "skills",
        home / ".claude" / "skills",
    ]
    claude_red = home / ".claude" / "skills" / "claude-red" / "Skills"
    if claude_red.is_dir():
        for cat in sorted(claude_red.iterdir()):
            if cat.is_dir():
                roots.append(cat)
    return [r for r in roots if r.is_dir()]


def discover_skills(repo_root: Path) -> Dict[str, Path]:
    found: Dict[str, Path] = {}
    for root in find_skill_roots(repo_root):
        for child in sorted(root.iterdir()):
            if child.is_dir():
                skill_md = child / "SKILL.md"
                if skill_md.is_file() and child.name not in found:
                    found[child.name] = skill_md
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Export CTF SKILL.md modules as a universal LLM prompt")
    parser.add_argument("-s", "--skill", action="append", default=[], help="Skill name to include (repeatable)")
    parser.add_argument("--with-rules", action="store_true", help="Prepend AGENTS.md rules")
    parser.add_argument("--with-refs", action="store_true", help="Include sibling *.md files in the skill directory")
    parser.add_argument("--list", action="store_true", help="List all discovered skills")
    parser.add_argument("-o", "--output", help="Write prompt to file instead of stdout")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    skills = discover_skills(repo_root)

    if args.list or not args.skill:
        print(f"Discovered {len(skills)} skills:")
        for name in sorted(skills.keys()):
            print(f"  - {name}")
        return 0

    parts: List[str] = []
    if args.with_rules:
        rules_file = repo_root / "AGENTS.md"
        if rules_file.is_file():
            parts.append(rules_file.read_text(encoding="utf-8", errors="ignore").strip())

    missing = []
    for name in args.skill:
        skill_md = skills.get(name)
        if not skill_md:
            missing.append(name)
            continue
        parts.append(f"## Skill: {name}\n\n" + skill_md.read_text(encoding="utf-8", errors="ignore").strip())
        if args.with_refs:
            for extra in sorted(skill_md.parent.rglob("*.md")):
                if extra == skill_md:
                    continue
                rel = extra.relative_to(skill_md.parent)
                parts.append(f"### Reference: {name}/{rel}\n\n" + extra.read_text(encoding="utf-8", errors="ignore").strip())

    if missing:
        print(f"[!] Missing skills: {', '.join(missing)}", file=sys.stderr)

    output_text = "\n\n---\n\n".join(parts) + "\n"
    if args.output:
        Path(args.output).write_text(output_text, encoding="utf-8")
        print(f"[+] Wrote {len(output_text)} chars to {args.output}")
    else:
        sys.stdout.write(output_text)
    return 0 if not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
