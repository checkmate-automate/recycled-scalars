#!/usr/bin/env python3
"""Census of exact scalar reuse within GEC 2.

GEC 2 presents four protocols (ECDSA, ECAES, ECDH, ECMQV) on two curves. This
groups every example scalar selection by its exact value and reports which
ones recur across examples. Every occurrence is point-verified in the source
data (the 'verified' column), so these are genuine reused secrets, not
transcription artifacts.
"""
import csv
import os
from collections import defaultdict

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "gec2_occurrences.csv")


def main():
    with open(DATA) as f:
        rows = list(csv.DictReader(f))
    assert all(r["verified"] == "True" for r in rows), "unverified point present"

    groups = defaultdict(list)
    for r in rows:
        groups[(r["curve"], r["decimal"])].append(
            f"{r['section']}:{r['protocol']}:{r['role']}"
        )

    pairs = 0
    print("Exact within-document reuse (same scalar in more than one example):\n")
    for (curve, dec), occ in sorted(groups.items()):
        if len(occ) > 1:
            pairs += len(occ) * (len(occ) - 1) // 2
            kind = "nonce" if any(o.split(":")[2] == "k" for o in occ) else "private key"
            print(f"  {curve:9} {kind:11} ...{dec[-10:]}  x{len(occ)}")
            print(f"      {', '.join(occ)}")
    print(f"\nTotal exactly-equal selection pairs: {pairs}")
    print(f"Distinct scalar values: {len(groups)} across {len(rows)} selections")

    print("\nNonce k reused across different protocols:")
    for (curve, dec), occ in sorted(groups.items()):
        protos = {o.split(":")[1] for o in occ}
        if any(o.split(":")[2] == "k" for o in occ) and len(protos) > 1:
            print(f"  {curve:9} k ...{dec[-8:]}  ->  {', '.join(sorted(protos))}")


if __name__ == "__main__":
    main()
