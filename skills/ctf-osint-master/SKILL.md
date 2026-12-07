---
name: ctf-osint-master
description: Complete all-category CTF and OSINT master framework enforcing mandatory collaborative two-agent solving between Antigravity (execution lead) and DeepSeek (reasoning partner) across Windows, Kali Linux WSL2, and active MCP servers, with full active Web CTF exploitation and headless browser automation.
---

# Antigravity + DeepSeek CTF & OSINT Master Framework

This master skill unifies **Antigravity** (Lead Agent & Execution Coordinator), **DeepSeek** (Autonomous Reasoning & Cryptanalytic Partner), **Kali Linux WSL2** (Linux Exploitation & Triage Host), **Windows 11 Native Tools & Browser Automation**, and active **MCP Servers** into a cohesive, multi-category CTF solving system.

---

## 1. Core Operating Principles

1. **Flag First Priority**: As soon as any flag is recovered or cracked, present the flag immediately to the user before any other action.
2. **Zero-Guesswork Execution**: Distinguish strictly between hard observed evidence and assumptions. Never fabricate flags, fake hash collisions, or declare an exploit solved without oracle/constraint verification.
3. **Mandatory Two-Agent Collaboration**: Both Antigravity and DeepSeek participate in solving every challenge. Neither agent operates in isolation.
4. **Knowledge-Base First**: Before deriving solutions from scratch, search the verified knowledge compendium and references in `~/CTF_KNOWLEDGE_BASE(1)\` for established attack primitives.
5. **Active Exploitation Mode for Web CTFs**: Never stop at theoretical vulnerability explanations or suggestions. Actively open websites, inspect DOM/JS/storage, analyze source code, collaborate with DeepSeek, execute real HTTP/browser payloads, capture the flag, and prove verification.
6. **Strict Authorized Scope**: Only interact with explicitly authorized CTF challenge instances and target URLs. Never attack competition infrastructure, unrelated participants, or third-party systems.

---

## 2. Environment Delegation & Tool Routing

The host environment operates across coordinated execution layers:

```mermaid
flowchart TD
    User["Challenge Ingest (URL / Source / Files)"] --> Antigravity["Antigravity (Lead Coordinator)"]
    Antigravity --> KB["Phase 0: Search CTF Knowledge Base<br/>(CTF_KNOWLEDGE_COMPENDIUM.md & references/)"]
    Antigravity --> Triage{"Execution Router"}
    Triage -->|Web / Browser| Browser["Browser Automation & HTTP<br/>(Playwright + Chrome Incognito, Requests, Curl, WebSockets)"]
    Triage -->|Windows Native| Win["Windows 11 Tools<br/>(Python 3.13, Z3, PyCryptodome, SymPy, Sherlock, PeFile)"]
    Triage -->|Linux Native| Kali["Kali Linux WSL2 (/mnt/c/Users/narra)<br/>(GDB, radare2, pwntools, checksec, ROPgadget, zsteg, binwalk, exiftool, ffuf, sqlmap, tshark)"]
    Triage -->|OSINT MCP| MCP["osint-mcp-server (stdio)<br/>(DNS, WHOIS, crt.sh, GeoIP, BGP, Wayback, M365, HackerTarget)"]
    Browser --> Evidence["Collect High-Signal Evidence & Responses"]
    Win --> Evidence
    Kali --> Evidence
    MCP --> Evidence
    Evidence --> DeepSeek["DeepSeek Reasoning Engine<br/>(./osint-tools/deepseek_ctf.py)"]
    DeepSeek --> Feedback{"Active Verification Loop"}
    Feedback -->|Test Payloads| Browser
    Feedback -->|Test Payloads| Kali
    Feedback -->|Test Payloads| Win
    Feedback -->|Verified Flag| Report["Present Flag First & Save Writeup"]
```

### Execution Dispatch Rules:
- **Browser Automation Agent**: `python ./ctf-work/scripts/browser_agent.py --url <url> [--dump-dom | --screenshot <path> | --storage]`.
- **Kali Linux Wrapper**: Invoke Linux tools directly via `./ctf-work/scripts/kali_exec.ps1 "<command>"`.
- **Reasoning Solver**: Invoke DeepSeek via `python ./osint-tools/deepseek_ctf.py -c <Category> -f <files> -p "<prompt>"`.
- **OSINT MCP**: Call native `osint` MCP tools conversationally (`crtsh_search`, `whois_domain`, `dns_lookup`, `wayback_urls`).

---

## 3. Permanent Active Web CTF Solving Protocol

Whenever a web challenge is provided (URL, IP:Port, source code, login panel, API, or web vulnerability task), execute this 7-phase operational loop:

### Phase 1: Understand & Scope
- Ingest the challenge target URL, IP/port, credentials, or source code archive.
- Identify the web stack: language (Python, Node.js, PHP, Java, Go, Ruby), web framework (Flask, Django, Express, Spring, Laravel, Gin), server (Nginx, Apache, Gunicorn), database (PostgreSQL, MySQL, SQLite, MongoDB, Redis), and client-side technology.

### Phase 2: Open & Explore Target
- **Live Visual & DOM Inspection**:
  - Launch headless Chrome via `browser_agent.py` to render client-side JavaScript, inspect the DOM tree, and capture screenshots:
    `python ./ctf-work/scripts/browser_agent.py --url <url> --dump-dom`
  - Inspect cookies, session tokens, and local/session storage:
    `python ./ctf-work/scripts/browser_agent.py --url <url> --storage`
- **HTTP Header & Route Reconnaissance**:
  - Inspect response headers (Server, Set-Cookie, Content-Security-Policy, CORS):
    `curl -i -s -k "<url>"`
  - High-speed route, hidden file, and parameter fuzzing with Kali `ffuf`:
    `./ctf-work/scripts/kali_exec.ps1 ffuf -u "<url>/FUZZ" -w /usr/share/wordlists/dirb/common.txt -mc 200,301,302,401,403`

### Phase 3: Source Code & Architecture Vulnerability Audit
If challenge source files or Dockerfiles are provided:
1. **Routing & Endpoints**: Map all defined routes, HTTP methods (`GET`, `POST`, `PUT`, `DELETE`), and URL parameters.
2. **Middleware & Authentication**: Audit session management, JWT signing/verification algorithms (look for `none` algorithm, weak secrets, or key confusion), role checks, and CORS headers.
3. **Sinks & Trust Boundaries**:
   - SQL queries $\rightarrow$ check for string formatting/concatenation vs. parameterized queries.
   - Template rendering $\rightarrow$ check for `render_template_string`, `eval`, or unsanitized user inputs in Jinja2, Twig, or Thymeleaf (SSTI).
   - System calls $\rightarrow$ check `os.system`, `subprocess`, `exec`, `child_process` for unquoted command injection.
   - Deserialization $\rightarrow$ check `pickle.loads`, `yaml.unsafe_load`, `unserialize`, `JSON.parse` (prototype pollution).
   - File operations $\rightarrow$ check path traversal (`../`), arbitrary file upload without extension validation.
   - External requests $\rightarrow$ check `requests.get` or `curl` on user URLs for SSRF (cloud metadata `http://169.254.169.254/`).

### Phase 4: Antigravity + DeepSeek Collaborative Reasoning
- Synthesize all collected facts: HTTP request/response samples, source code functions, database schemas, and error stack traces.
- Run `deepseek_ctf.py`:
  `python ./osint-tools/deepseek_ctf.py --category web --prompt "Analyze these routes and craft an exploit payload for..." --files <routes.py>`
- DeepSeek derives the mathematical bypass, injection string, or serialization gadget.
- Antigravity validates the hypothesis against the observed server responses.

### Phase 5: Active Testing & Payload Refinement
- Construct an active automated Python harness using `requests.Session()` with automatic cookie handling, proxy support (Burp Suite `127.0.0.1:8080`), and custom headers.
- Send targeted test probes to measure server behavior:
  - Boolean or time-based SQLi probes (`SLEEP(5)`, `' OR '1'='1`).
  - SSTI template probes (`{{7*7}}` $\rightarrow$ `49`, `${7*7}`).
  - Command injection probes (`$(id)`, `; id ;`, `| id`).
  - Path traversal probes (`....//....//....//etc/passwd`).
- Collect actual HTTP status codes, response bodies, and errors. Feed tracebacks back to DeepSeek to refine the payload.

### Phase 6: Exploit Execution & Flag Extraction
- Execute the finalized exploit payload:
  - Automate multi-step authentication or CSRF token retrieval if needed.
  - Exfiltrate database records, read restricted files (`/flag`, `/flag.txt`, `flag{...}` in environment variables), or trigger RCE shell command output.
- Parse the output and extract the exact flag string matching CTF conventions (`flag{...}`, `CTF{...}`, etc.).

### Phase 7: Flag First Presentation & Persistent Knowledge Sync
1. **Present the flag immediately**: Display the cracked/captured flag at the very top of your response.
2. **Explain the root cause**: Break down the exact vulnerability and trust boundary failure.
3. **Provide reproducible exploit script**: Share the standalone Python/Bash exploit script.
4. **Update Knowledge Base**: Record the technique and writeup in `~/CTF_KNOWLEDGE_BASE(1)\skills\ctf-solver\references\` (strictly adhering to Rule 2: never touch `datasets/`).

---

## 4. Comprehensive Vulnerability Vector Checklist

Every web challenge should be audited against this full attack surface:

- **Injection Attacks**: SQLi (Error/Boolean/Time/UNION/Out-of-band), Command Injection, SSTI (Jinja2, Mako, Twig, Smarty, Thymeleaf), NoSQL Injection (MongoDB operator injection), LDAP Injection.
- **Client-Side Attacks**: XSS (Reflected, Stored, DOM-based, CSP bypasses), CSRF (SameSite attribute bypass, missing tokens), Prototype Pollution (`__proto__`, `constructor.prototype`), Clickjacking, CORS Misconfiguration (`Access-Control-Allow-Origin: *` with credentials).
- **Server & Request Flaws**: SSRF (AWS/GCP/Azure IMDS metadata, localhost pivoting), XXE (External entity resolution, DTD extraction), HTTP Request Smuggling (CL.TE / TE.CL / H2.CL), HTTP Parameter Pollution (HPP), Web Cache Poisoning & Deception.
- **Access Control & Session Flaws**: IDOR (Insecure Direct Object Reference), Broken Function Level Authorization, JWT Attacks (Algorithm confusion RS256 $\rightarrow$ HS256, `none` algorithm, weak secret cracking with `jwt_tool`), Cookie Tampering, Session Fixation, Race Conditions (TOCTOU balance transfers, concurrent coupon redemption).
- **File & Data Flow Vulnerabilities**: Path Traversal (`../../`), Local & Remote File Inclusion (LFI/RFI, PHP wrappers `php://filter`), File Upload Bypass (MIME spoofing, double extensions, `.htaccess` upload, polyglot files), Insecure Deserialization (Python `pickle`, PHP `unserialize`, Java `ysoserial`).
- **API & Protocol Vulnerabilities**: GraphQL Introspection, Batching attacks, Depth limit bypass, WebSocket packet manipulation, Mass Assignment / Over-posting, Broken Object Property Level Authorization (BOPLA).

---

## 5. All-Category Runbooks (Pwn, Reverse, Crypto, Forensics, OSINT, Misc, Blockchain)

### 1. Binary Exploitation (Pwn)
- **Vectors**: Stack buffer overflows, cyclic offset calculation, ret2win, ret2libc, ROP chains, Format string memory leak/write (`%p`, `%n`), Heap primitives (UAF, fastbin dup, tcache poisoning), Shellcode.
- **Protections**: Audit ASLR, NX, Canary, PIE, RELRO via `checksec`.
- **Tooling**: Kali `checksec`, Kali `gdb` with pwndbg, Kali `ROPgadget`, Kali `pwntools` (`from pwn import *`).

### 2. Reverse Engineering
- **Vectors**: Static/dynamic ELF and PE disassembly, control flow analysis, anti-debugging countermeasures, symbol recovery, Python bytecode decompilation (`pycdc`), binary patching.
- **Constraint Satisfaction**: Extract algorithmic checks into Python `z3-solver` for symbolic algebraic solving.
- **Tooling**: Kali `radare2` / `r2`, Windows/Kali `strings`, `file`, `xxd`, `objdump`, `readelf`, Ghidra (`C:\ctf-work\tools\ghidra`), `z3-solver`.

### 3. Cryptography
- **Vectors**: RSA factorization (Wiener, Coppersmith, small $e$, Fermat, Factordb), AES modes (ECB byte-at-a-time, CBC padding oracle, bit-flipping), ECC discrete logarithms, PRNG/LCG seed reconstruction, custom XOR and classical ciphers.
- **Tooling**: `./ctf-tools/RsaCtfTool/`, Windows/Kali `pycryptodome`, `sympy`, `z3-solver`.

### 4. Digital Forensics
- **Vectors**: PCAP packet inspection, protocol stream reconstruction, filesystem/disk images, memory captures (Volatility 3), file carving, metadata extraction, LSB/bitplane steganography.
- **Tooling**: Kali `binwalk -e`, Kali `exiftool`, Kali `zsteg -a`, Kali `tshark`, Windows Wireshark, `./ctf-tools/katana/`.

### 5. OSINT (Open Source Intelligence)
- **Vectors**: Domain/IP infrastructure mapping, DNS enumeration, WHOIS history, Certificate Transparency (`crt.sh`), public username footprints, email deliverability and service checks, historical web snapshots (Wayback).
- **Tooling**: Antigravity `osint` MCP server, Windows `sherlock`, Windows `holehe`, `./ctf-tools/osint-agent-skills/`.

### 6. Miscellaneous
- **Vectors**: Esoteric encodings (Base64/32/58/85, ASCII85, Rot13, Morse, Brainfuck, JSFuck), recursive archive unpacking, programming puzzles, Python jailbreaks (`__builtins__`, `__subclasses__()`).
- **Tooling**: Windows `7z`, Python standard library, Kali CLI utilities.

### 7. Blockchain & Smart Contracts
- **Vectors**: Solidity vulnerability analysis, EVM bytecode inspection, reentrancy attacks, integer arithmetic overflow/underflow, access control bypasses, flash loan price manipulation, signature replay.
- **Tooling**: Python `web3`, Foundry/Cast, decompilers, local Ethereum test nodes.

---

## 6. The 10-Step Collaborative Solving Workflow

1. **Ingest & Hash**: Place challenge artifacts in `./ctf-work/challenges/<category>/<chall_name>/`. Calculate SHA-256.
2. **Phase 0 KB & 25-Resource Reference Search**: Run `python ./ctf-work/scripts/search_references.py --query "<challenge_tags_or_terms>" --deep --unique` (automatically deduplicates identical content hashes, excludes provider-specific bloat, and prioritizes canonical skills/ and reference files) to instantly cross-reference 25 elite repositories, challenge archives (DEF CON, Google CTF, PlaidCTF, 0CTF/TCTF, GlacierCTF), Jagiello exploit playbooks (`ctf-crypto`, `ctf-pwn`, `ctf-web`, `ctf-reverse`), and curated attack payloads (`./ctf-work/reference-library/payloads`). Also check `~/CTF_KNOWLEDGE_BASE(1)\knowledge_base\CTF_KNOWLEDGE_COMPENDIUM.md` and `references/` for previous writeups.
3. **Local Triage**: Run initial facts extraction (`file`, `strings`, `checksec`, `tshark`, `exiftool`, `browser_agent.py`, `osint` MCP tools).
4. **Isolate High-Signal Evidence**: Save decompiled code, parameter sets, disassembly, HTTP traffic, or packet headers into clean text artifacts.
5. **DeepSeek Invocation**: Run `python ./osint-tools/deepseek_ctf.py -c <Category> -f <artifacts> -p "<prompt>"`.
6. **Strategy Review**: Review DeepSeek's mathematical root-cause analysis, separating hard facts from assumptions.
7. **Local Execution**: Execute the proposed Python solve script, Playwright browser actions, or CLI commands in Windows or Kali Linux (`./ctf-work/scripts/kali_exec.ps1`).
8. **Feedback Loop**: If an error occurs, capture the traceback, feed it back to DeepSeek, and iterate until the exploit succeeds.
9. **Oracle Flag Verification**: Rigorously verify that the captured string satisfies the challenge constraints and matches the expected regex (e.g. `flag{...}`).
10. **Canonical Report Generation & FLAG FIRST Delivery**: Present the verified flag immediately to the user, then save writeup to `./ctf-work/reports/<chall_name>_report.md` and update `CTF_KNOWLEDGE_BASE(1)/skills/ctf-solver/references/`.


---

## 7. Master Reference Library & REA Reverse Engineering Integration

### 25-Resource Reference Library Search Engine
Before starting manual exploit development or brute force, query the unified 25-resource index and local writeup checkouts:
```powershell
# Quick keyword search across all 25 resources:
python ./ctf-work/scripts/search_references.py --query "<technique_or_challenge_name>"

# Deep search with content-hash deduplication and provider exclusion (default):
python ./ctf-work/scripts/search_references.py --query "<terms>" --deep --unique

# Filter by category and competition with unique deduplication:
python ./ctf-work/scripts/search_references.py --query "heap" --category Pwn --competition "DEF CON" --deep --unique
python ./ctf-work/scripts/search_references.py --query "lattice LLL" --category Crypto --deep --unique
python ./ctf-work/scripts/search_references.py --query "prototype pollution" --category Web --deep --unique

# Include provider copies if explicitly needed (e.g. providers/cursor, providers/windsurf):
python ./ctf-work/scripts/search_references.py --query "<terms>" --deep --include-providers
```

### Curated Attack Payloads & Wordlists
Access pre-extracted attack payloads from `pentest-agents` directly at `./ctf-work/reference-library/payloads/`:
- `payloads.md`: Polyglot payloads for SQLi, XSS, SSTI, Command Injection, and Path Traversal.
- `waf-bypass-protocol.md`: Unicode normalization, chunked encoding, double URL-encoding, and multipart bypasses.
- `wordlists/`: `api-endpoints.txt`, `params.txt`, `secret-patterns.txt`, `sensitive-files.txt`.

### REA (Reverse Engineer Anything) MCP & CLI Integration
For advanced binary reverse engineering, firmware, Android APKs, Wasm, Go runtime, and EVM bytecode:
- **On-Demand MCP Server**: REA can be invoked via stdio MCP:
  `npx -y rea-agents@6.10.1 mcp`
- **Reverse Engineering CLI Workflows**:
  - Native function matching & decompilation diffing (`compare_functions`, `match_native_functions`).
  - EVM bytecode disassembly & Solidity contract metadata extraction.
  - Android APK signature validation & Dalvik decompilation.
  - Go binary runtime metadata & symbol table reconstruction.
  - Offline Playwright trace inspection (`inspect_playwright_trace`).
