#!/usr/bin/env python3
"""Shared decimal cores across X9.62-1998 Annex J and GEC 2.

Computes the longest common decimal substring between every pair of distinct
scalars in the combined corpus, and shows that the only pairs sharing a long
run belong to two families: one 46-digit private-key core and one 45-digit
nonce core. Also demonstrates that deleting a single internal insertion from
each X9.62 J.2.2 value restores the full core, and reports a Monte-Carlo null
to show how improbable these shared runs are.

Standard library only.
"""
import csv
import difflib
import os
import random

HERE = os.path.dirname(__file__)
X962 = os.path.join(HERE, "..", "data", "x962_annexJ.csv")
GEC2 = os.path.join(HERE, "..", "data", "gec2_occurrences.csv")

D_CORE = "3212300012030439187146164646146646466749494799"
K_CORE = "652398578923695626526526523567581194940404004"


def lcs(a, b):
    m = difflib.SequenceMatcher(None, a, b, autojunk=False).find_longest_match()
    return m.size, a[m.a:m.a + m.size]


def corpus():
    vals = {}
    for r in csv.DictReader(open(X962)):
        vals[f"X962 {r['example']} d"] = r["d"]
        vals[f"X962 {r['example']} k"] = r["k"]
    seen = set()
    for r in csv.DictReader(open(GEC2)):
        if r["decimal"] in seen:
            continue
        seen.add(r["decimal"])
        vals[f"GEC2 {r['curve']} ...{r['decimal'][-6:]}"] = r["decimal"]
    return vals


def main():
    vals = list(corpus().items())
    th = 10
    print(f"Shared decimal substrings >= {th} digits across {len(vals)} distinct scalars "
          f"({len(vals) * (len(vals) - 1) // 2} pairs):\n")
    edges = []
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            size, sub = lcs(vals[i][1], vals[j][1])
            if size >= th:
                edges.append((size, vals[i][0], vals[j][0], sub))
    for size, a, b, sub in sorted(edges, reverse=True):
        print(f"  {size:3}  {a:22} ~ {b:22}  {sub}")
    print(f"  total edges >= {th}: {len(edges)}")

    print("\nSingle-insertion restoration in X9.62 J.2.2:")
    j22d = next(r["d"] for r in csv.DictReader(open(X962)) if r["example"] == "J.2.2")
    j22k = next(r["k"] for r in csv.DictReader(open(X962)) if r["example"] == "J.2.2")
    for lbl, val, core, ins in [("J.2.2 d", j22d, D_CORE, "7534"),
                                ("J.2.2 k", j22k, K_CORE, "672")]:
        restored = any(core in (val[:i] + val[i + len(ins):])
                       for i in range(len(val)) if val[i:i + len(ins)] == ins)
        print(f"  deleting {ins!r} from {lbl} restores the full {len(core)}-digit core: {restored}")

    random.seed(0)
    mx = []
    for _ in range(3000):
        a = "".join(random.choice("0123456789") for _ in range(55))
        b = "".join(random.choice("0123456789") for _ in range(55))
        mx.append(lcs(a, b)[0])
    mx.sort()
    print(f"\nNull (random 55-digit pairs): mean longest shared run {sum(mx)/len(mx):.2f}, "
          f"99th pct {mx[int(0.99*len(mx))]}, max {max(mx)}")


if __name__ == "__main__":
    main()
