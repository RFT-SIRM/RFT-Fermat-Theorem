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


## 7. File-level pins used in the S4–S6 declaration audit

All entries below are source blobs at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. Machine-readable copies are stored in data/source-pins.json.

| External source file | Blob SHA |
|---|---|
| Definitions/Def_FLTPrelim_ModularRep.lean | a5d3ac59296b51d65e1834af835084c94557aab2 |
| Definitions/Def_FreyPackage_IsConductorLevel.lean | 06604803cff4e4d099641459c1dfb40c0ae8f470 |
| Definitions/Def_WeierstrassCurve_ModularityProps.lean | cb72e8272e284c08a75bec74c2967e905773d9b5 |
| Definitions/Def_WeierstrassCurve_ModularityLiftingConductor.lean | 139d1df165627ace502077dc6ff9d1c7beffe35b |
| Definitions/Def_WeierstrassCurve_Mlc1RowStatement.lean | b4e590512c8d2f8d6008ce1be126288a80782edc |
| Definitions/Def_WeierstrassCurve_ThreeFiveSwitchConditioned.lean | 61766dbbd4a15f0a315d34d30fec73d74047c81c |
| Definitions/Def_WeierstrassCurve_PeuRamifiee.lean | f34f7580a3a22aa09cdc3a5ef869bb48ba7c44e4 |
| Definitions/Def_FLTPrelim_Ramification.lean | 718a9af252c4f10631ff70d4152977f046dccd0b |
| Definitions/Def_FreyPackage_AtPNewLowering.lean | 4c10282c311b74beef80a2a53691ed02fd0bb643 |
| Definitions/Def_CuspForm_Newforms.lean | 45cea497ee702b6a8c261beabdd9faab201264d7 |
| Theorems/Thm_WeierstrassCurve_modThreeOrFiveIrreducible.lean | 164e803da65c88f5205a26df194af3e2437783aa |
| Theorems/Thm_WeierstrassCurve_isResiduallyModular_three_and_noInertiaFixedTorsion_and_not_cube_dvd_of_isSemistableModel.lean | 744bd32a2ceb13ef38a9ee75c670a3d608105225 |
| Theorems/Thm_WeierstrassCurve_modularityLiftingAtConductor_threeFive_of_level_of_inertia_moves_torsion_of_eq_three_of_not_cube_dvd.lean | 4c4ffc60af6cb6d6d64ff091efac38e41b96e587 |
| Theorems/Thm_WeierstrassCurve_modularityLiftingAtConductor_threeFive_of_level_of_not_sq_dvd_of_not_cube_dvd.lean | 6906f56e25808e6652aa7d78fe78d5d10aaa71cc |
| Theorems/Thm_WeierstrassCurve_threeFiveSwitchCurve.lean | f8c33240bfdc94e742a44b1fb55fbd5ffc66711a |
| Theorems/Thm_WeierstrassCurve_isResiduallyModularOfLevel_of_switch.lean | ae4625e1e906011dfd7875c92039c2e337a4ab0c |
| Theorems/Thm_WeierstrassCurve_fifteenIsogenyClassification.lean | 34a6c0d3db44168d720f92d3f51ebdb79259de51 |
| Theorems/Thm_WeierstrassCurve_threeFiveAuxiliaryCurveExists.lean | 5886a56f9215c88564b5d3e4ce21fe09a05a625 |
| Theorems/Thm_WeierstrassCurve_apOfModel_congr_of_torsionGaloisCongruent.lean | 0b251a5f195b842021a981b48e6dec28ada80ee8 |
| Theorems/Thm_FreyPackage_modularRepOfConductorLevel.lean | 2902b2532b3d1e60b5bff50d8de4b928b425e987 |
| Theorems/Thm_FreyPackage_level_lowering_to_two_of_conductorLevel.lean | 6c374ba72de5002dcdf0f8aa697e946bb3d29f59 |
| Theorems/Thm_FreyPackage_level_lowering_odd_prime_of_conductorLevel.lean | 082b4706760d898157647a449a02b75b7d09a54f |
| Theorems/Thm_FreyPackage_level_lowering_at_p_of_conductorLevel.lean | 80e5c6a6efe77c725110a0eb6e303d53107fa241 |
| Theorems/Thm_FreyPackage_freyGaloisRep_isUnramifiedAt.lean | 33da1e8296dce284733bbbf9f8cce3fa4d027061 |
| Theorems/Thm_FreyCurve_isPeuRamifieeAt_odd_of_integralForm.lean | 4d299958be071bc62a9757a1bf57a8200558b8c5 |
| Theorems/Thm_FreyPackage_level_lowering_to_two.lean | c4612f847f4ed77c205d994a41d81ab189b97cb5 |
| Theorems/Thm_FreyPackage_atPNewLowering.lean | 077d19eada8d9a516ee71ad4dcdb2195d7c44755 |
| Theorems/Thm_CuspForm_newformBadPrimeCoeff.lean | 8eb4467e7a013ba2d83e50fd8989718872d39608 |
| Theorems/Thm_ModularForm_S2_Gamma0_one_eq_zero.lean | 10aa8a952ecf3510db2a779c5dc4891ad43e719b |
| P2M/Sol/S_WeierstrassCurve_modThreeOrFiveIrreducible.lean | efa75f1580e605fd4911423fdb5420a2375492ef |
| P2M/Sol/S_WeierstrassCurve_isResiduallyModularOfLevel_of_switch.lean | c7d279ccd5752146eb192a34b11c8bf8903af72b |
| P2M/Sol/S_WeierstrassCurve_threeFiveSwitchCurve.lean | d2c79ef1b12d8647a65bead10b813d84ce7c90d0 |
| P2M/Sol/S_WeierstrassCurve_modularityLiftingAtConductor_threeFive_of_level_of_inertia_moves_torsion_of_eq_three_of_not_cube_dvd.lean | 45452012c1e7c0f98639bedf39abf85eeb0c8b04 |
| P2M/Sol/S_WeierstrassCurve_modularityLiftingAtConductor_threeFive_of_level_of_not_sq_dvd_of_not_cube_dvd.lean | 4b4a2776329c5050b9dce78bf9ae8dfdd6a98a90 |
| P2M/Sol/S_WeierstrassCurve_isResiduallyModular_three_and_noInertiaFixedTorsion_and_not_cube_dvd_of_isSemistableModel.lean | 11b61893921a0c8c9bdbb3700c51efa394efa209 |
| P2M/Sol/S_FreyPackage_modularRepOfConductorLevel.lean | 4bb9b0ba45106d3195d208cc4706fb3f2a44a26f |
| P2M/Sol/S_FreyPackage_level_lowering_to_two_of_conductorLevel.lean | 4de6d343e14cd4f7c12cd5a6d221010b9bca150a |
| P2M/Sol/S_FreyPackage_level_lowering_odd_prime_of_conductorLevel.lean | 27e1e73b5bf4a5a069d7b02a13bcc59f41ef948d |
| P2M/Sol/S_FreyPackage_level_lowering_at_p_of_conductorLevel.lean | fa782521b86875598f9f707dbc43f85de34001f0 |
| P2M/Sol/S_FreyPackage_freyGaloisRep_isUnramifiedAt.lean | 4db5218f902ba98cfb2863276bc39e0160503090 |
| P2M/Sol/S_FreyCurve_isPeuRamifieeAt_odd_of_integralForm.lean | 95f9c4f1ee4e8faa98b93d7da07390007e3752e8 |
| P2M/Sol/S_FreyPackage_level_lowering_to_two.lean | 2122a495a2dae849dc3d6e53d5d7e54bd1aaadf8 |
| P2M/Sol/S_ModularForm_S2_Gamma0_one_eq_zero.lean | 8e37a6f918132864c87f8094571d64ec0650d584 |

Mathlib revision: db584cd6d46c92f209a44c0f1c829460d327499d.

| Mathlib source file | Blob SHA |
|---|---|
| Mathlib/NumberTheory/ModularForms/NormTrace.lean | 004dfc2499da3c0c17db2b51f14e8a04756aaba5 |
| Mathlib/NumberTheory/ModularForms/DimensionFormulas/LevelOne.lean | 4beb412013a4e238463dff38723d589f07d81bb4 |
| Mathlib/NumberTheory/ModularForms/LevelOne/DimensionFormula.lean | d64e0c83bf96cb7f2b9d49267b5bd4ba8115312b |

