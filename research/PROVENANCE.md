# Research-record provenance manifest

This manifest records the exact origins of mechanically copied proof and
audit snapshots. The polished paper and the newly authored standalone
ledgers are not mechanical copies.

## Published reflected-packet source

Repository:
`https://github.com/LeonardSEO/semilocal-reflected-packet-oscillation`

Inspected commit:
`4a9aaa888829acfa561c58f5890c3c265842160f`

Published source tag:
`v1.0.0` at
`aa7a6f84682722e69a41f99393879b49d10d5923`

Prior-work DOI:
`10.5281/zenodo.21512462`

| Standalone path | Original path | Git blob | Source SHA-256 |
|---|---|---|---|
| `source_records/REFLECTED_FROZEN_SPECIFICATION.md` | `research/FROZEN_SPECIFICATION.md` | `beee1f10f1d5c8e1610f9174bd23e787e0b5fdf1` | `847e4cf307cb00a3d857f47b34eb2a35d00311d86ecdb349cbdbe86fc73b3a4b` |
| `source_records/REFLECTED_MAIN_THEOREM.md` | `research/MAIN_THEOREM.md` | `a7158021802d66b26dc88f8a9fcdff6c1c5f521f` | `f4647e8246dfa0ffcff3f37bc07b325b0ed26c24090dfd058d02c7eee2ff9e9e` |
| `audits/ZERO_EXPANSION_AUDIT.md` | `research/audits/AUDIT_ROUND2E_FULL_LINE_LAPLACE_ZERO_EXPANSION.md` | `4cf8af7277a2acdf9884d81d212d9da945ea26e4` | `a051a631891502dacdfae6bd4df4f28c707eb6922c064faf8d95d1956ec45be0` |
| `audits/OSCILLATION_AUDIT.md` | `research/audits/AUDIT_LANDAU_I_DELTA.md` | `63bb6ec115dffb997a3914b062e031366ffb1700` | `30971d0e2b2c59bc13eef7293a59ebd98ff9c8f21f7db0f4c4428cbcf59bd35b` |
| `audits/CONTOUR_RECONSTRUCTION.md` | `research/audits/FINAL_RECONSTRUCTION_3_CONTOUR_OSCILLATION.md` | `60e8506bca24193250af705ea208ed2d947c255e` | `bc234c56669ced29b692d2667d3efca0218920884bcb79d050a6a65d7ccf5f88` |
| `audits/CIRCULARITY_AUDIT.md` | `research/audits/CIRCULARITY_AUDIT_3.md` | `4fb457f69e5c31ef97d3dabe1a327c23f3fe1c07` | `daed97ec7e577f5205d622124e60c0a40182c2800d8af7ed6dfbdd2b46516a20` |

## Local growth-theorem reconstruction

These records were not committed in the historical source repositories.
They are attributed to their exact local source paths and content hashes,
not to the unrelated Git commit containing the surrounding project checkout.

| Standalone path | Original local path | Source SHA-256 |
|---|---|---|
| `source_records/GROWTH_CRITERIA_PROOF.md` | `research/smoothed_stieltjes_20260723/agents/GROWTH_CRITERIA.md` | `26969ee8373ae63bb681ca41b5bdf2e470e90a1d6bb61ead454252ebd250d8ec` |
| `audits/GROWTH_ANALYTIC_AUDIT_1.md` | `research/final_stieltjes_implication_20260724/audits/ANALYTIC_AUDIT_1.md` | `0658293f37064a1f01c38784146c834803c9018dd14552cd608fad28a22f43fe` |
| `audits/GROWTH_ANALYTIC_AUDIT_3.md` | `research/final_stieltjes_implication_20260724/audits/ANALYTIC_AUDIT_3.md` | `38727a1c51fd5a0db08eeebea89449bc6e75125a7f9269601f5162009c131549` |

## Integrity rule

The copied snapshots above should remain byte-for-byte unchanged. Their
content hashes are also recorded in the repository-wide `SHA256SUMS`.
Corrections and standalone notation live in the paper, `PROOF_LEDGER.md`,
and `STANDALONE_EXTRACTION_AUDIT.md`.
