---
name: awesome-osint-arsenal
description: Extended 725-tool OSINT, Threat Intelligence, Geolocation, Corporate/Public Records, Dorking, and DFIR tool catalog integrated from rawfilejson/awesome-osint-arsenal. Use when looking up specialized OSINT websites, CLI installers, Telegram/social trackers, aviation/maritime/vehicle lookups, or Google Dorking queries.
license: MIT
---

# Awesome OSINT Arsenal (Integrated into `osint-agent-skills`)

This skill exposes the curated catalog from [rawfilejson/awesome-osint-arsenal](https://github.com/rawfilejson/awesome-osint-arsenal) (MIT License, Copyright (c) 2026 rawfilejson), integrated into [`osint-agent-skills`](../osint-agent-skills/SKILL.md) with ethical filtering applied (phishing kits, RATs, C2 implants, and DoS tools removed).

## Where the Data Lives

- **Searchable JSON Catalog (725 tools / 26 categories)**: [`../osint-agent-skills/tools/awesome-osint-arsenal.json`](../osint-agent-skills/tools/awesome-osint-arsenal.json)
- **Category Guide & Highlights**: [`../osint-agent-skills/knowledge/techniques/awesome-osint-arsenal.md`](../osint-agent-skills/knowledge/techniques/awesome-osint-arsenal.md)
- **Google Dorking Bible**: [`../osint-agent-skills/knowledge/techniques/dorking-bible.md`](../osint-agent-skills/knowledge/techniques/dorking-bible.md)
- **Query CLI**: [`../osint-agent-skills/scripts/search-arsenal.py`](../osint-agent-skills/scripts/search-arsenal.py)

## Quick Usage

```bash
python ../osint-agent-skills/scripts/search-arsenal.py --list-categories
python ../osint-agent-skills/scripts/search-arsenal.py --category geolocation --limit 30
python ../osint-agent-skills/scripts/search-arsenal.py --query telegram --method git
python ../osint-agent-skills/scripts/search-arsenal.py --query "aviation" --json
```

## Operational Guardrails

- Follow [`../osint-agent-skills/ethics/code-of-conduct.md`](../osint-agent-skills/ethics/code-of-conduct.md) and [`../osint-agent-skills/ethics/legal-frameworks.md`](../osint-agent-skills/ethics/legal-frameworks.md).
- Do not blindly execute upstream Linux `install.sh` / `redteam.sh` scripts; inspect individual tool repositories and install only what is needed in an authorized environment (e.g., Kali WSL2).
- Never use breach, facial recognition, or dark-web tools for harassment, stalking, doxxing, or unauthorized access.
