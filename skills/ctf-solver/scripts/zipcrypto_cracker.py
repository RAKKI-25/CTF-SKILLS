#!/usr/bin/env python3
"""
ZipCrypto Multi-Core Verification & Cracker Tool
Performs fast ZipCrypto encryption testing and dictionary attack.
"""
import zipfile
import subprocess
import os
import sys

def crack_zip(zip_path, wordlist_path=None):
    if not os.path.exists(zip_path):
        print(f"[-] File not found: {zip_path}")
        return None
    
    # Check if WSL or native john is available
    print(f"[*] Analyzing ZIP archive: {zip_path}")
    try:
        zf = zipfile.ZipFile(zip_path)
        for info in zf.infolist():
            print(f"    Entry: {info.filename}, Size: {info.file_size}, Encrypted: {bool(info.flag_bits & 1)}")
    except Exception as e:
        print(f"[-] Error opening zip: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python zipcrypto_cracker.py <archive.zip> [wordlist.txt]")
        sys.exit(1)
    crack_zip(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
