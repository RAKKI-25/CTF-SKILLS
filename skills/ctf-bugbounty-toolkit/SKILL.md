---
name: ctf-bugbounty-toolkit
version: 1
author: silenthat
license: MIT
description: CTF/bug-bounty toolchain by phase.
metadata:
  hermes:
    tags: [ctf, bug-bounty, recon, exploitation, offensive-security]
    related_skills: [ctf-reverse-engineering, offensive-security-operator]
---

# CTF / Bug Bounty Toolkit

## When to Use
Load this skill whenever the task is CTF, bug bounty, or any offensive-security
recon/exploitation work against a target. Use it to pick the right tool for the
current phase instead of reaching ad hoc. Also load it when producing a
`*-writeup.md` so the run follows the standard phase order.

Preferred CLI toolchain for CTF and bug-bounty work, organized by phase. When a task
maps to one of these phases, reach for the tools listed for that phase first.

## RECON (external attack surface)
- `nmap` — port/service/version scanning, scripts
- `naabu` — fast port scanner
- `subfinder` — passive subdomain enumeration
- `amass` — subdomain enum (passive + active)
- `assetfinder` — subdomain discovery
- `dnsx` — DNS probing/validation
- `httpx` — HTTP probing, tech/screenshot, status/title

## WEB (content/endpoint discovery)
- `ffuf` — fuzzing (dirs, params, vhosts)
- `feroxbuster` — recursive content discovery
- `gobuster` — dir/file/vhost/DNS brute
- `katana` — crawler
- `gau` — gather URLs from wayback/otx/etc
- `waybackurls` — Wayback Machine URL pull
- `uro` — URL dedupe/cleanup
- `anew` — append new lines (dedupe into a file)
- SPA JS-bundle enumeration (see references/spa-endpoint-enumeration.md) — map hidden backend routes from SPA route keys & translation namespaces

## VULNERABILITY (automated scanning)
- `nuclei` — template-based vuln/tech scanning
- `dalfox` — XSS parameter analysis
- `sqlmap` — SQL injection
- `gf` — grep filters on URLs (xss, sqli, rce, etc.)
- `nikto` — web server misconfig scanner
- `wpscan` — WordPress audit

## HTTP / API
- `curl` — manual requests
- `httpie` — friendlier HTTP CLI
- `jq` — JSON parse/filter
- `mitmproxy` — proxy/intercept
- `grpcurl` — gRPC endpoint interaction
- `websocat` — WebSocket client

## SOURCE / SECRETS
- `git` / `gh` — repo ops, GitHub API
- `rg` (ripgrep) — code search
- `semgrep` — SAST pattern scan
- `gitleaks` — secret detection in repos/history
- `trufflehog` — secret hunting (incl. history/cloud)

## OSINT
- `theHarvester` — emails/hosts from search engines
- `recon-ng` — modular OSINT framework
- `sherlock` — username presence across sites
- `maigret` — username OSINT (broader than sherlock)
- `exiftool` — metadata extraction from files

## CTF / PWN
- `gdb` + `pwndbg` — debugging
- `pwntools` — exploit scripting (Python)
- `checksec` — binary protections
- `ropper` / `ROPgadget` — ROP chain building
- `one_gadget` — libc one-shot exec
- `strace` / `ltrace` — syscall/library tracing

## REVERSE
- `radare2` / `rizin` — disassembler/debugger
- `objdump` — disassembly
- `readelf` — ELF headers/sections
- `nm` — symbol listing
- `strings` — printable strings
- `binwalk` — firmware/archive extraction

## FORENSICS
- `volatility3` — memory image analysis
- `sleuthkit` — `fls`, `icat`, `mmls`, timeline
- `foremost` — file carving
- `bulk_extractor` — bulk artifact extraction
- `exiftool` — file metadata

## NETWORK
- `nc` / `ncat` / `socat` — net cat / relays
- `tcpdump` / `tshark` — packet capture (tshark = CLI wireshark)
- `ss` — socket/connection stats
- `ip` — interface/routing
- `dig` — DNS queries

## CRYPTO
- `openssl` — cipher/encode primitives
- `hashcat` — GPU cracking
- `john` — John the Ripper
- `hashid` — identify hash type

## LINUX (general tradecraft)
- `python`, `bash`, `git`, `curl`, `wget`, `jq`, `rg`, `grep`, `sed`, `awk`,
  `find`, `xargs`, `tmux`, `ssh`

## INTERCEPT / MITM (authorized, scope-limited) — local proxy only
Use an intercepting proxy to confirm web/API findings that passive recon can't:
authenticated endpoint surface, CSRF posture, token handling, param tampering.
NEVER do network-level MITM (ARP spoofing / captive-portal) against other users —
that is out of scope and illegal. Local proxy of YOUR OWN browser traffic only.

Tool: `mitmproxy` (mitmdump for headless capture).
Reusable addon (scope-limited, masks credentials, flags CSRF/WEAKCSP/TOKLEAK):
  scripts/bugbounty_mitm_addon.py  — set SCOPE_SUFFIX per engagement.

Standard run:
  1. Start capture:
     mitmdump -s scripts/bugbounty_mitm_addon.py -p 8080 \
       -w <engagement>/mitm/flows.mitm --set flow_detail=1
     (background=true; it never exits — daemon.)
  2. Trust the CA so HTTPS decrypts:
     browser/OS trust ~/.mitmproxy/mitmproxy-ca-cert.pem
     Self-test through proxy: curl -k --proxy http://127.0.0.1:8080 https://<scope>/
  3. In YOUR OWN browser, set HTTP proxy 127.0.0.1:8080, log in, click around
     (dashboard, profile, an investment/settings change). The addon logs only
     in-scope hosts; out-of-scope traffic passes through untouched.
  4. Analyze: read the masked live log for [CSRF?]/[WEAKCSP]/[TOKLEAK]/[HOSTINJ]
     flags, then inspect raw flows with `mitmproxy -r flows.mitm` (creds masked in
     log, present in the file — store the .mitm safely, it is sensitive).
  5. To TEST (not just observe): replay/edit flows against YOUR OWN account only.
     - CSRF: does a state-changing request work with no Origin + only Bearer?
     - Param tampering / mass assignment: add/modify JSON fields on your account.
     - Auth boundary: try sensitive endpoint with cookie only (no Bearer).
  Do NOT pivot to other users' data, DoS, brute-force, or do destructive financial
  transactions. Flag "money-movement" endpoints as read-only observations.

Live Capture (SPA actual firing of routes): static analysis tells you which
routes the SPA CAN fire; Live Capture tells you which it DOES fire (and with
what parameters). After capturing flows with the addon, run
`scripts/parse_flows.py <engagement>/mitm/flows.mitm --scope <suffix>`
to get a concise list of in-scope URLs and any [CSRF?] flags. See
references/spa-endpoint-enumeration.md §Live Capture for the full pattern.

## CONFIRMED-YET-NOT-PROVED DISCIPLINE (honesty rule)
Keep two separate lists in every engagement dir:
- `confirmed_findings.md` — findings PROVED with real, captured evidence (headers,
  DNS, JS source, flow logs). Re-verify live and commit raw evidence to ./evidence
  before claiming. Nothing fabricated.
- `confirmed_yet_not_proved.md` — conditions established but no exploit demonstrated
  (e.g. weak-CSP + token-in-localStorage = "XSS would be ATO" but no XSS found yet;
  IDOR needs two OWNED accounts; token-reuse after logout needs an owned session).
  List these as next-steps, NOT as submitted bugs. Do not over-claim.
Why: high-impact checks (IDOR, XSS->ATO, cross-account) usually require two owned
accounts; the RoE forbids cross-account testing with others' data. Record, don't fake.

## Output discipline (be concise)
- Give answers in plain text, not nested markdown blocks.
- Prefer tables or compact lists over fenced code blocks of prose.
- Lead with the finding/answer, then the evidence, then the next step.
- Avoid decorative banners (`=== ... ===`), emoji, and repeated headers.
- If the answer fits in a single line, give it as a single line.
- Raw evidence is written to disk (./evidence/) and linked — do not re-print
  long dumps verbatim in the chat; summarize and point at the file.

## Workflow notes
- Order of operations for a target: RECON -> WEB -> VULNERABILITY -> (HTTP/API +
  MITM intercept as needed) -> SOURCE/SECRETS -> exploit/privesc -> writeup.
- Always produce a `*-writeup.md` in the challenge/engagement directory documenting
  the methodology, commands that worked, and the flag/finding (per user rule).
- Chain tools with `anew`/`uro` to keep URL/wordlists deduplicated across runs.
- Keep evidence (screenshots, response dumps, PCAPs, .mitm flows) in the working
  dir so the writeup is reproducible. Persist RAW evidence to disk — a finding
  "confirmed in a past session" is NOT proved until the evidence file exists.
- Separate confirmed (proved) from confirmed-yet-not-proved (see discipline above).
- If a probe is blocked by Cloudflare Turnstile, do NOT claim the SPA JS
  never executed as a finding — it means your probe was blocked, not that
  the surface is empty. Use a non-headless browser or a Turnstile bypass.
