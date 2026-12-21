#!/usr/bin/env python3
"""Representation dichotomy on a matched null: decimal-extreme, hex-ordinary.

The localisation test behind section 3.3. For each X9.62 Annex J example we
test the chosen private key d and ephemeral scalar k for repeated-trigram
structure, in decimal and in hexadecimal, against a SINGLE matched null:
integers drawn uniformly from [1, n-1] (the actual scalar range), with each
draw scored in BOTH bases. This fixes the mismatched nulls of earlier drafts
(one sampled 2^bitlength, allowing out-of-range/short values; another sampled
free digit strings with leading zeros).

Reported statistic: the inclusive upper-tail fraction
    p = (hits + 1) / (trials + 1),
where hits = number of null draws at least as repetitive as the observed value.
The +1 is the standard Monte-Carlo estimator; a zero-hit cell therefore does NOT
mean "p < 1/trials" -- with 50,000 trials, zero hits bounds the one-sided 95%
tail at about 0.006%, no tighter.

If the values were built as decimal strings, the structure should appear in
decimal and vanish in hexadecimal, for both the private-key and the
ephemeral-scalar families. Standard library only; seeded.
"""
import csv
import os
import random

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "x962_annexJ.csv")
TRIALS = 50000
SEED = 314159


def rep_trigrams(s):
    counts = {}
    for i in range(len(s) - 2):
        counts[s[i:i + 3]] = counts.get(s[i:i + 3], 0) + 1
    return sum(v - 1 for v in counts.values() if v > 1)


def main():
    rng = random.Random(SEED)
    rows = list(csv.DictReader(open(DATA)))
    print(f"Repeated-trigram upper-tail fraction p=(hits+1)/(trials+1), "
          f"{TRIALS} draws uniform in [1,n-1], each scored in both bases.\n")
    print(f"{'example':8}{'d dec':>12}{'k dec':>12}{'d hex':>12}{'k hex':>12}")
    for r in rows:
        n = int(r["n"])
        draws = [rng.randrange(1, n) for _ in range(TRIALS)]
        cells = []
        for fmt in ("d", "x"):
            dec_scores = [rep_trigrams(format(t, fmt)) for t in draws]
            for key in ("d", "k"):
                obs = rep_trigrams(format(int(r[key]), fmt))
                hits = sum(sc >= obs for sc in dec_scores)
                cells.append((hits + 1) / (TRIALS + 1))
        # cells order: d-dec, k-dec, d-hex, k-hex
        d_dec, k_dec, d_hex, k_hex = cells
        print(f"{r['example']:8}{d_dec*100:11.3f}%{k_dec*100:11.3f}%"
              f"{d_hex*100:11.2f}%{k_hex*100:11.2f}%")


if __name__ == "__main__":
    main()
