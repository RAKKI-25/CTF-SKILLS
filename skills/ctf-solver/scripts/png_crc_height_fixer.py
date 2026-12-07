#!/usr/bin/env python3
"""
PNG Dimensions & CRC32 Brute-Force Repair Tool
"""
import zlib
import struct
import sys

def repair_png(filename, output_name="fixed.png"):
    with open(filename, "rb") as f:
        data = bytearray(f.read())
        
    # Standard PNG Header: 89 50 4E 47 0D 0A 1A 0A
    # IHDR chunk: Length (4 bytes), Type (4 bytes 'IHDR'), Width (4 bytes), Height (4 bytes), ...
    ihdr_start = 12 # Start of 'IHDR'
    expected_crc = struct.unpack(">I", data[29:33])[0]
    width = struct.unpack(">I", data[16:20])[0]
    height = struct.unpack(">I", data[20:24])[0]
    
    print(f"[*] Current Header Dimensions: {width} x {height}")
    print(f"[*] Expected IHDR CRC32: {hex(expected_crc)}")
    
    current_crc = zlib.crc32(data[12:29])
    if current_crc == expected_crc:
        print("[+] CRC32 matches perfectly! Image dimensions are intact.")
        return
        
    print("[*] CRC mismatch! Brute-forcing height...")
    # Brute force height up to 4096
    for h in range(1, 4096):
        # Update height bytes in IHDR chunk
        chunk = data[12:20] + struct.pack(">I", h) + data[24:29]
        if zlib.crc32(chunk) == expected_crc:
            print(f"[+] Found correct height: {h}")
            data[20:24] = struct.pack(">I", h)
            with open(output_name, "wb") as out:
                out.write(data)
            print(f"[+] Saved repaired image to {output_name}")
            return
            
    print("[-] Could not find matching height within range.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        repair_png(sys.argv[1])
    else:
        print("Usage: python png_crc_height_fixer.py <corrupt_image.png>")
