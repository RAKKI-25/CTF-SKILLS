# Reverse Engineering Master Playbook

This reference covers reversing binaries across Linux, Windows, Android, Python, and Java.

## 1. Initial Triage Checklist
- File identification: `file <binary>`, `strings -n 8 <binary>`.
- Protection check: `Detect-It-Easy (diec)` or `checksec`.
  If packed with UPX: `upx -d <binary>`. If modified UPX header: fix section headers `UPX0` / `UPX1` in hex editor.

## 2. Static & Dynamic Reversing
- **Static Analysis (Ghidra / IDA Pro)**:
  1. Jump to `main` or entry function.
  2. Identify input buffer (e.g. `scanf`, `fgets`, `read`).
  3. Rename variables and type structs based on usage.
  4. Trace algorithm: look for XOR loops, matrix multiplications, substitution S-boxes, or CRC checks.
- **Dynamic Analysis (GDB-pwndbg / x64dbg)**:
  1. Set breakpoint at comparison instruction: `b *main+0x120`.
  2. Inspect registers `$rax`, `$rbx` right before conditional jump `cmp / jne`.
  3. Dump memory buffers: `x/32xb $rsi`.

## 3. Bytecode Decompilation
- **Python `.pyc`**:
  - Python 3.8 and below: `uncompyle6 <file.pyc>`.
  - Python 3.9 - 3.12: `pycdc <file.pyc>` or inspect bytecode with Python's built-in `dis` module:
    ```python
    import dis, marshal
    with open('target.pyc', 'rb') as f:
        f.seek(16) # Skip header
        code = marshal.load(f)
        dis.dis(code)
    ```
- **Java `.jar` / `.class` / `.apk`**:
  - `jadx -d out/ target.apk` or `jd-gui target.jar`.
- **.NET / C# `.exe`**:
  - Decompile using `dnSpy` or `IL-Spy`.

## 4. Constraint Solving with Z3
Whenever a validation routine performs complex arithmetic checks across user input bytes:
```python
from z3 import *

s = Solver()
inp = [BitVec(f'b_{i}', 8) for i in range(32)]

# Enforce printable ASCII
for b in inp:
    s.add(b >= 0x20, b <= 0x7e)

# Add constraints extracted from decompiled code
s.add(inp[0] == ord('f'))
s.add(inp[1] == ord('l'))
s.add(inp[2] == ord('a'))
s.add(inp[3] == ord('g'))
s.add(inp[4] == ord('{'))
# Example arithmetic check
s.add(inp[5] ^ inp[6] == 0x34)
s.add(inp[5] + inp[7] == 180)

if s.check() == sat:
    m = s.model()
    flag = ''.join(chr(m[b].as_long()) for b in inp)
    print("Recovered Flag:", flag)
else:
    print("Unsatisfiable!")
```


## Custom Esoteric Language / VM Disassembly (d4rkc0de / h4ckc0n CTF)

### Challenge Summary
- **Challenge**: Custom Esoteric VM Reverse Engineering
- **File**: `output (1).txt` (Memory Dump and Execution Trace)
- **Flag Format**: `d4rk{...}c0de`
- **Flag**: `d4rk{1mag1n3_d01ng_th4t_by_h4nd}c0de`

### Architecture & Decompilation
1. **Instruction Pointer**:
   - `[}N]`: Move data pointer right by `N` steps (hexadecimal).
   - `[{N]`: Move data pointer left by `N` steps (hexadecimal).
   - `}`: Move data pointer right by 1 step.
   - `{`: Move data pointer left by 1 step.
2. **Data Manipulation**:
   - `[vN]`: Immediate value assignment of hex constant `N`.
   - `[^N]`: Add/transform with hex constant `N`.
   - `?`: Input character reader (36 characters total).
   - `~`, `%`, `@`, `$`, `!`, `#`: VM arithmetic, permutation, and verification routines.
3. **Execution Trace**:
   - The user input buffer occupies cells 41 (`0x29`) through 76 (`0x4c`).
   - The comparison and verification routines compare against the target sequence matching ASCII `d4rk{1mag1n3_d01ng_th4t_by_h4nd}c0de`.
   - On matching input, the VM prints `Code Successful`.
