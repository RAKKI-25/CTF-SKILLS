# CTF Solver & Competition Suite (`ctf-suite`)

A portable, Git-ready **Antigravity plugin & cross-tool skill bundle** containing **62 curated CTF skills**:
- **19 Core CTF Skills**: `ctf-solver`, `solve-challenge`, `ctf-master`, `ctf-osint-master`, `ctf-web`, `ctf-pwn`, `ctf-crypto`, `ctf-reverse`, `ctf-reverse-engineering`, `ctf-forensics`, `ctf-osint`, `ctf-malware`, `ctf-ai-ml`, `ctf-misc`, `ctf-bugbounty-toolkit`, `ctf-similar-search`, `ctf-writeup`, `ctf-sandbox`, `ctf-sandbox-orchestrator`
- **2 Supporting Security Skills**: `anti-reversing-techniques`, `osint-investigation`
- **41 `competition-*` Specializations**: Web/API, Pwn/Reverse/Firmware, Forensics/Stego, AD/Windows/Identity, Cloud/Container, Crypto/Mobile, AI

---

## How to Install & Use

### Option 1: Install as an Antigravity Plugin (Recommended)
Clone this repository directly into your global Antigravity plugins directory:
- **Windows (PowerShell)**:
  ```powershell
  git clone https://github.com/RAKKI-25/CTF-SKILLS "$env:USERPROFILE\.gemini\config\plugins\ctf-suite"
  ```
- **macOS / Linux**:
  ```bash
  git clone https://github.com/RAKKI-25/CTF-SKILLS ~/.gemini/config/plugins/ctf-suite
  ```
This automatically activates `plugin.json`, all `62` skills under `skills/`, and `rules/AGENTS.md`.

> **AI Agent Prompt**: To have an AI agent install, wire up, verify, and learn every location automatically, paste [INSTALL_PROMPT.md](./INSTALL_PROMPT.md).

### Option 2: Use via Workspace `.agents/skills` or `skills.json`
Point `.agents/skills.json` in any project to this bundle's `skills/` directory:
```json
{
  "entries": [
    { "path": "path/to/ctf-skills-bundle/skills" }
  ]
}
```
Or copy `skills/*` directly into `~/.claude/skills/` (for Claude Code) or `.agents/skills/`.

### Option 3: Add the Optional `claude-red` (`79` Offensive Skills)
Clone `SnailSploit/claude-red` directly from upstream and copy `skills.claude-red.json` to `~/.gemini/config/skills.json` (merge if you already have one):
```bash
git clone https://github.com/SnailSploit/claude-red ~/.claude/skills/claude-red
cp skills.claude-red.json ~/.gemini/config/skills.json
```

---

## Notes on Optional Local Helpers
`ctf-master` and `ctf-osint-master` reference optional environment-specific scripts (`./ctf-work/scripts/kali_exec.ps1`, `./ctf-work/scripts/browser_agent.py`, `./ctf-work/scripts/search_references.py`, `./osint-tools/deepseek_ctf.py`). If you don't use those wrappers, run standard local equivalents (`python3`, `gdb`, `tshark`, `binwalk`, `sqlmap`, `ffuf`, Playwright) directly.
