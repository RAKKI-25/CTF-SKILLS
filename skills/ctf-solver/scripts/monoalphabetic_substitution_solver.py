#!/usr/bin/env python3
"""
Monoalphabetic Substitution Cipher Solver & Frequency Analysis Helper
Useful for CTF challenges involving scrambled letters, cryptograms, and simple substitution ciphers.
"""
import sys
from collections import Counter

ENGLISH_FREQ = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

def analyze_frequencies(ciphertext: str):
    letters = [c.upper() for c in ciphertext if c.isalpha()]
    total = len(letters)
    counts = Counter(letters)
    print(f"Total alphabetic characters: {total}")
    print("Frequency breakdown (most to least frequent):")
    sorted_counts = counts.most_common()
    for char, count in sorted_counts:
        pct = (count / total) * 100
        print(f"  {char}: {count:4d} ({pct:5.2f}%)")
    freq_order = "".join(c for c, _ in sorted_counts)
    print(f"Observed frequency order: {freq_order}")
    print(f"Standard English order  : {ENGLISH_FREQ}")

def apply_mapping(ciphertext: str, mapping: dict) -> str:
    res = []
    for c in ciphertext:
        if c.isalpha():
            is_u = c.isupper()
            p = mapping.get(c.lower(), mapping.get(c.upper(), '?'))
            res.append(p.upper() if is_u else p.lower())
        else:
            res.append(c)
    return "".join(res)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python monoalphabetic_substitution_solver.py <file_or_string>")
        sys.exit(1)
    target = sys.argv[1]
    try:
        with open(target, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception:
        content = target

    analyze_frequencies(content)
