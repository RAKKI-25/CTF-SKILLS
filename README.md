# CTF Solver & Competition Suite (`ctf-suite`)

A portable, Git-ready **Antigravity plugin & cross-tool skill bundle** containing **64 curated CTF skills**:
- **19 Core CTF Skills**: `ctf-solver`, `solve-challenge`, `ctf-master`, `ctf-osint-master`, `ctf-web`, `ctf-pwn`, `ctf-crypto`, `ctf-reverse`, `ctf-reverse-engineering`, `ctf-forensics`, `ctf-osint`, `ctf-malware`, `ctf-ai-ml`, `ctf-misc`, `ctf-bugbounty-toolkit`, `ctf-similar-search`, `ctf-writeup`, `ctf-sandbox`, `ctf-sandbox-orchestrator`
- **4 Supporting Security & OSINT Skills**: `anti-reversing-techniques`, `osint-investigation`, `osint-agent-skills`, `awesome-osint-arsenal`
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
This automatically activates `plugin.json`, all `64` skills under `skills/`, and `rules/AGENTS.md`.

> **AI Agent Prompt**: To have an AI agent install, wire up, verify, and learn every location automatically, paste [INSTALL_PROMPT.md](./INSTALL_PROMPT.md).

### Option 2: Install for OpenAI Codex, Claude Code, or Any `.agents/skills` Harness
Use the included cross-platform installer (`install.ps1` on Windows, `install.sh` on macOS/Linux):
```powershell
# Windows: antigravity | codex | claude | agents | all
.\install.ps1 -Target codex
.\install.ps1 -Target all
```
```bash
# macOS / Linux: antigravity | codex | claude | agents | all
./install.sh codex
./install.sh all
```
Or point `.agents/skills.json` in any project to this bundle's `skills/` directory:
```json
{
  "entries": [
    { "path": "path/to/ctf-skills-bundle/skills" }
  ]
}
```

### Option 3: Use with DeepSeek or Any Raw LLM / Chat / API
Models without native `SKILL.md` auto-discovery (e.g., DeepSeek Chat, raw OpenAI/OpenRouter/Ollama APIs) can export any skill into a system prompt using [scripts/skill_prompt.py](./scripts/skill_prompt.py):
```bash
python scripts/skill_prompt.py --list
python scripts/skill_prompt.py --with-rules -s solve-challenge -s ctf-web -o prompt.txt
```
If using `deepseek_ctf.py`, pass skills directly via `-s`:
```bash
python ./osint-tools/deepseek_ctf.py -c Web -s ctf-web -s offensive-sqli -f app.py -p "Find the SQLi path"
```

### Option 4: Add the Optional `claude-red` (`79` Offensive Skills)
Clone `SnailSploit/claude-red` directly from upstream and copy `skills.claude-red.json` to `~/.gemini/config/skills.json` (merge if you already have one):
```bash
git clone https://github.com/SnailSploit/claude-red ~/.claude/skills/claude-red
cp skills.claude-red.json ~/.gemini/config/skills.json
```

---

## Notes on Optional Local Helpers
`ctf-master` and `ctf-osint-master` reference optional environment-specific scripts (`./ctf-work/scripts/kali_exec.ps1`, `./ctf-work/scripts/browser_agent.py`, `./ctf-work/scripts/search_references.py`, `./osint-tools/deepseek_ctf.py`). If you don't use those wrappers, run standard local equivalents (`python3`, `gdb`, `tshark`, `binwalk`, `sqlmap`, `ffuf`, Playwright) directly.
