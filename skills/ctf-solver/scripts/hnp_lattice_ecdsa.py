#!/usr/bin/env python3
"""
Hidden Number Problem (HNP) / Biased Nonce ECDSA Solver
Constructs Kannan's embedding technique matrix to solve for private key d
given biased nonces: k_i = 2^l * a_i + t_i mod q.
"""

def generate_hnp_sage_script(q, msgs, sigs, bits_known):
    """
    Constructs Sage LLL lattice matrix for ECDSA biased nonces.
    """
    matrix_rows = []
    m = len(msgs)
    script = f"""
# SageMath HNP Lattice Attack on ECDSA with Biased Nonces
q = {q}
m = {m}
bits = {bits_known}

# Signatures: (r, s, hash)
sigs = {sigs}

# Construct CVP/SVP Matrix
B = 2^(256 - bits)
M = Matrix(QQ, m + 2, m + 2)

for i in range(m):
    r, s, h = sigs[i]
    t = (inverse_mod(s, q) * r) % q
    u = (inverse_mod(s, q) * h) % q
    M[i, i] = q
    M[m, i] = t
    M[m + 1, i] = u

M[m, m] = B / q
M[m + 1, m + 1] = B

print("Running LLL reduction...")
L = M.LLL()

for row in L:
    if abs(row[-1]) == B:
        print("Candidate vector found:", row)
"""
    return script

if __name__ == "__main__":
    print("HNP ECDSA Lattice Attack generator loaded.")
