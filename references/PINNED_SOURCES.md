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


## 6. File-level pins used in the S1–S3 source audit

The external FLT source remains pinned to 6e837e75355538c7f80bab5b956861e86c4eacc2. Exact opened file blob hashes are stored in data/source-pins.json. The pinned Mathlib dependency is db584cd6d46c92f209a44c0f1c829460d327499d.

| External source file | Blob SHA |
|---|---|
| PROOF-PATH.md | 5a5d69b8f946ddc7587e300632cf924d6bf3373c |
| FinalCheck.lean | 3ffbd60b8f9736f5569e4dd4774701a114d18266 |
| Theorems/Thm_fermat_last_theorem.lean | 607108da0ddca3236e7704b6b152ae895a51df32 |
| P2M/Sol/S_FLT_fermatLastTheorem.lean | 9bf962373a85e232a90a003ba60ed8a9a1bdf7b5 |
| Theorems/Thm_FreyPackage_fermatLastTheoremFor_of_five_le.lean | 359a03a8a93f5d09f2815233fcfb64569bbcff9d |
| P2M/Sol/S_FreyPackage_fermatLastTheoremFor_of_five_le.lean | 74e13c0e326dbce3fe9f6678486d0d9fae696d47 |
| Definitions/Def_FLTPrelim_FreyPackage.lean | db1cdbbec434a118a917b33580fc8c81c4fff221 |
| P2M/Sol/S_FreyPackage_of_counterexample.lean | 2edb80666d3cfc3015c61690df854f0697b34a1c |
| P2M/Sol/S_FreyPackage_freyCurve_discriminant.lean | 77a6cd0f13230d1880ac12a8d3e8995cf84ac34e |
| P2M/Sol/S_FreyPackage_freyCurveInt_discr_ne_zero.lean | f48c2cf7391fca1b892cfe911b9f56c42340857d |
| Definitions/Def_FLTPrelim_Modularity.lean | 9f2ad60d351dbc01aba577f418e2642524c7b997 |
| P2M/Sol/S_FreyPackage_frey_isSemistableModel.lean | 347a799673d383dac97d59e77c8071eac9e72723 |
| P2M/Sol/S_FreyPackage_frey_isModular.lean | 8a17cf24346037e3901d7bc0ec75f0694e8fe944 |
| Definitions/Def_FLTPrelim_GaloisRep.lean | 998083d1f0de2d0271a04e7e099cb0e3092d0b3e |
| Definitions/Def_FLTPrelim_CofixedLine.lean | fb7f0fd0c9d06132e09cbda96cb78f9b01142cba |
| P2M/Sol/S_FreyPackage_frey_reducible_hasCofixedLine.lean | 18a39aa93bf3be48e2ddbebcc1bebd440cd40447 |
| P2M/Sol/S_FreyPackage_frey_no_cofixed_of_a_mod_eight.lean | ae957068bc982922786cc449eead6514b2de00e2 |
| P2M/Sol/S_FreyPackage_frey_no_cofixed_large.lean | 16f282e721fd66e1593db1149266834bfd99af1a |
| P2M/Sol/S_FreyPackage_frey_no_cofixed_small.lean | c06d14fe8fa7effc233e0343fbbd6810b672fd68 |
| P2M/Sol/S_FreyPackage_frey_no_cofixed_eleven.lean | 7c2499ced2925be2a6f7f16374a890a067a04d98 |
| P2M/Sol/S_flt_regular.lean | f47730f496b45af69f5bfec5e065a1ee1816316b |

The specific Mathlib source files inspected are:

| Mathlib file | Blob SHA | Purpose |
|---|---|---|
| Mathlib/NumberTheory/FLT/Basic.lean | c21f4b48f7231a5782d0ea07442d963b0c6cc7f5 | FLT target definitions and integer equivalence |
| Mathlib/NumberTheory/FLT/Four.lean | ec953d51e0cb79c6575ed0eeaeb76675e680ce14 | Exponent-four result and odd-prime reduction |
| Mathlib/NumberTheory/FLT/Three.lean | 272b0dff8b0449a629b19886770d2e87af1f4c56 | Exponent-three result |

These external pins are not dependencies of the local Lean 4.37.1 statement bridge.
