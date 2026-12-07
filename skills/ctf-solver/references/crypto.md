# CTF Cryptography Master Playbook

This reference provides attack decision trees, mathematical formulas, and solver blueprints for classical, modern, and post-quantum crypto challenges.

## 1. RSA Attacks Decision Tree
- **Is $e$ small ($e=3$)?**
  - If $m^e < N$: Direct integer cube root: $m = \sqrt[3]{c}$.
  - If padded with small difference: Franklin-Reiter Related Message Attack.
  - If same message sent to $e$ recipients: Hastad's Broadcast Attack (Chinese Remainder Theorem + root).
- **Are $p$ and $q$ close ($|p - q| < N^{1/4}$)?**
  - Fermat Factorization: search $a = \lceil\sqrt{N}\rceil, \lceil\sqrt{N}\rceil + 1, \dots$ until $a^2 - N = b^2$. Then $p = a - b, q = a + b$.
- **Is $d$ small ($d < \frac{1}{3} N^{1/4}$)?**
  - Wiener's Attack: continued fractions of $\frac{e}{N}$ yield candidate $\frac{k}{d}$.
- **Is $d < N^{0.292}$?**
  - Boneh-Durfee Attack using LLL lattice reduction.
- **Is $N$ factorable online?**
  - Query Factordb API: `http://factordb.com/api?query=...`
- **Common Modulus Attack**:
  - Two ciphertexts $c_1 = m^{e_1} \pmod N$, $c_2 = m^{e_2} \pmod N$ with $\gcd(e_1, e_2) = 1$.
  - Extended Euclidean: $e_1 s_1 + e_2 s_2 = 1$.
  - $m = c_1^{s_1} \cdot c_2^{s_2} \pmod N$.

## 2. Elliptic Curve Cryptography (ECC)
- **Order Factorable (Smooth $n$)**:
  - Pohlig-Hellman algorithm reduces the discrete log over curve $E(\mathbb{F}_p)$ to subgroups of prime power factors.
- **Anomalous Curves ($#E(\mathbb{F}_p) = p$)**:
  - Smart's Attack: maps points to the p-adic field $\mathbb{Q}_p$ where discrete log is solved via simple p-adic logarithm in $O(\log p)$!
- **Singular Curves ($y^2 = x^3 + ax + b$ with $\Delta = 0$)**:
  - Cusp singularity: curve is isomorphic to additive group $(\mathbb{F}_p, +)$.
  - Node singularity: curve is isomorphic to multiplicative group $(\mathbb{F}_p^\times, \cdot)$.

## 3. Lattice Reduction (LLL & CVP)
- **Knapsack / Merkle-Hellman**:
  Given target sum $S = \sum_{i=1}^n a_i x_i$ with $x_i \in \{0, 1\}$.
  Construct the basis matrix:
  $$M = \begin{pmatrix} 2 & 0 & \dots & 0 & a_1 \\ 0 & 2 & \dots & 0 & a_2 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \dots & 2 & a_n \\ 1 & 1 & \dots & 1 & S \end{pmatrix}$$
  Running `M.LLL()` finds short vector with entries in $\{\pm 1\}$, directly recovering $x_i$.
- **ECDSA Biased Nonce $k$**:
  If the upper or lower bits of nonce $k$ are known or fixed across multiple signatures $(r_i, s_i)$, formulate as Hidden Number Problem (HNP) and solve using Babai's Nearest Plane / LLL.

## 4. PRNG Exploitation
- **Mersenne Twister (MT19937)**:
  - 32-bit state consists of 624 integers.
  - Output tempering is fully invertible (bit shifts and masks can be reversed step-by-step).
  - Given 624 consecutive outputs, the internal state can be 100% reconstructed to predict all future and past random values.
