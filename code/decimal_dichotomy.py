#!/usr/bin/env python3
"""The input/output decimal dichotomy (corroborating; section 3.3).

The repetitive decimal structure sits in the CHOSEN values (d, k) and not in
the COMPUTED values (r, s). This is reported descriptively: it is consistent
with d and k having been written as decimal strings, but r and s are compared
only descriptively -- we do not assert that the group operations must destroy
all decimal patterns.

Null: integers drawn uniformly from [1, n-1] (the actual scalar range), scored
for repeated-trigram count. Statistic: raw hit count out of TRIALS, and the
inclusive estimator (hits+1)/(trials+1). A zero-hit cell only bounds the tail
(with 20,000 trials, ~0.015% one-sided 95%); it is NOT "< 1/trials".

Standard library only; seeded.
"""
import csv
import os
import random

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "x962_annexJ.csv")
TRIALS = 20000


def rep_trigrams(s):
    counts = {}
    for i in range(len(s) - 2):
        counts[s[i:i + 3]] = counts.get(s[i:i + 3], 0) + 1
    return sum(v - 1 for v in counts.values() if v > 1)


def main():
    rng = random.Random(0)
    rows = list(csv.DictReader(open(DATA)))
    print(f"Repeated-decimal-trigram hits out of {TRIALS} draws uniform in [1,n-1] "
          f"(chosen d,k vs computed r,s); p=(hits+1)/(trials+1):\n")
    print(f"{'example':8}{'d (chosen)':>18}{'k (chosen)':>18}"
          f"{'r (computed)':>18}{'s (computed)':>18}")
    for r in rows:
        n = int(r["n"])
        draws = [rep_trigrams(str(rng.randrange(1, n))) for _ in range(TRIALS)]
        cells = []
        for x in ("d", "k", "r", "s"):
            obs = rep_trigrams(r[x])
            hits = sum(sc >= obs for sc in draws)
            p = (hits + 1) / (TRIALS + 1)
            cells.append(f"{hits} ({p*100:.3f}%)")
        print(f"{r['example']:8}" + "".join(f"{c:>18}" for c in cells))
    print("\nChosen d, k sit in the decimal tail; computed r, s do not. The")
    print("representation control (decimal vs hex) is in representation_dichotomy.py.")


if __name__ == "__main__":
    main()
