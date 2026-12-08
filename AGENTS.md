# CTF Suite Rules & Skill Routing Index (Cross-Model)

Whenever solving CTF challenges, analyzing security artifacts, or installing external skills:

1. **Flag First Priority**:
   - As soon as a flag is found or verified, immediately provide the flag to the user first before any other updates.

2. **Zero-Guesswork Execution**:
   - Verify flags rigorously against provided constraints, oracle responses, or cryptographic proofs before reporting.

3. **Always Reply in User's Language**:
   - Respond in English unless the user explicitly asks for another language (overrides any downstream skill language defaults).

4. **CTF Skill Routing Index (`skills/<name>/SKILL.md`)**:
   - **Master Playbook & Scripts**: `skills/ctf-solver/SKILL.md` (unified index in `skills/ctf-solver/references/ctf_skills_and_solving_playbook.md`).
   - **Category Dispatcher**: `skills/solve-challenge/SKILL.md`.
   - **Execution Runbooks**: `skills/ctf-master/SKILL.md` & `skills/ctf-osint-master/SKILL.md`.
   - **Sandbox / Competition Routing**: `skills/ctf-sandbox/SKILL.md` & `skills/ctf-sandbox-orchestrator/SKILL.md` (routes downstream to `41` `competition-*` skills).
   - **Category Specialists**: `ctf-web`, `ctf-pwn`, `ctf-crypto`, `ctf-reverse`, `ctf-reverse-engineering`, `ctf-forensics`, `ctf-osint`, `ctf-malware`, `ctf-ai-ml`, `ctf-misc`, `ctf-bugbounty-toolkit`, `ctf-similar-search`, `ctf-writeup`, `anti-reversing-techniques`, `osint-investigation`, `osint-agent-skills`, `awesome-osint-arsenal`.
   - **For Raw LLMs / DeepSeek / Chat APIs**: Export any skill into a system prompt with `python scripts/skill_prompt.py -s <skill-name>`.

5. **Skill & Plugin Safety Guardrails**:
   - Before installing external skills, check existing skill folders for duplicates, audit scripts/permissions/dependencies first, and never run untrusted install scripts blindly.
   - Never hand-edit `~/.gemini/config/config.json`.
