# Master CTF Skills & Solving Playbook (Unified Index)

This reference consolidates **all installed CTF skills**, **local execution harnesses**, and the **`claude-red` offensive skill library** (`~/.claude\skills\claude-red\`), ensuring every domain skill can be located and applied even when truncated from the default prompt `<skills>` list due to the 1,800+ skill context budget.

---

## 1. End-to-End CTF Solving Pipeline

1. **Ingest & First-Pass Triage** (`solve-challenge`)
   - Identify file types (`file *`, `xxd`, `strings`, `binwalk`, `checksec --file=<bin>`), inspect remote HTTP/TCP services, or query CTFd APIs (`/api/v1/`).
   - Check `~/CTF_KNOWLEDGE_BASE(1)\skills\ctf-solver\references\` and run KB search first:
     ```powershell
     python ./ctf-work/scripts/search_references.py --query "<topic>" --deep --unique
     ```
2. **Select Primary & Cross-Cutting Skills**
   - Load the matching `SKILL.md` and its targeted sub-references (never guess blindly).
   - For multi-category problems (e.g., Web + Crypto JWT, Reverse + Pwn, Forensics + Crypto, Misc + Z3), chain two category skills.
3. **Execute Using Local Tooling Layers**
   - **Windows Python / Z3 / PyCryptodome**: native solver scripts & `ctf-solver/scripts/`.
   - **Kali Linux WSL2**: `./ctf-work/scripts/kali_exec.ps1 "<command>"` (`gdb`, `pwndbg`, `r2`, `ROPgadget`, `checksec`, `zsteg`, `binwalk`, `exiftool`, `tshark`, `ffuf`, `sqlmap`, `volatility3`).
   - **Headless Browser (Web CTFs)**: `python ./ctf-work/scripts/browser_agent.py --url "<url>" [--dump-dom | --screenshot <path> | --storage]`.
   - **DeepSeek Reasoning Partner**: `python ./osint-tools/deepseek_ctf.py -c <Category> -f <files> -p "<prompt>"`.
   - **OSINT MCP**: `osint` MCP tools for DNS, WHOIS, crt.sh, Wayback, GeoIP, BGP.
   - **REA Reverse Engineering MCP**: `npx -y rea-agents@6.10.1 mcp` (native, Wasm, EVM, APK).
4. **Verify Flag & Constraints (Zero-Guesswork)**
   - Validate exact flag format (`flag{...}`, `CTF{...}`, competition prefix), verify against oracle/server/cryptographic proof, and **output the verified flag first**.
5. **Post-Solve Sync**
   - Optionally generate writeup using `.agents/skills/ctf-writeup/SKILL.md`.
   - Persist challenge root cause & solver method **only** in `~/CTF_KNOWLEDGE_BASE(1)\skills\ctf-solver\references\` (do not modify `datasets/`).

---

## 2. Installed CTF Skills Directory Map

### Orchestrators & Meta-Skills
| Skill | Path | Purpose & Contents |
|---|---|---|
| `ctf-solver` | `.agents/skills/ctf-solver/SKILL.md` | Canonical KB playbook: 19 `references/*.md` + 13 `scripts/*.py` (`coppersmith_solver.py`, `hnp_lattice_ecdsa.py`, `mt19937_cracker.py`, `png_crc_height_fixer.py`, `pwntools_template.py`, `rsa_solver.py`, `sqli_blind_binary_search.py`, `zipcrypto_cracker.py`, etc.). |
| `solve-challenge` | `.agents/skills/solve-challenge/SKILL.md` | First-pass recon, CTFd API / Playwright MCP flow, category triage, pivot patterns, difficulty routing. |
| `ctf-master` | `.agents/skills/ctf-master/SKILL.md` | Rapid tactical runbook for Windows 11 + Kali WSL2 + Playwright `browser_agent.py` + `search_references.py`. |
| `ctf-osint-master` | `.agents/skills/ctf-osint-master/SKILL.md` | Two-agent Antigravity + DeepSeek (`deepseek_ctf.py`) + OSINT MCP + 7-phase active web CTF loop. |
| `ctf-sandbox` / `ctf-sandbox-orchestrator` | `.agents/skills/ctf-sandbox/SKILL.md`, `.agents/skills/ctf-sandbox-orchestrator/SKILL.md` | Multi-type sandbox/AWD routing (`router-matrix.md`, `web-api.md`, `reverse-native.md`, `crypto-mobile.md`, `agent-cloud.md`, `identity-windows.md`). |
| `ctf-similar-search` | `.agents/skills/ctf-similar-search/SKILL.md` | Tavily writeup search (`search.py` / `search.sh`) when stuck or identifying classic challenge families. |
| `ctf-writeup` | `.agents/skills/ctf-writeup/SKILL.md` | Standardized, reproducible submission writeup generator. |

### Category Specialists (`.agents/skills/<name>/`)
| Skill | Key Reference Modules & Scripts |
|---|---|
| `ctf-web` | `sql-injection.md`, `server-side.md`, `server-side-2.md`, `server-side-exec.md`, `server-side-exec-2.md`, `server-side-deser.md`, `server-side-advanced*.md`, `auth-jwt.md`, `auth-and-access*.md`, `auth-infra.md`, `client-side*.md`, `node-and-prototype.md`, `cves.md`, `web3.md`, `python-requests.md`, `async_fuzz.py`. |
| `ctf-pwn` | `overflow-basics.md`, `rop-and-shellcode.md`, `rop-advanced.md`, `format-string.md`, `heap-techniques*.md`, `heap-fsop.md`, `kernel*.md`, `sandbox-escape.md`, `attack-playbook.md`, `advanced-exploits*.md`, plus scripts (`fmtstr_payload_suite.py`, `ret2libc_two_stage.py`, `seccomp_orw_generator.py`, `shellcraft_asm.py`, `srop_execve.py`) and classic exploit writeups. |
| `ctf-crypto` | `rsa-attacks*.md`, `dh-attacks.md`, `ecc-attacks.md`, `lattice-and-lwe.md`, `prng*.md`, `stream-ciphers.md`, `modern-ciphers*.md`, `classic-ciphers.md`, `post-quantum.md`, `zkp-and-advanced.md`, `exotic-crypto*.md`, plus `padding_oracle_suite.py`, `rsa_attack_suite.py`. |
| `ctf-reverse` | `patterns*.md`, `anti-analysis*.md`, `languages*.md`, `platforms*.md`, `mba-simplification.md`, `radare2-r2pipe.md`, `unicorn-emulation.md`, `tools*.md`, `unicorn_trace_emu.py`. |
| `ctf-reverse-engineering` | Custom VMs, binary flag decoders, patching (`SKILL.md`). |
| `ctf-forensics` | `disk-and-memory.md`, `disk-advanced.md`, `disk-recovery.md`, `network.md`, `network-advanced.md`, `steganography.md`, `stego-image.md`, `stego-advanced*.md`, `windows.md`, `linux-forensics.md`, `signals-and-hardware.md`, `peripheral-capture.md`, `3d-printing.md`. |
| `ctf-osint` | `geolocation-and-media.md`, `social-media.md`, `web-and-dns.md`, `tools-mcp.md`, plus `osint-agent-skills` & `awesome-osint-arsenal` (725-tool catalog + Dorking Bible + `scripts/search-arsenal.py`). |
| `ctf-malware` | `scripts-and-obfuscation.md`, `pe-and-dotnet.md`, `c2-and-protocols.md`, `tools-mcp.md`. |
| `ctf-ai-ml` | `adversarial-ml.md`, `llm-attacks.md`, `model-attacks.md`. |
| `ctf-misc` | `pyjails.md`, `bashjails.md`, `encodings.md`, `encodings-advanced.md`, `audio.md`, `dns.md`, `rf-sdr.md`, `linux-privesc.md`, `ctfd-navigation.md`, `games-and-vms*.md`. |
| `ctf-bugbounty-toolkit` | Phase-ordered recon/exploitation (`analyze_rlp.py`, `bugbounty_mitm_addon.py`, `parse_flows.py`, `spa-endpoint-enumeration.md`). |

---

## 3. `claude-red` Offensive Security Skill Store (`~/.claude\skills\claude-red\`)

Cloned from `https://github.com/SnailSploit/claude-red` (79 `SKILL.md` modules across 23 categories under `Skills/<category>/<skill>/SKILL.md`, registered in `~/.gemini/config/skills.json`):

| Category (`Skills/<dir>/`) | Included Skills |
|---|---|
| `web/` (16) | `offensive-business-logic`, `offensive-deserialization`, `offensive-file-upload`, `offensive-graphql`, `offensive-idor`, `offensive-open-redirect`, `offensive-parameter-pollution`, `offensive-race-condition`, `offensive-rce`, `offensive-request-smuggling`, `offensive-sqli`, `offensive-ssrf`, `offensive-ssti`, `offensive-waf-bypass`, `offensive-xss`, `offensive-xxe` |
| `auth/` (2) | `offensive-jwt`, `offensive-oauth` |
| `api/` (2) | `offensive-api-abuse`, `offensive-api-security` |
| `exploit-dev/` (6) | `offensive-basic-exploitation`, `offensive-crash-analysis`, `offensive-exploit-dev-course`, `offensive-exploit-development`, `offensive-mitigations`, `offensive-toctou` |
| `fuzzing/` (4) | `offensive-bug-identification`, `offensive-fuzzing`, `offensive-fuzzing-course`, `offensive-vuln-classes` |
| `crypto/` (2) | `offensive-crypto-attacks`, `offensive-tls-attacks` |
| `privesc/` (2) | `offensive-linux-privesc`, `offensive-windows-privesc` |
| `active-directory/` (2) | `offensive-active-directory`, `offensive-netexec` |
| `infrastructure/` (7) | `offensive-advanced-redteam`, `offensive-edr-evasion`, `offensive-initial-access`, `offensive-keylogger-arch`, `offensive-shellcode`, `offensive-windows-boundaries`, `offensive-windows-mitigations` |
| `container/` (2) | `offensive-container-escape`, `offensive-k8s-attacks` |
| `cicd/` (2) | `offensive-cicd-pipeline`, `offensive-cicd-secrets` |
| `cloud/` (1) | `offensive-cloud` |
| `post-exploitation/` (3) | `offensive-data-exfiltration`, `offensive-lateral-movement`, `offensive-persistence` |
| `forensics/` (2) | `offensive-anti-forensics`, `offensive-c2-frameworks` |
| `recon/` (2) | `offensive-osint`, `offensive-osint-methodology` |
| `network/` (1) | `offensive-network-attacks` |
| `mobile/` (1) | `offensive-mobile` |
| `iot/` (1) | `offensive-iot` |
| `ai/` (1) | `offensive-ai-security` |
| `supply-chain/` (2) | `offensive-dependency-confusion`, `offensive-supply-chain` |
| `social-engineering/` (2) | `offensive-phishing`, `offensive-social-engineering` |
| `wireless/` (14) | `offensive-bluetooth-ble`, `offensive-bluetooth-classic`, `offensive-deauth-disassoc`, `offensive-evil-twin`, `offensive-krack-fragattacks`, `offensive-lorawan-sub-ghz`, `offensive-wifi`, `offensive-wifi-recon`, `offensive-wpa-enterprise`, `offensive-wpa2-psk`, `offensive-wpa3-sae`, `offensive-wps`, `offensive-z-wave`, `offensive-zigbee-thread-matter` |
| `utility/` (2) | `offensive-fast-checking`, `offensive-reporting` |

### Category Mapping: CTF Task -> Which Skills to Load Together
- **Web / API / Auth**: `ctf-web` + `ctf-master` (`browser_agent.py`) + matching `claude-red/Skills/web/offensive-*` or `auth/offensive-*`
- **Pwn / Binary / Heap / Kernel**: `ctf-pwn` + `ctf-solver/references/{pwn,kernel_pwn,expert_ctf_skills_2025}.md` + `claude-red/Skills/exploit-dev/offensive-*`
- **Crypto / TLS**: `ctf-crypto` + `ctf-solver/references/{crypto,crypto_attacks_reference}.md` + `claude-red/Skills/crypto/offensive-*`
- **Reverse / Malware**: `ctf-reverse` / `ctf-malware` / `ctf-reverse-engineering` + `ctf-solver/references/reverse.md`
- **Forensics / Stego**: `ctf-forensics` + `ctf-solver/references/forensics_misc.md`
- **OSINT**: `ctf-osint` + `ctf-osint-master` + `osint-agent-skills` + `awesome-osint-arsenal` + `claude-red/Skills/recon/offensive-osint*` + `osint` MCP
- **AI / LLM**: `ctf-ai-ml` + `claude-red/Skills/ai/offensive-ai-security`
- **PrivEsc / Container / Cloud / AD**: `ctf-solver/references/privesc.md` + `claude-red/Skills/{privesc,container,cloud,active-directory}/offensive-*`

---

## 4. Competition Specialization Skills (`41` `competition-*` + `anti-reversing-techniques` + `osint-investigation`)

All `41` `competition-*` skills are installed in `.agents/skills/competition-*` and routed downstream via `.agents/skills/ctf-sandbox-orchestrator/SKILL.md`:

| Domain | Installed Skills (`.agents/skills/<name>/SKILL.md`) |
|---|---|
| **Web / API / Browser** | `competition-web-runtime`, `competition-websocket-runtime`, `competition-runtime-routing`, `competition-template-render-path`, `competition-request-normalization-smuggling`, `competition-race-condition-state-drift`, `competition-ssrf-metadata-pivot`, `competition-oauth-oidc-chain`, `competition-browser-persistence`, `competition-bundle-sourcemap-recovery`, `competition-graphql-rpc-drift`, `competition-jwt-claim-confusion` |
| **Pwn / Reverse / Firmware / Malware** | `competition-reverse-pwn`, `competition-firmware-layout`, `competition-file-parser-chain`, `competition-malware-config`, `competition-custom-protocol-replay`, `anti-reversing-techniques` |
| **Forensics / Stego / PCAP** | `competition-forensic-timeline`, `competition-stego-media`, `competition-pcap-protocol`, `competition-zip-archive` |
| **Windows / AD / Identity** | `competition-ad-certificate-abuse`, `competition-kerberos-delegation`, `competition-relay-coercion-chain`, `competition-dpapi-credential-chain`, `competition-lsass-ticket-material`, `competition-windows-pivot`, `competition-identity-windows`, `competition-mailbox-abuse` |
| **Linux / Cloud / Container / Supply Chain** | `competition-linux-credential-pivot`, `competition-container-runtime`, `competition-kernel-container-escape`, `competition-cloud-metadata-path`, `competition-k8s-control-plane`, `competition-agent-cloud`, `competition-queue-worker-drift`, `competition-supply-chain` |
| **Crypto / Mobile / AI** | `competition-crypto-mobile`, `competition-android-hooking`, `competition-ios-runtime`, `competition-prompt-injection`, `osint-investigation` |

*(Note: `26` alias/external names from `AGy_and_hermes_prompt_for_ctf.txt`—such as `web-security`, `disk-forensics`, `recon`, `blockchain-security`, `polymarket-api`, `ctf-web-recon`, `strix`, `helloctf-skill`, `cloversec-ctf-build-dockerizer`—are not installed under those exact names; check local equivalents like `09-web-security`, `01-recon-osint`, `performing-disk-forensics-investigation`, `blockchain-developer`, `polymarket`, `web-pentest`, and `pentest-tools` first.)*

---

## 5. Security-Verified External Skill Installation & Audit Checklist

Whenever installing new external skills (e.g., via `git clone` or `npx skills add`):
1. **Check Existing Skills First**: Inspect `.agents/skills/`, `~/.gemini/config/skills/`, and `~/.claude/skills/` to avoid duplicates.
2. **Verify Source & Audit Before Execution**: Inspect repository contents, `SKILL.md` frontmatter, install scripts, dependencies, and requested permissions before running anything. Never execute untrusted install scripts blindly or pull unverified repositories.
3. **Preserve Existing Configuration**: Never overwrite API keys, model settings, `AGENTS.md`/`GEMINI.md` rules, or unrelated files.
4. **Verify Post-Install Discovery**: Confirm every installed skill has valid `SKILL.md` frontmatter and sits within a discovered path (`.agents/skills/<name>/SKILL.md`, `~/.gemini/config/skills/<name>/SKILL.md`, or registered in `~/.gemini/config/skills.json` at the exact 1-level-deep parent folder).
5. **Report Exact Inventory**: Record discovered, newly installed, already-installed, failed, missing/unavailable repos, exact install paths, and verification commands.

---

## 6. Antigravity Plugin Bundling Quick-Reference

Built-in guide: `~/.gemini\antigravity-cli\builtin\skills\plugin\SKILL.md`.
- **Bundle Location**: `~/.gemini/config/plugins/<name>/` (`plugin.json`, `skills/<skill>/SKILL.md`, `agents/<agent>.md`, `rules/AGENTS.md`, optional `mcp_config.json`, `hooks.json`, `assets/logo.svg`).
- **`plugin.json` Allowed Top-Level Fields**: `name`, `description`, `logo`, `suggestedPrompts`, `displayName`, `version`, `author`, `homepage`, `repository`, `disabled` (unknown fields are silently discarded; `name` shares a global namespace).
- **Plugin Rules**: `rules/AGENTS.md` uses plain Markdown without frontmatter and stays active while the plugin is enabled.
- **Safety Guardrails**: Never hand-edit `~/.gemini/config/config.json`; never invoke restricted mutation RPCs (`JetboxWriteState`, `DeletePlugin`, `InstallCustomization`) from `run_command`.
