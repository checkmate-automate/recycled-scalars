#!/usr/bin/env python3
"""Restricted-digit-alphabet test (section 3.6), strongest for the prime field.

A value built by repeating a few digits uses fewer than the ten decimal digits.
For each chosen scalar this reports the number of distinct digits used, and the
probability that a uniform random decimal string of the same length would omit
at least as many digits.

For a length-L string the expected count of digits entirely absent is
10 * (9/10)**L, which is tiny for L in the 50-70 range, so omitting even two or
three digits is a ~1e-5 event. This is the test under which the prime-field
family -- weak under substring tests -- is strongly anomalous.

Standard library only; the tail probability is exact (inclusion-exclusion).
"""
import csv
import math
import os

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "x962_annexJ.csv")


def p_at_least_m_missing(length, m):
    """P(at least m of 10 digits absent) in a uniform length-L decimal string."""
    # P(exactly k present) via surjection count; easier: P(>= m missing) =
    # sum_{j=m}^{10} (-1)^(j-m) C(j-1,m-1) C(10,j) (1-j/10)^L
    prob = 0.0
    for j in range(m, 11):
        prob += ((-1) ** (j - m)) * math.comb(j - 1, m - 1) * math.comb(10, j) * ((1 - j / 10) ** length)
    return prob


def main():
    rows = list(csv.DictReader(open(DATA)))
    print("Distinct decimal digits used by each chosen scalar:\n")
    print(f"{'example':8}{'scalar':7}{'len':>5}{'distinct':>10}{'missing':>9}"
          f"{'P(>= that many missing)':>26}")
    for r in rows:
        for key in ("d", "k"):
            s = r[key]
            distinct = len(set(s))
            missing = 10 - distinct
            p = p_at_least_m_missing(len(s), missing) if missing else 1.0
            print(f"{r['example']:8}{key:7}{len(s):>5}{distinct:>10}{missing:>9}{p:>26.2e}")
    exp = 10 * (0.9 ** 58)
    print(f"\nExpected digits absent in a random 58-digit string: {exp:.3g}")
    print(f"Expected digits absent in a random 72-digit string: {10 * 0.9**72:.3g}")


if __name__ == "__main__":
    main()
