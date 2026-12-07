#!/usr/bin/env python3
"""
iOS Memory Forensics & C2 Exfiltration Carver
Specialized for memory dumps involving iOS exploit kits (such as DarkSword) and HTTP C2 beacons.
Carves JSON metadata and base64-encoded exfiltrated files from memory and attempts decryption
using recovered keychain credentials.
"""

import re
import os
import json
import base64
import hashlib
from Crypto.Cipher import AES

def carve_exfiltrated_files(dump_path, output_dir, chunk_size=64*1024*1024, overlap=1024*1024):
    os.makedirs(output_dir, exist_ok=True)
    pat = re.compile(rb'\{"path":"([^"]+)","category":"([^"]+)","description":"([^"]+)","size":(\d+),"deviceUUID":"([^"]+)","data":"([^"]*)"\}')
    
    saved = set()
    with open(dump_path, 'rb') as f:
        prev = b''
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            data = prev + chunk
            for m in pat.finditer(data):
                p = m.group(1).decode('utf-8', errors='ignore')
                size = int(m.group(4))
                b64_data = m.group(6)
                fname = os.path.basename(p)
                if fname not in saved and len(b64_data) > 0:
                    try:
                        raw_bytes = base64.b64decode(b64_data)
                        out_path = os.path.join(output_dir, fname)
                        with open(out_path, 'wb') as out_f:
                            out_f.write(raw_bytes)
                        print(f"[+] Carved {fname} ({len(raw_bytes)} bytes, expected {size})")
                        saved.add(fname)
                    except Exception as e:
                        print(f"[-] Failed to decode {fname}: {e}")
            prev = chunk[-overlap:]
    return saved

def decrypt_openssl_archive(enc_file_path, password, iterations=10000, hash_name='sha256'):
    with open(enc_file_path, 'rb') as f:
        data = f.read()
    
    if not data.startswith(b'Salted__'):
        raise ValueError("File does not start with OpenSSL magic 'Salted__'")
    
    salt = data[8:16]
    ciphertext = data[16:]
    
    key_iv = hashlib.pbkdf2_hmac(hash_name, password.encode('utf-8'), salt, iterations, 48)
    key = key_iv[:32]
    iv = key_iv[32:48]
    
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(ciphertext)
    
    pad_len = decrypted[-1]
    if pad_len < 16 and all(b == pad_len for b in decrypted[-pad_len:]):
        return decrypted[:-pad_len].decode('utf-8', errors='replace')
    return decrypted.decode('utf-8', errors='replace')

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} <raw_memory_dump> <output_dir>")
        sys.exit(1)
    carve_exfiltrated_files(sys.argv[1], sys.argv[2])
