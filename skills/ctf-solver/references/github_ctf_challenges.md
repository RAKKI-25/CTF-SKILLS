# GitHub CTF Challenges Master Reference & Taxonomy

This reference aggregates analysis, vulnerabilities, and exploitation primitives extracted from over 900+ competitive CTF challenge repositories and writeup archives.

## Category Breakdown & Core Vulnerability Vectors

### 1. Web Exploitation (1,849 Challenges Analyzed)
- **Injection Vectors**: SQL Injection (Boolean blind, time-based, stacked queries, second-order), Server-Side Template Injection (Jinja2, Twig, Velocity, Pebble), Command Injection (whitespace bypasses, IFS, base64 pipes).
- **Authentication & Authorization**: JWT algorithm confusion (`none` algorithm, RSA-to-HMAC key substitution), IDOR, OAuth 2.0 redirect manipulation, SAML signature wrapping.
- **Client-Side & State Flaws**: XSS (DOM, Reflected, Stored with CSP bypasses), CSRF with samesite bypasses, prototype pollution in Node.js (AST injection, gadget chains).
- **API Flaws**: GraphQL depth limit attacks, introspection exposure, mass assignment, SSRF against AWS metadata (`169.254.169.254`), GCP metadata (`Metadata-Flavor: Google`).

### 2. Binary Exploitation / Pwn (1,274 Challenges Analyzed)
- **Stack Exploitation**: Buffer overflows, Ret2libc, ROP gadget chaining, SROP (Sigreturn ROP), ret2csu universal gadgets.
- **Format String Attacks**: Stack leaks (`%p`, `%x`), arbitrary write via `%n`, `%hn`, `%hhn`, direct parameter access (`%k$p`).
- **Glibc Heap Exploitation**:
  - Glibc 2.23-2.27: Fastbin dup, Unsorted bin leak/attack, House of Force, House of Spirit.
  - Glibc 2.27-2.31: Tcache poisoning, Tcache dup, Double free without count checks.
  - Glibc 2.32+: Safe linking (pointer mangling) bypass (`L ^ (P >> 12)`), House of Botcake, House of Emma, House of Apple (IO_FILE exploitation via `_IO_cookie_jumps`, `_IO_wfile_jumps`).

### 3. Cryptography (585 Challenges Analyzed)
- **RSA Weaknesses**: Low public exponent ($e=3$ Hastad broadcast), small private exponent (Wiener, Boneh-Durfee), common modulus attacks, Franklin-Reiter related message, Coppersmith partial key recovery, stereotyping.
- **Discrete Log & Elliptic Curves**: Baby-step Giant-step, Pollard's rho, Pohlig-Hellman on smooth order groups, Smart's attack on anomalous curves ($p = \#E(\mathbb{F}_p)$), MOV attack via Weil/Tate pairings.
- **Lattice-Based Attacks**: Hidden Linear Form, Knapsack cryptosystems, LLL reduction for truncated LCG, ECDSA biased nonce leakage (hidden number problem).
- **Block Ciphers & Hash Functions**: Padding oracle attacks (CBC mode), length extension attacks (MD5, SHA-1, SHA-256), Bit-flipping attacks on CBC/CTR.

### 4. Reverse Engineering (359 Challenges Analyzed)
- **Static & Dynamic Analysis**: Symbol restoration, stripping mitigation, control flow flattening deobfuscation, anti-analysis (IsDebuggerPresent, PEB BeingDebugged, RDTSC timing checks).
- **Bytecode & Multi-Architecture**: CPython `.pyc` bytecode disassembly and decompilation (Pycdc, Uncompyle6), Java bytecode (JADX, CFR), .NET CIL (dnSpy, ILSpy), ARM, MIPS, RISC-V.
- **Constraint Solving**: Symbolically modeling path constraints using Z3 SMT solver for complex validation logic and key generation functions.

### 5. Forensics & Memory Analysis (166 Challenges Analyzed)
- **Memory Forensics**: Volatility 2 and 3 analysis (`windows.pslist`, `windows.malfind`, `windows.netscan`, `linux.check_syscall`, `mac.proc_dump`), injected DLL detection.
- **Network Traffic Forensics**: PCAP extraction with `tshark`, reconstructing stream data, TLS decryption via SSLKEYLOGFILE, identifying covert DNS/ICMP tunneling.
- **Disk & Artifact Analysis**: Master File Table ($MFT) analysis, Shimcache/Amcache analysis, Prefetch parsing, Event Log (`.evtx`) correlation.

### 6. Steganography (58 Challenges Analyzed)
- **Image Steg**: LSB embedding across color planes, PNG chunk analysis (IHDR dimension tampering, zTXt/tEXt chunks), StegSolve filters, OutGuess, OpenStego.
- **Audio & Video**: Spectrogram analysis with Sonic Visualiser, DTMF tone decoding, LSB audio extraction.

### 7. Miscellaneous & PyJail (644 Challenges Analyzed)
- **Python Sandbox Escapes (PyJail)**: Bypassing `__builtins__` restrictions, navigating `__subclasses__()` to reach `<class 'os._wrap_close'>` or `subprocess.Popen`, character blacklists bypasses via string formatting or `eval()`.
- **Bash & Shell Jails**: Escaping restricted shells (`rbash`), wildcard expansions, variable interpolation, built-in commands (`read`, `mapfile`).
