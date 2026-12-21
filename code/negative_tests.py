#!/usr/bin/env python3
"""Negative controls: finite searches for constants, ASCII and seed matches.

Checks that the two master cores:
  (1) do not match the decimal expansion of pi, e, or small square roots,
  (2) contain no embedded printable ASCII when read as bytes (unlike the
      "MinghuaQu" marker found in the curve seeds),
  (3) do not appear in the decimal expansion of the example curves' SEEDs.

Standard library only (uses decimal for high-precision constants).
"""
import difflib
from decimal import Decimal, getcontext

getcontext().prec = 320
D_CORE = "3212300012030439187146164646146646466749494799"
K_CORE = "652398578923695626526526523567581194940404004"

# Published SEEDs of the example curves (hex).
SEEDS = {
    "c2tnb191v1": "4E13CA542744D696E67687561517552F279A8C84",
    "c2tnb239v1": "D34B9A4D696E676875615175CA71B920BFEFB05D",
    "prime192v1": "3045AE6FC8422F64ED579528D38120EAE12196D5",
    "prime239v1": "E43BB460F0B80CC0C0B075798E948060F8321B7D",
}


def longest_shared(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).find_longest_match().size


def arctan(inv):
    x = Decimal(1) / inv
    x2, term, total, n = x * x, x, x, 1
    while abs(term) > Decimal(10) ** -315:
        term = -term * x2
        total += term / (2 * n + 1)
        n += 1
    return total


def main():
    import math
    pi = 16 * arctan(Decimal(5)) - 4 * arctan(Decimal(239))
    e = sum(Decimal(1) / Decimal(math.factorial(k)) for k in range(160))
    consts = {"pi": pi, "e": e}
    for r in (2, 3, 5, 6, 7, 8, 10, 11, 13):
        consts[f"sqrt{r}"] = Decimal(r).sqrt()

    print("(1) Irrational-constant check (>= 8 shared digits would print):")
    hit = False
    for name, val in consts.items():
        digits = str(val).replace(".", "").lstrip("0")[:300]
        for core, lbl in ((D_CORE, "d_core"), (K_CORE, "k_core")):
            s = longest_shared(digits, core)
            if s >= 8:
                print(f"    {name} shares {s} digits with {lbl}")
                hit = True
    print("    none" if not hit else "")

    print("\n(2) Embedded-ASCII check (printable run >= 4 bytes would print):")
    hit = False
    for core, lbl in ((D_CORE, "d_core"), (K_CORE, "k_core")):
        n = int(core)
        b = n.to_bytes((n.bit_length() + 7) // 8, "big")
        run = ""
        for ch in b:
            run = run + chr(ch) if 32 <= ch <= 126 else ""
            if len(run) >= 4:
                print(f"    {lbl}: {run!r}")
                hit = True
                break
    print("    none at this threshold" if not hit else "")

    print("\n(3) Seed-relation check (cores vs curve SEED decimals, >= 6 shared digits):")
    hit = False
    for cn, sh in SEEDS.items():
        sd = str(int(sh, 16))
        for core, lbl in ((D_CORE, "d_core"), (K_CORE, "k_core")):
            s = longest_shared(sd, core)
            if s >= 6:
                print(f"    {cn} seed shares {s} digits with {lbl}")
                hit = True
    print("    none at this threshold" if not hit else "")


if __name__ == "__main__":
    main()
