#!/usr/bin/env python3
"""Check six public signature equations. See SOURCES.md for input provenance."""
import csv
import hashlib
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def read(name):
    with (DATA / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, d, k, r, s, n, e):
    valid = all(0 < v < n for v in (d, k, r, s)) and (s*k - e - d*r) % n == 0
    print(f"{label}: signature equation {'OK' if valid else 'FAILED'}")
    return valid


def main():
    x962 = read("x962_annexJ.csv")
    signatures = read("gec2_signatures.csv")
    occurrences = read("gec2_occurrences.csv")
    if (sorted(row["example"] for row in x962) != ["J.2.1", "J.2.2", "J.3.1", "J.3.2"]
            or sorted(row["section"] for row in signatures) != ["2.1", "2.2"]):
        raise ValueError("Unexpected signature corpus")
    ok = True
    for row in x962:
        ok &= check("X9.62 " + row["example"], *(int(row[key]) for key in "dkrsne"))
    for row in signatures:
        entries = [v for v in occurrences if v["section"] == row["section"]
                   and v["curve"] == row["curve"] and v["protocol"] == "ECDSA"]
        if sorted(v["role"] for v in entries) != ["dU", "k"]:
            raise ValueError("Expected one private and one ephemeral value per GEC 2 signature")
        values = {v["role"]: v for v in entries}
        d, k = (int(values[key]["decimal"]) for key in ("dU", "k"))
        n = int(row["order_hex"], 16)
        r = int(row["r"])
        e = int.from_bytes(hashlib.sha1(row["message_ascii"].encode("ascii")).digest(), "big")
        ok &= check("GEC 2 " + row["section"], d, k, r, int(row["s"]), n, e)
        if int(values["k"]["point_x"], 16) % n != r:
            print("Ephemeral point mismatch")
            ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
