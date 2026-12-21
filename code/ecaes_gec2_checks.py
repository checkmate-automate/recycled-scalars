"""Compare transcribed GEC 2 values. No KDF or MAC is recomputed."""

# (1) Shared secret Z, sect163k1 ECAES
Z_standard_32 = "0499B502FC8B5BAFB0F4047E731D1F9FD8CD0D8881"   # GEC 2 Sec 3.2 (standard DH)
Z_cofactor_33 = "017F645842C028976906DB086B4C7C455CB3BF53A0"   # GEC 2 Sec 3.3 (cofactor DH)

# (2) ECAES tag D: encryption-side vs decryption-side "Parse C" (printed)
# secp160r1, GEC 2 Section 3.1
EM_31_enc = "7123C870A31A81EA7583290D1BA17BC8759435ED"         # Sec 3.1.3 line "EM ="
D_31_enc  = "1CCDA9EB4ED27360BE896729AD185493622591E5"         # Sec 3.1.3 "D = MAC_MK(EM)"
EM_31_dec = "7123C870A31A81EA7583290D1BA17BC8759435ED"         # Sec 3.1.4 Parse C -> EM
D_31_dec  = "13B5920875D7AA0DBF569543A80CCE46A4A4074D"         # Sec 3.1.4 Parse C -> D
# sect163k1 (standard DH), GEC 2 Section 3.2
D_32_enc  = "183301B414C82DFA91A58311369DF0E2A6F9642C"         # Sec 3.2.3 "D = MAC_MK(EM)"
D_32_dec  = "E590457855B8521B6098F35E8EB5F0A0B078E4AD"         # Sec 3.2.4 Parse C -> D


def main():
    checks = {
        "Sections 3.2 and 3.3 have different printed Z values": Z_standard_32 != Z_cofactor_33,
        "Section 3.1 printed EM values agree": EM_31_enc == EM_31_dec,
        "Section 3.1 printed tags differ": D_31_enc != D_31_dec,
        "Section 3.2 printed tags differ": D_32_enc != D_32_dec,
    }
    for label, result in checks.items():
        print(f"{label}: {result}")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
