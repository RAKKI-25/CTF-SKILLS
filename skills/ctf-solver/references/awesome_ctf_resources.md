# Curated CTF Toolchain & Framework Matrix

Based on `apsdehal/awesome-ctf` and modern competitive CTF workflows.

---

## 1. Binary Exploitation & Pwn
* **Analysis & Dissassembly**: Ghidra (NSA), IDA Pro / Free, Binary Ninja, Cutter (Rizin).
* **Dynamic Debugging**: GDB with `pwndbg` or `GEF` plugins, `rr` record-and-replay debugger.
* **Exploitation Libraries**: `pwntools` (Python), `ROPgadget`, `ropper`, `one_gadget` (magic libc execve).
* **Heap Inspection**: `pwndbg` commands (`vis_heap_chunks`, `bins`, `fastbins`, `tcachebins`), `libcdatabase`.
* **Kernel Pwn**: QEMU (`-kernel`, `-initrd`, `-append "nokaslr"`), `gdb` remote target (`target remote :1234`).

---

## 2. Cryptography
* **Lattice & Modular Algebra**: SageMath (`sage`), Pari/GP, `jvdsn/crypto-attacks`.
* **Automated RSA Crackers**: `RsaCtfTool`, `factordb-pycli`.
* **Hash Cracking**: Hashcat (GPU-accelerated), John the Ripper (CPU OpenMP).
* **Padding Oracle**: `padbuster`, `poracle`.

---

## 3. Reverse Engineering
* **Decompilers**: Ghidra, Jadx (Android APK), `dnSpy` / `ILSpy` (.NET C#), `uncompyle6` / `decompyle++` (Python bytecode).
* **Dynamic Binary Instrumentation (DBI)**: Frida, Qiling Framework, angr (symbolic execution).
* **Deobfuscation & Anti-Debug**: `ScyllaHide`, `x64dbg`, TitanEngine.

---

## 4. Digital Forensics & Steganography
* **Memory Analysis**: Volatility 3 (`vol.py -f mem.dmp windows.pstree / linux.check_syscall`).
* **Disk & Filesystem**: The Sleuth Kit (`fls`, `icat`), Autopsy, `foremost`, `scalpel`.
* **Network & PCAP**: Wireshark, `tshark`, `tcpdump`, `NetworkMiner`, `zeek`.
* **Image Steganography**: `zsteg` (PNG/BMP LSB analysis), `stegsolve`, `steghide`, `exiftool`.
* **Audio & Video**: `sonic-visualiser` (spectrograms), `audacity`, `ffmpeg`.

---

## 5. Web Exploitation
* **Interception & Proxies**: Burp Suite Community/Pro, OWASP ZAP, Caido.
* **Fuzzing & Content Discovery**: `ffuf`, `gobuster`, `feroxbuster`.
* **Injection Tools**: `sqlmap`, `commix` (command injection), `tplmap` (SSTI).
* **JWT & Auth**: `jwt_tool`, `flask-unsign` (session cookie secret bruteforcing).


---

## 6. Master Reference Repositories & Challenge Archives
* **Official Championship Source**: `nautilus-institute/quals-2025` (DEF CON 33 Quals), `google/google-ctf` (2016-2025 official challenges & attachments).
* **Elite Team Writeups**: `r3kapig/writeup` (0CTF, TCTF, RealWorld CTF, HITCON solutions), `LosFuzzys/GlacierCTF2025_writeups` (modern glibc, EVM, Rust), `piyush-gambhir/defcon-ctf-writeups`.
* **Kernel & Heap Mastery**: `nobodyisnobody/write-ups` (Linux kernel, SLUB allocator, eBPF verifier bugs, glibc heap feng-shui).
* **Modern Cryptography & Web3**: `tl2cents/CTF-Writeups` (Lattice LLL/BKZ reduction, Coppersmith, EVM reentrancy & flash loans).
* **Historical Multi-Year Archive**: `sajjadium/ctf-archives` (Catalog of 100+ global CTFs from 2010 to 2026).

---

## 7. REA: Reverse Engineer Anything (morluto/rea)
* **Unified Reverse Engineering MCP**: `npx -y rea-agents@6.10.1 mcp`
* **Decompilation & Disassembly Bridges**: Ghidra, IDA Pro, Hopper, Cutter, Rizin, GDB, Frida, Jeb.
* **Specialized Runtimes**: Android APK (Dalvik/Jadx), EVM bytecode (Ethereum), WebAssembly (Wasm), Go runtime symbol recovery, Electron / Node.js V8.
* **Evidence & Diffing**: Hash-linked retained Evidence records, `compare_functions`, `match_native_functions`, and offline Playwright trace analysis (`inspect_playwright_trace`).

---

## 8. Lukasz Jagiello CTF Skills & Exploit Playbook Matrix
* **ctf-crypto**: Lattice & LWE reduction (LLL, BKZ, Babai CVP/SVP), partial nonce ECDSA (HNP), LCG truncation, ZKP.
* **ctf-pwn**: Heap FSOP (File Structure Oriented Programming), kernel bypass, ROP & shellcode, sandbox escapes.
* **ctf-reverse**: Mixed Boolean-Arithmetic (MBA) simplification, anti-analysis defeat, radare2/r2pipe automation, Unicorn emulation.
* **ctf-web**: Advanced prototype pollution, server-side deserialization, JWT vulnerabilities, Web3 attacks.
* **ctf-forensics**: 3D printing steganography, memory volatility, peripheral capture, RF/SDR signal analysis.
* **ctf-ai-ml**: Adversarial ML evasion, model extraction, LLM prompt injection & jailbreaking.
* **ctf-misc**: Pyjail / Bashjail escape recipes, RF/SDR radio decoding, esoteric VM reversing.

---

## 9. Natural-Language Reference Search Engine
* **Execution**: `python ~/ctf-work\scripts\search_references.py --query "<terms>" --deep`
* **Coverage**: 25 indexed master resources, local checkouts in `ctf-tools/reference-repos/`, and curated attack payloads in `ctf-work/reference-library/payloads/`.
