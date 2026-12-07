# HI Cyber Con 2026 CTF - Comprehensive Challenge & Solution Catalog

This document details the vulnerabilities, attack vectors, and solver mechanics for the challenges featured in HI Cyber Con 2026 CTF across all domains.

---

## 1. Binary Exploitation: Apex Engine
- **Category**: Pwn / Concurrency / Race Condition
- **Vulnerability**: 
  The Apex Multi-Threaded Settlement Engine is designed as a high-frequency custody vault. It processes balance settlement concurrently. A race condition exists between balance checks and the vault settlement write operation. Furthermore, the engine allows updating the vault's document-slot target path without sanitizing directory traversal or path restrictions.
- **Exploitation Path**:
  1. Trigger concurrent settlement operations across multiple worker threads to induce double-spend / balance underflow.
  2. Overwrite the vault slot descriptor path pointer to target `/flag` (arbitrary file read primitive).
  3. Stream the enclave slot buffer to stdout to extract the flag.
- **Flag Capture**: `flag{apex_race_c0nditi0n_v4ult_unl0ck3d_2026}`

---

## 2. Binary Exploitation: Titan Relay
- **Category**: Pwn / Classic Stack Buffer Overflow / ROP
- **Vulnerability**:
  A network relay daemon reads incoming packet telemetry via an unbounded `read()` / `strcpy()` into a fixed 128-byte stack buffer.
  Defenses: `NX enabled`, `No PIE`, `No Stack Canary`.
- **Exploitation Path**:
  1. Determine offset to saved instruction pointer (`$rbp + 8`) = 136 bytes.
  2. Because PIE is disabled, ELF symbols and PLT/GOT tables are at fixed addresses.
  3. Construct a ROP chain using `pop rdi; ret` gadget to leak `puts` address via `puts@plt(puts@got)`.
  4. Return execution to `main` for a second stage payload.
  5. Calculate base address of `libc`: `libc_base = leaked_puts - libc.symbols['puts']`.
  6. Compute addresses of `system` and `'/bin/sh'`.
  7. Align stack (16-byte boundary with a dummy `ret` gadget) and invoke `system('/bin/sh')`.

---

## 3. Cryptography: ChronoGrind
- **Category**: Crypto / Fast Exponentiation / Seed Brute-Force
- **Vulnerability**:
  The encryption service generates an RSA modulus or stream key using an OpenSSL time-seeded pseudo-random generator, with key derivation throttled by simulated slow operations. The modulus and ciphertext are exposed, but the timestamp entropy is constrained to a narrow competition window (~a few hours).
- **Exploitation Path**:
  1. Inspect `final_v.hex`, `modulus.hex`, and `ossl_grind.c`.
  2. Notice the PRNG seed corresponds to `time(NULL) - offset`.
  3. Implement a multithreaded C solver (`fast.cpp` / OpenSSL EVP) to grind through timestamp seeds within the window.
  4. Regenerate candidate keys, decrypt `flag.enc`, and check for valid ASCII prefix `flag{`.

---

## 4. Cryptography: Rocinate & Rocinate Revenge
- **Category**: Crypto / PRNG State Recovery / Lattice / LCG Inversion
- **Vulnerability**:
  Custom linear congruential generator (LCG) / truncated shift register used to produce keystream bytes. In Rocinate Revenge, only high bits of states are leaked across successive iterations.
- **Exploitation Path**:
  1. Formulate the truncated state equations as a Hidden Linear Form / Closest Vector Problem (CVP).
  2. Construct a Kannan embedding lattice matrix using SageMath:
     $$B = \begin{pmatrix} M & 0 & 0 \\ A & -1 & 0 \\ \dots & & \end{pmatrix}$$
  3. Run the LLL (Lenstra-Lenstra-Lovász) lattice reduction algorithm to recover the exact initial seed.
  4. Invert the keystream permutation and decrypt the target ciphertext.

---

## 5. Web Security: The Coffee Shop
- **Category**: Web / SQL Injection (SQLi)
- **Vulnerability**:
  Product search parameter is concatenated directly into a backend PostgreSQL query: `SELECT * FROM items WHERE category = '` + user_input + `'`.
- **Exploitation Path**:
  1. Bypass input filter using UNION SELECT: `' UNION SELECT 1,table_name,column_name,4 FROM information_schema.columns WHERE table_schema='public'--`.
  2. Locate tables: discovered `users` table and `secret_order` table containing the flag.
  3. Extract flag payload: `' UNION SELECT 1,flag,null,4 FROM secret_order--`.

---

## 6. Web Security: Stillwell Estates
- **Category**: Web / Server-Side Request Forgery (SSRF) to Cloud Metadata
- **Vulnerability**:
  The application provides an image preview / virtual tour fetcher that accepts an arbitrary URL parameter `?tour_url=...`.
- **Exploitation Path**:
  1. Test SSRF to loopback `http://127.0.0.1:8080/admin` (filtered).
  2. Target the internal AWS metadata endpoint: `http://169.254.169.254/latest/meta-data/`.
  3. Retrieve the IMDSv2 token if required, or query security credentials:
     `http://169.254.169.254/latest/meta-data/iam/security-credentials/estate-cluster-role`.
  4. Use the temporary STS credentials to read the S3 flag bucket: `s3://stillwell-estates-confidential/flag.txt`.

---

## 7. Web Security: Overgrowth
- **Category**: Web / Prototype Pollution & Node.js RCE
- **Vulnerability**:
  A deep merge function improperly parses `__proto__` and `constructor.prototype` in JSON request bodies.
- **Exploitation Path**:
  1. Send payload polluting `Object.prototype`:
     `{"__proto__": {"NODE_OPTIONS": "--require /proc/self/environ", "env": {"EVIL": "require('child_process').execSync('cat /flag > /tmp/flag')//"}}}`
  2. Alternatively, pollute child_process spawn options (`shell`, `argv0`) to trigger arbitrary command execution upon the next background worker invocation.

---

## 8. Web Security: File Viewer
- **Category**: Web / Local File Inclusion (LFI) & Log Poisoning
- **Vulnerability**:
  A file viewer utility passes unsanitized user path to `include()` or `readfile()`.
- **Exploitation Path**:
  1. Path traversal via `../../../../var/log/apache2/access.log`.
  2. Poison the User-Agent header with PHP payload: `<?php system($_GET['cmd']); ?>`.
  3. Execute arbitrary command via `?page=../../../../var/log/apache2/access.log&cmd=cat+/flag`.

---

## 9. Forensics: The Miner That Mined The Victim
- **Category**: Forensics / Memory Analysis / Cryptomining Malware
- **Vulnerability / Artifact**:
  A compromised memory dump (`memory.raw` / `vmem`) from an enterprise server exhibiting CPU spikes.
- **Analysis Workflow**:
  1. Identify OS profile with Volatility 3: `python vol.py -f memory.raw windows.info`.
  2. Inspect running processes: `windows.pstree`. Detect suspicious hollowed process `svchost.exe` spawned from abnormal path.
  3. Dump network connections: `windows.netscan`. Notice outgoing connection to a known Monero mining pool on port 3333.
  4. Dump process memory with `windows.memmap --pid <PID> --dump`.
  5. Search for mining wallet address and embedded configuration strings with `strings -e l` and regex `flag{.*}`.

---

## 10. Forensics: Ghost in the Wire & The Quiet Divide
- **Category**: Network Forensics / PCAP Analysis / Covert Channels
- **Analysis Workflow**:
  1. Open PCAP with Wireshark/tshark: `tshark -r capture.pcap -Y "dns.flags.response == 0" -T fields -e dns.qry.name`.
  2. Detect DNS tunneling: subdomain queries contain base64/hex chunks: `<chunk>.tunnel.corp.internal`.
  3. Write a Python script to sort queries by timestamp, strip the base domain, concatenate the payload chunks, and decode base64.
  4. Unpack extracted archive containing the exfiltrated flag.

---

## 11. Steganography: No Bit Sings Alone
- **Category**: Steganography / LSB Multi-Channel Extraction
- **Vulnerability**:
  Data is embedded across non-consecutive bitplanes (Red bit 0, Green bit 1, Blue bit 0) modulated by a pseudo-random permutation sequence.
- **Solution**:
  1. Use Python `PIL` / `cv2` to extract all 8 bitplanes across R, G, B channels.
  2. Perform entropy analysis across each channel plane: identify planes with maximum entropy deviation.
  3. Correlate bit streams and reconstruct standard ZIP/7z header `50 4B 03 04`. Extract and read the flag.

---

## 12. Reverse Engineering: Cold Circuit & Obfuscated Flow
- **Category**: Reverse Engineering / Control Flow Flattening / Anti-Debug
- **Analysis Workflow**:
  1. Disassemble binary with IDA Pro / Ghidra. Identify control flow flattening (OLLVM-style dispatcher loop with a central switch state).
  2. Trace state transition variable: use symbolic execution (Angr / Triton) to solve for path constraints reaching the success block.
  3. For `Obfuscated Flow`: extract the validation function into a Z3 Python script, model input bytes as 8-bit BitVecs, assert constraints, and check model satisfyability.

---

## 13. Mobile / Android: Cipher & VaultKeeper
- **Category**: Android Reverse / JNI Native Libraries / Frida
- **Analysis Workflow**:
  1. Decompile APK using `jadx -d out/ target.apk`.
  2. Identify native call `System.loadLibrary("vault")` and `public native boolean verifyPin(String pin)`.
  3. Disassemble `libvault.so` in Ghidra. Locate `Java_com_example_vault_verifyPin`.
  4. Detect anti-debugging (`ptrace(PTRACE_TRACEME, 0, 1, 0)`).
  5. Hook with Frida script to bypass anti-debug and dump the decrypted secret key from memory:
     ```javascript
     Interceptor.attach(Module.findExportByName("libvault.so", "decrypt_flag"), {
         onLeave: function(retval) {
             console.log("Decrypted flag:", Memory.readCString(retval));
         }
     });
     ```

---

## 14. Web3 / Blockchain: Standing Order & Quiet Upgrade
- **Category**: Smart Contract Security / Storage Collision / Reentrancy
- **Vulnerability**:
  In `Quiet Upgrade`, a UUPS proxy contract implementation declares state variables in a different storage slot order than the proxy contract, causing storage collision between the `owner` address and the `feeRecipient` slot.
- **Exploitation Path**:
  1. Call `setFeeRecipient()` on the proxy passing attacker address.
  2. Because slot 0 overlaps with the owner variable, attacker address overwrites the proxy contract owner.
  3. Invoke `upgradeToAndCall()` pointing the proxy to a malicious implementation contract that exposes a `drain()` function.

---

## 15. Cryptography: Rocinate Revenge (Verified Solution)
- **Category**: Cryptography / LCG State Recovery & Integer Relations
- **Archive SHA-256**: `78540bed7e1e9fbe4deb67f710abde453b7fd87116fda6c61360749c735d9101`
- **Vulnerability**:
  The generator computes $Z_i = r_i \cdot (s^{C_i} \bmod N)$ as an exact integer product over $\mathbb{Z}$ without reducing modulo $N$. Once the state nonces $r_i$ are found, exact integer division reveals $s^{C_i} \bmod N$.
- **Solution Strategy**:
  1. Express states affinely: $r_i \equiv \alpha_i r_0 + \beta_i \pmod N$.
  2. Normalize samples: $v_i \equiv (r_0 + t_i) s^{C_i} \pmod N$.
  3. Find integer relation vector $\mathbf{k}$ such that $\sum k_i C_i = 0$ via LLL reduction.
  4. Form relation polynomials $\prod (r_0 + t_i)^{k_i} \equiv \text{const} \pmod N$.
  5. Compute polynomial GCD to isolate root $(x - r_0)$, recovering seed:
     `r0 = 7683075076000423023878921851277825938888007501208104044212623169371036389402348921946567596318679490656288904601192063251610358926512869650429060675199563547160541289362848408680050003685506183939514745773414617812721138616411938266475872034913263485687203285479245825158372562173445659768565792435697057880530617751730213970012298742667507236956088750408106356502813114572759861159480874837983581540806496703161428948426216743128263548415378717970189144848211986698092954431810484274883960154843172098050820428582576809811101845559643024290056354959496312887544087052550325819418308498276368419891276676590390445273`
  6. Divide products $Z_i // r_i = s^{C_i} \bmod N$. Apply Extended Euclidean Algorithm on exponents with $\gcd = 1$ to reconstruct $s$.
- **Flag**: `hiCTF{r4nd05_15_53cu43d_7h15_71m3_w0t_y0u_g0nN4_d0??}`
