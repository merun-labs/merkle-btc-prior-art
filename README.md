# merkle-btc-prior-art

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Runtime: Python 3 Zero-Dep](https://img.shields.io/badge/Python-3.x%20Zero--Dep-3776AB.svg)]()
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8291--4263-A6CE39.svg)](https://orcid.org/0009-0009-8291-4263)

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

- **Bilingual Preprints (`CC BY 4.0`):** `paper/ZND-19_Merkle_Bitcoin_Prior_Art_EN.pdf` (`EN`) · `paper/ZND-19_Anterioridade_Merkle_Bitcoin_PT-BR.pdf` (`PT-BR`) *(attached upon Zenodo release after Bitcoin prior-art confirmation)*.
- **Prior-Art Anchoring:** Independent Bitcoin blockchain timestamping via RegistrarObra (`proof/registrarobra/`, added upon block confirmation prior to public release).

## Methodology Note

*AI-Accelerated Research:* Conception, architecture, experimental hypotheses, engineering decisions, and full accountability belong to the human author (R. Morbeck, Merun Labs). AI coding and editorial assistants were used to accelerate drafting, typesetting, and bilingual editing; all benchmarks, disassembly audits, and formal proofs were executed deterministically on real hardware and are independently reproducible with the build/test scripts above.

## License

Code is released under the **MIT License** (`LICENSE`). Accompanying bilingual preprints (`EN` and `PT-BR`) in `paper/` and on Zenodo are licensed under **CC BY 4.0**.
