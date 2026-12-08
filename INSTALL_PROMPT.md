# Agent Setup Prompt: Install & Learn Full CTF Skills Suite (`RAKKI-25/CTF-SKILLS` + `SnailSploit/claude-red`)

Copy and paste the prompt below into Antigravity, Claude Code, or any compatible coding agent:

---

```text
You are operating as my system administrator and CTF automation engineer. Install, configure, learn, and verify my complete CTF & offensive security skills environment from these two repositories:

1. Primary CTF Suite (64 curated skills + plugin + routing rules):
   https://github.com/RAKKI-25/CTF-SKILLS.git
2. Companion Offensive Skills Store (79 skills across 23 categories):
   https://github.com/SnailSploit/claude-red.git

## 1. Exact Locations & Layout to Set Up

### A. Antigravity Plugin Installation (Primary)
- Windows path: `%USERPROFILE%\.gemini\config\plugins\ctf-suite\`
- macOS/Linux path: `~/.gemini/config/plugins/ctf-suite/`
- Clone `https://github.com/RAKKI-25/CTF-SKILLS.git` into that directory.
- Key files inside the plugin:
  - `plugin.json` — Antigravity plugin manifest (`name: "ctf-suite"`).
  - `rules/AGENTS.md` — Always-on CTF rules & skill routing index (plain Markdown, no frontmatter).
  - `skills/<skill>/SKILL.md` — 64 self-contained skills (1-level-deep under `skills/`):
    - 19 Core CTF skills: `ctf-solver`, `solve-challenge`, `ctf-master`, `ctf-osint-master`, `ctf-web`, `ctf-pwn`, `ctf-crypto`, `ctf-reverse`, `ctf-reverse-engineering`, `ctf-forensics`, `ctf-osint`, `ctf-malware`, `ctf-ai-ml`, `ctf-misc`, `ctf-bugbounty-toolkit`, `ctf-similar-search`, `ctf-writeup`, `ctf-sandbox`, `ctf-sandbox-orchestrator`
    - 4 Supporting security & OSINT skills: `anti-reversing-techniques`, `osint-investigation`, `osint-agent-skills`, `awesome-osint-arsenal`
    - 41 Competition specialization skills (`competition-*`, routed downstream via `ctf-sandbox-orchestrator`)
  - `skills/ctf-solver/references/` — Domain playbooks (`ctf_skills_and_solving_playbook.md`, `pwn.md`, `kernel_pwn.md`, `crypto.md`, `crypto_attacks_reference.md`, `reverse.md`, `web.md`, `forensics_misc.md`, `privesc.md`, `tools_cheat_sheet.md`, `expert_ctf_skills_2025.md`, etc.)
  - `skills/ctf-solver/scripts/` — 13 solver scripts (`pwntools_template.py`, `rsa_solver.py`, `coppersmith_solver.py`, `hnp_lattice_ecdsa.py`, `mt19937_cracker.py`, `png_crc_height_fixer.py`, `sqli_blind_binary_search.py`, `zipcrypto_cracker.py`, etc.)

### B. Cross-Model Locations (Codex, Claude Code, OpenCode, DeepSeek, Raw APIs)
- **OpenAI Codex**:
  - Skills: `~/.codex/skills/<skill>/SKILL.md` (Windows: `%USERPROFILE%\.codex\skills\`) and `<workspace>/.agents/skills/<skill>/SKILL.md`
  - Rules: `~/.codex/AGENTS.md` and `<workspace>/AGENTS.md` (included at repo root `AGENTS.md`)
  - Note: Codex does not read `plugin.json` or `~/.gemini/config/skills.json`; run `./install.ps1 -Target codex` (or `./install.sh codex`) and copy/link `claude-red/Skills/<category>/*` into `~/.codex/skills/` if desired.
- **Claude Code / OpenCode / OpenHands / `.agents` Harnesses**:
  - Skills: `~/.claude/skills/<skill>/SKILL.md` or `<workspace>/.agents/skills/<skill>/SKILL.md` (`./install.ps1 -Target claude` or `-Target agents`)
- **DeepSeek / Any Raw LLM or API**:
  - Export any skill + rules into a universal system prompt via `python scripts/skill_prompt.py --with-rules -s <skill> [--with-refs]`
  - Or pass `-s <skill>` directly to `deepseek_ctf.py` (`python ./osint-tools/deepseek_ctf.py -c <Category> -s <skill> -f <files> -p "<prompt>"`).

### C. Companion `claude-red` Store (79 Skills)
- Clone `https://github.com/SnailSploit/claude-red.git` to:
  - Windows: `%USERPROFILE%\.claude\skills\claude-red\`
  - macOS/Linux: `~/.claude/skills/claude-red/`
- Note its 2-level directory structure: `~/.claude/skills/claude-red/Skills/<category>/<skill>/SKILL.md` across 23 categories (`active-directory`, `ai`, `api`, `auth`, `cicd`, `cloud`, `container`, `crypto`, `exploit-dev`, `forensics`, `fuzzing`, `infrastructure`, `iot`, `mobile`, `network`, `post-exploitation`, `privesc`, `recon`, `social-engineering`, `supply-chain`, `utility`, `web`, `wireless`).
- Register all 23 category directories in `~/.gemini/config/skills.json` using the included `skills.claude-red.json` template (Antigravity scans `entries` one level deep, so each `Skills/<category>` folder must be an entry; merge carefully if `~/.gemini/config/skills.json` already exists).

## 2. Security & Configuration Guardrails
- Inspect repository contents, install scripts, and `SKILL.md` files before running anything; do not execute untrusted install scripts blindly.
- Preserve existing API keys, model settings, and `~/.gemini/config/config.json` (NEVER hand-edit `config.json` or call restricted mutation RPCs).
- Avoid duplicate installs across `.agents/skills/`, `~/.gemini/config/skills/`, and `~/.gemini/config/plugins/` if the same skills are already loaded.
- Check `skills/ctf-solver/references/ctf_skills_and_solving_playbook.md` and `rules/AGENTS.md` first when starting any CTF challenge, and always enforce:
  1. Flag First Priority (report verified flag immediately).
  2. Zero-Guesswork Execution (verify constraints/oracle before reporting).
  3. On-demand loading of category `SKILL.md` files (`solve-challenge` -> `ctf-solver` + `ctf-<category>` + `ctf-sandbox-orchestrator` / `competition-*` + matching `claude-red` skill).

## 3. Post-Install Verification
After installation, verify and report:
1. Total skills discovered in `ctf-suite/skills/` (expect `64`, each containing `SKILL.md`).
2. Total `claude-red` skills resolved via `~/.gemini/config/skills.json` (expect `79` across `23` categories, `143` total).
3. Valid JSON syntax for `plugin.json` and `~/.gemini/config/skills.json`.
4. Exact install paths on disk and confirmation that `rules/AGENTS.md` and `skills/ctf-solver/references/ctf_skills_and_solving_playbook.md` are readable.
```
