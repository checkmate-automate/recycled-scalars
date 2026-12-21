# Sources

The primary documents are third-party standards and are **not** redistributed
in this repository. The files in `data/` record public worked examples,
transcribed fields and occurrence counts.

- **ANSI X9.62-1998**, *Public Key Cryptography for the Financial Services
  Industry: The Elliptic Curve Digital Signature Algorithm (ECDSA)*, working
  draft dated 20 September 1998. Example scalars are from **Annex J**
  (J.2.1–J.2.2 over F2m; J.3.1–J.3.2 over Fp).

- **ISO/IEC 14888-3:1998**, *Information technology — Security techniques —
  Digital signatures with appendix — Part 3: Certificate-based mechanisms*. The
  elliptic-curve worked examples are in the **informative Annex E** (E.3,
  "Elliptic curve DSA"), reproducing the X9.62 J.2.1 and J.3.1 examples.

- **Certicom Research, GEC 2:** *Test Vectors for SEC 1*, version 0.3,
  September 1999. Authors: Simon Blake-Wilson, Hugh MacDonald, Minghua Qu.
  Example scalars are from Sections 2–5 (ECDSA, ECAES, ECDH, ECMQV over
  secp160r1 and sect163k1).

- **ANSI X9.63-2001**, *Public Key Cryptography for the Financial Services
  Industry: Key Agreement and Key Transport Using Elliptic Curve Cryptography*.
  The reused GEC 2 scalar values appear throughout the **Annex J** worked
  examples (the January-1999 working draft's examples annex was an empty
  placeholder; the values were added for the final edition).

- **SEC 2:** Standards for Efficient Cryptography Group, *Recommended Elliptic
  Curve Domain Parameters* (curve definitions and SEEDs).

## Verification inputs and limitations

- `x962_annexJ.csv` contains four equation inputs from the working draft. The approved January 1999 edition was not checked separately.
- `gec2_occurrences.csv` provides the public worked-example scalars and points. The two signature pairs in `gec2_signatures.csv` were cross-checked against the [crypto-pubkey 0.2.6 test vectors in the 0.2.7 diff](https://hdiff.luite.com/diff/crypto-pubkey/0.2.6/0.2.7). For sect163k1 use the earlier vector on the removed side. Both historical examples use SHA-1 on the three ASCII bytes of `abc`. Curve orders follow SEC 2. The equation and point checks are distinct from full signature verification.
- `iso14888_identities.csv` covers four scalar identities. Other fields in the examples were compared manually by the author.
- `x963_occurrences.csv` records 114 text-line locations, including 40 without individual role labels. The roles in `x963_reuse.csv` are a summary. Line numbers depend on text extraction. Two sect163k1 U records carry V labels and await page-level confirmation.
- The ECAES checks compare printed fields only. They do not independently compute the tags or keystreams.

## Comparison corpus

The 39 values in `rfc_scalars.csv` are drawn from the following selections.

- [RFC 4754 §8](https://www.rfc-editor.org/rfc/rfc4754.html#section-8) — six ECDSA inputs.
- [RFC 5114 Appendix A](https://www.rfc-editor.org/rfc/rfc5114.html#appendix-A) — sixteen ECC and MODP values.
- [RFC 5903 §8](https://www.rfc-editor.org/rfc/rfc5903.html#section-8) — six ECP values.
- [RFC 6979 Appendix A.2.1](https://www.rfc-editor.org/rfc/rfc6979.html#appendix-A.2.1) — eleven DSA-1024 values, including ten deterministic outputs.

## Related work

A. Monks, *Recycled Seeds: Provenance of Certicom’s Elliptic-Curve Parameters*, author's manuscript, December 2026.
