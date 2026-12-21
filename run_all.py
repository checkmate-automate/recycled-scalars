#!/usr/bin/env python3
"""Run every analysis script and save its output to results/.

Usage:  python3 run_all.py

No dependencies beyond the Python 3 standard library. Monte-Carlo scripts
are seeded, so output is reproducible across runs and machines.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "code")
RESULTS = os.path.join(HERE, "results")

# Run order: verification first, then structure, then controls.
ORDER = [
    "verify_signatures",
    "verify_points",
    "within_document_reuse",
    "master_cores",
    "decimal_dichotomy",
    "representation_dichotomy",
    "decimal_structure",
    "restricted_alphabet",
    "negative_tests",
    "fingerprint_transfer",
    "standards_lineage",
    "ecaes_gec2_checks",
]


def main():
    os.makedirs(RESULTS, exist_ok=True)

    # Every expected script must be present; a missing one is a failure, not a
    # silent skip.
    missing = [s for s in ORDER if not os.path.exists(os.path.join(CODE, s + ".py"))]
    scripts = [s for s in ORDER if s not in missing]
    # Also run any script in code/ not listed in ORDER, so nothing is omitted.
    extra = [f[:-3] for f in sorted(os.listdir(CODE))
             if f.endswith(".py") and f[:-3] not in ORDER]
    scripts += extra

    failed = 0
    for name in scripts:
        path = os.path.join(CODE, name + ".py")
        proc = subprocess.run([sys.executable, "-I", path],
                              capture_output=True, text=True, encoding="utf-8")
        out = proc.stdout + (("\n[stderr]\n" + proc.stderr) if proc.stderr else "")
        with open(os.path.join(RESULTS, name + ".out"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(out.rstrip() + "\n")
        status = "ok" if proc.returncode == 0 else f"FAIL ({proc.returncode})"
        failed += proc.returncode != 0
        print(f"  {name:26} {status}" + ("  [not in expected list]" if name in extra else ""))
    for name in missing:
        print(f"  {name:26} MISSING (expected)")
    problems = failed + len(missing)
    print(f"\n{len(scripts)} scripts run, {failed} failed, {len(missing)} missing. "
          f"Output in results/.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
