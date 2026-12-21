"""Measure the longest shared decimal substring in the selected RFC corpus."""
import csv
import difflib
import os

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "rfc_scalars.csv")


def lcs(a, b):
    m = difflib.SequenceMatcher(None, a, b, autojunk=False).find_longest_match()
    return m.size, a[m.a:m.a + m.size]


def main():
    rows = list(csv.DictReader(open(DATA)))
    vals = [(r["id"], r["decimal"]) for r in rows]
    n = len(vals)
    best = (0, "", "", "")
    pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            pairs += 1
            size, sub = lcs(vals[i][1], vals[j][1])
            if size > best[0]:
                best = (size, vals[i][0], vals[j][0], sub)
    print(f"RFC comparison corpus: {n} scalars, {pairs} pairs")
    print(f"Longest shared decimal substring across all pairs: {best[0]} digits")
    print(f"  {best[1]} ~ {best[2]}: {best[3]!r}")
    print()


if __name__ == "__main__":
    main()
