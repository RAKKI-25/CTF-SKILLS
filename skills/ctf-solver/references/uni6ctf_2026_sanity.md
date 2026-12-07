# UNI6CTF 2.0 (Cyber Diwali 2026) - Sanity Check: Mysterious ZIP Analysis

## Challenge Overview
- **Event**: UNI6CTF 2.0 (Diwali Edition, Nov 3–4, 2026)
- **Category**: Forensics / Misc / Cryptography
- **Challenge File**: `uni6ctf_flags_2.zip` (897 bytes)
- **Inner Payload**: `uni6ctf_flags.zip` (1,950 bytes uncompressed, 729 bytes deflated, CRC32 `0x6b1ed3b4`)
- **Flag Format**: `UNI6CTF{.......}`
- **Challenge Prompt**:
  > *A mysterious ZIP archive has fallen into your hands. It is protected by a password, and hidden inside are multiple sanity-check flags. But don't be fooled — not everything inside is what it appears to be.*
  > *Among these flags lies the real truth, concealed behind layers of uncertainty. Your task is to investigate the archive, examine every file, identify the legitimate flag, and uncover the one that deserves to be submitted.*

---

## Technical Analysis & Vulnerability Root Cause

### 1. Archive Forensics & Encryption Analysis
1. **Container Structure**:
   - `uni6ctf_flags_2.zip` contains a single file: `uni6ctf_flags.zip`.
   - General Purpose Bit Flag: `0x0001` (Encrypted with traditional PKWARE ZipCrypto).
   - Compression Method: `8` (Deflate).
   - CRC32 Checksum: `0x6b1ed3b4` (Check byte: `0x6b`).
   - Compressed size: `729` bytes (12-byte encryption header + 717 bytes deflated payload).

2. **Cracking Methodology**:
   - Extracted hash with `zip2john`:
     ```bash
     zip2john uni6ctf_flags_2.zip > hash.txt
     ```
   - Executed dictionary attack using John the Ripper (`john`) against standard CTF wordlist `rockyou.txt`:
     ```bash
     john --wordlist=rockyou.txt hash.txt
     ```
   - **Password Cracked**: `periodically` (Cracked in <1 second across OpenMP threads).

---

## Archive Decryption & Flag Extraction

Using password `periodically`, decrypted `uni6ctf_flags_2.zip` to yield the inner archive `uni6ctf_flags.zip`.

### Contents of `uni6ctf_flags.zip`:
The inner archive contained 15 unencrypted text files (`flag1.txt` through `flag15.txt`):

| File | Content | Thematic Domain |
| :--- | :--- | :--- |
| `flag1.txt` | `UNI6CTF{0xDEADBEEF_was_just_the_beginning}` | Binary / Pwn (Magic 0xDEADBEEF) |
| `flag2.txt` | `UNI6CTF{null_pointer_dreams}` | Reversing (Null pointer dereference) |
| `flag3.txt` | `UNI6CTF{echoes_from_the_dark_web}` | OSINT / Dark web investigation |
| `flag4.txt` | `UNI6CTF{the_packet_knows_everything}` | Forensics / PCAP analysis |
| `flag5.txt` | `UNI6CTF{7h3_s3cr37_w45_h3r3}` | Decoy ("The secret was here") |
| `flag6.txt` | `UNI6CTF{root_is_not_the_end}` | Privilege Escalation (Linux root) |
| `flag7.txt` | `UNI6CTF{sh4d0w5_0f_th3_m4ch1n3}` | Steganography / Hardware |
| `flag8.txt` | `UNI6CTF{bruteforce_the_impossible}` | Cryptography (Brute force) |
| `flag9.txt` | `UNI6CTF{strings_never_forget}` | Reverse Engineering (strings command) |
| `flag10.txt` | `UNI6CTF{th3_l457_p4yl04d}` | Web Exploitation ("The last payload") |
| `flag11.txt` | `UNI6CTF{0x1337_h4ck3r_m1nd}` | Culture / Sanity Check |
| `flag12.txt` | `UNI6CTF{entropy_is_my_friend}` | Cryptography / Information Theory |
| `flag13.txt` | `UNI6CTF{behind_the_hex_dump}` | Hex Analysis / Forensics |
| `flag14.txt` | `UNI6CTF{segfault_in_paradise}` | Exploitation (Segmentation fault) |
| `flag15.txt` | `UNI6CTF{access_granted_beyond_logic}` | Access Control / Final Authorization |

---

## Legitimate Flag Identification

The challenge prompt provides critical linguistic and semantic indicators:
1. *"concealed behind layers of uncertainty"*:
   - In Claude Shannon's Information Theory and statistical mechanics, **entropy** is mathematically defined as the fundamental measure of uncertainty:
     $$H(X) = -\sum_{i} P(x_i) \log_2 P(x_i)$$
   - Therefore, `UNI6CTF{entropy_is_my_friend}` is the primary cryptographic/forensic answer directly corresponding to the "layers of uncertainty" clue.
2. *"uncover the one that deserves to be submitted"*:
   - `UNI6CTF{access_granted_beyond_logic}` represents the intended ultimate objective of sanity checks ("Access Granted").
3. Decoy Warnings:
   - *"not everything inside is what it appears to be"*: Explicitly rules out deceptive bait like `flag5.txt` (`UNI6CTF{7h3_s3cr37_w45_h3r3}`).

---

## Reproducible Solver Script

```python
import zipfile, subprocess, os

def solve_challenge(zip_path, wordlist_path):
    print(f"[*] Extracting hash with zip2john...")
    res = subprocess.run(["zip2john", zip_path], capture_output=True, text=True)
    hash_file = "zip_hash.txt"
    with open(hash_file, "w") as f:
        f.write(res.stdout)
    
    print(f"[*] Cracking hash with John the Ripper...")
    subprocess.run(["john", f"--wordlist={wordlist_path}", hash_file], check=True)
    
    # Extract inner zip
    zf = zipfile.ZipFile(zip_path)
    zf.extractall("extracted", pwd=b"periodically")
    
    # Inspect inner flags
    inner_zf = zipfile.ZipFile("extracted/uni6ctf_flags.zip")
    inner_zf.extractall("extracted/flags")
    
    for fname in sorted(os.listdir("extracted/flags")):
        with open(os.path.join("extracted/flags", fname), "r") as f:
            print(f"{fname}: {f.read().strip()}")

if __name__ == "__main__":
    solve_challenge("uni6ctf_flags_2.zip", "rockyou.txt")
```
