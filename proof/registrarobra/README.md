# Bitcoin Blockchain Provenance (RegistrarObra)

This directory contains independent prior-art proofs anchored in the **Bitcoin mainnet** via [RegistrarObra](https://registrarobra.com.br) (OpenTimestamps / Merkle root anchoring) for **`merkle-btc-prior-art` (`ZND-19`)**.

## Bitcoin Mainnet Anchor Summary

| Field | Value |
| :--- | :--- |
| **Bitcoin Block** | `#980431` |
| **Block Timestamp** | `2026-12-16 16:11:14 UTC` (`16/12/2026 13:11:14 BRT`) |
| **Block Hash** | `0000000000000000000064c7885363f3b21fab4d062dfe08822c59845a798615` |
| **Bitcoin Transaction (TXID)** | [`649e5a3540511b4a08b392751b2f48c07128f000c3e2c7defbe2efbcd43c861f`](https://mempool.space/tx/649e5a3540511b4a08b392751b2f48c07128f000c3e2c7defbe2efbcd43c861f) |
| **Declared Author / Holder** | `R. Morbeck` (`Merun Labs Ltda · CNPJ 42.879.955/0001-00`) |

## Anchored Artifacts (`v1.0.0` Prior Art)

| Artifact | SHA-256 | Certificates | OpenTimestamps Proof |
| :--- | :--- | :--- | :--- |
| `ZND-19_Merkle_Bitcoin_Prior_Art_EN.pdf` *(v1.0 EN)* | `7f2a6c21443bf795d57c1a014c1fbb4b7527f59a8fb682ebf06f1dbf5e5487fc` | [`paper-en/`](paper-en/) (8 languages: `pt-BR`, `en`, `es`, `fr`, `it`, `de`, `zh-CN`, `ja`) | [`ots/prova-blockchain-arquivo-C7D6F33E.ots`](ots/prova-blockchain-arquivo-C7D6F33E.ots) |
| `ZND-19_Anterioridade_Merkle_Bitcoin_PT-BR.pdf` *(v1.0 PT-BR)* | `a2edbd6d3069a337b8532db958227aef38a85e8eb1a0db7c226af81dd6fc0727` | [`paper-pt-br/`](paper-pt-br/) (8 languages: `pt-BR`, `en`, `es`, `fr`, `it`, `de`, `zh-CN`, `ja`) | [`ots/prova-blockchain-arquivo-D818D806.ots`](ots/prova-blockchain-arquivo-D818D806.ots) |
| `ZND-19_merkle-btc-prior-art_v1.0.0.zip` *(v1.0.0 source archive)* | `ea00a9f691091ab0764bad77a8035b1e4e66673ce91be9d214fb041b85735e98` | [`source-v1.0.0/`](source-v1.0.0/) (`en`) | [`ots/prova-blockchain-arquivo-E0B17030.ots`](ots/prova-blockchain-arquivo-E0B17030.ots) |

## Independent Verification (Zero Third-Party Trust Required)

### 1. Verify Online
- **Bitcoin Explorer (TX):** https://mempool.space/tx/649e5a3540511b4a08b392751b2f48c07128f000c3e2c7defbe2efbcd43c861f
- **Bitcoin Explorer (Block):** https://mempool.space/block/0000000000000000000064c7885363f3b21fab4d062dfe08822c59845a798615
- **RegistrarObra Public Portal:**
  - Paper EN: https://registrarobra.com.br/verificar?hash=7f2a6c21443bf795d57c1a014c1fbb4b7527f59a8fb682ebf06f1dbf5e5487fc
  - Paper PT-BR: https://registrarobra.com.br/verificar?hash=a2edbd6d3069a337b8532db958227aef38a85e8eb1a0db7c226af81dd6fc0727
  - Source `v1.0.0`: https://registrarobra.com.br/verificar?hash=ea00a9f691091ab0764bad77a8035b1e4e66673ce91be9d214fb041b85735e98

### 2. Verify Independently via OpenTimestamps (`ots`)
```bash
# Requires opentimestamps-client (`pip install opentimestamps-client`)
ots verify proof/registrarobra/ots/prova-blockchain-arquivo-C7D6F33E.ots -f /tmp/v10_anchored.pdf  # extract v1.0 via: git show 2c96452:paper/ZND-19_Merkle_Bitcoin_Prior_Art_EN.pdf
ots verify proof/registrarobra/ots/prova-blockchain-arquivo-D818D806.ots -f /tmp/v10_anchored.pdf  # extract v1.0 via: git show 2c96452:paper/ZND-19_Anterioridade_Merkle_Bitcoin_PT-BR.pdf
```

> **Version Provenance Note (`v1.0` Anchor vs. `v1.2` PDFs):** The SHA-256 digests and OpenTimestamps (`.ots`) proofs in this directory anchor the **initial `v1.0` release** prior to subsequent `v1.1`/`v1.2` academic revisions. To verify the `.ots` proofs against the exact anchored `v1.0` bytes, extract the `v1.0` file via `git show 2c96452:paper/<file>.pdf > /tmp/v10.pdf` (when present in repository history) or use the original `v1.0` Zenodo archival zip rather than passing the revised `v1.2` PDF in `paper/`.
