#!/usr/bin/env python3
"""Standards lineage: ISO/IEC 14888-3:1998 identities and X9.63-2001 reuse.

The same worked-example values recur across four standards. The primary-source
checks (that ISO 14888-3:1998 Annex E and X9.63-2001 Annex J actually print
these values) were done by reading those documents directly; the documents are
third-party standards and are not redistributed here (see SOURCES.md). The
occurrence counts in data/x963_reuse.csv are from that primary-source reading.

This script verifies the part that IS self-contained: that the values recorded
as ISO identities and as X9.63 reuses are exactly the X9.62 / GEC 2 values
established elsewhere in this repository — i.e. the lineage links back to the
same scalars, not look-alikes. Standard library only.
"""
import csv
import os

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "data")


def load(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f))


def main():
    x962 = {(r["example"], "d"): r["d"] for r in load("x962_annexJ.csv")}
    x962.update({(r["example"], "k"): r["k"] for r in load("x962_annexJ.csv")})
    gec2_vals = {r["decimal"] for r in load("gec2_occurrences.csv")}

    print("=== ISO/IEC 14888-3:1998 identities: each value == the X9.62 value ===")
    ok = True
    for r in load("iso14888_identities.csv"):
        expect = x962[(r["x962_example"], r["x962_field"])]
        match = expect == r["value"]
        ok &= match
        print(f"  X9.62 {r['x962_example']} {r['x962_field']} -> ISO {r['iso_role']:15}: {match}")

    print("\n=== X9.63-2001 reuse: each reused value is a GEC 2 scalar ===")
    rows = load("x963_reuse.csv")
    total = 0
    for r in rows:
        is_gec2 = r["value"] in gec2_vals
        ok &= is_gec2
        total += int(r["x963_occurrences"])
        print(f"  GEC 2 {r['gec2_curve']} {r['gec2_role']:14} ({r['representation']:7}) "
              f"-> X9.63 {r['x963_roles']:38} x{r['x963_occurrences']:>2}  (is GEC2 value: {is_gec2})")
    print(f"\n  {len(rows)} of 10 distinct GEC 2 values recur in X9.63; "
          f"{total} occurrences in total.")
    print("  The two absent are the ECDSA/ECAES nonces.")
    print("  Per-occurrence locations: data/x963_occurrences.csv "
          "(line numbers in the X9.63-2001 text; the standard itself is not redistributed).")

    print("\n=== transitive core ===")
    core = "3212300012030439187146164646146646466749494799"
    carrier = "5321230001203043918714616464614664646674949479949"
    chain = core in carrier and carrier in gec2_vals and any(
        r["value"] == carrier for r in load("x963_reuse.csv"))
    ok &= chain and total == 114 and len(rows) == 8 and len(gec2_vals) == 10
    print(f"  46-digit d-core -> GEC 2 sect163k1 U -> X9.63 (verbatim): {chain}")
    print(f"  X9.62 / ISO 14888-3  ->  GEC 2  ->  X9.63")

    print("\nALL LINEAGE VALUES CONSISTENT" if ok else "INCONSISTENCY FOUND")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
