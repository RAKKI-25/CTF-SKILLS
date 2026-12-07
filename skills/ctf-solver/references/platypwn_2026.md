# Platypwn CTF 2026 - Forensics: Public Exploits

## Challenge Overview
- **Category:** Forensics / Mobile Forensics / Memory Forensics / Exploit Forensics
- **Name:** Public Exploits (`forensics.publicexploits.zip`)
- **Platform:** Platypwn CTF 2026 (`https://platypwn.ctf.platypwnies.de/`)
- **Target OS / Kernel:** Darwin Kernel Version 24.6.0: Tue Jul 15 21:54:41 PDT 2025; `root:xnu-11417.140.69~16/RELEASE_ARM64_VRESEARCH1` (iOS 18.6 on Corellium ARM64 virtual device)
- **Flag Format:** `PP\{[-_!?A-Za-z0-9]+(::[-_A-Za-z0-9]{12})?\}`
- **True Recovered Flag:** `PP{y0ur_50urc35_7h31r_74r6375::945fd1c9}` (or without dynamic suffix: `PP{y0ur_50urc35_7h31r_74r6375}`)

---

## 1. Threat Intelligence & Vulnerability Root Cause
The challenge simulates an infection using the real-world **P7 DarkSword** iOS exploit kit (publicly documented by Google TAG, Lookout, and iVerify).
- **Delivery Vector:** Drive-by download watering-hole compromise via Safari visiting an article entitled *"The Eastside Courier — Public Money, Public Exploits"*.
- **Exploitation:** Multi-stage WebKit RCE chaining into kernel read/write, targeting iOS 18.4 - 18.7 devices, utilizing ROP/JOP gadgets (`gadget_set_all_registers_ios184`, `gadget_loop_1_ios184`, etc.) and hijacking daemon processes (`/usr/libexec/mediaplaybackd`).
- **Post-Exploitation Actions:**
  - Carves credentials, keychain, Safari history, photos, and SecureDrop messages from victim Ines Korvald (`ines.korvald@spurweite.example`).
  - Sends exfiltrated data via HTTP POST beacons to C2: `http://sqwas.shapelie.com:8882/stats`.

---

## 2. Forensic Investigation & Carving Methodology

### A. Memory Image Extraction
The provided archive `forensics.publicexploits.zip` contains `raw.zst`, a Zstandard-compressed 6.18 GB physical memory dump from a Corellium ARM64 virtual device.

### B. Identifying C2 Traffic & Exfiltrated Objects
Scanning memory for HTTP traffic reveals 45 instances of requests to `Host: sqwas.shapelie.com:8882` with the endpoint `POST /stats HTTP/1.1`. The body contains structured JSON payloads:
```json
{
  "path": "/private/var/mobile/Library/SecureDrop/kassandra-securedrop.enc",
  "category": "documents",
  "description": "SecureDrop archive",
  "size": 352,
  "deviceUUID": "FF3D65BD-0603-5450-B40C-896B2F730867",
  "data": "..."
}
```

Files targeted for exfiltration:
1. `/private/var/tmp/persona.kb` (1,514 bytes)
2. `/private/var/tmp/usersession.kb` (1,430 bytes)
3. `/private/var/tmp/keychain_dump.txt` (1,719 bytes)
4. `/private/var/mobile/Media/DCIM/100APPLE/IMG_0473.JPG` (147,943 bytes)
5. `/private/var/mobile/Library/SecureDrop/kassandra-securedrop.enc` (352 bytes)
6. `/private/var/tmp/wifi_passwords.txt` (365 bytes)
7. `/private/var/mobile/Library/Logs/CrashReporter/mediaplaybackd-2026-10-30-162204.ips` (11,410 bytes)
8. `/private/var/tmp/keychain-2.db` (1,007,616 bytes)
9. `/private/var/mobile/Library/Safari/History.db` (28,672 bytes)

---

## 3. Crash Reporter Forensics & Flag Extraction
While `kassandra-securedrop.enc` contained an intermediate verification token (`PP{n3x7_573p_publ1c_c0d3!_0p3n_y0ur_f0r3n51c5_pr_n0w::f7a4d9a3}`), the true final flag was embedded inside the crash report generated during exploit execution:
`/private/var/mobile/Library/Logs/CrashReporter/mediaplaybackd-2026-10-30-162204.ips`

### Analysis of the Faulting Thread (Thread 2483):
The exploit intentionally loaded the flag into 64-bit general-purpose ARM64 registers `x2` through `x6`, followed by a jump to an invalid pointer `0xffffbabababababa` (canary value in `pc`, `lr`, `far`, and `x0`):
```json
{
  "triggered": true,
  "id": 2483,
  "threadState": {
    "x": [
      {"value": 18446667909892324026}, // 0xffffbabababababa (canary)
      {"value": 0},
      {"value": 5787261281605349983},  // 0x50507b793075725f -> 'PP{y0ur_'
      {"value": 3832692417043314015},  // 0x353075726333355f -> '50urc35_'
      {"value": 3992497357129201460},  // 0x37683331725f3734 -> '7h31r_74'
      {"value": 8229821681275386425},  // 0x72363337353a3a39 -> 'r6375::9'
      {"value": 3762025644249266557},  // 0x343566643163397d -> '45fd1c9}'
      {"value": 0}
    ]
  }
}
```

### Decoding Script:
```python
import struct

regs = [5787261281605349983, 3832692417043314015, 3992497357129201460, 8229821681275386425, 3762025644249266557]
flag = b''.join(struct.pack('>Q', r) for r in regs).decode('ascii')
print(flag) # PP{y0ur_50urc35_7h31r_74r6375::945fd1c9}
```

Flag: `PP{y0ur_50urc35_7h31r_74r6375::945fd1c9}`
(Meaning: "your sources, their targets")
