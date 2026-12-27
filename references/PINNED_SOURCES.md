# Pinned sources

Snapshot date: 27 December 2026.

## 1. Complete external Lean formalization

| Field | Pinned value |
|---|---|
| Repository | https://github.com/anthropics/fermats-last-theorem |
| Commit | 6e837e75355538c7f80bab5b956861e86c4eacc2 |
| Commit URL | https://github.com/anthropics/fermats-last-theorem/commit/6e837e75355538c7f80bab5b956861e86c4eacc2 |
| Commit date | 24 September 2026 |
| Lean | leanprover/lean4:v4.33.1 |
| Mathlib | db584cd6d46c92f209a44c0f1c829460d327499d |
| Main declaration | fermat_last_theorem |
| Local status | NOT REPLAYED |

## 2. External verification record

| Field | Value |
|---|---|
| Author | Andrew V. Sutherland |
| Institution | Massachusetts Institute of Technology |
| Page | https://math.mit.edu/~drew/flt/ |
| Last updated | 14 December 2026 |
| Checked source | anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2 |
| Reported result | All listed checks completed successfully |

## 3. Imperial College London FLT project

| Field | Value |
|---|---|
| Repository | https://github.com/ImperialCollegeLondon/FLT |
| Snapshot commit | 86225c8a025d5407116db2fa120845c56600b885 |
| Commit date | 21 December 2026 |
| Role | Upstream formalization project and source of credited material used by the external formalization |
| Local status | READ-ONLY REFERENCE |

This pin records the revision inspected for context. It does not imply that every current file in the upstream repository was audited.

## 4. Regular-prime auxiliary formalization

| Field | Value |
|---|---|
| Repository | https://github.com/leanprover-community/flt-regular |
| Branch at snapshot | master |
| Pinned commit | `9f051cbeef5201c29c04e33b6061585c5521d2aa` |
| Commit date | 21 December 2026 |
| Role in upstream FLT formalization | Kummer's theorem for regular prime exponents; upstream proof-path identifies p = 7, 11, 13 |
| Local status | READ-ONLY REFERENCE; no source copied |

The external FLT formalization's NOTICE and formalization metadata identify this project as an upstream source. This repository records the dependency for provenance and mathematical audit only.

## 5. Local Lean/Mathlib environment

| Field | Value |
|---|---|
| Lean | leanprover/lean4:v4.37.1 |
| Mathlib repository | https://github.com/leanprover-community/mathlib4 |
| Mathlib commit | 58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf |
| Tag | v4.37.1 |
| FLT statement source | Mathlib/NumberTheory/FLT/Basic.lean |
| Purpose | Local target and formulation bridge only |

The local toolchain is intentionally separate from the external proof's Lean 4.33.1 environment.

## Source handling

The external formalization and the Imperial College project are treated as read-only references. Their source trees are not copied into this repository. Every future source change requires a new immutable pin and a corresponding update to the claim ledger.
