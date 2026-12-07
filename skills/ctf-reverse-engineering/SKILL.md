---
name: ctf-reverse-engineering
description: 'Use for CTF/bug-bounty binary RE: custom VMs, flag decoders.'
domain: cybersecurity
subdomain: ctf-reverse-engineering
tags:
- ctf
- reverse-engineering
- binary-analysis
- patching
- bug-bounty
version: 1.0.0
author: silenthat
license: Apache-2.0
nist_csf:
- DE.AE-02
- ID.RA-01
mitre_attack:
- T1027
- T1140
---

# CTF Reverse Engineering Workflow

## When to Use
- A challenge hands you a binary (often stripped, static, non-PIE) and says "find the flag" or "solve it" with no further prompt.
- The binary prints a taunt / refuses to output the flag (e.g. `no stdin; patch the route.`).
- Custom section names appear in `strings`/section headers (`.nodes`, `.frags`, `.route`, `.vm`, `.bytecode`) — a sign of a data-driven VM rather than ordinary compiled code.
- Bug-bounty / offensive work where you must understand a custom binary's validation or decoding routine before crafting input.

Do NOT use for: ordinary malware triage (use `reverse-engineering-malware-with-ghidra`); pure web/API/network CTFs (use the relevant pentest/forensics skills).

### Sub-pattern: Cached-verdict / "cache left warm" TOCTOU in a tiny interpreter
When the challenge premise mentions *security checks* and *previously verified code*, and
`strings` shows a pair like `(cache miss, verified=%d)` / `(cache hit, skipping
verification)` plus a mutation command whose success string admits e.g. `(cache left warm)`,
the bug is a **stale memoised verdict**, not memory corruption.

- Locate the verifier and the dispatcher. The gate in the dispatcher usually reads a cached
  boolean (`cache_result[slot] != 0`) instead of re-calling `verify()` — and it re-reads the
  mutable `code[]` at dispatch time. Check-time and use-time are separated.
- Enumerate **every** writer to the code array (`LOAD`, `PATCH`, `EXEC`, ...) and tabulate
  which ones clear the cache. The vulnerability is the writer that omits invalidation. The
  asymmetry between two near-identical functions *is* the bug.
- Confirm the privileged operand is genuinely unreachable on a cold cache (evaluate
  `verify(priv_opcode, priv_operand)` by hand → 0). If it is, the cache must be the mechanism.
- Exploit shape: load policy-compliant code → `EXEC` once to warm the cache with `1` →
  mutate in the privileged value → `EXEC` again for a cache hit and the gated call.
- No pwning required: protocol commands only. Reproduce locally first with a stub secret
  file so the transcript is byte-identical except the flag line.

### Sub-pattern: Mach-O / non-ELF static RE (save-file checksum "door" + embedded XOR flag)
When `file` reports **Mach-O 64-bit arm64** (or any non-host binary that cannot
be executed locally — e.g. a macOS Raylib game on a Linux host), do NOT try to
run it. Treat it as a **static** RE target:
- The "door" to the hidden content is usually a **save/state-file validation
  chain** the game loads at startup (e.g. `fopen("level.sav","rb"); fread(...,0x18,...)`).
  Passing every check sets a global debug/secret flag — that flag IS the door.
  Reconstruct a file that passes all checks rather than clipping geometry.
- The flag is often **embedded ciphertext** in the binary, decrypted only when
  that flag is set. The key is commonly **derived from the flag's value**
  (e.g. `key = (flag + (flag<<5)) << 1`), then a simple **XOR** over N bytes.
  Validate by extracting the ciphertext straight from the binary at its file
  offset (Mach-O: vaddr ≈ file offset for the embedded data segment) and
  decrypting — never hardcode the hex you read off a disassembler.
- Tooling: `strings -a`, `radare2`/`ghidra`/`objdump --macho` if available; the
  key/checksum logic is small enough to reconstruct by hand. Confirm the
  reconstructed save-file hex and recompute the checksum constants yourself.

## Prerequisites
- `objdump`, `strings`, `file`, `xxd`/`readelf` (binutils — usually present).
- `gdb` for dynamic confirmation (optional but recommended).
- Optional: Ghidra/radare2 for heavier lifting (not required for small custom VMs).
- Python for emulating the logic and reconstructing/patching.

## Workflow

### Step 1: Triage
1. Extract the archive, read any `challenge.yaml`/`README` for `flag_format`, category, platform.
2. `file <bin>` — note arch, PIE vs non-PIE, stripped, static.
   - Non-PIE ⇒ virtual addresses == file offsets for RO sections (makes patching trivial).
3. `strings -a <bin>` — look for:
   - the flag prefix/suffix (`e0f{`, `flag{`, `CTF{`),
   - a scrambled/long alphanumeric blob (the flag material / cipher table),
   - taunt strings that hint at the fix (`patch the route`, `wrong key`, `no flag`).
4. Enumerate sections: `objdump -h <bin>` or `readelf -S`. Custom sections (`.nodes`, `.frags`, `.route`, `.vm`) are the data tables.

### Step 2: Map the data sections
`objdump -s -j <section> <bin>` dumps the raw bytes with addresses. Record:
- the addresses (vaddr) and the 4-byte/row hex,
- for non-PIE, the corresponding file offset (vaddr == file offset).

Common custom-VM layout:
- **route/index table**: the order in which records are visited.
- **node table**: each record a small struct (e.g. 4 bytes: `n0,n1,n2,n3`) where `n1` indexes output material and `n2` is the "next state".
- **frags/cipher table**: the scrambled flag bytes; output is usually `table[n1]`, `table[n1+stride]`, ...

### Step 3: Disassemble the dispatcher
`objdump -d -M intel <bin>` and locate the per-step routine. Identify, for each step `i`:
- the **route check** (`route[i] == current_state`),
- the **slot validator** (a per-position formula the record must satisfy, e.g. `n0 == (i*C + B) & 0xff`),
- the **integrity check** (XOR/tamper, e.g. `(n0 ^ n1 ^ k ^ 0xa7) & 0xff == n3`),
- the **output rule** (which bytes of the frags table get emitted),
- the **advance rule** (`current_state = n2`),
- the **final gate** (e.g. `state == 0xff` else print the taunt and exit).

### Step 4: Reconstruct the correct path
Do NOT brute force blindly. Use the constraints:
- Forward-chain the state: start at the initial state, at each step pick the record whose `n0` matches the slot formula, then advance `current_state = n2`.
- Verify every integrity check passes and the final gate is satisfied (state reaches the terminator).
- This yields the correct route/index sequence.

### Step 5: Decode the flag
Apply the output rule for each node in the correct route, concatenate, and wrap per `flag_format`. Print the candidate so you can eyeball it.

### Step 6: Patch & dynamically verify
- For non-PIE, overwrite the route bytes at the known file offset (e.g. `dd if=newroute of=bin bs=1 seek=OFFSET conv=notrunc`, or write via Python), `chmod +x`, and **run it**.
- The binary printing the flag is the real proof — never stop at "the logic says so."
- Keep both the original and patched binaries; note the patched path in the writeup.

### Step 7: Write the writeup
Produce a `*-writeup.md` in the challenge directory covering: metadata, triage, data layout (tables), dispatcher disassembly, route reconstruction table, decode steps, patch command, and the flag. Save it for every challenge — the writeup is the deliverable, not just the flag.

## Reusable Python skeleton (custom VM)
```python
data = open("bin","rb").read()
# 1. locate & parse tables from objdump dumps / known offsets
nodes = [(b0,b1,b2,b3) for ...]      # from .nodes
frags = b"..."                        # from .frags (64 bytes)
# 2. reconstruct route by forward-chaining
route=[]; state=0x07
for i in range(12):
    k = state                         # CHECK1: route[i]==state
    n0,n1,n2,n3 = nodes[k]
    assert (i*0x1d+0x41)&0xff == n0   # CHECK2 slot formula
    assert (n0^n1^k^0xa7)&0xff == n3  # CHECK3 integrity
    route.append(k); state = n2
assert state == 0xff                  # final gate
# 3. decode
out = b"".join(bytes([frags[n1],frags[n1+0x10],frags[n1+0x20],frags[n1+0x30]])
               for k in route for n0,n1,n2,n3 in [nodes[k]])
print("e0f{"+out.decode()+"}")
# 4. patch
off = data.find(old_route)
open("bin.patched","wb").write(data[:off]+bytes(route)+data[off+12:])
```

## Pitfalls
- Assuming the shipped route/index table is correct — in these challenges it is deliberately wrong; the hint tells you to patch it.
- Skipping the dynamic run: reasoning can have off-by-one/stride errors the execution would catch.
- Forgetting non-PIE ⇒ vaddr==file offset, which makes patching a one-liner.
- Mishandling the flag prefix/suffix — emit exactly `flag_format` (e.g. `e0f{...}`), don't hardcode braces twice.
- Not writing the writeup — the flag alone is not the finished deliverable.

## Output Format
Report: challenge name/category, triage summary, data-table dumps, dispatcher pseudocode, route-reconstruction table, decoded flag, the patch command used, and the patched-binary path. End with the flag and a one-line "takeaway."
