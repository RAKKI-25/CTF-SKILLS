#!/usr/bin/env python3
"""
Automated Multi-Attack RSA Solver Suite
"""
import math
from math import isqrt

def egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    g, y, x = egcd(b % a, a)
    return (g, x - (b // a) * y, y)

def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception('Modular inverse does not exist')
    return x % m

def solve_small_e(c, e=3):
    # Direct integer root
    m = int(round(c ** (1.0 / e)))
    if pow(m, e) == c:
        return m
    # High precision root
    low = 0
    high = c
    while low <= high:
        mid = (low + high) // 2
        p = pow(mid, e)
        if p == c:
            return mid
        elif p < c:
            low = mid + 1
        else:
            high = mid - 1
    return None

def fermat_factorization(n):
    a = isqrt(n)
    if a * a < n:
        a += 1
    while True:
        b2 = a * a - n
        b = isqrt(b2)
        if b * b == b2:
            return (a - b, a + b)
        a += 1

def solve_common_modulus(n, e1, e2, c1, c2):
    g, s1, s2 = egcd(e1, e2)
    if s1 < 0:
        s1 = -s1
        c1 = modinv(c1, n)
    if s2 < 0:
        s2 = -s2
        c2 = modinv(c2, n)
    return (pow(c1, s1, n) * pow(c2, s2, n)) % n
