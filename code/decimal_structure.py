#!/usr/bin/env python3
"""Decimal-construction structure tests (corroborating evidence for section 3.4).

Two checks, both stdlib-only and seeded:

1. Keypad adjacency and compressibility of the chosen scalars (d, k) versus a
   random null, by curve family. Elevated keypad-adjacency / compressibility is
   consistent with values typed or copy-edited as decimal strings.

2. Representation-base test: for the two core-sharing integer pairs, the longest
   shared substring in decimal, hexadecimal and binary. Note this is a
   cross-pair (shared-run) metric: the ephemeral pair keeps a long shared run
   in hex/binary only as an artifact of appending a single digit after the
   core. The clean per-value localisation test is in representation_dichotomy.py
   (repeated-trigram percentile, decimal vs hex), under which BOTH families are
   decimal-extreme and hexadecimal-ordinary -- i.e. constructed in decimal.

These are post-discovery corroboration, not the primary inference; the direct
decimal identities (master_cores.py) carry that.
"""
import csv
import difflib
import os
import random

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "x962_annexJ.csv")
KEYPAD = {"7": (0, 0), "8": (0, 1), "9": (0, 2), "4": (1, 0), "5": (1, 1),
          "6": (1, 2), "1": (2, 0), "2": (2, 1), "3": (2, 2), "0": (3, 1)}


def adj_frac(s):
    hits = sum(1 for i in range(len(s) - 1)
               if abs(KEYPAD[s[i]][0] - KEYPAD[s[i + 1]][0])
               + abs(KEYPAD[s[i]][1] - KEYPAD[s[i + 1]][1]) == 1)
    return hits / (len(s) - 1)


def comp_ratio(s):
    # Deterministic compressibility proxy: Lempel-Ziv (LZ78) phrase count
    # normalised by length. Lower = more repetitive. Unlike zlib, this is
    # build-independent and reproduces identically on any machine.
    seen, phrases, cur = set(), 0, ""
    for ch in s:
        cur += ch
        if cur not in seen:
            seen.add(cur)
            phrases += 1
            cur = ""
    if cur:
        phrases += 1
    return phrases / len(s)


def pct_le(value, length, fn, rng, trials=4000):
    v = [fn("".join(rng.choice("0123456789") for _ in range(length))) for _ in range(trials)]
    return 100.0 * sum(x <= value for x in v) / trials


def lcs(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).find_longest_match().size


def main():
    rng = random.Random(0)
    rows = list(csv.DictReader(open(DATA)))
    print("=== keypad adjacency / compressibility of chosen scalars vs random null ===")
    print(f"{'example':8}{'val':4}{'adj%':>7}{'adj_pctile':>11}{'lz':>7}{'lz_pctile':>12}")
    for r in rows:
        for key in ("d", "k"):
            s = r[key]
            a, c = adj_frac(s), comp_ratio(s)
            ap = 100 - pct_le(a, len(s), adj_frac, rng)   # pctile high adjacency
            cp = pct_le(c, len(s), comp_ratio, rng)        # pctile low ratio (compressible)
            print(f"{r['example']:8}{key:4}{a*100:6.1f}%{ap:10.1f}%{c:7.2f}{cp:11.1f}%")

    print("\n=== representation-base test: longest shared run by base ===")
    pairs = {
        "private-key core": (int("1275552191113212300012030439187146164646146646466749494799"),
                             int("5321230001203043918714616464614664646674949479949")),
        "ephemeral core": (int("1542725565216523985789236956265265265235675811949404040041"),
                           int("936523985789236956265265265235675811949404040044")),
    }
    print(f"{'pair':18}{'decimal':>9}{'hex':>6}{'binary':>8}")
    for name, (x, y) in pairs.items():
        d = lcs(str(x), str(y))
        h = lcs(format(x, "x"), format(y, "x"))
        b = lcs(format(x, "b"), format(y, "b"))
        print(f"{name:18}{d:9}{h:6}{b:8}")


if __name__ == "__main__":
    main()
