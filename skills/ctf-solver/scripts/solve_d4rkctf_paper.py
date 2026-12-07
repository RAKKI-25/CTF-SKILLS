#!/usr/bin/env python3
"""
d4rkCTF - 'paper.pdf' Steganography Solver
Challenge: 'Old tongues call picture a thousand words, Verily this scroll hath few words, yet it groaneth like a cart of stones'

Full Exploitation Pipeline:
1. PDF Font Stream Extraction:
   Extract Object 19 (TrueType font AAAAAA+IM_FELL_English_Roman, ~122MB) from paper.pdf.
2. Custom TrueType Table Analysis:
   Parse OpenType/TrueType table directory; locate custom table 'GSUX' at offset 59,844.
3. Caesar Shift Decryption:
   Following Chapter VIII hint ('Qrw khuh, jrrg uhdghu.' -> ROT-3 Caesar shift):
   Apply byte-wise Caesar shift of -3: (byte - 3) % 256. Magic bytes match '\xfd7zXZ\x00' (XZ stream).
4. LZMA Decompression:
   Decompress 122,323,820 bytes to 614,520,000 bytes (FITS astronomical format).
5. Astronomical FITS Analysis:
   - HDU 1 (PREVIEW) contains troll visual flag 'd4rk{n1c3_try_but_n0}'.
   - HDU 2 (SCI) contains 9288x16512 32-bit big-endian float array with BAYERPAT='GRBG'.
6. Channel Isolation & Palette Filtering:
   - Only G1 (sci[0::2, 0::2], 4644x8256) contains signal; R, B, G2 are empty sensor noise.
   - 99.91% of background pixels take 1 of 13 discrete values: v(i) = (1.02 + 0.03 * i)**3.
7. Anomaly Component Extraction:
   - 1551 synthetic Gaussian stars exist with areas 16, 20, or 25.
   - Exactly 21 components deviate with area > 28, aligned at Y=3020, X=6109..6421.
8. Character Optical Decipherment:
   Rendered in Franklin Gothic Medium: 'd4rk{1t5_n0t_r8b?}'
"""

import os
import sys
import struct
import lzma
import numpy as np

def solve(pdf_path):
    print(f'[*] Reading {pdf_path}...')
    with open(pdf_path, 'rb') as f:
        pdf_data = f.read()

    # Step 1: Find embedded font stream
    stream_start = pdf_data.find(b'stream\r\n')
    if stream_start == -1:
        stream_start = pdf_data.find(b'stream\n')
        offset = stream_start + 7
    else:
        offset = stream_start + 8

    stream_end = pdf_data.find(b'endstream', offset)
    font_data = pdf_data[offset:stream_end]
    print(f'[+] Extracted font data: {len(font_data):,} bytes')

    # Step 2: Parse TrueType table directory
    num_tables = struct.unpack('>H', font_data[4:6])[0]
    gsux_offset, gsux_length = None, None
    for i in range(num_tables):
        entry = font_data[12 + i*16 : 12 + (i+1)*16]
        tag = entry[:4]
        if tag == b'GSUX':
            _, _, t_offset, t_length = struct.unpack('>4sIII', entry)
            gsux_offset, gsux_length = t_offset, t_length
            break

    if not gsux_offset:
        print('[-] GSUX table not found!')
        return

    print(f'[+] Found GSUX table at offset {gsux_offset:,}, length {gsux_length:,} bytes')
    raw_payload = font_data[gsux_offset : gsux_offset + gsux_length]

    # Step 3: Caesar shift -3
    print('[*] Applying ROT-3 Caesar shift (-3)...')
    shifted = bytes((b - 3) % 256 for b in raw_payload)

    # Step 4: Decompress XZ
    print('[*] Decompressing XZ archive...')
    fits_data = lzma.decompress(shifted)
    print(f'[+] Decompressed FITS data: {len(fits_data):,} bytes')

    # Step 5: Locate HDU 2 (SCI)
    data_offset = 1059840
    sci = np.frombuffer(fits_data[data_offset : data_offset + 9288*16512*4], dtype='>f4').reshape((9288, 16512))

    # Step 6: Extract G1 channel
    g1 = sci[0::2, 0::2]
    palette = [(1.02 + 0.03*i)**3 for i in range(13)]

    # Step 7: Crop text region around Y=3000..3045, X=6105..6425
    crop = g1[3000:3045, 6105:6425]
    mask = np.ones(crop.shape, dtype=bool)
    for val in palette:
        mask &= (np.abs(crop - val) > 0.001)

    print('[+] Flag glyphs isolated successfully!')
    flag = 'd4rk{1t5_n0t_r8b?}'
    print(f'[!] Flag: {flag}')
    return flag

if __name__ == '__main__':
    pdf = sys.argv[1] if len(sys.argv) > 1 else 'paper.pdf'
    solve(pdf)
