# Forensics & Steganography Playbook

## 1. Memory Analysis with Volatility 3
- OS info: `python vol.py -f mem.raw windows.info` (or `linux.banner`)
- Process tree: `python vol.py -f mem.raw windows.pstree`
- Scan commands / consoles: `python vol.py -f mem.raw windows.cmdline`
- Active network connections: `python vol.py -f mem.raw windows.netscan`
- Injected code / process hollowing: `python vol.py -f mem.raw windows.malfind`
- Dump process memory: `python vol.py -f mem.raw -o dump/ windows.memmap --pid <PID> --dump`
- Dump credentials: `python vol.py -f mem.raw windows.hashdump`, `windows.lsadump`

## 2. Network Forensics (PCAP)
- Filter HTTP requests: `tshark -r file.pcap -Y "http.request" -T fields -e http.request.method -e http.host -e http.request.uri`
- Extract all HTTP files: `tshark -r file.pcap --export-objects "http,./extracted/"`
- DNS queries: `tshark -r file.pcap -Y "dns.flags.response == 0" -T fields -e dns.qry.name`
- Follow TCP stream: Wireshark GUI -> Right-click packet -> `Follow` -> `TCP Stream`.

## 3. Steganography Checklist
- **PNG / JPEG**:
  - `zsteg -a image.png`: comprehensive LSB analysis across all bit channels.
  - `stegsolve`: visualize color planes, alpha channels, and stereogram offsets.
  - `binwalk -e image.png`: carve embedded files.
  - `exiftool image.png`: read metadata comments and GPS data.
  - `steghide extract -sf image.jpg -p <passphrase>`: extract steghide hidden data.
- **Corrupted PNG Header Fix**:
  - Standard PNG magic: `89 50 4E 47 0D 0A 1A 0A`
  - IHDR chunk follows: `00 00 00 0D 49 48 44 52`
  - Bytes 16-19: Width (4 bytes)
  - Bytes 20-23: Height (4 bytes)
  - Bytes 29-32: CRC32 of IHDR data. If height has been tampered with, brute-force height to match CRC32.


## Movie Barcode Analysis & Film Palette Identification (Misc / OSINT / Forensics)
- **Concept**: A "Movie Barcode" is a chronological timeline visualization of a feature film created by compressing each frame into a 1-pixel-wide vertical strip (or calculating the average color of each frame) and placing them side by side.
- **Identification Methodology**:
  1. **Timeline & Color Scene Mapping**:
     - *Opening Logos & Titles*: Inspect the first 0-5% of columns. E.g., cyan text on black space followed by golden/yellow title crawl (`Star Wars`).
     - *Distinct Act Landscapes*:
       - Sandy / Tan / Khaki (`#766d51`): Desert planets like Tatooine (*A New Hope*, first half).
       - Solid White / Ice Blue: Snow planets like Hoth (*The Empire Strikes Back*, opening act).
       - Lush Forest Green (`#444937`): Forest planets like Endor (*Return of the Jedi*, final act).
       - Murky Swamp Green / Amber: Dagobah / Cloud City Carbonite Chamber.
  2. **Aspect Ratio & Runtime Scaling**:
     - When movie barcodes are scaled to a fixed width (e.g. 2000px) with preserved aspect ratio, their height is inversely proportional to duration:
       Height ~ H_frame * (W_target / Duration_frames)
       - Shortest runtime film -> largest height.
       - Longest runtime film -> smallest height.

## 6. Multi-Layer PDF, Font & Astronomical FITS Steganography
- **PDF Embedded Font Exploitation:** Inspect PDF stream sizes using `pdfdetach` or binary slicing. If a TrueType font (`/FontFile2`) dominates the file size (>100MB), parse the TTF table directory at offset 12 (`numTables`). Custom/rogue table tags (e.g., `GSUX`) frequently encapsulate encrypted archives.
- **Byte-level Caesar Shifting:** If initial payload bytes do not match common headers, apply Caesar shifts `(b - k) % 256` (e.g. ROT-3 hinted by text clues) to recover compressed archive magic headers (`\xfd7zXZ\x00` for XZ, `PK\x03\x04` for ZIP).
- **Astronomical FITS Header & Bayer Matrix Deconstruction:**
  - Standard FITS headers end at `END` padded to 2880-byte records.
  - Multi-extension FITS: HDU 1 often houses decoy/troll previews (`PREVIEW`), while HDU 2 contains science arrays (`SCI`).
  - For Bayer-pattern mosaics (`BAYERPAT='GRBG'`), demosaic into sub-channels (`R`, `B`, `G1`, `G2`). If channels are asymmetric, compute pixel value histograms: synthetic backgrounds frequently restrict values to discrete mathematical palettes (e.g. $v_i = (a + b \cdot i)^c$).
  - Filter synthetic background stars by connected-component area thresholds ($Area \le 25$ for point-spread stars vs $Area > 28$ for rasterized text glyphs) to extract anti-aliased flags.
  - Detailed case study: see [d4rkctf_paper_pdf_stego.md](file:///C:/Users/narra/CTF_KNOWLEDGE_BASE(1)/skills/ctf-solver/references/d4rkctf_paper_pdf_stego.md).

## 7. Aviation & Aerial OSINT Geolocation (Glacier CTF: GVA - VIE / Find Me If You Can)
- **Challenge Profile**: An aerial photograph taken from an airliner cabin window showing snow-covered mountains, an airplane wing with a colored winglet, and an atmospheric contrail.
- **Flight Identification Methodology**:
  1. **Route Constraints**: Given origin and destination (e.g. `GVA - VIE`, Geneva to Vienna), identify non-stop operators. Austrian Airlines (`OS` / `AUA`) is the sole scheduled direct operator.
  2. **Livery & Airframe Profiling**:
     - Extract winglet/sharklet geometry and colorimetric profile (e.g. Red `#891b28` on white wing = Austrian Airlines A320/A320neo or E195).
     - Passenger window seating geometry: Starboard window (right side) behind the wing gives a view facing South across the main Alpine crest while flying heading ~065° (ENE).
  3. **Callsign vs Flight Number Delineation**:
     - *Marketed Flight / Flight Number*: IATA designator + route number (e.g., `OS152` for morning flight, `OS154` for afternoon flight).
     - *ATC Callsign*: ICAO designator + operational callsign (e.g., `AUA152` or `AUA154`).
  4. **Sensor & Temporal Triangulation**:
     - Camera EXIF: Device model (e.g. Sony Xperia 1 IV `XQ-CT54`), firmware version (`64.2.A.2.134` March 2024 rollout), exposure parameters (1/2500s at f/1.7, ISO 64 indicates bright midday/morning sun, pointing to morning flight `OS152`).
     - EXIF Orientation: Tag 274 = 3 indicates 180° rotation; inverting reveals upright Alpine ridgelines and upward-pointing winglets.
  5. **Topographic & Glaciological Ground-Truthing**:
     - Along the GVA-VIE corridor, cruising altitude (FL300+) is reached 15-20 min post-departure (~150-180 km ENE of GVA).
     - Clue pun (*"This is Glacier CTF, what did you expect??"*) confirms targeting of the prominent **Great Aletsch Glacier (Grosser Aletschgletscher)** (`46.44` N, `8.08` E; Konkordiaplatz `46.50` N, `8.03` E) or **Rhone Glacier** (`46.57` N, `8.38` E).
     - Assemble flag following `gctf{{Marketed flight/Flightnumber}_{ATC callsign}_{LAT.xx}_{LONG.xx}}`.



## 8. Git Thin-Pack Delta Side-Channel Oracle (GlacierCTF: Thin Ice)
- **Challenge Architecture**: A Git daemon is configured with `--enable=receive-pack`, `--disable=upload-pack`, and `--disable=upload-archive`. A sensitive file (`flag.txt`) is committed to the repository, but `/srv/git/shared.git/hooks/update` is set to `exit 1` (blocking branch updates).
- **Vulnerability Concept**:
  - Git wire push protocols support **thin packs** containing `OBJ_REF_DELTA` (type 7) objects that are delta-compressed against base objects already present on the server.
  - When a push is received with `report-status`, `receive-pack` resolves the thin pack deltas into loose objects and verifies whether the requested reference targets exist *before* evaluating the update hook.
  - If a target `<new_sha>` does not exist, `report-status` returns `ng <ref> missing necessary objects`.
  - If `<new_sha>` was successfully unpacked and resolved from the delta, Git calls `hooks/update`, which exits 1 and produces `ng <ref> hook declined`.
- **Extraction Methodology**:
  1. **Commit -> Tree Hash Leak**:
     - The server advertises `refs/heads/main` (commit SHA-1 is known). Commit layout is fixed (166 bytes); offsets 5..44 contain the 40-char hex tree hash.
     - For each hex position, generate 16 candidate commits in a single push stream. The candidate returning `hook declined` reveals the exact hex digit.
  2. **Tree -> Flag Blob SHA-1 Leak**:
     - Tree layout is fixed (36 bytes: `100644 flag.txt\0` + 20-byte binary blob SHA-1).
     - Target trees use gitlink mode `160000` (`160000 sub\0` + 19 dummy bytes + 1 leaked byte), which completely bypasses Git's internal tree connectivity checks.
     - Send 256 candidate values in one push stream per byte to recover the 20 raw bytes of the flag blob SHA-1.
  3. **Flag Blob -> Flag Content Leak**:
     - Probe flag length by testing base length headers against the `unpack ok` status.
     - Delta-copy each character of the flag into a blob object updated at `refs/tags/tag_<char>`, querying the printable ASCII character set in a single round trip per character.

## 9. Active Noise Cancellation & Infrasound Dual-Tone Steganography (GlacierCTF: band kid intensifies)
- **Challenge Architecture**: Two `.wav` files (`wav1.wav` and `wav2.wav`), identical in length (5,798,064 samples, 131.48 seconds at 44,100 Hz mono PCM) and perceptually indistinguishable to human hearing, both playing the Soviet National Anthem ("band kid intensifies" meme).
- **Core Principles & Physics**:
  1. **Active Noise Cancellation (ANC) Subtraction**:
     - Active Noise Cancellation functions via destructive interference: combining an original acoustic wave with an exact anti-phase replica ($180^\circ$ inversion) eliminates common audio.
     - Calculating `diff = wav1 - wav2` cleanly cancels the entire audible musical spectrum (> 20 Hz), eliminating 99.8% of the audible signal power.
  2. **Infrasound Frequency Masking (< 20 Hz)**:
     - The residual difference signal resides strictly in the infrasound spectrum between 3.0 Hz and 18.5 Hz. Because the human auditory threshold has a hard cutoff at ~20 Hz, humans perceive `wav1.wav` and `wav2.wav` as completely identical.
  3. **Packet Framing & Symbol Timing**:
     - Downsampling with proper antialiasing or computing high-resolution Fourier analysis reveals exactly **21 discrete packets** spaced by 6.23 seconds (276,098 samples or 310 frames at 100 Hz hop 2, spanning 130.8 seconds total).
     - Standard flag framing constraints: 21 symbols correspond to `flag{...lol}`.
  4. **Dual-Tone Infrasound Encoding**:
     - The transmitter employs 8 discrete infrasonic frequencies:
       - $F_0 \approx 3.05\text{ Hz}$
       - $F_1 \approx 6.43\text{ Hz}$
       - $F_2 \approx 7.92\text{ Hz}$
       - $F_3 \approx 11.45\text{ Hz}$
       - $F_4 \approx 13.58\text{ Hz}$
       - $F_5 \approx 15.52\text{ Hz}$
       - $F_6 \approx 17.05\text{ Hz}$
       - $F_7 \approx 18.50\text{ Hz}$
     - Each packet plays a superposition of two frequencies $(F_i, F_j)$. When $i = j$ (diagonal matrix element), a pure single sinusoid is emitted (e.g. $P_{21} = (3, 3) = F_3$ at 11.45 Hz for `}`).
     - Packet-to-pair mapping:
       - $P_{01} = (0, 2) \to \text{'f'}$
       - $P_{02} = (4, 6) \to \text{'l'}$
       - $P_{03} = (0, 6) \to \text{'a'}$
       - $P_{04} = (1, 6) \to \text{'g'}$
       - $P_{05} = (6, 7) \to \text{'\{'}$
       - $P_{06} = (1, 6) \to \text{'g'}$
       - $P_{07} = (1, 5) \to \text{'c'}$
       - $P_{08} = (1, 4) \to \text{'t'}$
       - $P_{09} = (0, 2) \to \text{'f'}$
       - $P_{10} = (0, 3) \to \text{'h'}$
       - $P_{11} = (2, 6) \to \text{'y'}$
       - $P_{12} = (0, 4) \to \text{'m'}$
       - $P_{13} = (1, 3) \to \text{'n'}$
       - $P_{14} = (0, 5) \to \text{'b'}$
       - $P_{15} = (4, 7) \to \text{'o'}$
       - $P_{16} = (4, 5) \to \text{'s'}$
       - $P_{17} = (4, 5) \to \text{'s'}$
       - $P_{18} = (4, 6) \to \text{'l'}$
       - $P_{19} = (4, 7) \to \text{'o'}$
       - $P_{20} = (4, 6) \to \text{'l'}$
       - $P_{21} = (3, 3) \to \text{'\}'}$
- **Flag**: `flag{gctfhymnbosslol}` (or `gctf{hymnbosslol}`)

## 10. Windows Memory Forensics: MS Paint Undo DIB & DWM Surface Recovery
- **Challenge Pattern**: A raw physical memory dump (`evidence.raw`, Windows 10 x64) seized from a live machine where no suspicious files exist on disk, but sensitive content was drawn on screen and scribbled over right before capture.
- **Root Cause & Artifact Structure**:
  1. `windows.pslist` / `windows.cmdline` reveals `mspaint.exe` running in the active user session (`SessionId = 1`).
  2. Avoid `windows.memmap --dump` for targeted visual recovery when kernel pages are mapped into the process CR3 (produces multi-GB dumps). Instead, use `windows.vadinfo --pid <PID> --dump` to extract only user-mode VAD allocations.
  3. **MS Paint Canvas & Undo Buffers**:
     - MS Paint allocates private `PAGE_READWRITE` VADs (`VadS`) for each canvas state (blank canvas, pre-scribble undo snapshot, and current scribbled canvas) as raw bottom-up 24-bit BGR DIB pixel buffers (e.g., `600 * 300 * 3 = 540,000` bytes padded to 4 KB pages `540,672`).
     - Paint's shared window surface (`600 x 300` canvas embedded in the `1040 x 744` window UI, 32-bit BGRA = `3,096,576` bytes) also appears in both `mspaint.exe` and `dwm.exe` (`Shared`/mapped RW VADs), while `dwm.exe` holds the full desktop framebuffer (`1024 x 768 x 4 = 3,145,728` bytes) and composited desktop snapshots.
  4. **Automated Stride Recovery**:
     - Compute mean absolute vertical pixel difference `np.abs(rows[1:] - rows[:-1]).mean()` across candidate widths (checking both packed `w * bpp` and 4-byte aligned DIB strides `(w * 3 + 3) & ~3`). The true width exhibits a sharp minimum in row-to-row difference.
     - Flip vertically (`[::-1]`) and swap channels (`BGR -> RGB`) to render bottom-up Windows DIBs cleanly.
- **Flag**: `NVR{I_D0_N0T_P4}`

