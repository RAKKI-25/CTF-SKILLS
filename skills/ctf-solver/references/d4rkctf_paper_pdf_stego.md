# d4rkCTF - paper.pdf (Multi-Layer TrueType & FITS Steganography)

## Challenge Overview
- **Name:** paper.pdf
- **Category:** Forensics / Steganography
- **File:** `paper.pdf` (~122 MB)
- **Prompt:** *"Old tongues call picture a thousand words, Verily this scroll hath few words, yet it groaneth like a cart of stones find the flag broo"*
- **Flag:** `d4rk{1t5_n0t_r8b?}`

---

## Technical Architecture & Steganography Chain

The challenge implements a 6-stage nested steganographic container with anti-analysis decoys and subtle visual hints embedded throughout medieval-styled prose chapters:

```
paper.pdf (~122MB)
  └── Object 19 Stream (Embedded TrueType Font AAAAAA+IM_FELL_English_Roman)
        └── Non-Standard Font Table 'GSUX' (Offset 59,844; 122,323,820 bytes)
              └── ROT-3 Caesar Cipher (Hint: Ch. VIII 'Qrw khuh, jrrg uhdghu.')
                    └── XZ Archive (\xfd7zXZ\x00)
                          └── FITS Astronomy Image (extracted.bin, 614,520,000 bytes)
                                ├── HDU 1 (PREVIEW): Decoy Troll Flag ("d4rk{n1c3_try_but_n0}")
                                └── HDU 2 (SCI): 9288x16512 Bayer Matrix ('GRBG')
                                      └── Channel G1 (sci[0::2, 0::2], 4644x8256)
                                            ├── Background: 13 Discrete Palette Values
                                            ├── Decoy: 1530 Synthetic Gaussian Stars (Area 16/20/25)
                                            └── Real Flag: 21 Connected Components (Franklin Gothic Medium)
                                                  └── "d4rk{1t5_n0t_r8b?}"
```

---

## Detailed Step-by-Step Breakdown

### 1. PDF Structure & Embedded Font Extraction
- Running `pdfimages` or standard text extraction on `paper.pdf` yields only a 5-page scholarly text with 12 chapters, with total extracted text under 10 KB, yet the PDF file size is 122 MB.
- Inspecting PDF object sizes reveals Object 19 (`/FontFile2`) accounts for >99.9% of the PDF file size (~122 MB).
- Extracting the uncompressed stream of Object 19 yields a TrueType font (`IM_FELL_English_Roman`).

### 2. TrueType Table Directory & 'GSUX'
- Standard TrueType fonts contain tables such as `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, `OS/2`.
- Parsing the table directory (starting at offset 12) reveals a rogue table tag `GSUX`:
  - Tag: `b'GSUX'`
  - Offset: `59,844`
  - Length: `122,323,820` bytes
- The first bytes of this table appear high-entropy / pseudo-random: `0x00 0x3a 0x7d 0x5b 0x5d 0x03...`.

### 3. Caesar Shift Decryption (ROT-3)
- Chapter VIII of the PDF text includes the archaic clue: *"Qrw khuh, jrrg uhdghu."*
- Deciphering with ROT-3 / Caesar shift (-3) yields: *"Not here, good reader."*
- Applying byte-wise Caesar subtraction `(b - 3) % 256` to the `GSUX` payload transforms the header:
  `[0x00, 0x3a, 0x7d, 0x5b, 0x5d, 0x03] -> [0xfd, 0x37, 0x7a, 0x58, 0x5a, 0x00]`
  which matches the standard magic signature of an **XZ / LZMA archive** (`\xfd7zXZ\x00`).

### 4. Decompression to Astronomical FITS
- Decompressing via `lzma.decompress()` produces a 614,520,000-byte file starting with the FITS header:
  `SIMPLE  =                    T / file does conform to FITS standard`
- The file contains 3 Header/Data Units (HDUs):
  1. **HDU 0 (Primary):** Header only, metadata.
  2. **HDU 1 (PREVIEW):** 512x512 8-bit image displaying a rendering of:
     `d4rk{n1c3_try_but_n0}` (Troll Flag).
  3. **HDU 2 (SCI):** Science data, shape `(9288, 16512)` of big-endian 32-bit floats (`>f4`), with header:
     - `BAYERPAT = 'GRBG'`
     - `COMMENT The pilgrims carried only bread.` (hinting at Chapter VII "The Thirteenth Bread").

### 5. Bayer Pattern & Palette Dissection
- Separating the Bayer channels:
  - `R = sci[1::2, 0::2]` -> Sensor noise ($\mu \approx 0, \sigma \approx 0.01$).
  - `B = sci[0::2, 1::2]` -> Sensor noise ($\mu \approx 0, \sigma \approx 0.01$).
  - `G2 = sci[1::2, 1::2]` -> Sensor noise ($\mu \approx 0, \sigma \approx 0.01$).
  - `G1 = sci[0::2, 0::2]` -> Contains the actual astronomical nebula and hidden data ($4644 \times 8256$).
- Examining pixel distribution in `G1` reveals that 99.91% of all pixels assume one of exactly 13 discrete mathematical values:
  $$v_i = (1.02 + 0.03 \cdot i)^3 \quad \text{for } i \in \{0, 1, \dots, 12\}$$
  Directly matching Chapter VII's clue of "thirteen loaves of bread".

### 6. Isolating the Flag Text from Background Stars
- Chapter XI clues: *"count its dots by their kind... A great departure is called a sign"*.
- Filtering out all pixels matching the 13 discrete background values leaves 1551 synthetic Gaussian stars with areas of 16, 20, or 25 pixels.
- Exactly 21 connected components possess anomalous areas ($28 \le \text{Area} \le 218$), perfectly aligned horizontally along row $Y \approx 3020$ across columns $X = 6109 \dots 6421$.
- Slicing $G1[3000:3045, 6105:6425]$ reveals rasterized text anti-aliased in pixel intensities.

### 7. Font Glyphs Decipherment
- Matching glyph shapes against font libraries confirms the font is **Franklin Gothic Medium** (`framd.ttf`):
  - Glyph 1–5: `d4rk{`
  - Glyph 6–9: `1t5_`
  - Glyph 10–13: `n0t_`
  - Glyph 14: `r`
  - Glyph 15: `8` (two closed symmetric loops sitting on baseline, matching `8` with 0 descender)
  - Glyph 16: `b` (left vertical ascender, right round bowl)
  - Glyph 17: `?` (curved hook, stem, gap, dot)
  - Glyph 18: `}` (closing brace)
- Full Flag: **`d4rk{1t5_n0t_r8b?}`**
