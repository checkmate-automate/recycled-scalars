# Recycled Secrets

**Shared Decimal Structure in Early Elliptic-Curve Standards**
Ashok Monks, 21 December 2026

[Read the paper (PDF)](Recycled-Secrets.pdf) · [Download the Word manuscript](Recycled-Secrets.docx) · [Sources and scope](SOURCES.md)

Of 153 pairs of distinct worked-example values, **147 share at most six consecutive decimal digits. The remaining six share 38 to 46.** The six long matches form two groups of three, one for private keys and one for ephemeral scalars.

![Distribution of longest shared decimal runs across 153 pairs. No pair has a longest match of 7 to 37 digits.](figures/figure2.png)

The examples come from the September 1998 X9.62 draft and Certicom’s GEC 2. The paper traces related values into ISO/IEC 14888-3 and X9.63. It examines published test vectors. The evidence does not establish who assembled them, which document came first in the editing process, or any weakness in operational keys.

## Reproduce the results

Use Python 3.11 or later from the repository root. The analysis uses the standard library and local data files. No downloads or credentials are needed.

```sh
python run_all.py
python audit/check.py
```

The first command runs 12 scripts and refreshes [results/](results/). The second writes supplementary checks to the terminal. Compare them with [audit/check.txt](audit/check.txt). Use a normal Python interpreter with assertions enabled. The point reconstruction can take a few minutes.

| Paper | Supporting material |
| --- | --- |
| Figure 1 · Two shared blocks | [Alignment](figures/figure1.png), [digit strings](data/cores.txt), [substring results](results/master_cores.out) |
| Figure 2 · All 153 comparisons | [Distribution](figures/figure2.png), [pair counts and subsequences](audit/check.txt) |
| Table 1 · Matched decimal and hexadecimal simulations | [50,000 draws per example](results/representation_dichotomy.out) |
| Table 2 · Reuse within GEC 2 | [24 recorded selections](results/within_document_reuse.out) |
| Figure 3 and Tables 3–4 · Documentary links | [Diagram](figures/figure3.png), [identities and counts](results/standards_lineage.out) |
| Section 3.6 · Later comparison corpus | [RFC values](data/rfc_scalars.csv), [longest match](results/fingerprint_transfer.out) |
| Section 6 · Verification | [Six signature equations](results/verify_signatures.out), [24 point checks](results/verify_points.out) |

## Reading the data

Keep decimal and hexadecimal columns as text when importing CSV files into a spreadsheet. Automatic numeric conversion can round the long values. The figures are the images embedded in the manuscript. The scripts reproduce the numerical findings.

The historical standards are cited in [SOURCES.md](SOURCES.md). The checks establish internal consistency of the transcriptions. Checking the original wording or confirming incomplete role labels requires consulting the cited editions.

## Citation

Monks, Ashok (2026). *Recycled Secrets: Shared Decimal Structure in Early Elliptic-Curve Standards*. [Research manuscript and accompanying materials](https://github.com/checkmate-automate/recycled-scalars).

[MIT license](LICENSE)
