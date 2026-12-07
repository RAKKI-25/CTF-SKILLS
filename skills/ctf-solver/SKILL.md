---
name: ctf-solver
description: >-
  Specialized Capture The Flag (CTF) automated reasoning and exploit engineering system.
  Activate this skill whenever the user asks to solve, analyze, reverse, or exploit CTF challenges
  across Binary Exploitation (Pwn), Linux Kernel Exploitation, Cryptography, Reverse Engineering,
  Web Security, Memory/Disk/Network Forensics, Steganography, Hardware/IoT, Android/Mobile,
  or Linux/Windows Privilege Escalation.
---

# CTF Solver Master Intelligence & Playbook

This skill provides comprehensive methodologies, exploitation frameworks, mathematical foundations, and automation scripts to dissect and solve CTF challenges with zero guesswork.

## Core Methodologies & Category References

Depending on the challenge category, consult the authoritative references in `references/`:

- **[HI Cyber Con 2026 CTF Solutions](references/hi_cyber_con_2026.md)**: Complete challenge breakdowns, vulnerability root-causes, and solver scripts from HI Cyber Con 2026 (Pwn, Web, Crypto, Hardware, Mobile, Steg, Forensics, Web3, AI-LLM).
- **[UNI6CTF 2026 (Cyber Diwali) Solutions](references/uni6ctf_2026_sanity.md)**: Multi-layer ZIP archive forensics, ZipCrypto known-plaintext and dictionary cracking (John/zip2john), Deflate stream forensics, and semantic flag identification.
- **[GitHub CTF Challenges Master Reference](references/github_ctf_challenges.md)**: Curated challenge taxonomies, exploit primitives, and methodologies derived from 900+ competitive CTF repositories.
- **[Binary Exploitation (Pwn)](references/pwn.md)**: Stack overflows, Ret2libc, ROP chaining, Format string leaks/writes, Glibc heap exploitation (Tcache poisoning, Fastbin dup, House of Force/Spirit), and Pwntools templates.
- **[Linux Kernel Exploitation](references/kernel_pwn.md)**: KASLR bypass, SMEP/SMAP/KPTI bypasses, `commit_creds(prepare_kernel_cred(0))` ROP, `modprobe_path` overwrite, SLUB allocator heapspraying, userfaultfd/FUSE race conditions, and eBPF bugs.
- **[Cryptography](references/crypto.md)**: RSA attacks (Wiener, Hastad, Common Modulus, Franklin-Reiter, Coppersmith), Discrete Log (Pohlig-Hellman, Pollard's rho), ECC attacks, Lattice reduction (LLL/CVP/SVP in SageMath), PRNG state recovery (MT19937, LCG), and Padding Oracles.
- **[Reverse Engineering](references/reverse.md)**: Static analysis (IDA Pro, Ghidra), dynamic debugging (GDB-pwndbg/GEF, x64dbg), Anti-debugging countermeasures, Bytecode decompilation (Pyc, Java JADX, .NET dnSpy), and automated SMT constraint solving with Z3.
- **[Web Application Security](references/web.md)**: Blind/Union/Time SQL injection, Server-Side Template Injection (SSTI in Jinja2/Twig/Spring), PHP/Python/Java deserialization, Prototype Pollution, SSRF & Cloud Metadata theft, JWT forgery, and XSS/CSRF chaining.
- **[Forensics & Steganography](references/forensics_misc.md)**: Memory analysis with Volatility 2/3, PCAP network forensics with tshark/Wireshark, LSB/Bitplane steganography, PNG IHDR dimension & CRC repair, audio spectrograms, and zip pseudo-encryption.
- **[Privilege Escalation](references/privesc.md)**: SUID/SGID binaries, GTFOBins, Sudo misconfigurations (`sudo -l`), Linux Capabilities, Crontab race conditions, Docker socket breakout, LXD abuse, and Kernel exploits.
- **[Tool Ecosystem & Cheatsheet](references/tools_cheat_sheet.md)**: CLI one-liners, tool invocation arguments, and environment configurations.

## Automation Scripts

Pre-configured scripts are available in `scripts/`:
- [`pwntools_template.py`](scripts/pwntools_template.py): Universal ELF exploitation harness for local debugging and remote sockets.
- [`sqli_blind_binary_search.py`](scripts/sqli_blind_binary_search.py): High-speed multithreaded blind Boolean/Time-based SQL injection extractor.
- [`png_crc_height_fixer.py`](scripts/png_crc_height_fixer.py): Automates PNG dimensions brute-force based on CRC32 checksum.
- [`rsa_solver.py`](scripts/rsa_solver.py): Multi-attack RSA solver suite.
- [`mt19937_cracker.py`](scripts/mt19937_cracker.py): Mersenne Twister state reverser and future token predictor.
- [`zipcrypto_cracker.py`](scripts/zipcrypto_cracker.py): ZipCrypto fast header verification and multi-threaded cracking harness.
- [`coppersmith_solver.py`](scripts/coppersmith_solver.py): Coppersmith small root and stereotyped message solver suite.
- [`hnp_lattice_ecdsa.py`](scripts/hnp_lattice_ecdsa.py): Hidden Number Problem (HNP) lattice attack generator for biased ECDSA nonces.

## Additional Domain References
- [`references/crypto_attacks_reference.md`](references/crypto_attacks_reference.md): Advanced cryptographic attack formulations (Coppersmith, LLL, Smart's anomalous curve, MOV, HNP).
- [`references/awesome_ctf_resources.md`](references/awesome_ctf_resources.md): Comprehensive CTF toolchain and framework matrix across all categories.
- [`references/ctf_skills_and_solving_playbook.md`](references/ctf_skills_and_solving_playbook.md): Complete index of all local `ctf-*` skills, `solve-challenge` routing, local execution scripts, and `claude-red` skill catalog (`~/.claude/skills/claude-red`).
- [`references/expert_ctf_skills_2025.md`](references/expert_ctf_skills_2025.md): **[2024–2025 Updated]** Master skills reference sourced from DEF CON/HITCON/PlaidCTF elite-team analysis. Covers: House of Apple/Emma heap chains (glibc ≥ 2.34), Linux kernel LPE via io_uring/netfilter, V8/JSCore JIT exploitation, ZKP/zkSNARK soundness attacks, Blockchain smart-contract reentrancy, AI/LLM-assisted CTF workflows, A/D automation frameworks, full toolchain matrix (2025), and structured learning roadmap (Beginner → Expert).

## Persistent Challenge-Solving & Evidence Synchronization Workflow

Whenever a user provides a CTF challenge file, archive, source code, PCAP, image, binary, or authorized challenge URL, strictly adhere to the following 6-phase autonomous workflow:

```mermaid
flowchart TD
    A["1. Ingest & Inspect Evidence"] --> B["2. Classify Domain & Primitives"]
    B --> C["3. Derive & Rigorously Test Solution"]
    C --> D["4. Verify Flag Constraints"]
    D --> E["5. Update ctf-solver Skill in place"]
    E --> F["6. Append Training Corpus & Compendium"]
```

1. **Ingest & Inspect Evidence**:
   - Compute cryptographic hashes (SHA-256, MD5) and record byte counts.
   - Inspect archive containers, file headers, metadata, alternate data streams, and raw byte structures without making unverified assumptions.
2. **Classify Domain & Primitives**:
   - Determine category (Web, Pwn, Crypto, Reverse, Forensics, Steg, OSINT, Misc, PrivEsc, Kernel, Blockchain, Network).
   - Formulate exact mathematical or memory model.
3. **Derive & Rigorously Test Solution**:
   - Build reproducible, automated solver scripts.
   - Execute untrusted artifacts only in isolated sandbox environments (WSL, VMs, containers).
4. **Verify Flag Constraints**:
   - Validate flag syntax against expected format (e.g. `flag{...}`, `UNI6CTF{...}`).
   - Verify checksums and cryptographic proofs before declaring completion.
5. **Update `ctf-solver` Skill In Place**:
   - Synchronize both `.agents/skills/ctf-solver/` and `~/.gemini/config/skills/ctf-solver/`.
   - Add new challenge analysis to `references/`.
   - Save reusable solver utilities to `scripts/`.
6. **Append Training Corpus & Compendium**:
   - Add verified training pairs to `MASTER_TRAINING_CORPUS.jsonl`, `ctf_training_dataset.jsonl`, `ctf_training_dataset.json`.
   - Update `CTF_KNOWLEDGE_COMPENDIUM.md` with complete technical writeup and root-cause explanation.
