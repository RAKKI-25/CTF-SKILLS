# CTF Tools Quick Reference & CLI Cheat Sheet (Updated 2025)

## Essential Tool Commands
| Category | Tool | Command Syntax | Description |
|---|---|---|---|
| Pwn | `checksec` | `checksec --file=chall` | Check binary protections (ASLR, NX, Canary, RELRO, PIE) |
| Pwn | `ROPgadget` | `ROPgadget --binary ./chall --only "pop\|ret"` | Find ROP gadgets |
| Pwn | `one_gadget` | `one_gadget libc.so.6` | Find single-gadget RCE in libc |
| Pwn | `pwndbg` | `gdb ./chall` → `heap`, `vis_heap_chunks` | Heap visualization |
| Pwn | `GEF` | `gdb ./chall` → `heap chunks` | Alternative GDB heap debug |
| Pwn | `patchelf` | `patchelf --set-interpreter ./ld.so --set-rpath . ./chall` | Hot-swap libc for challenges |
| Web | `sqlmap` | `sqlmap -u "http://target/page?id=1" --batch --dump` | Automated SQL injection |
| Web | `dirsearch` | `dirsearch -u http://target -e php,txt,html,bak` | Web directory brute-force |
| Web | `ffuf` | `ffuf -w wordlist.txt -u http://target/FUZZ -mc 200` | Fast web fuzzer |
| Web | `feroxbuster` | `feroxbuster -u http://target -w wordlist.txt` | Recursive dir busting |
| Web | `smuggler.py` | `python smuggler.py -u http://target` | HTTP request smuggling detector |
| Web | `phpggc` | `phpggc Laravel/RCE1 system id -b` | PHP deserialization gadget gen |
| Web | `ysoserial` | `java -jar ysoserial.jar CC6 'id' \| base64` | Java deserialization payloads |
| Crypto | `yafu` | `yafu "factor(@)" -threads 4` | Fast integer factorization |
| Crypto | `SageMath` | `sage -c "factor(N)"` | Number theory / LLL attacks |
| Crypto | `hashcat` | `hashcat -a 0 -m 16500 jwt.txt wordlist.txt` | JWT HMAC secret cracking |
| Crypto | `RsaCtfTool` | `python RsaCtfTool.py -n N -e e --uncipher c` | Multi-attack RSA automation |
| Crypto | `featherduster` | `python featherduster.py` | Automated cryptographic analysis |
| Reverse | `gdb` | `gdb -q ./chall` (with pwndbg/GEF) | ELF dynamic debugger |
| Reverse | `radare2` | `r2 -d ./chall` | CLI disassembly framework |
| Reverse | `angr` | See expert_ctf_skills_2025.md | Symbolic execution |
| Reverse | `qiling` | `python ql.py` | Multi-arch binary emulation |
| Reverse | `frida` | `frida -U -n app -l hook.js` | Dynamic instrumentation |
| Reverse | `binwalk` | `binwalk -eM firmware.bin` | Firmware extraction |
| Forensics | `volatility3` | `python vol.py -f dump.raw windows.pslist` | Memory dump analysis |
| Forensics | `tshark` | `tshark -r cap.pcap -Y 'http' -T fields -e http.host` | PCAP CLI analysis |
| Forensics | `tcpflow` | `tcpflow -r capture.pcap` | Extract TCP streams as files |
| Forensics | `autopsy` | GUI launch | Disk image forensics |
| Steg | `zsteg` | `zsteg -a image.png` | Comprehensive LSB stego detector |
| Steg | `steghide` | `steghide extract -sf audio.wav -p ""` | Steghide file extraction |
| Steg | `stegsolve` | `java -jar stegsolve.jar` | Bit-plane visual analysis |
| Steg | `exiftool` | `exiftool -all image.png` | Metadata extraction |
| Fuzzing | `afl++` | `afl-fuzz -i corpus -o out -m none -- ./chall @@` | Coverage-guided fuzzing |
| Fuzzing | `libFuzzer` | `clang -fsanitize=fuzzer,address -o fuzz fuzz.c && ./fuzz` | In-process fuzzing |
| Blockchain | `forge` | `forge test -vvvv` | Foundry Solidity test runner |
| Blockchain | `cast` | `cast call 0xADDR "balanceOf(address)" 0xUSER` | On-chain RPC calls |
| Blockchain | `slither` | `slither Contract.sol` | Static analysis for Solidity |
| Blockchain | `heimdall` | `heimdall decompile --rpc-url $RPC 0xADDR` | EVM bytecode decompiler |
| Misc | `CyberChef` | Web UI at https://gchq.github.io/CyberChef/ | Multi-transform data processing |
| Misc | `pwntools` | `python -c "from pwn import *; ..."` | Universal CTF scripting library |

## Quick One-Liners

### Pwn
```bash
# Pattern creation and offset finding
python3 -c "from pwn import *; print(cyclic(200))" | ./chall
python3 -c "from pwn import *; print(cyclic_find(0x61616161))"

# libc version fingerprinting
python3 -c "from pwn import *; l=LibcSearcher('puts', 0xDEAD); print(hex(l.dump('system')))"

# patchelf — replace libc for local testing
patchelf --set-interpreter ./ld-2.35.so --set-rpath . ./chall
```

### Web
```bash
# JWT secret brute-force
hashcat -a 0 -m 16500 token.jwt /usr/share/wordlists/rockyou.txt

# SSRF via Gopher to Redis
curl 'http://target/?url=gopher://127.0.0.1:6379/_%2A1%0D%0A%248%0D%0AFLUSHALL%0D%0A'

# SSTI detection
curl 'http://target/page?name={{7*7}}' | grep 49
```

### Crypto
```bash
# RSA multi-attack automation
python RsaCtfTool.py -n $N -e $E --uncipher $C --attack all

# SageMath LLL quick-start
sage -c "
M = matrix(ZZ, [[...]])
print(M.LLL())
"

# MT19937 state recovery (after 624 outputs)
python mt19937_cracker.py --outputs outputs.txt --predict 10
```

### Forensics
```bash
# strings + grep for flags
strings challenge.bin | grep -Ei "flag\{|ctf\{|[A-Z0-9]{4,5}\{" 

# PCAP: extract all HTTP objects
tshark -r capture.pcap --export-objects http,./extracted/

# Volatility: dump injected shellcode
vol3 -f mem.raw windows.malfind --dump

# PNG CRC repair for height tampering
python png_crc_height_fixer.py corrupted.png
```

### Blockchain
```bash
# Check contract storage slots
cast storage 0xCONTRACT_ADDR 0  # slot 0
cast storage 0xCONTRACT_ADDR 1  # slot 1

# Drain contract with reentrancy
forge script Attack.s.sol --rpc-url $RPC --private-key $PK --broadcast
```

## Reference Library & Modern Framework Cheat Sheet

| Ref / Search | `search_references.py` | `python ./ctf-work/scripts/search_references.py -q "term" -d -u` | Search 25 CTF resources with SHA-256 deduplication & canonical skill priority |
| Ref / Dedup | `deduplicate_references.py` | `python ./ctf-work/scripts/deduplicate_references.py` | Audit duplicate content hashes and provider copies across reference library |
| Rev / MCP | `rea-agents` | `npx -y rea-agents@6.10.1 mcp` | Reverse Engineer Anything MCP server (native, Wasm, EVM, Android) |
| Web / Browser | `browser_agent.py` | `python ./ctf-work/scripts/browser_agent.py --url <URL> --dump-dom` | Headless Playwright Chrome DOM dump, screenshot, and storage inspection |
| Crypto / Lattice | Jagiello Playbook | `cat ./ctf-tools/reference-repos/ljagiello-ctf-skills/ctf-crypto/lattice-and-lwe.md` | LLL, BKZ, Babai, CVP, SVP, and LWE solver templates |
| Pwn / Heap FSOP | Jagiello Playbook | `cat ./ctf-tools/reference-repos/ljagiello-ctf-skills/ctf-pwn/heap-fsop.md` | Modern glibc File Structure Oriented Programming templates |
