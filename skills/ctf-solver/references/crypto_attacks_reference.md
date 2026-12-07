# Advanced CTF Cryptographic Attacks & Formulations

This reference document synthesizes attack formulations from `jvdsn/crypto-attacks` and modern CTF competitive cryptography.

---

## 1. Advanced RSA Vulnerabilities

### 1.1 Coppersmith's Theorem & Small Roots
Let $N$ be an integer and $f(x) \in \mathbb{Z}[x]$ be a monic polynomial of degree $d$. A root $x_0$ satisfying $f(x_0) \equiv 0 \pmod N$ can be found in polynomial time if:
$$|x_0| < N^{1/d}$$
* **Stereotyped Messages**: When message $m = \text{prefix} + x$, where prefix is known and $x < N^{1/e}$.
* **Boneh-Durfee Attack**: When private exponent $d < N^{0.292}$, solving $k(N - (p+q) + 1) + 1 \equiv 0 \pmod e$ reveals $d$ using bivariate Coppersmith root finding.
* **Partial Key Exposure**: If the lower or upper $n/4$ bits of $p$ (or $d$) are known, factorization of $N$ succeeds in polynomial time.

### 1.2 Multi-Cipher & Chosen Ciphertext Attacks
* **Hastad's Broadcast**: Encrypting $m$ to $k$ recipients with public exponent $e$ where $k \ge e$. Solve via Chinese Remainder Theorem (CRT) and take the integer $e$-th root.
* **Franklin-Reiter Related Message**: If $c_1 \equiv f_1(m) \pmod N$ and $c_2 \equiv f_2(m) \pmod N$ with linear relation $f_2(m) = a \cdot f_1(m) + b$, compute $\gcd(f_1(x)^e - c_1, f_2(x)^e - c_2)$ to recover $m$.
* **Bleichenbacher's PKCS#1 v1.5 Padding Oracle**: If an oracle answers whether ciphertext decrypts to valid `00 02 ...`, systematically tighten interval $[2B, 3B-1]$ where $B = 2^{8(k-2)}$.
* **Manger's Attack on PKCS#1 v2.0 (OAEP)**: Recovers plaintext in $\approx 8 \log_2 N$ queries when an oracle reveals if the decrypted integer $m < B = 2^{8(k-1)}$.

---

## 2. Lattice-Based Cryptography & Reductions

### 2.1 Lenstra–Lenstra–Lovász (LLL) Algorithm
Given basis vectors $\{b_1, b_2, \dots, b_n\}$ spanning lattice $\mathcal{L}$, LLL computes a reduced basis in polynomial time where the shortest vector satisfies:
$$\|b_1\| \le 2^{(n-1)/4} \det(\mathcal{L})^{1/n}$$

### 2.2 Hidden Number Problem (HNP) for Biased Nonces
In ECDSA, $s \equiv k^{-1}(h + r \cdot d) \pmod q \implies k \equiv s^{-1}h + s^{-1}r \cdot d \pmod q$.  
If $k$ leaks $l$ most-significant bits, write $k_i = 2^{256-l} \cdot a_i + t_i$.  
Formulate as Closest Vector Problem (CVP) / Shortest Vector Problem (SVP) using Kannan's embedding technique matrix:
$$\begin{pmatrix} q & 0 & \dots & 0 & 0 \\ 0 & q & \dots & 0 & 0 \\ \vdots & & \ddots & \vdots & \vdots \\ t_1 & t_2 & \dots & 2^{256-l}/q & 0 \\ u_1 & u_2 & \dots & 0 & 2^{256-l} \end{pmatrix}$$

### 2.3 Merkle-Hellman Knapsack Subset Sum
Given public weights $w_i$ and target sum $S = \sum w_i x_i$, construct lattice basis:
$$M = \begin{pmatrix} I_n & 2 w^T \\ 0 & 2S \end{pmatrix}$$
Apply LLL reduction; shortest vector reveals binary choice vector $x \in \{0, 1\}^n$.

---

## 3. Elliptic Curve Cryptography (ECC) Exploitation

### 3.1 Smart's Attack on Anomalous Curves
* **Condition**: Curve $E(\mathbb{F}_p)$ where order $\#E(\mathbb{F}_p) = p$ (trace of Frobenius $t = 1$).
* **Mechanism**: Lift $E$ to $p$-adic field $\mathbb{Q}_p$. Use $p$-adic logarithm map $\psi: E_1(\mathbb{Q}_p) \to p\mathbb{Z}_p$:
$$d = \frac{\psi(\tilde{Q})}{\psi(\tilde{P})} \pmod p$$
Solves ECDLP in $O(1)$ polynomial time.

### 3.2 MOV Attack (Pairing Reduction)
* **Condition**: Embedding degree $k$ is small ($k \le 6$) such that $\#E(\mathbb{F}_p) \mid (p^k - 1)$.
* **Mechanism**: Use Weil or Tate pairing $e(P, Q)$ to map points into multiplicative subgroup $\mathbb{F}_{p^k}^\times$.
$$e(P, dP) = e(P, P)^d \implies \alpha = \beta^d \in \mathbb{F}_{p^k}^\times$$
Reduces ECDLP to classical discrete log over finite field, solved via Index Calculus.

### 3.3 Singular Curves ($y^2 = x^3 + a x^2$)
* If $x^3 + ax^2$ has nodal singularity ($a \ne 0$), maps to multiplicative group $\mathbb{F}_p^\times$.
* If cusp singularity ($a = 0$), maps to additive group $\mathbb{F}_p^+$, where DLP reduces to simple modular division $d = y_Q / y_P \pmod p$.

---

## 4. PRNG & State Recovery

### 4.1 Linear Congruential Generator (LCG)
$$X_{n+1} = (A \cdot X_n + B) \pmod M$$
* **Unknown Modulus $M$**: Collect consecutive values. Compute $T_n = X_{n+1} - X_n$. Determinants $U_n = T_{n+2} T_n - T_{n+1}^2$ satisfy $\gcd(U_1, U_2, \dots) = M$.
* **Truncated LCG**: When only high bits of $X_n$ are observed, recover full state using lattice basis reduction (Kannan embedding).
