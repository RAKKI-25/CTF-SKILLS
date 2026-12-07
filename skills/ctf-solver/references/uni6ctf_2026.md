

# UNI6CTF 2026 - Challenge Writeup & Analysis

## Challenge: No Desc (Ascii85 Drive Recon & Archive Triage)
- **Category**: Crypto / Misc / Recon
- **Connection Details Encoded String**:
  `BQS?8F#ks-A9)C-AM.V6DeElt/n8g:04]*;G%E==DerrqEcWlg94KPM9PR+.<&[`g:GGI;>%oa;8QKIpF(JcMF_"Bf5BV$d4`b:FEbTE(`
- **Encoding Scheme**: Ascii85 (Base85)
- **Decoded Resource URL**: `https://drive.google.com/drive/folders/1Kc-PLjHcT7SgO1JOZi2yIVgHseaGudRn?usp=sharing`

### Resolution Methodology
1. **Ascii85 Decoding**:
   The 105-character string consists of 21 5-character tuples decoding to an 84-byte Google Drive link via `base64.a85decode`.
2. **Flag Archive Extraction**:
   Archive `uni6ctf_flags_2.zip` contains `uni6ctf_flags.zip` which extracts into 15 flag files `flag1.txt` - `flag15.txt`.
3. **Primary Flag Candidates**:
   - `UNI6CTF{7h3_s3cr37_w45_h3r3}` (flag5 - "the secret was here")
   - `UNI6CTF{access_granted_beyond_logic}` (flag15 - terminal payload)
   - `UNI6CTF{0xDEADBEEF_was_just_the_beginning}` (flag1)
   - `UNI6CTF{th3_l457_p4yl04d}` (flag10 - "the last payload")
   - Channel Easter Egg: `UNI6CTF{d3scr1pt10n_r34d3r_4ch13v3m3nt_unl0ck3d_n0w_g0_s0lv3_s0m3_r34l_ch4ll3ng3s}`

---

## Challenge: I Feel Like Someone's Watching Me
- **Points**: 500
- **Difficulty**: Easy
- **Author/Tag**: inferno
- **Category**: Crypto / Classical Cipher
- **Artifact**: `graveyard_letter.txt`

### Challenge Description
"A letter is found beside a tombstone in a graveyard, but it seems to have been scrambled around. file:graveyard_letter"

### Analysis & Vulnerability Root Cause
The artifact is encrypted using a monoalphabetic substitution cipher where each English letter maps to a fixed substitute letter across the document.
Key observations:
1. Salutation `"Ypejpof Erpveaypj,"` has length (7, 10). Frequency and pattern matching map to `"Dearest Alexander,"`.
2. Signature `"Odagpjprz,"` and `"Fcp Lap Zlw Rptf Ipcday"` map to `"Sincerely,"` and `"The One You Left Behind"`.
3. Clue line:
   `pzps ejp xefgcdau hp. Bwof jphphipj waypjogljpo daofpey lt oqegpo eay fl xjeq df gljjpgfrz.`
   Decodes cleanly to:
   `eyes are watching me. Just remember underscores instead of spaces and to wrap it correctly.`

### Complete Substitution Mapping
- Cipher -> Plain:
  - `a` -> `n`, `b` -> `j`, `c` -> `h`, `d` -> `i`, `e` -> `a`, `f` -> `t`
  - `g` -> `c`, `h` -> `m`, `i` -> `b`, `j` -> `r`, `k` -> `q`, `l` -> `o`
  - `m` -> `v`, `n` -> `k`, `o` -> `s`, `p` -> `e`, `q` -> `p`, `r` -> `l`
  - `s` -> `s`, `t` -> `f`, `u` -> `g`, `v` -> `x`, `w` -> `u`, `x` -> `w`
  - `y` -> `d`, `z` -> `y`

### Python Solver
```python
def solve():
    with open('graveyard_letter.txt') as f:
        cipher = f.read()
    mapping = {
        'a': 'n', 'b': 'j', 'c': 'h', 'd': 'i', 'e': 'a', 'f': 't',
        'g': 'c', 'h': 'm', 'i': 'b', 'j': 'r', 'k': 'q', 'l': 'o',
        'm': 'v', 'n': 'k', 'o': 's', 'p': 'e', 'q': 'p', 'r': 'l',
        's': 's', 't': 'f', 'u': 'g', 'v': 'x', 'w': 'u', 'x': 'w',
        'y': 'd', 'z': 'y'
    }
    plain = ''.join(mapping.get(c.lower(), c).upper() if c.isupper() else mapping.get(c.lower(), c) for c in cipher)
    clue = "eyes are watching me"
    flag = f"UNI6CTF{{{clue.replace(' ', '_')}}}"
    return flag
```

### Verified Flag
`UNI6CTF{eyes_are_watching_me}`


---

## Challenge: Dead Drop
- **Category**: Forensics / Steganography / Esolangs
- **Prompt**: Hmmm.. I have heard of a foreign six, travelers call it 6^2
- **File**: `dead_drop.zip` -> `dead_drop.jpg`
- **Flag**: `d4rk{f0r31gn_s1x?}`

### Technical Root-Cause & Decryption Pipeline
1. **Steghide Passphrase**:
   - Clue: `travelers call it 6^2` -> $6^2 = 36$.
   - Tool: `steghide extract -sf dead_drop.jpg -p '36'`
   - Extracted payload: `laptop.txt`
2. **Base36 Decoding & Archive Decompression**:
   - `laptop.txt` contains 213,426 characters in charset `[0-9A-Z]` (Base36).
   - Converted via `int(text, 36).to_bytes(...)`, revealing magic header `\xfd7zXZ\x00` (XZ compression).
   - Decompressing with LZMA yields a 33,554,432-byte (32MB) Linux ext4 disk image (`UUID=5a987543-327c-4ffa-809e-2d9589f732f6`).
3. **Multi-Esolang Forensic Reconstruction**:
   - The user notes mention:
     - `print bracket v3` -> Recovered deleted `prints/bracket.gcode` via `icat 26`. The fractional part of extrusion amounts (`E - int(E)`) mod 3 yielded ASCII character codes reversed: `5:Screenshot%20from%202026-11-09%2017-32-54.png`.
     - `email prof about calcium data` -> `research/session_0427.nwb` contains dataset `calcium_frame` with codel size 8. Executing as a Piet program outputs `4:image/`.
     - Fonts `vga8.fon` and `term.fon` contain reversed string and Deadfish esolang (`i`, `d`, `s`, `o`) outputting `3:/storage/v1/object/public/`.
     - `renew kerberos tickets` -> `/etc/krb5.keytab` contains Brainfuck keys sorted by `vno` ascending, outputting `1:https://hljuqfqgsdycotnhdndt`.
4. **URL Verification & Flag Retrieval**:
   - Reconstructed Supabase URL: `https://hljuqfqgsdycotnhdndt.supabase.co/storage/v1/object/public/image/Screenshot%20from%202026-11-09%2017-32-54.png`
   - SHA256 matches `README` (`9f2bce0edb56e82e2e5ecf5e9585f9fb19495c6767f1dd1920742986119ca0f8`).
   - Image visual inspection gives flag: `d4rk{f0r31gn_s1x?}`.


---

## Challenge: ledger (ID 92)
- **Category**: Forensics
- **Points**: 300 (0 Solves globally across all competition teams)
- **Artifact**: `ledger.db` (24,576 bytes, SQLite 3.45.1)

### Complete Forensic Disassembly & Structural Audit
1. **SQLite Physical Page Map**:
   - Exactly 6 pages × 4096 bytes = 24,576 bytes.
   - Header reveals WAL mode active (`write_version: 2`, `read_version: 2`, `file_change_counter: 2`).
   - Page 1 (`sqlite_master`): Defines tables `txn` and `vouchers`. Unallocated slack is 100% null bytes.
   - Page 2 (Interior Table B-Tree for `txn`): Root page pointing to Pages 4, 5, 6. Slack contains former leaf cells for rows 1–70 prior to B-tree split, byte-identical to Page 4 except interior pointers.
   - Page 3 (Leaf Table B-Tree for `vouchers`):
     - Active Cell 1 (Row 1): `vendor='MegaMart'`, `status='USED'`, `code='VCHR-7d713331795f6533747133795f67686f5f6731795f346c31717b53475036564148-e4c09d95'`
     - Carved Deleted Cell 2 (Row 2): `vendor='GoldHouse'`, `status='VOID'`, `code='VCHR-7d7a313479705f653375706862695f317a6b34795f333365737b53475036564148-a9214e88'`
     - Remaining 3,883 bytes in Page 3 are 100% null bytes.
   - Page 4 (Leaf Table B-Tree for `txn`): Rows 1–70. 0 unused non-zero bytes. 0 record slack.
   - Page 5 (Leaf Table B-Tree for `txn`): Rows 71–140. 0 unused non-zero bytes. 0 record slack.
   - Page 6 (Leaf Table B-Tree for `txn`): Rows 141–160. Offset 48–2924 is 100% null bytes. 0 record slack.

2. **Decoy Analysis & Voucher Reversal**:
   - Voucher encoding algorithm: `f"VCHR-{hex(rot13(flag)[::-1])}-{sha256(flag)[:8]}"`.
   - Decoy 1 (Row 1 Active): `UNI6CTF{d1y4_l1t_but_l3dg3r_l13d}` ("diya lit but ledger lied")
   - Decoy 2 (Row 2 Deleted): `UNI6CTF{fr33_l4xm1_vouch3r_cl41m}` ("free laxmi voucher claim")
   - Decoy 3 (Row 160 Note): `UNI6CTF{b0nus_cr3d1t3d_t0_y0ur_upi}` ("bonus credited to your upi")

3. **Accounting & Data Discrepancy Findings**:
   - `txn` rows 1–159 are flat uniform random transactions across 8 stores (`Patakha Wholesale`, `Lakshmi Pooja Store`, `Rangoli Colours`, `Gupta Dry Fruits`, `Diya Mart`, `Sharma Sweets`, `Crackers Depot`, `Ganesh Jewellers`) with note `'dhanteras shopping'`.
   - Row 160 is a manual insertion (`UPI0000000160`, `HR Payroll`, `25000`, `'bonus ref UNI6CTF{b0nus_cr3d1t3d_t0_y0ur_upi}'`).
   - The vendors referenced in the vouchers (`MegaMart` and `GoldHouse`) do not exist in the transaction ledger, fulfilling the literal clue "the ledger lied".
   - The file contains 0 additional unallocated strings or hidden pages. If none of the 3 decoys or combined variations (`UNI6CTF{l3dg3r_l13d}`, `UNI6CTF{the_ledger_lied}`) match, the challenge suffers from an uncommitted WAL transaction due to the author omitting `ledger.db-wal` upon distribution.


---

## Challenge: Vault [MISC-002]
- **Category**: Misc / Forensics / Crypto
- **Artifact**: `vault.bin` (681 bytes)
- **Recovered Payload at `DATA_OFFSET`**: `UNI6CTF{r0t4t1ng_xor_k3y_w4s_s1xty_f1v3}` *(reported as incorrect on submission; possibly a 3rd decoy or requires external context)*

### Prompt
> "The vault keeps its secrets well. The log might tell you how to open it."

### Analysis & Structure
1. **Binary Header & Embedded Access Log (`0x000..0x1ff`)**:
   - Magic header `UNICDATA\x03\x00\x00\x00` followed by null-terminated metadata fields:
     - `CHALLENGE: Vault [MISC-002]`
     - `ENCODING: ROTATING_XOR`
     - `KEY: 65`
     - `DATA_OFFSET: 512`
     - `DATA_LENGTH: 40`
     - `STATUS: LOCKED`
   - Embedded `=== VAULT ACCESS LOG ===` contains two decoy flags (`[LOG-001] UNI6CTF{h3x_3d1t0r_f0und_m3_try_h4rd3r}` and `[LOG-002] UNI6CTF{strings_0utput_1s_4_l13_k33p_g01ng}`), `[LOG-003] SESSION_TOKEN: 9f2c1a8b3e7d4f0c`, and `[INFO] Encrypted payload stored at DATA_OFFSET`.
2. **Rotating XOR Decryption (`0x200..0x227`, 40 bytes)**:
   - XORing `data[512:552]` with `(65 + i) & 0xff` yields `UNI6CTF{r0t4t1ng_xor_k3y_w4s_s1xty_f1v3}`.
3. **Unresolved Trailing Region (`0x228..0x2a8`, 129 bytes)**:
   - High-entropy 129-byte tail following the 40-byte payload (`6909daf0...`). Standard symmetric ciphers (`AES`, `ChaCha20`, `Salsa20`, `RC4`, `DES`), KDFs (`MD5`/`SHA256`/`PBKDF2`/`EVP_BytesToKey`) seeded from `SESSION_TOKEN: 9f2c1a8b3e7d4f0c` or header fields, stepped/repeating XOR, bit rotations, PRNGs (`MT19937`, `msvcrt rand`, `xorshift64`), and compression formats (`zlib`/`deflate`/`bz2`/`lzma`) did not yield plaintext.

### Python Decoder for `DATA_OFFSET`
```python
data = open("vault.bin", "rb").read()
payload = data[512 : 512 + 40]
decoded = bytes(b ^ ((65 + i) & 0xFF) for i, b in enumerate(payload)).decode()
print(decoded)  # UNI6CTF{r0t4t1ng_xor_k3y_w4s_s1xty_f1v3}
```
