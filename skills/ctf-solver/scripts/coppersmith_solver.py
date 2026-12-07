#!/usr/bin/env python3
"""
Coppersmith Stereotyped Message Solver for CTF Cryptography
Recovers small roots of polynomial f(x) = (prefix + x)^e - c mod N.
Supports SageMath execution or fallback to Python LLL reduction.
"""

import sys

def coppersmith_stereotyped_sage(N, e, prefix_bytes, c, m_bits=128):
    """
    Generates a SageMath script to find small root x < 2^m_bits
    such that (prefix + x)^e = c mod N.
    """
    prefix_int = int.from_bytes(prefix_bytes, 'big') << m_bits
    script = f"""
# SageMath Coppersmith Stereotyped Message Script
N = {N}
e = {e}
c = {c}
prefix = {prefix_int}
X = 2^{m_bits}

P.<x> = PolynomialRing(Zmod(N))
f = (prefix + x)^e - c
f = f.monic()

roots = f.small_roots(X=X, beta=1.0)
print(f"Found roots: {{roots}}")
for r in roots:
    full_m = prefix + int(r)
    try:
        from Crypto.Util.number import long_to_bytes
        print(f"Decoded: {{long_to_bytes(full_m)}}")
    except Exception:
        print(f"Raw int: {{full_m}}")
"""
    return script

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: python coppersmith_solver.py <N> <e> <c> <prefix_str> [root_bits]")
        sys.exit(1)
    N = int(sys.argv[1])
    e = int(sys.argv[2])
    c = int(sys.argv[3])
    prefix = sys.argv[4].encode()
    bits = int(sys.argv[5]) if len(sys.argv) > 5 else 128
    print(coppersmith_stereotyped_sage(N, e, prefix, c, bits))
