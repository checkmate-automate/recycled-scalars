#!/usr/bin/env python3
"""Independent point-multiplication check of the GEC 2 scalars.

For every GEC 2 private scalar d with a printed public point Q, recompute
Q = d*G from scratch and confirm it matches. This replaces the asserted
"verified" flags in gec2_occurrences.csv with a from-scratch computation,
using only the Python standard library.

Curves (SEC 2 domain parameters):
  secp160r1  - prime field F_p, short Weierstrass y^2 = x^3 + a x + b
  sect163k1  - binary field F_2^163 (Koblitz), y^2 + x y = x^3 + a x^2 + b,
               reduction polynomial f = x^163 + x^7 + x^6 + x^3 + 1
"""
import csv
import os
import sys

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "gec2_occurrences.csv")

# ---- secp160r1 (prime field) ----------------------------------------------
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF7FFFFFFF
A = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF7FFFFFFC
B = 0x1C97BEFC54BD7A8B65ACF89F81D4D4ADC565FA45
GX = 0x4A96B5688EF573284664698968C38BB913CBFC82
GY = 0x23A628553168947D59DCC912042351377AC5FB32


def p_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p1 == p2:
        lam = (3 * x1 * x1 + A) * pow(2 * y1, -1, P) % P
    else:
        lam = (y2 - y1) * pow((x2 - x1) % P, -1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def p_mul(k, g):
    r, add = None, g
    while k:
        if k & 1:
            r = p_add(r, add)
        add = p_add(add, add)
        k >>= 1
    return r


# ---- sect163k1 (binary field F_2^163, Koblitz) ----------------------------
RED = (1 << 163) | (1 << 7) | (1 << 6) | (1 << 3) | 1   # x^163+x^7+x^6+x^3+1
M = 163
BGX = 0x02FE13C0537BBC11ACAA07D793DE4E6D5E5C94EEE8
BGY = 0x0289070FB05D38FF58321F2E800536D538CCDAA3D9
BA, BB = 1, 1


def gf_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    # reduce mod RED
    deg_red = RED.bit_length() - 1
    while r.bit_length() - 1 >= deg_red:
        r ^= RED << (r.bit_length() - 1 - deg_red)
    return r


def gf_inv(a):
    # Fermat: a^(2^m - 2) in GF(2^m)
    r = 1
    for _ in range(M - 1):
        a = gf_mul(a, a)
        r = gf_mul(r, a)
    return r  # a^(2+4+...+2^(m-1)) = a^(2^m-2)


def b_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 ^ x1 ^ y2) == 0:   # P + (-P), -P = (x, x+y)
        return None
    if p1 == p2:
        lam = x1 ^ gf_mul(y1, gf_inv(x1))
        x3 = gf_mul(lam, lam) ^ lam ^ BA
        y3 = gf_mul(x1, x1) ^ gf_mul(lam, x3) ^ x3
    else:
        lam = gf_mul(y1 ^ y2, gf_inv(x1 ^ x2))
        x3 = gf_mul(lam, lam) ^ lam ^ x1 ^ x2 ^ BA
        y3 = gf_mul(lam, x1 ^ x3) ^ x3 ^ y1
    return (x3, y3)


def b_mul(k, g):
    r, add = None, g
    while k:
        if k & 1:
            r = b_add(r, add)
        add = b_add(add, add)
        k >>= 1
    return r


def main():
    ok = bad = skip = 0
    for r in csv.DictReader(open(DATA)):
        d = int(r["decimal"])
        qx, qy = r.get("point_x", ""), r.get("point_y", "")
        if not qx or not qy:
            skip += 1
            continue
        qx, qy = int(qx, 16), int(qy, 16)
        if r["curve"] == "secp160r1":
            Q = p_mul(d, (GX, GY))
        elif r["curve"] == "sect163k1":
            Q = b_mul(d, (BGX, BGY))
        else:
            skip += 1
            continue
        match = Q == (qx, qy)
        ok += match
        bad += not match
        if not match:
            print(f"  MISMATCH {r['curve']} {r['role']} d=...{r['decimal'][-6:]}")
    print(f"GEC 2 points recomputed as Q = d*G: {ok} verified, {bad} mismatched, {skip} without coordinates.")
    if bad == 0 and ok == 24 and not skip:
        print("All printed public points reproduce from the private scalar (from-scratch, stdlib).")
    # Fail loudly: a mismatch, or no points checked at all, is a non-zero exit.
    sys.exit(1 if (bad or skip or ok != 24) else 0)


if __name__ == "__main__":
    main()
