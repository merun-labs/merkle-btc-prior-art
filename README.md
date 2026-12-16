# merkle-btc-prior-art

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25305944.svg)](https://doi.org/10.5281/zenodo.25305944)
[![Runtime: Python 3 Zero-Dep](https://img.shields.io/badge/Python-3.x%20Zero--Dep-3776AB.svg)]()
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8291--4263-A6CE39.svg)](https://orcid.org/0009-0009-8291-4263)
[![Bitcoin Prior Art](https://img.shields.io/badge/Bitcoin%20Block-%23980431-F7931A.svg)](proof/registrarobra/README.md)

**Reproducible artifact for ZND-19:** *"Cryptographic Prior-Art Anchoring via Domain-Separated SHA-256 Merkle Trees on Bitcoin"* (R. Morbeck, Merun Labs, Brasília, DF, Brazil).

## Overview

A zero-dependency Python (`hashlib` standard library only) reference engine demonstrating scalable, zero-disclosure prior-art anchoring via Bitcoin `OP_RETURN`:
1. **RFC 6962 Domain Separation:** prefixes leaves with `0x00` and internal nodes with `0x01`, blocking leaf-vs-internal second-preimage forgery (`PASS`, verified root `ffed4f64fad542cf...`).
2. **Hyperbolic On-Chain Amortization (`153 vB` P2WPKH TX model):** reduces on-chain footprint from `153.00 vB/work` (`N=1`) to `12.75 vB/work` (`N=12`, `91.67%` savings), `6.12 vB/work` (`N=25`, `96.00%`), `3.06 vB/work` (`N=50`, `98.00%`), and `0.15 vB/work` (`N=1024`, `99.90%`).
3. **Offline Verification & Tamper Rejection:** `128–320 B` inclusion proofs verify in `13–30 us` with `100%` pass rate and `100%` single-bit tamper rejection across all batch sizes.

## Quick Reproduction

### Linux / macOS
```bash
make test
```

### Windows
```bat
run_tests.bat
```

## Reference Results (`merkle_prior_art.py`, `153 vB` P2WPKH `OP_RETURN` Model)

| Batch $N$ | vB / Work | Fee Savings | Depth | Proof Size | Build (`us`) | Verify (`us`) | 1-Bit Tamper Rej. |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | `153.00` | `0.00%` | `0` | `0 B` | `2.3` | `13.00` | `100%` |
| `12` | `12.75` | `91.67%` | `4` | `128 B` | `38.5` | `18.73` | `100%` |
| `25` | `6.12` | `96.00%` | `5` | `160 B` | `81.6` | `17.07` | `100%` |
| `50` | `3.06` | `98.00%` | `6` | `192 B` | `115.9` | `19.21` | `100%` |
| `256` | `0.60` | `99.61%` | `8` | `256 B` | `556.7` | `29.80` | `100%` |
| `1,024` | `0.15` | **`99.90%`** | `10` | `320 B` | `3,001.3` | `28.62` | `100%` |

## Companion Papers & Provenance

- **Bilingual Preprints (`CC BY 4.0`):** [`paper/ZND-19_Merkle_Bitcoin_Prior_Art_EN.pdf`](paper/ZND-19_Merkle_Bitcoin_Prior_Art_EN.pdf) (`EN`) · [`paper/ZND-19_Anterioridade_Merkle_Bitcoin_PT-BR.pdf`](paper/ZND-19_Anterioridade_Merkle_Bitcoin_PT-BR.pdf) (`PT-BR`).
- **Prior-Art Anchoring (Bitcoin Block `#980431`):** Independent Bitcoin mainnet timestamping via RegistrarObra in [`proof/registrarobra/`](proof/registrarobra/README.md) (`TX 649e5a3540511b4a08b392751b2f48c07128f000c3e2c7defbe2efbcd43c861f` — 8-language certificates + `.ots` OpenTimestamps proofs).

## Methodology Note

*AI-Accelerated Research:* Conception, architecture, experimental hypotheses, engineering decisions, and full accountability belong to the human author (R. Morbeck, Merun Labs). AI coding and editorial assistants were used to accelerate drafting, typesetting, and bilingual editing; all benchmarks, disassembly audits, and formal proofs were executed deterministically on real hardware and are independently reproducible with the build/test scripts above.

## License

Code is released under the **MIT License** (`LICENSE`). Accompanying bilingual preprints (`EN` and `PT-BR`) in `paper/` and on Zenodo are licensed under **CC BY 4.0**.

## v1.1.0 Dual-Silicon Update (ACM/IEEE/USENIX Standard)
- **Dual-Silicon v1.1 Replication (Linux Intel Arrow Lake / Python 3.14.4):** `100%` inclusion & tamper rejection verified across `N=1..1024`; offline proof verification drops to **`4.02–6.73 µs`** (`578.6 µs` build at `N=1024`).
