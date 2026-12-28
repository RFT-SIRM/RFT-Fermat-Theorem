# Pinned sources

Snapshot date: 28 December 2026.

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
| Theorems/Thm_WeierstrassCurve_threeFiveAuxiliaryCurveExists.lean | 5886a56f9215c88564b5d3e4ce21fe09a05a625d |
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

## 8. File-level pins for the S5 component-group and Neron-glue audit

These 22 external FLT file blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They close the direct custom import edges beneath the component-group/Kirchhoff determinant chain and the Neron chart/glue construction. The shared P2M/Util.lean file is included because the theorem wrappers invoke its elaborator/tactic infrastructure.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Definitions/Def_ModularCurve_ComponentGroupOrder.lean | 1a7d183e59af8b6b0b00d89efd72c1a9de679f0c | Component-group order via the Gram map |
| Definitions/Def_ModularCurve_ComponentGroupKirchhoff.lean | 0c3dff53458b1991277a41f64dfdf4b253525279 | Difference basis and Kirchhoff count |
| Definitions/Def_ModularCurve_ComponentGroup.lean | 4a933a9c2b6c54766462a15749db3293d0473ffa | Character lattice, weighted pairing, Gram map and quotient |
| Definitions/Def_AlgebraicGeometry_RelativeGroupLaw.lean | acadc284590404a1a7e2af0425d66136928072de | Relative group-law operations |
| Definitions/Def_AlgebraicGeometry_NeronModelEndomorphismExtension.lean | f404e70f0075bb85fe16c1c379663dfd8175cfbf | Neron endomorphism extension |
| Definitions/Def_AlgebraicGeometry_MazurRapoportAppendixGenericFibreOpenImmersionDVR.lean | 3c1f10329cbf026dfbd1a53b841ac1b758be8107 | Generic-fibre open immersion over a DVR |
| Theorems/Thm_ModularCurve_natCard_componentGroup_eq_kirchhoffCount.lean | eff48cd74be9ff1c44cf8d9614779be89e05210d | Kirchhoff count theorem wrapper |
| Theorems/Thm_ModularCurve_natCard_componentGroup_eq_natAbs_det_diffChar.lean | a59f14c4cf42f6f5b9bbac4c4e1c677f104147de | Difference-basis Gram determinant wrapper |
| P2M/Sol/S_ModularCurve_natCard_componentGroup_eq_natAbs_det_diffChar.lean | 304db3b35b9f435cfbcf13d120f31e9ae2d4448c | Difference-basis Gram determinant proof |
| Theorems/Thm_ModularCurve_gramMatrixOf_diffChar_marked_apply.lean | c03bbd61bc77af36a67fc2ebd025c7877616399c | Marked Gram matrix wrapper |
| P2M/Sol/S_ModularCurve_gramMatrixOf_diffChar_marked_apply.lean | 6cc6c402386f120cf5d3911c53a03bbe99042c2c | Marked Gram matrix proof |
| Theorems/Thm_Matrix_det_diagonal_add_const_int.lean | 2cfa7b61b7b905023a6a58cb6eb07a4f228a14aa | Diagonal-plus-constant determinant wrapper |
| P2M/Sol/S_Matrix_det_diagonal_add_const_int.lean | b3f203a1f4aa644107d02aa0a798e6820a8a149b | Diagonal-plus-constant determinant proof |
| Theorems/Thm_ModularCurve_componentGroup_subsingleton.lean | b3423cd89f76583a812082baba0206857ed49106 | Component-group edge-case wrapper |
| Theorems/Thm_AlgebraicGeometry_existsUnique_exists_comp_eq_of_isLocalHom_of_forall_ne.lean | e6ea5838d254a84934521d2324133472e316818a | Unique local chart-lift wrapper |
| P2M/Sol/S_AlgebraicGeometry_existsUnique_exists_comp_eq_of_isLocalHom_of_forall_ne.lean | 402ef76e8a9e8730c8be0663033e731edd4918d3 | Unique local chart-lift proof |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_neronGlue.lean | 2fa721bbfb8413f8b57b11b041e5a8b4d2553435 | Neron glue theorem wrapper |
| Theorems/Thm_ModularCurve_gramMap_injective.lean | d3320ac7c0c4c0cec64a62ed05cd3186da33f883 | Gram-map injectivity wrapper |
| P2M/Sol/S_ModularCurve_gramMap_injective.lean | fdb01a9aa18bb5bc466e5e7b058183296b217803 | Gram-map injectivity proof |
| Theorems/Thm_ModularCurve_natCard_componentGroup_eq_natAbs_det.lean | 6b83abed44181532a7281dd67128d6a8ae1fad67 | Gram determinant cardinality wrapper |
| P2M/Sol/S_ModularCurve_natCard_componentGroup_eq_natAbs_det.lean | e5ee8135eb87dc4ec950f49be3b260024af40a02 | Gram determinant quotient-cardinality proof |
| P2M/Util.lean | 0a73367f78bc165bb5d35e42ca14f5055252e7f6 | Lean proof infrastructure and p2m_exact_reverting tactic |

## 9. Direct Mathlib file pins for the S5 component-group and chart-gluing imports

The external FLT lake-manifest.json blob at 2b5a9ec02a1d760170e6034ebcd43e72fa9a42c3 pins Mathlib to db584cd6d46c92f209a44c0f1c829460d327499d. The 15 direct Mathlib imports below were fetched at that exact commit and are recorded under the separate mathlib-external-flt entry in data/source-pins.json. These are direct source pins, not a recursive audit of every Mathlib import.

| Mathlib source file | Blob SHA | S5 use |
|---|---|---|
| Mathlib/LinearAlgebra/FreeModule/PID.lean | b58768eebeccddadb59f37eceb1a0517427c3fb6 | PID/free-module infrastructure |
| Mathlib/LinearAlgebra/Dual/Lemmas.lean | 580046e9239464ff8a973831bd195cc4e93fc4ba | Dual-module and dual-basis lemmas |
| Mathlib/LinearAlgebra/Matrix/ToLin.lean | 154f6b98d74ac26e67c7251b6bd296cdde4be008 | Matrix-to-linear-map correspondence |
| Mathlib/LinearAlgebra/Matrix/Basis.lean | b1078913d0f0b9275d1989aa8f6379bf6e57f024 | Matrix representations in bases |
| Mathlib/LinearAlgebra/Determinant.lean | 8c3b6d97e0749b1afda61a859df04a046509a6e3 | Determinant and basis-change infrastructure |
| Mathlib/LinearAlgebra/FreeModule/IdealQuotient.lean | a5d4ac263d6c99d090a60cfa91b61a256219a7c7 | Free-module quotient structure |
| Mathlib/LinearAlgebra/Dual/Defs.lean | 8ce80686fc9861400ad0325508d71ab59f8fa579 | Dual-module definitions |
| Mathlib/Data/ZMod/QuotientRing.lean | 8ae25270c721aa914b928011868e72080a66d219 | Quotient-ring algebra |
| Mathlib/Algebra/Exact.lean | 9568c492665ea848b134d73a38ddbb6ae4f11ac2 | Exactness infrastructure |
| Mathlib/Algebra/BigOperators/Group/Finset/Basic.lean | b7faa997208659115d93cbefa5faca923d861a09 | Finite group sums and products |
| Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean | 9f47c32c8ab7db3de8e5a201746f3b26357590f5 | Matrix determinant operations |
| Mathlib/Algebra/BigOperators/Ring/Finset.lean | cdd6f7f559520a37ac4bb25734ca70c2a8bddf8c | Finite ring sums and products |
| Mathlib/LinearAlgebra/FreeModule/Finite/CardQuotient.lean | d553504c27f68758b93fe42d0fe03276a842bea7 | Finite free-module quotient cardinality |
| Mathlib/AlgebraicGeometry/Gluing.lean | 2be5518b2eb191f98708e4ff3c33575f6492eda0 | Scheme gluing along open subschemes |
| Mathlib/AlgebraicGeometry/Pullbacks.lean | 2f852a88ce9af7d54bffdb6cf71e8444a976df0d | Pullbacks for glued open charts |

## 10. File-level pins for the S5 finite-part Hopf construction

These 58 FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. The list follows the direct custom imports of the scheme-kernel, affine Hopf algebra, Henselian finite decomposition, quotient-Hopf, Hopf-Galois and characteristic-zero etale/base-change proof modules.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Definitions/Def_GoodReductionJacobian_RelativeGroupLawKernel.lean | 61940b362e2fcf63e8938e159ffdc90e614a43f6 | S5 definition: kernel group scheme of multiplication by n for a relative group law |
| Definitions/Def_HopfAlgebra_HopfKer.lean | 59074fa6829492e2536459143c32751cebff4bfc | S5 definition: Hopf kernel, coaction and canonical map |
| Definitions/Def_GaloisRep_Flat.lean | a72d8d467c48eedb603d4147e8cd8142817ee8cd | S5 definition: flat Galois representation and local flatness conditions |
| Definitions/Def_GaloisRep_Residual.lean | 9cdbdf68671901e15cedaf03663683d056992b91 | S5 definition: residual Galois representation |
| Definitions/Def_GaloisRep_Adic.lean | 04a2edd4d23c749b02162be1265770ade332b39f | S5 definition: adic Galois representation and its finite-level data |
| Definitions/Def_GaloisRep_ResidualEquiv.lean | 2d2423093199ebdc84f73674b396d00984f89b4c | S5 definition: equivalences of residual Galois representations |
| Definitions/Def_GaloisRep_LocalConditions.lean | 89822c99384691d1da7e459a65796dfa24d61afa | S5 definition: local conditions for adic and residual representations |
| Definitions/Def_AlgebraicGeometry_RelativeGroupLawGrpObj.lean | e72388d718dbf6a81857c90b6d273cad6ee4a081 | S5 definition: group-object structure underlying the relative group law |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_schemeKer_forall_mem_torsionSubset_iff.lean | 7f36f70f64ac1197c0c3c19950288b1a38ab97b7 | S5 theorem wrapper: kernel scheme represents the relative n-torsion subset |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_schemeKer_forall_mem_torsionSubset_iff.lean | bdef7aa243b6656593545d3a35f07a0606dfca12 | S5 proof: construct the kernel scheme as a pullback and prove its functor-of-points equivalence with torsionSubset |
| Theorems/Thm_AlgebraicGeometry_exists_isFinite_isOpenImmersion_isClosed_cover_isEmpty_pullback_of_locallyQuasiFinite_of_henselianLocalRing.lean | ca94a7cfc83d6498943864472400d3e0659aec50 | S5 theorem wrapper: finite open piece and complementary open piece over a Henselian local base |
| P2M/Sol/S_AlgebraicGeometry_exists_isFinite_isOpenImmersion_isClosed_cover_isEmpty_pullback_of_locallyQuasiFinite_of_henselianLocalRing.lean | 08cc9e629500db382c9b6fb1377d92e605a6f47b | S5 proof: pull back a disjoint finite open cover and obtain the finite part |
| Theorems/Thm_AlgebraicGeometry_existsUnique_comp_eq_of_universallyClosed_of_closedPoint_notMem_range.lean | e0da35536c013bd374c4c2cfdf34a29838d7476a | S5 theorem wrapper: unique lifting along a universally closed map away from the closed point |
| P2M/Sol/S_AlgebraicGeometry_existsUnique_comp_eq_of_universallyClosed_of_closedPoint_notMem_range.lean | 15a31be1b819f55759d22651437308445cdf0a5f | S5 proof: use universal closedness and the closed-point exclusion for the unique lift |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_hopfAlgebra_algEquiv_globalSections_of_isAffineHom.lean | a6906ba46e6be593fae61af5ee9ac05760d16ab1 | S5 theorem wrapper: identify the affine scheme kernel with a Hopf algebra of global sections |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_hopfAlgebra_algEquiv_globalSections_of_isAffineHom.lean | faf0e82c8eddbfb178324a0659deb7c4e0c03474 | S5 proof: transfer group-object structure through the affine global-sections equivalence |
| Theorems/Thm_HopfAlgebra_exists_hopfAlgebra_bialgHom_surjective_ker_eq_of_hopfIdeal_of_commRing.lean | 1cbfa1a6b30dcdbd9a0bc552f64ac4bf625f2136 | S5 theorem wrapper: quotient a Hopf algebra by a Hopf ideal |
| P2M/Sol/S_HopfAlgebra_exists_hopfAlgebra_bialgHom_surjective_ker_eq_of_hopfIdeal_of_commRing.lean | 07cf174c4dffc1e096b66a368999805c8d9abaa8 | S5 proof: descend comultiplication, counit and antipode through the ideal quotient and verify Hopf laws |
| Theorems/Thm_HopfAlgebra_isHopfGalois_of_surjective.lean | c4ea7ad5a367dbadf4d3eb83078f1c43aa712cc1 | S5 theorem wrapper: Hopf-Galois property of a surjective Hopf map |
| P2M/Sol/S_HopfAlgebra_isHopfGalois_of_surjective.lean | 07b55a68db82a164ba8ce9c2927b516326faca7f | S5 proof: derive Hopf-Galois from the Hopf kernel, a left integral and canonical-map surjectivity |
| Theorems/Thm_IsLocalRing_tensorProduct_of_moduleFinite_of_isAlgClosed_residueField.lean | 96c0c8aef5fe9d09bb004ef95414726a90f83c2a | S5 theorem wrapper: tensor products of finite local algebras over an algebraically closed residue field remain local |
| P2M/Sol/S_IsLocalRing_tensorProduct_of_moduleFinite_of_isAlgClosed_residueField.lean | 65312fd89e78b7dc95d7acb85fe643cba06464e0 | S5 proof: localness of the finite tensor product using the residue-field hypothesis |
| Theorems/Thm_HopfAlgebra_exists_algEquiv_baseChange_padic_comul_of_withConv_equiv.lean | 178c6f3c2cbcb2c344f18d406e3c5a5b0c2b9055 | S5 theorem wrapper: transfer compatible Hopf comultiplication across the p-adic base-change equivalence |
| P2M/Sol/S_HopfAlgebra_exists_algEquiv_baseChange_padic_comul_of_withConv_equiv.lean | c887ad1824d1e293eabd299266b670217f612f7a | S5 proof: transport convolution maps, etale algebra structure and comultiplication through the p-adic extension |
| Theorems/Thm_AlgebraicGeometry_exists_isFinite_isOpenImmersion_disjoint_cover_of_locallyQuasiFinite_of_henselianLocalRing.lean | 8659495f7a3450706d710fce22e2f73288512ac7 | S5 theorem wrapper: finite disjoint open-cover decomposition over a Henselian local base |
| P2M/Sol/S_AlgebraicGeometry_exists_isFinite_isOpenImmersion_disjoint_cover_of_locallyQuasiFinite_of_henselianLocalRing.lean | 83d4ecda7fad3a5a6dc76f15ff83de8e34807b83 | S5 proof: localize affine pieces using a lifted idempotent, then glue a finite disjoint open cover |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_grpObj_eq.lean | d14d54f55798ccca5eebd36b92eb4f457505d777 | S5 theorem wrapper: recover a group object from the relative group-law structure |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_grpObj_eq.lean | 334c0ea1c7a80725436243947622b042554e54be | S5 proof: transfer multiplication and unit along the relative-group-law equivalence |
| Theorems/Thm_HopfAlgebra_exists_leftIntegral_sum_apply_mul_eq_counit.lean | 6aa3bbe6511b56523f1e4f80118fa538fedc30fe | S5 theorem wrapper: existence and identity for a left integral |
| P2M/Sol/S_HopfAlgebra_exists_leftIntegral_sum_apply_mul_eq_counit.lean | 7fbef461f1c5821274291f37737028dd229c301e | S5 proof: construct a left integral and establish its counit multiplication identity |
| Theorems/Thm_HopfAlgebra_canMap_surjective_of_surjective.lean | 655b6bb798402f12794d56b13e1d30763b38aa79 | S5 theorem wrapper: surjectivity of the canonical Hopf map |
| P2M/Sol/S_HopfAlgebra_canMap_surjective_of_surjective.lean | 8a2a6cf1108f7fb776083e69ccf54ee480f3f11f | S5 proof: lift canonical-map tensors through a surjective Hopf morphism |
| Theorems/Thm_AlgHom_liftEquiv_symm_withConv_mul.lean | 3580a1cac2cdcc048cf8ca64305ca7b65f63fc31 | S5 theorem wrapper: convolution multiplication preserved by the inverse base-change equivalence |
| P2M/Sol/S_AlgHom_liftEquiv_symm_withConv_mul.lean | 86c195e5676fbc07999bbad951434aa0273a9e4d | S5 proof: verify convolution multiplication under liftEquiv symmetry |
| Theorems/Thm_HopfAlgebra_algebra_etale_of_module_finite_of_charZero.lean | c9501f6542c2a308a842edaab66af7d9b2555d5a | S5 theorem wrapper: finite Hopf algebra over a characteristic-zero field is etale |
| P2M/Sol/S_HopfAlgebra_algebra_etale_of_module_finite_of_charZero.lean | 6560d2fb8877b408d3632426aaf04d3638b0d4f2 | S5 proof: deduce etaleness from reducedness of a finite-type Hopf algebra |
| Theorems/Thm_HopfAlgebra_exists_algEquiv_comul_of_etale_of_withConv_equiv_algClosure.lean | e395da01ae4e057e151f4a1b76185295829413d8 | S5 theorem wrapper: reconstruct Hopf comultiplication compatibility from etale algebra equivalences |
| P2M/Sol/S_HopfAlgebra_exists_algEquiv_comul_of_etale_of_withConv_equiv_algClosure.lean | f9b0e26009b47da7b5a73b478c4c45a1cc1af5d5 | S5 proof: use equivariant algebra maps over an algebraic closure to identify the comultiplication |
| Theorems/Thm_HopfAlgebra_isReduced_of_finiteType_of_charZero.lean | 10c28449dc406c294f97f6f11057a1260e4e08bc | S5 theorem wrapper: reducedness of finite-type Hopf algebras in characteristic zero |
| P2M/Sol/S_HopfAlgebra_isReduced_of_finiteType_of_charZero.lean | a76dd172b89f97e343ff7222999130a2d064f350 | S5 proof: reduce to an algebraically closed field and localize at the counit kernel |
| Theorems/Thm_Algebra_Etale_existsUnique_algHom_forall_comp_eq_of_equivariant.lean | 518937753c0fa7de1647cb99e3670db504e1925a | S5 theorem wrapper: uniqueness of equivariant algebra maps for finite etale algebras |
| P2M/Sol/S_Algebra_Etale_existsUnique_algHom_forall_comp_eq_of_equivariant.lean | 26f9026ad26464f976272f40dc674401c2c02da8 | S5 proof: identify equivariant maps by their geometric points |
| Theorems/Thm_Algebra_Etale_algHom_ext_of_forall_comp_eq.lean | 33bf764d325cec00a4ef05adc869cd4808eaec75 | S5 theorem wrapper: extensionality of maps from an etale algebra |
| P2M/Sol/S_Algebra_Etale_algHom_ext_of_forall_comp_eq.lean | 690a7568735bbd799820f26687231a3257d22ddd | S5 proof: use all algebraic-closure-valued points to prove equality |
| Theorems/Thm_Algebra_Etale_eq_of_forall_algHom_apply_eq.lean | 9727ce111d35323349dd3c4a177bed78647f2e5b | S5 theorem wrapper: equality of etale algebra elements from all algebraic point evaluations |
| P2M/Sol/S_Algebra_Etale_eq_of_forall_algHom_apply_eq.lean | e92f5eb6eb6dab8de6dd39d711bcfe72183410ac | S5 proof: detect an etale algebra element by its values on algebra maps |
| Theorems/Thm_HopfAlgebra_isReduced_of_finiteType_of_isAlgClosed_of_charZero.lean | d7f4362ffb6017c820b2f013412083ffd62104b8 | S5 theorem wrapper: reducedness of finite-type Hopf algebras over algebraically closed characteristic-zero fields |
| P2M/Sol/S_HopfAlgebra_isReduced_of_finiteType_of_isAlgClosed_of_charZero.lean | cfac259d47132ef7c02896486ee3edf9df22ad5c | S5 proof: reduce the Hopf algebra to domain localizations at prime ideals |
| Theorems/Thm_HopfAlgebra_isDomain_localization_atPrime_ker_counitAlgHom_of_finiteType_of_charZero.lean | f8524e3f018e3ec7e3156a40e38107c8adb9bb17 | S5 theorem wrapper: domain property after localization at the counit kernel |
| P2M/Sol/S_HopfAlgebra_isDomain_localization_atPrime_ker_counitAlgHom_of_finiteType_of_charZero.lean | 7caf71c2b431f8cffe20be9149493cdfbc8f3ff9 | S5 proof: establish the counit-kernel localization criterion from nilpotence and basis lifting |
| Theorems/Thm_HopfAlgebra_isDomain_localization_atPrime_ker_algHom_of_finiteType_of_charZero.lean | 06506c5319d6c8dced539c8055bfcb4b635b1ec2 | S5 theorem wrapper: domain property at primes above a finite-type Hopf-algebra kernel |
| P2M/Sol/S_HopfAlgebra_isDomain_localization_atPrime_ker_algHom_of_finiteType_of_charZero.lean | 7b26e3b8b785fa25cc640f65b7a80692ba56f0d4 | S5 proof: transport the counit-kernel localization result through the kernel equivalence |
| Theorems/Thm_HopfAlgebra_exists_algEquiv_comap_ker_counitAlgHom_eq_ker_algHom.lean | 4b0c6242256e47a802a0f9c92176af3065ca9e1f | S5 theorem wrapper: identify the Hopf-map kernel with the counit-kernel after algebra equivalence |
| P2M/Sol/S_HopfAlgebra_exists_algEquiv_comap_ker_counitAlgHom_eq_ker_algHom.lean | 5298bb413eeff3d1e04faa7c226f4b3ff023737a | S5 proof: construct the algebra equivalence matching the two kernels |
| Theorems/Thm_HopfAlgebra_mul_not_mem_ker_counitAlgHom_pow_succ_of_lift_basis_charZero.lean | 30ee9c298592cf73bf68a3f0a4451def67a9ba54 | S5 theorem wrapper: nonvanishing of lifted basis powers modulo the counit kernel |
| P2M/Sol/S_HopfAlgebra_mul_not_mem_ker_counitAlgHom_pow_succ_of_lift_basis_charZero.lean | 59c0a6057d8c0c9b70462cb24941596dc34f3fd5 | S5 proof: show a lifted basis element cannot enter the counit-kernel power |
| Theorems/Thm_HopfAlgebra_exists_fin_lift_basis_ker_counitAlgHom_sq_of_finiteType.lean | 726d3e83df53c0e83c64cd4e61e1cbb2252e0af3 | S5 theorem wrapper: lift a finite basis modulo the square of the counit kernel |
| P2M/Sol/S_HopfAlgebra_exists_fin_lift_basis_ker_counitAlgHom_sq_of_finiteType.lean | 3875abf5b1d7f9dbc4a386f58512f3cf2359560f | S5 proof: obtain finite basis lifts from finite type modulo the squared counit kernel |

## 11. File-level pins for the S5 Hopf-order and prime-power uniqueness audit

These 38 FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They record the Hopf-order data, closure of its structure maps, convolution-power base change, and the characteristic-zero etale/evaluation proof path for prime-power uniqueness. The remaining FVect and faithfully-flat imports are explicitly open in the S5 map.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Definitions/Def_HopfAlgebra_HopfOrderData.lean | c457829e1d5571bc6ff1b20f9bbcb7445a9fcda7 | Hopf-order comparison data over a fraction field |
| Theorems/Thm_HopfOrder_isHopfOrder_range_includeRight_comp_of_surjective_baseChange.lean | 29655e6cbe31632df93c47db8a67b093670df148 | Hopf-order theorem wrapper from a finite-range base-change comparison |
| P2M/Sol/S_HopfOrder_isHopfOrder_range_includeRight_comp_of_surjective_baseChange.lean | 53aa681296b6f7f210d018587de0492b5c66cd16 | Proof that the integral subalgebra has Hopf-order closure |
| Theorems/Thm_HopfOrder_finite_sup_and_span_sup_eq_top.lean | 1c9943e17bf963739bfff8b64af80b7b7e31a1e4 | Finite Hopf-order span theorem wrapper |
| P2M/Sol/S_HopfOrder_finite_sup_and_span_sup_eq_top.lean | bc5710c816d7efdf32b453071ec93a6fad8430fb | Finite generation and fraction-field spanning proof |
| Theorems/Thm_HopfOrder_counit_mem_range_sup.lean | 54481c889f6cccc72b917ec7f1ffb76e35a897dc | Counit closure theorem wrapper |
| P2M/Sol/S_HopfOrder_counit_mem_range_sup.lean | a5f4afcc3ecb5f42dda491858d71be0c55ee3089 | Counit closure proof |
| Theorems/Thm_HopfOrder_antipode_mem_sup.lean | afe4ac720a5c30735bd6ac06c53854c87faee522 | Antipode closure theorem wrapper |
| P2M/Sol/S_HopfOrder_antipode_mem_sup.lean | a4c979f543563ec9bd2e3ac7c79f208f67ab1f61 | Antipode closure proof |
| Theorems/Thm_HopfOrder_comul_mem_range_sup.lean | 74c4148f9d7d62c35dce7b213a3a6292001a8119 | Comultiplication closure theorem wrapper |
| P2M/Sol/S_HopfOrder_comul_mem_range_sup.lean | ec46734ffabcc23d7a99a544a35f882c6ffc2517 | Comultiplication closure proof |
| Theorems/Thm_HopfAlgebra_toConv_id_pow_eq_one_baseChange.lean | 6acaf3afdeaff898d5175f733caba553283812aa | Convolution identity base-change theorem wrapper |
| P2M/Sol/S_HopfAlgebra_toConv_id_pow_eq_one_baseChange.lean | 1267ed6669386035230392a4fba5fe134903e62b | Convolution power comparison proof |
| Theorems/Thm_HopfAlgebra_forall_withConv_pow_eq_one_iff_toConv_id_pow_eq_one.lean | bc7ec5085b37ccc7960a613906ec75365a2138f7 | Convolution exponent characterization theorem wrapper |
| P2M/Sol/S_HopfAlgebra_forall_withConv_pow_eq_one_iff_toConv_id_pow_eq_one.lean | 23df91ab5c97bf8d1ef89b13679876c24e66dd4a | All convolution maps reduce to the identity-map power proof |
| Theorems/Thm_HopfAlgebra_eq_of_baseChange_eq.lean | 187a93ebb35da90fbfcb106c5dbd38fc6cf07d57 | Hopf-map equality descent theorem wrapper |
| P2M/Sol/S_HopfAlgebra_eq_of_baseChange_eq.lean | 5584016e8a4b5200c5f408e559e7f9dc44b44395 | Equality descent through injective base change proof |
| Theorems/Thm_HopfAlgebra_surjective_of_injective_of_surjective_baseChange_of_pow_eq_one.lean | 6e496a5f51e3d097f3bd86f58c6089da65d6cc44 | Surjectivity descent with finite convolution exponent theorem wrapper |
| P2M/Sol/S_HopfAlgebra_surjective_of_injective_of_surjective_baseChange_of_pow_eq_one.lean | cb51ddb8930fca933a9643efee0119843019c708 | Surjectivity descent proof |
| Theorems/Thm_HopfOrder_finite_and_comul_mem_and_antipode_mem_and_counit_mem_range_comp_includeRight.lean | 2f8572e02a50b201838802d3b3b215a62bc463db | Finite Hopf-order assembly theorem wrapper |
| P2M/Sol/S_HopfOrder_finite_and_comul_mem_and_antipode_mem_and_counit_mem_range_comp_includeRight.lean | 40de5b8aff112e54943bcc9fc92daae395813435 | Finite Hopf order and all structure-map closure proof |
| Theorems/Thm_HopfAlgebra_existsUnique_bialgHom_forall_apply_comp_eq_of_charZero.lean | 8e48fe5860b336e24bcb807ce601abe164d4d7df | Characteristic-zero bialgebra-map uniqueness theorem wrapper |
| P2M/Sol/S_HopfAlgebra_existsUnique_bialgHom_forall_apply_comp_eq_of_charZero.lean | 1462e3940eb948b20ac3784e7f6009403c38d018 | Etale and equivariant-point uniqueness proof |
| Theorems/Thm_HopfAlgebra_convPow_finrank_eq_one_of_isCocomm.lean | f730dae1f53fc7a619a44cd2f8393d166ae467a5 | Cocommutative convolution-power/rank criterion theorem wrapper |
| P2M/Sol/S_HopfAlgebra_convPow_finrank_eq_one_of_isCocomm.lean | 983f01ff5ef7198b585ae79dd9c8ab832cc8b6a7 | Cocommutative convolution-power/rank criterion proof |
| Theorems/Thm_HopfAlgebra_existsUnique_bialgHom_baseChange_eq_of_pow_eq_one.lean | a74e99325d3530f1949afb414675248fe417a315 | Base-change uniqueness theorem wrapper for bialgebra maps |
| P2M/Sol/S_HopfAlgebra_existsUnique_bialgHom_baseChange_eq_of_pow_eq_one.lean | 18feaec9a9122ed66a4b3caa763263da2cb138bc | Hopf-order and convolution-power base-change uniqueness proof |
| Theorems/Thm_BialgHom_exists_coe_eq_of_forall_withConv_comp.lean | 4932b99ef5252b573dafc8f18a58c930fb48d141 | Underlying algebra-map reconstruction theorem wrapper |
| P2M/Sol/S_BialgHom_exists_coe_eq_of_forall_withConv_comp.lean | 05c6868ed0ba04d57d975119cab9926baf2db735 | Underlying algebra-map reconstruction proof |
| Theorems/Thm_Algebra_Etale_of_isReduced_of_perfectField.lean | a888fdb02b36b3adffb5adeceb00666e3dff5172 | Etale structure from reducedness over a perfect field theorem wrapper |
| P2M/Sol/S_Algebra_Etale_of_isReduced_of_perfectField.lean | 78dcfda69e5bf12391f91a0129c62ed9d1d1a746 | Etale structure from perfect-field reducedness proof |
| Definitions/Def_HopfAlgebra_HopfKerHopf.lean | bfda04bcac7442d17085309f4cc48bd32f50e08d | Hopf algebra structure on the Hopf kernel definition |
| Theorems/Thm_HopfAlgebra_bijective_of_bijective_baseChange_of_pow_eq_one.lean | caade6624b8785a14e4860682f80d99665322399 | Bijectivity descent under finite convolution exponent theorem wrapper |
| P2M/Sol/S_HopfAlgebra_bijective_of_bijective_baseChange_of_pow_eq_one.lean | 09bc8f1b116baddb29a9179fb059fdff970191fc | Bijectivity descent through the Hopf kernel proof |
| Theorems/Thm_HopfAlgebra_surjective_of_bijective_of_bijOn_hopfKer.lean | e3c41e1f52ba985e80eb432151466bec7a68cdd5 | Surjectivity from a bijection on the Hopf kernel theorem wrapper |
| P2M/Sol/S_HopfAlgebra_surjective_of_bijective_of_bijOn_hopfKer.lean | 4b0f4b4c4c0cd26749ea4c240ef0eb023ba2b5e2 | Hopf-Galois and finite-projective kernel surjectivity proof |
| Theorems/Thm_HopfAlgebra_surjective_of_injective_of_surjective_baseChange_of_pow_eq_one_of_simple.lean | 961762b62f6fd26bfd32c000a1b914c6fac9df4d | Simplified finite-exponent base-change surjectivity theorem wrapper |
| P2M/Sol/S_HopfAlgebra_surjective_of_injective_of_surjective_baseChange_of_pow_eq_one_of_simple.lean | aa3c9c8e6fa843c65119cb9a4ebbada87ed2a8f0 | Finite-dimensional vector-space devissage and faithfully-flat base-change proof |

## 12. File-level pins for the S5 FVect and faithfully-flat devissage audit

These 65 FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They record the FVectStructure/HasFVectDevissage definitions, finite-projective Hopf kernel, DVR/Galois p-extension, point-character Hopf quotient, FVect point action and faithfully-flat base-change bijectivity route.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Definitions/Def_HopfAlgebra_FVectStructure.lean | 87ae2cea05ff27ec935f254b4c3a4f487cca3b37 | FVectStructure action |
| Definitions/Def_HopfAlgebra_HasFVectDevissage.lean | ea0e6752eb2aa19ac9eba5cd83f9abd91ccf915a | Inductive FVect devissage |
| Definitions/Def_HopfAlgebra_CharacterClosure.lean | 48e3cdafa4719d944634bce8bff03019089a46a8 | Point-character closure |
| Definitions/Def_HopfAlgebra_CartierDual.lean | da4378988e315f010bd13ac01d8b4e9c2e25a250 | Cartier duality |
| Definitions/Def_FiniteFlat_SchematicClosure.lean | 2932d3ed138b34640cd990a7bba3a79ed05a4549 | Finite-flat schematic closure |
| Theorems/Thm_HopfAlgebra_finite_projective_hopfKer_of_surjective.lean | c183783f14316f90d649db0df24b5f27350ee942 | Finite-projective Hopf-kernel theorem wrapper |
| P2M/Sol/S_HopfAlgebra_finite_projective_hopfKer_of_surjective.lean | 10a529400a03c6fced92e77622b9b8e24cf27242 | Finite projectivity via left integral and canonical map |
| Theorems/Thm_HopfAlgebra_exists_faithfullyFlat_hasFVectDevissage_baseChange_of_pow_eq_one.lean | 2f779c6435db3996b3e8243c2eba56a1f12b69d9 | Faithfully-flat FVect-devissage theorem wrapper |
| P2M/Sol/S_HopfAlgebra_exists_faithfullyFlat_hasFVectDevissage_baseChange_of_pow_eq_one.lean | 789bcc1b4707ffb55c48034e88c6b4335d4d3c84 | Construct faithful-flat DVR extension and devissage |
| Theorems/Thm_HopfAlgebra_bijective_of_faithfullyFlat_baseChange_bijective.lean | ea4d97770eff0d75f70a7d22d729daf8567094a8 | Faithfully-flat bijectivity descent wrapper |
| P2M/Sol/S_HopfAlgebra_bijective_of_faithfullyFlat_baseChange_bijective.lean | 3c1a62e8479d1ef7120a1b3d911034309c3da620 | Descend bijectivity through faithful flatness |
| Theorems/Thm_HopfAlgebra_bijective_baseChange_of_hasFVectDevissage.lean | 3b76b8d1783a4c91dddb4217a038b5f2ade56373 | Base-change bijectivity via FVect devissage wrapper |
| P2M/Sol/S_HopfAlgebra_bijective_baseChange_of_hasFVectDevissage.lean | 6016a61166337e23e6ab626ac8e3caf8bfcb0dc5 | FVect devissage and Hopf-order comparison proof |
| Theorems/Thm_HopfAlgebra_exists_faithfullyFlat_isGalois_isPGroup_commutator_le_baseChange_of_pow_eq_one.lean | 5b86c3f3ae3716ae3d94f8bb64cf74eec34566a9 | Finite Galois p-extension with commutator bound wrapper |
| P2M/Sol/S_HopfAlgebra_exists_faithfullyFlat_isGalois_isPGroup_commutator_le_baseChange_of_pow_eq_one.lean | a73b59bce871e0b98bf30d0b97a6d0e41d65f5a4 | Finite etale Galois and p-group construction |
| Theorems/Thm_HopfAlgebra_hasFVectDevissage_of_bijective_evalPoints_of_isPGroup_of_commutator_le_of_perfectField.lean | df8c29e8c8b961a28ff25c936170ea121adab83f | FVect devissage from point evaluation wrapper |
| P2M/Sol/S_HopfAlgebra_hasFVectDevissage_of_bijective_evalPoints_of_isPGroup_of_commutator_le_of_perfectField.lean | b80fad59c65b1498d4da3a422a8540dcfb9557bc | Recursive FVect layers from point actions |
| Theorems/Thm_HopfAlgebra_Raynaud_hopfOrder_eq_of_le_of_hasFVectDevissage.lean | db033d2e1ef8100e6969e847db9b2f51cd868647 | Raynaud Hopf-order comparison wrapper |
| P2M/Sol/S_HopfAlgebra_Raynaud_hopfOrder_eq_of_le_of_hasFVectDevissage.lean | ed259b978c4bd8746aab9b06859369c7931699da | Hopf-order equality from comap and FVect |
| Theorems/Thm_LinearMap_bijective_baseChange_baseChange_of_bijective_baseChange_fractionRing.lean | c7eb07b1e1e851ab1b2c42335fdcad9134ed0929 | Compare fraction-field base-change bijectivity |
| P2M/Sol/S_LinearMap_bijective_baseChange_baseChange_of_bijective_baseChange_fractionRing.lean | b97a8474432d091a0140ee0709dae46c55ae6135 | Scalar-extension comparison proof |
| Theorems/Thm_IsDedekindDomain_HeightOneSpectrum_isAdicComplete_adicCompletionIntegers.lean | d56d9e869a0aace9d9003dbedcf300e17b5173e6 | Height-one adic completion wrapper |
| P2M/Sol/S_IsDedekindDomain_HeightOneSpectrum_isAdicComplete_adicCompletionIntegers.lean | ca803cc832215a3b8e69c222e7f1ac31211b909e | Height-one completion proof |
| Theorems/Thm_Algebra_Etale_natCard_algHom_eq_finrank_of_isAlgClosed.lean | 732731bc8ac093bfa3f5e9817df678f3e9ebe785 | Finite etale algebra map count wrapper |
| P2M/Sol/S_Algebra_Etale_natCard_algHom_eq_finrank_of_isAlgClosed.lean | 9336e426143c0a0124911ee89115cafd432d5449 | Geometric points/rank proof |
| Theorems/Thm_IsDiscreteValuationRing_exists_finite_etale_isAdicComplete_units_monoidHom_residue_eq.lean | 4a5d5c812cd38e18635c62197af9285d0b81378f | Finite etale complete DVR residue units wrapper |
| P2M/Sol/S_IsDiscreteValuationRing_exists_finite_etale_isAdicComplete_units_monoidHom_residue_eq.lean | 024603854935e09cde849181b8fb4f9b9ee62cea | Finite etale DVR and residue-unit construction |
| Theorems/Thm_IsDiscreteValuationRing_exists_finite_etale_isAdicComplete_residueField_algHom.lean | 915eae85ccdcef3a8907954a729602d162f78f3b | Finite etale residue-field lift wrapper |
| P2M/Sol/S_IsDiscreteValuationRing_exists_finite_etale_isAdicComplete_residueField_algHom.lean | 8195a2a7d24cc7da48164b60d89c378695f3b80e | Residue-field lift proof |
| Theorems/Thm_ValuationSubring_exists_normal_isPGroup_commutator_le_inertiaSubgroup.lean | aa706d7e1affef025fd4605c9b63d4e035d3d5ab | Normal p-subgroup with inertia commutator wrapper |
| P2M/Sol/S_ValuationSubring_exists_normal_isPGroup_commutator_le_inertiaSubgroup.lean | 4e6650d7830791c647d559ce61d6615ff80ab994 | Normal p-group and inertia commutator proof |
| Theorems/Thm_IntermediateField_finiteDimensional_and_isGalois_adjoin_of_forall_algEquiv_apply_mem.lean | 3c5d634e1f1b3bc175cfce2046f5b55faf2a2cdc | Finite-dimensional Galois extension wrapper |
| P2M/Sol/S_IntermediateField_finiteDimensional_and_isGalois_adjoin_of_forall_algEquiv_apply_mem.lean | 4fbf0407a1c7e95da59330ecc338b70bcd1426f9 | Galoisness from algebra-equivalence invariance proof |
| Theorems/Thm_integralClosure_exists_valuationSubring_toSubring_eq_decompositionSubgroup_eq_top.lean | c2ab39c99b78e1df4a28a4ac4f3c449d1ba534b1 | Valuation subring decomposition subgroup wrapper |
| P2M/Sol/S_integralClosure_exists_valuationSubring_toSubring_eq_decompositionSubgroup_eq_top.lean | 8badd76aa6e4a0253fe8edf55819ad7b131184c4 | Integral closure and decomposition action proof |
| Theorems/Thm_Representation_centralizer_eq_adjoin_and_isField_of_isSimple_of_forall_commute.lean | 66601e1a6fd7bb33be3e5322056841ad2eec138d | Simple representation centralizer field wrapper |
| P2M/Sol/S_Representation_centralizer_eq_adjoin_and_isField_of_isSimple_of_forall_commute.lean | 292b18dca9fb21f27846f347ce29e279459d79a8 | Commuting endomorphism algebra proof |
| Theorems/Thm_IsLocalRing_isAdicComplete_of_module_finite.lean | 2beb0097143462e86350e0678a9ceedb21416ceb | Adic completeness over a finite module wrapper |
| P2M/Sol/S_IsLocalRing_isAdicComplete_of_module_finite.lean | 7269f33b40e715ba6339cb3a4b91396d89a7711c | Finite-module adic completeness proof |
| Theorems/Thm_HenselianLocalRing_of_isAdicComplete_maximalIdeal.lean | 87130001e47775168455ce172a503a7a9c912dc9 | Henselianity from adic completeness wrapper |
| P2M/Sol/S_HenselianLocalRing_of_isAdicComplete_maximalIdeal.lean | 8c70bce6ee5b6f5a02ed19941bf7073453c5934c | Henselian local-ring proof |
| Theorems/Thm_ValuationSubring_exists_normal_commutator_mem_of_isDiscreteValuationRing.lean | b296f4e92614d083ba828ad21d5102a6f6c21671 | DVR normal-subgroup commutator bound wrapper |
| P2M/Sol/S_ValuationSubring_exists_normal_commutator_mem_of_isDiscreteValuationRing.lean | ab71d9174a9c3e074ea4165fe58fa1a33bbd433d | DVR normal-subgroup commutator proof |
| Theorems/Thm_ValuationSubring_isPGroup_of_forall_mem_iff_smul_sub_mem_sq.lean | a72247cc95bec8dddbae6eb57b7591c2340ccf08 | p-group criterion wrapper |
| P2M/Sol/S_ValuationSubring_isPGroup_of_forall_mem_iff_smul_sub_mem_sq.lean | f67f790e1334e09f3ad917de60cbf80fdae46d9e | First filtration layer p-group proof |
| Theorems/Thm_integralClosure_finite_and_isDiscreteValuationRing_and_isAdicComplete_maximalIdeal.lean | b9f656c48a2ed0ad038f3f9ab4922ea321910efc | Finite integral closure complete DVR wrapper |
| P2M/Sol/S_integralClosure_finite_and_isDiscreteValuationRing_and_isAdicComplete_maximalIdeal.lean | 80ef716adea40c6ecb1c1bf6d6a0362f54aabca7 | Integral closure and valuation completeness proof |
| Theorems/Thm_Representation_existsUnique_mem_centralizer_apply_eq_of_forall_commute.lean | dda4064d070fc5a1d0fc93b4c131b0f0f003dae4 | Unique centralizer value wrapper |
| P2M/Sol/S_Representation_existsUnique_mem_centralizer_apply_eq_of_forall_commute.lean | 2018135a264a3668f0f86af612e0871853681320 | Centralizer uniqueness proof |
| Theorems/Thm_HopfAlgebra_lift_liftPoint_bijective_of_forall_exists_comp_eq.lean | a1a7ea3a20db6b85c4218ab6d5b454cc45238a55 | Point-character lifting wrapper |
| P2M/Sol/S_HopfAlgebra_lift_liftPoint_bijective_of_forall_exists_comp_eq.lean | ca3bdfabca0ba39c78a46df803a135b431d4df30 | Character-closure point lift proof |
| Theorems/Thm_HopfAlgebra_map_mk_comul_eq_zero_and_counit_eq_zero_and_antipode_mem_of_mem_vanishingIdealOfPoints_ptSet.lean | 9e2eaaae4a2afe5a5e38f96d1aac6f78188732e5 | Hopf stability of the point-vanishing ideal wrapper |
| P2M/Sol/S_HopfAlgebra_map_mk_comul_eq_zero_and_counit_eq_zero_and_antipode_mem_of_mem_vanishingIdealOfPoints_ptSet.lean | f6465bd0694d5a3ace7e70c768b9e2458bfaa65f | Point-vanishing ideal Hopf-structure proof |
| Theorems/Thm_HopfAlgebra_exists_hopfAlgebra_bialgHom_surjective_ker_eq_of_hopfIdeal.lean | c5d175f4b91361865d38c931a817a53a43aeb816 | Quotient Hopf algebra wrapper |
| P2M/Sol/S_HopfAlgebra_exists_hopfAlgebra_bialgHom_surjective_ker_eq_of_hopfIdeal.lean | bc0d211e98f8f89979dcb524f07b3797d99fbd91 | Hopf structure on the point-character quotient proof |
| Theorems/Thm_HopfAlgebra_toConv_comp_hopfKer_val_mul_and_eq_iff_existsUnique.lean | f09c6bb69a9c14a69afc26dcda484002b03642eb | Convolution and Hopf-kernel uniqueness wrapper |
| P2M/Sol/S_HopfAlgebra_toConv_comp_hopfKer_val_mul_and_eq_iff_existsUnique.lean | 2a8b28c1783b8a11181dfc16d44b3a1704686c72 | Hopf-kernel value-map proof |
| Theorems/Thm_HopfAlgebra_exists_algHom_comp_hopfKer_val_eq_of_surjective_of_isAlgClosed.lean | a51bdefe302db27628ed7ecea3b63f270e635fc8 | Hopf-kernel value factorization wrapper |
| P2M/Sol/S_HopfAlgebra_exists_algHom_comp_hopfKer_val_eq_of_surjective_of_isAlgClosed.lean | 35a76de5fea411252875163bcc5729dd41790cb4 | Algebra factorization over algebraic-closed field proof |
| Theorems/Thm_Algebra_TensorProduct_eq_zero_of_forall_lift_apply_eq_zero.lean | 470c99b3dab5bb7e7090b2b87b99fcadf0d0c9d9 | Tensor-product vanishing wrapper |
| P2M/Sol/S_Algebra_TensorProduct_eq_zero_of_forall_lift_apply_eq_zero.lean | 53d2d9a205e298d929f0568ee49d47c63a9a2877 | Tensor evaluation separation proof |
| Theorems/Thm_HopfAlgebra_exists_bialgHom_forall_comp_eq_of_equivariant_of_forall_fixed_mem_range.lean | 0a1c637a25efa31bf0f922a64c517075f2e7b104 | Equivariant bialgebra map wrapper |
| P2M/Sol/S_HopfAlgebra_exists_bialgHom_forall_comp_eq_of_equivariant_of_forall_fixed_mem_range.lean | 98517b8da77edce2e2fe575bf52c1c86997b6a66 | Equivariant point-action bialgebra map proof |
| Theorems/Thm_AlgHom_eq_of_forall_comp_eq_of_injective_lift_pi.lean | 1e8597005755511ab8c355522876152bb7dbf9c3 | Injective-lift extensionality wrapper |
| P2M/Sol/S_AlgHom_eq_of_forall_comp_eq_of_injective_lift_pi.lean | 8f3f64543b3a77ffd226f68e7bb413df2dfb553e | Lifted algebra-map extensionality proof |

## 13. File-level pins for the S5 greatest/least Hopf-order and FVect comparison audit

These 42 FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They cover the greatest/least Hopf-order constructions, Cartier dual/predual and dual-evaluation criterion, FVect generator/profile normal form, Raynaud valuation profile, action restriction and Hopf-order map/comap equality.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Theorems/Thm_HopfOrder_map_hopfKer_eq_inf_hopfKer.lean | e922051e12f01b254c4cdb7f8fb268d4e3c550ce | Hopf-order image/kernel intersection wrapper |
| P2M/Sol/S_HopfOrder_map_hopfKer_eq_inf_hopfKer.lean | fac81a5ba4ef3d53042604905c850b41bc5eb711 | Hopf-order map on the kernel proof |
| Theorems/Thm_HopfOrder_exists_isGreatest.lean | 9f296ea4134652823f695c1d9711528e1eaf94b4 | Greatest Hopf order theorem wrapper |
| P2M/Sol/S_HopfOrder_exists_isGreatest.lean | 117c5ecd2f0f2e7e190cc030a81341072383a8f0 | Greatest Hopf order from finite closed suprema proof |
| Theorems/Thm_HopfOrder_exists_isLeast.lean | d92b042a5b97029c6745b7298e6a24d12a25b67e | Least Hopf order theorem wrapper |
| P2M/Sol/S_HopfOrder_exists_isLeast.lean | 96b942491ccf642b2c046881e0584292c2b61907 | Least Hopf order by Cartier dual and predual proof |
| Theorems/Thm_HopfOrder_le_integralClosure_of_finite.lean | d808ebc2b4613a64ba64c0c796c46d802c342015 | Finite Hopf order in the integral closure wrapper |
| P2M/Sol/S_HopfOrder_le_integralClosure_of_finite.lean | 071e1ed660f11e00d4cb2e43b61dea18806ea426 | Integral-closure containment proof |
| Theorems/Thm_HopfOrder_exists_greatest_of_sup_closed_of_le_noetherian.lean | 7a69c00006d2587e3466f9e788a65f5938f62b5e | Greatest order from Noetherian sup-closed family wrapper |
| P2M/Sol/S_HopfOrder_exists_greatest_of_sup_closed_of_le_noetherian.lean | d03ff3704eb703876080032e0cb483a685b82e04 | Noetherian greatest-element proof |
| Theorems/Thm_HopfOrder_integralClosure_finite_of_etale.lean | 3a2b02a03b65bf7195d349ba0a7b73dcb41059bc | Integral closure finiteness for finite etale algebra wrapper |
| P2M/Sol/S_HopfOrder_integralClosure_finite_of_etale.lean | 7cd987834133d770bb41fac057afc859a9d7845c | Etale integral-closure finiteness proof |
| Theorems/Thm_HopfOrder_exists_dual_hopfOrder.lean | e8e432cd797352430f756b45829f160c2c9a4819 | Dual Hopf-order existence theorem wrapper |
| P2M/Sol/S_HopfOrder_exists_dual_hopfOrder.lean | ec966830c49469f734d558939b687e502999b6da | Cartier-dual Hopf-order construction proof |
| Theorems/Thm_HopfOrder_exists_predual_hopfOrder.lean | d24d6f45ece19b8ee137d15ae493e5eb5a93b65b | Predual Hopf-order existence theorem wrapper |
| P2M/Sol/S_HopfOrder_exists_predual_hopfOrder.lean | 4cfabb48f6a82daf8da234383961d27844016cfa | Predual Hopf-order construction proof |
| Theorems/Thm_HopfOrder_mem_of_forall_mem_dual_apply_mem_range.lean | 8a341c4b69dc9f2073ea71cc7b8f9e3174965853 | Dual-evaluation membership criterion wrapper |
| P2M/Sol/S_HopfOrder_mem_of_forall_mem_dual_apply_mem_range.lean | c15ba54efad0b319b181e55bf266ba57082cbfdb | Dual-evaluation criterion proof |
| Theorems/Thm_HopfAlgebra_FVect_hopfOrder_eq_of_le_of_forall_act_mem.lean | 655529005ede1941630c404363ac90376a59ba0c | FVect action-compatible Hopf-order comparison wrapper |
| P2M/Sol/S_HopfAlgebra_FVect_hopfOrder_eq_of_le_of_forall_act_mem.lean | 130cfc8d36bd7b5ee1ce13dd53a21be5ad92711e | FVect action and order comparison proof |
| Theorems/Thm_HopfAlgebra_FVect_exists_generators_normalForm_of_finrank_eq_card.lean | a705733cec8ada8fef928804e61b4d59d6898349 | FVect generator normal form wrapper |
| P2M/Sol/S_HopfAlgebra_FVect_exists_generators_normalForm_of_finrank_eq_card.lean | 3318569f0d5894e93f30165b2179220793a9bcb7 | Normal-form generators from rank and cardinality proof |
| Theorems/Thm_HopfAlgebra_FVect_exists_profile_of_isFCompatible.lean | 43e25c7b87d6d4ade6aed6f4f662f3ceb06275ac | Compatible FVect profile theorem wrapper |
| P2M/Sol/S_HopfAlgebra_FVect_exists_profile_of_isFCompatible.lean | c28937933d37370a4762a1e9f57f458d1c06e91a | FVect profile construction proof |
| Theorems/Thm_HopfAlgebra_Raynaud_valProfile_eq_zero_of_ramification_lt.lean | 011c8c5a9408b24bf872d9ae191622328e2d402d | Raynaud valuation-profile vanishing wrapper |
| P2M/Sol/S_HopfAlgebra_Raynaud_valProfile_eq_zero_of_ramification_lt.lean | c0e53f9127ffa8e6894308c89874ed7b16ecc414 | Valuation-profile vanishing under ramification bound proof |
| Theorems/Thm_CyclicPowerRelations_presentation.lean | a5a76cb3aa6d5b140ed44e58d746b77d190cf1fb | Cyclic power relations presentation wrapper |
| P2M/Sol/S_CyclicPowerRelations_presentation.lean | cef374e84449337e96ea4b632e2a11f25027724c | Cyclic power relation presentation proof |
| Theorems/Thm_HopfAlgebra_FVectStructure_exists_restrict_hopfOrder.lean | ba7472144724c8cb7dab3c37273b9d03e224ceef | Restrict FVect structure to a Hopf order wrapper |
| P2M/Sol/S_HopfAlgebra_FVectStructure_exists_restrict_hopfOrder.lean | fb0f6f14136667ea889ebc95313ab4c123495595 | FVect action restriction proof |
| Theorems/Thm_HopfOrder_finrank_eq_finrank.lean | 7eb3d08e06c38b4b48674f26e84ac1f383154612 | Hopf-order rank equality wrapper |
| P2M/Sol/S_HopfOrder_finrank_eq_finrank.lean | c9ec455848e0ef46bfef76f6c51b4f0c81acac3d | Hopf-order rank equality proof |
| Theorems/Thm_HopfOrder_map_eq_of_forall_le.lean | 81b136277c3ec0214b215ab202e94c981f27c073 | Hopf-order map equality under inclusion wrapper |
| P2M/Sol/S_HopfOrder_map_eq_of_forall_le.lean | dd86fd6fe27ece6dd60443a52f875535b3485070 | Map equality under order inclusion proof |
| Theorems/Thm_HopfOrder_map_eq_of_forall_ge.lean | 547e221ddb5c32b18fa8212f6d6b0d44a494799e | Hopf-order map equality under reverse inclusion wrapper |
| P2M/Sol/S_HopfOrder_map_eq_of_forall_ge.lean | 553567ab986ce08a48f5ea713cdbd1a2f9e72862 | Reverse-inclusion map equality proof |
| Theorems/Thm_HopfOrder_isHopfOrder_map.lean | 810bd9ffc21ae56a62ace3ddf65877a3cf275b1b | Hopf-order structure preserved by map wrapper |
| P2M/Sol/S_HopfOrder_isHopfOrder_map.lean | d75ddef7696c956e33a89dd57216bdd80bc73899 | Mapped Hopf-order structure proof |
| Theorems/Thm_HopfOrder_isHopfOrder_comap_hopfKer.lean | f49ff11d732a1f4908b18a673f3e13a054f43d4e | Hopf-order structure under Hopf-kernel comap wrapper |
| P2M/Sol/S_HopfOrder_isHopfOrder_comap_hopfKer.lean | b5f726929f3d2231c961ae5dda47ff9e429692f5 | Hopf-kernel comap Hopf-order proof |
| Theorems/Thm_HopfAlgebra_FVect_hopfOrder_eq_of_le.lean | 645b1c9a7f65e6681b8804d908243050ce25f242 | FVect Hopf-order equality theorem wrapper |
| P2M/Sol/S_HopfAlgebra_FVect_hopfOrder_eq_of_le.lean | 3c9386ac7a20d1b2c438366773a37a1c740ec9df | Greatest/least FVect Hopf-order equality proof |

## 14. File-level pins for the S5 Tate/Kummer finite-flat p-torsion audit

These 106 external FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They cover the Kummer carrier and Hopf/convolution-character proofs, the Tate p-torsion branches for p≥5 and p=2,3, the Tate torsion parametrization and the peu-ramifiée Weierstrass transfer through sign twist and rational localization.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Definitions/Def_PadicInt_KummerCarrier.lean | 3215ba0e0cc6c7f65dfd5a18c25babe93ddfb9a6 | Kummer carrier: product of finite root algebras over Z_p |
| Definitions/Def_WeierstrassCurve_EDSEngine.lean | 1baedebf5d82fbcf4a1d543f7a7582ac96edcfc5 | EDS infrastructure used for torsion-point integrality and cardinality |
| Definitions/Def_EllipticCurve_DivisionPolynomialOmega.lean | b42206dba71cd434cd2ed50ed72520822b7c0192 | Division-polynomial data for elliptic-curve torsion detection |
| Definitions/Def_Compat_Mathlib430.lean | 223d485d38257f10578cc48c37a733df666c1e08 | Compatibility definitions imported by the EDS engine |
| Definitions/Def_WeierstrassCurve_VariableChangePointEquiv.lean | 93376fed97aefdb39c2ff3173013fbb5c1288d12 | Point-level equivalence induced by Weierstrass variable change |
| Definitions/Def_TateCurve_QSeries.lean | fa57bb4b6aca04d32cbe6afa79b02dac09eaa21b | Tate-curve q-series and norm estimates |
| Theorems/Thm_PadicInt_exists_finiteFlat_kummerHopf_withConv_aeval.lean | d491bea62f4a53f0f32d3a28c50c3a0cf3828811 | finite-flat Kummer Hopf carrier from evaluation maps (theorem wrapper) |
| P2M/Sol/S_PadicInt_exists_finiteFlat_kummerHopf_withConv_aeval.lean | fa4f69e454c9b1f632589214e1ae85a2ed13c15b | finite-flat Kummer Hopf carrier from evaluation maps (proof module) |
| Theorems/Thm_PadicInt_exists_finiteFlat_kummerHopf_withConv_equiv_of_nnnorm_eq_one.lean | b7d1297987c3eb9fac9c5646af49b4554836ece7 | Kummer convolution characters and Galois action (theorem wrapper) |
| P2M/Sol/S_PadicInt_exists_finiteFlat_kummerHopf_withConv_equiv_of_nnnorm_eq_one.lean | b3ac46614bc18bf56a6344a8da243404080a8ea2 | Kummer convolution characters and Galois action (proof module) |
| Theorems/Thm_PadicInt_KummerCarrier_bialgebra_axioms.lean | 51185585dce45ead1abb2599704251fc9f34e36a | Kummer carrier bialgebra structure (theorem wrapper) |
| P2M/Sol/S_PadicInt_KummerCarrier_bialgebra_axioms.lean | 43f9e6227c0f8b3cdd9b3a6df02b9baec5d46fe1 | Kummer carrier bialgebra structure (proof module) |
| Theorems/Thm_PadicInt_KummerCarrier_exists_antipode.lean | 46bf7f7a4ffde39d6ec17e7ded120bb19913f11b | Kummer carrier antipode (theorem wrapper) |
| P2M/Sol/S_PadicInt_KummerCarrier_exists_antipode.lean | be2af3f76f9680e4445e8197abb00c1d3a55ed32 | Kummer carrier antipode (proof module) |
| Theorems/Thm_PadicInt_KummerCarrier_evalAt_bijective_convHom.lean | 03e52c8314527030bc1d31977c8d5148d4aa3145 | Evaluation classification of Kummer convolution homomorphisms (theorem wrapper) |
| P2M/Sol/S_PadicInt_KummerCarrier_evalAt_bijective_convHom.lean | 817ad81b0dd57b9e98add1c8b6057a0898a81e19 | Evaluation classification of Kummer convolution homomorphisms (proof module) |
| Theorems/Thm_PadicInt_KummerCarrier_comul_coassoc.lean | 005ac8d68c21a6c73c4e983f2f7d54615b4fecb3 | Kummer carrier comultiplication coassociativity (theorem wrapper) |
| P2M/Sol/S_PadicInt_KummerCarrier_comul_coassoc.lean | 7db0e6576b3ef87e6a6b9a8a2413ffcd4f2fed6b | Kummer carrier comultiplication coassociativity (proof module) |
| Theorems/Thm_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation_of_lt_five.lean | 793edf6ef551fecb77318b042ed4f19122819401 | Small-prime Tate finite-flat prolongation, p<5 (theorem wrapper) |
| P2M/Sol/S_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation_of_lt_five.lean | 0da1192db984c5f3065b3015fcca69939b9cfbd7 | Small-prime Tate finite-flat prolongation, p<5 (proof module) |
| Theorems/Thm_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation_of_eq_two.lean | 88327dd86ca8a8a12a2aebd82415529f865765e6 | Tate finite-flat prolongation at p=2 (theorem wrapper) |
| P2M/Sol/S_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation_of_eq_two.lean | a6e0e791fe60f0cfbe8d3f88027c21511df0a8e5 | Tate finite-flat prolongation at p=2 (proof module) |
| Theorems/Thm_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation_of_eq_three.lean | 2e3dacffaa441d5a964001defcbf320a844ca412 | Tate finite-flat prolongation at p=3 (theorem wrapper) |
| P2M/Sol/S_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation_of_eq_three.lean | 31051aa4f499a613b091207f86d1b00ca831daaf | Tate finite-flat prolongation at p=3 (proof module) |
| Theorems/Thm_Padic_exists_complete_algClosed_isometry_algebraicClosure.lean | 233d8e505ff176bf673a40a1ed26c8a3e388e0db | Completion/isometry construction for the p-adic algebraic closure (theorem wrapper) |
| P2M/Sol/S_Padic_exists_complete_algClosed_isometry_algebraicClosure.lean | 0e58bd1ccc11944988b09e6d2052fe570cb57e57 | Completion/isometry construction for the p-adic algebraic closure (proof module) |
| Theorems/Thm_WeierstrassCurve_Affine_Point_isIntegral_of_smul_eq_zero.lean | 99223ffab2020458692d0f5f1cdda8932a0036b4 | Integrality of a torsion point from scalar annihilation (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_Affine_Point_isIntegral_of_smul_eq_zero.lean | 74caa54014e62e93bf5e93b8a775fd2742e3f3ca | Integrality of a torsion point from scalar annihilation (proof module) |
| Theorems/Thm_WeierstrassCurve_card_torsion_of_isAlgClosed.lean | 8d52dba039388d1dcf54433585432ebc2c883e8a | Elliptic-curve torsion cardinality over an algebraically closed field (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_card_torsion_of_isAlgClosed.lean | 865709609f50e0e2ef445df7c01d01768ca731c5 | Elliptic-curve torsion cardinality over an algebraically closed field (proof module) |
| Theorems/Thm_TateCurve_exists_primitiveRoot_equiv_torsion_algebraicClosure_padic_of_five_le.lean | 36aff633baf88a2df314dd7adc3ddf9d6c67fc14 | Galois-equivariant Tate p-torsion parametrization for p≥5 (theorem wrapper) |
| P2M/Sol/S_TateCurve_exists_primitiveRoot_equiv_torsion_algebraicClosure_padic_of_five_le.lean | 02797c799313918cd07c869356c9e4a325339570 | Galois-equivariant Tate p-torsion parametrization for p≥5 (proof module) |
| Theorems/Thm_TateCurve_tateTorsionEquiv_add.lean | 8d9e511b0ba968aedea4bd4a774f3ced39ca1633 | Additivity of the Tate torsion parametrization (theorem wrapper) |
| P2M/Sol/S_TateCurve_tateTorsionEquiv_add.lean | 25d9bda1964fa327695a873e09806b469d4b47ec | Additivity of the Tate torsion parametrization (proof module) |
| Theorems/Thm_TateCurve_tateTorsionPoint_decomp.lean | a070ab017aa62f6067eb0d6dc11306096f6f011b | Decomposition of Tate torsion into root-of-unity and q directions (theorem wrapper) |
| P2M/Sol/S_TateCurve_tateTorsionPoint_decomp.lean | 02f8de469deecdfe7b3c944292f7d70fc773bfa4 | Decomposition of Tate torsion into root-of-unity and q directions (proof module) |
| Theorems/Thm_TateCurve_tateTorsionPoint_snd_eq_nsmul.lean | d2945de9e9131b61251e1d0ef05078eca846f806 | Cyclic second coordinate of Tate torsion parametrization (theorem wrapper) |
| P2M/Sol/S_TateCurve_tateTorsionPoint_snd_eq_nsmul.lean | da0f2239aa59bf8c3c04d9d21631db46e37385b7 | Cyclic second coordinate of Tate torsion parametrization (proof module) |
| Theorems/Thm_TateCurve_tateTorsionPoint_map.lean | 667c150ff00ffa11688c427bf4a0dc7be13aa21c | Galois action on Tate torsion parametrization (theorem wrapper) |
| P2M/Sol/S_TateCurve_tateTorsionPoint_map.lean | 2ead3820e76afbb988992cece7d5e71fa54942b3 | Galois action on Tate torsion parametrization (proof module) |
| Theorems/Thm_TateCurve_torsionBy_baseChange_bijective_algebraicClosure_padic.lean | 09e7c44ab549e3325b3387ba5dbf214d8c1f3b24 | Base-change bijectivity on Tate p-torsion (theorem wrapper) |
| P2M/Sol/S_TateCurve_torsionBy_baseChange_bijective_algebraicClosure_padic.lean | f1963db1171d221486000f2bdeaf6a0947e98110 | Base-change bijectivity on Tate p-torsion (proof module) |
| Theorems/Thm_TateCurve_tpow_succ_point_eq_add.lean | d70dfefb35641fce63271ef1197f0edbf0da6078 | Addition along powers of the Tate q-parameter (theorem wrapper) |
| P2M/Sol/S_TateCurve_tpow_succ_point_eq_add.lean | 9c7daae7b173968d7d5bedca03bbcc12223c4fa2 | Addition along powers of the Tate q-parameter (proof module) |
| Theorems/Thm_WeierstrassCurve_Affine_Point_smul_some_eq_zero_iff.lean | 8c28fe9d7b96d256c47d841e3e244e68452f2851 | Point scalar-annihilation criterion (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_Affine_Point_smul_some_eq_zero_iff.lean | 5ac92645c81846438891fe1c002b42f5bb870d05 | Point scalar-annihilation criterion (proof module) |
| Theorems/Thm_WeierstrassCurve_Affine_Point_eval_psiSq_eq_zero_of_smul_eq_zero.lean | 363914be5fb9df71d86a8879db7cca0df7960154 | Division-polynomial vanishing from torsion (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_Affine_Point_eval_psiSq_eq_zero_of_smul_eq_zero.lean | 38bd3a6985038db45e734c289a05dd51ef40585e | Division-polynomial vanishing from torsion (proof module) |
| Theorems/Thm_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_tateParameter_of_peuRamifiee.lean | 938fefb7f8d49be7e4267032fee9370d7a43a135 | Transfer of Tate finite-flat torsion to a peu-ramifiée Weierstrass model (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_tateParameter_of_peuRamifiee.lean | 01c0c00cd48505e0130b666e548eccbccaea7b2a | Transfer of Tate finite-flat torsion to a peu-ramifiée Weierstrass model (proof module) |
| Theorems/Thm_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_ratLocalizedAt_of_padicInt.lean | d0ded046dea920a0432f953ba678d40e5184df79 | Transport of the p-adic finite-flat model to rational localization (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_ratLocalizedAt_of_padicInt.lean | 26e890c97c9173c015d16649094ac74f4a8ecf89 | Transport of the p-adic finite-flat model to rational localization (proof module) |
| Theorems/Thm_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_signTwist_addEquiv_of_odd_of_not_isSquare.lean | 4f7b9e73c108002336bd271956b7e1a67885ccb2 | Finite-flat torsion transfer through the odd nonsquare sign twist (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_signTwist_addEquiv_of_odd_of_not_isSquare.lean | 6ec434cec77a955a2aefeb2816d8390b55d6c5c2 | Finite-flat torsion transfer through the odd nonsquare sign twist (proof module) |
| Theorems/Thm_WeierstrassCurve_exists_addEquiv_point_tateCurve_signTwist_of_variableChange_galois_signBehavior.lean | b2a9974b838ad1e16d7eb40827797055485dc178 | Point-level Weierstrass/Tate sign-twist equivalence (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_addEquiv_point_tateCurve_signTwist_of_variableChange_galois_signBehavior.lean | b8ea3d87468079bf4a3304b2fa9b7610461324cd | Point-level Weierstrass/Tate sign-twist equivalence (proof module) |
| Theorems/Thm_WeierstrassCurve_exists_addEquiv_torsion_tateCurve_signTwist_of_variableChange_galois_signBehavior.lean | 91a549461b7788c3294372b1db276f4b1a181f8c | Torsion-level Weierstrass/Tate sign-twist equivalence (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_addEquiv_torsion_tateCurve_signTwist_of_variableChange_galois_signBehavior.lean | b41c21a63497c6755090a47efbca2da0cceb009e | Torsion-level Weierstrass/Tate sign-twist equivalence (proof module) |
| Theorems/Thm_WeierstrassCurve_exists_variableChange_tateCurve_algebraicClosure_galois_signBehavior.lean | 191b0e9fbb5f9b4d666dfe42b7ce48f037726f06 | Galois sign behaviour of Tate-curve variable change (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_variableChange_tateCurve_algebraicClosure_galois_signBehavior.lean | cf3119eb5d497968ce39a5ee83b5b9b01c6a51bd | Galois sign behaviour of Tate-curve variable change (proof module) |
| Theorems/Thm_WeierstrassCurve_exists_variableChange_tateCurve_galois_signBehavior_of_stabilizer.lean | 2e1c306cb3a816d5ad459c3110c73333d70b5d8e | Galois stabilizer criterion for Tate variable change (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_variableChange_tateCurve_galois_signBehavior_of_stabilizer.lean | dc2ef84ee4b8bcaaf54ce7b61bdff2724d81b1c6 | Galois stabilizer criterion for Tate variable change (proof module) |
| Theorems/Thm_WeierstrassCurve_variableChange_smul_eq_self_iff_of_tateNormalForm.lean | d379dd17a62b3bff80a46b5fe39796ed04f08d1e | Tate normal-form stabilizer criterion (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_variableChange_smul_eq_self_iff_of_tateNormalForm.lean | e14f8c12a2985745cfd1b35adce220f4a20d38eb | Tate normal-form stabilizer criterion (proof module) |
| Theorems/Thm_TateCurve_nnnorm_c_six.lean | 9a4c9837df05c61f6c80ede8016c88ed321e9b06 | Tate c6 norm lemma (theorem wrapper) |
| P2M/Sol/S_TateCurve_nnnorm_c_six.lean | aa6f14c4cc19c6b327b313fe85aca2418290c22e | Tate c6 norm lemma (proof module) |
| Theorems/Thm_WeierstrassCurve_exists_variableChange_map_of_j_eq_of_sq_factored.lean | ad46eef936a8f8e7564c09ffc81dcec1d53138b4 | Variable-change map from j-invariant equality (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_variableChange_map_of_j_eq_of_sq_factored.lean | 457cddbfc432be0be37c9ef88ea96d565ca8bb72 | Variable-change map from j-invariant equality (proof module) |
| Theorems/Thm_TateCurve_nnnorm_twistParam_curve_eq_one.lean | e2b1d3443c1c9ae69a00d704ea46f68908806c1a | Tate twist-parameter norm relation (theorem wrapper) |
| P2M/Sol/S_TateCurve_nnnorm_twistParam_curve_eq_one.lean | 7edb1be9dcb13e8a4a19dea05a7d74fcb74c10ee | Tate twist-parameter norm relation (proof module) |
| Theorems/Thm_WeierstrassCurve_nnnorm_twistParam_eq_one.lean | 7925480f36a330b1b1ab8785e86d1f3ffa144798 | Weierstrass twist-parameter norm relation (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_nnnorm_twistParam_eq_one.lean | dccc6dd5888ad509fd7202b410aab91fd6d2b564 | Weierstrass twist-parameter norm relation (proof module) |
| Theorems/Thm_TateCurve_nnnorm_c4.lean | 82d90b36d74babe8598913879cb8130d152f9139 | Tate c4 norm lemma (theorem wrapper) |
| P2M/Sol/S_TateCurve_nnnorm_c4.lean | 42ab8c953e0199504cc801748379daac76266e91 | Tate c4 norm lemma (proof module) |
| Theorems/Thm_TateCurve_nnnorm_Delta.lean | b69b1aea4f10001b266390ec3c9ddd10940c58f5 | Tate discriminant norm lemma (theorem wrapper) |
| P2M/Sol/S_TateCurve_nnnorm_Delta.lean | f61e3cf97cfeb39574b0522d9467d4f38dc66ae0 | Tate discriminant norm lemma (proof module) |
| Theorems/Thm_WeierstrassCurve_Affine_Point_vcInvFun_add.lean | 9aa1a0da8e0c821ff697c01058333ba1683bd122 | Additivity of the inverse variable-change point map (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_Affine_Point_vcInvFun_add.lean | 1f15a16634107da49dcfd4ffe712cd5beeb61138 | Additivity of the inverse variable-change point map (proof module) |
| Theorems/Thm_HopfAlgebra_exists_signTwist_linearEquiv_padicInt_of_odd.lean | 9c9d6649459f8e2cd0ac999b3034b63d83d60134 | Linear sign-twist equivalence over Z_p for odd p (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_exists_signTwist_linearEquiv_padicInt_of_odd.lean | 550fc582f0d4cd40cbfb951fa417d3d34d719a7e | Linear sign-twist equivalence over Z_p for odd p (proof module) |
| Theorems/Thm_HopfAlgebra_exists_signTwist_withConv_mulEquiv_of_linearEquiv_padicInt.lean | 23656a45545a752eff47294f98d5b165ea18b893 | Convolution-multiplicative sign-twist equivalence (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_exists_signTwist_withConv_mulEquiv_of_linearEquiv_padicInt.lean | 4e24f1235e40086396cc8ab762c2a47d2d598197 | Convolution-multiplicative sign-twist equivalence (proof module) |
| Theorems/Thm_HopfAlgebra_exists_signTwist_withConv_equiv_formula_of_linearEquiv_padicInt.lean | 4705d17b0248aea67d506ecdab70aa5922f0ba6f | Explicit formula for the sign-twist convolution equivalence (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_exists_signTwist_withConv_equiv_formula_of_linearEquiv_padicInt.lean | 794500acafcb8ede28127db5a20923ba34ac4f60 | Explicit formula for the sign-twist convolution equivalence (proof module) |
| Theorems/Thm_HopfAlgebra_withConv_mul_signTwist_of_formula_of_linearEquiv_padicInt.lean | 9436002773be4623ed0025d512e5d50f7a51c0d5 | Convolution multiplication compatibility for sign twist (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_withConv_mul_signTwist_of_formula_of_linearEquiv_padicInt.lean | eeba81e28a8b15197dae8dcee1da02ef5a3c7e0e | Convolution multiplication compatibility for sign twist (proof module) |
| Theorems/Thm_HopfAlgebra_signTwist_galois_of_formula_of_linearEquiv_padicInt.lean | 760b0222b3737ca0936ade66427ec62e58def0c1 | Galois compatibility of the sign twist (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_signTwist_galois_of_formula_of_linearEquiv_padicInt.lean | 49d6d600381a4af8ebe211ca92a03bb7bab87214 | Galois compatibility of the sign twist (proof module) |
| Theorems/Thm_HopfAlgebra_signTwist_comul_coassoc_padicInt.lean | 6730480de5f9996232f889ebed068d83de277e8c | Coassociativity of sign-twisted comultiplication (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_signTwist_comul_coassoc_padicInt.lean | ab91b569fb81b08a465720bdd63208eee6414b56 | Coassociativity of sign-twisted comultiplication (proof module) |
| Theorems/Thm_HopfAlgebra_signTwist_comul_mul_padicInt.lean | 0cd6b4d4e7b417dfd0d236780a4977bd02220065 | Multiplicativity of sign-twisted comultiplication (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_signTwist_comul_mul_padicInt.lean | f2d6578fb8b172e1d3ec5494bde0ccce0af6d0ec | Multiplicativity of sign-twisted comultiplication (proof module) |
| Theorems/Thm_HopfAlgebra_signTwist_antipode_mul_comul_padicInt.lean | bd9d0ab333028e2685d5fc2eadf3c21b29b7f6dd | Antipode identity for sign-twisted comultiplication (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_signTwist_antipode_mul_comul_padicInt.lean | c2cbdfcc3ab7b627d57a93aa663491740f162fbd | Antipode identity for sign-twisted comultiplication (proof module) |
| Theorems/Thm_HopfAlgebra_signTwist_coassoc_linearTerm_padicInt.lean | 249226902d25b8fb0b8f6df07f1ba7dff06835f9 | Linear-term coassociativity for sign twist (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_signTwist_coassoc_linearTerm_padicInt.lean | 3102af8835dc21d389b1c29c88cef3c0d16163c0 | Linear-term coassociativity for sign twist (proof module) |
| Theorems/Thm_HopfAlgebra_map_antipode_comul_of_isCocomm.lean | b27bb62d44af2091c8d04d328a03eef3504046e2 | Antipode/comultiplication compatibility for cocommutative Hopf algebras (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_map_antipode_comul_of_isCocomm.lean | 0dbaf96b1bb40db723a8a83bd9c332c4441d4a5c | Antipode/comultiplication compatibility for cocommutative Hopf algebras (proof module) |
| Theorems/Thm_HopfAlgebra_comul_antipode.lean | 617923428eb529e73814c7c3af34fee3a6a66b1e | Comultiplication/antipode convolution identity (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_comul_antipode.lean | 4060e1e95af322e1ea3150ddfdc050d771827f7d | Comultiplication/antipode convolution identity (proof module) |
| Theorems/Thm_HopfAlgebra_antipode_antipode.lean | 40351e49b8f38c1d56d4d146757c927253d5cd6f | Involutivity of the antipode (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_antipode_antipode.lean | 0a2654a72ac279f7d8b5376becfe0195f3a67d89 | Involutivity of the antipode (proof module) |
| Theorems/Thm_HopfAlgebra_exists_signTwist_withConv_equiv_padicInt_of_odd_of_not_isSquare.lean | 65f605fd83e10192a804ee6299248e4831e6fc9d | Galois-equivariant sign-twist convolution equivalence for odd nonsquare case (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_exists_signTwist_withConv_equiv_padicInt_of_odd_of_not_isSquare.lean | efe8ab777ca4b67c461972c1a7467033df766ecc | Galois-equivariant sign-twist convolution equivalence for odd nonsquare case (proof module) |
| Theorems/Thm_HopfAlgebra_exists_signTwist_withConv_mulEquiv_padicInt_of_odd_of_not_isSquare.lean | b36105c528cf7edf7b4e9a067c281f063559337d | Odd-prime nonsquare sign-twist convolution multiplication equivalence (theorem wrapper) |
| P2M/Sol/S_HopfAlgebra_exists_signTwist_withConv_mulEquiv_padicInt_of_odd_of_not_isSquare.lean | 757a39bb1e8b7123520d0f25e2f25c21bfda90cb | Odd-prime nonsquare sign-twist convolution multiplication equivalence (proof module) |

## 15. File-level pins for the S5 NeronExtension ExtN/finPts audit

These 11 external FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They cover ExtN factorization from the finite-flat Hopf model, inertia-invariant ptsN descent, the Neron generic-fibre isomorphism and decomposition-group Galois stability.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_extN_of_mem_of_hopf_of_forall_smul_sub_mem.lean | 7716eb46b2e8f2bbd4a8499d3966b0463f4626a1 | S5 theorem wrapper: derive ExtN from the finite-flat Hopf model and inertia-difference hypotheses |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_finPts_le_finPts.lean | 4e538cb54288a66d70e83a466d5b7bf298fcb062 | S5 theorem wrapper: place-level extensions embed the original finite-point subgroup |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_extN_galois_smul.lean | 483ecf6051d5055f05f1ee692b4539506e5eb211 | S5 theorem wrapper: ExtN is stable under the decomposition-group action |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_extN_galois_smul.lean | bb37e56082a678b24639cc50adc10264ff60ba26 | S5 proof: descend the generic-fibre isomorphism through the fixed-field twist |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_le_finPts_of_hopf_of_forall_smul_sub_mem.lean | db55ded1e8ee666f65a22fec20026e3cf6eae857 | S5 theorem wrapper: a finite-flat Hopf character subgroup lies in finPts |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_ptsN_eq_comp_of_mem_inertiaInvariants.lean | 40351c12dd785c652163eab31d06439f8abe371c | S5 theorem wrapper: inertia-invariant points descend to the fixed-field Neron base |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_ptsN_eq_comp_of_mem_inertiaInvariants.lean | 28dc65dc9cd61a2295fa0cdfd1f6737a71268f3b | S5 proof: descend ptsN through the inertia fixed field and the Neron-model section property |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_isIso_genericFibreRestrict_openImm.lean | d88eb16c718a721c1d7f105bf7ac54c25c9c9d0b | S5 theorem wrapper: generic-fibre restriction of the Neron open immersion is an isomorphism |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_isIso_genericFibreRestrict_openImm.lean | 393634e2052efda306ef34f8753fdb782c2fcb22 | S5 proof: use algebraically closed generic-fibre points and open-immersion surjectivity |
| Theorems/Thm_AlgebraicGeometry_isIso_of_isOpenImmersion_of_forall_exists_comp_eq_of_isAlgClosed.lean | 20f3b0a455a464697e1da3321488f356ce03d18e | S5 theorem wrapper: an open immersion with the algebraically closed point-lifting property is an isomorphism |
| P2M/Sol/S_AlgebraicGeometry_isIso_of_isOpenImmersion_of_forall_exists_comp_eq_of_isAlgClosed.lean | 4ec40e972cf8f492160d473f4e1999a279ea08ca | S5 proof: establish the open-immersion isomorphism from geometric-point lifting |

## 16. File-level pins for the S5 algebraic abq family

These 16 FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They cover the missing Neron-data/repartition supporting definitions, the compatible abq coordinate maps, their toric kernel and full torsion range, and decomposition-group/Hecke-generator equivariance.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Definitions/Def_AlgebraicCurve_Repartitions.lean | ea1b9fad00dd8276f79b302a0738b57390e4e9b9 | S5 definition: valuation/divisor repartition data used by reduction and torsion lifts |
| Definitions/Def_AlgebraicCurve_DivisorClassGroup.lean | 94fb1357421ece64a6c7bb883b4db66e68091b19 | S5 definition: divisor class group foundation for repartitions |
| Definitions/Def_ModularCurve_HeckeInputsAll.lean | cb27b34cb959a9aa8282a6e3aea09c20bf309e0f | S5 definition: complete Hecke input data for the modular Jacobian |
| Definitions/Def_ModularCurve_ToricMonodromyPart.lean | 13ac60030a1cb3641719f3c9bbfc03cdad95e38c | S5 definition: toric monodromy component used in lower-level torsion detection |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_abq_family_forall_reductionModL_eq.lean | 02a9182a081d48041811786b49a1b4d8a3a44f4d | S5 theorem wrapper: construct the abq coordinate homomorphisms from reduction classes |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_abq_family_forall_reductionModL_eq.lean | faa530ae164b9b2155f090d5db85abd0f4014db4 | S5 proof: lift the two reduced point-class coordinates to JZero and prove the fibre-map reduction formula |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_abq_eq_zero_iff_mem_toricPts_of_forall_reductionModL_eq.lean | 1a331a3bf6fd563f5ef9a5ee589bedbfed10ee38 | S5 theorem wrapper: kernel of abq is exactly the toric finite-point subgroup |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_abq_eq_zero_iff_mem_toricPts_of_forall_reductionModL_eq.lean | 6236dfd44cddca20ec7da9533f3899e55ec3605c | S5 proof: identify zero coordinates with toric points using reduction, residue and Henselian lifting |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_range_abq_eq_torsionBy_of_forall_reductionModL_eq.lean | 2147447df6c8eb4cc69dd153a4280fa95174b086 | S5 theorem wrapper: image of abq is the full m-torsion subgroup of JZero × JZero |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_range_abq_eq_torsionBy_of_forall_reductionModL_eq.lean | 37c4ad36365cc7788836635e8dfd7543083ce108 | S5 proof: use kernel identification and exact cardinality of finPts, toricPts and Jacobian torsion |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_abq_family_of_coprime.lean | 25b513bffeb046014dd6ff635ac2530605f5baf3 | S5 theorem wrapper: package the abq family with kernel, range, level, Hecke and Galois properties |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_abq_family_of_coprime.lean | 6210a1e3c0d78b80cfc44e4e3561f771db43acae | S5 proof: assemble kernel/range theorems with decomposition-group and Hecke-generator equivariance |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_abq_smul_of_mem_decompositionSubgroup_of_forall_reductionModL_eq.lean | 012b4d6902f158cbc51d1496788a1f45381d3b11 | S5 theorem wrapper: abq commutes with decomposition-group action |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_abq_smul_of_mem_decompositionSubgroup_of_forall_reductionModL_eq.lean | 391ae12d3867a36feae6236a8d8258ba1a5289a2 | S5 proof: compare twisted reduction sections and descend through the place action |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_abq_heckeGen_smul_of_forall_reductionModL_eq.lean | 116fe7673866678dbd44cb7f4ed9b6a62b68c336 | S5 theorem wrapper: abq intertwines Hecke-generator actions |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_abq_heckeGen_smul_of_forall_reductionModL_eq.lean | 1e726e99745bbc5444e5ab077f59e6383246ad3a | S5 proof: compare degeneracy pushforward, Frobenius and reduced Hecke actions |

## 17. File-level pins for the S5 abq reduction and Hecke/Frobenius support audit

These 82 FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They include the supporting reduction, curve, period-lattice, q-expansion, Hecke, toric and Frobenius definitions plus the direct theorem/proof wrappers used for reduction, torsion cardinality, decomposition action, Hecke equivariance and finite Frobenius fixed points.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Definitions/Def_ModularCurve_ReductionModL.lean | dbc8c24c75acc738302ed0e7ae4b5f99948f792d | Abelian variety/Jacobian reduction map mod l |
| Definitions/Def_EllipticCurve_FrobeniusTrace.lean | 03840706ee7d86b860918ebc71218deb9100404d | Frobenius trace data used for reduction and torsion arguments |
| Definitions/Def_AlgebraicCurve_ConstantReduction.lean | 7b76781f148a63e896019ece4e67e257a520d65d | Constant-field reduction maps on the curve model |
| Definitions/Def_AlgebraicCurve_IsCurveOver.lean | a974a75e5aa11c6a8cc45ab891ddb20b763e7bff | Curve-over-field structure used by reduction and genus proofs |
| Definitions/Def_AlgebraicCurve_RegularProlongation.lean | 5db0456655ef18e7d6e102c7355ad609ed78275b | Regular prolongation data for valuation and reduction arguments |
| Definitions/Def_GoodReductionJacobian_RelativeGroupLawBaseChange.lean | c60b5bab3df3faa1630f521490bd57230d9140e4 | Base-change data for relative group laws under good reduction |
| Definitions/Def_ModularCurve_ArithmeticGalois.lean | 0ff4fde4078165297fbe1e9127ed5c22af752e1a | Arithmetic Galois action on modular-curve data |
| Definitions/Def_ModularCurve_PeriodLattice.lean | d072016032b12933bfdf7efca1ce9e9e615f3da7 | Period-lattice structure and its Hecke action |
| Definitions/Def_ModularCurve_JqCoeff.lean | b805291d026f3cffa9d763cb52bf73b68f106b75 | q-expansion coefficients for the modular j-function |
| Definitions/Def_ModularCurve_X0ModL.lean | 8043082b37154c9c8d50a690d9810b784fd0ad1a | Modular curve X_0 modulo l and coefficient maps |
| Definitions/Def_ModularCurve_GenusNumerics.lean | 291075cb73c278a0035d8efd977d7c4a2fe6900a | Genus numerical data for modular-function fields |
| Definitions/Def_AlgebraicCurve_PlacesOverDVR.lean | b0251edf014a772d3ef937acc4f3b14278aedc65 | Places over discrete valuation rings and divisor push/pull |
| Definitions/Def_ModularCurve_CanonicalDivisor.lean | 43252bdfc6e3af5b31d66127b0c2040ef71a33d5 | Canonical-divisor data for modular curves |
| Definitions/Def_AlgebraicCurve_AdelicIndex.lean | c216cd77911a02f27069e29a4fb2ab7a02e5d651 | Adelic index data used in divisor/genus calculations |
| Definitions/Def_JacJ1Iface.lean | 062bda411013b840d15bf937a0765776ded8439a | Jacobian J_1 interface for the Neron and reduction constructions |
| Definitions/Def_ModularCurve_ReductionOfPointsAgreesModL.lean | 9c60952439c892c1d501de911a7fe23d813e2604 | Compatibility of point reduction with the mod-l reduction map |
| Definitions/Def_ModularCurve_FibreModel.lean | 18731874c1ebbc00a206d99c5f94ac74f194cb49 | Fibre model for modular-curve specializations |
| Definitions/Def_ModularCurve_IgusaScheme.lean | 1084349c364ce52d7cd8692accdd29dde34625fd | Igusa scheme and its geometric-fibre structure |
| Definitions/Def_AlgebraicCurve_CurveModel.lean | 2142efbf80ad20b5994bffbd28aa38a6cc8ccc39 | Algebraic curve model used in the reduction and genus proofs |
| Definitions/Def_AlgebraicCurve_CurveModelConstruction.lean | de6ada8c98de71f9f19e070f7d91f539604a31eb | Construction of the algebraic curve model |
| Definitions/Def_ModularCurve_FrobeniusModL.lean | b1e03c2a0cbe0c6b6ec6739fbb61dccdb6b20b24 | Frobenius action on modular-curve data modulo l |
| Definitions/Def_ValuationSubring_ReduceAt.lean | 183fd3a3a3b12f7881e1e0266e6857d096486c32 | Reduction of valuation-subring elements at the chosen place |
| Definitions/Def_AlgebraicGeometry_TwoAffineOpenCover.lean | eed3e0fcdf559d018636b42ff5edd1ed0da1ebe7 | Two-affine-open-cover infrastructure for the finite-point cardinality proof |
| Definitions/Def_AlgebraicGeometry_NeronSpecialFibreRestriction.lean | 31e7e43331302957334f45a51d3e1a6d9cffcbc8 | Neron-model special-fibre restriction |
| Definitions/Def_GoodReductionJacobian_RelativeGroupLawFibre.lean | d54ccf03ef76d53f580a52c58f30420a20d02285 | Relative group-law fibre structure under good reduction |
| Definitions/Def_ModularCurve_X0.lean | 0a566a0aea32800c11840ca4808ae38c1059a3d9 | Base modular curve X_0 structure |
| Definitions/Def_ModularCurve_LaurentCoeff.lean | d0cb3020c9515898b1d8f110543fb7e62211585e | Laurent coefficient data for q-expansion arguments |
| Definitions/Def_CuspForm_HeckeAlgebra.lean | 350a429d3b964244e8e857b3b1061495172236fc | Hecke algebra acting on cusp forms |
| Definitions/Def_AlgebraicCurve_BaseChangeGalois.lean | 756894228a1e1b66c51fa0ed44410fa9fd7eb05e | Galois base-change structure for algebraic curves |
| Definitions/Def_AlgebraicCurve_DivisorPushPull.lean | efd373936c019d3881ec1724570731ba0fc70302 | Divisor pushforward/pullback infrastructure |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_mem_finPts_iff.lean | e33c5a94cd020f44eb34feded5e1b43cff2196cd | Characterize finite-point membership by torsion and ExtN (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_mem_finPts_iff.lean | b5ad1230ab69d575dc319dd76f55d40bc3d28f91 | Characterize finite-point membership by torsion and ExtN (proof module) |
| Theorems/Thm_AlgebraicGeometry_SchemeHomOver_ext_of_forall_algebraicClosure_point_of_isReduced_of_flat.lean | 9d9e05eaf2d09807a97ace905ef12388e9d48d1f | Extensionality of scheme morphisms from algebraically closed geometric points under flatness/reducedness (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_SchemeHomOver_ext_of_forall_algebraicClosure_point_of_isReduced_of_flat.lean | e224eefd059df30138fdfb42a36748a73acf64fa | Extensionality of scheme morphisms from algebraically closed geometric points under flatness/reducedness (proof module) |
| Theorems/Thm_ModularCurve_surjOn_reductionModL_torsion_of_not_dvd.lean | 9746c203232b20f5b57ee76d14c7898c5ad3bd92 | Surjectivity of reduction on prime-to-l torsion (theorem wrapper) |
| P2M/Sol/S_ModularCurve_surjOn_reductionModL_torsion_of_not_dvd.lean | e6db7d472b15c05719077d94b5eb00df58ab73f8 | Surjectivity of reduction on prime-to-l torsion (proof module) |
| Theorems/Thm_ModularCurve_reductionInputsModL_of_not_dvd.lean | ea6d00611b82bf0d41c320b5719f06b2d5f84efb | Reduction inputs and good-place coefficient control (theorem wrapper) |
| P2M/Sol/S_ModularCurve_reductionInputsModL_of_not_dvd.lean | 85820a749e9e921bb97ccc13d433cf7da22648ac | Reduction inputs and good-place coefficient control (proof module) |
| Theorems/Thm_ModularCurve_eq_zero_of_reductionModL_eq_zero_of_nsmul_eq_zero.lean | 7b061d7bed9406acf1b446637a64e51a77f517c8 | Reduction-injectivity criterion for torsion points (theorem wrapper) |
| P2M/Sol/S_ModularCurve_eq_zero_of_reductionModL_eq_zero_of_nsmul_eq_zero.lean | cc71c80a738e0df83e89b6e9812de22b7a681524 | Reduction-injectivity criterion for torsion points (proof module) |
| Theorems/Thm_ValuationSubring_addMonoidAlgebra_algHom_apply_mem_of_isOfFinAddOrder.lean | 33f753357cb010f6b7453dda2604073321e2b50f | Valuation control for finite-additive-order monoid-algebra characters (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_addMonoidAlgebra_algHom_apply_mem_of_isOfFinAddOrder.lean | 40ea2a175bf4f244e8d907072ca59e445ec1c0f6 | Valuation control for finite-additive-order monoid-algebra characters (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_toricPts_of_pos.lean | f3cab08da8ee0d8d15902f0346cf78b06aa26107 | Positive-level toric point description (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_toricPts_of_pos.lean | fd2543a6c97d6d6fb5868121e19aba3bda2844bd | Positive-level toric point description (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_toricPts_le_finPts.lean | 2dd06d227e4c361ac23099b613ef9782c5924b85 | Toric subgroup inclusion into finite points (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_toricPts_le_finPts.lean | 38aa72353407811b256abd401bf4f93a9af5ac9b | Toric subgroup inclusion into finite points (proof module) |
| Theorems/Thm_ValuationSubring_charP_residueField_of_liesOverPrime.lean | 7f31652ff8252e76c2f6abcb58c5b57eddfbc220 | Residue-field characteristic at a prime place (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_charP_residueField_of_liesOverPrime.lean | 757601318e3352941ab7e723f2203a831ced6d59 | Residue-field characteristic at a prime place (proof module) |
| Theorems/Thm_ValuationSubring_henselianLocalRing_of_isAlgClosed.lean | 671fd8a7606857c61d1bb07fe21a31d540649de3 | Henselianity of the algebraically closed residue valuation ring (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_henselianLocalRing_of_isAlgClosed.lean | 49f2a22fd7f0c7a2ed39c37bc73f02b490586019 | Henselianity of the algebraically closed residue valuation ring (proof module) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_eq_one_of_isTorsionPoint_of_comp_residue_eq.lean | 85179d7f0a0a307b856c682f7d5b995370d20182 | Torsion point reduction criterion under a residue equality (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_eq_one_of_isTorsionPoint_of_comp_residue_eq.lean | 93022e416dd0807161d352bea2c0b49bbaab85b8 | Torsion point reduction criterion under a residue equality (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_natCard_finPts.lean | f7282d60eec177cc1b21cc6efade1ca5cc11024b | Exact cardinality of the Neron finite-point subgroup (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_natCard_finPts.lean | 4ea95a565a9bdb7090f3c8ce640a529a68cab318 | Exact cardinality of the Neron finite-point subgroup (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_natCard_toricPts.lean | 26fd3e0f4dff8568cf747b800eb21b86c4a2c5e7 | Exact cardinality of the toric point subgroup (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_natCard_toricPts.lean | 124c9045e39c8bdb324c36aec7549ec95f4ebf00 | Exact cardinality of the toric point subgroup (proof module) |
| Theorems/Thm_ModularCurve_natCard_torsion_jZero_eq_pow_finrank_periodLattice.lean | 25d2c6ec6edc5c857b7823fa0a2ebfd5c1e76e91 | Torsion cardinality from period-lattice rank (theorem wrapper) |
| P2M/Sol/S_ModularCurve_natCard_torsion_jZero_eq_pow_finrank_periodLattice.lean | c75f801544b69df7851f4857e5d0336790f72569 | Torsion cardinality from period-lattice rank (proof module) |
| Theorems/Thm_ModularCurve_finrank_periodLattice_eq_two_mul_genusFF.lean | bc55d7863e5fe2c30ce818227d9399919796daf9 | Period-lattice rank and modular-function-field genus identity (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finrank_periodLattice_eq_two_mul_genusFF.lean | bf551a31b1388b1ce490af0297054f9212df69e6 | Period-lattice rank and modular-function-field genus identity (proof module) |
| Theorems/Thm_ModularCurve_modularFunctionFieldC_eq_modularFunctionFieldFullC.lean | 26ba556dc6bdc0c9bbc72e303ee9dedeea0beffb | Comparison of complex modular-function field and the full modular-function field (theorem wrapper) |
| P2M/Sol/S_ModularCurve_modularFunctionFieldC_eq_modularFunctionFieldFullC.lean | 19c24794ef914b3c959ffc340b441140e236356e | Comparison of complex modular-function field and the full modular-function field (proof module) |
| Theorems/Thm_ModularCurve_genusFF_modularFunctionFieldFullC_eq_genusFF_modularFunctionFieldBar.lean | 037a51e019a07e3c8a78d652462aca5e9939be72 | Genus comparison for full and algebraic-closure modular-function fields (theorem wrapper) |
| P2M/Sol/S_ModularCurve_genusFF_modularFunctionFieldFullC_eq_genusFF_modularFunctionFieldBar.lean | 17f22029dfab4b3d0d64432e7230cfc1ba6bf186 | Genus comparison for full and algebraic-closure modular-function fields (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_smul_mem_finPts.lean | cdec9c402cea7b3e2d46c08d8823d63400de5d3d | Stability of finite points under the decomposition action (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_smul_mem_finPts.lean | 45d82b72d9eb74da2eea76a9a927dd7f28ca40bb | Stability of finite points under the decomposition action (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_smul_mem_toricPts.lean | 1e3e5551d44546c89fc16e086efc9dbc12f5bfeb | Stability of toric points under the decomposition action (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_smul_mem_toricPts.lean | fe8da07c3d6a269292cc01e85577aab2b362153e | Stability of toric points under the decomposition action (proof module) |
| Theorems/Thm_ModularCurve_degeneracyPushforwardPair_heckeOperatorBar_of_not_dvd.lean | 3f2c850d8d2a8b33e2081301428a1fcf142af352 | Hecke operator decomposition through the two degeneracy pushforwards (theorem wrapper) |
| P2M/Sol/S_ModularCurve_degeneracyPushforwardPair_heckeOperatorBar_of_not_dvd.lean | 918864f49d4da98a70d41a811cb735fa13528752 | Hecke operator decomposition through the two degeneracy pushforwards (proof module) |
| Theorems/Thm_ModularCurve_heckeInputsAll.lean | c1b249950d72c3e95db88ff71ff261407c2af75b | Prime-level Hecke input construction (theorem wrapper) |
| P2M/Sol/S_ModularCurve_heckeInputsAll.lean | c229db1a2807899e8358c59d295c03606b6404ac | Prime-level Hecke input construction (proof module) |
| Theorems/Thm_ModularCurve_heckeGen_smul_galois_smul.lean | cc370475cf27da1f28ba77977975cd0c513c5069 | Commutation of Hecke generators and Galois action (theorem wrapper) |
| P2M/Sol/S_ModularCurve_heckeGen_smul_galois_smul.lean | 0ca0dbd2d9faec1bfa130ebc863c1195317383c8 | Commutation of Hecke generators and Galois action (proof module) |
| Theorems/Thm_ValuationSubring_exists_isFrobeniusAt_of_liesOverPrime_algebraicClosure_rat.lean | 34398cd19082e9961495606931e625b2b844f786 | Existence of a Frobenius element at a prime place (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_exists_isFrobeniusAt_of_liesOverPrime_algebraicClosure_rat.lean | dbf75ee5a8d942246e1233c8d250d06fdb5f8cc0 | Existence of a Frobenius element at a prime place (proof module) |
| Theorems/Thm_ModularCurve_reductionModL_surjective.lean | 18a8d62b0a0d954d1a0948c628743853cd5e5780 | Surjectivity of the full mod-l reduction map (theorem wrapper) |
| P2M/Sol/S_ModularCurve_reductionModL_surjective.lean | cea1cb106b0b97ba1797546a79695d1f9609641c | Surjectivity of the full mod-l reduction map (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_finite_fixedPoints_frobSp_comp_self.lean | facde2d179a06e515db218d3e94ae05b686fbdbb | Finite fixed points of the Frobenius specialization composite (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_finite_fixedPoints_frobSp_comp_self.lean | db5a69d50ae485120f528d65b7e66e6389d54e33 | Finite fixed points of the Frobenius specialization composite (proof module) |
| Theorems/Thm_AddMonoidHom_exists_pos_forall_nsmul_eq_zero_of_add_eq_zero_of_finite_fixedPoints_comp_self.lean | 35d3ffa1679fdfb016527f3db229f0adbe0c80c2 | Finite-fixed-point argument forcing an integer annihilator (theorem wrapper) |
| P2M/Sol/S_AddMonoidHom_exists_pos_forall_nsmul_eq_zero_of_add_eq_zero_of_finite_fixedPoints_comp_self.lean | 281f785745e6bc0ce808df6e83d501676e14c1c8 | Finite-fixed-point argument forcing an integer annihilator (proof module) |

## 18. File-level pins for the S5 geometric abq fibre and degeneracy audit

These 43 FLT source blobs are pinned at anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. They cover the relative Picard and special-fibre torus definitions, semistable level-model data, degeneracy maps, pullback compatibility and the JZero/JHNeron kernel-pair and descent interfaces.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Definitions/Def_ModularCurve_DRModelPackageLevel.lean | 7797b4617049ee94daaafb78e01a169e7b806be9 | Level-model package and special-fibre geometry |
| Definitions/Def_AlgebraicGeometry_RelativePicardFunctor.lean | 92497c04d55bb0b06ad4f92aadc4db403acb71e4 | Relative Picard functor |
| Definitions/Def_AlgebraicGeometry_RepresentsRelSubPic.lean | fad663896f75d725b9d4c07cf52f2b0e9109c99d | Representability of the relative sub-Picard functor |
| Definitions/Def_AlgebraicGeometry_RelPicardAlgEquivZeroCut.lean | 55eefb8caa79fc70c912778d5465eb64c6c4115f | Relative Picard algebra equivalence and zero-cut data |
| Definitions/Def_AlgebraicGeometry_RelPicardAlgEquivZeroGroupCut.lean | fef0460d97c2ada0d86ac7240a6013d74584be37 | Relative Picard algebra equivalence with zero-group cut |
| Definitions/Def_AlgebraicGeometry_RelPicardPullback.lean | 5c912c25b6735e25ec40485782bba1dd12c3b686 | Relative Picard pullback construction |
| Definitions/Def_AlgebraicGeometry_ModulesRigidify.lean | 43a03608389133622cba18f0b992cd7a730dc2e7 | Rigidification of modules in the Picard construction |
| Definitions/Def_AlgebraicGeometry_SmoothProperCurveBase.lean | a474a30e6774c128d0bf7c3cafe5abbba19cdb9a | Smooth proper curve base data |
| Definitions/Def_AlgebraicGeometry_RelSubPicBaseChange.lean | dd1a13a833b47a9860afc3ccc062a2318f343915 | Base-change data for the relative sub-Picard functor |
| Definitions/Def_AlgebraicGeometry_RelativePic0DesignationBaseChange.lean | b6ce790d953bb34532dc2c98bc9b9eb267f5f438 | Base-change designation for relative Picard-zero |
| Definitions/Def_AlgebraicGeometry_SplitTorusMu.lean | f40083197f67b75e676fd86c8df483034fb17ad2 | Split torus and multiplicative-group structure |
| Definitions/Def_ModularCurve_SupersingularNodePlaces.lean | 854413ae334b5eba767f7b67f37c419e28f1a580 | Supersingular node places of the modular curve |
| Definitions/Def_ModularCurve_JZeroSemistableSpecialization.lean | 732837c1ba0e0a7d36e6a2795676772a495b5aa1 | Semistable specialization data for the JZero model |
| Definitions/Def_WeierstrassCurve_ReductionMap.lean | 3bb8310be26810b8b0f6bba54be7841e5eb91ac8 | Weierstrass-curve reduction map |
| Definitions/Def_ModularCurve_CoeffSemilinearAut.lean | b17bdd32b6dcede79d8a43d660a7330e52cedede | Semilinear automorphisms of modular q-expansion coefficients |
| Definitions/Def_ModularCurve_PlaceSpecialization.lean | 3667000b8eb049b154d620d4475de25cd04a02cf | Place specialization data |
| Definitions/Def_ModularCurve_GlueData.lean | 5d68e838f29881c6c460e6f6aadd93d248dab38a | Gluing data for the semistable modular model |
| Definitions/Def_ModularCurve_ProlongationTuple.lean | 77d503944d54f77e53ff9dfcfa698773907d4b8e | Prolongation tuple for the special-fibre model |
| Definitions/Def_AlgebraicCurve_Pic0Congr.lean | 57fc624454e9de2adaf6f18b6c2af7bd81011d23 | Picard-zero congruence for algebraic curves |
| Definitions/Def_SheafOfModules_Monoidal.lean | 1a2a2cd1ef5f34ace3bbcb88665425dd28a52085 | Monoidal structure for sheaves of modules |
| Definitions/Def_AlgebraicGeometry_IdealSheafModule.lean | 28d072facdcc1c46fac48fca9b477ccba4f849f1 | Ideal sheaf module structure |
| Definitions/Def_AlgebraicGeometry_RelEffCartierDiv.lean | e8fceab73ef0c6addef3958811d86dbf620848fc | Relative effective Cartier divisors |
| Definitions/Def_AlgebraicGeometry_RelEffCartierDivOfPoint.lean | edb70d5fd3754d2003bc13ddecedae34cbf6f33a | Relative effective Cartier divisor associated with a point |
| Definitions/Def_ModularCurve_JZeroNeronObjectAtP_LevelModel.lean | 8d3c3be7c43fb8415a3d40936b4104eb12230b37 | JZero Neron level-model structure |
| Definitions/Def_AlgebraicGeometry_ModulesNormModule.lean | 5e2c6aa6774d6e9042aa4183f252774af0142abf | Norm module for the Picard and degeneracy construction |
| Definitions/Def_ModularCurve_JHNeronObjectAtP.lean | bf2ea5a91884f548cb4f4de71b357f2891f0bd07 | JH Neron model structure at the chosen place |
| Definitions/Def_GoodReductionJacobian_RelativeGroupLawKerPair.lean | 1443f2c58ba6dc99e5b10cde90848bfe9fa379f7 | Kernel pair of the relative group-law morphism |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_exists_representsRelSubPic_torus_abq_specialFibre.lean | a6ff6ffcacc880d47f198f26e7417a8f96914778 | Represent the relative sub-Picard object and identify its torus in the special fibre (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_exists_representsRelSubPic_torus_abq_specialFibre.lean | 033b115901a04b844e144e12db913b1238ea6cf0 | Represent the relative sub-Picard object and identify its torus in the special fibre (proof module) |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_exists_torusFibre_abqFibre_degeneracy_specialFibre_pins_of_levelModel.lean | 524d43827f2bf2470799c6cc1fad34910ef6427c | Construct torus fibre, abq fibre and the flat-surjective degeneracy morphism (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_exists_torusFibre_abqFibre_degeneracy_specialFibre_pins_of_levelModel.lean | cbe9a20f42d8b42ca6a51c4ca5b1f583b08e67a4 | Construct torus fibre, abq fibre and the flat-surjective degeneracy morphism (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_fibreMap_abq_schemeHomOverComp_eq_of_pullbackHom_pin.lean | 797049bf162cd7166ef643571294d8908a4c2bec | Identify the JZero abq fibre map with the specified pullback scheme morphism (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_fibreMap_abq_schemeHomOverComp_eq_of_pullbackHom_pin.lean | 32b92d50ef1b3035bb3713ab4fadafc75fa1e564 | Identify the JZero abq fibre map with the specified pullback scheme morphism (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_iso_torus_kerPair_abqFibre.lean | 59a0f0055af11ee9afa8599a31afe61864740d91 | Identify the abq fibre pair with the torus kernel pair (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_iso_torus_kerPair_abqFibre.lean | 1b2ff1894813b69b6f0ff4c77716fd01a2ae22cd | Identify the abq fibre pair with the torus kernel pair (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_iso_pullback_schemeKer_torus_of_abqFibre.lean | 2e51d3dd8c309063220f61780fbe114503f1f3e3 | Identify the pullback scheme kernel with the torus (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_iso_pullback_schemeKer_torus_of_abqFibre.lean | 5d9042702fa3d53b2fb78e427d64c5800364cddf | Identify the pullback scheme kernel with the torus (proof module) |
| Theorems/Thm_ModularCurve_JHNeronObjectAtP_exists_iso_torus_kerPair_abqFibre.lean | a95f89d83f684c08e63d93d639e00fbc0d9c8f76 | JHNeron analogue of the abq fibre/kernel-pair identification (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JHNeronObjectAtP_exists_iso_torus_kerPair_abqFibre.lean | 1dae4d38e3b2ea58a375f6c0e32c2959b57d5aaa | JHNeron analogue of the abq fibre/kernel-pair identification (proof module) |
| Theorems/Thm_ModularCurve_JHNeronObjectAtP_exists_abqFibre_descent_zmodp.lean | 53527ee71cda2bd4b4bbec7598ad642260c087d6 | Descend the JHNeron abq fibre through the residue-field model (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JHNeronObjectAtP_exists_abqFibre_descent_zmodp.lean | 7c64468f97c3ad4ae8ba12bf49715023159ade6b | Descend the JHNeron abq fibre through the residue-field model (proof module) |
| Theorems/Thm_ModularCurve_JHNeronObjectAtP_exists_iso_pullback_schemeKer_torus_of_abqFibre.lean | 9feafc904c2550bbf6b990acdec9d43195af20b1 | JHNeron analogue of pullback scheme-kernel identification (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JHNeronObjectAtP_exists_iso_pullback_schemeKer_torus_of_abqFibre.lean | 644b1ae65016f2d774db8f73917ffe62159dd026 | JHNeron analogue of pullback scheme-kernel identification (proof module) |

## 16. File-level pins for the S5 geometric abq Picard/Igusa/norm-module layer

These 33 FLT source blobs are pinned at anthropics/fermats-last-theorem@6e837e75355538c7f80bab5b956861e86c4eacc2. They record the immediate wrapper/proof interfaces for reduced pullback kernels, Igusa smoothness and geometric integrality, supersingular-place finiteness, Picard base-change composition, norm-module classification, Frobenius pushforward and degeneracy decomposition, together with the modular-unit definition used by the connected-component argument.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Theorems/Thm_ModularCurve_DRModelPackageLevel_isReduced_pullback_ker_fibreRestrictAlong_normHom_of_comp_eq.lean | aa28173a9081471e0d9779ea8c9b8798e3483343 | S5 wrapper: reducedness of the pullback kernel along the norm homomorphism |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_isReduced_pullback_ker_fibreRestrictAlong_normHom_of_comp_eq.lean | 3950fb895051657bd95ed05d689678eecc30fdfa | S5 proof: reduce the pullback kernel to etale and dual-number criteria |
| Theorems/Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_residue.lean | 4e50d63a3dc68460de25163d33218dd4b8d9f0db | S5 wrapper: smoothness of the Igusa pullback on the residue fibre |
| P2M/Sol/S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_residue.lean | 60111e47db039bce981cb4c95b66a18879813220 | S5 proof: combine finite chart, infinite chart and residue-field smoothness |
| Theorems/Thm_ModularCurve_IgusaScheme_geometricallyIntegral_igusaTo.lean | 6075200e0d39d8d6b88f1040d7c943621c86a5b7 | S5 wrapper: geometric integrality of the Igusa morphism |
| P2M/Sol/S_ModularCurve_IgusaScheme_geometricallyIntegral_igusaTo.lean | 4bbd39e8bdf1329b35b465316dcb96fd310129dc | S5 proof: split the characteristic-zero and characteristic-p integrality arguments |
| Theorems/Thm_ModularCurve_ssPlaces_finite.lean | c3f8c5e5ab465eaa6a645ebbbbe51f4411948f10 | S5 wrapper: finiteness of supersingular places |
| P2M/Sol/S_ModularCurve_ssPlaces_finite.lean | 1326b9faaddb90b82ebafafd362ebae08c6bc07b | S5 proof: derive supersingular-place finiteness from finite divisor support |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_mem_smoothLocus_and_mem_connectedComponentIn_of_mem_range_comp_zero.lean | b8ec5522e24c740c8aa67ddd7e9ee719dc18250b | S5 wrapper: smooth-locus and connected-component membership for the level model |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_mem_smoothLocus_and_mem_connectedComponentIn_of_mem_range_comp_zero.lean | a46f8d47676e343f7eba4d4a39d818e72d8da9f8 | S5 proof: use Picard smooth-locus, Igusa integrality and finite-crossing conditions |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_ptsSp_symm_abq_reduction_eq_toPic0Pair_of_isGluedSpecialization.lean | 81bab29026b2738b3288a10df3b7feb690670ba5 | S5 wrapper: identify the abq specialization with the Pic0 pair for glued specializations |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_ptsSp_symm_abq_reduction_eq_toPic0Pair_of_isGluedSpecialization.lean | a5d56348fe0ae6db8b9de0db75d2cd7f3e456c9c | S5 proof: descend the two coordinate specialization identities through the glued model |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_comp_one_pi.lean | 0f3bdad114d94c65bfbbf649412933697b3a880b | S5 wrapper: finite-flatness and rank-one fibre of the level-model norm map |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_comp_one_pi.lean | 341201c48bdff6991a386dd0dee4711b69c69434 | S5 proof: use chart restrictions, finite crossings and local DVR structure |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_exists_frobHom_classifies_normModule_baseChange.lean | fbfea9d33ba068916b967fd924a6f1bbddbccc74 | S5 wrapper: classify the norm module after Frobenius base change |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_exists_frobHom_classifies_normModule_baseChange.lean | b1eb0083970184d10d0c82799b87e53b66bce5c1 | S5 proof: construct the Frobenius norm-module homomorphism using rigidified Picard functors |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_LevelModel_symm_fibreMap_frobeniusNormHom_eq_frobeniusPushforwardModL_symm.lean | 46061d046bec7dafea4acd7bffb50d6af22f94c7 | S5 wrapper: identify the Frobenius norm-module map with Frobenius pushforward on reduction |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_LevelModel_symm_fibreMap_frobeniusNormHom_eq_frobeniusPushforwardModL_symm.lean | 93681f27af8bad7e51861041e800b58936f52dbc | S5 proof: compare norm-module, reduction and Frobenius maps on the Picard model |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_symm_schemeHomOverComp_degeneracyHom_eq_add_frobeniusPushforwardModL_of_dictionary.lean | dee280fa28f0f2e195beb6c416a510bdeae7d7fe | S5 wrapper: express degeneracy through Frobenius pushforward using the level dictionary |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_symm_schemeHomOverComp_degeneracyHom_eq_add_frobeniusPushforwardModL_of_dictionary.lean | a5e1576c74f7e2d6be3868f1b202a67bfd1a436f | S5 proof: identify degeneracy as the sum of the norm/Frobenius pushforward components |
| Theorems/Thm_AlgebraicGeometry_RelPicard_baseChangeSnd_comp_restrictHom_eq_of_baseChangeSnd_comp.lean | 5bd9f3a7c1a67f459c1c75d6b3e2d7f4b41dd7f6 | S5 wrapper: compatibility of the second base-change projection with restriction of Picard homomorphisms |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_baseChangeSnd_comp_restrictHom_eq_of_baseChangeSnd_comp.lean | 6db75d72dbbf5434bb8f150095eb8eebf813487e | S5 proof: descend the Picard morphism identity through base-change projections |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_baseChangeSnd_comp_comp.lean | 70e50bd84e849178e5910c0780af2c2b2def1c3e | S5 wrapper: composition law for the level-model second base-change projection |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_baseChangeSnd_comp_comp.lean | 569ec9e88c112c8eeb082069c2d85493fdce2fc9 | S5 proof: combine the Picard base-change law with Igusa geometric integrality |
| Theorems/Thm_AlgebraicGeometry_ext_of_forall_geometricPoint_comp_eq_of_flat.lean | 056a613b4c383f41411fd382577d772dd2446357 | S5 wrapper: extensionality on geometric points for flat scheme morphisms |
| P2M/Sol/S_AlgebraicGeometry_ext_of_forall_geometricPoint_comp_eq_of_flat.lean | ef40812c11e0ad5986e433ceec1bf358eeab2cb7 | S5 proof: use geometric-point detection under flatness |
| Theorems/Thm_AlgebraicGeometry_exists_unique_eq_pullback_map_of_forall_galois_twist_comp_eq.lean | ed2232f75dec9c9ac94717314509dba86501adb9 | S5 wrapper: unique pullback map from equality under Galois twists |
| P2M/Sol/S_AlgebraicGeometry_exists_unique_eq_pullback_map_of_forall_galois_twist_comp_eq.lean | f4c6e449459059919bd9548f0a8d7c25dacf659b | S5 proof: reduce the Galois-twist case to finite-dimensional intermediate fields and separatedness |
| Theorems/Thm_AlgebraicGeometry_isReduced_of_smooth_over_field.lean | 475cb177d579e9b07738de806ea2a46a1d78d973 | S5 wrapper: reducedness of a smooth scheme over a field |
| P2M/Sol/S_AlgebraicGeometry_isReduced_of_smooth_over_field.lean | f99481ef8a7bd2ac5c2dd6439327c089563008cc | S5 proof: use smoothness to obtain reduced local rings |
| Theorems/Thm_AlgebraicGeometry_eq_of_forall_specMap_comp_eq_of_flat_of_isReduced_of_isSeparated.lean | 4bc56e6597319a9b5e4ad2f5a6013cf6f85b6e22 | S5 wrapper: equality of scheme maps from special-point equality under flatness and reducedness |
| P2M/Sol/S_AlgebraicGeometry_eq_of_forall_specMap_comp_eq_of_flat_of_isReduced_of_isSeparated.lean | 8b3a924b53e5e0364e738982b67b2f9f46423bfd | S5 proof: combine flatness, reducedness and separatedness |
| Definitions/Def_ModularCurve_ModularUnit.lean | 6b6e7287598b28d032cc296cd39e12801ce1b8a8 | S5 definition: modular units used in the level-model component argument |

## 18. File-level pins for the S5 sheaf/module frame-kit and two-chart Cech layer

These 119 FLT source blobs are pinned at anthropics/fermats-last-theorem@6e837e75355538c7f80bab5b956861e86c4eacc2. They include fifty theorem-wrapper/solution pairs and nineteen supporting definitions for the norm-module frame kit, invertible-module identities, locally-free rank/basis, affine-open/Cech sections, tilde-Gamma/base-change and Mumford two-chart projectivity.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| Theorems/Thm_ModularCurve_DRModelPackageLevel_baseChange_normHom_eq_restrict_mul_frob_restrict_points.lean | 91f921c4f5c1f8603528a740662548da6fed6f9a | S5 theorem wrapper: ModularCurve_DRModelPackageLevel_baseChange_normHom_eq_restrict_mul_frob_restrict_points |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_baseChange_normHom_eq_restrict_mul_frob_restrict_points.lean | 7d56e68ff1a66fe67f86aa592a89b1aba7eec16f | S5 solution module: ModularCurve_DRModelPackageLevel_baseChange_normHom_eq_restrict_mul_frob_restrict_points |
| Theorems/Thm_AlgebraicGeometry_ext_of_forall_comp_eq_of_isAlgClosed.lean | a75977fcd34fc4bb6581869b873479940b414bd6 | S5 theorem wrapper: AlgebraicGeometry_ext_of_forall_comp_eq_of_isAlgClosed |
| P2M/Sol/S_AlgebraicGeometry_ext_of_forall_comp_eq_of_isAlgClosed.lean | e742a272c0f8696cdadbef71c3bd54b5444495d8 | S5 solution module: AlgebraicGeometry_ext_of_forall_comp_eq_of_isAlgClosed |
| Theorems/Thm_AlgebraicGeometry_isReduced_pullback_of_etale_of_forall_isReduced_pullback.lean | cd8c27892c4cc147828f8a368420cec0a466c03a | S5 theorem wrapper: AlgebraicGeometry_isReduced_pullback_of_etale_of_forall_isReduced_pullback |
| P2M/Sol/S_AlgebraicGeometry_isReduced_pullback_of_etale_of_forall_isReduced_pullback.lean | d8c32e54a22dcab9e271fc5ba9bcc0ca912834e6 | S5 solution module: AlgebraicGeometry_isReduced_pullback_of_etale_of_forall_isReduced_pullback |
| Theorems/Thm_AlgebraicGeometry_etale_of_forall_dualNumber_eq_comp.lean | 888e33f8efa750b76808542467a1e67f84d88072 | S5 theorem wrapper: AlgebraicGeometry_etale_of_forall_dualNumber_eq_comp |
| P2M/Sol/S_AlgebraicGeometry_etale_of_forall_dualNumber_eq_comp.lean | 21a488c1d3a58034218953ed0762ad4bbd442bcd | S5 solution module: AlgebraicGeometry_etale_of_forall_dualNumber_eq_comp |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_schemeHomOverComp_frob_eq_of_dualNumber.lean | f24b1090c186432298d913e9307ee0ba757ad9ce | S5 theorem wrapper: ModularCurve_DRModelPackageLevel_schemeHomOverComp_frob_eq_of_dualNumber |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_schemeHomOverComp_frob_eq_of_dualNumber.lean | 99f41f8cc5c0e8eba82eac76932837c2a6e0658f | S5 solution module: ModularCurve_DRModelPackageLevel_schemeHomOverComp_frob_eq_of_dualNumber |
| Theorems/Thm_ModularCurve_IgusaScheme_isProper_igusaTo.lean | 769788392a600e235a6c8818046fb54622671ea8 | S5 theorem wrapper: ModularCurve_IgusaScheme_isProper_igusaTo |
| P2M/Sol/S_ModularCurve_IgusaScheme_isProper_igusaTo.lean | 806faa58fff112137e5113a5b2b24e5aff7fa9e1 | S5 solution module: ModularCurve_IgusaScheme_isProper_igusaTo |
| Theorems/Thm_ModularCurve_IgusaScheme_finiteType_chartAlgFin_and_chartAlgInf.lean | b2954b781738d4f8cd17c2090641e583efa58475 | S5 theorem wrapper: ModularCurve_IgusaScheme_finiteType_chartAlgFin_and_chartAlgInf |
| P2M/Sol/S_ModularCurve_IgusaScheme_finiteType_chartAlgFin_and_chartAlgInf.lean | eee63c45e2f9bb1b59550ed52d138a992668baf7 | S5 solution module: ModularCurve_IgusaScheme_finiteType_chartAlgFin_and_chartAlgInf |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_fibreRestrictAlong_normHom_eq_lift_abq_comp_ribetMatrix.lean | acbcb3df87c5f963762673ee81aaee32d85da2ce | S5 theorem wrapper: ModularCurve_DRModelPackageLevel_fibreRestrictAlong_normHom_eq_lift_abq_comp_ribetMatrix |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_fibreRestrictAlong_normHom_eq_lift_abq_comp_ribetMatrix.lean | 938611460190d967c665de518d5bb6eb2f48e605 | S5 solution module: ModularCurve_DRModelPackageLevel_fibreRestrictAlong_normHom_eq_lift_abq_comp_ribetMatrix |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_iso_normModule_tensor_normModule_of_isClosedImmersion.lean | 75bd0efd1b2d31e9757fc6c27d6e01486e59197d | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_nonempty_normModule_iso_normModule_tensor_normModule_of_isClosedImmersion |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_iso_normModule_tensor_normModule_of_isClosedImmersion.lean | 34117f378698532ce98e52b1b7c3974495e2fe64 | S5 solution module: AlgebraicGeometry_Scheme_Modules_nonempty_normModule_iso_normModule_tensor_normModule_of_isClosedImmersion |
| Theorems/Thm_AlgebraicGeometry_IsClosedImmersion_app_injective_and_exists_of_app_pullback_eq_of_isReduced.lean | a11f1833dfa433c7b377e2584bebd4880c47e95f | S5 theorem wrapper: AlgebraicGeometry_IsClosedImmersion_app_injective_and_exists_of_app_pullback_eq_of_isReduced |
| P2M/Sol/S_AlgebraicGeometry_IsClosedImmersion_app_injective_and_exists_of_app_pullback_eq_of_isReduced.lean | 6764d038633855343e9d51aab2dddfa1402341e8 | S5 solution module: AlgebraicGeometry_IsClosedImmersion_app_injective_and_exists_of_app_pullback_eq_of_isReduced |
| Theorems/Thm_ModularCurve_IgusaScheme_isIntegral_pullback_igusaTo_of_charP.lean | 1478e1b778381435dde694070d99a0102ca946e4 | S5 theorem wrapper: ModularCurve_IgusaScheme_isIntegral_pullback_igusaTo_of_charP |
| P2M/Sol/S_ModularCurve_IgusaScheme_isIntegral_pullback_igusaTo_of_charP.lean | 84eed91ab2b0f2dd6a7effdca548b1206a6b33e1 | S5 solution module: ModularCurve_IgusaScheme_isIntegral_pullback_igusaTo_of_charP |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_exteriorPower_one_iso_id.lean | 72437834e0cf37778a67247bcabcd44384fc51e1 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_nonempty_exteriorPower_one_iso_id |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_exteriorPower_one_iso_id.lean | 0eca481d780083679f43dde0a989fed64777142c | S5 solution module: AlgebraicGeometry_Scheme_Modules_nonempty_exteriorPower_one_iso_id |
| Theorems/Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_nonempty_pullbackAlong_mul_iso.lean | 45508bbb38eac281a2ac787b37751f5169813f5d | S5 theorem wrapper: AlgebraicGeometry_RelPicard_RepresentsRelSubPic_nonempty_pullbackAlong_mul_iso |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_nonempty_pullbackAlong_mul_iso.lean | fbca45d3b8b07b5603670d979376d30bb765ea52 | S5 solution module: AlgebraicGeometry_RelPicard_RepresentsRelSubPic_nonempty_pullbackAlong_mul_iso |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_pullback_normModule_iso.lean | 1d1ca823afb61b5f2da36c878d60f8e9a279628e | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_nonempty_pullback_normModule_iso |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_pullback_normModule_iso.lean | 182e224065692ac87875129736742983afb83d22 | S5 solution module: AlgebraicGeometry_Scheme_Modules_nonempty_pullback_normModule_iso |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_normModule.lean | 065d86eb7a7c52f8136d0e89877ab8f7f79317ba | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsInvertible_normModule |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_normModule.lean | 0b25704a041804caa77634776f6a28415341ca09 | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsInvertible_normModule |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_pullback_rigidify_iso.lean | fc5ab91b00cff0ad686429dce881382104396952 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_pullback_rigidify_iso |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_pullback_rigidify_iso.lean | 9daa94c2837885d015d893f3f414a510df6902ad | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_pullback_rigidify_iso |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_iso_tensorUnit_of_field.lean | 904e9b5324b3096d17146c25dc34ee2b8dac7d68 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_iso_tensorUnit_of_field |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_iso_tensorUnit_of_field.lean | 2012f9101711def39ff896948b91d074b0d9e54b | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_iso_tensorUnit_of_field |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_dual.lean | 60aab48a26eb42827c18600352cc95b5cbf12527 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsInvertible_dual |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_dual.lean | 7f0bc70b837f0e72eb76a4a12091175bdbaa58d0 | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsInvertible_dual |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_tensor.lean | 4917d0b1db51f8a82e847a6c651e8161ae7f63b5 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsInvertible_tensor |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_tensor.lean | 333086341a21c12183e6b06ff9a253c707486764 | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsInvertible_tensor |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_iso_app_eq_of_isFrameOn_of_eq_smul.lean | 8336c5e8274a89d113cbd26cca0dba2281ff0001 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_exists_iso_app_eq_of_isFrameOn_of_eq_smul |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_iso_app_eq_of_isFrameOn_of_eq_smul.lean | f912b5ef9009b40d3e0532e18305c233f81eddc9 | S5 solution module: AlgebraicGeometry_Scheme_Modules_exists_iso_app_eq_of_isFrameOn_of_eq_smul |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_normModule_frameKit_of_isClosedImmersion.lean | 2e9a1a92459adfd33e6fab52017b316818a17f1d | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_exists_normModule_frameKit_of_isClosedImmersion |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_normModule_frameKit_of_isClosedImmersion.lean | de88339ea1e40fb99614c34eb749bd6139a5584b | S5 solution module: AlgebraicGeometry_Scheme_Modules_exists_normModule_frameKit_of_isClosedImmersion |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_pullback_det_iso_det_pullback.lean | 570a3de868389ab634473c5a686a3dce3ed8143c | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_nonempty_pullback_det_iso_det_pullback |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_pullback_det_iso_det_pullback.lean | 3549610efaf23503b8b7ff911b351d263d62fe81 | S5 solution module: AlgebraicGeometry_Scheme_Modules_nonempty_pullback_det_iso_det_pullback |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_pullback_dual.lean | 21e2f7610aaaeaa7ae4ac6868f03722f066e7bad | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsInvertible_pullback_dual |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_pullback_dual.lean | 019503dc809f1761655d5b4bb4f1fe3ce0b6d5c4 | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsInvertible_pullback_dual |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isIso_baseChangeHom_of_isAffineHom.lean | 4f63cf72c16498932010c30c9ca76ba80cb09253 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isIso_baseChangeHom_of_isAffineHom |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isIso_baseChangeHom_of_isAffineHom.lean | aa93cbada658f65a782f4293bf00d3463af28d24 | S5 solution module: AlgebraicGeometry_Scheme_Modules_isIso_baseChangeHom_of_isAffineHom |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_nonempty_pullback_preimage_iso_tensorUnit_of_isFinite.lean | 279e138ce37343fe32c8f67199dd6a8c7e03ef19 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_nonempty_pullback_preimage_iso_tensorUnit_of_isFinite |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_nonempty_pullback_preimage_iso_tensorUnit_of_isFinite.lean | 3612e99d8b497dd4b31ba655ecac1aed69ddc2cf | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_nonempty_pullback_preimage_iso_tensorUnit_of_isFinite |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_pushforward_of_isFinite_of_flat_of_locallyTrivialOver.lean | 4079fb67f5041fe6dec8fe105d02068b4d2a5033 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_pushforward_of_isFinite_of_flat_of_locallyTrivialOver |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_pushforward_of_isFinite_of_flat_of_locallyTrivialOver.lean | 536d0d907cf1310ea5974e2152595466322bcdb9 | S5 solution module: AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_pushforward_of_isFinite_of_flat_of_locallyTrivialOver |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isInvertible_det_of_isLocallyFreeOfRank.lean | 9ff65c2f65e098fe974f96581dbd8530a294a365 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isInvertible_det_of_isLocallyFreeOfRank |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isInvertible_det_of_isLocallyFreeOfRank.lean | f2ea83a5172a9b20d0bc0ec49a2a3008d2dccd63 | S5 solution module: AlgebraicGeometry_Scheme_Modules_isInvertible_det_of_isLocallyFreeOfRank |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_tensorSections.lean | e1b765cec10d622c67ae180346eb00d6fd3bb558 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsFrameOn_tensorSections |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_tensorSections.lean | 227face81705ddd1aa48dad9f870602a2927b189 | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsFrameOn_tensorSections |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_of_pullback_iso_unit.lean | 0ebb8f65136d99576d946b2c7f74c97cf0d62476 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_of_pullback_iso_unit |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_of_pullback_iso_unit.lean | 2595127844421eafd474b7bc1a53542a34d59c4a | S5 solution module: AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_of_pullback_iso_unit |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_existsUnique_ihomEval_eq.lean | a1571ffe71dc006f1298d98bf3c716bcb192dfe7 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsFrameOn_existsUnique_ihomEval_eq |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_existsUnique_ihomEval_eq.lean | 7de15a9201f442c83da12924c3c69ef64a635be9 | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsFrameOn_existsUnique_ihomEval_eq |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isIso_of_isFrameOn_of_iSup_eq_top.lean | 6ab82c212d996a3476c9d17f6d2408684476b01d | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isIso_of_isFrameOn_of_iSup_eq_top |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isIso_of_isFrameOn_of_iSup_eq_top.lean | 3e5770c2c9c668ed30804a0af76c5313fbab4bab | S5 solution module: AlgebraicGeometry_Scheme_Modules_isIso_of_isFrameOn_of_iSup_eq_top |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_exists_basis.lean | c7edd082c244940cd3c2ec1886f6642880fc13bc | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_exists_basis |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_exists_basis.lean | c2fba7d4aa057a541fc4f56b68d3979aaf49403c | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_exists_basis |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_nonempty_pullback_iso_unit.lean | 99cc33d4f7c9cac3485373dd6ad925dc0a516761 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsFrameOn_nonempty_pullback_iso_unit |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_nonempty_pullback_iso_unit.lean | 461d760fc64f72861b61a138ac3072de2153fc34 | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsFrameOn_nonempty_pullback_iso_unit |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_isFrameOn.lean | aafdc3c0e1c655ec72a104c55f9d67c5d751ec7a | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_isFrameOn |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_isFrameOn.lean | c917f2cedae2c1ac9996d11588b4902012aa411e | S5 solution module: AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_isFrameOn |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_locallyTrivial.lean | f376f197ba62576eba9fba91f7d0b03528680e9c | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_locallyTrivial |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_locallyTrivial.lean | 67d919dc8623745baa93ad6ae17db8119fd76c62 | S5 solution module: AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_locallyTrivial |
| Theorems/Thm_AlgebraicGeometry_Scheme_TwoAffineOpenCover_sectionsOf_isInvertible_projective_finite_finrank.lean | 55805f88f4b8ab1697f72a1f63c9890f50b2823e | S5 theorem wrapper: AlgebraicGeometry_Scheme_TwoAffineOpenCover_sectionsOf_isInvertible_projective_finite_finrank |
| P2M/Sol/S_AlgebraicGeometry_Scheme_TwoAffineOpenCover_sectionsOf_isInvertible_projective_finite_finrank.lean | 37e19acb70b4643fa5f5bc5477e8a0078f6a6c04 | S5 solution module: AlgebraicGeometry_Scheme_TwoAffineOpenCover_sectionsOf_isInvertible_projective_finite_finrank |
| Theorems/Thm_Module_Invertible_of_projective_of_forall_finrank_eq_one.lean | 0693695bd0388d6fde1b045dfc5cee8081eccf2b | S5 theorem wrapper: Module_Invertible_of_projective_of_forall_finrank_eq_one |
| P2M/Sol/S_Module_Invertible_of_projective_of_forall_finrank_eq_one.lean | 98a82afbd54131cad701a2bc7844741c5af6247c | S5 solution module: Module_Invertible_of_projective_of_forall_finrank_eq_one |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_pushforward_of_forall_exists_isPullback.lean | fae711320c8eed3554b38dca702eaf0e67f1bf76 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_pushforward_of_forall_exists_isPullback |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_pushforward_of_forall_exists_isPullback.lean | 4fe82c2e4ac19b9759c22f83aab860c69e123628 | S5 solution module: AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_pushforward_of_forall_exists_isPullback |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_pushforward_of_locallyTrivial.lean | 986bf3902c8d3d3e582ad5557e250fcf54aeab3d | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_pushforward_of_locallyTrivial |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_pushforward_of_locallyTrivial.lean | 8ae85a56568cbd8f71c0f86802b50f1a400d095c | S5 solution module: AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_pushforward_of_locallyTrivial |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_tilde.lean | 226fcaf8e67f863f9b299eaca97fe0f25b1b07d4 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_tilde |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_tilde.lean | e01e22a8522a29fea51eb09e797f6558dbfd1bbf | S5 solution module: AlgebraicGeometry_Scheme_Modules_isLocallyFreeOfRank_tilde |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_pullback_exteriorPower_iso_exteriorPower_pullback.lean | 52cba9ee0743b6b06583b71a7f6a19f4086dea02 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_nonempty_pullback_exteriorPower_iso_exteriorPower_pullback |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_pullback_exteriorPower_iso_exteriorPower_pullback.lean | e47bb3daecab8d7662c8a2b338e40471f9e18e79 | S5 solution module: AlgebraicGeometry_Scheme_Modules_nonempty_pullback_exteriorPower_iso_exteriorPower_pullback |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_exteriorPower_free_iso_unit.lean | c596773c951dd8b95e071a34a6c0359ac1521416 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_nonempty_exteriorPower_free_iso_unit |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_exteriorPower_free_iso_unit.lean | d852f6d382d37bac83479ae421e9921ee5afe203 | S5 solution module: AlgebraicGeometry_Scheme_Modules_nonempty_exteriorPower_free_iso_unit |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_iff_isLocalizedModule.lean | d9a800cd53bf7c8a522e6b0296727078f6a5c8d2 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_iff_isLocalizedModule |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_iff_isLocalizedModule.lean | b151d1ed425c599bcb3727c47041b15f2cf30cb9 | S5 solution module: AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_iff_isLocalizedModule |
| Theorems/Thm_TwoChartCech_Mumford_projective_ker_of_fibre_surjective.lean | 86aa131746e07c0000c6ce332a5f9f9ef6d58d04 | S5 theorem wrapper: TwoChartCech_Mumford_projective_ker_of_fibre_surjective |
| P2M/Sol/S_TwoChartCech_Mumford_projective_ker_of_fibre_surjective.lean | 0f398dbbec3c1f041158da5b7636d37386f8ee42 | S5 solution module: TwoChartCech_Mumford_projective_ker_of_fibre_surjective |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_rankAtStalk_sections_eq_one_of_locallyTrivial.lean | bd4a70bb946f47b4ab00a1c35dfbcaccb62d9e0b | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_rankAtStalk_sections_eq_one_of_locallyTrivial |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_rankAtStalk_sections_eq_one_of_locallyTrivial.lean | f735af8821aa025d8a5e76f515e7994495f60c6a | S5 solution module: AlgebraicGeometry_Scheme_Modules_rankAtStalk_sections_eq_one_of_locallyTrivial |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_finite_basicOpen_cover.lean | f0213d1f3ca26e88c1f26ad214bc421ab5b7dd26 | S5 theorem wrapper: AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_finite_basicOpen_cover |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_finite_basicOpen_cover.lean | f89ccccdb7b96423a1900d9f1e13e1c400cdd908 | S5 solution module: AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_finite_basicOpen_cover |
| Theorems/Thm_Module_finitePresentation_of_rankAtStalk_eq.lean | 03b485a05922114c98957edaeb408a1959b11f64 | S5 theorem wrapper: Module_finitePresentation_of_rankAtStalk_eq |
| P2M/Sol/S_Module_finitePresentation_of_rankAtStalk_eq.lean | ef3a50d4923375cbbd6a424619ad28aee4388e1d | S5 solution module: Module_finitePresentation_of_rankAtStalk_eq |
| Theorems/Thm_Module_finrank_baseChange_eq_one_of_rankAtStalk_eq_one.lean | bb92134e3d9b0e80478ccc790618d04d9290a6d4 | S5 theorem wrapper: Module_finrank_baseChange_eq_one_of_rankAtStalk_eq_one |
| P2M/Sol/S_Module_finrank_baseChange_eq_one_of_rankAtStalk_eq_one.lean | 138aa2498209f1d37c53744bf00f169f2c86954a | S5 solution module: Module_finrank_baseChange_eq_one_of_rankAtStalk_eq_one |
| Theorems/Thm_PresheafOfModules_isMonoidal_inverseImage_W_toPresheaf.lean | 06c7a33b00c3f4dec7da8f50b44861bc03955723 | S5 theorem wrapper: PresheafOfModules_isMonoidal_inverseImage_W_toPresheaf |
| P2M/Sol/S_PresheafOfModules_isMonoidal_inverseImage_W_toPresheaf.lean | d4a2044614cd1f4cfaf8afe5c59bdc698b00bc50 | S5 solution module: PresheafOfModules_isMonoidal_inverseImage_W_toPresheaf |
| Theorems/Thm_PresheafOfModules_isSheaf_ihomObj.lean | 88ebc276ca087e1146239a2d0b6094575ab0e71f | S5 theorem wrapper: PresheafOfModules_isSheaf_ihomObj |
| P2M/Sol/S_PresheafOfModules_isSheaf_ihomObj.lean | 18892a7ae90825fc1e37282d255cb9675a1047fb | S5 solution module: PresheafOfModules_isSheaf_ihomObj |
| Definitions/Def_PresheafOfModules_InternalHom.lean | 01f53078eeb6e18fe390d9f5907a443e8de710aa | S5 supporting definition: Def_PresheafOfModules_InternalHom.lean |
| Definitions/Def_PresheafOfModules_PullbackMonoidal.lean | 717c291bc14a0503044137e833f62ad1e0d9a443 | S5 supporting definition: Def_PresheafOfModules_PullbackMonoidal.lean |
| Definitions/Def_AlgebraicGeometry_ModulesTensorPow.lean | 8e349d1fb3afa03a91bd271e6fc18e280d795740 | S5 supporting definition: Def_AlgebraicGeometry_ModulesTensorPow.lean |
| Definitions/Def_AlgebraicGeometry_ModulesSectionsTensor.lean | b8bca2121579625bb6b374ca59c43785c51a8c7f | S5 supporting definition: Def_AlgebraicGeometry_ModulesSectionsTensor.lean |
| Definitions/Def_AlgebraicGeometry_ModulesIhomSections.lean | e7dba5500e51dfe7bc296ce878894d5b8437af13 | S5 supporting definition: Def_AlgebraicGeometry_ModulesIhomSections.lean |
| Definitions/Def_AlgebraicGeometry_ModulesDet.lean | 7b27ea33b176eb2fb41789c6636758cdfb2dfb89 | S5 supporting definition: Def_AlgebraicGeometry_ModulesDet.lean |
| Definitions/Def_AlgebraicGeometry_ModulesLocallyFreeOfRank.lean | 8f5dfdfb70bcebc229df5fafc673d41da15ba200 | S5 supporting definition: Def_AlgebraicGeometry_ModulesLocallyFreeOfRank.lean |
| Definitions/Def_AlgebraicGeometry_ModulesPullbackLocalSection.lean | 90abe59a47b487ce11c5e8e7efac2f097c9cfa44 | S5 supporting definition: Def_AlgebraicGeometry_ModulesPullbackLocalSection.lean |
| Definitions/Def_AlgebraicGeometry_ModulesBaseChangeHom.lean | d9335da1d84435895aa69f2b82b9819d5bfa7cd5 | S5 supporting definition: Def_AlgebraicGeometry_ModulesBaseChangeHom.lean |
| Definitions/Def_AlgebraicGeometry_ModulesPullbackMonoidal.lean | a59f2450a96a8836cca3d485c6eac512bce2e0fb | S5 supporting definition: Def_AlgebraicGeometry_ModulesPullbackMonoidal.lean |
| Definitions/Def_AlgebraicGeometry_ModulesTildePullback.lean | 4ea8baf65a02118540ed3614c4ee579e82dd2385 | S5 supporting definition: Def_AlgebraicGeometry_ModulesTildePullback.lean |
| Definitions/Def_AlgebraicGeometry_ModulesPushforwardRestrict.lean | da977e135ba81e6fb7ac366db1857e7bd9a2fa36 | S5 supporting definition: Def_AlgebraicGeometry_ModulesPushforwardRestrict.lean |
| Definitions/Def_AlgebraicGeometry_ModulesRestrictOpen.lean | 13c754459bbe58aa5bbe5e7b73c65685b37a20b9 | S5 supporting definition: Def_AlgebraicGeometry_ModulesRestrictOpen.lean |
| Definitions/Def_AlgebraicGeometry_TwoChartCechSectionsOf.lean | 74c44a58f38e230ad3f663cd7189397cc1b8d040 | S5 supporting definition: Def_AlgebraicGeometry_TwoChartCechSectionsOf.lean |
| Definitions/Def_AlgebraicGeometry_TwoChartCech.lean | 519f4254f434b9387ff8941b5d2c8e28534938c8 | S5 supporting definition: Def_AlgebraicGeometry_TwoChartCech.lean |
| Definitions/Def_AlgebraicGeometry_MumfordTruncation.lean | 526264ccbea4e43d2f3524ed54c578588ce0d6ed | S5 supporting definition: Def_AlgebraicGeometry_MumfordTruncation.lean |
| Definitions/Def_AlgebraicGeometry_ModulesTensorPowV2.lean | e7994b3eda16c160ed05ffdc5114927992660959 | S5 supporting definition: Def_AlgebraicGeometry_ModulesTensorPowV2.lean |
| Definitions/Def_PresheafOfModules_ExteriorPower.lean | 01739614d64dc080865bb002f8dcc9bfc87095d6 | S5 supporting definition: Def_PresheafOfModules_ExteriorPower.lean |
| Definitions/Def_SheafOfModules_MonoidalV2.lean | e92ef70d42a8dd4edf71668390e0142b9bce55a9 | S5 supporting definition: Def_SheafOfModules_MonoidalV2.lean |

## 19. File-level pins for the S5 recursive Picard/norm-module and Frobenius audit

| Path | Blob SHA | Role |
|---|---|---|
| Definitions/Def_AlgebraicCurve_PlaceEvaluationAlgebra.lean | aa44f6203a900f27a98f30a6962615d289b3f61a | S5 recursive Picard/norm-module supporting definition: Def_AlgebraicCurve_PlaceEvaluationAlgebra |
| Definitions/Def_AlgebraicGeometry_RelSubPicGroup.lean | 51495f8b31c4fc7939dba84efd8ec265c893c2ef | S5 recursive Picard/norm-module supporting definition: Def_AlgebraicGeometry_RelSubPicGroup |
| Definitions/Def_AlgebraicGeometry_RigidifiedLineBundleOfInvertible.lean | b8c0ab994d1f97f51fae96b82e84d2788d6785c4 | S5 recursive Picard/norm-module supporting definition: Def_AlgebraicGeometry_RigidifiedLineBundleOfInvertible |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_FibrewiseAlgEquivZero_ofInvertible_normModule_curveChange.lean | 00cb1ed2168c717db24cd3a0a9cccd21b26883a9 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_RelPicard_FibrewiseAlgEquivZero_ofInvertible_normModule_curveChange (proof module) |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_isPullback_baseChangeSnd_curveChange.lean | c31bbe6a3723983bd397137825ce2db9a5b6635a | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_RelPicard_isPullback_baseChangeSnd_curveChange (proof module) |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_relativeGroupLaw_baseChange_eq.lean | 253cab620c96cbccc773f1e8c6c9a7c677c5881c | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_RelPicard_relativeGroupLaw_baseChange_eq (proof module) |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_comp_mul_eq_mul_comp_of_classifies_rigidify_normModule.lean | 393bc980032e871be209a38600f787d433623426 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_comp_mul_eq_mul_comp_of_classifies_rigidify_normModule (proof module) |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_comp_mul_eq_mul_comp_of_transform.lean | b4313e891761ed71e995f56c056c6297187a8751 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_comp_mul_eq_mul_comp_of_transform (proof module) |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_existsUnique_hom_of_transform.lean | d171052dcc245d1d7f761559cada5929384f3a01 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_existsUnique_hom_of_transform (proof module) |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_mul_comp_eq_of_classifies_rigidify_normModule_of_ofPoint.lean | 1a9324a4f08f5e9a00bd2a96267bb707586d3774 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_mul_comp_eq_of_classifies_rigidify_normModule_of_ofPoint (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_finrank_pullbackMap_of_comp_eq.lean | 899dd5d5061e20b1df2b4aa2b9967d0da16f0b16 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Hom_finrank_pullbackMap_of_comp_eq (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_finite_sections_of_locallyTrivial.lean | 711ad95d0be9297bf2599f28f4964d423fb0eff7 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Modules_finite_sections_of_locallyTrivial (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_finrank_baseChange_sections_eq_one_of_locallyTrivial.lean | 697f4840375bba3e8d12af1bde9e6b017e362ddf | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Modules_finrank_baseChange_sections_eq_one_of_locallyTrivial (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_of_forall_exists_opens.lean | 60ab67b7df62977b2053a529cfc6dd996d0b1b34 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_of_forall_exists_opens (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_of_iso.lean | f7dd860a1c2fbae83bf5fd22a5d61faf0e36f352 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_of_iso (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_pullback.lean | 62b8708b20509d2cddbc6061dea8d738e7227065 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_pullback (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_tensor_iso.lean | 53bd0df330c42a42b325cd39389d6f0febb22a22 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_tensor_iso (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_unit_iso.lean | b9a54bcf326a1499f066edde765dfc0c88c40e04 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_unit_iso (proof module) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_projective_sections_of_locallyTrivial.lean | 4c929e806e66c092977177766c6a2d65a167aa88 | S5 recursive Picard/norm-module dependency: S_AlgebraicGeometry_Scheme_Modules_projective_sections_of_locallyTrivial (proof module) |
| P2M/Sol/S_CategoryTheory_IsPullback_fst_pullbackMap_of_comp_eq.lean | e534f282465edfe3d4bc49b67cf229e2242e0f6b | S5 recursive Picard/norm-module dependency: S_CategoryTheory_IsPullback_fst_pullbackMap_of_comp_eq (proof module) |
| Theorems/Thm_AlgebraicGeometry_RelPicard_FibrewiseAlgEquivZero_ofInvertible_normModule_curveChange.lean | 0bf41bba65c8d782b2fed3a7abe2f0f010015d15 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_RelPicard_FibrewiseAlgEquivZero_ofInvertible_normModule_curveChange (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_RelPicard_isPullback_baseChangeSnd_curveChange.lean | 2a62a3f3c18fb4f543cdf6a45c9cdc639bd9a964 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_RelPicard_isPullback_baseChangeSnd_curveChange (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_RelPicard_relativeGroupLaw_baseChange_eq.lean | 9e50b5a717f026dab36e0aee7031de81cf0148cf | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_RelPicard_relativeGroupLaw_baseChange_eq (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_comp_mul_eq_mul_comp_of_classifies_rigidify_normModule.lean | 02d61c18642453da58efbc493f32ac010e325c29 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_comp_mul_eq_mul_comp_of_classifies_rigidify_normModule (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_comp_mul_eq_mul_comp_of_transform.lean | dec9a72caeeadabbdd4fb703314c260959efc953 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_comp_mul_eq_mul_comp_of_transform (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_existsUnique_hom_of_transform.lean | 045b2c19dacce64c35a91a41bee096704d9c5279 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_existsUnique_hom_of_transform (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_mul_comp_eq_of_classifies_rigidify_normModule_of_ofPoint.lean | 2f8dbe7b3126a715cb85de96c1a3c2dae93a1c7e | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_mul_comp_eq_of_classifies_rigidify_normModule_of_ofPoint (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_finrank_pullbackMap_of_comp_eq.lean | aa677bd5ed2dd7f5f4cc14c2ee1c11645ab0dfe9 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Hom_finrank_pullbackMap_of_comp_eq (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_finite_sections_of_locallyTrivial.lean | 1375410deab1271803213280fa1e2d4076830666 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Modules_finite_sections_of_locallyTrivial (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_finrank_baseChange_sections_eq_one_of_locallyTrivial.lean | ead6ad699e2c7cd62a0b6dbdc06b03838dc77ecc | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Modules_finrank_baseChange_sections_eq_one_of_locallyTrivial (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_of_forall_exists_opens.lean | 8006544530662a0e3e51ed7aab0daa9328cdeb41 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_of_forall_exists_opens (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_of_iso.lean | 2042f76897d4b663f12b1e7139a8973e53627866 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_of_iso (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_pullback.lean | 573228f1a41bb41056a1ca7777c430ec5ea6e635 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Modules_IsLocallyFreeOfRank_pullback (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_tensor_iso.lean | 47aa80010e0c73d44834f2f73884b9ea92b58c1e | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_tensor_iso (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_unit_iso.lean | 606e01efb852c2a5ddf9b23c206f1ae2fd875e44 | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Modules_nonempty_normModule_unit_iso (theorem wrapper) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_projective_sections_of_locallyTrivial.lean | bd969db2a04849c21c1470bbda9b051df998b4fb | S5 recursive Picard/norm-module dependency: Thm_AlgebraicGeometry_Scheme_Modules_projective_sections_of_locallyTrivial (theorem wrapper) |
| Theorems/Thm_CategoryTheory_IsPullback_fst_pullbackMap_of_comp_eq.lean | 7e5ec3c197aa421abc81fafd5ed03d79b21c6209 | S5 recursive Picard/norm-module dependency: Thm_CategoryTheory_IsPullback_fst_pullbackMap_of_comp_eq (theorem wrapper) |

## 20. File-level pins for the S5 Igusa chart properness and smoothness audit

| Path | Blob SHA | Role |
|---|---|---|
| P2M/Sol/S_AlgebraicGeometry_SmoothOfRelativeDimension_of_forall_isRegularLocalRing_of_isAlgClosed.lean | 3a2abf7d2ebc85a16f1aff3448fc2d4e7f0d5302 | S5 Igusa chart/properness/smoothness dependency: S_AlgebraicGeometry_SmoothOfRelativeDimension_of_forall_isRegularLocalRing_of_isAlgClosed (proof module) |
| P2M/Sol/S_GaloisRep_isFractionRing_ratLocalizedAt.lean | be2727b375e71dba25bd7fe2a1870524e21fe27b | S5 Igusa chart/properness/smoothness dependency: S_GaloisRep_isFractionRing_ratLocalizedAt (proof module) |
| P2M/Sol/S_GaloisRep_isLocalization_ratLocalizedAt.lean | 96aa63f420105cda97807efe6f78af6fa5f208c4 | S5 Igusa chart/properness/smoothness dependency: S_GaloisRep_isLocalization_ratLocalizedAt (proof module) |
| P2M/Sol/S_GaloisRep_isPrincipalIdealRing_ratLocalizedAt.lean | 14f1591c170adbfcbd3614b04773e3d1c80773a6 | S5 Igusa chart/properness/smoothness dependency: S_GaloisRep_isPrincipalIdealRing_ratLocalizedAt (proof module) |
| P2M/Sol/S_IsIntegrallyClosed_isRegularLocalRing_localization_atPrime_of_ringKrullDim_eq_one.lean | d8491f0902189024f1fc0d0ee57858f448b1ccd7 | S5 Igusa chart/properness/smoothness dependency: S_IsIntegrallyClosed_isRegularLocalRing_localization_atPrime_of_ringKrullDim_eq_one (proof module) |
| P2M/Sol/S_IsRegularLocalRing_localization_atPrime_tensor_of_isAlgClosed.lean | c2bc8479d77fc8fe151432ef02f031920a8eb3d4 | S5 Igusa chart/properness/smoothness dependency: S_IsRegularLocalRing_localization_atPrime_tensor_of_isAlgClosed (proof module) |
| P2M/Sol/S_ModularCurve_finiteDimensional_adjoin_jFull_modularFunctionFieldFull.lean | 29147b52ae6dfed77021892fee9c0d5a95d8a53d | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_finiteDimensional_adjoin_jFull_modularFunctionFieldFull (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing.lean | 1254016f2c6d63cad8cf8a79bb4ca620d48da274 | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_geometricallyConnected_pullback_snd_igusaTo_of_not_dvd.lean | b5a4391f07603bd6daf33f4609f5add649086b5d | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_geometricallyConnected_pullback_snd_igusaTo_of_not_dvd (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_geometricallyConnected_pullback_snd_igusaTo.lean | 7dc2a203264c6f210e976b9c36d2c33ef49e8f6d | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_geometricallyConnected_pullback_snd_igusaTo (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_isIntegral_pullback_igusaTo_of_charZero.lean | b6a5198a09401c7bb5d55d866b54eacecc785ac1 | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_isIntegral_pullback_igusaTo_of_charZero (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_isRegularLocalRing_localization_chartAlgFin_tensor.lean | 76f9f2ca002393ca27fbaf8eb7f782b4679ba0e6 | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_isRegularLocalRing_localization_chartAlgFin_tensor (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_isRegularLocalRing_localization_chartAlgInf_tensor.lean | 09266b32245a68875dbc89583f18e439eb0cd5ea | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_isRegularLocalRing_localization_chartAlgInf_tensor (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_ringKrullDim_localization_chartAlgFin_tensor.lean | 1e3b77452f5ab3ec5d7c803011a7e5ad67ee15d6 | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_ringKrullDim_localization_chartAlgFin_tensor (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_ringKrullDim_localization_chartAlgInf_tensor.lean | 59569be535a2dcfcdc41bbdb3a3bb0ff94ee9538 | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_ringKrullDim_localization_chartAlgInf_tensor (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_chartFin_residue.lean | 5e2a339b228e286ac096bf2870d2cf6a3576f63e | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_chartFin_residue (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_chartInf_residue.lean | 565cb6f54a3382261081478ce1c2c0374cfc0324 | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_chartInf_residue (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_of_chartFin_of_chartInf.lean | 96dd782ee9249f04bdb1adf323647adcccbdbd52 | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_of_chartFin_of_chartInf (proof module) |
| P2M/Sol/S_ModularCurve_transcendental_jq.lean | 89912dca08f6d4fa45fc1d598314e6ca4f5b4e75 | S5 Igusa chart/properness/smoothness dependency: S_ModularCurve_transcendental_jq (proof module) |
| P2M/Sol/S_ValuationSubring_exists_liesOverPrime_algebraicClosure_rat.lean | 46557c6defa69efd6302da464bb0fae1bcebc097 | S5 Igusa chart/properness/smoothness dependency: S_ValuationSubring_exists_liesOverPrime_algebraicClosure_rat (proof module) |
| P2M/Sol/S_ValuationSubring_isAlgClosed_residueField.lean | a49772595181d139d48c2c6329bbb1fe4798a9df | S5 Igusa chart/properness/smoothness dependency: S_ValuationSubring_isAlgClosed_residueField (proof module) |
| P2M/Sol/S_ValuationSubring_nonempty_residueField_ringEquiv_algebraicClosure_zmod_of_liesOverPrime.lean | 0e9c53e10500cd40ed5428a1fd442ea40f2330af | S5 Igusa chart/properness/smoothness dependency: S_ValuationSubring_nonempty_residueField_ringEquiv_algebraicClosure_zmod_of_liesOverPrime (proof module) |
| P2M/Sol/S_ValuationSubring_residueField_charP_of_liesOverPrime.lean | b6a52bdf94662bdc06cf3627baba7dece5bdc017 | S5 Igusa chart/properness/smoothness dependency: S_ValuationSubring_residueField_charP_of_liesOverPrime (proof module) |
| Theorems/Thm_AlgebraicGeometry_SmoothOfRelativeDimension_of_forall_isRegularLocalRing_of_isAlgClosed.lean | 3444b84f62a87d93240af52c588d941f21580520 | S5 Igusa chart/properness/smoothness dependency: Thm_AlgebraicGeometry_SmoothOfRelativeDimension_of_forall_isRegularLocalRing_of_isAlgClosed (theorem wrapper) |
| Theorems/Thm_GaloisRep_isFractionRing_ratLocalizedAt.lean | 0ab7a785bd55dd2a65bb61a3b7d125d508199f51 | S5 Igusa chart/properness/smoothness dependency: Thm_GaloisRep_isFractionRing_ratLocalizedAt (theorem wrapper) |
| Theorems/Thm_GaloisRep_isLocalization_ratLocalizedAt.lean | 3849d715a020cf279e44597eb5b1e7d6698c4378 | S5 Igusa chart/properness/smoothness dependency: Thm_GaloisRep_isLocalization_ratLocalizedAt (theorem wrapper) |
| Theorems/Thm_GaloisRep_isPrincipalIdealRing_ratLocalizedAt.lean | ba2a15fab2e4a1109222c1d6a423f330a1ea0f8b | S5 Igusa chart/properness/smoothness dependency: Thm_GaloisRep_isPrincipalIdealRing_ratLocalizedAt (theorem wrapper) |
| Theorems/Thm_IsIntegrallyClosed_isRegularLocalRing_localization_atPrime_of_ringKrullDim_eq_one.lean | b901b53f5d8e35ee2b96227a45b1a17a814403ee | S5 Igusa chart/properness/smoothness dependency: Thm_IsIntegrallyClosed_isRegularLocalRing_localization_atPrime_of_ringKrullDim_eq_one (theorem wrapper) |
| Theorems/Thm_IsRegularLocalRing_localization_atPrime_tensor_of_isAlgClosed.lean | f0bcda250b12916cc10679bec95718e0a15761b6 | S5 Igusa chart/properness/smoothness dependency: Thm_IsRegularLocalRing_localization_atPrime_tensor_of_isAlgClosed (theorem wrapper) |
| Theorems/Thm_ModularCurve_finiteDimensional_adjoin_jFull_modularFunctionFieldFull.lean | 8961e0574ca09948dd0d27687f77725e406584ef | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_finiteDimensional_adjoin_jFull_modularFunctionFieldFull (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing.lean | 136d39bb86c07a93a03c379eabac96f7dcb8eb60 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_geometricallyConnected_pullback_snd_igusaTo_of_not_dvd.lean | cd74e7bfe062344eda8e78fd594a1197d27520a4 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_geometricallyConnected_pullback_snd_igusaTo_of_not_dvd (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_geometricallyConnected_pullback_snd_igusaTo.lean | 423d2a77ad8498af626ee5734a8747d26d816158 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_geometricallyConnected_pullback_snd_igusaTo (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_isIntegral_pullback_igusaTo_of_charZero.lean | 445f49460f809632e7168d07dfa0b34e196a8b10 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_isIntegral_pullback_igusaTo_of_charZero (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_isRegularLocalRing_localization_chartAlgFin_tensor.lean | 6635b1fe1ba0f446e10e05ba7b0663fb37051569 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_isRegularLocalRing_localization_chartAlgFin_tensor (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_isRegularLocalRing_localization_chartAlgInf_tensor.lean | c4e2a35e56a847537e86d25aa9ab39aa5f7d29c7 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_isRegularLocalRing_localization_chartAlgInf_tensor (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_ringKrullDim_localization_chartAlgFin_tensor.lean | 6eed81dde9ec493742b598adff44d2e845f1e3aa | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_ringKrullDim_localization_chartAlgFin_tensor (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_ringKrullDim_localization_chartAlgInf_tensor.lean | a9ded45ca0ad3746af52e5408b7c6b19350cd317 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_ringKrullDim_localization_chartAlgInf_tensor (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_chartFin_residue.lean | a54c90f7de8e96d9eee995c1dd2970efca13da62 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_chartFin_residue (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_chartInf_residue.lean | cd5a958c8d345a78a8cf8e506f24ccfbb5bced44 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_chartInf_residue (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_of_chartFin_of_chartInf.lean | 562b53889e0cecd3869b9c95b0f5b013fb0657b0 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_of_chartFin_of_chartInf (theorem wrapper) |
| Theorems/Thm_ModularCurve_transcendental_jq.lean | f8b39608356e112a73bcb31b2127e7f6854ff4c9 | S5 Igusa chart/properness/smoothness dependency: Thm_ModularCurve_transcendental_jq (theorem wrapper) |
| Theorems/Thm_ValuationSubring_exists_liesOverPrime_algebraicClosure_rat.lean | 3207df1118e7b8499c97222ae994ba8383fb30fb | S5 Igusa chart/properness/smoothness dependency: Thm_ValuationSubring_exists_liesOverPrime_algebraicClosure_rat (theorem wrapper) |
| Theorems/Thm_ValuationSubring_isAlgClosed_residueField.lean | 2a212ad7773818e5deb515885bf205cf38f89bfc | S5 Igusa chart/properness/smoothness dependency: Thm_ValuationSubring_isAlgClosed_residueField (theorem wrapper) |
| Theorems/Thm_ValuationSubring_nonempty_residueField_ringEquiv_algebraicClosure_zmod_of_liesOverPrime.lean | 3075930a0e8b173d133766494f9ddf8181b2798b | S5 Igusa chart/properness/smoothness dependency: Thm_ValuationSubring_nonempty_residueField_ringEquiv_algebraicClosure_zmod_of_liesOverPrime (theorem wrapper) |
| Theorems/Thm_ValuationSubring_residueField_charP_of_liesOverPrime.lean | cff2a9cf5918c498d4695bde801a0605b7f0280a | S5 Igusa chart/properness/smoothness dependency: Thm_ValuationSubring_residueField_charP_of_liesOverPrime (theorem wrapper) |

## 21. File-level pins for the S5 Igusa chart normality and dimension audit

| Path | Blob SHA | Role |
|---|---|---|
| P2M/Sol/S_Algebra_TensorProduct_nonempty_algEquiv_tensor_quotient_of_isScalarTower.lean | 37af729fb577ee375604a29b4a8649ee9fd35ad5 | S5 Igusa chart integral-closedness/Krull-dimension support: S_Algebra_TensorProduct_nonempty_algEquiv_tensor_quotient_of_isScalarTower (proof module) |
| P2M/Sol/S_Ideal_height_eq_height_under_of_isIntegrallyClosed_of_isIntegral.lean | 116906c573388d2a5c8074ab6418f9922aed3bd7 | S5 Igusa chart integral-closedness/Krull-dimension support: S_Ideal_height_eq_height_under_of_isIntegrallyClosed_of_isIntegral (proof module) |
| P2M/Sol/S_IsDiscreteValuationRing_of_isIntegrallyClosed_of_ringKrullDim_eq_one.lean | b5e9e1660abafcec7679040d8318b4c93a9d7e3e | S5 Igusa chart integral-closedness/Krull-dimension support: S_IsDiscreteValuationRing_of_isIntegrallyClosed_of_ringKrullDim_eq_one (proof module) |
| P2M/Sol/S_IsIntegrallyClosed_mem_span_singleton_of_mul_mem_of_isIntegral.lean | 13829517d83d71dfdae303a2510009a9799c82e0 | S5 Igusa chart integral-closedness/Krull-dimension support: S_IsIntegrallyClosed_mem_span_singleton_of_mul_mem_of_isIntegral (proof module) |
| P2M/Sol/S_IsIntegrallyClosed_of_isIntegrallyClosedIn_of_faithfulSMul.lean | c27722d0ed6916d05a04b26b4a3007e3a8a5e2f5 | S5 Igusa chart integral-closedness/Krull-dimension support: S_IsIntegrallyClosed_of_isIntegrallyClosedIn_of_faithfulSMul (proof module) |
| P2M/Sol/S_IsIntegrallyClosed_ringKrullDim_localization_tensor_eq_one_of_irreducible.lean | e6d77e8e3d1f97a324f17307bbea6eface226561 | S5 Igusa chart integral-closedness/Krull-dimension support: S_IsIntegrallyClosed_ringKrullDim_localization_tensor_eq_one_of_irreducible (proof module) |
| P2M/Sol/S_IsRegularLocalRing_of_isIntegrallyClosed_of_ringKrullDim_eq_one.lean | 3c7cf0065663b93d093bc54bfed7fbcbf429d89f | S5 Igusa chart integral-closedness/Krull-dimension support: S_IsRegularLocalRing_of_isIntegrallyClosed_of_ringKrullDim_eq_one (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_isIntegrallyClosed_chartAlgFin.lean | 55dd75dcbd8814bf2bccf3b23d3d037ea797c3b0 | S5 Igusa chart integral-closedness/Krull-dimension support: S_ModularCurve_IgusaScheme_isIntegrallyClosed_chartAlgFin (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_isIntegrallyClosed_chartAlgInf.lean | eccf1b4cef3cbce1fb728f232f5a92fddc8d4a2b | S5 Igusa chart integral-closedness/Krull-dimension support: S_ModularCurve_IgusaScheme_isIntegrallyClosed_chartAlgInf (proof module) |
| P2M/Sol/S_ringKrullDim_localization_eq_one_of_isPrincipalIdealRing_of_flat.lean | 87832c348c8bc20a72d964fd1e274121e4158d45 | S5 Igusa chart integral-closedness/Krull-dimension support: S_ringKrullDim_localization_eq_one_of_isPrincipalIdealRing_of_flat (proof module) |
| P2M/Sol/S_Subalgebra_ringKrullDim_localization_tensor_eq_one_of_irreducible.lean | 365a3bbfe17e7bbb511d62435d6b212a395124e2 | S5 Igusa chart integral-closedness/Krull-dimension support: S_Subalgebra_ringKrullDim_localization_tensor_eq_one_of_irreducible (proof module) |
| Theorems/Thm_Algebra_TensorProduct_nonempty_algEquiv_tensor_quotient_of_isScalarTower.lean | 79a3f7de1acfb337cf28bf7c8c390d68b2379100 | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_Algebra_TensorProduct_nonempty_algEquiv_tensor_quotient_of_isScalarTower (theorem wrapper) |
| Theorems/Thm_Ideal_height_eq_height_under_of_isIntegrallyClosed_of_isIntegral.lean | b3e89f6df93f32f7b1dc716c9944305b266e08db | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_Ideal_height_eq_height_under_of_isIntegrallyClosed_of_isIntegral (theorem wrapper) |
| Theorems/Thm_IsDiscreteValuationRing_of_isIntegrallyClosed_of_ringKrullDim_eq_one.lean | 181ab0063810324ceca7b8ca4b114b16287ecc30 | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_IsDiscreteValuationRing_of_isIntegrallyClosed_of_ringKrullDim_eq_one (theorem wrapper) |
| Theorems/Thm_IsIntegrallyClosed_mem_span_singleton_of_mul_mem_of_isIntegral.lean | 23869cc1df7e03f517ddc7d2ca59582be078865b | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_IsIntegrallyClosed_mem_span_singleton_of_mul_mem_of_isIntegral (theorem wrapper) |
| Theorems/Thm_IsIntegrallyClosed_of_isIntegrallyClosedIn_of_faithfulSMul.lean | 7f7e9f0a1ccdb50e4d96ffcde77e597d7881cd2b | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_IsIntegrallyClosed_of_isIntegrallyClosedIn_of_faithfulSMul (theorem wrapper) |
| Theorems/Thm_IsIntegrallyClosed_ringKrullDim_localization_tensor_eq_one_of_irreducible.lean | fc5087c360c5d35e462e1f3049c14898d0adc561 | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_IsIntegrallyClosed_ringKrullDim_localization_tensor_eq_one_of_irreducible (theorem wrapper) |
| Theorems/Thm_IsRegularLocalRing_of_isIntegrallyClosed_of_ringKrullDim_eq_one.lean | eea31c8a70a69f434584bfae0b62aea5be2447c8 | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_IsRegularLocalRing_of_isIntegrallyClosed_of_ringKrullDim_eq_one (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_isIntegrallyClosed_chartAlgFin.lean | 3ec184a6516dad73a77adabb747f6e7c7a7871fe | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_ModularCurve_IgusaScheme_isIntegrallyClosed_chartAlgFin (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_isIntegrallyClosed_chartAlgInf.lean | 4ef7e19f28c5a7c90d10d48f1908f0c76e084db1 | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_ModularCurve_IgusaScheme_isIntegrallyClosed_chartAlgInf (theorem wrapper) |
| Theorems/Thm_ringKrullDim_localization_eq_one_of_isPrincipalIdealRing_of_flat.lean | 5de03a4ed84b3f91901e61a9951ed119f80f9311 | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_ringKrullDim_localization_eq_one_of_isPrincipalIdealRing_of_flat (theorem wrapper) |
| Theorems/Thm_Subalgebra_ringKrullDim_localization_tensor_eq_one_of_irreducible.lean | 6af08ef72ee362497cc9db119d9909539ea962d5 | S5 Igusa chart integral-closedness/Krull-dimension support: Thm_Subalgebra_ringKrullDim_localization_tensor_eq_one_of_irreducible (theorem wrapper) |

## 22. File-level pins for the S5 connected-Cech and residue-chart equivalence audit

| Path | Blob SHA | Role |
|---|---|---|
| P2M/Sol/S_LaurentSeries_eq_C_coeff_zero_of_isAlgebraic.lean | 2f6a1fcf17ad65a91bd1c68371e5d1a4513c9729 | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_LaurentSeries_eq_C_coeff_zero_of_isAlgebraic (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_chartRing_le_span_coeffEmb_chartAlg.lean | eb960ed0d078960f8b496d77e1e7c20337326f23 | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_IgusaScheme_chartRing_le_span_coeffEmb_chartAlg (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_connectedSpace_pullback_igusaTo_specMap.lean | be8f99af79cbc20c64d63da7507f951b4d7f486a | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_IgusaScheme_connectedSpace_pullback_igusaTo_specMap (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_exists_algHom_tensor_chartAlg_injective_isIntegrallyClosed.lean | b6b53b9eaa8ba9a1b7a4a726078aff11d290519e | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_IgusaScheme_exists_algHom_tensor_chartAlg_injective_isIntegrallyClosed (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_exists_eq_algebraMap_of_mem_chartAlgFin_of_mem_chartAlgInf.lean | 667f0f2e4ec6e955ec22fb1ea786fed667964b6a | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_IgusaScheme_exists_eq_algebraMap_of_mem_chartAlgFin_of_mem_chartAlgInf (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg.lean | 888966b2a5d8c4ebd6af73b80f1b6f7fac41cd2a | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_moduleFinite_chartAlgMid_quotient_range_inclFin_sup_range_inclInf.lean | b95a5094daa18648fceac44915415f47db9ffed1 | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_IgusaScheme_moduleFinite_chartAlgMid_quotient_range_inclFin_sup_range_inclInf (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_nonempty_algHom_chartAlgInf.lean | 53bec09e381d19f0e367d9f60c0bcbdb5c10064d | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_IgusaScheme_nonempty_algHom_chartAlgInf (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_nonempty_schemeHomOver_id_igusaTo.lean | b6c975283cca26cd557fbee4dea00418f5b7e071 | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_IgusaScheme_nonempty_schemeHomOver_id_igusaTo (proof module) |
| P2M/Sol/S_ModularCurve_modularFunctionFieldFullC_eq_modularFunctionFieldC_residueField.lean | 773d5b771f19c55892807fa360aaf0a1d26dce78 | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_ModularCurve_modularFunctionFieldFullC_eq_modularFunctionFieldC_residueField (proof module) |
| P2M/Sol/S_TwoChartCech_Cover_exists_overlap_eq_sub_mem_span_of_H1_torsion_stable.lean | 5849ade52317b4be812caedfe65650e1f5e309ca | S5 Igusa connected-Cech/residue-chart equivalence dependency: S_TwoChartCech_Cover_exists_overlap_eq_sub_mem_span_of_H1_torsion_stable (proof module) |
| Theorems/Thm_LaurentSeries_eq_C_coeff_zero_of_isAlgebraic.lean | 26fe8dcc243c20ba6f173a27bbfca03cf18a4e1d | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_LaurentSeries_eq_C_coeff_zero_of_isAlgebraic (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_chartRing_le_span_coeffEmb_chartAlg.lean | d4b3f54401c2acfc86eb0409110a5c6bfdd5bd84 | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_IgusaScheme_chartRing_le_span_coeffEmb_chartAlg (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_connectedSpace_pullback_igusaTo_specMap.lean | 0b8308ffdb6a3493281ada1a8fdeae357de76e12 | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_IgusaScheme_connectedSpace_pullback_igusaTo_specMap (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_exists_algHom_tensor_chartAlg_injective_isIntegrallyClosed.lean | 179aa15f4bddb62291a7fc4f9f5489c5c2e700d1 | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_IgusaScheme_exists_algHom_tensor_chartAlg_injective_isIntegrallyClosed (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_exists_eq_algebraMap_of_mem_chartAlgFin_of_mem_chartAlgInf.lean | af66259526d68da085edaef95f1bb090dbcb64ff | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_IgusaScheme_exists_eq_algebraMap_of_mem_chartAlgFin_of_mem_chartAlgInf (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg.lean | a558090fdc20d9c5ab9d1f04d3613e23ce276372 | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_moduleFinite_chartAlgMid_quotient_range_inclFin_sup_range_inclInf.lean | 5d6194d0e1c56e4a1c2c867a213b5965db2c7fac | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_IgusaScheme_moduleFinite_chartAlgMid_quotient_range_inclFin_sup_range_inclInf (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_nonempty_algHom_chartAlgInf.lean | de3e99dfdebf63994c80676af819d62014cc27f1 | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_IgusaScheme_nonempty_algHom_chartAlgInf (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_nonempty_schemeHomOver_id_igusaTo.lean | bd7facc855aff9c4973082e3353f762c2514ade6 | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_IgusaScheme_nonempty_schemeHomOver_id_igusaTo (theorem wrapper) |
| Theorems/Thm_ModularCurve_modularFunctionFieldFullC_eq_modularFunctionFieldC_residueField.lean | 0f22f8d6fcde1b7e88f347f71eb587b94d29202b | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_ModularCurve_modularFunctionFieldFullC_eq_modularFunctionFieldC_residueField (theorem wrapper) |
| Theorems/Thm_TwoChartCech_Cover_exists_overlap_eq_sub_mem_span_of_H1_torsion_stable.lean | 22f5310b9973303d96e5cee512322ccd4ee724b7 | S5 Igusa connected-Cech/residue-chart equivalence dependency: Thm_TwoChartCech_Cover_exists_overlap_eq_sub_mem_span_of_H1_torsion_stable (theorem wrapper) |

## 23. File-level pins for the S5 special-fibre separability and chart reducedness audit

| Path | Blob SHA | Role |
|---|---|---|
| Definitions/Def_ModularCurve_PrimCosetReps.lean | 7b1d35d85cf02ab954947986d9182ff9ee0aa10d | S5 special-fibre modular-polynomial support definition: Def_ModularCurve_PrimCosetReps |
| Definitions/Def_ModularCurve_RouteBCoordRing.lean | 0c9bb5e60de44f8b0cd21dbad982275da40588cc | S5 special-fibre modular-polynomial support definition: Def_ModularCurve_RouteBCoordRing |
| P2M/Sol/S_Algebra_TensorProduct_isDomain_and_isIntegrallyClosed_of_isReduced_fibre.lean | c41726c006fcee34e3919678682a82c09497b671 | S5 special-fibre separability dependency: Algebra_TensorProduct_isDomain_and_isIntegrallyClosed_of_isReduced_fibre (proof module) |
| P2M/Sol/S_IsDiscreteValuationRing_isIntegrallyClosedIn_adjoin_singleton_of_squarefree.lean | 62af426bcc9fc66cd49378905a7971470e69b379 | S5 special-fibre separability dependency: IsDiscreteValuationRing_isIntegrallyClosedIn_adjoin_singleton_of_squarefree (proof module) |
| P2M/Sol/S_IsDiscreteValuationRing_isReduced_adjoin_singleton_quotient_of_squarefree.lean | 231d91d064c33fbabb8f6d42cfef09e2dd0cb2e5 | S5 special-fibre separability dependency: IsDiscreteValuationRing_isReduced_adjoin_singleton_quotient_of_squarefree (proof module) |
| P2M/Sol/S_IsIntegrallyClosed_isReduced_quotient_span_singleton_of_squarefree_minpoly.lean | 9ae005bbb1fce4fd926729ceae55b8cd259106e7 | S5 special-fibre separability dependency: IsIntegrallyClosed_isReduced_quotient_span_singleton_of_squarefree_minpoly (proof module) |
| P2M/Sol/S_IsIntegrallyClosed_of_isIntegrallyClosedIn_of_isLocalization.lean | 2e83b8b94552ad8e9f714707efcb4293181658c8 | S5 special-fibre separability dependency: IsIntegrallyClosed_of_isIntegrallyClosedIn_of_isLocalization (proof module) |
| P2M/Sol/S_IsIntegrallyClosedIn_of_isReduced_quotient_span_singleton.lean | 261d31104db7e9f03459cdbf2f0c363bfc6b230b | S5 special-fibre separability dependency: IsIntegrallyClosedIn_of_isReduced_quotient_span_singleton (proof module) |
| P2M/Sol/S_IsReduced_quotient_span_singleton_of_injective_of_forall_exists_mul_mem.lean | 940b963f081c17c00beb9def01907fb1ce3ee684 | S5 special-fibre separability dependency: IsReduced_quotient_span_singleton_of_injective_of_forall_exists_mul_mem (proof module) |
| P2M/Sol/S_ModularCurve_card_primCosetReps_eq_dedekindPsi.lean | 9a38cb01409138fe6e0bc7332f8ba7167a95369c | S5 special-fibre separability dependency: ModularCurve_card_primCosetReps_eq_dedekindPsi (proof module) |
| P2M/Sol/S_ModularCurve_eq_cosetTwoVarPoly_of_forall_isRoot.lean | 5de3409371b81faa8dd411ae596e12d84ad37b7b | S5 special-fibre separability dependency: ModularCurve_eq_cosetTwoVarPoly_of_forall_isRoot (proof module) |
| P2M/Sol/S_ModularCurve_evalAtJGen_injective.lean | 3f8180f0b8527c6c207664511435338eac4c29cf | S5 special-fibre separability dependency: ModularCurve_evalAtJGen_injective (proof module) |
| P2M/Sol/S_ModularCurve_exists_monic_evalAtJ_jqN_eq_zero.lean | a08f58a8163519078acdf3c77cb18c00c796009e | S5 special-fibre separability dependency: ModularCurve_exists_monic_evalAtJ_jqN_eq_zero (proof module) |
| P2M/Sol/S_ModularCurve_exists_phiIrreducible_evalSymm.lean | 31aa74489aed891d2e26e3340d47d3e873c1450b | S5 special-fibre separability dependency: ModularCurve_exists_phiIrreducible_evalSymm (proof module) |
| P2M/Sol/S_ModularCurve_finrank_adjoin_jqN_eq_dedekindPsi.lean | f1229da2f2ad0b74dd2cd637cbc71bae7bad6094 | S5 special-fibre separability dependency: ModularCurve_finrank_adjoin_jqN_eq_dedekindPsi (proof module) |
| P2M/Sol/S_ModularCurve_functionFieldGeneration_iff_full_eq.lean | f951196a02858585c746106d05aba264d21557df | S5 special-fibre separability dependency: ModularCurve_functionFieldGeneration_iff_full_eq (proof module) |
| P2M/Sol/S_ModularCurve_functionFieldGeneration.lean | e50f4a4816b21cfdc718d1198b982dcb140ac196 | S5 special-fibre separability dependency: ModularCurve_functionFieldGeneration (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_exists_mul_mem_adjoin_jFull_jqN.lean | d436d8adf51fccd7ac4a2da119ac8d666f9fb516 | S5 special-fibre separability dependency: ModularCurve_IgusaScheme_exists_mul_mem_adjoin_jFull_jqN (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_isReduced_chartAlgFin_tensor.lean | 8bfa9a690fbebbf29e023b22d18af5d5804bfc85 | S5 special-fibre separability dependency: ModularCurve_IgusaScheme_isReduced_chartAlgFin_tensor (proof module) |
| P2M/Sol/S_ModularCurve_IgusaScheme_isReduced_chartAlgInf_tensor.lean | 0fb5041c6f113664d84a548d1c4caf3ea601eb70 | S5 special-fibre separability dependency: ModularCurve_IgusaScheme_isReduced_chartAlgInf_tensor (proof module) |
| P2M/Sol/S_ModularCurve_jqModC_eq_qExpansion_E4_cube_div_discriminant.lean | 9c7a6750b2c182ae05500276de8e925ae51ec206 | S5 special-fibre separability dependency: ModularCurve_jqModC_eq_qExpansion_E4_cube_div_discriminant (proof module) |
| P2M/Sol/S_ModularCurve_laurent_qParam_coeff_unique.lean | af5fd062a317956460140edf14d993edd1abb2d4 | S5 special-fibre separability dependency: ModularCurve_laurent_qParam_coeff_unique (proof module) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_eval_E4_cube_div_discriminant_coset_eq_zero.lean | dba7077623ed5fb5b541b600680839f827db01f0 | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_eval_E4_cube_div_discriminant_coset_eq_zero (proof module) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_exists_isPrimitiveRoot_forall_isRoot_cosetConj_complex.lean | 6db81cc0aec8b35a90b086539805148a3d0a35a6 | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_exists_isPrimitiveRoot_forall_isRoot_cosetConj_complex (proof module) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_forall_isRoot_cosetConj_jqModC_of_complex.lean | 1888769799335f9cfdd9a400151f064f5ef44c46 | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_forall_isRoot_cosetConj_jqModC_of_complex (proof module) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_separable_map_ratFunc_of_natCast_ne_zero.lean | f32755b7a1b71a378e9200ff689babfc3b1f303a | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_separable_map_ratFunc_of_natCast_ne_zero (proof module) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_separable_map_ratFunc_of_not_dvd.lean | 388d15ee0d9e3000df6e069647ad628481d70d84 | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_separable_map_ratFunc_of_not_dvd (proof module) |
| P2M/Sol/S_ModularCurve_nonempty_modularPolynomialData.lean | 0ce061ba0149f12c401f8bbcf9a9ef9719ae9628 | S5 special-fibre separability dependency: ModularCurve_nonempty_modularPolynomialData (proof module) |
| P2M/Sol/S_ModularCurve_qExpansion_cosetTranslate_eq_cosetSubst.lean | 5a8bff7e3d8fe085242da1c804bd8fb54f5567ce | S5 special-fibre separability dependency: ModularCurve_qExpansion_cosetTranslate_eq_cosetSubst (proof module) |
| P2M/Sol/S_ModularCurve_separable_cosetTwoVarPoly.lean | 7c0b1782a95d4bfc2baf8d61478ead420fb5575e | S5 special-fibre separability dependency: ModularCurve_separable_cosetTwoVarPoly (proof module) |
| P2M/Sol/S_ModularCurve_transcendental_jqModC.lean | 4d5b9e5684e152526461fcbdacfc844c441de89d | S5 special-fibre separability dependency: ModularCurve_transcendental_jqModC (proof module) |
| P2M/Sol/S_Polynomial_squarefree_of_squarefree_map.lean | dd51747b126f07037f3643d263774035d226aaff | S5 special-fibre separability dependency: Polynomial_squarefree_of_squarefree_map (proof module) |
| P2M/Sol/S_Subalgebra_isReduced_tensor_of_separable.lean | 847f99e68fb47da860c5f29ca886d9471e80ff09 | S5 special-fibre separability dependency: Subalgebra_isReduced_tensor_of_separable (proof module) |
| Theorems/Thm_Algebra_TensorProduct_isDomain_and_isIntegrallyClosed_of_isReduced_fibre.lean | ea3e6468befd63a8a98d718e7c783c9cad740ae6 | S5 special-fibre separability dependency: Algebra_TensorProduct_isDomain_and_isIntegrallyClosed_of_isReduced_fibre (theorem wrapper) |
| Theorems/Thm_IsDiscreteValuationRing_isIntegrallyClosedIn_adjoin_singleton_of_squarefree.lean | 995c10d21d133ce3648c0aa1e8b8a6ee66ad18d2 | S5 special-fibre separability dependency: IsDiscreteValuationRing_isIntegrallyClosedIn_adjoin_singleton_of_squarefree (theorem wrapper) |
| Theorems/Thm_IsDiscreteValuationRing_isReduced_adjoin_singleton_quotient_of_squarefree.lean | b13f301606418d2815120cca83b61bd42abb9881 | S5 special-fibre separability dependency: IsDiscreteValuationRing_isReduced_adjoin_singleton_quotient_of_squarefree (theorem wrapper) |
| Theorems/Thm_IsIntegrallyClosed_isReduced_quotient_span_singleton_of_squarefree_minpoly.lean | e4b55f98a29b2bd297df5b5394140018f8375313 | S5 special-fibre separability dependency: IsIntegrallyClosed_isReduced_quotient_span_singleton_of_squarefree_minpoly (theorem wrapper) |
| Theorems/Thm_IsIntegrallyClosed_of_isIntegrallyClosedIn_of_isLocalization.lean | 64d07dd7b30e738b61f233cc1c0edc0198b0c525 | S5 special-fibre separability dependency: IsIntegrallyClosed_of_isIntegrallyClosedIn_of_isLocalization (theorem wrapper) |
| Theorems/Thm_IsIntegrallyClosedIn_of_isReduced_quotient_span_singleton.lean | 85e7677c7807cb036f8404443b27ae90158f933b | S5 special-fibre separability dependency: IsIntegrallyClosedIn_of_isReduced_quotient_span_singleton (theorem wrapper) |
| Theorems/Thm_IsReduced_quotient_span_singleton_of_injective_of_forall_exists_mul_mem.lean | c1930eb0f0cd0d4e1f674a570b366db63a790c3c | S5 special-fibre separability dependency: IsReduced_quotient_span_singleton_of_injective_of_forall_exists_mul_mem (theorem wrapper) |
| Theorems/Thm_ModularCurve_card_primCosetReps_eq_dedekindPsi.lean | 891e158864f382d96f2ff9ea2c92891f45397a17 | S5 special-fibre separability dependency: ModularCurve_card_primCosetReps_eq_dedekindPsi (theorem wrapper) |
| Theorems/Thm_ModularCurve_eq_cosetTwoVarPoly_of_forall_isRoot.lean | 7bcffb5be629c63d93e5588086c1ff562a98dc8d | S5 special-fibre separability dependency: ModularCurve_eq_cosetTwoVarPoly_of_forall_isRoot (theorem wrapper) |
| Theorems/Thm_ModularCurve_evalAtJGen_injective.lean | 5c414964954400133ac7ffa3c7ce627a8ffaa1de | S5 special-fibre separability dependency: ModularCurve_evalAtJGen_injective (theorem wrapper) |
| Theorems/Thm_ModularCurve_exists_monic_evalAtJ_jqN_eq_zero.lean | 1fc0f750d29f068e56563ee88c29f558bf28ea77 | S5 special-fibre separability dependency: ModularCurve_exists_monic_evalAtJ_jqN_eq_zero (theorem wrapper) |
| Theorems/Thm_ModularCurve_exists_phiIrreducible_evalSymm.lean | 26107a1d51924b1b79defce67fe2b96621b43e47 | S5 special-fibre separability dependency: ModularCurve_exists_phiIrreducible_evalSymm (theorem wrapper) |
| Theorems/Thm_ModularCurve_finrank_adjoin_jqN_eq_dedekindPsi.lean | 4ed19dccbf5bf91524a73ee7f594bac804de0ea8 | S5 special-fibre separability dependency: ModularCurve_finrank_adjoin_jqN_eq_dedekindPsi (theorem wrapper) |
| Theorems/Thm_ModularCurve_functionFieldGeneration_iff_full_eq.lean | 2d99d9db0658aec0414e9d5e1b33771cefc99c74 | S5 special-fibre separability dependency: ModularCurve_functionFieldGeneration_iff_full_eq (theorem wrapper) |
| Theorems/Thm_ModularCurve_functionFieldGeneration.lean | 9553ab93b338fe725eb10918a65ca3629eac148e | S5 special-fibre separability dependency: ModularCurve_functionFieldGeneration (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_exists_mul_mem_adjoin_jFull_jqN.lean | c76426f6efef3683451e28968ee712bdee1be0d8 | S5 special-fibre separability dependency: ModularCurve_IgusaScheme_exists_mul_mem_adjoin_jFull_jqN (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_isReduced_chartAlgFin_tensor.lean | df0fba652aa8c8139f56e99ae3cf90553fad5367 | S5 special-fibre separability dependency: ModularCurve_IgusaScheme_isReduced_chartAlgFin_tensor (theorem wrapper) |
| Theorems/Thm_ModularCurve_IgusaScheme_isReduced_chartAlgInf_tensor.lean | 8b6832a26ecf9e854d21474d6208ec28d8f264f9 | S5 special-fibre separability dependency: ModularCurve_IgusaScheme_isReduced_chartAlgInf_tensor (theorem wrapper) |
| Theorems/Thm_ModularCurve_jqModC_eq_qExpansion_E4_cube_div_discriminant.lean | 7407d7ad82589416fe3d65de506e7bdc8890d8ad | S5 special-fibre separability dependency: ModularCurve_jqModC_eq_qExpansion_E4_cube_div_discriminant (theorem wrapper) |
| Theorems/Thm_ModularCurve_laurent_qParam_coeff_unique.lean | 1b0bde3dd05eb634376173031eacacf51834e5fd | S5 special-fibre separability dependency: ModularCurve_laurent_qParam_coeff_unique (theorem wrapper) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_eval_E4_cube_div_discriminant_coset_eq_zero.lean | 7f325b5ffbc5f91bcfc33d3129b8ae76c2c2c0b8 | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_eval_E4_cube_div_discriminant_coset_eq_zero (theorem wrapper) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_exists_isPrimitiveRoot_forall_isRoot_cosetConj_complex.lean | c546cb1df71c7d89e1c14c7408798025c03f72e7 | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_exists_isPrimitiveRoot_forall_isRoot_cosetConj_complex (theorem wrapper) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_forall_isRoot_cosetConj_jqModC_of_complex.lean | 49ef536ad22fef9377315bcc08f3bfd4088ebe32 | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_forall_isRoot_cosetConj_jqModC_of_complex (theorem wrapper) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_separable_map_ratFunc_of_natCast_ne_zero.lean | dcdfcf84557a005fe8ac33ada8b25950ec875f60 | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_separable_map_ratFunc_of_natCast_ne_zero (theorem wrapper) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_separable_map_ratFunc_of_not_dvd.lean | 99493a153c852c165707aaf065e4053dda33c40b | S5 special-fibre separability dependency: ModularCurve_ModularPolynomialData_separable_map_ratFunc_of_not_dvd (theorem wrapper) |
| Theorems/Thm_ModularCurve_nonempty_modularPolynomialData.lean | 5fbf4588d28be4ee1b84fa950af0b3f8ee0b602d | S5 special-fibre separability dependency: ModularCurve_nonempty_modularPolynomialData (theorem wrapper) |
| Theorems/Thm_ModularCurve_qExpansion_cosetTranslate_eq_cosetSubst.lean | 671721f61ab79752ad3c42d1dcbe1b552c0a3b62 | S5 special-fibre separability dependency: ModularCurve_qExpansion_cosetTranslate_eq_cosetSubst (theorem wrapper) |
| Theorems/Thm_ModularCurve_separable_cosetTwoVarPoly.lean | e279eaaeaccdca975ca6f837fe6648742aede043 | S5 special-fibre separability dependency: ModularCurve_separable_cosetTwoVarPoly (theorem wrapper) |
| Theorems/Thm_ModularCurve_transcendental_jqModC.lean | d42bca6076af2e4d77a7f4be7444bc3594ea8ed2 | S5 special-fibre separability dependency: ModularCurve_transcendental_jqModC (theorem wrapper) |
| Theorems/Thm_Polynomial_squarefree_of_squarefree_map.lean | ad761c0be3503db5321ef4d9caf3dcf6da146063 | S5 special-fibre separability dependency: Polynomial_squarefree_of_squarefree_map (theorem wrapper) |
| Theorems/Thm_Subalgebra_isReduced_tensor_of_separable.lean | b6d37436e5af2897d6f0da3c117eca0a8fbd692e | S5 special-fibre separability dependency: Subalgebra_isReduced_tensor_of_separable (theorem wrapper) |

## 24. File-level pins for the S5 q-expansion, Hecke, PhiGen and function-field generation audit

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_PhiGen_PhiGenDescends_hasSum_cosetPoly_coeff.lean | 4a44fe06ef342af99cc87ebac03f27d0285c0621 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_hasSum_cosetPoly_coeff (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_PhiGenDescends_hasSum_cosetPoly_coeff.lean | e78a76f83ac38fa746da63756f8fd2eec9d680e0 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_hasSum_cosetPoly_coeff (proof module) |
| Theorems/Thm_ModularCurve_mem_adjoin_jq_of_hasSum_of_slash_invariant.lean | d25e20165e72f322775c6273b46b68ddeca94d98 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_mem_adjoin_jq_of_hasSum_of_slash_invariant (theorem wrapper) |
| P2M/Sol/S_ModularCurve_mem_adjoin_jq_of_hasSum_of_slash_invariant.lean | 6247dbd356e55f76325ff9be3e58d8f78c6f99b3 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_mem_adjoin_jq_of_hasSum_of_slash_invariant (proof module) |
| Theorems/Thm_ModularCurve_cosetPoly_smul.lean | f63a37ae1ca8c1840e532e55636f6f4e9599f37d | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_cosetPoly_smul (theorem wrapper) |
| P2M/Sol/S_ModularCurve_cosetPoly_smul.lean | 4f8aa82579f8b0bb695b5dc2c0fd54d117a383f8 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_cosetPoly_smul (proof module) |
| Theorems/Thm_ModularCurve_E4_cube_div_discriminant_smul.lean | a1a181a06f19f5afa7d2fe1d8531ac03846d4a68 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_E4_cube_div_discriminant_smul (theorem wrapper) |
| P2M/Sol/S_ModularCurve_E4_cube_div_discriminant_smul.lean | 845ad3d087ec99b95d9df9e3951dac45ff6185bc | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_E4_cube_div_discriminant_smul (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_PhiGenDescends_poleOrderLE.lean | 938a6e011958da5e49c7471941f508acde15b908 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_poleOrderLE (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_PhiGenDescends_poleOrderLE.lean | db076a8fae3a6e7f70b72a2b7793eff1fa9d5e88 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_poleOrderLE (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_phiProd_conj_coeff_zero_lead.lean | ad7c8f2c66114493c6e404fbc867d9b82d900f48 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_phiProd_conj_coeff_zero_lead (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_phiProd_conj_coeff_zero_lead.lean | c87cdfbc2ef137a9ee6cdebeb3bcc2633ac0c36c | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_phiProd_conj_coeff_zero_lead (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_phiProd_conj_coeff_eq_zero_of_le.lean | bcf141d4715684861d1a348bc388b229322265a6 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_phiProd_conj_coeff_eq_zero_of_le (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_phiProd_conj_coeff_eq_zero_of_le.lean | a3367accc6e2c4b92034b90b861ed06acede1484 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_phiProd_conj_coeff_eq_zero_of_le (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_splits_of_coeff_evalAtJ_eq.lean | a22d3e2ae6c255728224e6e30620e1e5fd9c300e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_splits_of_coeff_evalAtJ_eq (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_splits_of_coeff_evalAtJ_eq.lean | c974f0f569ea7d9723f77a23b3d5c853a3d911b7 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_splits_of_coeff_evalAtJ_eq (proof module) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_transposeToAdjoin_monic_of_qExpansion.lean | 2af7c5b14af6e67fb70950d58316b3677a3264e4 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_ModularPolynomialData_transposeToAdjoin_monic_of_qExpansion (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_transposeToAdjoin_monic_of_qExpansion.lean | 8dd43d92b42d77f4e17b9c2f06bae1f971b70adf | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_ModularPolynomialData_transposeToAdjoin_monic_of_qExpansion (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_evalSymm_of_splits.lean | 91a1bc82bf4de4800ceb4b48aefd6964bdfed29d | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_evalSymm_of_splits (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_evalSymm_of_splits.lean | 5c44dec54c7df75122e09e725132d73f72e31906 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_evalSymm_of_splits (proof module) |
| Theorems/Thm_ModularCurve_dedekindPsi_prime.lean | 34110f6b2518c9f7afec61b190d2a087ea09a4ed | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_dedekindPsi_prime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_dedekindPsi_prime.lean | 10ba2cca5e75036f193ba902e69e367f8e88db95 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_dedekindPsi_prime (proof module) |
| Theorems/Thm_ModularCurve_one_le_coeff_jq.lean | decc83d2d1c497807b746bb79505adba1b4bf77e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_one_le_coeff_jq (theorem wrapper) |
| P2M/Sol/S_ModularCurve_one_le_coeff_jq.lean | f15a7347a31aff90ffb85fd94af7c0082c7c5dda | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_one_le_coeff_jq (proof module) |
| Theorems/Thm_ModularCurve_coeffEmb_qExpand.lean | 9f7010235af55a3038d69de58ed4cdcd3ab780c0 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeffEmb_qExpand (theorem wrapper) |
| P2M/Sol/S_ModularCurve_coeffEmb_qExpand.lean | b7182e097e8029c7b323fb8222ed531979ba7fe2 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeffEmb_qExpand (proof module) |
| Theorems/Thm_ModularCurve_coeffMap_injective.lean | e051298ec5916b8c281ccfaefa60a72f454f678a | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeffMap_injective (theorem wrapper) |
| P2M/Sol/S_ModularCurve_coeffMap_injective.lean | 3c5314e7f6ccab35e1cb7262221c74fc0f56a311 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeffMap_injective (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_exists_modularPolynomialData_coeff_eq.lean | 6554587d087565de1c4a8cbc32c7d2df21ae6385 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_exists_modularPolynomialData_coeff_eq (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_exists_modularPolynomialData_coeff_eq.lean | ee37ec2adeca32c6c923d109c3798a0597d53816 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_exists_modularPolynomialData_coeff_eq (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_mem_adjoin_jq_of_phiGenDescends.lean | bfa1b91911801bec1cc2153359291a2bd14bfc01 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_mem_adjoin_jq_of_phiGenDescends (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_mem_adjoin_jq_of_phiGenDescends.lean | acdbed9be5a7f8916ae7b45421663d5cb5d7b4fb | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_mem_adjoin_jq_of_phiGenDescends (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_PhiGenDescends_intCoeffs.lean | c345766aaf7da302ca26058d39e146a75b9bed75 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_intCoeffs (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_PhiGenDescends_intCoeffs.lean | b40035d1ab39edcce813bcc7baf6828eab8a81b3 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_intCoeffs (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_exists_phiGenDescends.lean | ecb31c11e2e678a9cdaf5036a7c420804dc59e6d | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_exists_phiGenDescends (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_exists_phiGenDescends.lean | adaed59eb6cd5a4051d7d3ae1960b234cc540891 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_exists_phiGenDescends (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_phiIrreducible_of_splits.lean | 7b9685d1036ad25ec30d7c08065dd730aabf5564 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_phiIrreducible_of_splits (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_phiIrreducible_of_splits.lean | e72193f8a9fec9d667630fc5bb3a28be6e84245f | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_phiIrreducible_of_splits (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_evalSymm_of_coeff_evalAtJ_eq.lean | c74ad8c5f4d3fdc1982a3f25b55d5b712814061d | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_evalSymm_of_coeff_evalAtJ_eq (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_evalSymm_of_coeff_evalAtJ_eq.lean | 5d37a498a0c595556e50f1bccfdce29455fe5c78 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_evalSymm_of_coeff_evalAtJ_eq (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_splits_prime_at_slot.lean | 461ef723b353ca77b9883d48368cc79d2165f583 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_splits_prime_at_slot (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_splits_prime_at_slot.lean | 9dbf219a7080c66119084102b3936d44dd8e8105 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_splits_prime_at_slot (proof module) |
| Theorems/Thm_ModularCurve_minpoly_jqN_map_eq_prod_slots.lean | 6a55c7608d1874a53e141908aa79495694bae8b5 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_minpoly_jqN_map_eq_prod_slots (theorem wrapper) |
| P2M/Sol/S_ModularCurve_minpoly_jqN_map_eq_prod_slots.lean | 77f79b0808c02d87944c64e6d048ea53a990bcd4 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_minpoly_jqN_map_eq_prod_slots (proof module) |
| Theorems/Thm_ModularCurve_jqN_prime_not_mem_full.lean | c97881c460e82c12636489422633fbfd81d7d2f0 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_jqN_prime_not_mem_full (theorem wrapper) |
| P2M/Sol/S_ModularCurve_jqN_prime_not_mem_full.lean | 4669a323ec159e0a3bb1ad2cb83e7738e3a2e36e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_jqN_prime_not_mem_full (proof module) |
| Theorems/Thm_ModularCurve_jqN_pow_not_mem_adjoin_full.lean | e479802f9e8a791948d90598adade39c4763459a | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_jqN_pow_not_mem_adjoin_full (theorem wrapper) |
| P2M/Sol/S_ModularCurve_jqN_pow_not_mem_adjoin_full.lean | d1d28d129cc6c59fab0b92ef3827fbf7f2884635 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_jqN_pow_not_mem_adjoin_full (proof module) |
| Theorems/Thm_ModularCurve_full_eq_adjoin_full_div_prime.lean | 5b1cb2fc13b0c586ca2fa63bc0c3ed5c751a4ff7 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_full_eq_adjoin_full_div_prime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_full_eq_adjoin_full_div_prime.lean | 80ca894cd115544a2d53f5d7cc495be7e0d37723 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_full_eq_adjoin_full_div_prime (proof module) |
| Theorems/Thm_ModularCurve_relfinrank_full_eq_mul.lean | 327ed4e105f5fe137027c5c334f21222bfa984e7 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_relfinrank_full_eq_mul (theorem wrapper) |
| P2M/Sol/S_ModularCurve_relfinrank_full_eq_mul.lean | b467503caa5c54351edee630bf7aa782db3ee196 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_relfinrank_full_eq_mul (proof module) |
| Theorems/Thm_ModularCurve_coeffMap_qExpand.lean | d6adb097bc0edeac8db56f1c97beb35a1b5c2593 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeffMap_qExpand (theorem wrapper) |
| P2M/Sol/S_ModularCurve_coeffMap_qExpand.lean | 37a4e303b43ed01deca5c77b559faeb0e9f082e8 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeffMap_qExpand (proof module) |
| Theorems/Thm_ModularCurve_coeffEmb_injective.lean | dd0d14cb4ff1402b7b703236bd73d19b56a32aa0 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeffEmb_injective (theorem wrapper) |
| P2M/Sol/S_ModularCurve_coeffEmb_injective.lean | aad374f3637695b101ee20f3cc49adcb2bd7c432 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeffEmb_injective (proof module) |
| Theorems/Thm_ModularCurve_hasSum_jq_qParam.lean | eaf831b3a4f4150df0e9b277b755ec8d52b56c5e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_jq_qParam (theorem wrapper) |
| P2M/Sol/S_ModularCurve_hasSum_jq_qParam.lean | 73a93af6365b6d4f87dc9d748012ba08f36bc78c | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_jq_qParam (proof module) |
| Theorems/Thm_ModularCurve_hasSum_jNum_qParam.lean | ad191526cb82694e8232683e9e8a962fc74be258 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_jNum_qParam (theorem wrapper) |
| P2M/Sol/S_ModularCurve_hasSum_jNum_qParam.lean | 8355c3ad32d969407966d1f72d33e4dc44022c8f | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_jNum_qParam (proof module) |
| Theorems/Thm_ModularCurve_hasSum_qParam_mul.lean | 7c9e14906faa940151e3608d0676b529110cfb31 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_qParam_mul (theorem wrapper) |
| P2M/Sol/S_ModularCurve_hasSum_qParam_mul.lean | ee2075411d63c710802bbb2960f55e9634fce71d | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_qParam_mul (proof module) |
| Theorems/Thm_ModularCurve_hasSum_qParam_mul_laurent.lean | f5c169eb5f36b18be93ed92336e06f9d1c942e84 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_qParam_mul_laurent (theorem wrapper) |
| P2M/Sol/S_ModularCurve_hasSum_qParam_mul_laurent.lean | ba538d7c894b43c689871a29377f6b7af40dddc2 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_qParam_mul_laurent (proof module) |
| Theorems/Thm_ModularCurve_hasSum_qParam_heckeMatrix_smul.lean | 6977ff8c74c8580be75602cac4b05d3c592f1507 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_qParam_heckeMatrix_smul (theorem wrapper) |
| P2M/Sol/S_ModularCurve_hasSum_qParam_heckeMatrix_smul.lean | 9bfaf26f35d4dcedc18fa6538d6661826f6a6fe8 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_qParam_heckeMatrix_smul (proof module) |
| Theorems/Thm_ModularCurve_hasSum_qParam_heckeDiagMatrix_smul.lean | 28d6b838dae14d12b6bce8d91d815916612e835d | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_qParam_heckeDiagMatrix_smul (theorem wrapper) |
| P2M/Sol/S_ModularCurve_hasSum_qParam_heckeDiagMatrix_smul.lean | 754932fefbd3b9d41c9aa2808c814ae04ecb3da4 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_hasSum_qParam_heckeDiagMatrix_smul (proof module) |
| Theorems/Thm_ModularCurve_coeff_eq_zero_of_hasSum_of_slash_invariant.lean | c68718f5a8008d6ffd0ed168790d4c39f6cabbf9 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeff_eq_zero_of_hasSum_of_slash_invariant (theorem wrapper) |
| P2M/Sol/S_ModularCurve_coeff_eq_zero_of_hasSum_of_slash_invariant.lean | 5516ad9ec509464173657b815f9ef2ba4ecd3813 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_coeff_eq_zero_of_hasSum_of_slash_invariant (proof module) |
| Theorems/Thm_ModularCurve_exists_aeval_jq_sub_holomorphicAtInfty.lean | d01c87e620fae2f80f4d445b6ff7ce737d39e4eb | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_exists_aeval_jq_sub_holomorphicAtInfty (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_aeval_jq_sub_holomorphicAtInfty.lean | c943db073a4c3ce9e16202a7b31f846f4027bb69 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_exists_aeval_jq_sub_holomorphicAtInfty (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_PhiGenDescends_c_top.lean | 615244c799ec000365776ab8c81175d806c2adec | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_c_top (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_PhiGenDescends_c_top.lean | 1335658a72459c080f76b6c051079d13f05e3015 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_c_top (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_PhiGenDescends_c_eq_zero.lean | 3bfa85d4f7bbc3c6e8136534fc54ab1b906b5bf2 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_c_eq_zero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_PhiGenDescends_c_eq_zero.lean | f544c52dbc086bde4b215d1d5e8dfe5defc9e18a | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_c_eq_zero (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_PhiGenDescends_sum_mul_jqN_pow_eq_zero.lean | 71cfa06a9a5ad6c9d920bb42b1c2dff2d6afdd93 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_sum_mul_jqN_pow_eq_zero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_PhiGenDescends_sum_mul_jqN_pow_eq_zero.lean | 7b9f69a23b5dc4b8077e3f4f57d3aafbd7a4e245 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_PhiGenDescends_sum_mul_jqN_pow_eq_zero (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_evalAtJ_injective.lean | 9ad7c019df0ae1db21863385061512d9b99afd92 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_evalAtJ_injective (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_evalAtJ_injective.lean | 07c8f11634dd72c26ced1830a6f8aefc2814eb8f | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_evalAtJ_injective (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_aeval_jq_intCoeffs_descent.lean | 4760880d923b108d27b652a60e29172800ca4316 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_aeval_jq_intCoeffs_descent (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_aeval_jq_intCoeffs_descent.lean | ecb900e6617532ac8e3097980c34177b442844eb | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_aeval_jq_intCoeffs_descent (proof module) |
| Theorems/Thm_ModularCurve_qExpansion_E4_eq_map_eisenstein4.lean | d617e2891ccd5b8d00f1e4c37fa2f2a0e9f32ead | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_qExpansion_E4_eq_map_eisenstein4 (theorem wrapper) |
| P2M/Sol/S_ModularCurve_qExpansion_E4_eq_map_eisenstein4.lean | 54d7d54fc559508c1d990e3fd2ce7e428a1a7867 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_qExpansion_E4_eq_map_eisenstein4 (proof module) |
| Theorems/Thm_ModularCurve_qExpansion_discriminant_eq_map_X_mul_dedekindEtaUnit.lean | 8abdd43ea93d7043a880b211121b391cc666805e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_qExpansion_discriminant_eq_map_X_mul_dedekindEtaUnit (theorem wrapper) |
| P2M/Sol/S_ModularCurve_qExpansion_discriminant_eq_map_X_mul_dedekindEtaUnit.lean | 49548c50db40a33e2ae9770c10124156ad5ef5d4 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_qExpansion_discriminant_eq_map_X_mul_dedekindEtaUnit (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_splits_of_prime.lean | 6d123d916e2f02b99274ba18dee0708a5ebea674 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_splits_of_prime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_splits_of_prime.lean | 14c70a8dc5be3e97491f23e4e91948a0fd15793b | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_PhiGen_splits_of_prime (proof module) |
| Theorems/Thm_ModularCurve_finrank_adjoin_jqN_prime_of_not_mem.lean | eff63a48a1bf8de2704afa963f014c8776eed31c | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_finrank_adjoin_jqN_prime_of_not_mem (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finrank_adjoin_jqN_prime_of_not_mem.lean | 7b187e765223d713559f8bbcb5b16f274bfe87b1 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_finrank_adjoin_jqN_prime_of_not_mem (proof module) |
| Theorems/Thm_ModularCurve_finrank_adjoin_jqN_pow_succ_of_not_mem.lean | 719e683c1de3d58d62eec7ae5bb3a2ca149497fa | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_finrank_adjoin_jqN_pow_succ_of_not_mem (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finrank_adjoin_jqN_pow_succ_of_not_mem.lean | a1febdc55775731e9cd24a2f8e29fd59f3c91e7a | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_finrank_adjoin_jqN_pow_succ_of_not_mem (proof module) |
| Theorems/Thm_ModularCurve_qExpansion_discriminant_eq_X_mul_tprod.lean | ce2876fa4319ce2c8d30dcce2d9015027ad71fe6 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_qExpansion_discriminant_eq_X_mul_tprod (theorem wrapper) |
| P2M/Sol/S_ModularCurve_qExpansion_discriminant_eq_X_mul_tprod.lean | b5a349b9f9330488c23a10450b4e5ba4fa36dfd9 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_qExpansion_discriminant_eq_X_mul_tprod (proof module) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_eq_of_prime.lean | 5eef5a408acd4dc22179a4cfe60e718ea771a3a4 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_ModularPolynomialData_eq_of_prime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_eq_of_prime.lean | a82d6cfcb36cd49987aa2a66fd7553be5bb9c221 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_ModularPolynomialData_eq_of_prime (proof module) |
| Theorems/Thm_Polynomial_irreducible_of_transitive_ringAut.lean | 9e8a07831567145c3abbc80c9b05150cf878e0f9 | S5 q-expansion/Hecke/PhiGen/function-field dependency: Polynomial_irreducible_of_transitive_ringAut (theorem wrapper) |
| P2M/Sol/S_Polynomial_irreducible_of_transitive_ringAut.lean | 945eb95482d58fcae502dd6a4d3dde036c50ca9e | S5 q-expansion/Hecke/PhiGen/function-field dependency: Polynomial_irreducible_of_transitive_ringAut (proof module) |
| Theorems/Thm_ModularCurve_finrank_adjoin_jqN_eq_of_prime.lean | e51f265fce34b5720621d2178b4672817074947d | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_finrank_adjoin_jqN_eq_of_prime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finrank_adjoin_jqN_eq_of_prime.lean | d860a410a1cd040b73b531d229c7d3ca5905dcd9 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_finrank_adjoin_jqN_eq_of_prime (proof module) |
| Theorems/Thm_ModularCurve_functionFieldGeneration_of_squarefree.lean | 0e8ac7ceaad3dbc6bf384b9cc1449db815164770 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_functionFieldGeneration_of_squarefree (theorem wrapper) |
| P2M/Sol/S_ModularCurve_functionFieldGeneration_of_squarefree.lean | 6382b018008e759494338caf6e38b059a4ce253f | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_functionFieldGeneration_of_squarefree (proof module) |
| Theorems/Thm_ModularCurve_dedekindPsi_prime_pow.lean | 0ef9bc8bc67da7a0ef3981f231918e11e1512bb7 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_dedekindPsi_prime_pow (theorem wrapper) |
| P2M/Sol/S_ModularCurve_dedekindPsi_prime_pow.lean | 4d1343c21c4747a50f89628caf366b0bea388399 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_dedekindPsi_prime_pow (proof module) |
| Theorems/Thm_ModularCurve_dedekindPsi_mul_of_coprime.lean | dd4964f488ef5bf1f4dd9fa3ad2edea241c9bd17 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_dedekindPsi_mul_of_coprime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_dedekindPsi_mul_of_coprime.lean | cb4d59dd92816675a941d1747beb2cda255b1d63 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_dedekindPsi_mul_of_coprime (proof module) |
| Theorems/Thm_ModularCurve_jqN_div_mem_modularFunctionField.lean | c24f11a11cd71c75d28f5a63c3b89f72a9c1bc5e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_jqN_div_mem_modularFunctionField (theorem wrapper) |
| P2M/Sol/S_ModularCurve_jqN_div_mem_modularFunctionField.lean | 085d3484cf0a7b5801ac6d9e66d1acd8b0a7e9c2 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_jqN_div_mem_modularFunctionField (proof module) |
| Theorems/Thm_ModularCurve_modularFunctionField_eq_full_of.lean | 8ea3958b49597b894fcca369cb4f1c98bafe68b8 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_modularFunctionField_eq_full_of (theorem wrapper) |
| P2M/Sol/S_ModularCurve_modularFunctionField_eq_full_of.lean | b490636af39e48c8d556049aa634d71e648c5911 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_modularFunctionField_eq_full_of (proof module) |
| Theorems/Thm_ModularCurve_relfinrank_modularFunctionField.lean | 0e11ebaad3415e99f34a9410d286ca3359580dea | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_relfinrank_modularFunctionField (theorem wrapper) |
| P2M/Sol/S_ModularCurve_relfinrank_modularFunctionField.lean | 066e8c63161e9aaae2ee098f58101b5e751f607e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_relfinrank_modularFunctionField (proof module) |
| Theorems/Thm_Polynomial_mem_range_of_unique_common_root.lean | 4656565cfcf405f87639eed88456ca87b837ca56 | S5 q-expansion/Hecke/PhiGen/function-field dependency: Polynomial_mem_range_of_unique_common_root (theorem wrapper) |
| P2M/Sol/S_Polynomial_mem_range_of_unique_common_root.lean | 4782e1cadfbe7a5ee6980c8809ee04eeb96a6c0d | S5 q-expansion/Hecke/PhiGen/function-field dependency: Polynomial_mem_range_of_unique_common_root (proof module) |
| Theorems/Thm_ModularCurve_finrank_adjoin_jqN_eq_of_squarefree.lean | 42974b308b30e3b8aa67637fadaff574680ee90e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_finrank_adjoin_jqN_eq_of_squarefree (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finrank_adjoin_jqN_eq_of_squarefree.lean | c2525a6b7b7be813f89d6d0734215f6cb39c958e | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_finrank_adjoin_jqN_eq_of_squarefree (proof module) |
| Theorems/Thm_ModularCurve_relfinrank_full_of_squarefree.lean | abf4e5d40146f791b3980c1377be23583560ae39 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_relfinrank_full_of_squarefree (theorem wrapper) |
| P2M/Sol/S_ModularCurve_relfinrank_full_of_squarefree.lean | b3228f151c36d76a81da610819118eafd26157f6 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_relfinrank_full_of_squarefree (proof module) |
| Theorems/Thm_ModularCurve_dedekindPsi_of_squarefree.lean | 194eebbcdafc83c6d140e8e9bc975ead20105012 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_dedekindPsi_of_squarefree (theorem wrapper) |
| P2M/Sol/S_ModularCurve_dedekindPsi_of_squarefree.lean | 6a9ed4e7e3db50922771e5ccc156b7d89833d32f | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_dedekindPsi_of_squarefree (proof module) |
| Theorems/Thm_ModularCurve_full_eq_adjoin_primes.lean | c02016652e75eef4e57749012b93023be8109379 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_full_eq_adjoin_primes (theorem wrapper) |
| P2M/Sol/S_ModularCurve_full_eq_adjoin_primes.lean | cda52c073db6527d2630293226be1c9b7580819d | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_full_eq_adjoin_primes (proof module) |
| Theorems/Thm_ModularCurve_jqN_prime_not_mem_adjoin.lean | 1263f6d76531c8cfdc9825f2b56c1e71af9f2e73 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_jqN_prime_not_mem_adjoin (theorem wrapper) |
| P2M/Sol/S_ModularCurve_jqN_prime_not_mem_adjoin.lean | 1040c79fdfbcee714442130bc656b3c9d74d1359 | S5 q-expansion/Hecke/PhiGen/function-field dependency: ModularCurve_jqN_prime_not_mem_adjoin (proof module) |
| Theorems/Thm_Polynomial_mem_range_of_eval_eq_const.lean | f79db555c83c7ff8e115f0c43826ccc02c91f0bf | S5 q-expansion/Hecke/PhiGen/function-field dependency: Polynomial_mem_range_of_eval_eq_const (theorem wrapper) |
| P2M/Sol/S_Polynomial_mem_range_of_eval_eq_const.lean | d875b2cf10fa8c7f569d86e8760c58867772444a | S5 q-expansion/Hecke/PhiGen/function-field dependency: Polynomial_mem_range_of_eval_eq_const (proof module) |
| Definitions/Def_ModularCurve_PhiGen.lean | 207cec345b032b931dd2599640394cc4eee2f17e | S5 PhiGen cyclotomic-conjugate, coefficient-descent and modular-polynomial data definition |
| Definitions/Def_ModularForm_HeckeOperator.lean | 3f852a83541ad60554122d0fd7c511046a4a5394 | S5 Hecke matrix and modular-form operator definitions used by q-expansion coefficient proofs |

## 25. File-level pins for the S5 sheafification, norm-module, two-affine-cover Cech and Mumford K0 audit

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_sheafificationAdjunction_unit_iotaMulti_eq_det_smul_of_eq_sum_smul.lean | 86f51ecfc7b7fc2d8fececbaae9de638f8a1824a | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_sheafificationAdjunction_unit_iotaMulti_eq_det_smul_of_eq_sum_smul (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_sheafificationAdjunction_unit_iotaMulti_eq_det_smul_of_eq_sum_smul.lean | 4a7da97b2bf48439399a5446b2dfe6391f1f0724 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_sheafificationAdjunction_unit_iotaMulti_eq_det_smul_of_eq_sum_smul (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_dual_eq_of_ihomEval_eq.lean | 7ae31a24a482d610227f3bc56e1606b6e2fc8dcd | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_IsFrameOn_dual_eq_of_ihomEval_eq (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_dual_eq_of_ihomEval_eq.lean | e716817da0766c9821c6fcb87593992d2479ee13 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_IsFrameOn_dual_eq_of_ihomEval_eq (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_pullbackLocalSection.lean | cb1611d8219d75d0873fd564e4b9f1b0dbc9eba6 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_IsFrameOn_pullbackLocalSection (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_pullbackLocalSection.lean | 918a981753a3132a4fd8ffb62224a846053da9cf | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_IsFrameOn_pullbackLocalSection (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackComp_hom_app_pullbackLocalSection.lean | 7e12a47eb31cdbfabeee857aebb0d6fb77194cc2 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_pullbackComp_hom_app_pullbackLocalSection (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackComp_hom_app_pullbackLocalSection.lean | 7fa9229ea06aa12ac8bed01f8fed9eeabb2e5417 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_pullbackComp_hom_app_pullbackLocalSection (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_normModule_map_eq_norm_smul_of_isFrameOn_preimage.lean | b4558959ec7f82db1af94871171ac25d7935707c | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_normModule_map_eq_norm_smul_of_isFrameOn_preimage (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_normModule_map_eq_norm_smul_of_isFrameOn_preimage.lean | d43119454d874d3f5a72f7107b6f12b47842289c | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_normModule_map_eq_norm_smul_of_isFrameOn_preimage (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_normModule_forall_map_eq_norm_smul_of_isFrameOn_preimage.lean | 1692b09ce66d9f6b48f9fbf648fa623f7b4f3659 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_normModule_forall_map_eq_norm_smul_of_isFrameOn_preimage (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_normModule_forall_map_eq_norm_smul_of_isFrameOn_preimage.lean | fc138458868f2a383aa58412f08dcb04bb1277c0 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_normModule_forall_map_eq_norm_smul_of_isFrameOn_preimage (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_normSections_mul_map_eq_norm_of_isFinite_of_isIntegrallyClosed.lean | cfec627f23d42c6d8ce50b6718d6bee4cc9118ae | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_exists_normSections_mul_map_eq_norm_of_isFinite_of_isIntegrallyClosed (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_normSections_mul_map_eq_norm_of_isFinite_of_isIntegrallyClosed.lean | 4111165e275f4cdf5b0ce2ddfb30f85c4f791052 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_exists_normSections_mul_map_eq_norm_of_isFinite_of_isIntegrallyClosed (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_sectionsOf_baseChange_equiv_of_locallyTrivial.lean | 9ecbf892448ac238316cc65e3deebf9c565c9540 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_sectionsOf_baseChange_equiv_of_locallyTrivial (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_sectionsOf_baseChange_equiv_of_locallyTrivial.lean | 388d8c2c7004a639fe684e665c5910bb1a6f0acb | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_sectionsOf_baseChange_equiv_of_locallyTrivial (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_cech_sectionsOf_baseChange_equiv_of_locallyTrivial.lean | bbd38e9386a33054491e4ed17a5d8a66af6a2008 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_cech_sectionsOf_baseChange_equiv_of_locallyTrivial (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_cech_sectionsOf_baseChange_equiv_of_locallyTrivial.lean | c8728c77f298689c7bf195e96a9f88ca384484fd | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_cech_sectionsOf_baseChange_equiv_of_locallyTrivial (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_TwoAffineOpenCover_finrank_H0_sectionsOf_baseChange_eq_and_subsingleton_H1_iff.lean | b29b9cf72419be6ebf6fd2bcfb7dd39e3eec64fb | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_TwoAffineOpenCover_finrank_H0_sectionsOf_baseChange_eq_and_subsingleton_H1_iff (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_TwoAffineOpenCover_finrank_H0_sectionsOf_baseChange_eq_and_subsingleton_H1_iff.lean | 9d4f4f84596ade0d4433ade53159704e68f6b1f8 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_TwoAffineOpenCover_finrank_H0_sectionsOf_baseChange_eq_and_subsingleton_H1_iff (proof module) |
| Theorems/Thm_TwoChartCech_finrank_ker_baseChange_eq_of_field_extension.lean | 05d519c9be5d44f8571a0e22983deddad1a3eba4 | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_finrank_ker_baseChange_eq_of_field_extension (theorem wrapper) |
| P2M/Sol/S_TwoChartCech_finrank_ker_baseChange_eq_of_field_extension.lean | b50ee9c8105132fb4f14eb51ce3aab18183b4d78 | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_finrank_ker_baseChange_eq_of_field_extension (proof module) |
| Theorems/Thm_TwoChartCech_Mumford_finite_K0.lean | 73b6a674fe19850d8366993259f28c89fabca9ad | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_finite_K0 (theorem wrapper) |
| P2M/Sol/S_TwoChartCech_Mumford_finite_K0.lean | 3414e37c389545328a1c0fd72a13b7d61faa3186 | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_finite_K0 (proof module) |
| Theorems/Thm_TwoChartCech_Mumford_flat_K0.lean | c6aa0d021bd6aa645bdd5b960ee27576b01fcc1d | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_flat_K0 (theorem wrapper) |
| P2M/Sol/S_TwoChartCech_Mumford_flat_K0.lean | f08fc555369e4d8b0db859b2351a27895462991f | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_flat_K0 (proof module) |
| Theorems/Thm_TwoChartCech_Mumford_projective_K0.lean | e8d5cc805e77747383684a3e760eaef98b72b77e | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_projective_K0 (theorem wrapper) |
| P2M/Sol/S_TwoChartCech_Mumford_projective_K0.lean | 3966b1e15545c1d2f72ca75d121117d06cd7358c | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_projective_K0 (proof module) |
| Theorems/Thm_TwoChartCech_Mumford_bijective_kerMapBaseChange.lean | 6f7a9c7459c1c712c932690253d8b890aa5bed22 | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_bijective_kerMapBaseChange (theorem wrapper) |
| P2M/Sol/S_TwoChartCech_Mumford_bijective_kerMapBaseChange.lean | 5e012dd5fb214efda373e2bf096f1805bc4857ff | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_bijective_kerMapBaseChange (proof module) |
| Theorems/Thm_TwoChartCech_Mumford_bijective_cokerMapBaseChange.lean | ae35a6b4342ae6b8f4cf8bbbcd3629656c5446ec | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_bijective_cokerMapBaseChange (theorem wrapper) |
| P2M/Sol/S_TwoChartCech_Mumford_bijective_cokerMapBaseChange.lean | 7eea902a251c600347c124bca38b1d0e620356df | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_Mumford_bijective_cokerMapBaseChange (proof module) |
| Theorems/Thm_TwoChartCech_finite_ker_baseChange_of_finite_ker_of_finite_coker.lean | 7b36fb22b78e03c2b41222fcdb88542d4c5b5e11 | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_finite_ker_baseChange_of_finite_ker_of_finite_coker (theorem wrapper) |
| P2M/Sol/S_TwoChartCech_finite_ker_baseChange_of_finite_ker_of_finite_coker.lean | ae77e28c99fbd229e73c170c0e314cef7008e34a | S5 sheaf/frame/norm/Cech/K0 dependency: TwoChartCech_finite_ker_baseChange_of_finite_ker_of_finite_coker (proof module) |
| Theorems/Thm_Module_exists_mumfordTruncation_of_flat_complex.lean | b623c26d95d81dd778cf245981692926f139a64f | S5 sheaf/frame/norm/Cech/K0 dependency: Module_exists_mumfordTruncation_of_flat_complex (theorem wrapper) |
| P2M/Sol/S_Module_exists_mumfordTruncation_of_flat_complex.lean | 47fef9a5177273fe910a79fee669644da3d69dbb | S5 sheaf/frame/norm/Cech/K0 dependency: Module_exists_mumfordTruncation_of_flat_complex (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exteriorPower_map_app_unit_iotaMulti_eq_det_smul.lean | 0409b3230372bac612799d3cb8937cbccd71f946 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_exteriorPower_map_app_unit_iotaMulti_eq_det_smul (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exteriorPower_map_app_unit_iotaMulti_eq_det_smul.lean | 3de4bfe7cf34594d23b4ef22da61350f4cf53408 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_exteriorPower_map_app_unit_iotaMulti_eq_det_smul (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isFrameOn_sheafificationAdjunction_unit_iotaMulti.lean | ea9acec2d6404562a13d6438384c70766fe441ed | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_isFrameOn_sheafificationAdjunction_unit_iotaMulti (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isFrameOn_sheafificationAdjunction_unit_iotaMulti.lean | 14f41c81c4caee2d7b24aa63be4deb4f9923f945 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_isFrameOn_sheafificationAdjunction_unit_iotaMulti (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackTensorUnitObjIso_hom_app_pullbackLocalSection_unitSection.lean | c1498536fa8794f3fe5c69b3d789d352e19e96d7 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_pullbackTensorUnitObjIso_hom_app_pullbackLocalSection_unitSection (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackTensorUnitObjIso_hom_app_pullbackLocalSection_unitSection.lean | 75cc99eba4b60a02c373c0f486dc5878510c346b | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_pullbackTensorUnitObjIso_hom_app_pullbackLocalSection_unitSection (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_linearEquiv_sections_baseChange_of_locallyTrivial.lean | 7a86cdeaed8ca3d2f1c7b071f42a4a0c44ca79c6 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_exists_linearEquiv_sections_baseChange_of_locallyTrivial (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_linearEquiv_sections_baseChange_of_locallyTrivial.lean | a3619602c741271b5098b979f367f7c246bc9dd3 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_exists_linearEquiv_sections_baseChange_of_locallyTrivial (proof module) |
| Theorems/Thm_Module_ker_baseChange_le_range_and_finrank_eq_of_field_extension.lean | 044cc869f67c64300c1603bfb99e724d0f4068f8 | S5 sheaf/frame/norm/Cech/K0 dependency: Module_ker_baseChange_le_range_and_finrank_eq_of_field_extension (theorem wrapper) |
| P2M/Sol/S_Module_ker_baseChange_le_range_and_finrank_eq_of_field_extension.lean | 3c3df22cd62cf358fa311f5cc3b1814e387bf67b | S5 sheaf/frame/norm/Cech/K0 dependency: Module_ker_baseChange_le_range_and_finrank_eq_of_field_extension (proof module) |
| Theorems/Thm_Algebra_exists_monoidHom_algebraMap_eq_norm_of_isIntegrallyClosed.lean | f3f3ba0b7a90c61049f7de88446706e0a4059255 | S5 sheaf/frame/norm/Cech/K0 dependency: Algebra_exists_monoidHom_algebraMap_eq_norm_of_isIntegrallyClosed (theorem wrapper) |
| P2M/Sol/S_Algebra_exists_monoidHom_algebraMap_eq_norm_of_isIntegrallyClosed.lean | b46989cf55d1bce65ff9c25d25101396771ba227 | S5 sheaf/frame/norm/Cech/K0 dependency: Algebra_exists_monoidHom_algebraMap_eq_norm_of_isIntegrallyClosed (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_existsUnique_germToFunctionField_eq_of_iSup_eq.lean | 1acc360b8883845f8b78c3e0f8e7ccd2b8085429 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_existsUnique_germToFunctionField_eq_of_iSup_eq (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_existsUnique_germToFunctionField_eq_of_iSup_eq.lean | ad32c6853d0cea9adb5889a1d1d8001209d8dc33 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_existsUnique_germToFunctionField_eq_of_iSup_eq (proof module) |
| Theorems/Thm_Algebra_norm_algebraMap_eq_of_isPushout_of_isFractionRing.lean | c455b00da16fbd330fd72a0c1fad0c0979115ff2 | S5 sheaf/frame/norm/Cech/K0 dependency: Algebra_norm_algebraMap_eq_of_isPushout_of_isFractionRing (theorem wrapper) |
| P2M/Sol/S_Algebra_norm_algebraMap_eq_of_isPushout_of_isFractionRing.lean | f63bc767837a7ea1896ad60ca95a30011b117dc3 | S5 sheaf/frame/norm/Cech/K0 dependency: Algebra_norm_algebraMap_eq_of_isPushout_of_isFractionRing (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_of_locallyTrivial.lean | e159aafd11216606d68d8b9e4f583729d48d3ce9 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_of_locallyTrivial (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_of_locallyTrivial.lean | 03d08bf7eeab3709bc33e41d6d4bd5c851ab2dbc | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_isIso_fromTildeGamma_of_locallyTrivial (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isIso_baseChange_sections_of_isIso_fromTildeGamma.lean | 399d518802e34aa44eca0bd1ba30a9e569a0203a | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_isIso_baseChange_sections_of_isIso_fromTildeGamma (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isIso_baseChange_sections_of_isIso_fromTildeGamma.lean | cf430429acc4631cf8d58332bb8ad4a1ccb09423 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_isIso_baseChange_sections_of_isIso_fromTildeGamma (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_sheafify_mu_app_tensorSections.lean | f322b2117ce74b2f943cfaa8cfc7d786d943af5f | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_sheafify_mu_app_tensorSections (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_sheafify_mu_app_tensorSections.lean | 80517aec50fa4a388f5cf80d451be119fbced335 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_sheafify_mu_app_tensorSections (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_tensorHom_app_tensorSections.lean | fdac5a425b1745e9c4b980875ca56b59a9984641 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_tensorHom_app_tensorSections (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_tensorHom_app_tensorSections.lean | fb10bf7f02b7260114e7a80716acb91882000ee4 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_Scheme_Modules_tensorHom_app_tensorSections (proof module) |
| Theorems/Thm_Algebra_norm_one_tmul_eq_algebraMap_norm.lean | 86fcd98f288528f1632cc7c083b73d558e451dd0 | S5 sheaf/frame/norm/Cech/K0 dependency: Algebra_norm_one_tmul_eq_algebraMap_norm (theorem wrapper) |
| P2M/Sol/S_Algebra_norm_one_tmul_eq_algebraMap_norm.lean | 3776e415ce66cdb1f6af424f5f5b116aa9e2add8 | S5 sheaf/frame/norm/Cech/K0 dependency: Algebra_norm_one_tmul_eq_algebraMap_norm (proof module) |
| Theorems/Thm_AlgebraicGeometry_tilde_pullbackSpecIso_unit.lean | e8edec7fcf9027e913b6a4a1725decc10462aca9 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_tilde_pullbackSpecIso_unit (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_tilde_pullbackSpecIso_unit.lean | 430fb1226e975ab767d019738fa72a5a649e34e7 | S5 sheaf/frame/norm/Cech/K0 dependency: AlgebraicGeometry_tilde_pullbackSpecIso_unit (proof module) |
| Theorems/Thm_TopCat_Sheaf_isIso_of_isIso_app_of_isBasis.lean | 08c29c03c89a9ef929229e4db16a18123ffb67c4 | S5 sheaf/frame/norm/Cech/K0 dependency: TopCat_Sheaf_isIso_of_isIso_app_of_isBasis (theorem wrapper) |
| P2M/Sol/S_TopCat_Sheaf_isIso_of_isIso_app_of_isBasis.lean | 6467935a31229892150cb5be87370aff21e573e0 | S5 sheaf/frame/norm/Cech/K0 dependency: TopCat_Sheaf_isIso_of_isIso_app_of_isBasis (proof module) |

## 26. File-level pins for the S5 supersingular-place, genus/count and finite-flat norm-rank/DVR audit

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_ssJSet_finite.lean | 77e2320399e051445020d73396f7f83cce1702b2 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ssJSet_finite (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ssJSet_finite.lean | afe85c69d9a29c4dbece2d888f5f700f90788a1a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ssJSet_finite (proof module) |
| Theorems/Thm_ModularCurve_hasPrincipalDivisors_modularFunctionFieldC_of_perfectField.lean | 5dab797af0311bd2504c34c53d43ff74c83267e3 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_hasPrincipalDivisors_modularFunctionFieldC_of_perfectField (theorem wrapper) |
| P2M/Sol/S_ModularCurve_hasPrincipalDivisors_modularFunctionFieldC_of_perfectField.lean | ef75e12d87045f910fb47b947db57f730d0b222e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_hasPrincipalDivisors_modularFunctionFieldC_of_perfectField (proof module) |
| Theorems/Thm_ModularCurve_ssPlaces_nonempty.lean | b213406bb06faa609a1303dd9cecc01abada0e20 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ssPlaces_nonempty (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ssPlaces_nonempty.lean | 38540ca1298bd15a8c828408177f68585611c32f | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ssPlaces_nonempty (proof module) |
| Theorems/Thm_ModularCurve_genusFF_modularFunctionFieldBar_mul_add_one_eq_of_ssPlaces.lean | 80ea53b404368493460c2269317da15646578a7e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_genusFF_modularFunctionFieldBar_mul_add_one_eq_of_ssPlaces (theorem wrapper) |
| P2M/Sol/S_ModularCurve_genusFF_modularFunctionFieldBar_mul_add_one_eq_of_ssPlaces.lean | 6aef73aaa8f44cd3034ef2f2dcab59df076a6487 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_genusFF_modularFunctionFieldBar_mul_add_one_eq_of_ssPlaces (proof module) |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_fibreMap0_pi.lean | a4394903e71a8faebdc41645a3dad52bf474987c | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_fibreMap0_pi (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_fibreMap0_pi.lean | 04a237c63e416b67a0bace278f060415af0864fa | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_fibreMap0_pi (proof module) |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_finite_crossings.lean | e28ad9e4244e74b821df604909f05c110247dfa6 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_finite_crossings (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_finite_crossings.lean | 035f79885431f7cabc43016b4ccdf6b6144a82bc | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_finite_crossings (proof module) |
| Theorems/Thm_AlgebraicGeometry_exists_opens_flat_morphismRestrict_and_finrank_eq_and_mem_of_ringKrullDim_le_one_of_isFinite.lean | 6a64046d1d2e0fbab3a4b84215cd0ba5e061804c | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicGeometry_exists_opens_flat_morphismRestrict_and_finrank_eq_and_mem_of_ringKrullDim_le_one_of_isFinite (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_opens_flat_morphismRestrict_and_finrank_eq_and_mem_of_ringKrullDim_le_one_of_isFinite.lean | f84f6ba590ce5ead8d1fe29bc8cf98bc847e8f42 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicGeometry_exists_opens_flat_morphismRestrict_and_finrank_eq_and_mem_of_ringKrullDim_le_one_of_isFinite (proof module) |
| Theorems/Thm_AlgebraicGeometry_Smooth_isDomain_and_isIntegrallyClosed_stalk.lean | db17224c6906574fb0c7bd73d1258444ad127e4e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicGeometry_Smooth_isDomain_and_isIntegrallyClosed_stalk (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Smooth_isDomain_and_isIntegrallyClosed_stalk.lean | 800467c51f261c7ced9c81a9bbbafcbc3ece3ec0 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicGeometry_Smooth_isDomain_and_isIntegrallyClosed_stalk (proof module) |
| Theorems/Thm_AlgebraicGeometry_SmoothOfRelativeDimension_isDiscreteValuationRing_stalk_of_isClosed.lean | 41d34e573120df3cf2584303b9ebc50448625ac7 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicGeometry_SmoothOfRelativeDimension_isDiscreteValuationRing_stalk_of_isClosed (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_SmoothOfRelativeDimension_isDiscreteValuationRing_stalk_of_isClosed.lean | 8b6d34c815bfc5302223ed1611c59f6eb808a04a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicGeometry_SmoothOfRelativeDimension_isDiscreteValuationRing_stalk_of_isClosed (proof module) |
| Theorems/Thm_ModularCurve_genus_eq_genusFF_modularFunctionFieldBar.lean | 3859451a93a66beaac1b8a908187e2899fdcb875 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_genus_eq_genusFF_modularFunctionFieldBar (theorem wrapper) |
| P2M/Sol/S_ModularCurve_genus_eq_genusFF_modularFunctionFieldBar.lean | e92031948a49dc20f89777442650a9e1350fb35d | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_genus_eq_genusFF_modularFunctionFieldBar (proof module) |
| Theorems/Thm_ModularCurve_genus_modularFunctionFieldBar_eq_genusFormula.lean | 02d53b90377d902a85fc8a654ae393fcf8dc1a21 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_genus_modularFunctionFieldBar_eq_genusFormula (theorem wrapper) |
| P2M/Sol/S_ModularCurve_genus_modularFunctionFieldBar_eq_genusFormula.lean | 6cf39333d0f31e186c980ad3dcfa52162bba4374 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_genus_modularFunctionFieldBar_eq_genusFormula (proof module) |
| Theorems/Thm_ModularCurve_ssCountFormula_eq_genus.lean | 874843b282f4f28c632b28416d7499669b7b9e7b | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ssCountFormula_eq_genus (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ssCountFormula_eq_genus.lean | f1442c0e7d6e390aed75b48e454741bfa4a624ad | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ssCountFormula_eq_genus (proof module) |
| Theorems/Thm_ModularCurve_card_eq_ssCountFormula_of_ssPlaces.lean | 2bd63561a7c0ba902fc76e57d3ef4da804d8e7b5 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_card_eq_ssCountFormula_of_ssPlaces (theorem wrapper) |
| P2M/Sol/S_ModularCurve_card_eq_ssCountFormula_of_ssPlaces.lean | 58d63a65bab86875c35579db98d80ba5014ea74d | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_card_eq_ssCountFormula_of_ssPlaces (proof module) |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_pi.lean | ab842430af8db9b0900a41ddc6a60038265f617a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_pi (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_pi.lean | a4ff9c3562bed9b2bf7b5634fc134f515f52b487 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_isFinite_flat_finrank_pi (proof module) |
| Theorems/Thm_WeierstrassCurve_j_pow_q_sq_eq_j_of_forall_q_zsmul_eq_zero.lean | b0166697b41cdc2c359c4e497ebf5207668754b3 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_j_pow_q_sq_eq_j_of_forall_q_zsmul_eq_zero (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_j_pow_q_sq_eq_j_of_forall_q_zsmul_eq_zero.lean | d90a329883307491082addbba9c54e24cbc73ac0 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_j_pow_q_sq_eq_j_of_forall_q_zsmul_eq_zero (proof module) |
| Theorems/Thm_AlgebraicCurve_hasPrincipalDivisors_of_transcendental_of_isSeparable.lean | 6cde4c8342025ce10efd3d297e4efd0c327b1c22 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_hasPrincipalDivisors_of_transcendental_of_isSeparable (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_hasPrincipalDivisors_of_transcendental_of_isSeparable.lean | 058d2c5658e069444efd30510cd67e49fbccea17 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_hasPrincipalDivisors_of_transcendental_of_isSeparable (proof module) |
| Theorems/Thm_ModularCurve_theta_mul.lean | 3a5e34c2c78cb8c9b3f90105a1307241d3a292c3 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_theta_mul (theorem wrapper) |
| P2M/Sol/S_ModularCurve_theta_mul.lean | 1549f54b06a3d84f9a8d6c9d46ea24de451514ab | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_theta_mul (proof module) |
| Theorems/Thm_ModularCurve_theta_coeff.lean | 59671b5ef3f2b4102fb3aa91a3c70e2701b5e02f | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_theta_coeff (theorem wrapper) |
| P2M/Sol/S_ModularCurve_theta_coeff.lean | 04900fc0115ac49aeb4c021ae941e5418a2c85c2 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_theta_coeff (proof module) |
| Theorems/Thm_ModularCurve_coeff_jqModC_neg_one.lean | 372b8575532c40111b5b88d02ce9da227ae576b0 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_coeff_jqModC_neg_one (theorem wrapper) |
| P2M/Sol/S_ModularCurve_coeff_jqModC_neg_one.lean | 04b663118e6a69cd422b1805d56a4d6b777f578e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_coeff_jqModC_neg_one (proof module) |
| Theorems/Thm_ModularCurve_isIntegral_jqNModC_all.lean | b43b0da2bc19e6bb1cf1e7a125ae39e8a86eff5c | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_isIntegral_jqNModC_all (theorem wrapper) |
| P2M/Sol/S_ModularCurve_isIntegral_jqNModC_all.lean | 41e21a79b9f15d86fd98b35a92b0c92541623ba0 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_isIntegral_jqNModC_all (proof module) |
| Theorems/Thm_ModularCurve_ssJSet_nonempty.lean | 38011cb2f4988ac5aecac914dc046df0f95c5eee | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ssJSet_nonempty (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ssJSet_nonempty.lean | 92b50ce237035ba45d4ee3d577fcf2b111473ab8 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ssJSet_nonempty (proof module) |
| Theorems/Thm_ModularCurve_finiteDimensional_and_isSeparable_adjoin_jGeomGen_of_isSeparable_jqNModC.lean | 5088631bb00d85737d2dbd0a5e4502797008fe79 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_finiteDimensional_and_isSeparable_adjoin_jGeomGen_of_isSeparable_jqNModC (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finiteDimensional_and_isSeparable_adjoin_jGeomGen_of_isSeparable_jqNModC.lean | fc80e695b62c83b7268c2de42927f159e2f78741 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_finiteDimensional_and_isSeparable_adjoin_jGeomGen_of_isSeparable_jqNModC (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_sum_ramificationIndex_mul_inertiaDeg_fiberOver.lean | d55284d54b2c82e2555200ea01316ecb80378f54 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_sum_ramificationIndex_mul_inertiaDeg_fiberOver (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_sum_ramificationIndex_mul_inertiaDeg_fiberOver.lean | 7303132644652d7cedaa043392f92e548e0f1c96 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_sum_ramificationIndex_mul_inertiaDeg_fiberOver (proof module) |
| Theorems/Thm_ModularCurve_place_deg_eq_one_of_isAlgClosed.lean | 20be9d2648137863edf041c6adbffd5064313131 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_place_deg_eq_one_of_isAlgClosed (theorem wrapper) |
| P2M/Sol/S_ModularCurve_place_deg_eq_one_of_isAlgClosed.lean | 0ab2dcf6a45ba16ef2dc1fcd0c242a7bfcebef5b | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_place_deg_eq_one_of_isAlgClosed (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_isRational_iff_deg_eq_one.lean | a2a28d26e2ae4a5890f60387bd7ffbe78c8602a8 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_isRational_iff_deg_eq_one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_isRational_iff_deg_eq_one.lean | 5e0bcafc5dd5f24d74b0d5b4855de105882c1ff0 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_isRational_iff_deg_eq_one (proof module) |
| Theorems/Thm_ModularCurve_eq_charLGeomPlaceOfPoint_of_ord_pos.lean | 65917bd5de5008bb30a8bdad99568f27f4840bf7 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_eq_charLGeomPlaceOfPoint_of_ord_pos (theorem wrapper) |
| P2M/Sol/S_ModularCurve_eq_charLGeomPlaceOfPoint_of_ord_pos.lean | 778275dcd6cbfb6ad677c04be7ec3b81189080e8 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_eq_charLGeomPlaceOfPoint_of_ord_pos (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_ord_placeOfPoint_algebraMap.lean | 94ce0c4ff5601d65915e475371df27e4af9b5f26 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_RationalFunctionField_ord_placeOfPoint_algebraMap (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_ord_placeOfPoint_algebraMap.lean | 82cf1ae6eb84f3e9adce32c3592945d93341e0ea | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_RationalFunctionField_ord_placeOfPoint_algebraMap (proof module) |
| Theorems/Thm_ModularCurve_dedekindPsi_pos.lean | bf4ef8bf56b1efca2cd42472c2faf6772b57ba99 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_dedekindPsi_pos (theorem wrapper) |
| P2M/Sol/S_ModularCurve_dedekindPsi_pos.lean | f9c3dc37a665155317b7a7475caf53ca1ff21a0e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_dedekindPsi_pos (proof module) |
| Theorems/Thm_ModularCurve_isSeparable_jqNModC_of_natCast_ne_zero.lean | a71b9e70a4f4b6d0a0a2e09db57b9d6e4cdcd018 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_isSeparable_jqNModC_of_natCast_ne_zero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_isSeparable_jqNModC_of_natCast_ne_zero.lean | a4ce42e59730052f15bf4a65b5348937d46d4db0 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_isSeparable_jqNModC_of_natCast_ne_zero (proof module) |
| Theorems/Thm_ModularCurve_hasCanonicalDivisor_modularFunctionFieldBar.lean | 5293bfad8a120712ecbf84384b4ac92af21c216a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_hasCanonicalDivisor_modularFunctionFieldBar (theorem wrapper) |
| P2M/Sol/S_ModularCurve_hasCanonicalDivisor_modularFunctionFieldBar.lean | a7e4f83cb32b9c2924a5f9289d322db247d7bb61 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_hasCanonicalDivisor_modularFunctionFieldBar (proof module) |
| Theorems/Thm_AlgebraicCurve_hasPrincipalDivisors_of_finiteDimensional_of_isSeparable.lean | 608596719af2b0d6ee2084f99aef5e35dd97a710 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_hasPrincipalDivisors_of_finiteDimensional_of_isSeparable (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_hasPrincipalDivisors_of_finiteDimensional_of_isSeparable.lean | 7dcd95c07f5b920dfc58f4c418a18ac52d31514a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_hasPrincipalDivisors_of_finiteDimensional_of_isSeparable (proof module) |
| Theorems/Thm_WeierstrassCurve_Affine_Point_zsmul_some_eq_some_div.lean | b594f281671193b35e47d7f78251c0c174deffb6 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_Affine_Point_zsmul_some_eq_some_div (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_Affine_Point_zsmul_some_eq_some_div.lean | bea65fbc53e39a8432db1e9b21f4544a8cc58cf8 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_Affine_Point_zsmul_some_eq_some_div (proof module) |
| Theorems/Thm_WeierstrassCurve_Affine_evalEval_psi_sq.lean | 57cb1dd4290884e77b9b9d2277ca71d4116d6718 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_Affine_evalEval_psi_sq (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_Affine_evalEval_psi_sq.lean | 88a712dd26a79e8dcb9a9bab89de21c768a89c91 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_Affine_evalEval_psi_sq (proof module) |
| Theorems/Thm_WeierstrassCurve_Affine_Point_two_smul_some_eq_zero_iff.lean | 0256b4676bc26f4d19d42e2c853831f9ad7bf862 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_Affine_Point_two_smul_some_eq_zero_iff (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_Affine_Point_two_smul_some_eq_zero_iff.lean | 1842d3775a66f8dbaa6c2db15aa15916e92691af | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_Affine_Point_two_smul_some_eq_zero_iff (proof module) |
| Theorems/Thm_WeierstrassCurve_Psi2Sq_ne_zero_of_isElliptic.lean | 08244956ca275cc14ccfd160a4e6d79b337fee9f | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_Psi2Sq_ne_zero_of_isElliptic (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_Psi2Sq_ne_zero_of_isElliptic.lean | daa9d997bf998722da602a3d84078932dfa79b7b | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: WeierstrassCurve_Psi2Sq_ne_zero_of_isElliptic (proof module) |
| Theorems/Thm_ModularCurve_PhiGen_sum_qTwist_coeff.lean | 8cf26db80b3b43c9fa60860f7f8b06a0f457354a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_PhiGen_sum_qTwist_coeff (theorem wrapper) |
| P2M/Sol/S_ModularCurve_PhiGen_sum_qTwist_coeff.lean | 59084e47153885fd576b9ad34dff89aec4d12b31 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_PhiGen_sum_qTwist_coeff (proof module) |
| Theorems/Thm_ModularCurve_isIntegral_jqNModC_all_of_modularPolynomialFamily.lean | 97f5ffb30299d499b3d9fd0a9d6dca7e50cae8cf | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_isIntegral_jqNModC_all_of_modularPolynomialFamily (theorem wrapper) |
| P2M/Sol/S_ModularCurve_isIntegral_jqNModC_all_of_modularPolynomialFamily.lean | 9ee558c870fd25e3f45af201d9b465d9dc0564bd | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_isIntegral_jqNModC_all_of_modularPolynomialFamily (proof module) |
| Theorems/Thm_ModularCurve_modularPolynomialFamily.lean | c67bb830b85da5dce10585799c7df5916725a30f | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_modularPolynomialFamily (theorem wrapper) |
| P2M/Sol/S_ModularCurve_modularPolynomialFamily.lean | a93db85830601fe6b52b70a12be18024126cdd6e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_modularPolynomialFamily (proof module) |
| Theorems/Thm_ModularCurve_zero_mem_ssJSet_of_lt_five.lean | ab463c8def2d51775586d3546b778a3d5c82399d | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_zero_mem_ssJSet_of_lt_five (theorem wrapper) |
| P2M/Sol/S_ModularCurve_zero_mem_ssJSet_of_lt_five.lean | 25db727f92ac2cfb8796ddd718df5d12ecab9dac | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_zero_mem_ssJSet_of_lt_five (proof module) |
| Theorems/Thm_ModularCurve_card_eq_of_ssJSet.lean | 0113fccc00433930e9f7acca37c928c894bdc657 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_card_eq_of_ssJSet (theorem wrapper) |
| P2M/Sol/S_ModularCurve_card_eq_of_ssJSet.lean | 722025b608a88c97889a68799ac949410ebdf2cc | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_card_eq_of_ssJSet (proof module) |
| Theorems/Thm_ModularCurve_isSeparable_jqNModC_of_modularPolynomialData.lean | 21e00dd576921b5cf0da5ca20de4525bc8413d21 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_isSeparable_jqNModC_of_modularPolynomialData (theorem wrapper) |
| P2M/Sol/S_ModularCurve_isSeparable_jqNModC_of_modularPolynomialData.lean | 65151a4f749c28accbecfd557c6bb4c62369ca57 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_isSeparable_jqNModC_of_modularPolynomialData (proof module) |
| Theorems/Thm_ModularCurve_exists_modularPolynomialData_evalSymm.lean | 2ed19e1d0eb90ee2c44fba3ab98db2866e145bb8 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_exists_modularPolynomialData_evalSymm (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_modularPolynomialData_evalSymm.lean | b8a364f7612189f1c025e786e96a41fb54e5bf4e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_exists_modularPolynomialData_evalSymm (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_mem_iff_ord_nonneg.lean | 28962a3d5fe84d8106f077ce651a49e0dccdf82a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_mem_iff_ord_nonneg (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_mem_iff_ord_nonneg.lean | 27fa4c9a72aa74bfbca02622e3072656cb5b6c27 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_mem_iff_ord_nonneg (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_ord_nonneg_of_mem.lean | 55443a38ed3eba8828478ca3c95b7e6ec2fb9a01 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_ord_nonneg_of_mem (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_nonneg_of_mem.lean | 8fc44e77fd976bd4226a52ed63fd8595cadf7f28 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_ord_nonneg_of_mem (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_deg_eq_one_of_isAlgClosed.lean | ee6ac8b62a686fcd8e3ec2140ea9c63bd5d92339 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_deg_eq_one_of_isAlgClosed (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_deg_eq_one_of_isAlgClosed.lean | 1cecd4c222dc38a88d94816f1308070df751ef37 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_Place_deg_eq_one_of_isAlgClosed (proof module) |
| Theorems/Thm_ModularCurve_deg_ne_zero_modularFunctionFieldC.lean | fd58e1e6d1f93633e93634c48b2ce684ce9682f9 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_deg_ne_zero_modularFunctionFieldC (theorem wrapper) |
| P2M/Sol/S_ModularCurve_deg_ne_zero_modularFunctionFieldC.lean | 859af94695577c9db87df831780956e08e8a0da6 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_deg_ne_zero_modularFunctionFieldC (proof module) |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_isFinite_and_locallyOfFinitePresentation_pi.lean | af3d67b08566dd6d77a0581956e55f33dcf7185e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_isFinite_and_locallyOfFinitePresentation_pi (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_isFinite_and_locallyOfFinitePresentation_pi.lean | b5010a83528a35be8436f2d19f38aebd1034cabc | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_isFinite_and_locallyOfFinitePresentation_pi (proof module) |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_flat_pi.lean | f4af5fb2a3e88637d44bec8cb6372b2b87addeab | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_flat_pi (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_flat_pi.lean | 35b93639ffaaa110164b8b85b8b62015ff9ca90a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_flat_pi (proof module) |
| Theorems/Thm_ModularCurve_DRModelPackageLevel_finrank_pi_eq.lean | d0903df8ae7a964d90664a60c96ec739230cbcde | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_finrank_pi_eq (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRModelPackageLevel_finrank_pi_eq.lean | f98589859e386b0c7d4a83c73e830eae01d22086 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_DRModelPackageLevel_finrank_pi_eq (proof module) |
| Theorems/Thm_Algebra_Smooth_isDomain_and_isIntegrallyClosed_of_isIntegrallyClosed_of_isLocalization_atPrime.lean | 8f5ee55ab0ff0ddf0220b436d25c788e45cf72ac | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: Algebra_Smooth_isDomain_and_isIntegrallyClosed_of_isIntegrallyClosed_of_isLocalization_atPrime (theorem wrapper) |
| P2M/Sol/S_Algebra_Smooth_isDomain_and_isIntegrallyClosed_of_isIntegrallyClosed_of_isLocalization_atPrime.lean | 5200f6a589e4354c4378f217026c73f617908f72 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: Algebra_Smooth_isDomain_and_isIntegrallyClosed_of_isIntegrallyClosed_of_isLocalization_atPrime (proof module) |
| Theorems/Thm_Algebra_IsStandardSmoothOfRelativeDimension_isDiscreteValuationRing_localization_atPrime.lean | abee75f160da35768996810df4b3848e0d1a53e8 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: Algebra_IsStandardSmoothOfRelativeDimension_isDiscreteValuationRing_localization_atPrime (theorem wrapper) |
| P2M/Sol/S_Algebra_IsStandardSmoothOfRelativeDimension_isDiscreteValuationRing_localization_atPrime.lean | 632370f18546dff478b1aafbdd34fa3e6cf6284f | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: Algebra_IsStandardSmoothOfRelativeDimension_isDiscreteValuationRing_localization_atPrime (proof module) |
| Theorems/Thm_Module_exists_notMem_and_free_localizedModule_of_isIntegrallyClosed_of_ringKrullDim_le_one.lean | fa0ff100e7a6b0683bc46de652a4177e3a1078bc | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: Module_exists_notMem_and_free_localizedModule_of_isIntegrallyClosed_of_ringKrullDim_le_one (theorem wrapper) |
| P2M/Sol/S_Module_exists_notMem_and_free_localizedModule_of_isIntegrallyClosed_of_ringKrullDim_le_one.lean | cf66d636672d97cf2cce89ffdc621f632767e7ca | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: Module_exists_notMem_and_free_localizedModule_of_isIntegrallyClosed_of_ringKrullDim_le_one (proof module) |
| Theorems/Thm_AlgebraicCurve_infinite_setOf_isClosed_singleton.lean | e2fc02d2d0f0d83178d38a97fbf3cd1def36ecdf | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_infinite_setOf_isClosed_singleton (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_infinite_setOf_isClosed_singleton.lean | 92ad4286a8e0b38fe82205a1516c2f2594c9ccc4 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: AlgebraicCurve_infinite_setOf_isClosed_singleton (proof module) |
| Theorems/Thm_ModularCurve_le_dedekindPsi.lean | ab327f8abd28b9979cbfb104ca5bb00ff77193ae | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_le_dedekindPsi (theorem wrapper) |
| P2M/Sol/S_ModularCurve_le_dedekindPsi.lean | 1c0e01b02581e4b785eebbdb52643335cb09a634 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_le_dedekindPsi (proof module) |
| Theorems/Thm_ModularCurve_card_places_modularFunctionFieldFullC_over_eq_natCard_moduliPoint_j_eq.lean | bb612d7e0102922d2fdebf62d4acbd0a7a394b6e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_card_places_modularFunctionFieldFullC_over_eq_natCard_moduliPoint_j_eq (theorem wrapper) |
| P2M/Sol/S_ModularCurve_card_places_modularFunctionFieldFullC_over_eq_natCard_moduliPoint_j_eq.lean | 56a5649d4ecea48fe4f663a844bce053769a4a12 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_card_places_modularFunctionFieldFullC_over_eq_natCard_moduliPoint_j_eq (proof module) |
| Theorems/Thm_ModularCurve_natCard_moduliPoint_j_eq_eq_dedekindPsi_of_ne_zero.lean | 2c9ef3a2bfd5307ccd8bb6729b3e561edfd29b5a | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_natCard_moduliPoint_j_eq_eq_dedekindPsi_of_ne_zero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_natCard_moduliPoint_j_eq_eq_dedekindPsi_of_ne_zero.lean | dc085e9dd118d58bf26c0f214723a8f1f7a19d8e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_natCard_moduliPoint_j_eq_eq_dedekindPsi_of_ne_zero (proof module) |
| Theorems/Thm_ModularCurve_two_mul_natCard_moduliPoint_j_eq_1728_eq_dedekindPsi_add_nuTwo_of_ne_zero.lean | 7882725fb87e3ea94a726f581b1942b877faa609 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_two_mul_natCard_moduliPoint_j_eq_1728_eq_dedekindPsi_add_nuTwo_of_ne_zero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_two_mul_natCard_moduliPoint_j_eq_1728_eq_dedekindPsi_add_nuTwo_of_ne_zero.lean | 59e15f92d89b2c99dfde82be49134b1ea9fffba5 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_two_mul_natCard_moduliPoint_j_eq_1728_eq_dedekindPsi_add_nuTwo_of_ne_zero (proof module) |
| Theorems/Thm_ModularCurve_three_mul_natCard_moduliPoint_j_eq_zero_eq_dedekindPsi_add_two_mul_nuThree_of_ne_zero.lean | 23bcd45aae220851f337553512a557423cc5defe | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_three_mul_natCard_moduliPoint_j_eq_zero_eq_dedekindPsi_add_two_mul_nuThree_of_ne_zero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_three_mul_natCard_moduliPoint_j_eq_zero_eq_dedekindPsi_add_two_mul_nuThree_of_ne_zero.lean | 90b18a80a51de1568150a377c60403eb17e2b58e | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_three_mul_natCard_moduliPoint_j_eq_zero_eq_dedekindPsi_add_two_mul_nuThree_of_ne_zero (proof module) |
| Theorems/Thm_ModularCurve_ofNat1728_mem_ssJSet_iff.lean | 87bc0dfa725a2e2230b89582d145e1877672528b | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ofNat1728_mem_ssJSet_iff (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ofNat1728_mem_ssJSet_iff.lean | ce9eafabe3df865576b70ee4c45b531897f6dfca | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_ofNat1728_mem_ssJSet_iff (proof module) |
| Theorems/Thm_ModularCurve_zero_mem_ssJSet_iff.lean | 2c4514f7048c1d57c17188d0b9dc374725b6a7ed | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_zero_mem_ssJSet_iff (theorem wrapper) |
| P2M/Sol/S_ModularCurve_zero_mem_ssJSet_iff.lean | a1c547b23b95500779465daf4add7f0f57a0d0b1 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_zero_mem_ssJSet_iff (proof module) |
| Theorems/Thm_ModularCurve_nuTwo_prime.lean | 8265319ded5ea91142234d3ace61b64fed35ae9b | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_nuTwo_prime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_nuTwo_prime.lean | ad84d44cd757f8787d574c7c98ea0a724afdb6c6 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_nuTwo_prime (proof module) |
| Theorems/Thm_ModularCurve_nuThree_prime.lean | 5297b260cdbd9b09f9d137a734a6da622a667bd2 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_nuThree_prime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_nuThree_prime.lean | 7f884bf9ffc930076c3929ad944080e39ba00764 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_nuThree_prime (proof module) |
| Theorems/Thm_ModularCurve_card_eq_ssCountFormula_of_ssPlaces_of_lt_five.lean | 8e7ae9999061d570638605c00adfc813441c06c0 | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_card_eq_ssCountFormula_of_ssPlaces_of_lt_five (theorem wrapper) |
| P2M/Sol/S_ModularCurve_card_eq_ssCountFormula_of_ssPlaces_of_lt_five.lean | fe8f22f8e7e3f895bbb83243cec446102054cffc | S5 supersingular-place/divisor/genus and finite-flat norm rank/DVR dependency: ModularCurve_card_eq_ssCountFormula_of_ssPlaces_of_lt_five (proof module) |

## 27. File-level pins for the S5 dual-number/Ribet-matrix reduced-pullback audit

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_dualNumber_eq_comp_of_ker_ribetMatrix.lean | 8300cfbd75540d304f7913795f894d0b99d8b3a8 | S5 dual-number/Ribet-matrix reducedness: dual-number tangent criterion under the Ribet-matrix kernel condition (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_dualNumber_eq_comp_of_ker_ribetMatrix.lean | ecf8bb6fab276fc9b3a68b9d2b79cd4f88c02b7c | S5 dual-number/Ribet-matrix reducedness: relative-group-law pullback, inverse cancellation and base-change naturality (proof module) |
| Theorems/Thm_AlgebraicGeometry_isReduced_pullback_lift_of_forall_iff_exists_torus.lean | 42d8d04afeebde32cb5eec297d8b5009c56e9d3b | S5 dual-number/Ribet-matrix reducedness: split-torus criterion for reducedness of the paired pullback kernel (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_isReduced_pullback_lift_of_forall_iff_exists_torus.lean | 531500b12bdba356ad13026e0e01e691a2ae6aad | S5 dual-number/Ribet-matrix reducedness: closed-point and open-immersion proof for the pullback kernel (proof module) |
| Theorems/Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_nonempty_poincare_pullbackAlong_schemeHomOverComp_pullbackHom_iso_rigidify.lean | c87c53b73fbec2d5294b544af1c45bc54ad085a8 | S5 dual-number/Ribet-matrix reducedness: Poincare pullback and rigidification isomorphism (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_nonempty_poincare_pullbackAlong_schemeHomOverComp_pullbackHom_iso_rigidify.lean | 316c486eeb663ce8c7ded305b5e54d1e78faa6bb | S5 dual-number/Ribet-matrix reducedness: Poincare pullback to the unit and rigidification (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_nonempty_rigidify_iso_of_nonempty_pullback_iso_unit.lean | e8d5ad47db5b7e27fb0fd96845abc7e4e7953a9b | S5 dual-number/Ribet-matrix reducedness: rigidified-module isomorphism from a trivial pullback (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_nonempty_rigidify_iso_of_nonempty_pullback_iso_unit.lean | 751adb504843aee0707012aab5d6d25e02e921ae | S5 dual-number/Ribet-matrix reducedness: rigidified isomorphism via duality and pullback monoidality (proof module) |

## 28. File-level pins for the S5 Frobenius norm-pushforward dependency slice

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_LevelModel_ptsSp_symm_schemeHomOverComp_resPt_eq_reductionModL.lean | 1004c1f9c598582d07d03e3a52f8121b71cf9b1a | S5 Frobenius norm-pushforward: specialization-point identity with reduction map (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_LevelModel_ptsSp_symm_schemeHomOverComp_resPt_eq_reductionModL.lean | c864b155c094bb5fb018c2444f51cc73b166fa37 | S5 Frobenius norm-pushforward: properness/dominance argument identifying the specialization point (proof module) |
| Theorems/Thm_ModularCurve_reductionModL_smul_of_isFrobeniusAt.lean | 36e81c6891a3a0771f63d1a2ab816117dae4a4a5 | S5 Frobenius norm-pushforward: Galois action on reduction equals Frobenius pushforward (theorem wrapper) |
| P2M/Sol/S_ModularCurve_reductionModL_smul_of_isFrobeniusAt.lean | 8309cbfe0c8d45419d95616c6bbf392929acfdcf | S5 Frobenius norm-pushforward: constructs q-adic place and coefficient semilinear automorphism (proof module) |
| Theorems/Thm_ValuationSubring_exists_isFrobeniusAt_of_liesOverPrime.lean | 184dff899a7542c2eadb0acfa6d77215e17e38ff | S5 Frobenius norm-pushforward: decomposition-group Frobenius existence at a prime (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_exists_isFrobeniusAt_of_liesOverPrime.lean | bd12adb9f848a63454efd82d8e4797dd594826c3 | S5 Frobenius norm-pushforward: valuation-ring decomposition and residue-field Frobenius construction (proof module) |
| Theorems/Thm_AlgebraicCurve_Pic0_mem_closure_mk_single_sub_single.lean | bb3b007e589977cccd69f7e2df3758fe2932c38a | S5 Frobenius norm-pushforward: Pic0 generation by differences of rational places (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Pic0_mem_closure_mk_single_sub_single.lean | 5a000ff5113f4de80ff30c2f5e938f021cf181ae | S5 Frobenius norm-pushforward: degree-zero divisor decomposition into place differences (proof module) |
| Theorems/Thm_ModularCurve_isRational_place_modularFunctionFieldBar.lean | a7ac9fd60b6dcfe78deb1bc25c2bab4a525477e2 | S5 Frobenius norm-pushforward: rationality of modular-function-field places over algebraically closed constants (theorem wrapper) |
| P2M/Sol/S_ModularCurve_isRational_place_modularFunctionFieldBar.lean | e7965ec063908036d1bb1fa6a0c512bb7212515f | S5 Frobenius norm-pushforward: finite residue extension over algebraically closed constant field (proof module) |
| Theorems/Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_of_charP.lean | cbf6d5ce64bcb2193afcce8450e967c7ba7c12b7 | S5 Frobenius norm-pushforward: relative-dimension-one smoothness of the Igusa fibre pullback (theorem wrapper) |
| P2M/Sol/S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_pullback_of_charP.lean | f4f0202b3b947e5181c0844c46d882b1604eea3c | S5 Frobenius norm-pushforward: smooth descent along a surjective flat quasi-compact base change (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_schemeHomOver_barPt_comp_eq_of_isProper.lean | 8cb18c7cc60feefebccfd62931df82fbc0eaebf5 | S5 Frobenius norm-pushforward: valuative extension of a point along a proper model (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_schemeHomOver_barPt_comp_eq_of_isProper.lean | 1baa423e3a202f78372dd15129ef9be7fad7c549 | S5 Frobenius norm-pushforward: valuative criterion for universally closed morphisms (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_LevelModel_nonempty_poincare_pullbackAlong_ajZero_baseChange_iso_ofPoint.lean | 815e853f3849bb2f4b87a868a5204b3e9958eaf7 | S5 Frobenius norm-pushforward: Poincare line-bundle pullback isomorphism at a point (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_LevelModel_nonempty_poincare_pullbackAlong_ajZero_baseChange_iso_ofPoint.lean | 36c53580c1db518b08ae361605773cab16b9cc93 | S5 Frobenius norm-pushforward: base-change and invertible-kernel pullback argument (proof module) |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_LevelModel_fibrePt_eq_fibrePt_comp_frobenius_of_isFrobeniusAt.lean | 5448e9dd17d8df7dd76f70a3a7b5e437fac4d082 | S5 Frobenius norm-pushforward: fibre-point compatibility with residue Frobenius (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_LevelModel_fibrePt_eq_fibrePt_comp_frobenius_of_isFrobeniusAt.lean | 1831a19745c1cd428d1c6bbba7057b271bfcafcf | S5 Frobenius norm-pushforward: DR-level point/place equivalence and separatedness argument (proof module) |
| Theorems/Thm_AlgebraicGeometry_IsSeparated_eq_of_spec_map_subtype_comp_eq.lean | f963606c2683dd031a4c84ef45be26ff123d0cf0 | S5 Frobenius norm-pushforward: uniqueness of maps from a valuation ring into a separated scheme (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_IsSeparated_eq_of_spec_map_subtype_comp_eq.lean | 2e2970c943ef890daccfcdd37ba43cfd321da1af | S5 Frobenius norm-pushforward: uniqueness of valuative lifts from separatedness (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_isInvertible_ker_of_comp_eq_id.lean | 498891aba58b2e821d31582c1620fd8d9890039b | S5 Frobenius norm-pushforward: invertibility of section kernel for a smooth relative curve (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_isInvertible_ker_of_comp_eq_id.lean | b9b931abd74955fb8b5260340176a7242ead4f5d | S5 Frobenius norm-pushforward: local equation of a section and invertible Cartier kernel (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_nonempty_pullback_ker_pow_invModule_iso_of_isIso.lean | ea88e39f6bcc0f95e9dbf65480a4213291b486e2 | S5 Frobenius norm-pushforward: pullback of powers of section-kernel inverse modules (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_nonempty_pullback_ker_pow_invModule_iso_of_isIso.lean | 5ffc748287c4b0af5f10f65133ad769bac6df199 | S5 Frobenius norm-pushforward: kernel/comap, powers and pullback-module comparison (proof module) |
| Theorems/Thm_AlgebraicGeometry_SmoothOfRelativeDimension_descendsAlong_surjective_inf_flat_inf_quasiCompact.lean | e00ed21f30588409bdc487584cbdecf6797e022e | S5 Frobenius norm-pushforward: descent of relative-dimension smoothness (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_SmoothOfRelativeDimension_descendsAlong_surjective_inf_flat_inf_quasiCompact.lean | b80c597660af0417b9420fae80b6bb7ff4ffbba6 | S5 Frobenius norm-pushforward: standard-smooth/flat descent proof (proof module) |
| Theorems/Thm_ModularCurve_DRLevel_pointEquivPlace_comp_inv_of_fst_eq_frobenius_comp_eq_arithFrobC_smul.lean | 882521c1b0acd4037a3efc234af58ae4af8a73bf | S5 Frobenius norm-pushforward: DR-level point/place equivalence under Frobenius twist (theorem wrapper) |
| P2M/Sol/S_ModularCurve_DRLevel_pointEquivPlace_comp_inv_of_fst_eq_frobenius_comp_eq_arithFrobC_smul.lean | 2501df208af4dcaba7edc77fc7c4cdeea9a6846d | S5 Frobenius norm-pushforward: chart pin, function-field map and Frobenius twist identification (proof module) |
| Theorems/Thm_ModularCurve_IgusaScheme_isProper_and_smooth_and_geometricallyIntegral.lean | 179a8d5b66ca15660b68f03366c04aa77f11ad29 | S5 Frobenius norm-pushforward: proper, smooth and geometrically integral Igusa morphism (theorem wrapper) |
| P2M/Sol/S_ModularCurve_IgusaScheme_isProper_and_smooth_and_geometricallyIntegral.lean | be24d6ebd1610225b725e753b50c5d42730d442c | S5 Frobenius norm-pushforward: two-chart geometric and smoothness package (proof module) |
| Theorems/Thm_ModularCurve_JZero_divisible.lean | b4b8207d4a9ba123cfa162f7bdf9e0bcb9a2f0de | S5 Frobenius norm-pushforward: divisibility of the JZero group (theorem wrapper) |
| P2M/Sol/S_ModularCurve_JZero_divisible.lean | f9f85760148e243fa22f1e1c5865adcf7deef091 | S5 Frobenius norm-pushforward: Pic0/Hecke/period-lattice route to divisibility (proof module) |
| Theorems/Thm_ModularCurve_exists_transcendental_finiteDimensional_modularFunctionFieldBar.lean | 5d6b82aeeacdfd4ce96671c0fe2bf3de83c9ea22 | S5 Frobenius norm-pushforward: transcendental finite-dimensional generator for modular function field (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_transcendental_finiteDimensional_modularFunctionFieldBar.lean | 25371d580a9745391cdd958c82bdcdec668e838f | S5 Frobenius norm-pushforward: cuspidal-class and q-expansion generator construction (proof module) |
| Theorems/Thm_ModularCurve_frobeniusInputsModL.lean | f16f293a41d4fba7929e6927c4b705feb5e65f0e | S5 Frobenius norm-pushforward: finite Frobenius input package (theorem wrapper) |
| P2M/Sol/S_ModularCurve_frobeniusInputsModL.lean | 35073981a6cc1e4f8b467133ffc55967b03fb7b8 | S5 Frobenius norm-pushforward: function-field generation and norm/Frobenius identities (proof module) |
| Theorems/Thm_ModularCurve_isCurveOver_modularFunctionFieldBar.lean | c30c5dc4878b97b41cb01d285588d9980d5b146d | S5 Frobenius norm-pushforward: curve-over property of the algebraically closed modular function field (theorem wrapper) |
| P2M/Sol/S_ModularCurve_isCurveOver_modularFunctionFieldBar.lean | 7022a588bec023206a613f2653d24be5fd212609 | S5 Frobenius norm-pushforward: Laurent-base-change and Kähler-differential argument (proof module) |
| Theorems/Thm_ValuationSubring_exists_integral_mul_eq_of_liesOverPrime.lean | 1e563aefd3a6f5fe4038771e3418195a6ece3088 | S5 Frobenius norm-pushforward: integral multiple criterion in a valuation ring over a prime (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_exists_integral_mul_eq_of_liesOverPrime.lean | 0e4b40373ee1732eb099a5a74be8c29f1433bb97 | S5 Frobenius norm-pushforward: Dedekind/DVR denominator-clearing argument (proof module) |
| Definitions/Def_AlgebraicCurve_PlaceEvaluation.lean | 9e428bd69d7182dce8b516b96190cd29668faf97 | S5 Frobenius norm-pushforward: place residue evaluation and divisor evaluation definitions |
| Definitions/Def_AlgebraicCurve_RatFuncPlaces.lean | e11aba22c4abb3f66a4eac887ba8b870a5663cda | S5 Frobenius norm-pushforward: rational-function-field place dictionary and valuation structure |
| Definitions/Def_AlgebraicCurve_RelCartier.lean | 464989b5a3a316a0b24022c820a26cbf16134fe7 | S5 Frobenius norm-pushforward: relative Cartier-divisor and section-kernel infrastructure |
| Definitions/Def_AlgebraicGeometry_IdealSheafModuleMaps.lean | 8fc72773f72a4b313a23fc0a97a5923323421d99 | S5 Frobenius norm-pushforward: ideal-sheaf module pullback and comparison maps |

## 29. File-level pins for the S5 Poincare ideal-sheaf pullback subtree

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_comap_mul.lean | 7e6cecca8bc2e176b49c12586baf8984406dc5ef | S5 Poincare ideal-sheaf subtree: ideal-sheaf multiplication commutes with pullback (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_comap_mul.lean | 1aa30306b7784d3401596d8e7f0a517dad4d6122 | S5 Poincare ideal-sheaf subtree: affine pushout and tensor-product kernel proof for comap multiplication (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_pow.lean | 0d332b00e4efe060e587fde695d9fc953c8f4e56 | S5 Poincare ideal-sheaf subtree: powers of an invertible ideal sheaf remain invertible (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_pow.lean | f413b3744696e32303e814b679cf434e80dfa6c7 | S5 Poincare ideal-sheaf subtree: induction on powers using multiplication of invertible ideals (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_pullback_invModule_iso.lean | 0034de221c8a71c08e50b4e727773255226e22ff | S5 Poincare ideal-sheaf subtree: pullback inverse-module isomorphism for invertible ideal sheaves (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_pullback_invModule_iso.lean | 680ec6283044c96c37f12f51430f7dce3a39afc1 | S5 Poincare ideal-sheaf subtree: uses duality and tensor-unit rigidity after the pullback comparison isomorphism (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_isIso_pullbackModuleComparison.lean | 7e8f13b1ff8a4e39e8900ad5d4a2e34fe183e920 | S5 Poincare ideal-sheaf subtree: pullback module comparison is an isomorphism for invertible ideal sheaves (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_isIso_pullbackModuleComparison.lean | 5f0a0c549332324ee759986fe65a05085c079120 | S5 Poincare ideal-sheaf subtree: locally surjective comparison plus invertibility implies isomorphism (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_pullbackModuleComparison_locallySurjective.lean | 058a61d63f6e3d0f8b7a3fb04d8180070ffd32ee | S5 Poincare ideal-sheaf subtree: pullback module comparison is locally surjective (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_pullbackModuleComparison_locallySurjective.lean | b3c7ed7dc0b0ca2fdc00300e62180dfda1169b1a | S5 Poincare ideal-sheaf subtree: affine ideal-kernel and tensor-product argument using the range of module inclusion (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_of_locallySurjective.lean | b06e055120e2603267def14e64604305f51f9431 | S5 Poincare ideal-sheaf subtree: locally surjective map between invertible modules is an isomorphism (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_of_locallySurjective.lean | a098f760335d912299864c6d6b63208e941b51c2 | S5 Poincare ideal-sheaf subtree: local trivialization and sheafwise isomorphism criterion (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_isInvertible_module.lean | 3b03f8bbc67cb7d737d0d226e0d24e98b514905e | S5 Poincare ideal-sheaf subtree: invertible ideal sheaf defines an invertible module (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_isInvertible_module.lean | 8787a974e72dc877f930fa173350e97bfc6cbae2 | S5 Poincare ideal-sheaf subtree: local principal generators yield a locally free rank-one module (proof module) |
| Theorems/Thm_CategoryTheory_MonoidalCategory_nonempty_iso_of_tensor_iso_tensorUnit.lean | 1fa5770a7872b1db68e688be89b37c5537a98272 | S5 Poincare ideal-sheaf subtree: cancel an equivalence from nonempty tensor-unit isomorphisms (theorem wrapper) |
| P2M/Sol/S_CategoryTheory_MonoidalCategory_nonempty_iso_of_tensor_iso_tensorUnit.lean | d9c1f1e8ca360fc840031d0f42b89ac88fc578e5 | S5 Poincare ideal-sheaf subtree: braided monoidal coherence argument (proof module) |
| Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_range_moduleIota_app_and_injective.lean | 791b957dbe2205edde16434e229453ba9b9b28ca | S5 Poincare ideal-sheaf subtree: range of ideal-sheaf module inclusion and its injectivity (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_range_moduleIota_app_and_injective.lean | 33d44380bc33463a92e0f45d346f0964a60a1088 | S5 Poincare ideal-sheaf subtree: identifies ideal sections with the kernel of the quotient-scheme map (proof module) |

## 30. File-level pins for the S5 Igusa local-geometry dependency slice

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicGeometry_smoothOfRelativeDimension_of_irreducibleSpace.lean | 7ce783274ae4915dce4d506840e986012dd20b7f | S5 Igusa local geometry: relative-dimension theorem for a smooth morphism over an irreducible space |
| P2M/Sol/S_AlgebraicGeometry_smoothOfRelativeDimension_of_irreducibleSpace.lean | 8fdd1029e05138c4cf6a7f6c32a899b078766f1d | S5 Igusa local geometry: standard-smooth localization and dimension argument |
| Theorems/Thm_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_igusaTo_of_smooth_fiber.lean | 043502f58f731b29695f10ee5b4fe84a74e3fd9a | S5 Igusa local geometry: relative-dimension-one smoothness of the Igusa morphism from smooth fibres |
| P2M/Sol/S_ModularCurve_IgusaScheme_smoothOfRelativeDimension_one_igusaTo_of_smooth_fiber.lean | 36bfd341fcc5c57de88fd7485d7d5d05392d1e4c | S5 Igusa local geometry: applies the smooth-fibre relative-dimension criterion |
| Theorems/Thm_ModularCurve_IgusaScheme_flat_igusaTo.lean | 1e45420ef6280b67cfbdc3bf98550dbd7814bfc1 | S5 Igusa local geometry: flatness of the Igusa morphism |
| P2M/Sol/S_ModularCurve_IgusaScheme_flat_igusaTo.lean | 4259fb89a6725f662c14dd9f50f4a1774f16a107 | S5 Igusa local geometry: torsion-free algebra over a Dedekind base and the pinned principal-ideal-ring criterion |
| Theorems/Thm_ModularCurve_IgusaScheme_isIntegral.lean | 5823f2dd455580620d4ec56af0ea59f120855ca3 | S5 Igusa local geometry: integrality of the Igusa scheme |
| P2M/Sol/S_ModularCurve_IgusaScheme_isIntegral.lean | 12872cdf794cc4a6a119525296ae8783c85adb7a | S5 Igusa local geometry: irreducibility from the overlapping charts and reducedness of the scheme |

## 31. File-level pins for the S5 Igusa generic-fibre chart-isomorphism audit

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_IgusaScheme_exists_algEquiv_tensor_chartAlg_chartRing.lean | 9829c320a8dc8ae3a6c3c14875d65703c354bd38 | S5 Igusa generic-fibre chart dependency: theorem wrapper for algebra isomorphisms between the two Igusa chart algebras after base change |
| P2M/Sol/S_ModularCurve_IgusaScheme_exists_algEquiv_tensor_chartAlg_chartRing.lean | 067b183f149e674217a343f101dca0557869d0bc | S5 Igusa generic-fibre chart dependency: constructs the finite and infinite chart-ring algebra equivalences and proves coefficient-embedding compatibility |
| Theorems/Thm_ModularCurve_IgusaScheme_exists_genericFibreIso_galoisCompat_of_algEquiv_chartAlg_chartRing.lean | df9d5957b536c277c720683df0ac81b27c760d6e | S5 Igusa generic-fibre chart dependency: theorem wrapper for the generic-fibre curve-model isomorphism and arithmetic Galois compatibility |
| P2M/Sol/S_ModularCurve_IgusaScheme_exists_genericFibreIso_galoisCompat_of_algEquiv_chartAlg_chartRing.lean | a85afe662613661540736de5bd227dd80ce99aaf | S5 Igusa generic-fibre chart dependency: constructs the generic-fibre isomorphism from chart algebra equivalences and verifies the Galois action on point-place correspondence |

## 32. File-level pins for the S5 Igusa coefficient and transcendence inputs

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_coeffEmb_jq.lean | deb646f6cc681bc0213e1f390de646ee47e93ff9 | S5 Igusa generic-fibre field input: coefficient embedding of the rational q-series into the modular-function coefficient field |
| P2M/Sol/S_ModularCurve_coeffEmb_jq.lean | 69064790f26dbec195c6ab07027ea1ea2d0c4549 | S5 Igusa generic-fibre field input: identifies the coefficient embedding with jqModC and proves q-expansion coefficient identities |
| Theorems/Thm_AlgebraicCurve_finiteDimensional_adjoin_of_transcendental.lean | ef244d8a2107b6ecb930fdf4111aa099007aaf97 | S5 Igusa generic-fibre field input: transfers finite-dimensionality from one simple adjunction to any transcendental generator |
| P2M/Sol/S_AlgebraicCurve_finiteDimensional_adjoin_of_transcendental.lean | aada242d6582806405e5b7a17b94839cdd915cb9 | S5 Igusa generic-fibre field input: transcendence-basis and algebraic-closure proof for the finite-dimensionality transfer |
| Theorems/Thm_AlgebraicCurve_IsCurveOver_exists_separating_transcendental.lean | c61a7add539bf48c993fc48c5b2a3d9456e1b534 | S5 Igusa generic-fibre field input: existence of a separating transcendental generator for an essentially finite-type curve-over extension |
| P2M/Sol/S_AlgebraicCurve_IsCurveOver_exists_separating_transcendental.lean | 9efacdf9fdd038fb93f1cd9db97aacfb87199f0b | S5 Igusa generic-fibre field input: constructs a separating transcendental element using transcendence degree and Kähler differentials |

## 33. File-level pins for the S5 curve-over and rational-function-field Place audit

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_isCurveOver_iff_exists_transcendental_finiteDimensional.lean | 966251a95718c0ca8abacfd3e98e577fcadd7d07 | S5 curve-over/rational-function-field: curve-over criterion equivalent to a transcendental finite-dimensional generator (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_isCurveOver_iff_exists_transcendental_finiteDimensional.lean | f634998af6ab16060e3007a2b4d5aa9a6198d840 | S5 curve-over/rational-function-field: combines the separating-transcendental existence theorem with the converse construction (proof module) |
| Theorems/Thm_AlgebraicCurve_isCurveOver_of_transcendental.lean | de9497cd2a1d914b68e004ced2302d0229f93195 | S5 curve-over/rational-function-field: constructs curve-over structure from a transcendental generator (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_isCurveOver_of_transcendental.lean | 42d19a423f45dfc520b84529df0b0797b849b8bc | S5 curve-over/rational-function-field: combines principal divisors, finite residue fields, rational-function-field structure and Kähler rank one (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_finite_residueField_of_finiteDimensional.lean | 196412ffc61a1cc977e6827c86c6496d4b0fc431 | S5 curve-over/rational-function-field: finite residue-field extension under a finite-dimensional field extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_finite_residueField_of_finiteDimensional.lean | b7f0cc0d5743e0046039342cbd9e6ab6db1d820f | S5 curve-over/rational-function-field: lifts residue-field linear independence into the field extension (proof module) |
| Theorems/Thm_AlgebraicCurve_instIsCurveOverRatFunc.lean | f953b3a186373043764f5dd0b4d4349a586d7592 | S5 curve-over/rational-function-field: curve-over structure for a rational-function field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_instIsCurveOverRatFunc.lean | a626ea2346647b89be38ad9307496d6d49c32be5 | S5 curve-over/rational-function-field: uses place classification, degree at infinity and principal-divisor degree (proof module) |
| Theorems/Thm_AlgebraicCurve_kaehlerRankOne_of_transcendental.lean | de615747aa0e8435e9cd4c3a8617341c7a6d414d | S5 curve-over/rational-function-field: rank-one Kähler differentials for transcendental field extensions (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_kaehlerRankOne_of_transcendental.lean | ff041fc03ed228067532f725c601a4e6b9c546e6 | S5 curve-over/rational-function-field: constructs polynomial/rational-function differential bases and transfers them up the tower (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_eq_ofHeightOneSpectrum_or_eq_placeInfty.lean | 59025717c8409bc2ad3b9e7729d4f8cb7d552981 | S5 curve-over/rational-function-field: classifies a place as a finite polynomial place or infinity (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_eq_ofHeightOneSpectrum_or_eq_placeInfty.lean | c249a7f02dbcd2891f8ffde8fef9e753fcb4642b | S5 curve-over/rational-function-field: uses the characterization of the unique place outside finite height-one places (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_deg_placeInfty.lean | b8ccc888923fc6a12add989917a39b0b128618a7 | S5 curve-over/rational-function-field: degree of the place at infinity is one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_deg_placeInfty.lean | d0ce4d06b276f467616953f16657b912590d9a13 | S5 curve-over/rational-function-field: combines non-coincidence and valuation-theoretic degree one (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_hasPrincipalDivisors.lean | 7d0f359e7938d1263f36cc4c4fd57c87423de4a9 | S5 curve-over/rational-function-field: principal divisors on a rational-function field have degree zero (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_hasPrincipalDivisors.lean | 691bdf4bfdddf98ff334ad02aa1b6b24926c462d | S5 curve-over/rational-function-field: uses finite support of orders and the degree-zero calculation (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_eq_placeInfty_iff_forall_ne_ofHeightOneSpectrum.lean | ef40df8609155bf54ea28a1dcf7789b3e19f4f2a | S5 curve-over/rational-function-field: characterizes infinity by avoiding all finite height-one polynomial places (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_eq_placeInfty_iff_forall_ne_ofHeightOneSpectrum.lean | e5221a5d3a74ead07d6707551dd71fc8ea72555f | S5 curve-over/rational-function-field: combines the non-coincidence and uniqueness criteria (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_placeInfty_ne_ofHeightOneSpectrum.lean | 7eb42890248bc9d413d34c40c160b58a3b573c1e | S5 curve-over/rational-function-field: infinity differs from every finite polynomial place (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_placeInfty_ne_ofHeightOneSpectrum.lean | cb98db1375b79c1cd75d61940aaa5c95211516ce | S5 curve-over/rational-function-field: compares the infinity and finite-place valuation rings (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_subsingleton_setOf_forall_ne_ofHeightOneSpectrum.lean | ea02728651b3a392ee4dc074d9c67d2f3f9c528f | S5 curve-over/rational-function-field: uniqueness of a place avoiding all finite height-one polynomial places (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_subsingleton_setOf_forall_ne_ofHeightOneSpectrum.lean | 2d283a1b1d3f22877bb6df473cd66776a591b779 | S5 curve-over/rational-function-field: Ostrowski and Dedekind factorization valuation argument (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_deg_eq_one_of_forall_ne_ofHeightOneSpectrum.lean | cd33f7f17255547d043dcd0a56f4c592f1f135cb | S5 curve-over/rational-function-field: degree one for a place avoiding all finite polynomial places (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_deg_eq_one_of_forall_ne_ofHeightOneSpectrum.lean | 50a81051635bc252649a14773c35f8dde409e1a0 | S5 curve-over/rational-function-field: identifies its valuation subring with infinity and computes degree (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_finite_setOf_ord_ne_zero.lean | fd7578c04b21f3ff334d5817644fe1323808fce3 | S5 curve-over/rational-function-field: finite support of the order of a rational function (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_finite_setOf_ord_ne_zero.lean | efd81ebc9974e35a6f9d5a2af4ad27e1af93cdef | S5 curve-over/rational-function-field: polynomial factorization and valuation comparison (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_degree_eq_zero_of_forall_eq_ord.lean | 3d8537b07699c4380226bd4d74371647d6e97050 | S5 curve-over/rational-function-field: degree zero for the divisor associated to a rational-function order (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_degree_eq_zero_of_forall_eq_ord.lean | 635c62a3d024d561510eee26cff76227a71cae65 | S5 curve-over/rational-function-field: reduces to polynomial algebra-map and finite-support cases (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_degree_eq_zero_of_forall_eq_ord_algebraMap.lean | 8b55c0a44a5da96f4b2cda17e56ab31bca145885 | S5 curve-over/rational-function-field: degree-zero calculation for a polynomial algebra-map divisor (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_degree_eq_zero_of_forall_eq_ord_algebraMap.lean | 3d9257d0d6a30fe6b71c74760bf538313ba0f530 | S5 curve-over/rational-function-field: sums orders over irreducible factors and balances the infinity contribution (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_toValuationSubring_eq_of_forall_ne_ofHeightOneSpectrum.lean | 2a43b86b7bbd4f8005f23084b8935273b9534870 | S5 curve-over/rational-function-field: valuation subring of the exceptional place equals the infinity valuation ring (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_toValuationSubring_eq_of_forall_ne_ofHeightOneSpectrum.lean | dd3dc366701d1ed2d2dacf0bca3fe5ff894ba6c0 | S5 curve-over/rational-function-field: uses adic valuation, rank-one discreteness and triviality on constants (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_isEquiv_adicValuation_of_valuationSubring_eq.lean | f5e6af774b19fa3e7fb35de8a52917e6f203899a | S5 curve-over/rational-function-field: equivalence of place and adic valuations with the same valuation subring (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_isEquiv_adicValuation_of_valuationSubring_eq.lean | e2460a28e812353c142672a446d5a210d225471b | S5 curve-over/rational-function-field: derives valuation equivalence from equality of valuation rings (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_mem_maximalIdeal_iff_adicValuation_lt_one.lean | c6fdbb9657f3f1ca8f00c1ade383aa690665cd32 | S5 curve-over/rational-function-field: maximal-ideal membership via strict adic valuation inequality (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_mem_maximalIdeal_iff_adicValuation_lt_one.lean | 115e02defa428be7ba72d6555c01daed6c2cc46a | S5 curve-over/rational-function-field: translates valuation-subring membership to the local maximal ideal (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_adicValuation_valuationSubring.lean | eec7d4181423f89981482247f3b35e30685dbb98 | S5 curve-over/rational-function-field: adic valuation induces the original place valuation subring (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_adicValuation_valuationSubring.lean | 8dbbbf1257b6d220cbd61823c3f87c3db8bd4e6c | S5 curve-over/rational-function-field: constructs the adic valuation/subring equivalence (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_adicValuation_isRankOneDiscrete.lean | bc56d2cc49e7c1cc08694aa2f2edced582562e07 | S5 curve-over/rational-function-field: rank-one discreteness of the adic valuation (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_adicValuation_isRankOneDiscrete.lean | 41d639552cd65db6cb9d0610dda6f7bc27c990ed | S5 curve-over/rational-function-field: derives rank-one discreteness from the valuation-ring structure (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_adicValuation_isTrivialOn.lean | 90687a406a35313b7c35842c6da8e770e4ec59fc | S5 curve-over/rational-function-field: adic valuation trivial on the constant field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_adicValuation_isTrivialOn.lean | be1d173a82a140186c396c6f67c73181ca1d30c2 | S5 curve-over/rational-function-field: uses the unit property of nonzero constants (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_exists_forall_ne_ofHeightOneSpectrum.lean | e59b008eaacd50b77a72e7d445944e4755f196c3 | S5 curve-over/rational-function-field: existence of the exceptional place outside all finite height-one polynomial places (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_exists_forall_ne_ofHeightOneSpectrum.lean | fa7d549826d872de4c2f9f5d370a389a2b3bbff0 | S5 curve-over/rational-function-field: constructs the infinity valuation and proves uniqueness (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_ord_ofHeightOneSpectrum_of_span.lean | 3df28493869da48c7dec87cc091bbff141bbe755 | S5 curve-over/rational-function-field: order formula at a height-one place generated by an irreducible polynomial (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_ord_ofHeightOneSpectrum_of_span.lean | 99e34225c77a21bdd2dc0607a42a0165a0c10704 | S5 curve-over/rational-function-field: converts polynomial valuation into the negative logarithm of adic valuation (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_ord_eq_neg_intDegree_of_forall_ne_ofHeightOneSpectrum.lean | bced126bf128923d7aeeb55bfd9c5083463052c7 | S5 curve-over/rational-function-field: order at the exceptional place equals negative integer degree (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_ord_eq_neg_intDegree_of_forall_ne_ofHeightOneSpectrum.lean | c8c2f9e23d658c0ac66389d8ecb69cdde2a118b1 | S5 curve-over/rational-function-field: uses infinity valuation-ring identity and the order/logarithm formula (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_deg_ofHeightOneSpectrum.lean | c8b78ffae2bc3f8de48b6b0c33865f49e0983521 | S5 curve-over/rational-function-field: degree of a finite height-one place (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_deg_ofHeightOneSpectrum.lean | 2cc3f4c81ad38dc640eca80cb52572630c29769d | S5 curve-over/rational-function-field: uses maximal-ideal and adic-valuation equivalences to calculate residue degree (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_ord_ofHeightOneSpectrum_ne_zero_iff.lean | e967eaf3eb5cdcb7e6ddeab4c56078a0f945f7a8 | S5 curve-over/rational-function-field: criterion for order nonvanishing at a finite height-one place (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_ofHeightOneSpectrum_ne_zero_iff.lean | 21c84ef28b2b6dc700662e980a0ff4551096a0c0 | S5 curve-over/rational-function-field: reduces order nonvanishing to polynomial divisibility (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_ord_algebraMap.lean | bcf8ac1cb378b759311e429ffb6180b5d1e20878 | S5 curve-over/rational-function-field: order of an algebra-map image at a place (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_algebraMap.lean | fe614b03f7209494ea76df178a76552ff63b57f8 | S5 curve-over/rational-function-field: divisor-order compatibility for polynomial algebra maps (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_ord_ofHeightOneSpectrum_eq_neg_log.lean | 37b86ffb4724a8444ba8fe33f26630be913bd2dd | S5 curve-over/rational-function-field: order at a finite height-one place as negative logarithm of adic valuation (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_ord_ofHeightOneSpectrum_eq_neg_log.lean | cc1287fca8332742ff3b14683a0ef385c5fe95fa | S5 curve-over/rational-function-field: reduces to valuation-ring and uniformizer calculation (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_ord_eq_neg_log_of_valuationSubring_eq.lean | acd024741894b8d077975b7ed762bc60a6895f04 | S5 curve-over/rational-function-field: place-order logarithm formula from a normalized uniformizer (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_eq_neg_log_of_valuationSubring_eq.lean | 1a98de276e566538ba7532a7a04f0195ae14237a | S5 curve-over/rational-function-field: translates valuation values into integer orders by logarithm (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_mem_iff_adicValuation_le_one.lean | 7c86ed950e8da95a279c5346d805335a5f5707cf | S5 curve-over/rational-function-field: valuation-subring membership iff adic valuation is at most one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_mem_iff_adicValuation_le_one.lean | ea715570dea42c38e1a3b86d8eac2b1f029287e9 | S5 curve-over/rational-function-field: unpacks the valuation-subring definition and place valuation (proof module) |
| Theorems/Thm_AlgebraicCurve_Place_isEquiv_adicValuation_ofHeightOneSpectrum.lean | 96fb125b44a7f718b2e0ba21cf415600ed122f89 | S5 curve-over/rational-function-field: finite height-one place is equivalent to its polynomial adic valuation (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_isEquiv_adicValuation_ofHeightOneSpectrum.lean | 58f4bcd0fdb75e924bb9c8165d03ab7c16affbf9 | S5 curve-over/rational-function-field: matches the finite-place valuation subring with prime-ideal localization (proof module) |
| Definitions/Def_AlgebraicCurve_RatFuncPlaceInfty.lean | 20593d045263fe2292cc1b9f0811c68f4f89d6d8 | S5 curve-over/rational-function-field supporting definition: exceptional place at infinity from the rational-function infinity valuation |
| Definitions/Def_AlgebraicCurve_RatFuncPlaceClassification.lean | caee0ccae148097a17229b920ba78c05d0ad85ae | S5 curve-over/rational-function-field supporting definition: finite/infinite place classification over algebraically closed constants and the option equivalence |

## 34. File-level pins for the S5 jBar/jNBar essential-finite-type audit

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_essFiniteType_modularFunctionFieldBar.lean | 5f08b0221ea2930329fdb3781984f07023b6f1e2 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: essential finite type of the algebraic-closure modular function field (theorem wrapper) |
| P2M/Sol/S_ModularCurve_essFiniteType_modularFunctionFieldBar.lean | 4f66e96bf792dcc48d9b3bc00d661c904cbfe885 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: deduces finite generation from the equality of the field generated by jBar and jNBar (proof module) |
| Theorems/Thm_ModularCurve_adjoin_jBar_jNBar_eq_top.lean | 52e0a79f23c1865df8601156c68a9fe541f90116 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: the intermediate field generated by jBar and jNBar is the full modular function field (theorem wrapper) |
| P2M/Sol/S_ModularCurve_adjoin_jBar_jNBar_eq_top.lean | fce64fc36e3703669bd2fafbb743306d63215f61 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: uses modular-function-field equality, Laurent base change, Puiseux ramification and Place/valuation extension arguments |
| Theorems/Thm_ModularCurve_modularFunctionField_eq_full.lean | b46262d9cbe93b768846317099f51e7af7cce474 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: equality of the modular function field and its full q-expansion field (theorem wrapper) |
| P2M/Sol/S_ModularCurve_modularFunctionField_eq_full.lean | a0c3743dda22687a5f30d04665149185856ce9f3 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: q-expansion, PhiGen splitting, minimal-polynomial and relative-rank argument |
| Theorems/Thm_ModularCurve_laurentBaseChange_adjoin.lean | 1eb3cb6d1b39fb9ad8c7595eb22a708e8062f105 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: Laurent-series base change commutes with adjoining a set of coefficients (theorem wrapper) |
| P2M/Sol/S_ModularCurve_laurentBaseChange_adjoin.lean | cdba92d7b4a904ebb5b0e6633e8baba0142fd52d | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: direct field-adjoin and coefficient-embedding identity (proof module) |
| Theorems/Thm_HahnSeries_mem_puiseuxRamSubfield_iff.lean | 8c60425b9eb707258bc3c1817493ff8ea437a1ed | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: membership criterion for the Puiseux ramification subfield (theorem wrapper) |
| P2M/Sol/S_HahnSeries_mem_puiseuxRamSubfield_iff.lean | 73105b5a2861e028834d45350872806e545b407b | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: constructs the ramification-scaled Hahn-series section and characterizes its image |
| Theorems/Thm_AlgebraicCurve_Place_exists_ord_mul_eq_order_of_hasRamBound.lean | c02dc4d75a80923f1b599babdb3ad9431f57229c | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: existence of an element with order controlled by the prescribed ramification bound (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_ord_mul_eq_order_of_hasRamBound.lean | 10e4ba585cea2de57c6e10082153976fed758e1e | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: constructs a discrete valuation-ring uniformizer and derives the required order multiple |
| Theorems/Thm_AlgebraicCurve_Place_exists_algEquiv_smul_eq_of_restrict_eq.lean | f2ce26c4d852b1007723cb2778b3b44b029c93bf | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: existence of an algebraic equivalence matching a prescribed place restriction (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_algEquiv_smul_eq_of_restrict_eq.lean | f5247715c5afd4a3a6cfd3b6240e438bc73e1967 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: compares place restrictions and constructs a compatible semilinear automorphism |
| Theorems/Thm_AlgebraicCurve_Place_exists_restrict_eq.lean | 6e734d6006c36082f8b35c46c942b19b55775f95 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: existence of a place extension with the required restriction (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_restrict_eq.lean | 485c76ca43677069bf99d287ded8576258ef48fe | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: uses the finite ramification-index and inertia-degree sum over the restricted place |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_ord_placeInfty_algebraMap.lean | 1659d0e9182b3d7bf1738302ef044ce16fb01508 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: order at infinity of a polynomial algebra-map image is negative polynomial degree (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_ord_placeInfty_algebraMap.lean | 4b1d31151fc4f1a1bf94eb9c13bbeddcbc03b02a | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: reduces the algebra-map order to the order/degree formula at the infinity place |
| Theorems/Thm_HahnSeries_isAlgClosed_rat.lean | c70f585a812c23428cf71435ce9d83af6a0248af | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: algebraic-closure result for rationally indexed Hahn series over an algebraically closed coefficient field (theorem wrapper) |
| P2M/Sol/S_HahnSeries_isAlgClosed_rat.lean | 9c1018d6c295bb54e16e2ae7ca25d9b780527362 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: Newton-polygon and Newton-slope argument for Hahn-series algebraic closure |
| Theorems/Thm_ModularCurve_exists_phiIrreducible_of_finrank_eq.lean | eb9655ed9c0e74ce7a4ceed1a2c9d8091bd80f7b | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: existence of an irreducible modular-polynomial datum from the finite-rank identity (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_phiIrreducible_of_finrank_eq.lean | 3f8dda48416a4677ec997b62a2f1499639502194 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: uses the pinned monic polynomial relation and PhiGen evaluation injectivity (proof module) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_ord_placeInfty.lean | 0f9b18bfbed20047febfe95a8d825929df3c4322 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: order at the rational-function place at infinity equals negative integer degree (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_ord_placeInfty.lean | e28320bb329cc672efe72fc93cd6e8dce27aaa3a | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: uses the pinned uniqueness and degree-one formula for the exceptional place |
| Definitions/Def_ModularCurve_QAdicPlace.lean | 7c4d7d245b63d8f90b4c62f0f3e17ed75a7fa5c5 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: q-adic valuation subring and cusp/infinity places on modular-function subfields |
| Definitions/Def_HahnSeries_RamificationBound.lean | 308e97c5415f2ef49d1c5a2fe1698f83446a8559 | S5 generic-fibre essential-finite-type/jBar-jNBar subtree: rational ramification scaling, Puiseux embedding and ramification-bound subfield |

## 35. File-level pins for the S5 Laurent-base-change and Kähler curve-over audit

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_hasPrincipalDivisors_laurentBaseChange_modularFunctionFieldFull_unconditional.lean | 847818d7baeb9b67b93b97d5093830776e05ae2e | S5 curve-over Laurent/Kähler dependency: unconditional principal-divisor property after Laurent base change to the full modular function field |
| P2M/Sol/S_ModularCurve_hasPrincipalDivisors_laurentBaseChange_modularFunctionFieldFull_unconditional.lean | 46ad9744539d7f286efe62faa8d66c77149d6dd8 | S5 curve-over Laurent/Kähler dependency: reduces the full-field principal-divisor property to the modular-polynomial-family construction |
| Theorems/Thm_ModularCurve_laurentBaseChange_adjoin_pair.lean | 7e7ede83ef7af0c631f4c22e0f0a5b0a70ff0100 | S5 curve-over Laurent/Kähler dependency: Laurent base change of a generated field from the paired q-expansion/degeneracy tower |
| P2M/Sol/S_ModularCurve_laurentBaseChange_adjoin_pair.lean | dc6fa84da1fb6bb6802d9b554b43505d3d585d38 | S5 curve-over Laurent/Kähler dependency: coefficient maps, PhiGen prime splitting, field-generation, Laurent monotonicity, integrality and coefficient embeddings |
| Theorems/Thm_KaehlerDifferential_D_ne_zero_of_transcendental.lean | 0effbb08dc08d56eeb15b5ac64cd437c88ff6907 | S5 curve-over Laurent/Kähler dependency: the Kähler differential of a transcendental generator is nonzero |
| P2M/Sol/S_KaehlerDifferential_D_ne_zero_of_transcendental.lean | 20093a4e20534f93205290f629c39f8d67d83c39 | S5 curve-over Laurent/Kähler dependency: constructs an explicit one-element basis for the Kähler differential module |
| Theorems/Thm_KaehlerDifferential_span_D_eq_top_of_transcendental.lean | ec27f54c7d6f7fcaf2b873f3bbd43bfcc4ed0640 | S5 curve-over Laurent/Kähler dependency: the Kähler differential of a transcendental generator spans the full module |
| P2M/Sol/S_KaehlerDifferential_span_D_eq_top_of_transcendental.lean | 62cebec749ca25bd32466347f9a29aee5e5ab11c | S5 curve-over Laurent/Kähler dependency: identifies the span of the explicit one-element basis with the top submodule |
| Theorems/Thm_ModularCurve_hasPrincipalDivisors_laurentBaseChange_modularFunctionFieldFull.lean | 313ddda226b87adf6865b06f531dc47b8957a172 | S5 curve-over Laurent/Kähler dependency: principal divisors after Laurent base change to the full modular function field |
| P2M/Sol/S_ModularCurve_hasPrincipalDivisors_laurentBaseChange_modularFunctionFieldFull.lean | 136fe9fbc8db461aa34d2ea557d0ee4fae04069c | S5 curve-over Laurent/Kähler dependency: transcendence, finite field-adjoin generation and integrality of level generators |
| Theorems/Thm_ModularCurve_laurentBaseChange_modularFunctionField.lean | a0964660827c39e30d94de736d64b1360ad12380 | S5 curve-over Laurent/Kähler dependency: Laurent base change of the modular function field |
| P2M/Sol/S_ModularCurve_laurentBaseChange_modularFunctionField.lean | ce7cdcd3c91b65b78a056b14ccd029f6d45daeb8 | S5 curve-over Laurent/Kähler dependency: identifies the base-changed field using jq and jqN coefficient embeddings |
| Theorems/Thm_ModularCurve_laurentBaseChange_mono.lean | 65b51bb40aa97cf25928a056c9ce7f300c172d42 | S5 curve-over Laurent/Kähler dependency: monotonicity of Laurent base change for nested intermediate fields |
| P2M/Sol/S_ModularCurve_laurentBaseChange_mono.lean | 2e835ce7d3c31d4914ce083d840debd80bb1111c | S5 curve-over Laurent/Kähler dependency: maps each coefficient generator through the Laurent coefficient embedding |
| Theorems/Thm_ModularCurve_isIntegral_jqNModC_mul.lean | 0e67c1a959d9bb8d06007b8667735a9170fb6a4a | S5 curve-over Laurent/Kähler dependency: integrality of the product-level jqN modular function over a smaller intermediate field |
| P2M/Sol/S_ModularCurve_isIntegral_jqNModC_mul.lean | 2f26241533b7644996a6270e23a93c8ffaaf0ff3 | S5 curve-over Laurent/Kähler dependency: uses the modular-polynomial evaluation identity to derive an integral equation |
| Theorems/Thm_ModularCurve_coeffEmb_jqN.lean | 343d9d923b8754d6ad3090c3280eb0be49e14027 | S5 curve-over Laurent/Kähler dependency: coefficient embedding of the level-N q-expansion jqN |
| P2M/Sol/S_ModularCurve_coeffEmb_jqN.lean | 3093eac4ff73fdb8473ba0523b214a154b9fe070 | S5 curve-over Laurent/Kähler dependency: extends the jq coefficient identity to q-expansions at level N |
| Theorems/Thm_AlgebraicCurve_hasPrincipalDivisors_adjoin_of_transcendental.lean | 762a2b6d13ba5ceb019813e2a0c8ddebefc98826 | S5 curve-over Laurent/Kähler dependency: principal-divisor property for a field generated by a transcendental element and finitely many integral elements |
| P2M/Sol/S_AlgebraicCurve_hasPrincipalDivisors_adjoin_of_transcendental.lean | b57f7203c4200f659ce0e31882dff02f11180eeb | S5 curve-over Laurent/Kähler dependency: extends the rational-function principal-divisor property through a finite integral extension |
| Theorems/Thm_ModularCurve_laurentBaseChange_modularFunctionFieldFull.lean | 58abd27b2d822abc0f12f8af2c3fc8b6b1ff320c | S5 curve-over Laurent/Kähler dependency: Laurent base change of the full modular function field |
| P2M/Sol/S_ModularCurve_laurentBaseChange_modularFunctionFieldFull.lean | 0371a9a1223c62079c18bbb12e20615337d39e1c | S5 curve-over Laurent/Kähler dependency: describes the result as the field generated by coefficient images of divisor-level jqN |
| Theorems/Thm_ModularCurve_ModularPolynomialData_eval_jqNModC_mul_eq_zero.lean | 9a8685d91ca7b50bbd4d25e2d36d46d7505ed5d0 | S5 curve-over Laurent/Kähler dependency: modular polynomial vanishes at jqN and its level-product transform |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_eval_jqNModC_mul_eq_zero.lean | e74d7f944952dae34a67719ef3d03724769d03f8 | S5 curve-over Laurent/Kähler dependency: transports the modular-polynomial evaluation identity through the q-expansion coefficient map |
| Definitions/Def_ModularCurve_DegeneracyTower.lean | 24e22ccdfea6817e8adf39b46a9df9a9c87e65eb | S5 curve-over Laurent/Kähler dependency: defines the Laurent-base-changed Hecke tower inclusion/substitution maps and induced divisor-exchange predicate |

## 36. File-level pins for the S5 period-map and Hecke-stable lattice foundation

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_exists_hasEquivariantPrimitive.lean | 114a7422011212dce8139eba361be0a82eb23ebb | S5 JZero period-map foundation: equivariant primitive for a weight-two cusp form with cusp limits |
| P2M/Sol/S_ModularCurve_exists_hasEquivariantPrimitive.lean | ce6d4675ca9bde12ff65a7a0e9a6b5a564c58f6f | S5 JZero period-map foundation: constructs the primitive using periodicity and the equivariance cocycle |
| Theorems/Thm_ModularCurve_addSubgroupClosure_range_periodAlong_eq_top.lean | 6e3bd64fe18df2ef0a642f79a3b776eadc9b2cc3 | S5 JZero period-map foundation: additive closure of the period-map range is the full dual cusp-form space |
| P2M/Sol/S_ModularCurve_addSubgroupClosure_range_periodAlong_eq_top.lean | 05a42188060ecbf5fd282d8a3f633c4656f629f2 | S5 JZero period-map foundation: uses primitive existence and finite-dimensional cusp forms with path-integral continuity |
| Theorems/Thm_ModularCurve_periodLatticeHeckeStable.lean | a41a06cbddd99e0180c09898f8a06eb9f3064e34 | S5 JZero period-map foundation: Hecke stability of the period lattice |
| P2M/Sol/S_ModularCurve_periodLatticeHeckeStable.lean | 3dbd89d006493191ce1c4f19bb7fe3af9bbac3e0 | S5 JZero period-map foundation: compares period functionals with the Hecke matrix families |
| Theorems/Thm_CuspForm_finiteDimensional_Gamma0.lean | c459ac9c8b1bb810bb37c84e53b42d6c0ceadf95 | S5 JZero period-map foundation: finite-dimensionality of cusp forms for Gamma0 |
| P2M/Sol/S_CuspForm_finiteDimensional_Gamma0.lean | 5c35b27149e5c2a2d7f2a66a062f5d4d360af3c1 | S5 JZero period-map foundation: reduces to finite-dimensionality of modular forms on arithmetic subgroups |
| Theorems/Thm_ModularForm_finiteDimensional_of_isArithmetic.lean | e427cb16c4f2eb6ac47d846bd511bc3559f8ef8e | S5 JZero period-map foundation: finite-dimensionality of modular forms on an arithmetic subgroup |
| P2M/Sol/S_ModularForm_finiteDimensional_of_isArithmetic.lean | 7bd847d5af80fc0295927e70e468621b19e6e087 | S5 JZero period-map foundation: uses a positive strict period and the q-expansion order-vanishing criterion |
| Theorems/Thm_Subgroup_IsArithmetic_exists_nat_mem_strictPeriods_conj.lean | 090d038c033da8d283997e13bcf41d4d0946ab4e | S5 JZero period-map foundation: positive integer in the strict-period subgroup after conjugation |
| P2M/Sol/S_Subgroup_IsArithmetic_exists_nat_mem_strictPeriods_conj.lean | cbe1725f40c61fc989c5cb33cc30149187c2401d | S5 JZero period-map foundation: deduces a common positive period from arithmeticity |
| Theorems/Thm_ModularForm_eq_zero_of_lt_order_qExpansion_of_isArithmetic.lean | 74d24b5b994836a530daac80a9f27a2d567439c7 | S5 JZero period-map foundation: q-expansion order criterion for vanishing of arithmetic modular forms |
| P2M/Sol/S_ModularForm_eq_zero_of_lt_order_qExpansion_of_isArithmetic.lean | 5d79affe0208918f897ee1c7a2af64d2bdc19775 | S5 JZero period-map foundation: uses the q-expansion product and level-one vanishing bound |
| Theorems/Thm_UpperHalfPlane_qExpansion_prod.lean | ecf2a09c24f7bd7da6a9af51154a5c3b47389d51 | S5 JZero period-map foundation: upper-half-plane q-expansion product identity |
| P2M/Sol/S_UpperHalfPlane_qExpansion_prod.lean | 9f0f2ea852474620c7dd2f89a8a70fff6a867c65 | S5 JZero period-map foundation: proves the standard q-expansion product formula |
| Theorems/Thm_ModularForm_levelOne_eq_zero_of_lt_order_qExpansion.lean | 842af80816d6205516dca21e99bb24db044f4ad2 | S5 JZero period-map foundation: level-one modular-form vanishing above the dimension/order bound |
| P2M/Sol/S_ModularForm_levelOne_eq_zero_of_lt_order_qExpansion.lean | 34c60c8b1e5abc786bce9b85cd7993f6f7771076 | S5 JZero period-map foundation: uses the level-one dimension formula and q-expansion order comparison |
| Definitions/Def_ModularCurve_PeriodMap.lean | 6c3b9e6eebd4ecf8942433264c5c7c6dc61e305f | S5 JZero period-map supporting definition: equivariant primitives, parabolic homomorphisms and period homomorphisms |
| Definitions/Def_ModularCurve_PeriodMapBundled.lean | 09af41969f0f444f7a02842453394b421e24406b | S5 JZero period-map supporting definition: bundled cusp-form primitives and canonical period-map selection |

## 37. File-level pins for the S5 complex-place dictionary construction

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_exists_complexPlaceDictionary.lean | d63f22db51d4d81768895207250c206927350c03 | S5 JZero complex-place construction: construction of the complex-place dictionary on the modular function field |
| P2M/Sol/S_ModularCurve_exists_complexPlaceDictionary.lean | db079531b72a4b8afc417b4289dc2471147c89f2 | S5 JZero complex-place construction: builds the valuation and meromorphic-order dictionary from Laurent q-expansions and realizations |
| Theorems/Thm_ModularCurve_exists_modularForm_mul_qExpansion_eq_of_mem_laurentBaseChange.lean | 0ca7725374bca8b41b6bb3b391fa4ffdb9a55473 | S5 JZero complex-place construction: realization of a Laurent-base-change element as a quotient of modular forms times its q-expansion |
| P2M/Sol/S_ModularCurve_exists_modularForm_mul_qExpansion_eq_of_mem_laurentBaseChange.lean | d7819dc4a24604d82c3545a2cf524e11d92cf283 | S5 JZero complex-place construction: reduces Laurent-base-change membership to a ratio of modular forms |
| Theorems/Thm_ModularCurve_realize_eq_div.lean | 33b9bb9b9d0de478f24669973d6fa49f16bfb3c1 | S5 JZero complex-place construction: realization function equals the modular-form quotient supplied by a representation |
| P2M/Sol/S_ModularCurve_realize_eq_div.lean | 9b98f0320f2f420df8ba39b3cf403c987be8b8ec | S5 JZero complex-place construction: unfolds realization and identifies its chosen numerator and denominator |
| Theorems/Thm_AlgebraicCurve_Place_exists_of_orderMap.lean | 75a0fba0bc9e4a34a7329a7fd4a4730e99133796 | S5 JZero complex-place construction: existence of a place associated with an order map |
| P2M/Sol/S_AlgebraicCurve_Place_exists_of_orderMap.lean | 18a9471a4ef6210ad0ae0b5d0195a212b992e372 | S5 JZero complex-place construction: constructs the valuation subring and place from the order map |
| Theorems/Thm_ModularCurve_exists_modularForm_mul_qExpansion_eq_coeffEmb_qExpand_jq.lean | 17f6d238a6b4595310aa1cee85fd76ff613da7c3 | S5 JZero complex-place construction: modular-form quotient representation for the coefficient-embedded q-expansion of j |
| P2M/Sol/S_ModularCurve_exists_modularForm_mul_qExpansion_eq_coeffEmb_qExpand_jq.lean | 7a206d8c19b449592f6d3a484817e986fd6b3f59 | S5 JZero complex-place construction: transports the level-one j q-expansion representation to Gamma0 by degeneracy |
| Theorems/Thm_ModularCurve_exists_gamma0_qExpansion_div_eq_jqNModC.lean | ee508a50189b12e08ce8356c220b8a3f197229b3 | S5 JZero complex-place construction: modular-form quotient representation of the level-N j-series |
| P2M/Sol/S_ModularCurve_exists_gamma0_qExpansion_div_eq_jqNModC.lean | 05d33cecca697c06204e197fab05156f829baed0 | S5 JZero complex-place construction: uses the E4/discriminant identity, Gamma0 degeneracy and Laurent q-parameter uniqueness |
| Theorems/Thm_ModularForm_exists_degeneracy_Gamma0.lean | 346568fe2e808121a2fb9fafae765bd7906ffa37 | S5 JZero complex-place construction: existence of a modular form at a divisible Gamma0 level via degeneracy |
| P2M/Sol/S_ModularForm_exists_degeneracy_Gamma0.lean | 7f8cc2d61e00152ae2c32c335d151efc6ce5e131 | S5 JZero complex-place construction: restricts a modular form and composes with the Hecke diagonal action |
| Theorems/Thm_ModularCurve_qParam_coeff_unique.lean | 5cae87f062653795a90f480ba4347715cd610ce3 | S5 JZero complex-place construction: uniqueness of coefficients in a convergent q-parameter power series |
| P2M/Sol/S_ModularCurve_qParam_coeff_unique.lean | 4d2bc1c48f66b380496dbcf072f387e66f120ab6 | S5 JZero complex-place construction: analytic continuation and power-series coefficient uniqueness on the upper half-plane |
| Definitions/Def_ModularCurve_ComplexPlaceDictionary.lean | 79c16cf65a07a165a79940f9c7a88edf4fa5fc96 | S5 JZero complex-place construction: defines realization of Laurent-series elements and the complex-place valuation/order dictionary |

## 38. File-level pins for the S5 complex-place point-identification subtree

| Path | Blob SHA | Role |
|---|---|---|
| Definitions/Def_FieldTheory_RatAlgClosureGalois.lean | a6572b7209daf6e5bbd31ebade76baa83b157313 | S5 complex-place point-identification support: Galois structure on the algebraic closure of Q used by geometric base change |
| Definitions/Def_ModularCurve_GeometricBaseChange.lean | 10b4d01839939a52aef25d627038b172b783d70e | S5 complex-place point-identification support: tensor-product realization of Laurent coefficient base change and relative-rank transport |
| P2M/Sol/S_AlgebraicCurve_isIntegral_adjoin_intermediateField_mk.lean | 3d1b7b27c62a93db1c84fdc8cb0bd628d3fe3534 | S5 complex-place point-identification support: transfers integrality into the intermediate-field adjunction |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_exists_pt_eq_of_mem.lean | 5e5504805e65cf69d5f8798566883d6ec5fc884d | S5 complex-place point identification: proof that a place containing the coefficient-embedded j parameter is represented by an upper-half-plane point |
| P2M/Sol/S_ModularCurve_finiteDimensional_adjoin_coeffEmb_jq_full.lean | d7b998705b22ceb36d4eaaba1c917ca875c1b7b2 | S5 complex-place point-identification support: finite-dimensionality of the full modular-function field over the coefficient-embedded j adjunction |
| P2M/Sol/S_ModularCurve_isIntegral_adjoin_coeffEmb_jq_of_forall_isBoundedUnder_realize.lean | 69a8c6351e359e8dd9b438acada88538b22d4279 | S5 complex-place point-identification support: bounded realization implies algebraic integrality over the j-adjunction |
| P2M/Sol/S_ModularCurve_relfinrank_full_eq_dedekindPsi.lean | 98cd643578d59bc62707ef20d651bc6e495b9ed1 | S5 complex-place point-identification support: computes the full modular-function field relative rank by Dedekind psi |
| P2M/Sol/S_ModularCurve_relfinrank_laurentBaseChange_modularFunctionFieldFull.lean | 3e26ba17f92a3e95d9c64bc7d00814d4f3033dff | S5 complex-place point-identification support: transports relative rank through Laurent coefficient base change |
| P2M/Sol/S_ModularCurve_transcendental_coeffEmb_jq.lean | b8c4d20a3e92cc639cd449243b5aa5acb8f24eb7 | S5 complex-place point-identification support: transfers the transcendence of j to its coefficient-embedded Laurent-base-change image |
| P2M/Sol/S_ModularForm_exists_qExpansion_eq_aeval_mul_pow_levelOne.lean | d7cf8c7b29301b86ccb24cd57dd9cc79b14dacd7 | S5 complex-place point-identification support: expresses level-one modular-form q-expansions using a polynomial in E4 cubed over the discriminant |
| P2M/Sol/S_ModularForm_isIntegral_adjoin_qExpansion_div_discriminant_pow_of_isArithmetic.lean | 6cc26265060ada5eeb493ea96ef0fbc9b49138e9 | S5 complex-place point-identification support: proves integrality of a modular-form q-expansion divided by a discriminant power |
| Theorems/Thm_AlgebraicCurve_isIntegral_adjoin_intermediateField_mk.lean | ba1f23ae4c51ace47e67af3bee74d9be62c21320 | S5 complex-place point-identification support: theorem wrapper for integrality transfer into an intermediate field |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_exists_pt_eq_of_mem.lean | abf70400e61c4802fee7586f405f862949c65997 | S5 complex-place point identification: theorem wrapper matching a place to a complex upper-half-plane point |
| Theorems/Thm_ModularCurve_finiteDimensional_adjoin_coeffEmb_jq_full.lean | c3d43e39c49fd73d79c6b8bb763454f279f5c6f0 | S5 complex-place point-identification support: theorem wrapper for finite-dimensionality over the coefficient-embedded j-adjunction |
| Theorems/Thm_ModularCurve_isIntegral_adjoin_coeffEmb_jq_of_forall_isBoundedUnder_realize.lean | 8bf1270144fdbcd2642cd6c8f87e5687962a56d3 | S5 complex-place point-identification support: theorem wrapper turning bounded realization into integrality over the j-adjunction |
| Theorems/Thm_ModularCurve_relfinrank_full_eq_dedekindPsi.lean | 150751f6bf6c4fadae8b645bba569fad9fe76714 | S5 complex-place point-identification support: theorem wrapper for the Dedekind-psi relative-rank identity |
| Theorems/Thm_ModularCurve_relfinrank_laurentBaseChange_modularFunctionFieldFull.lean | a91bff9e0e26dc1066f44d90e88d26fdd2b26e9a | S5 complex-place point-identification support: theorem wrapper for relative-rank invariance under Laurent base change |
| Theorems/Thm_ModularCurve_transcendental_coeffEmb_jq.lean | 20d6176ba12ad07020ebb91d89b263a5ae4577f4 | S5 complex-place point-identification support: theorem wrapper for transcendence of the coefficient-embedded j parameter |
| Theorems/Thm_ModularForm_exists_qExpansion_eq_aeval_mul_pow_levelOne.lean | 2956df4199967b162adddaf86a492885af310777 | S5 complex-place point-identification support: theorem wrapper for the level-one q-expansion polynomial representation |
| Theorems/Thm_ModularForm_isIntegral_adjoin_qExpansion_div_discriminant_pow_of_isArithmetic.lean | be59c3db608e058ff939d66227eb2c53827c3b1b | S5 complex-place point-identification support: theorem wrapper for q-expansion integrality over the E4-cubed/discriminant generator |

## 39. File-level pins for the S5 Abel–Jacobi necessity direction

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_abelJacobi_mem_periodLattice_of_isPrincipal.lean | ec1b7b1aa8aa4382a9e907651d605be69fd0cf6b | S5 Abel–Jacobi necessity: theorem wrapper deriving period-lattice membership from a principal divisor |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_abelJacobi_mem_periodLattice_of_isPrincipal.lean | 75d33af65c06d7617688e548865d526bc64a3f64 | S5 Abel–Jacobi necessity: constructs the realizing modular-function quotient and reduces the period claim to meromorphic orders |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_abelJacobi_mem_periodLattice_of_meromorphicOrderAt_eq.lean | 93aa7a2cbd20b4e21b4f78303d628f0a36ce7af7 | S5 Abel–Jacobi necessity: theorem wrapper converting prescribed meromorphic orders into period-lattice membership |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_abelJacobi_mem_periodLattice_of_meromorphicOrderAt_eq.lean | 412760002257aecc4497e9f7c192b5689a6a19d0 | S5 Abel–Jacobi necessity: reduces ramification-weighted divisor orders to orbit-stabilizer multiplicities |
| Theorems/Thm_ModularCurve_exists_tendsto_realize_smul_of_forall_ord_eq_zero.lean | 98d86cd9a02cce02478959f5a8821d1b03c3de3a | S5 Abel–Jacobi necessity: theorem wrapper for nonzero cusp limits from vanishing orders away from the q-place |
| P2M/Sol/S_ModularCurve_exists_tendsto_realize_smul_of_forall_ord_eq_zero.lean | ecffdcfed1dd3432124e359060667c4e4c5a362a | S5 Abel–Jacobi necessity: obtains nonzero limits at every SL2Z cusp from modular-form quotient q-expansions and place orders |
| Theorems/Thm_ModularCurve_abelJacobi_mem_periodLattice_of_meromorphicOrderAt_eq_card_stabilizer.lean | be155529ebbefbf42eb27a4c01cff9f2a4c99bb2 | S5 Abel–Jacobi stabilizer support: theorem wrapper for period membership from the orbit-stabilizer meromorphic-order formula |
| P2M/Sol/S_ModularCurve_abelJacobi_mem_periodLattice_of_meromorphicOrderAt_eq_card_stabilizer.lean | e4c858cabe69e09c3dd3d1c58bc9ca5083322277 | S5 Abel–Jacobi stabilizer support: analytic Abel-fibre sum and period-lattice necessity argument |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_two_mul_ramification_eq_card_stabilizer.lean | 00598c0306b3ae0d7e515c75453b7ec0ac321c5f | S5 Abel–Jacobi stabilizer support: theorem wrapper identifying twice the dictionary ramification with the Gamma0 stabilizer cardinality |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_two_mul_ramification_eq_card_stabilizer.lean | d2dcce46eba2bdeda01b88fd0b36faad64758f01 | S5 Abel–Jacobi stabilizer support: proves the ramification/stabilizer identity using q-expansion and meromorphic j multiplicity |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_pt_eq_pt_iff.lean | 202f1430b5e6c6d8be86b7fedfaa4bf532ffd7a7 | S5 Abel–Jacobi point support: theorem wrapper identifying equality of dictionary places with Gamma0-orbit equivalence |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_pt_eq_pt_iff.lean | a8e04cec918e9d3ff9fee59b4343e4d3e92419d1 | S5 Abel–Jacobi point support: separates non-equivalent upper-half-plane points using modular-form quotients |
| Theorems/Thm_ModularCurve_eventually_abelFibreSum_sub_mem_periodLattice.lean | 55f94db38da89300fa0af598963720de8695701e | S5 Abel–Jacobi fibre support: theorem wrapper for local constancy of Abel-fibre sums modulo the period lattice |
| P2M/Sol/S_ModularCurve_eventually_abelFibreSum_sub_mem_periodLattice.lean | ba2c46f6b77973e66322325c3690b50847e732e6 | S5 Abel–Jacobi fibre support: analytic circle-integral and residue calculation for local Abel-fibre sums |
| Theorems/Thm_ModularCurve_periodAlong_smul_sub_periodAlong_eq_period.lean | 81f36b36007ce9d3d03696e7816c454bc51597e5 | S5 Abel–Jacobi period support: theorem wrapper for the modular transformation law of period integrals |
| P2M/Sol/S_ModularCurve_periodAlong_smul_sub_periodAlong_eq_period.lean | 4fdd6b7b03b6d3701bcd8c3c724852c201a4d77b | S5 Abel–Jacobi period support: derives the period-integral transformation from an equivariant primitive |
| Theorems/Thm_ModularForm_qExpansion_heckeDiagMatrix_smul_eq_qExpand_of_levelOne.lean | 1a3b2e0718d006e448b07f9659e2d5dcce6434fb | S5 Abel–Jacobi ramification support: theorem wrapper for the level-one q-expansion under the diagonal Hecke action |
| P2M/Sol/S_ModularForm_qExpansion_heckeDiagMatrix_smul_eq_qExpand_of_levelOne.lean | f7440c895594df52782d67417a17d0cae5230ab7 | S5 Abel–Jacobi ramification support: transports q-expansion through the Gamma0 degeneracy construction |
| Theorems/Thm_UpperHalfPlane_natCard_stabilizer_dvd_two_mul_of_meromorphicOrderAt_eq.lean | e7642c5282d95307c56c7d285923fd0a844ef7cd | S5 Abel–Jacobi ramification support: theorem wrapper bounding stabilizer cardinality by twice a meromorphic order |
| P2M/Sol/S_UpperHalfPlane_natCard_stabilizer_dvd_two_mul_of_meromorphicOrderAt_eq.lean | e3726246722edb1aa0b768cae84db850dc194097 | S5 Abel–Jacobi ramification support: proves the stabilizer divisibility bound from the local Mobius action |
| Theorems/Thm_ModularCurve_meromorphicOrderAt_E4_cube_div_discriminant_sub_eq_card_stabilizer_div_two.lean | a540a9d23f4300a9c6a3b65af6682993e33a5507 | S5 Abel–Jacobi ramification support: theorem wrapper for the local order of the modular j-function difference |
| P2M/Sol/S_ModularCurve_meromorphicOrderAt_E4_cube_div_discriminant_sub_eq_card_stabilizer_div_two.lean | 0f64928bb9f9a3bfdb625121f397ef6f9a6c703a | S5 Abel–Jacobi ramification support: computes j-function multiplicity at elliptic and generic points |
| Theorems/Thm_ModularCurve_qExpansion_div_mem_laurentBaseChange.lean | 02985764a095e60d72408944ff9f6655a6eb147c | S5 Abel–Jacobi point support: theorem wrapper placing a modular-form q-expansion quotient in Laurent base change |
| P2M/Sol/S_ModularCurve_qExpansion_div_mem_laurentBaseChange.lean | a2cff9a7a4d5a625c7b1377479c647e98d43072b | S5 Abel–Jacobi point support: constructs the Laurent-base-change field membership criterion for q-expansion quotients |
| Theorems/Thm_ModularForm_exists_gamma0_apply_mul_apply_ne_of_forall_smul_ne.lean | 265ee845e9b342b7db8d84ad1872ef2e393117dc | S5 Abel–Jacobi point support: theorem wrapper separating two Gamma0-orbits by modular-form evaluations |
| P2M/Sol/S_ModularForm_exists_gamma0_apply_mul_apply_ne_of_forall_smul_ne.lean | 4c0e04b5d71226d0621be4d95db6daeb299211ee | S5 Abel–Jacobi point support: constructs separating modular forms from period-lattice uniformization |
| Definitions/Def_ModularCurve_AbelFibreSum.lean | df6255413cae52e1153acc5bdb9a977132893b31 | S5 Abel–Jacobi fibre support: definition of the weighted Abel-fibre sum over Gamma0-orbits |

## 40. File-level pins for the S5 Abel–Jacobi recursive analytic and arithmetic layer

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_finite_image_orbitRel_meromorphicOrderAt_sub_ne_zero.lean | c864442c373c41312d6df5ee55c2a481556ee91f | S5 Abel–Jacobi fibre support: finiteness of divisor support modulo Gamma0 orbits |
| P2M/Sol/S_ModularCurve_finite_image_orbitRel_meromorphicOrderAt_sub_ne_zero.lean | f6dd99d372236556e71ee326982c24d6f51d1bff | S5 Abel–Jacobi fibre support: reduces meromorphic nonzero orders to a compact fundamental-domain argument |
| Theorems/Thm_Complex_circleIntegral_eq_sum_residue_of_simplePole.lean | c460e427bc2ab7c15b7ac3bb3c3602da9abe2c62 | S5 Abel–Jacobi fibre support: circle-integral residue formula for finitely many simple poles |
| P2M/Sol/S_Complex_circleIntegral_eq_sum_residue_of_simplePole.lean | 794aa0966fe1ba9f09b48a71f1c013f948eeb3cb | S5 Abel–Jacobi fibre support: proves the circle-integral formula by subtracting principal parts |
| Theorems/Thm_Complex_hasDerivAt_circleIntegral_mul_deriv_div_sub.lean | de3ec9ee618d4f7cddae1d7c8cf1d4a2b5360bf7 | S5 Abel–Jacobi fibre support: differentiates a contour integral with moving simple poles |
| P2M/Sol/S_Complex_hasDerivAt_circleIntegral_mul_deriv_div_sub.lean | 8c5971ba6ef751875f98b9b927793e915e2c8fe6 | S5 Abel–Jacobi fibre support: proves differentiation under the circle integral with uniform denominator bounds |
| Theorems/Thm_UpperHalfPlane_eventually_forall_exists_smul_mem_of_meromorphicOrderAt_pos.lean | 3838f59d3585bc44eae7b70fc6d1b0a3e4b7811b | S5 Abel–Jacobi fibre support: local stability of orbit representatives for nearby meromorphic values |
| P2M/Sol/S_UpperHalfPlane_eventually_forall_exists_smul_mem_of_meromorphicOrderAt_pos.lean | aa284492d6e2946bf1d53d2f0aa4bcd4e7f7e4bb | S5 Abel–Jacobi fibre support: compact fundamental-domain and cusp-tail argument for nearby fibres |
| Theorems/Thm_UpperHalfPlane_exists_residue_cuspForm_div_sub.lean | 0769aa852d9ea6349e7b12ba89cc3e3e7354a220 | S5 Abel–Jacobi fibre support: residue data for a cusp form divided by a meromorphic function difference |
| P2M/Sol/S_UpperHalfPlane_exists_residue_cuspForm_div_sub.lean | 90e7746136dffed3a307425a8300cb994c6dc7c6 | S5 Abel–Jacobi fibre support: constructs slash-invariant local residues and their orbit sum |
| Theorems/Thm_ModularCurve_period_apply_eq_sub_of_hasEquivariantPrimitive.lean | f387084dc8865aeed193d89c87f3b443eb16e37e | S5 Abel–Jacobi period support: identifies a modular period with the primitive's endpoint difference |
| P2M/Sol/S_ModularCurve_period_apply_eq_sub_of_hasEquivariantPrimitive.lean | a0dc3c62010c3e174db14b0e3bd8514f35bf5fcb | S5 Abel–Jacobi period support: fundamental theorem of calculus along the upper-half-plane segment |
| Theorems/Thm_ModularCurve_exists_smul_eq_of_E4_cube_div_discriminant_eq.lean | d9baefe3ac480d8436a61581524de9cb778cd819 | S5 Abel–Jacobi j support: separates SL2Z orbits by the modular j-function |
| P2M/Sol/S_ModularCurve_exists_smul_eq_of_E4_cube_div_discriminant_eq.lean | 0b3911b1b8e6a3d943d905317563bf685fe31287 | S5 Abel–Jacobi j support: derives lattice equivalence from equality of Weierstrass invariants |
| Theorems/Thm_ModularForm_exists_polynomial_aeval_qExpansion_div_eq_zero_of_isArithmetic.lean | d4707208eed93eea561adf840becf6b872b0f5e3 | S5 Abel–Jacobi q-expansion support: algebraicity of arithmetic modular-form q-expansion quotients |
| P2M/Sol/S_ModularForm_exists_polynomial_aeval_qExpansion_div_eq_zero_of_isArithmetic.lean | 6de5de088e1a9dbc02597254cf9aa20c40c628a1 | S5 Abel–Jacobi q-expansion support: norm and trace polynomial relation over the level-one j-generator |
| Theorems/Thm_ModularCurve_Gamma0_index.lean | 9498bc1fc5e33406c462abbe68d7514b5fb1557c | S5 Abel–Jacobi q-expansion support: computes the index of Gamma0 by Dedekind psi |
| P2M/Sol/S_ModularCurve_Gamma0_index.lean | 1b5dc88df7757a9da45681a28c8c6d4450b3348b | S5 Abel–Jacobi q-expansion support: identifies Gamma0 with the Borel congruence subgroup and counts projective-line classes |
| Theorems/Thm_ModularForm_exists_gamma0_qExpansion_div_eq_E4_cube_div_discriminant.lean | b58e1b6d71d391a8921426a75f11e7448331f999 | S5 Abel–Jacobi q-expansion support: realizes E4 cubed over the discriminant as a Gamma0 modular-form quotient |
| P2M/Sol/S_ModularForm_exists_gamma0_qExpansion_div_eq_E4_cube_div_discriminant.lean | 4668892ee25b6928cb9f8c3bb7789d840521a439 | S5 Abel–Jacobi q-expansion support: transports level-one E4 and discriminant forms by Gamma0 degeneracy |
| Theorems/Thm_PeriodPair_lattice_eq_of_g2_eq_of_g3_eq.lean | 67b7c4b7eea62434ecca8ff173a660a32cc55636 | S5 Abel–Jacobi uniformization support: equal Weierstrass invariants imply equal period lattices |
| P2M/Sol/S_PeriodPair_lattice_eq_of_g2_eq_of_g3_eq.lean | c83e6b99812442e007f82610f7bd7ca42b1607ae | S5 Abel–Jacobi uniformization support: analytic continuation of Weierstrass p-functions identifies lattices |
| Definitions/Def_PeriodPair_Uniformization.lean | 3c14209c84bdc720664ec75f4edbfba7b3309827 | S5 Abel–Jacobi uniformization support: period-pair invariants, Weierstrass uniformization and lattice scaling |
| Theorems/Thm_UpperHalfPlane_sum_residue_div_card_stabilizer_eq_zero_of_slashInvariant.lean | cc3e03429945506c3c93055a36017e0e4ae3df77 | S5 Abel–Jacobi fibre support: reduces Gamma0 orbit-residue sums to the level-one residue theorem |
| P2M/Sol/S_UpperHalfPlane_sum_residue_div_card_stabilizer_eq_zero_of_slashInvariant.lean | 6e85b941bd5916831df29fc8a1bd4dadd155150d | S5 Abel–Jacobi fibre support: unfolds orbit representatives, stabilizers and residue transport |
| Theorems/Thm_UpperHalfPlane_levelOne_sum_residue_div_card_stabilizer_eq_zero.lean | 7196a9cb9b6b603d84a4992a40eda8e9c4ae4fbd | S5 Abel–Jacobi fibre support: level-one residue theorem for slash-invariant meromorphic functions |
| P2M/Sol/S_UpperHalfPlane_levelOne_sum_residue_div_card_stabilizer_eq_zero.lean | 4a71493a453b46db9461470f4df11d47e5388e22 | S5 Abel–Jacobi fibre support: proves the level-one residue sum by a global dbar integral argument |
| Theorems/Thm_ModularCurve_card_projectiveLine_zmod.lean | ade94587b253b2a8f8388e1750416428f1cdd602 | S5 Abel–Jacobi q-expansion support: counts projective-line classes over ZMod N using Dedekind psi |
| P2M/Sol/S_ModularCurve_card_projectiveLine_zmod.lean | f4d70978fd670c6e81d818ce8ddb9ab86f7da065 | S5 Abel–Jacobi q-expansion support: reduces projective-line cardinality to prime powers and CRT |
| Definitions/Def_ModularCurve_ProjectiveLine.lean | a7ac6cedc0990ba09b32f4a3883cf2015f17fcc2 | S5 Abel–Jacobi q-expansion support: defines unimodular rows, projective-line quotients and Borel subgroup |

## 41. File-level pins for the S5 Abel–Jacobi dbar and periodic integral identities

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_Complex_integral_mul_dbar_eq_zero_of_differentiableOn.lean | e10872a3f613f417d83774e83190cc3650d3af60 | S5 Abel–Jacobi analytic support: compactly supported dbar integral vanishes for a holomorphic integrand |
| P2M/Sol/S_Complex_integral_mul_dbar_eq_zero_of_differentiableOn.lean | 6f812777a5515caaf427f8ea21e7684299167a91 | S5 Abel–Jacobi analytic support: proves the dbar vanishing identity by integration by parts and the Cauchy–Riemann equations |
| Theorems/Thm_Complex_integral_inv_sub_mul_dbar_eq_neg_pi_mul.lean | d6e72f05f62a7b2930a863155d44fa62157f712f | S5 Abel–Jacobi analytic support: evaluates the dbar integral of a simple pole against a compactly supported test function |
| P2M/Sol/S_Complex_integral_inv_sub_mul_dbar_eq_neg_pi_mul.lean | 5bc9a63cff5f1093e210e5228ef398b8f54fae84 | S5 Abel–Jacobi analytic support: radial cutoff and limiting argument for the Cauchy–Pompeiu simple-pole integral |
| Theorems/Thm_UpperHalfPlane_intervalIntegral_eq_zero_of_periodic_of_tendsto_atImInfty.lean | 3973386c5bc0f56e2c471ee6e593e28f881be205 | S5 Abel–Jacobi analytic support: vanishing of a period-one interval integral under holomorphy and cusp decay |
| P2M/Sol/S_UpperHalfPlane_intervalIntegral_eq_zero_of_periodic_of_tendsto_atImInfty.lean | ced1039d89c2c966c30b426b0fd1d1578ebd2435 | S5 Abel–Jacobi analytic support: uses holomorphic rectangle deformation and the decay at the cusp to prove interval-integral vanishing |

## 42. File-level pins for the S5 Abel–Jacobi converse theorem and immediate proof graph

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_isPrincipal_of_abelJacobi_mem_periodLattice.lean | e68aeefe1d93e0db0c4b3c0c9ea3aaf26909af8e | S5 Abel–Jacobi converse: theorem wrapper proving that a degree-zero divisor with period-lattice Abel–Jacobi value is principal |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_isPrincipal_of_abelJacobi_mem_periodLattice.lean | 4ae5d4d75f301761289afa3d3a5a45d2fe6430a4 | S5 Abel–Jacobi converse: constructs a meromorphic function and removes its multiplier using a cusp-form exponential correction |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_exists_meromorphic_meromorphicOrderAt_eq_of_abelJacobi_mem_periodLattice.lean | a76f943f37ce9005d9b6b687335cf6316a5855ba | S5 Abel–Jacobi converse: theorem wrapper for meromorphic realization with prescribed ramification-weighted divisor orders |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_exists_meromorphic_meromorphicOrderAt_eq_of_abelJacobi_mem_periodLattice.lean | 8002cba5530b6e0cb19cbeed40151ade531e9a22 | S5 Abel–Jacobi converse: builds a slash-invariant residue form, a meromorphic function with character, and an exponential cusp-form correction |
| Theorems/Thm_ModularCurve_exists_realize_eventuallyEq_of_meromorphic.lean | ecd844d621303db9dbcad79de3a0968466bd61b5 | S5 Abel–Jacobi converse: theorem wrapper representing a meromorphic Gamma0-invariant function by a Laurent-base-change element |
| P2M/Sol/S_ModularCurve_exists_realize_eventuallyEq_of_meromorphic.lean | ab1f0cb3d965abc7837cc0d4c3536a01f9d316d2 | S5 Abel–Jacobi converse: obtains a modular-form quotient and transfers it to the Laurent-base-change realization |
| Theorems/Thm_ModularCurve_ord_eq_zero_of_jq_not_mem_of_realize_tendsto.lean | 2c06532ca2c2baab737f422e1bcc15b9b4afd5ae | S5 Abel–Jacobi converse: theorem wrapper proving zero valuation order outside the q-parameter place |
| P2M/Sol/S_ModularCurve_ord_eq_zero_of_jq_not_mem_of_realize_tendsto.lean | ed658df2ad6a9daf0bdf5178f17f3c35d4f0edec | S5 Abel–Jacobi converse: reduces the off-dictionary order to modular-form orders and the cusp-slot decomposition |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_exists_slashInvariant_residue_eq_of_degree_eq_zero.lean | 5eff3b829add7cb0c246986f48afc137326e3668 | S5 Abel–Jacobi converse: theorem wrapper constructing a weight-two slash-invariant form with prescribed residues from a degree-zero divisor |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_exists_slashInvariant_residue_eq_of_degree_eq_zero.lean | 936021accdea50c1d30ebd18358e46480e5d1d9f | S5 Abel–Jacobi converse: constructs the residue form by finite-support interpolation, Riemann–Roch and the residue-sum condition |
| Theorems/Thm_ModularCurve_exists_meromorphic_smul_eq_mul_of_slashInvariant_residue.lean | ad7ee914c067513f7d30cc4a90d20c5824f3033c | S5 Abel–Jacobi converse: theorem wrapper constructing a meromorphic function with multiplier character from slash-invariant residues |
| P2M/Sol/S_ModularCurve_exists_meromorphic_smul_eq_mul_of_slashInvariant_residue.lean | ea4b15eb2d55869f03b8fe3ccff4a508b3be527a | S5 Abel–Jacobi converse: integrates the logarithmic derivative and controls meromorphic orders and cusp limits |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_exists_cuspForm_mul_exp_period_eq_one_of_abelJacobi_mem_periodLattice.lean | 7a46dc5d354dbe70a899c204b13d310c3b3f307f | S5 Abel–Jacobi converse: theorem wrapper for a cusp form whose exponential period correction kills the multiplier character |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_exists_cuspForm_mul_exp_period_eq_one_of_abelJacobi_mem_periodLattice.lean | 40f55fc69ef6f8628f87afabc1a497150c0ac99b | S5 Abel–Jacobi converse: uses the period-lattice condition, parabolic period homomorphisms and finite-dimensional cusp-form linear algebra |
| Theorems/Thm_ModularCurve_exists_modularForm_eventuallyEq_div_of_meromorphic.lean | d4e45ab2a2a08887e20f364dfca77c598860b423 | S5 Abel–Jacobi converse: theorem wrapper expressing a meromorphic modular function as a quotient of modular forms |
| P2M/Sol/S_ModularCurve_exists_modularForm_eventuallyEq_div_of_meromorphic.lean | 5e32dbc4014d3c23660cfb641e86ce552edc36f9 | S5 Abel–Jacobi converse: constructs numerator and denominator modular forms using compactness, divisor bounds and cusp growth |
| Theorems/Thm_ModularCurve_exists_modularForm_realize_eventuallyEq_div.lean | 6800a1b18036d3ca7bebab54891305cceb847f80 | S5 Abel–Jacobi converse: theorem wrapper converting a modular-form quotient into a Laurent-base-change realization |
| P2M/Sol/S_ModularCurve_exists_modularForm_realize_eventuallyEq_div.lean | 78c8a1b533d81aa9982703f8395e29887650ca3d | S5 Abel–Jacobi converse: combines q-expansion quotient membership and the realization quotient identity |
| Theorems/Thm_ModularCurve_exists_slot_of_isCusp.lean | abe5595c1ec3ab46d007f5c4c09a57c864d07b74 | S5 Abel–Jacobi converse: theorem wrapper producing a finite set of q-expansion slots for a cusp form |
| P2M/Sol/S_ModularCurve_exists_slot_of_isCusp.lean | a0c1e26b975f4f5d0469a19dc1f19fb2c715ab38 | S5 Abel–Jacobi converse: bounds cusp-form order data by the q-parameter minimal polynomial and ramification slots |

## 43. File-level pins for the S5 Abel–Jacobi converse direct-dependency layer

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_isCurveOver_laurentBaseChange_modularFunctionFieldFull.lean | 5c83491220bdbd82b6aaeca3732bf07477d034a0 | S5 Abel–Jacobi converse direct dependency: Laurent-base-change curve-over criterion (theorem wrapper) |
| P2M/Sol/S_ModularCurve_isCurveOver_laurentBaseChange_modularFunctionFieldFull.lean | d3120f1951a2d380ce8706c24c9663d12c736c6b | S5 Abel–Jacobi converse direct dependency: Laurent-base-change curve-over criterion (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_exists_slashInvariant_residue_ne_zero_of_pt_ne.lean | f16faed80dd6c62b6e4481f9b788c5528db4eaa3 | S5 Abel–Jacobi converse direct dependency: nonzero slash-invariant residue separation (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_exists_slashInvariant_residue_ne_zero_of_pt_ne.lean | fc24c094aae3b43917047fd79dd949e1dc8150ca | S5 Abel–Jacobi converse direct dependency: nonzero slash-invariant residue separation (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_sum_residue_eq_zero_of_slashInvariant.lean | 4dd6731242a9692acfd43143bbec56555359d640 | S5 Abel–Jacobi converse direct dependency: slash-invariant residue-sum identity (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_sum_residue_eq_zero_of_slashInvariant.lean | 3850a0cdca9bebfff8d82c806bb54289e2bcd67f | S5 Abel–Jacobi converse direct dependency: slash-invariant residue-sum identity (proof) |
| Theorems/Thm_ModularCurve_exists_meromorphic_logDeriv_eq_of_int_residue.lean | 7c257707ac224d8227bcf738d37797fdb952e4c8 | S5 Abel–Jacobi converse direct dependency: integer-residue logarithmic-derivative integration (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_meromorphic_logDeriv_eq_of_int_residue.lean | 7174570dbe36aeeb2beb615dc59cf7d980791209 | S5 Abel–Jacobi converse direct dependency: integer-residue logarithmic-derivative integration (proof) |
| Theorems/Thm_ModularCurve_exists_isParabolicHom_apply_eq_period.lean | bb4e6043730c7d22349307596b0cb532113b52ef | S5 Abel–Jacobi converse direct dependency: parabolic-period homomorphism (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_isParabolicHom_apply_eq_period.lean | 0f48b2b13d5514bc079e70e90f95bf3b9d7ca69c | S5 Abel–Jacobi converse direct dependency: parabolic-period homomorphism (proof) |
| Theorems/Thm_ModularCurve_eq_zero_of_forall_re_period_eq_zero.lean | ba07d4751a5dacb66b57f1f92d6f4d07b3afd7ba | S5 Abel–Jacobi converse direct dependency: real-period rigidity (theorem wrapper) |
| P2M/Sol/S_ModularCurve_eq_zero_of_forall_re_period_eq_zero.lean | 7bfaedbae50b7adb02b357424056f5bb96e91112 | S5 Abel–Jacobi converse direct dependency: real-period rigidity (proof) |
| Theorems/Thm_ModularCurve_finrank_parabolicHoms_le_two_mul_finrank_cuspForm.lean | e9966496de29c4c63dc3a093931b8b52845d93b3 | S5 Abel–Jacobi converse direct dependency: parabolic-hom/cusp-form dimension comparison (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finrank_parabolicHoms_le_two_mul_finrank_cuspForm.lean | 5af7d506728673567e440479decd4fa5e3afbd3d | S5 Abel–Jacobi converse direct dependency: parabolic-hom/cusp-form dimension comparison (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_multiplier_eq_one_of_norm_eq_one_of_abelJacobi_mem_periodLattice.lean | 0e511b0408913650869fb461ee87c30d64430973 | S5 Abel–Jacobi converse direct dependency: multiplier triviality under norm/Petersson condition (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_multiplier_eq_one_of_norm_eq_one_of_abelJacobi_mem_periodLattice.lean | f979968c73fa952b0d08a37f7318a12e6d71ac75 | S5 Abel–Jacobi converse direct dependency: multiplier triviality under norm/Petersson condition (proof) |
| Theorems/Thm_AlgebraicCurve_Place_sum_ramificationIndex_mul_inertiaDeg_le_finrank.lean | 4dd5bd555341f5bec77e586f4981fe5165bc210e | S5 Abel–Jacobi converse direct dependency: place ramification/inertia sum bound (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_sum_ramificationIndex_mul_inertiaDeg_le_finrank.lean | 62297af656a94306f837b7d4766c8d3032c8f7a2 | S5 Abel–Jacobi converse direct dependency: place ramification/inertia sum bound (proof) |
| Theorems/Thm_AlgebraicCurve_Place_inertiaDeg_pos.lean | ee0a3cf8b22502cc69170cd77ac63f4e6d4f1da6 | S5 Abel–Jacobi converse direct dependency: inertia-degree positivity (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_inertiaDeg_pos.lean | f7808a0aae9cce0471033f1d53448d403dfa3a28 | S5 Abel–Jacobi converse direct dependency: inertia-degree positivity (proof) |
| Theorems/Thm_ModularCurve_isCusp_iff_ord_neg.lean | 6d3da792120981a1e98dbc558e05892fdc8de0f2 | S5 Abel–Jacobi converse direct dependency: cusp valuation criterion (theorem wrapper) |
| P2M/Sol/S_ModularCurve_isCusp_iff_ord_neg.lean | da1ae8e3bdbb98e38eb3265f52f5655bc0e24e21 | S5 Abel–Jacobi converse direct dependency: cusp valuation criterion (proof) |
| Theorems/Thm_ModularCurve_order_qExpand.lean | fb7a14df48ae9ee2365c86eabac75c1b8adb14a6 | S5 Abel–Jacobi converse direct dependency: q-expansion valuation order (theorem wrapper) |
| P2M/Sol/S_ModularCurve_order_qExpand.lean | dfdb8550d116a7acd2d5c79bf127f4e762869bde | S5 Abel–Jacobi converse direct dependency: q-expansion valuation order (proof) |

## 44. File-level pins for the S5 Abel–Jacobi converse canonical-divisor and Petersson support

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_hasCanonicalDivisor_of_isCurveOver.lean | 70c40761854cd1eedc8f4785699a5f2aebe12c55 | S5 Abel–Jacobi converse recursive dependency: Existence of a canonical divisor for a curve-over field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_hasCanonicalDivisor_of_isCurveOver.lean | b48049e67ca9cdce07d3007e14b72a3367256065 | S5 Abel–Jacobi converse recursive dependency: Existence of a canonical divisor for a curve-over field (proof) |
| Theorems/Thm_AlgebraicCurve_dCoordGenerates_of_isCurveOver.lean | 1fd6eb6207dd3e5f14422ecc2f808348d3d54b7e | S5 Abel–Jacobi converse recursive dependency: Generation of the Kähler differential module by dCoord (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_dCoordGenerates_of_isCurveOver.lean | 38dc88742da16f1bb6da9eacefe62a4a6835d81b | S5 Abel–Jacobi converse recursive dependency: Generation of the Kähler differential module by dCoord (proof) |
| Theorems/Thm_AlgebraicCurve_essFiniteType_of_transcendental_of_finiteDimensional.lean | d04352e154ad4173514225c813044550445db5b6 | S5 Abel–Jacobi converse recursive dependency: Essential finite type from transcendence and finite dimensionality (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_essFiniteType_of_transcendental_of_finiteDimensional.lean | ba4f112461b9ea9ba8d2303eb4a6bdf19b897cc0 | S5 Abel–Jacobi converse recursive dependency: Essential finite type from transcendence and finite dimensionality (proof) |
| Theorems/Thm_AlgebraicCurve_functionFieldRiemannRoch_of_isAlgClosed_of_transcendental.lean | ab6ea45bd16899ba44899843fee7736989204dee | S5 Abel–Jacobi converse recursive dependency: Function-field Riemann–Roch over an algebraically closed constant field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_functionFieldRiemannRoch_of_isAlgClosed_of_transcendental.lean | 550cb3a597ba124278ec36b7c850afb020d9da4a | S5 Abel–Jacobi converse recursive dependency: Function-field Riemann–Roch over an algebraically closed constant field (proof) |
| Theorems/Thm_AlgebraicCurve_exists_ordDifferential_eq_neg_one_of_ne.lean | e767af3a5b4292ca37d6efa5b662339cfee3897d | S5 Abel–Jacobi converse recursive dependency: Existence of a differential with prescribed negative order away from a point (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_ordDifferential_eq_neg_one_of_ne.lean | affe948a10d6844c2b86c01c1f9b91491ee49ed2 | S5 Abel–Jacobi converse recursive dependency: Existence of a differential with prescribed negative order away from a point (proof) |
| Theorems/Thm_KaehlerDifferential_exists_unique_smul_D_of_transcendental.lean | 832c90da07fc4cb7975777517491eb4640fb7609 | S5 Abel–Jacobi converse recursive dependency: Unique generator of Kähler differentials under transcendence (theorem wrapper) |
| P2M/Sol/S_KaehlerDifferential_exists_unique_smul_D_of_transcendental.lean | 964b3d172f319794fdd552abdd35ff59c68a6011 | S5 Abel–Jacobi converse recursive dependency: Unique generator of Kähler differentials under transcendence (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_exists_realize_mul_deriv_realize_eq_div_add.lean | 8e268caf87bb0a79eb1c51e8c2268704be54d5b4 | S5 Abel–Jacobi converse recursive dependency: Realization identity for a quotient derivative on the complex-place dictionary (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_exists_realize_mul_deriv_realize_eq_div_add.lean | 119fddb8cc379a076f32b06889c69d66f29bbd8c | S5 Abel–Jacobi converse recursive dependency: Realization identity for a quotient derivative on the complex-place dictionary (proof) |
| Theorems/Thm_ModularCurve_exists_isBigO_slash_realize_mul_deriv_realize_of_forall_ordDifferential_nonneg.lean | 886aac1043291a373b853da6cce2a9e5c6982224 | S5 Abel–Jacobi converse recursive dependency: Growth bound for the slash-realized derivative under nonnegative differential orders (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_isBigO_slash_realize_mul_deriv_realize_of_forall_ordDifferential_nonneg.lean | 0509558c77ec5fcbff4037a2375a926bc6fee6c7 | S5 Abel–Jacobi converse recursive dependency: Growth bound for the slash-realized derivative under nonnegative differential orders (proof) |
| Theorems/Thm_ModularCurve_finrank_parabolicHoms_le_two_mul_genusFormula.lean | 1e523890e7cae3700fd6302cda9424694bc7e6e4 | S5 Abel–Jacobi converse recursive dependency: Parabolic-hom dimension bound in terms of the genus formula (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finrank_parabolicHoms_le_two_mul_genusFormula.lean | 100376ea7247b11bb281b75784a29e32092185e7 | S5 Abel–Jacobi converse recursive dependency: Parabolic-hom dimension bound in terms of the genus formula (proof) |
| Theorems/Thm_CuspForm_genusFormula_le_finrank_gamma0_weight_two.lean | 300acfa6558d6355d8b91bb9b425510110f08f89 | S5 Abel–Jacobi converse recursive dependency: Genus-formula lower bound for the Gamma0 weight-two cusp-form dimension (theorem wrapper) |
| P2M/Sol/S_CuspForm_genusFormula_le_finrank_gamma0_weight_two.lean | 77556e01937c58325793dd2afbcb5be2f7ecca00 | S5 Abel–Jacobi converse recursive dependency: Genus-formula lower bound for the Gamma0 weight-two cusp-form dimension (proof) |
| Theorems/Thm_ModularCurve_exists_eq_const_of_norm_multiplier_eq_one.lean | 1217e670173fb01ec6a43798da01ea5f4b244647 | S5 Abel–Jacobi converse recursive dependency: Constancy of a multiplier with unit norm (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_eq_const_of_norm_multiplier_eq_one.lean | 766ee6b30463876e4239da61addc525bd26d6b4a | S5 Abel–Jacobi converse recursive dependency: Constancy of a multiplier with unit norm (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_exists_norm_multiplier_eq_one_and_abelJacobi_add_petersson_mem_periodLattice.lean | d7ac04ad37e32ebd7a2e461e77af0eca0ed111ca | S5 Abel–Jacobi converse recursive dependency: Norm-one multiplier and Petersson-period correction from the Abel–Jacobi lattice condition (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_exists_norm_multiplier_eq_one_and_abelJacobi_add_petersson_mem_periodLattice.lean | 91d289fabfc40aa416a4cd7578d5d5ce1923a310 | S5 Abel–Jacobi converse recursive dependency: Norm-one multiplier and Petersson-period correction from the Abel–Jacobi lattice condition (proof) |
| Theorems/Thm_ModularCurve_petersson_mem_periodLattice_iff_re_period_int.lean | b00178475b5e7b21fe8fb3d5b5cd6cdf631cae3e | S5 Abel–Jacobi converse recursive dependency: Petersson period-lattice membership characterized by integral real periods (theorem wrapper) |
| P2M/Sol/S_ModularCurve_petersson_mem_periodLattice_iff_re_period_int.lean | dd37159d05baaaa6fcb04a94c5f6122d2e268082 | S5 Abel–Jacobi converse recursive dependency: Petersson period-lattice membership characterized by integral real periods (proof) |
| Definitions/Def_ModularCurve_CanonicalDivisorUniformizer.lean | b2db50f06dfcc8bcf5550d375051c6f59d57cd95 | S5 Abel–Jacobi converse supporting definition: place uniformizer, order-one property and Kähler dCoord identity |
| Definitions/Def_AutomorphicForm_Gamma0FundamentalSet.lean | 0102f65cae422e008c59df36582550874f96092f | S5 Abel–Jacobi converse supporting definition: finite-covolume Gamma0 fundamental set and compact truncations |

## 45. File-level pins for the S5 Abel–Jacobi converse Riemann–Roch, cusp-space and Petersson layer

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_exists_separating_transcendental_of_perfectField.lean | 6701ae21d521b806b81af8784042f8a1975ca0ff | S5 Abel–Jacobi converse recursive dependency: Separating transcendence over a perfect field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_separating_transcendental_of_perfectField.lean | 45443a962a2e86ead8dd7062ac15c7d7c9dbf8d3 | S5 Abel–Jacobi converse recursive dependency: Separating transcendence over a perfect field (proof) |
| Theorems/Thm_AlgebraicCurve_isCurveOver_ratFunc.lean | 49e6cdd03f40368d0093dbdb049c1c2da50f0387 | S5 Abel–Jacobi converse recursive dependency: Curve-over criterion for a rational-function field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_isCurveOver_ratFunc.lean | 68523c31fbf208df1abf5de59f5c7cbe4f1c2882 | S5 Abel–Jacobi converse recursive dependency: Curve-over criterion for a rational-function field (proof) |
| Theorems/Thm_AlgebraicCurve_functionFieldRiemannRoch_of_isAlgClosed_of_isCurveOver.lean | 8eca21955e2b33c61f5889c76db6c6de575bfac6 | S5 Abel–Jacobi converse recursive dependency: Function-field Riemann–Roch under the curve-over hypothesis (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_functionFieldRiemannRoch_of_isAlgClosed_of_isCurveOver.lean | d1308d4718ae95981744bf846a6eec1149d27dd3 | S5 Abel–Jacobi converse recursive dependency: Function-field Riemann–Roch under the curve-over hypothesis (proof) |
| Theorems/Thm_ModularCurve_Period_six_mul_finrank_parabolicHoms_add_le_index.lean | 84d1bf7f3e375b7a879d81e404d8ccad465e5dae | S5 Abel–Jacobi converse recursive dependency: Period/parabolic-hom dimension-index bound (theorem wrapper) |
| P2M/Sol/S_ModularCurve_Period_six_mul_finrank_parabolicHoms_add_le_index.lean | 66e9b2e5327ad45fcd7b6584c1fe144ee627dfa6 | S5 Abel–Jacobi converse recursive dependency: Period/parabolic-hom dimension-index bound (proof) |
| Theorems/Thm_ModularCurve_natCard_fixedPoints_S_cosets_Gamma0_eq_nuTwo.lean | 9b695e337e2edee920e7ff455642711b6d6e86c7 | S5 Abel–Jacobi converse recursive dependency: Gamma0 fixed-point count for S-cosets (theorem wrapper) |
| P2M/Sol/S_ModularCurve_natCard_fixedPoints_S_cosets_Gamma0_eq_nuTwo.lean | 49bf7696c89aba44ccf4ba92d079514b76d1bfbc | S5 Abel–Jacobi converse recursive dependency: Gamma0 fixed-point count for S-cosets (proof) |
| Theorems/Thm_ModularCurve_natCard_fixedPoints_ST_cosets_Gamma0_eq_nuThree.lean | d82017d6463f835a81981d7b35d8c66b24aaa8c0 | S5 Abel–Jacobi converse recursive dependency: Gamma0 fixed-point count for ST-cosets (theorem wrapper) |
| P2M/Sol/S_ModularCurve_natCard_fixedPoints_ST_cosets_Gamma0_eq_nuThree.lean | 910992475a95ea96a37ddb041820d96bbd63916f | S5 Abel–Jacobi converse recursive dependency: Gamma0 fixed-point count for ST-cosets (proof) |
| Theorems/Thm_ModularCurve_CuspSpace_card_cuspSpace_eq_cuspCount.lean | 3eab3550b239f759ac6e752a3fd07f739ba02025 | S5 Abel–Jacobi converse recursive dependency: Cusp-space cardinality equals cusp count (theorem wrapper) |
| P2M/Sol/S_ModularCurve_CuspSpace_card_cuspSpace_eq_cuspCount.lean | cbc986d71c5ea482c9ab176b78f6c1b35c85d20d | S5 Abel–Jacobi converse recursive dependency: Cusp-space cardinality equals cusp count (proof) |
| Theorems/Thm_ModularCurve_exists_cuspForm_coeffMap_diffQExpBar_eq_qExpansion_of_mem_regularDifferentialsBar.lean | e3166f970a6946f86df585ea36ecbf492ef68746 | S5 Abel–Jacobi converse recursive dependency: Cusp-form q-expansion from regular differential data (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_cuspForm_coeffMap_diffQExpBar_eq_qExpansion_of_mem_regularDifferentialsBar.lean | ab627807536c221b07abee2c98fa13b95233b2d4 | S5 Abel–Jacobi converse recursive dependency: Cusp-form q-expansion from regular differential data (proof) |
| Theorems/Thm_ModularCurve_diffQExpBar_injective_of_neZero.lean | ef959f894c5c51c5d6470bc0f2240f06ed88aedd | S5 Abel–Jacobi converse recursive dependency: Injectivity of the differential q-expansion map (theorem wrapper) |
| P2M/Sol/S_ModularCurve_diffQExpBar_injective_of_neZero.lean | 70942aa04ed6115e5f058b64bce20c5e132430cc | S5 Abel–Jacobi converse recursive dependency: Injectivity of the differential q-expansion map (proof) |
| Theorems/Thm_AlgebraicCurve_finite_and_finrank_regularDifferentials_eq_genus.lean | ea13333b392b1dc94fc59a51015707111c46ed9e | S5 Abel–Jacobi converse recursive dependency: Finite-dimensional regular differentials and genus formula (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_finite_and_finrank_regularDifferentials_eq_genus.lean | 4e37e1505ba9baeebc19dc960d852324a84bbb48 | S5 Abel–Jacobi converse recursive dependency: Finite-dimensional regular differentials and genus formula (proof) |
| Theorems/Thm_CongruenceSubgroup_one_mem_strictPeriods_Gamma0.lean | d47b991cdf85f0b8d8a223f0b9a631de72b2a493 | S5 Abel–Jacobi converse recursive dependency: Unit element in strict Gamma0 periods (theorem wrapper) |
| P2M/Sol/S_CongruenceSubgroup_one_mem_strictPeriods_Gamma0.lean | 6fdf9703c815d88945e1b4f2b59334a45e106384 | S5 Abel–Jacobi converse recursive dependency: Unit element in strict Gamma0 periods (proof) |
| Theorems/Thm_ModularCurve_exists_cuspForm_petersson_eq.lean | cda480f957d193d067ec3b1a809b317f9a68ad1c | S5 Abel–Jacobi converse recursive dependency: Cusp form realizing a prescribed Petersson datum (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_cuspForm_petersson_eq.lean | 8d931679092d870b456c63fb27a8400157c47934 | S5 Abel–Jacobi converse recursive dependency: Cusp form realizing a prescribed Petersson datum (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_multiplier_eq_exp_of_abelJacobi_add_petersson_eq_zero.lean | 0b72bfe002ab4266b45f1a2466fd80019aa8ef8b | S5 Abel–Jacobi converse recursive dependency: Multiplier expression from Abel–Jacobi plus Petersson data (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_multiplier_eq_exp_of_abelJacobi_add_petersson_eq_zero.lean | 89ff4f05f66165ca308cfdcb85dc888908c4a567 | S5 Abel–Jacobi converse recursive dependency: Multiplier expression from Abel–Jacobi plus Petersson data (proof) |
| Theorems/Thm_ModularCurve_integral_petersson_gammaFundamentalSet_eq_sum_conj_period_mul_edgeIntegral.lean | bcb9beb3c8f7bd05a253791786558c6d3f15e1c1 | S5 Abel–Jacobi converse recursive dependency: Petersson integral as a sum over paired boundary edges (theorem wrapper) |
| P2M/Sol/S_ModularCurve_integral_petersson_gammaFundamentalSet_eq_sum_conj_period_mul_edgeIntegral.lean | 4c7c289bf29a2e60be88b07cc8b559cccecddfd8 | S5 Abel–Jacobi converse recursive dependency: Petersson integral as a sum over paired boundary edges (proof) |
| Theorems/Thm_ModularCurve_sum_period_mul_edgeIntegral_eq_zero.lean | b27b155bea1210ad9946a24bf4ba6370d2cd470a | S5 Abel–Jacobi converse recursive dependency: Vanishing of the weighted period-edge-integral sum (theorem wrapper) |
| P2M/Sol/S_ModularCurve_sum_period_mul_edgeIntegral_eq_zero.lean | a7da200dbfde5516c8fe301f9cc9075a9f9514e8 | S5 Abel–Jacobi converse recursive dependency: Vanishing of the weighted period-edge-integral sum (proof) |
| Theorems/Thm_ModularCurve_exists_mem_periodLattice_eq_sum_intCast_mul_edgeIntegral_of_isParabolicHom.lean | 6a3f004dc63c9160eff17beeae2922ae74b7383b | S5 Abel–Jacobi converse recursive dependency: Period-lattice membership from integral edge coefficients (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_mem_periodLattice_eq_sum_intCast_mul_edgeIntegral_of_isParabolicHom.lean | cfe748e358538c92283d6504be0c0f74158e8513 | S5 Abel–Jacobi converse recursive dependency: Period-lattice membership from integral edge coefficients (proof) |
| Theorems/Thm_ModularCurve_exists_isParabolicHom_sum_intCast_mul_edgeIntegral_eq_period.lean | 2f6d228ded6d12a7a5f07be1ec5828814824aae4 | S5 Abel–Jacobi converse recursive dependency: Parabolic homomorphism expressed by edge integrals (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_isParabolicHom_sum_intCast_mul_edgeIntegral_eq_period.lean | b24ed0c7a43e11fca1d87ff71fd97faf448809b9 | S5 Abel–Jacobi converse recursive dependency: Parabolic homomorphism expressed by edge integrals (proof) |
| Definitions/Def_AlgebraicCurve_CanonicalDivisor.lean | 592313fa7e42917c4f386a2e9d87d6161977f170 | S5 Abel–Jacobi converse supporting definition: Canonical divisor data for algebraic curves |
| Definitions/Def_AlgebraicCurve_RiemannRochRows.lean | 91716a2329d3251e36880d606272edba96ae376d | S5 Abel–Jacobi converse supporting definition: Riemann–Roch row and repartition structures |
| Definitions/Def_ModularCurve_CuspSpace.lean | b7283cef3264468b4f55128fa4e24b6734e494fc | S5 Abel–Jacobi converse supporting definition: Gamma0 cusp-space data |
| Definitions/Def_ModularCurve_HeckeDifferential.lean | c12ad5ef49e65cc653cc0bced3ebc178e6d9d0f8 | S5 Abel–Jacobi converse supporting definition: Hecke action on regular modular differentials |
| Definitions/Def_AutomorphicForm_FundamentalDomainVolume.lean | 5ba800d0d0a3912546dc8adf09f1253183d64d4d | S5 Abel–Jacobi converse supporting definition: Finite-volume modular fundamental-domain measure |
| Definitions/Def_AutomorphicForm_SiegelSetCover.lean | 1b9eaa576b8ec4fe705d74d2af4e48768a997f99 | S5 Abel–Jacobi converse supporting definition: Siegel-set cover for Gamma0 fundamental domains |

## 46. File-level pins for the S5 Abel–Jacobi converse residue, q-expansion and Petersson dependencies

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_residueTheoremK_of_isAlgClosed.lean | a05b7408c091a3dedf236351866b2f44566f5986 | S5 Abel–Jacobi converse recursive dependency: Residue theorem for an algebraic function field over an algebraically closed constant field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_residueTheoremK_of_isAlgClosed.lean | 9d9498b38d7a34530032d959d4d119405650d380 | S5 Abel–Jacobi converse recursive dependency: Residue theorem for an algebraic function field over an algebraically closed constant field (proof) |
| Theorems/Thm_AlgebraicCurve_functionFieldRiemannRoch_of_residueTheoremK_of_isAlgClosed.lean | 5e7590c163b0aa188fe168662295b9df8e657e6c | S5 Abel–Jacobi converse recursive dependency: Function-field Riemann–Roch derived from the residue theorem (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_functionFieldRiemannRoch_of_residueTheoremK_of_isAlgClosed.lean | 0bfb12649f7bc76d2b88ba8edc7ecd8581d32161 | S5 Abel–Jacobi converse recursive dependency: Function-field Riemann–Roch derived from the residue theorem (proof) |
| Theorems/Thm_ModularCurve_CuspSpace_exists_normalForm.lean | bb058c0429eb4a2007ca4e1220608d6167d46385 | S5 Abel–Jacobi converse recursive dependency: Existence of a normal form for the Gamma0 cusp space (theorem wrapper) |
| P2M/Sol/S_ModularCurve_CuspSpace_exists_normalForm.lean | e971ad093044549d9b3574272d259d1242e5c2eb | S5 Abel–Jacobi converse recursive dependency: Existence of a normal form for the Gamma0 cusp space (proof) |
| Theorems/Thm_ModularCurve_CuspSpace_normalFormCriterion.lean | ccf41a00cf9671556c1c6191412436e570f1bcc6 | S5 Abel–Jacobi converse recursive dependency: Characterization of the cusp-space normal form (theorem wrapper) |
| P2M/Sol/S_ModularCurve_CuspSpace_normalFormCriterion.lean | 93568f6a1df66edd3b79b33a357390d0b17c015a | S5 Abel–Jacobi converse recursive dependency: Characterization of the cusp-space normal form (proof) |
| Theorems/Thm_ModularCurve_ord_jBar_sub_eq_one_of_ne_zero_of_ne.lean | b3f6681374ece4193956254d6b4171929bb10235 | S5 Abel–Jacobi converse recursive dependency: Local order-one identity for j-bar away from the exceptional points (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ord_jBar_sub_eq_one_of_ne_zero_of_ne.lean | 0f4c5d1bc694273d9741b10c91d2fef4c49b9c09 | S5 Abel–Jacobi converse recursive dependency: Local order-one identity for j-bar away from the exceptional points (proof) |
| Theorems/Thm_ModularCurve_ord_jBar_dvd_three.lean | 3fdbe85170f24f80db1cfb4682d04e50a497d4de | S5 Abel–Jacobi converse recursive dependency: Divisibility-by-three bound for the j-bar order (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ord_jBar_dvd_three.lean | 14bc747fce66b524ef6722ec2fcf9d617c5075a4 | S5 Abel–Jacobi converse recursive dependency: Divisibility-by-three bound for the j-bar order (proof) |
| Theorems/Thm_ModularCurve_ord_jBar_sub_1728_dvd_two.lean | 4910c10000e4bd22bc1122494df9c60f1f26d5e9 | S5 Abel–Jacobi converse recursive dependency: Divisibility-by-two bound for the j-bar-minus-1728 order (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ord_jBar_sub_1728_dvd_two.lean | cad7a9347df5e48a66366cd3aa9c0dbb55aa4712 | S5 Abel–Jacobi converse recursive dependency: Divisibility-by-two bound for the j-bar-minus-1728 order (proof) |
| Theorems/Thm_AlgebraicCurve_isIntegral_adjoin_of_forall_ord_nonneg.lean | 48ee8eb6d92cb382c67a426d08195548147dfd12 | S5 Abel–Jacobi converse recursive dependency: Integrality in a finite field adjunction from nonnegative place orders (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_isIntegral_adjoin_of_forall_ord_nonneg.lean | e28df133cd3086c3d5913c45844c9d7e0c3e1890 | S5 Abel–Jacobi converse recursive dependency: Integrality in a finite field adjunction from nonnegative place orders (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ordDiff_D_eq_ord_sub_one.lean | 4bd87be9b2eca405c6f6f97a4ad2b7477fe66a7f | S5 Abel–Jacobi converse recursive dependency: Place order formula for differentials (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ordDiff_D_eq_ord_sub_one.lean | bf012abe727d89641590f6b7668375bfcf74b082 | S5 Abel–Jacobi converse recursive dependency: Place order formula for differentials (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ordDiff_smul_of_perfectField.lean | b86af678ad249465922cda48a28fad29eca91d52 | S5 Abel–Jacobi converse recursive dependency: Scaling formula for differential orders over a perfect field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ordDiff_smul_of_perfectField.lean | 568425d74d622d95c30f9bc9cdf44bff3c5ecfe2 | S5 Abel–Jacobi converse recursive dependency: Scaling formula for differential orders over a perfect field (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_add_eq_of_lt.lean | e8d113df49e7009da95b19e2fa7402f78cbfc620 | S5 Abel–Jacobi converse recursive dependency: Additivity of place order under a strict valuation inequality (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_add_eq_of_lt.lean | 16288831aadf6619b43ee0b34be0138162fd2294 | S5 Abel–Jacobi converse recursive dependency: Additivity of place order under a strict valuation inequality (proof) |
| Theorems/Thm_ModularCurve_sum_neg_ord_jBar_eq_dedekindPsi.lean | c972d4fe8d23c9578419f8a8c0bd3b7821e2b86f | S5 Abel–Jacobi converse recursive dependency: Sum of negative j-bar orders and Dedekind psi (theorem wrapper) |
| P2M/Sol/S_ModularCurve_sum_neg_ord_jBar_eq_dedekindPsi.lean | 521a7953741ca30ce8cdd2030caa6a7e1c0ebf2c | S5 Abel–Jacobi converse recursive dependency: Sum of negative j-bar orders and Dedekind psi (proof) |
| Theorems/Thm_AlgebraicCurve_regularDiffs_eq_regularDifferentials.lean | 5710b09f74d27d5f6edec284226e04c97a970f1f | S5 Abel–Jacobi converse recursive dependency: Equivalence of regular-differential predicates (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_regularDiffs_eq_regularDifferentials.lean | c9af9d7124a537d98ff6d9cae6fae003083dd4d3 | S5 Abel–Jacobi converse recursive dependency: Equivalence of regular-differential predicates (proof) |
| Theorems/Thm_AlgebraicCurve_mem_regularDiffs_iff.lean | 9f0ac5809d9f61e811a7f500ad51c4a232a80cc8 | S5 Abel–Jacobi converse recursive dependency: Membership criterion for regular differentials (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_mem_regularDiffs_iff.lean | 1380c8cb5c7692e483b4a01e4571cd0aeaf0b739 | S5 Abel–Jacobi converse recursive dependency: Membership criterion for regular differentials (proof) |
| Theorems/Thm_ModularCurve_finiteDimensional_adjoin_coeffEmb_jq_of_neZero.lean | a74a9b6206b5a9294122e3694ebb668d5e08618e | S5 Abel–Jacobi converse recursive dependency: Finite-dimensionality of the coefficient-embedding j(q) adjunction (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finiteDimensional_adjoin_coeffEmb_jq_of_neZero.lean | 8817793619d3eb055953ac8617ba4388918cf8ac | S5 Abel–Jacobi converse recursive dependency: Finite-dimensionality of the coefficient-embedding j(q) adjunction (proof) |
| Theorems/Thm_ModularForm_exists_cuspForm_mul_eq_of_analyticOrderAt_le.lean | df38a63607a22fb717d41ebfa712603eb659870e | S5 Abel–Jacobi converse recursive dependency: Cusp-form multiplication from an analytic-order bound (theorem wrapper) |
| P2M/Sol/S_ModularForm_exists_cuspForm_mul_eq_of_analyticOrderAt_le.lean | a9861d18eafa41d99bf17d07f2cd4ae871f083ef | S5 Abel–Jacobi converse recursive dependency: Cusp-form multiplication from an analytic-order bound (proof) |
| Theorems/Thm_ModularCurve_analyticOrderAt_le_of_isIntegral_adjoin_coeffEmb_jq.lean | 7c8d65a6eb68f9a3e11149bbc1198a955d5f75e2 | S5 Abel–Jacobi converse recursive dependency: Analytic order bound from integrality in the coefficient adjunction (theorem wrapper) |
| P2M/Sol/S_ModularCurve_analyticOrderAt_le_of_isIntegral_adjoin_coeffEmb_jq.lean | 521dc8399d75b404a4a893b045d2d24adb6e6fcd | S5 Abel–Jacobi converse recursive dependency: Analytic order bound from integrality in the coefficient adjunction (proof) |
| Theorems/Thm_ModularCurve_eventually_norm_slash_le_of_isIntegral_adjoin_coeffEmb_jq_inv.lean | f4ca816270ebcc8b1621c5d623d7254f38ec4465 | S5 Abel–Jacobi converse recursive dependency: Eventual slash-norm bound for the inverse integral coefficient function (theorem wrapper) |
| P2M/Sol/S_ModularCurve_eventually_norm_slash_le_of_isIntegral_adjoin_coeffEmb_jq_inv.lean | 2b6dba45f0894dc11b0bef7ec5a6771e2000f215 | S5 Abel–Jacobi converse recursive dependency: Eventual slash-norm bound for the inverse integral coefficient function (proof) |
| Theorems/Thm_ModularForm_exists_gamma0_qExpansion_eq_of_levelOne.lean | bb60b1a2fb12a97a8742954a1974dca560b9ed18 | S5 Abel–Jacobi converse recursive dependency: Gamma0 q-expansion realization from level-one input (theorem wrapper) |
| P2M/Sol/S_ModularForm_exists_gamma0_qExpansion_eq_of_levelOne.lean | 96dc9329a1957efbee5ed349fafd4e5ca69b450f | S5 Abel–Jacobi converse recursive dependency: Gamma0 q-expansion realization from level-one input (proof) |
| Theorems/Thm_omegaRow_T2.lean | 5cf4f33241af6da88850342497aed9e6ccd2d45c | S5 Abel–Jacobi converse recursive dependency: Hecke T2 action on the omega row (theorem wrapper) |
| P2M/Sol/S_omegaRow_T2.lean | 576b990cc7d3962664721808b52a881a6a1b26d7 | S5 Abel–Jacobi converse recursive dependency: Hecke T2 action on the omega row (proof) |
| Theorems/Thm_ModularCurve_thetaL_coeffMap_eq_coeffMap_single_mul_derivative.lean | 0b748f9649f5900a1aa40a96335b16a48f2ff07f | S5 Abel–Jacobi converse recursive dependency: Theta-L coefficient-map derivative identity (theorem wrapper) |
| P2M/Sol/S_ModularCurve_thetaL_coeffMap_eq_coeffMap_single_mul_derivative.lean | dfb9b3b523a18ea7ff920966657317df0db8350a | S5 Abel–Jacobi converse recursive dependency: Theta-L coefficient-map derivative identity (proof) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_nonempty_place_of_ratFunc_tower.lean | 189a52aa50bae5360d11a5688a54f5d1a0098c92 | S5 Abel–Jacobi converse recursive dependency: Nonempty place above a rational-function-field tower (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_nonempty_place_of_ratFunc_tower.lean | 710613c03ba05fa2226240b235249f05ddbcfda6 | S5 Abel–Jacobi converse recursive dependency: Nonempty place above a rational-function-field tower (proof) |
| Theorems/Thm_AlgebraicCurve_Place_isRational_of_isAlgClosed.lean | 3211a90190b1b0b2ec82adb8073c548d2c90dc2d | S5 Abel–Jacobi converse recursive dependency: Rationality of places over an algebraically closed constant field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_isRational_of_isAlgClosed.lean | 733794ca3149c706d453dc03a6a236664d936c0e | S5 Abel–Jacobi converse recursive dependency: Rationality of places over an algebraically closed constant field (proof) |
| Theorems/Thm_AlgebraicCurve_constantsAreBase_of_exists_isRational.lean | a13cc1b398982d8c53dde9889f1e280c11bba896 | S5 Abel–Jacobi converse recursive dependency: Descent of constants from existence of a rational place (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_constantsAreBase_of_exists_isRational.lean | 563581125502e3fa84885909fc3bf048e85a02f6 | S5 Abel–Jacobi converse recursive dependency: Descent of constants from existence of a rational place (proof) |
| Theorems/Thm_ModularCurve_periodAlong_add_petersson_mem_periodLattice_of_multiplier_eq_exp.lean | 48b91c89aef3b7f1c026cea38c08e3d25217bd7b | S5 Abel–Jacobi converse recursive dependency: Period plus Petersson period-lattice membership from an exponential multiplier formula (theorem wrapper) |
| P2M/Sol/S_ModularCurve_periodAlong_add_petersson_mem_periodLattice_of_multiplier_eq_exp.lean | e48e1927218669856f0d928b489ec14ffb6bbe2c | S5 Abel–Jacobi converse recursive dependency: Period plus Petersson period-lattice membership from an exponential multiplier formula (proof) |
| Theorems/Thm_ModularCurve_exists_cuspForm_multiplier_eq_exp_of_norm_eq_one.lean | 17cea628d74fe1ce5ec376742d506334797da949 | S5 Abel–Jacobi converse recursive dependency: Cusp-form correction of a unit-norm multiplier (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_cuspForm_multiplier_eq_exp_of_norm_eq_one.lean | b563880015870d8355274abbcad595922e861747 | S5 Abel–Jacobi converse recursive dependency: Cusp-form correction of a unit-norm multiplier (proof) |
| Definitions/Def_AlgebraicCurve_LocalResidue.lean | 17df0c6cafd5384702425d135854385f64c8b1fb | S5 Abel–Jacobi converse recursive definition: Local residue structure on an algebraic curve |
| Definitions/Def_AlgebraicCurve_Differentials.lean | 428fe478c09fee074036f5e46aea027dde9b410a | S5 Abel–Jacobi converse recursive definition: Algebraic differentials and module structure |
| Definitions/Def_ModularCurve_QExpansionDiff.lean | 1ee4e138915f648a8394a7711a32c7eca9ea33d3 | S5 Abel–Jacobi converse recursive definition: Differential of q-expansion coefficients |
| Definitions/Def_AlgebraicCurve_PlaceCompletion.lean | 2fc43be0ab54133c0e4135006985a33d1b7ab693 | S5 Abel–Jacobi converse recursive definition: Completion of a function field at an algebraic place |
| Definitions/Def_AlgebraicCurve_CanonicalLocalResidueInstanceV2.lean | fb4737292645a892ee53bddf82d8e846bbae96e4 | S5 Abel–Jacobi converse recursive definition: Version-two canonical local residue instance |
| Definitions/Def_AlgebraicCurve_WeilOfKaehler.lean | 5ffbeff290929ee7ac8d1b5e8a7bf644d805894f | S5 Abel–Jacobi converse recursive definition: Weil differential structure induced by Kähler differentials |
| Definitions/Def_AutomorphicForm_FundamentalDomainExactVolume.lean | 1f9530dac0eea01282998534645a3efec74da4f4 | S5 Abel–Jacobi converse recursive definition: Exact volume of the automorphic fundamental domain |
| Definitions/Def_Gamma0HeckeOperatorHom.lean | a622b1a229b4dcbbe40119db5a9f06d90655edda | S5 Abel–Jacobi converse recursive definition: Gamma0 Hecke operator homomorphism on coefficient data |
| Definitions/Def_AlgebraicCurve_Correspondence.lean | b129945653bb2e9aa203a3f0f7fb65815a50a488 | S5 Abel–Jacobi converse recursive definition: Correspondences between algebraic curves |

## 48. File-level pins for the S5 Abel–Jacobi converse valuation, Weierstrass and Petersson descendants

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_residueTraceCompletionCommute.lean | ad57f4cfd57e23ef09e74b57e4d430fc10773f9f | S5 Abel–Jacobi recursive dependency: AlgebraicCurve residueTraceCompletionCommute (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_residueTraceCompletionCommute.lean | 1c4798e56086f7e233b634a472687c44fa84f850 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve residueTraceCompletionCommute (proof) |
| Theorems/Thm_AlgebraicCurve_residueTheoremK_ratFunc_of_isAlgClosed.lean | fc55fc9406a8a5d0aa1c90615ccb22d79b3b3443 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve residueTheoremK ratFunc of isAlgClosed (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_residueTheoremK_ratFunc_of_isAlgClosed.lean | eb0c8ef8bbed58b1995307aeb824432941b57dca | S5 Abel–Jacobi recursive dependency: AlgebraicCurve residueTheoremK ratFunc of isAlgClosed (proof) |
| Theorems/Thm_ModularCurve_ratPoint_eq_ratPoint_iff_of_isCoprime.lean | d572be0c6136157e34548a76fe3921112b337dc1 | S5 Abel–Jacobi recursive dependency: ModularCurve ratPoint eq ratPoint iff of isCoprime (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ratPoint_eq_ratPoint_iff_of_isCoprime.lean | bec76f33c9a7adeb8ce1c8cc54f8c173d8d26d9d | S5 Abel–Jacobi recursive dependency: ModularCurve ratPoint eq ratPoint iff of isCoprime (proof) |
| Theorems/Thm_ModularCurve_exists_elliptic_cycSub_orbitMap.lean | 18956bd3b3d9bf603ba76ee69178ff4dc579b77b | S5 Abel–Jacobi recursive dependency: ModularCurve exists elliptic cycSub orbitMap (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_elliptic_cycSub_orbitMap.lean | 7094370aaa7c90e69178d6621866b50837b96c7a | S5 Abel–Jacobi recursive dependency: ModularCurve exists elliptic cycSub orbitMap (proof) |
| Theorems/Thm_ModularCurve_sameOrbit_iff_eq_of_c4_ne_zero_of_c6_ne_zero.lean | 6425f4bae313fa1d17e1e0918077aab80a7e150e | S5 Abel–Jacobi recursive dependency: ModularCurve sameOrbit iff eq of c4 ne zero of c6 ne zero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_sameOrbit_iff_eq_of_c4_ne_zero_of_c6_ne_zero.lean | a709a9d6c2ed1f9da1319900af0c79e9f6b816a2 | S5 Abel–Jacobi recursive dependency: ModularCurve sameOrbit iff eq of c4 ne zero of c6 ne zero (proof) |
| Theorems/Thm_ModularCurve_finite_cycSub.lean | bf8cf39a6d7be5d086d0506d1def61a7b93d157f | S5 Abel–Jacobi recursive dependency: ModularCurve finite cycSub (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finite_cycSub.lean | 38eb3f7589660d30906a5f72859f41de121fe96c | S5 Abel–Jacobi recursive dependency: ModularCurve finite cycSub (proof) |
| Theorems/Thm_WeierstrassCurve_exists_isUnit_discriminant_and_c4_cube_eq_mul_X_cube_powerSeries.lean | 37f3eef3bf6c6e0e169397210dfa830b7539fd0d | S5 Abel–Jacobi recursive dependency: WeierstrassCurve exists isUnit discriminant and c4 cube eq mul X cube powerSeries (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_isUnit_discriminant_and_c4_cube_eq_mul_X_cube_powerSeries.lean | f144102c5a924d0abce25dd198c70500e1267674 | S5 Abel–Jacobi recursive dependency: WeierstrassCurve exists isUnit discriminant and c4 cube eq mul X cube powerSeries (proof) |
| Theorems/Thm_WeierstrassCurve_hasRamBound_one_of_nsmul_eq_zero_of_isUnit_discriminant_powerSeries.lean | 934aaf21b66e1a791987556a897a7d758d2acc9c | S5 Abel–Jacobi recursive dependency: WeierstrassCurve hasRamBound one of nsmul eq zero of isUnit discriminant powerSeries (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_hasRamBound_one_of_nsmul_eq_zero_of_isUnit_discriminant_powerSeries.lean | f860276436d62a117d7641eb955225c2b0297aad | S5 Abel–Jacobi recursive dependency: WeierstrassCurve hasRamBound one of nsmul eq zero of isUnit discriminant powerSeries (proof) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_mem_of_isRoot_map_j_of_transcendental.lean | 405dbd9a36686c358bb23c1d44545b2fac6a942d | S5 Abel–Jacobi recursive dependency: ModularCurve ModularPolynomialData mem of isRoot map j of transcendental (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_mem_of_isRoot_map_j_of_transcendental.lean | 93adec4957b86d235e7550e17f27ce830bc55f78 | S5 Abel–Jacobi recursive dependency: ModularCurve ModularPolynomialData mem of isRoot map j of transcendental (proof) |
| Theorems/Thm_ModularCurve_ord_jBar_dvd_three_of_pos_of_forall_isRoot_hasRamBound.lean | ee7f2c23bbeb38bde9e03446da15749fbeec0b43 | S5 Abel–Jacobi recursive dependency: ModularCurve ord jBar dvd three of pos of forall isRoot hasRamBound (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ord_jBar_dvd_three_of_pos_of_forall_isRoot_hasRamBound.lean | 81091131bf9bd39178e0e722a362f6fffdfe84fc | S5 Abel–Jacobi recursive dependency: ModularCurve ord jBar dvd three of pos of forall isRoot hasRamBound (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_dvd_of_forall_hahnSeries_embedding_hasRamBound.lean | 1c7e3912e2676bca484e07e670f58b007621b6dd | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ord dvd of forall hahnSeries embedding hasRamBound (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_dvd_of_forall_hahnSeries_embedding_hasRamBound.lean | 9ce26d9664e3582367ea0b0f04ab35d5f0515eeb | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ord dvd of forall hahnSeries embedding hasRamBound (proof) |
| Theorems/Thm_WeierstrassCurve_exists_isUnit_discriminant_and_c6_sq_eq_mul_X_sq_powerSeries.lean | a267580052a809ba70d835a79a5b751f162aa346 | S5 Abel–Jacobi recursive dependency: WeierstrassCurve exists isUnit discriminant and c6 sq eq mul X sq powerSeries (theorem wrapper) |
| P2M/Sol/S_WeierstrassCurve_exists_isUnit_discriminant_and_c6_sq_eq_mul_X_sq_powerSeries.lean | 4043a87f9a3e7709aece67a43250b05e3d826950 | S5 Abel–Jacobi recursive dependency: WeierstrassCurve exists isUnit discriminant and c6 sq eq mul X sq powerSeries (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_of_valuationSubring.lean | 0946e28bfdcda59b067f47d76743cf68df8c7df8 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place exists of valuationSubring (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_of_valuationSubring.lean | 3dd546599a8e91f6db293012d902c875660f42e9 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place exists of valuationSubring (proof) |
| Theorems/Thm_AlgebraicCurve_Place_mem_of_ord_nonneg.lean | c644cd49656af9761f67704c2d2fc64da143f404 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place mem of ord nonneg (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_mem_of_ord_nonneg.lean | ede9f31348dea73a06b45bcadc8a5c3023a21c17 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place mem of ord nonneg (proof) |
| Theorems/Thm_AlgebraicCurve_Place_D_ne_zero_of_ord_ne_zero.lean | 3e0f9a5a6af3fa4a68bdb5707341f39bda7bd8fc | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place D ne zero of ord ne zero (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_D_ne_zero_of_ord_ne_zero.lean | 655500042235036f7bfc3e2a2a3fd0f4cf9b2831 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place D ne zero of ord ne zero (proof) |
| Theorems/Thm_AlgebraicCurve_Place_diffCoeff_smul_D_of_ord_ne_zero.lean | e7df7c97c1eb101e2b6d62449c49fab18e98518d | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place diffCoeff smul D of ord ne zero (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_diffCoeff_smul_D_of_ord_ne_zero.lean | cf22d2a17059aa37c592e70532673f962d830c6a | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place diffCoeff smul D of ord ne zero (proof) |
| Theorems/Thm_AlgebraicCurve_Place_diffCoeff_smul_D_eq.lean | aaba49d521a60f1814ed5f1e06f04fa1382d9ad8 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place diffCoeff smul D eq (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_diffCoeff_smul_D_eq.lean | 026802da6ef96366e16f779ac81c91d56457d931 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place diffCoeff smul D eq (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_ord_eq_one.lean | 943c3428bee02ea2e6e667fc0eac38d57e8d92d4 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place exists ord eq one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_ord_eq_one.lean | d3b402bec8900f938db495be4f78f344d2a5ede0 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place exists ord eq one (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_diffCoeff_D_nonneg.lean | 824158983282430b05e32401451cd8e760f0e599 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ord diffCoeff D nonneg (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_diffCoeff_D_nonneg.lean | 98e72e3afe489ce776be648c71fe24dcc1a08387 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ord diffCoeff D nonneg (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_neg.lean | c4d2acb1eb21c8fc44920a3119d78300624ffb9b | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ord neg (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_neg.lean | 8e789e763fddff4ac12874717ccdc36c1994539c | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ord neg (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_natCast.lean | 86c55e001bedbc1a66f9e3e9c2f031fbcf0e8482 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ord natCast (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_natCast.lean | ee1ff4e9160305f3202b69c7433b5b0467b3b746 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ord natCast (proof) |
| Theorems/Thm_AlgebraicCurve_Place_diffCoeff_smul_D_of_ord_eq_one.lean | aae0fc480ec96aa70082cd9e1fc465e50c740e9a | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place diffCoeff smul D of ord eq one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_diffCoeff_smul_D_of_ord_eq_one.lean | a02b55bdfe6b38235f28e037a11164dd2a830585 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place diffCoeff smul D of ord eq one (proof) |
| Theorems/Thm_AlgebraicCurve_Place_diffCoeff_smul_D_eq_of_ord_eq_one.lean | abe535871b0935f1f847f9a2282f3609d12671c8 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place diffCoeff smul D eq of ord eq one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_diffCoeff_smul_D_eq_of_ord_eq_one.lean | 4286844478be89e8f8a7cf34afc97ae5525c3dd3 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place diffCoeff smul D eq of ord eq one (proof) |
| Theorems/Thm_ModularCurve_sum_ord_jBar_sub_eq_dedekindPsi.lean | a189bb7669a611d11fce58319cb3390d545f2197 | S5 Abel–Jacobi recursive dependency: ModularCurve sum ord jBar sub eq dedekindPsi (theorem wrapper) |
| P2M/Sol/S_ModularCurve_sum_ord_jBar_sub_eq_dedekindPsi.lean | 79774f6db1c6fc5831f62be752842ac0a1587cd1 | S5 Abel–Jacobi recursive dependency: ModularCurve sum ord jBar sub eq dedekindPsi (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ordDiff_eq_ordDifferential.lean | 331cb85cae34b294c44d9e5ec31bfccd24c06dc2 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ordDiff eq ordDifferential (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ordDiff_eq_ordDifferential.lean | c94fcb5411c91e57f11c9f571998fef246dd7662 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ordDiff eq ordDifferential (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ordDiff_zero.lean | 9bb87d949ada5b9eb88f7d76170ffa06295afcd9 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ordDiff zero (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ordDiff_zero.lean | 0eb5ab21e64a0110ce3d664523a922775cc2cf98 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ordDiff zero (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ordDiff_smul.lean | 926479dc5a8047dd44c9f11dc84c2dce3faf69cf | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ordDiff smul (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ordDiff_smul.lean | b958a856493ac4661be810dfddf9d919814399b5 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place ordDiff smul (proof) |
| Theorems/Thm_AlgebraicCurve_Place_min_ord_le_ord_add.lean | 24514cdf5b219244bca7684eee17f245bbca609b | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place min ord le ord add (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_min_ord_le_ord_add.lean | d4bd63782f5c516e70bf7a6307ea0404f866cd1e | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place min ord le ord add (proof) |
| Theorems/Thm_ModularForm_levelOne_weight_twelve_qCoeff_eq_qCoeff_one_mul_discriminant.lean | 7985ac69696db7ed9555c11ac854e81132a09642 | S5 Abel–Jacobi recursive dependency: ModularForm levelOne weight twelve qCoeff eq qCoeff one mul discriminant (theorem wrapper) |
| P2M/Sol/S_ModularForm_levelOne_weight_twelve_qCoeff_eq_qCoeff_one_mul_discriminant.lean | b4d1575a10dcf737fe54fc0ca197efc64923017b | S5 Abel–Jacobi recursive dependency: ModularForm levelOne weight twelve qCoeff eq qCoeff one mul discriminant (proof) |
| Theorems/Thm_ModularForm_levelOne_weight_four_qCoeff_one.lean | 137d749723d147acbab623d7b6b3e08fc8a6959f | S5 Abel–Jacobi recursive dependency: ModularForm levelOne weight four qCoeff one (theorem wrapper) |
| P2M/Sol/S_ModularForm_levelOne_weight_four_qCoeff_one.lean | 7bf61e372833846c098d82139fb6a8bd82a1ee7d | S5 Abel–Jacobi recursive dependency: ModularForm levelOne weight four qCoeff one (proof) |
| Theorems/Thm_ModularForm_levelOne_weight_six_qCoeff_one.lean | 2df88ef10438d24893df1ecf9859a3103a748ad6 | S5 Abel–Jacobi recursive dependency: ModularForm levelOne weight six qCoeff one (theorem wrapper) |
| P2M/Sol/S_ModularForm_levelOne_weight_six_qCoeff_one.lean | 636019e37579983418c38bcff319b0e4ae5e2496 | S5 Abel–Jacobi recursive dependency: ModularForm levelOne weight six qCoeff one (proof) |
| Theorems/Thm_ModularCurve_tendsto_atImInfty_of_hasSum_qParam.lean | 2fdcf358cc1c5ac8a45c1130e5823329da8df3b3 | S5 Abel–Jacobi recursive dependency: ModularCurve tendsto atImInfty of hasSum qParam (theorem wrapper) |
| P2M/Sol/S_ModularCurve_tendsto_atImInfty_of_hasSum_qParam.lean | d38c8b555fd5b774d1b464f8e6eea602214e825b | S5 Abel–Jacobi recursive dependency: ModularCurve tendsto atImInfty of hasSum qParam (proof) |
| Theorems/Thm_ModularForm_exists_rankinCohen_one_qExpansion_eq.lean | 5017fa1ee419cc084af2f578edd56e59e034a02f | S5 Abel–Jacobi recursive dependency: ModularForm exists rankinCohen one qExpansion eq (theorem wrapper) |
| P2M/Sol/S_ModularForm_exists_rankinCohen_one_qExpansion_eq.lean | 126774150d79797cc850de734a77c5cd0fb85d9d | S5 Abel–Jacobi recursive dependency: ModularForm exists rankinCohen one qExpansion eq (proof) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_deg_eq_one_of_isAlgClosed.lean | 12eb8a5abf5174f51dce33c402f8ce6b3481e7a1 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve RationalFunctionField deg eq one of isAlgClosed (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_deg_eq_one_of_isAlgClosed.lean | 8e7710ae689b78b2f2905f306b5c4ab830613154 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve RationalFunctionField deg eq one of isAlgClosed (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_degree_eq_sum_support.lean | 1d7d9567b9179ff7975160aeaf82625b19537673 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Divisor degree eq sum support (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_degree_eq_sum_support.lean | 6f3bd25e1afe5419c22e2df17f389285c2122ce9 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Divisor degree eq sum support (proof) |
| Theorems/Thm_AlgebraicCurve_Place_evalAt_ne_zero.lean | f4dceb64834c675667af9327c4a9d4c248bcf5b0 | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place evalAt ne zero (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_evalAt_ne_zero.lean | 51cc41cd91cb5b8bc011a75b912be9109cedb2eb | S5 Abel–Jacobi recursive dependency: AlgebraicCurve Place evalAt ne zero (proof) |
| Theorems/Thm_ModularCurve_exists_chain_periodAlong_add_petersson_eq_zero_of_multiplier_eq_exp.lean | 3fbf58e45d85dd06c1f880fd8eaed5f1f0586e76 | S5 Abel–Jacobi recursive dependency: ModularCurve exists chain periodAlong add petersson eq zero of multiplier eq exp (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_chain_periodAlong_add_petersson_eq_zero_of_multiplier_eq_exp.lean | 43a8d5875fd74ec752d801a384450be331090d3c | S5 Abel–Jacobi recursive dependency: ModularCurve exists chain periodAlong add petersson eq zero of multiplier eq exp (proof) |
| Theorems/Thm_ModularCurve_sum_periodAlong_mem_periodLattice_of_boundary_eq_zero.lean | 5b34566b40c9571ce5dad9392d350191fbd890a2 | S5 Abel–Jacobi recursive dependency: ModularCurve sum periodAlong mem periodLattice of boundary eq zero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_sum_periodAlong_mem_periodLattice_of_boundary_eq_zero.lean | dab1461deab55585fee9392c1a6432355bb32b75 | S5 Abel–Jacobi recursive dependency: ModularCurve sum periodAlong mem periodLattice of boundary eq zero (proof) |
| Theorems/Thm_ModularCurve_exists_addMonoidHom_exp_eq_of_norm_eq_one_of_trace_sq_le_four.lean | 48967b9fdfdb5c048ffd55ca855057bb08be7a85 | S5 Abel–Jacobi recursive dependency: ModularCurve exists addMonoidHom exp eq of norm eq one of trace sq le four (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_addMonoidHom_exp_eq_of_norm_eq_one_of_trace_sq_le_four.lean | 17afa5ff969f0d99315bcca2481e53f4395943da | S5 Abel–Jacobi recursive dependency: ModularCurve exists addMonoidHom exp eq of norm eq one of trace sq le four (proof) |
| Definitions/Def_DedekindDomain_AdicValuation_InlineSpecific.lean | 0ac4c3d6a74a7c246765879c02582c95d091ed84 | S5 Abel–Jacobi recursive supporting definition: Def DedekindDomain AdicValuation InlineSpecific |
| Definitions/Def_AlgebraicCurve_TateResidueCurrency.lean | a4b3a20c5ea0ceeafc0ed5f89ccfa11ef73a18c0 | S5 Abel–Jacobi recursive supporting definition: Def AlgebraicCurve TateResidueCurrency |
| Definitions/Def_AlgebraicCurve_CanonicalLocalResidueInstance.lean | 665085023f615cfcd4a73faee618d5c816a0f838 | S5 Abel–Jacobi recursive supporting definition: Def AlgebraicCurve CanonicalLocalResidueInstance |
| Definitions/Def_ModularCurve_EMD.lean | 212c2da9b012bde9bd0cd2c05ad97c4242ede1d8 | S5 Abel–Jacobi recursive supporting definition: Def ModularCurve EMD |
| Definitions/Def_ModularCurve_JLinePlacesBar.lean | 99600d07e55dac44e1f841318223a4d5aa9024d6 | S5 Abel–Jacobi recursive supporting definition: Def ModularCurve JLinePlacesBar |
| Definitions/Def_AlgebraicCurve_RegularDifferentials.lean | 1f5af49d5c62203b175bb837c4f1a81293a25a0b | S5 Abel–Jacobi recursive supporting definition: Def AlgebraicCurve RegularDifferentials |
| Definitions/Def_ModularCurve_OmegaOf.lean | 554f2fe26b3d6d049245e3c44d9faf42c80a3d75 | S5 Abel–Jacobi recursive supporting definition: Def ModularCurve OmegaOf |
| Definitions/Def_ModularCurve_EigenformIdeal.lean | 0d68eeadc152ccfecf07111127a8ca1b0f617c06 | S5 Abel–Jacobi recursive supporting definition: Def ModularCurve EigenformIdeal |
| Definitions/Def_CuspForm_IntegralStructure.lean | 1046f8d98b56d6d0c7f28a110f37274ca47e885e | S5 Abel–Jacobi recursive supporting definition: Def CuspForm IntegralStructure |
| Definitions/Def_AutomorphicForm_EisensteinScattering.lean | d2dd9ce9e3e044bb378df4b33b3f997fb694d7f6 | S5 Abel–Jacobi recursive supporting definition: Def AutomorphicForm EisensteinScattering |

## 49. File-level pins for the S5 place-transcendence and separability dependencies

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_isAlgebraic_adjoin_of_transcendental.lean | c053b2178eb78dc871a1b22841a74a17dabb13b9 | Theorem wrapper: algebraicity transfer to a transcendental generator |
| P2M/Sol/S_AlgebraicCurve_isAlgebraic_adjoin_of_transcendental.lean | 703f81b8feb8f4fda3cdf95c802f5d738a33466e | Proof: algebraicity transfer to a transcendental generator |
| Theorems/Thm_AlgebraicCurve_Place_transcendental_of_ord_ne_zero.lean | 2637e1511c844d35414c7ed88f6122ad02bf038a | Theorem wrapper: nonzero place order implies transcendence |
| P2M/Sol/S_AlgebraicCurve_Place_transcendental_of_ord_ne_zero.lean | d3711f0f2d86a3f868682cc23b5d27e6fed719c0 | Proof: nonzero place order implies transcendence |
| Theorems/Thm_AlgebraicCurve_Place_isSeparable_adjoin_of_ord_eq_one.lean | e693e4799ff464d53f5e6776bdfd87ce9e7d46aa | Theorem wrapper: order-one place gives a separable simple extension |
| P2M/Sol/S_AlgebraicCurve_Place_isSeparable_adjoin_of_ord_eq_one.lean | d228d1b6028f9764a74fc34c53da6c5997c0f189 | Proof: order-one place gives a separable simple extension |

## 50. File-level pins for the S5 place-evaluation and divisor-evaluation calculus

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The maximal-ideal/adic-valuation criterion used by the congruence proof was pinned in an earlier section and is intentionally not duplicated here.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_Place_evalAt_congr.lean | d5a76fab24d680c7594071fcbab313157da0e48a | residue evaluation respects valuation congruence (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_evalAt_congr.lean | 376dc709de914ea2b5418fae0d778a9441e4758c | residue evaluation respects valuation congruence (proof) |
| Theorems/Thm_AlgebraicCurve_Place_evalAt_algebraMap.lean | 48bfe43cb611ba263bd3867f8dc497e66918ddb3 | evaluation recovers base-field elements (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_evalAt_algebraMap.lean | 5850e9bc688b660489d5b32d648b752efc003fd7 | evaluation recovers base-field elements (proof) |
| Theorems/Thm_AlgebraicCurve_Place_evalAt_mul.lean | 67c78656263b2cb298e73cdf716088cff1180ec0 | multiplicativity at rational places (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_evalAt_mul.lean | 3e5244b721f0ceaee6e40ada0cf4e2e8f3839894 | multiplicativity at rational places (proof) |
| Theorems/Thm_AlgebraicCurve_Place_evalAt_inv.lean | bd3d1c052d98db6fe36069a87953abf0d804d403 | inversion at order-zero elements (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_evalAt_inv.lean | e46643de3afa5741e4206aa03090cc1fdefdf661 | inversion at order-zero elements (proof) |
| Theorems/Thm_AlgebraicCurve_Place_evalAt_zpow.lean | 1f1010a9fa0ee1f7b786ac1c2185103ef100d7fe | integer powers at order-zero elements (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_evalAt_zpow.lean | 6b674bd12d722160c1e728c854d3745293cf389c | integer powers at order-zero elements (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_evalFun_add.lean | 8cfff20a8eebb19f316f5cfd5e7c2d36d9671249 | additivity over divisor addition (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_evalFun_add.lean | 00ac693cfc8093be01584ba2a7778a8dbc0b8c98 | additivity over divisor addition (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_evalFun_mul.lean | acc7d8592a4d56159344dbf901296839d288996e | multiplicativity in the function argument (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_evalFun_mul.lean | 70aff7ffa9257a49918d0e8e9854923d0e525254 | multiplicativity in the function argument (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_evalFun_ne_zero.lean | bc4e270d459c4d70d39097d6a1e79190c3ebe935 | nonvanishing of divisor evaluation (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_evalFun_ne_zero.lean | a99f03882e3be5a39e7b0c909e115ed117825b5c | nonvanishing of divisor evaluation (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_evalFun_zsmul.lean | fa766fd2e3918af4df72cbc45a49ba77945486e2 | integer scalar multiplication (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_evalFun_zsmul.lean | daa3f3ee72570c9ccb82ce01544293a5bb4716dd | integer scalar multiplication (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_evalFun_zpow_left.lean | 74ad5cbdd750b5beb925e75a8e4a7d6b2dd1b322 | integer powers in the function argument (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_evalFun_zpow_left.lean | 628a6eaff74706c52a54b0120148762e1441da93 | integer powers in the function argument (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_evalFun_single_sub_single.lean | d797daa3657f8c32694ad7e68d10b1d617c28e46 | evaluation of a difference of two single-place divisors (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_evalFun_single_sub_single.lean | ea2bf87bcffeb8500049e8ac497193c45d2fa6a6 | evaluation of a difference of two single-place divisors (proof) |

## 51. File-level pins for the S5 differential-order valuation identity

Both entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_Place_ordDiff_eq_ord_diffCoeff.lean | cd317459364ca6386f1eb47b28f5392f15d6cd70 | Theorem wrapper: differential order equals the order of its local coefficient |
| P2M/Sol/S_AlgebraicCurve_Place_ordDiff_eq_ord_diffCoeff.lean | d8fdbc6cfb9a07564d06dba7c6702d04e7f5e32a | Proof: differential order equals the order of its local coefficient |
| Theorems/Thm_AlgebraicCurve_tateCommFinite.lean | ad8a1e07d8e545d94f2b6ee1e0f4b641c2f8841c | finite-dimensional Tate commutator range (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_tateCommFinite.lean | 80ab88ad3a55fc859e63ee1501f844061b9239aa | finite-dimensional Tate commutator range (proof) |
| Theorems/Thm_AlgebraicCurve_tateTraceCompat_of_isSeparable.lean | 1f64429da9cb4a86615a92c7928a3312a513fa77 | Tate trace compatibility under integral separable extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_tateTraceCompat_of_isSeparable.lean | 7015bbcb92a62f15e4d8d684912378a9c84a8337 | Tate trace compatibility under integral separable extension (proof) |
| Theorems/Thm_AlgebraicCurve_tateAgreement.lean | 028a8c30707a2afcf5ba1b7e5c408fc70e2f1d30 | local Tate agreement theorem (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_tateAgreement.lean | 0cdb5dfb808b40299e6cb67b591f0f10c6a58887 | local Tate agreement theorem (proof) |
| Theorems/Thm_AlgebraicCurve_tateChainRule.lean | 075927e3d483e3162fe9d3f773116c2908fa3368 | Tate residue differential chain rule (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_tateChainRule.lean | 0a05526b4344b5551f633ef894fb8f8f39e8765a | Tate residue differential chain rule (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ramificationIndex_eq_of_restrict_eq.lean | 3aebfc03140a1cf10b8148a06e4f968230466861 | ramification-index invariance under equal place restriction (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ramificationIndex_eq_of_restrict_eq.lean | fef4003874dd5ba19956934f176c51d0e0f05257 | ramification-index invariance under equal place restriction (proof) |
| Theorems/Thm_AlgebraicCurve_SemilinearAut_ord_algebraMap_smul.lean | e91c0b1f7fa80531cb90623b4641d34dcadd4153 | valuation transport under intertwined semilinear action (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_SemilinearAut_ord_algebraMap_smul.lean | 897594e804e314ceb32c3d905baa2784c6f0fae4 | valuation transport under intertwined semilinear action (proof) |
| Theorems/Thm_AlgebraicCurve_SemilinearAut_ramificationIndex_smul.lean | 535b8e9b10721c0053d5bf319b22b46083e0250a | ramification-index invariance under semilinear place action (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_SemilinearAut_ramificationIndex_smul.lean | c45f1ad2987d81977981d8686dc57d17d67edd39 | ramification-index invariance under semilinear place action (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_dvd_of_hahnSeries_embedding_of_isGalois.lean | c69faea8946e29d0478421962f7ee23e5c437e7c | Galois Hahn-series ramification divisibility (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_dvd_of_hahnSeries_embedding_of_isGalois.lean | cc8f0db191e1508afacc98e2346e5b99e01d853a | Galois Hahn-series ramification divisibility (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_exists_mapDomain_eq_heckeDivBar_abelJacobi_sub_mem_periodLattice.lean | d0ce3a3679bc6f7d55973a4f7529ae96feeb8d2a | S5 Hecke divisor-map dependency: Hecke correspondence action on Abel–Jacobi period classes (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_exists_mapDomain_eq_heckeDivBar_abelJacobi_sub_mem_periodLattice.lean | 85777987e1dd70e1662947218f2290885e0b1fa1 | S5 Hecke divisor-map dependency: Hecke correspondence action on Abel–Jacobi period classes (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_heckeDivBar_single_pt.lean | 75d310c069f6a78631c4260d43820453708e2c51 | S5 Hecke divisor-map dependency: Hecke divisor action on a single complex place (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_heckeDivBar_single_pt.lean | b044faf7d1c2cb6fc052745b294a8bb9921479e2 | S5 Hecke divisor-map dependency: Hecke divisor action on a single complex place (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_restrictAlong_pt_heckeAlphaBar.lean | 1ca424284633be64c28c64a639c047e83bd948d5 | S5 Hecke divisor-map dependency: alpha degeneracy restriction of complex places (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_restrictAlong_pt_heckeAlphaBar.lean | b4a0da0b5100a49ae09054f95148f38df2a53ad3 | S5 Hecke divisor-map dependency: alpha degeneracy restriction of complex places (proof) |
| Theorems/Thm_ModularCurve_ComplexPlaceDictionary_restrictAlong_pt_heckeBetaBar.lean | a0c77b7eca8b2bae5742f69d3b4f4dc0780ff903 | S5 Hecke divisor-map dependency: beta degeneracy restriction and ramification identity (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ComplexPlaceDictionary_restrictAlong_pt_heckeBetaBar.lean | 31b65034b3ea594130d054fbfab99d7afd48d6c9 | S5 Hecke divisor-map dependency: beta degeneracy restriction and ramification identity (proof) |
| Theorems/Thm_ModularCurve_heckeAlphaBarIntegral_of_prime.lean | c3528929e4e289680c0866372ce0af896dc5ee7b | S5 prime-level Hecke input: alpha degeneracy integrality (theorem wrapper) |
| P2M/Sol/S_ModularCurve_heckeAlphaBarIntegral_of_prime.lean | 793237adac75a425bda25317892618c5b0834f70 | S5 prime-level Hecke input: alpha degeneracy integrality (proof) |
| Theorems/Thm_ModularCurve_heckeBetaBarIntegral_of_prime.lean | 35371eb043a6c0003fb15dfb55e0167e85f53e21 | S5 prime-level Hecke input: beta degeneracy integrality (theorem wrapper) |
| P2M/Sol/S_ModularCurve_heckeBetaBarIntegral_of_prime.lean | b92dd5b36e76b4ea7c09e3f93649ef843bee7dc6 | S5 prime-level Hecke input: beta degeneracy integrality (proof) |
| Theorems/Thm_ModularCurve_finiteAlong_heckeAlphaBar_of_prime.lean | 1703888914151ef125e5b5da7842c66ba5d7ef4c | S5 prime-level Hecke input: alpha degeneracy finite extension (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finiteAlong_heckeAlphaBar_of_prime.lean | 66c3caab6b21a1b21d4ac48702b734104088469f | S5 prime-level Hecke input: alpha degeneracy finite extension (proof) |
| Theorems/Thm_ModularCurve_finiteAlong_heckeBetaBar_of_prime.lean | aae9a4b4fbee01d09b6d9277ff0ff46f347b9893 | S5 prime-level Hecke input: beta degeneracy finite extension (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finiteAlong_heckeBetaBar_of_prime.lean | 02a93f011502a9e7c9dcaccbbec481087b73345d | S5 prime-level Hecke input: beta degeneracy finite extension (proof) |
| Theorems/Thm_AlgebraicCurve_fundamentalIdentityAlong.lean | 39a531a418d12611aef26316434857a385385c50 | S5 prime-level Hecke input: fundamental ramification–inertia identity along an extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_fundamentalIdentityAlong.lean | 1b5bf79601d9684d83af71531e04bf16f33d9f80 | S5 prime-level Hecke input: fundamental ramification–inertia identity along an extension (proof) |
| Theorems/Thm_AlgebraicCurve_normFormulaAlong.lean | 5a40329645e673b71e8b076219cb8c4e56bb381a | S5 prime-level Hecke input: divisor norm formula along an extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_normFormulaAlong.lean | a0db2a7c9c0af94793083f99c87dad6b4a8a6297 | S5 prime-level Hecke input: divisor norm formula along an extension (proof) |
| Theorems/Thm_AlgebraicCurve_separableAlong_of_charZero.lean | f008435579263a853ea53e28ea9f0612692238e2 | S5 prime-level Hecke input: separability in characteristic zero (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_separableAlong_of_charZero.lean | fbcc420afbaf8a5c522e629aaa9226a926100571 | S5 prime-level Hecke input: separability in characteristic zero (proof) |
| Theorems/Thm_ModularCurve_heckeInputsAlong_of_prime.lean | 52cbaa6bda004f4ac6d6e720a573d341c412c6e5 | S5 prime-level Hecke input: assemble integral, finite, norm and separability data (theorem wrapper) |
| P2M/Sol/S_ModularCurve_heckeInputsAlong_of_prime.lean | 9c2deb496e1e13365af909163147eca27451f278 | S5 prime-level Hecke input: assemble integral, finite, norm and separability data (proof) |
| Theorems/Thm_ModularCurve_heckeAlphaBarIntegral_of_modularPolynomialData.lean | bd5fe0d84e9554643f7a4fc562bcd887f7aa6dd2 | alpha degeneracy integrality from modular-polynomial data (theorem wrapper) |
| P2M/Sol/S_ModularCurve_heckeAlphaBarIntegral_of_modularPolynomialData.lean | 84cdf12fcb6a6178319195ce221bab05494ac7e1 | alpha degeneracy integrality from modular-polynomial data (proof) |
| Theorems/Thm_ModularCurve_heckeBetaBarIntegral_of_modularPolynomialData.lean | 61bf8a4b314447fd0755e50d9dfaf60eb5a64edd | beta degeneracy integrality from symmetric modular-polynomial data (theorem wrapper) |
| P2M/Sol/S_ModularCurve_heckeBetaBarIntegral_of_modularPolynomialData.lean | fcc1df58641d10886b1f83f981070b43f80a662f | beta degeneracy integrality from symmetric modular-polynomial data (proof) |
| Theorems/Thm_ModularCurve_finiteAlong_heckeAlphaBar_of_modularPolynomialData.lean | 4baec53012e41feeb65b73f543da9bb55d0a14ad | alpha degeneracy finite extension from modular-polynomial data (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finiteAlong_heckeAlphaBar_of_modularPolynomialData.lean | caec5b54a50d603e2b0d2f4037eee3b210bdf4b8 | alpha degeneracy finite extension from modular-polynomial data (proof) |
| Theorems/Thm_ModularCurve_finiteAlong_heckeBetaBar_of_modularPolynomialData.lean | 7e6534afba870b68be194e4d9ebf1b0e6603654b | beta degeneracy finite extension from modular-polynomial data (theorem wrapper) |
| P2M/Sol/S_ModularCurve_finiteAlong_heckeBetaBar_of_modularPolynomialData.lean | 37ad553865b904c2a0ce55049df46a3ce2ff4f1e | beta degeneracy finite extension from modular-polynomial data (proof) |
| Theorems/Thm_ModularCurve_ModularPolynomialData_eval_jqNModC_of_mul_eq_zero.lean | 0ae8e068be728a677b69e77333bd4327845f5e76 | modular-polynomial evaluation vanishing at the level-dilated j-parameter (theorem wrapper) |
| P2M/Sol/S_ModularCurve_ModularPolynomialData_eval_jqNModC_of_mul_eq_zero.lean | 0cc0a4fd42bef767ab0bd6595e2dbc0cd62533da | modular-polynomial evaluation vanishing at the level-dilated j-parameter (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_ord_pos.lean | 64c99f76799cb8713431b1d2d2d73c8623387a6b | existence of an element of positive place order (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_ord_pos.lean | 5d7460d6ff3d4713d09bb19798b14a87559ddfb2 | existence of an element of positive place order (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_eq_zero_iff_adicValuation_eq_one.lean | ecf3aa46642ec57b84d40bf64a6ccda32a301561 | order-zero iff adic valuation equals one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_eq_zero_iff_adicValuation_eq_one.lean | 56bff7124ff414893d7c54321524688e552a4058 | order-zero iff adic valuation equals one (proof) |
| Definitions/Def_ModularCurve_CharLFrobeniusGeomLevel.lean | a10c497b18017bc900abc37c3d921c98e0f75c83 | characteristic-p Frobenius action on the geometric modular-function field |
| Definitions/Def_AlgebraicCurve_FrobeniusEndo.lean | d081d4e04a6ae5bc3a5e7eaf94fb56b4948e110e | Frobenius endomorphism structure and its integral norm witness |
| Definitions/Def_AlgebraicCurve_FrobeniusEndoPic0.lean | 370f079cc740234d4dcf57066d6f22b17bb838a5 | Frobenius pullback/pushforward on places, divisors and Pic0 |
| Definitions/Def_ModularCurve_FibrePoly.lean | 651b89a89ea45625ad2754c6f19c263f5a674a04 | modular-polynomial fibre reduction and characteristic-p factorization |
| Definitions/Def_ModularCurve_KroneckerTransport.lean | f76d70ebd254780cd6202802fdffd2755ca0ad93 | q-expansion and modular-polynomial Kronecker transport |
| Theorems/Thm_ModularCurve_frobenius_identity_geom_unconditional.lean | c9f32adb6bb53811c73573159c8e180e316a9132 | geometric Frobenius identity for the modular j-parameter (theorem wrapper) |
| P2M/Sol/S_ModularCurve_frobenius_identity_geom_unconditional.lean | 086aa0576a76ab6a97da58f8aa00cc765c9a8f01 | geometric Frobenius identity for the modular j-parameter (proof) |
| Theorems/Thm_ModularCurve_map_intCast_pow_char_eq_qExpand.lean | dfd7d0e72c6f96c5ffd955f058b9ee8bf8eed71c | characteristic-p power identity for coefficient-mapped Laurent series (theorem wrapper) |
| P2M/Sol/S_ModularCurve_map_intCast_pow_char_eq_qExpand.lean | 07ea84cb4aab036210e303990b918c543e4a7025 | characteristic-p power identity for coefficient-mapped Laurent series (proof) |
| Theorems/Thm_AlgebraicCurve_genusFF_sub_one_eq_of_isSplittingField_of_forall_dvd_ord.lean | ea45794f6b5aeb9c36b4f0a0cabe19d146d87c94 | Kummer splitting-field genus scaling under place-order divisibility (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_genusFF_sub_one_eq_of_isSplittingField_of_forall_dvd_ord.lean | 572fd126be97fc34582a286a3ae94c1568d44f5e | Kummer splitting-field genus scaling under place-order divisibility (proof) |
| Theorems/Thm_AlgebraicCurve_isCurveOver_of_transcendental_of_isSeparable.lean | f809e04f08a2d7644ad96b35645a86f2e607f608 | curve-over criterion from a transcendental generator and separable finite extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_isCurveOver_of_transcendental_of_isSeparable.lean | 96955401d68ff743f5630000649bd26aa2bec174 | curve-over criterion from a transcendental generator and separable finite extension (proof) |
| Theorems/Thm_AlgebraicCurve_constantsAreBase_of_isAlgClosed.lean | b1cd21181abd188f91d79572a7f63bd89b5e0fa5 | constant-field equality over an algebraically closed base (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_constantsAreBase_of_isAlgClosed.lean | 1776ad9e096ebc07dc680d2c3c90cefa1dac84f1 | constant-field equality over an algebraically closed base (proof) |
| Theorems/Thm_AlgebraicCurve_stichtenothGenusExists_of_isCurveOver.lean | f2a590e5120cd24f10a27ab5462acbf461528c5b | Stichtenoth genus existence for a function field curve (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_stichtenothGenusExists_of_isCurveOver.lean | d7ecd755dd0618654bc10d898ca3618402a57254 | Stichtenoth genus existence for a function field curve (proof) |
| Theorems/Thm_AlgebraicCurve_weilDualityAdelic_of_functionFieldRiemannRoch_of_stichtenothGenusExists.lean | 26dbedb7f3f4add7f96685d29aca1f286499bc57 | adelic Weil duality from function-field Riemann–Roch and genus existence (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_weilDualityAdelic_of_functionFieldRiemannRoch_of_stichtenothGenusExists.lean | c2e55c29816ba37e207bd6ab560d8a38d25eff9e | adelic Weil duality from function-field Riemann–Roch and genus existence (proof) |
| Theorems/Thm_AlgebraicCurve_genus_eq_genusFF.lean | 55ec54f922cbfd9394492f3051d3084242a4985d | equality of geometric genus and function-field genus (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_genus_eq_genusFF.lean | 8934e762d271ad22040ee4577de7e86a6530fea1 | equality of geometric genus and function-field genus (proof) |
| Theorems/Thm_AlgebraicCurve_degree_canonicalDivisor_eq_of_riemannRoch.lean | b832a70de8b86a1521000d41754c61f7034a0d3b | degree of canonical divisor from Riemann–Roch (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_degree_canonicalDivisor_eq_of_riemannRoch.lean | 0620fe9ae19dcc52270a3b4c763d4e6628ecddf2 | degree of canonical divisor from Riemann–Roch (proof) |
| Theorems/Thm_AlgebraicCurve_localUnitDerivativeRegular_of_isCurveOver.lean | afaff4d63f82e4a2e28dfd2c0ec8bae6a027c8a7 | regularity of local differential coefficient at a unit (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_localUnitDerivativeRegular_of_isCurveOver.lean | ef68604aa3087c2641bbd4a6ca4678575bd05629 | regularity of local differential coefficient at a unit (proof) |
| Theorems/Thm_AlgebraicCurve_map_ne_zero_of_tame.lean | 1699bc1ecb1e978c574ee677cec8700e16615edb | nonvanishing of Kähler differential pullback under tame ramification (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_map_ne_zero_of_tame.lean | 0d441c6acf31fbaceade729c0bf00afa62d9d8d6 | nonvanishing of Kähler differential pullback under tame ramification (proof) |
| Theorems/Thm_AlgebraicCurve_two_mul_genus_sub_two_eq_of_degree_canonical.lean | 5e1459838cc358bb98cfb9f54d9b5f12a4d94d73 | Riemann–Hurwitz identity from canonical divisor degrees (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_two_mul_genus_sub_two_eq_of_degree_canonical.lean | 6147155736b79a468e952ed0809879c86e1701d1 | Riemann–Hurwitz identity from canonical divisor degrees (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ramificationIndex_eq_one_of_forall_dvd_ord.lean | 55697d490efbad10b7f64a3a59683cce5bdb8e02 | ramification index one from divisibility of all place orders (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ramificationIndex_eq_one_of_forall_dvd_ord.lean | 5c3c68d5f939da0e0d574ac706066ef0e8026f06 | ramification index one from divisibility of all place orders (proof) |
| Theorems/Thm_AlgebraicCurve_Place_sum_ramificationIndex_mul_inertiaDeg.lean | 66a7670dfc2f1c00163cce61cff6f28d092c1659 | fundamental sum of ramification index times inertia degree (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_sum_ramificationIndex_mul_inertiaDeg.lean | 6dba7f51567779237f98f5ec17efa33ae3c36a95 | fundamental sum of ramification index times inertia degree (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_pushforwardNormFormula.lean | c3b67b956d8da7a7e766da012337a24806ed3353 | divisor pushforward norm formula (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_pushforwardNormFormula.lean | a0548ffe835f38a42d225ad3153d094e22958287 | divisor pushforward norm formula (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_norm_eq_sum_fiberOver.lean | 40600960b7226816fa5390734dbf74c28403bb52 | place order of a field norm as the inertia-weighted fibre sum (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_norm_eq_sum_fiberOver.lean | 48654acb5e7b2f49f8406721a3c7c392a8a9f3b8 | place order of a field norm as the inertia-weighted fibre sum (proof) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_stichtenothGenusExists.lean | c9dc6afcc7c9ad56bcbdfe98a62eed3bede798d8 | Stichtenoth genus existence for a rational-function-field extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_stichtenothGenusExists.lean | 161b284f962d2d66dbd9c37ef4402243b3518d10 | Stichtenoth genus existence for a rational-function-field extension (proof) |
| Theorems/Thm_AlgebraicCurve_indexOfSpecialty_eq_of_genusReached.lean | d5b0e167fa9ff34b521cb0e1b95a19070d785c1b | adelic index-of-specialty formula once genus is reached (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_indexOfSpecialty_eq_of_genusReached.lean | 5d639f78d055e2ec0d9e394c79ac6afe67597396 | adelic index-of-specialty formula once genus is reached (proof) |
| Theorems/Thm_AlgebraicCurve_ell_eq_zero_of_degree_neg.lean | 9a4cb9ccb8ac585f475bb12a51ea30cc3e5fa3c8 | vanishing of Riemann–Roch section dimension for negative-degree divisors (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_ell_eq_zero_of_degree_neg.lean | 9aa91435dfb830de1b39fd4936641dab80ec6e8a | vanishing of Riemann–Roch section dimension for negative-degree divisors (proof) |
| Theorems/Thm_AlgebraicCurve_indexOfSpecialty_eq_finrank_H1.lean | d425c9c0a8c14833e9a7d0128e181a9fa031a7aa | adelic index of specialty equals the H1 dimension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_indexOfSpecialty_eq_finrank_H1.lean | c96010d4538b8b725622e32d4f707cc6e7d8a851 | adelic index of specialty equals the H1 dimension (proof) |
| Theorems/Thm_AlgebraicCurve_ell_canonicalDivisor_eq_genus_of_riemannRoch.lean | f3ee5384369888f3dc329f94499bdbf0fadc5a13 | canonical-divisor Riemann–Roch dimension equals genus (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_ell_canonicalDivisor_eq_genus_of_riemannRoch.lean | 33b6ceee290807bbdd9891ce677db39b40fd2b7b | canonical-divisor Riemann–Roch dimension equals genus (proof) |
| Theorems/Thm_AlgebraicCurve_exists_mem_D_eq_smul_D_of_isCurveOver.lean | 0656a907ac18182257a6f12d6debd5e6c39aad17 | local differential is a valuation-ring multiple of a uniformizer differential (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_mem_D_eq_smul_D_of_isCurveOver.lean | 116cf36f984b2615dc315050026c380fd054cf07 | local differential is a valuation-ring multiple of a uniformizer differential (proof) |
| Theorems/Thm_AlgebraicCurve_genusFF_sub_one_eq_of_isSplittingField_of_forall_dvd_ord_of_natCast_ne_zero.lean | 6b4241a714f19f137ca6b70dbc82060e31671bf5 | Kummer splitting-field genus scaling when the prime characteristic cast is nonzero (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_genusFF_sub_one_eq_of_isSplittingField_of_forall_dvd_ord_of_natCast_ne_zero.lean | 3f52ce8b44253c46e49b26960679237311caf61b | Kummer splitting-field genus scaling when the prime characteristic cast is nonzero (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ramificationIndex_eq_one_of_forall_dvd_ord_of_isSeparable.lean | dc5a95ea47757ccb39da376c7551a0be88413185 | ramification index one from place-order divisibility in a separable extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ramificationIndex_eq_one_of_forall_dvd_ord_of_isSeparable.lean | 7cb8f4772e09c4e78a1fbee0b8b826869cd9b71c | ramification index one from place-order divisibility in a separable extension (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_norm_eq_sum_fiberOver_of_isSeparable.lean | ab1cf0facf5d29dc5091ca0567c0d7b9041019ec | place order of a field norm as the inertia-weighted fibre sum in a separable extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_norm_eq_sum_fiberOver_of_isSeparable.lean | 8a18df5c731eba387778cb95f20a8444d21436b1 | place order of a field norm as the inertia-weighted fibre sum in a separable extension (proof) |
| Theorems/Thm_AlgebraicCurve_relNorm_eq_pow_of_isMaximal_of_isSeparable.lean | 558d18a9439d24d0337e300b58b798e90152c152 | relative ideal norm of a maximal prime as a ramification-free inertia-degree power (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_relNorm_eq_pow_of_isMaximal_of_isSeparable.lean | 769f8ab6bd6bab1f200b5353eccf51520c87c512 | relative ideal norm of a maximal prime as a ramification-free inertia-degree power (proof) |
| Theorems/Thm_AlgebraicCurve_two_mul_genusFF_sub_one_ge_of_isSplittingField_X_pow_sub_C.lean | df9594ca5a629e3711d9e6930bc157ada1afe769 | Kummer splitting-field genus lower bound with gcd-weighted ramification contribution (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_two_mul_genusFF_sub_one_ge_of_isSplittingField_X_pow_sub_C.lean | 5cd4d77bbfd885341afa4b8e13f2358977e31ac4 | Kummer splitting-field genus lower bound with gcd-weighted ramification contribution (proof) |
| Theorems/Thm_AlgebraicCurve_Place_sum_ramificationIndex_eq_finrank.lean | 3f26cffad82cb86ffb9b20daf61b5b67fa2f004d | sum of ramification indices over a rational place fibre equals extension degree (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_sum_ramificationIndex_eq_finrank.lean | 510462b89e98e015d8f02d3005b300f895168758 | sum of ramification indices over a rational place fibre equals extension degree (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ramificationIndex_eq_ramificationIdx_fiberCenter.lean | 77e138dda0fc26fd5ca9cd583723ca6498ff6220 | ramification index equals the local ramification index of the fibre-center ideal (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ramificationIndex_eq_ramificationIdx_fiberCenter.lean | 82ddc8ffbd4531f5faa758ce2c79a738941b17eb | ramification index equals the local ramification index of the fibre-center ideal (proof) |
| Theorems/Thm_AlgebraicCurve_exists_finset_forall_not_mem_ramificationIndex_eq_one.lean | 5fa8dc4d577a90d92689ae6d3ef8216c785ef780 | finite exceptional set outside which ramification index is one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_finset_forall_not_mem_ramificationIndex_eq_one.lean | 4fc99bf741e49d5b22368bffe61295467bd0960e | finite exceptional set outside which ramification index is one (proof) |
| Theorems/Thm_AlgebraicCurve_Place_inertiaDeg_eq_one_of_isRational.lean | 123673df04dda26243330e5fd3e1226d6c6747ed | inertia degree equals one for rational places in an integral extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_inertiaDeg_eq_one_of_isRational.lean | 524a16b96d9524385340e118b80b7e076d343557 | inertia degree equals one for rational places in an integral extension (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_natCast_dvd_ord_sub_single_sub_single.lean | 2a5315faa67c31041d613efa650470c7fe9a55d9 | divisor difference of two places is divisible by any positive integer in the place-order group (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_natCast_dvd_ord_sub_single_sub_single.lean | e38cb05c1d43529953ad11764ef147b4fb711e3d | divisor difference of two places is divisible by any positive integer in the place-order group (proof) |
| Theorems/Thm_AlgebraicCurve_Pic0_exists_nsmul_eq.lean | 2e4ff5f6e7f192215e2541b1aca3a8c43a61ff28 | multiplication-by-n surjectivity on Pic0 over an algebraically closed characteristic-zero base (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Pic0_exists_nsmul_eq.lean | 1e25f735edcd54d05e08dd4b224e7a6c62c50e8c | multiplication-by-n surjectivity on Pic0 over an algebraically closed characteristic-zero base (proof) |
| Theorems/Thm_ModularCurve_jZero_zsmul_surjective.lean | 2f38251a38c641b3e425aa050c11b61574c44d46 | integer multiplication is surjective on the modular Jacobian JZero (theorem wrapper) |
| P2M/Sol/S_ModularCurve_jZero_zsmul_surjective.lean | 01d08ede4d749d066c335455ea508cd975552b13 | integer multiplication is surjective on the modular Jacobian JZero (proof) |
| Theorems/Thm_AlgebraicCurve_exists_constantFieldDescent_finset.lean | e0cc7ac9d254a3c930b119befb21601264a6ee6f | finite constant-field descent and generator package (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_constantFieldDescent_finset.lean | 64e2e9f28e8abad8d5abb105fb82adb53e2071f2 | finite constant-field descent and generator package (proof) |
| Theorems/Thm_AlgebraicCurve_exists_constantFieldExtension.lean | 77a8cfea4705369b2f0f3f63f9c9effcb32d5625 | finite constant-field extension with compatible function-field generator (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_constantFieldExtension.lean | dc27023ba82243c5247e49bbcd34dbe97e9e913e | finite constant-field extension with compatible function-field generator (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_toValuationSubring_eq_comap_ringHom.lean | 731b77933a322bf6e656a7c15e057f9faaf6cd25 | place realization from a valuation-subring pullback along a ring hom (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_toValuationSubring_eq_comap_ringHom.lean | 50d3b4b4440a6084c6be5fc53bb128e1eb4d5ca5 | place realization from a valuation-subring pullback along a ring hom (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_comap_algebraMap_eq_of_constantFieldExtension.lean | 60f01f62cc0a04f35aa8b697fd4f5d6316625af5 | place extension and restriction through a constant-field extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_comap_algebraMap_eq_of_constantFieldExtension.lean | a01ba2508752e8d6bc79063e29e127ed2697e1dc | place extension and restriction through a constant-field extension (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_natCast_dvd_ord_sub_single_sub_single_complex.lean | 9bb066d2b0d22575354aca9b857286bedf6a5610 | place-divisor n-divisibility over the complex constants via Abel–Jacobi periods (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_natCast_dvd_ord_sub_single_sub_single_complex.lean | 9a9e7925c6ff3004db18a1583f1aca6d06ad47ce | place-divisor n-divisibility over the complex constants via Abel–Jacobi periods (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_exists_natCast_dvd_ord_sub_of_constantFieldExtension.lean | ec016c87ab1107bdbc6ced99ee2094a855e38122 | descend divisor n-divisibility from a constant-field extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_exists_natCast_dvd_ord_sub_of_constantFieldExtension.lean | c93d02c81eb7bdf6e5b1953a98783b303dd32900 | descend divisor n-divisibility from a constant-field extension (proof) |
| Theorems/Thm_AlgebraicCurve_linearIndependent_of_constantFieldExtension.lean | 11e11023ee306ecef2215ac236e228bda1b1fef3 | linear independence over a finite constant-field extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_linearIndependent_of_constantFieldExtension.lean | bf9669ca4ae950c7af1d53356bdbb50bc40927c1 | linear independence over a finite constant-field extension (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_chartedSpace_meromorphicOrderAt_evalAt_eq_ord_complex.lean | 4a1040f938ca084eace1c92f3e5b406c1171efcf | complex charted-space meromorphic order agrees with place order (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_chartedSpace_meromorphicOrderAt_evalAt_eq_ord_complex.lean | 5f82023356866b6d6ec577e571668f96873fb06d | complex charted-space meromorphic order agrees with place order (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_isPrincipal_of_abelJacobiDiv_mem_pathPeriodLattice.lean | 48da4e9f459f36bce9cf7cc25a37c1e714c9fdba | principal divisor criterion from Abel–Jacobi membership in the path-period lattice (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_isPrincipal_of_abelJacobiDiv_mem_pathPeriodLattice.lean | d39573e8889268b1aa992d3e6ea12e35eb7160b9 | principal divisor criterion from Abel–Jacobi membership in the path-period lattice (proof) |
| Theorems/Thm_AlgebraicCurve_exists_degree_eq_zero_and_abelJacobiDiv_sub_mem_pathPeriodLattice.lean | c80b1e6896d846fe6faad8ea4e81bf547cf608be | degree-zero divisor representative with Abel–Jacobi class in the path-period lattice (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_degree_eq_zero_and_abelJacobiDiv_sub_mem_pathPeriodLattice.lean | 256fcb04dc2e19e81992da65c5d56bffdae5b105 | degree-zero divisor representative with Abel–Jacobi class in the path-period lattice (proof) |
| Theorems/Thm_AlgebraicCurve_genusFF_eq_of_constantFieldExtension_of_isAlgClosed.lean | e1584548c0008da7a8fa1d63cb7db53988630138 | function-field genus invariance under constant-field extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_genusFF_eq_of_constantFieldExtension_of_isAlgClosed.lean | 850f1e08377a3a328d1a31b7173d37376b51f300 | function-field genus invariance under constant-field extension (proof) |
| Theorems/Thm_AlgebraicCurve_exists_placeMap_mapDomain_eq_ord_of_good_constantReduction.lean | 7b97802d5a6f51abd463d94601f9c0ebde1aaaea | place-map divisor identity from a good constant reduction (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_placeMap_mapDomain_eq_ord_of_good_constantReduction.lean | f52d0b1ca864f370a8f8443cf01ae43ff702a2c9 | place-map divisor identity from a good constant reduction (proof) |
| Theorems/Thm_AlgebraicCurve_exists_constantReduction_of_constantFieldExtension.lean | 3b700c4fe5b260e60e85679fa878bfc78c11d6e0 | existence of a constant reduction for a constant-field extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_constantReduction_of_constantFieldExtension.lean | a378efe5cf8350953aabb9374d77d075c1fe3457 | existence of a constant reduction for a constant-field extension (proof) |
| Theorems/Thm_AlgebraicCurve_exists_genus_riemannIndex_of_isCurveOver.lean | 4647a550021cf4e6528b254c20dbcccdcea7a07f | existence of the genus/Riemann index package for a function-field curve (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_genus_riemannIndex_of_isCurveOver.lean | f10879f6353e7c146667a076249a8d30e1545f0b | existence of the genus/Riemann index package for a function-field curve (proof) |
| Theorems/Thm_AlgebraicCurve_Place_mem_range_algebraMap_of_forall_ord_eq_zero_of_isAlgClosed.lean | f5fc85139b2dea3c9cafbb53337ba4dad91d8749 | place valuation subring lies in the algebra-map range when all base orders vanish (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_mem_range_algebraMap_of_forall_ord_eq_zero_of_isAlgClosed.lean | e4c25ad449b91caaddf1a0858f029b24cb113e7b | place valuation subring lies in the algebra-map range when all base orders vanish (proof) |
| Definitions/Def_AlgebraicCurve_ComplexLineIntegral.lean | c82bffd7167b8dc2b3fa70c1c7acb923f26eced0 | complex line-integral and path-period infrastructure for Abel–Jacobi divisors |
| Theorems/Thm_AlgebraicCurve_Place_exists_localParam_meromorphicOrderAt_evalAt_eq_ord_complex.lean | ec74dd8aab13c98f99e06b47a2e7911da381ac37 | local parameter with meromorphic order equal to place order (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_localParam_meromorphicOrderAt_evalAt_eq_ord_complex.lean | d4c6333c7e182f15d196faa93ce1a7b77be5121a | local parameter with meromorphic order equal to place order (proof) |
| Theorems/Thm_AlgebraicCurve_Place_localParam_eventually_eq_comp_evalAt_complex.lean | 3c4309c79563d26eafaffb782326c5783872a751 | uniqueness/composition identity for local-parameter place charts (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_localParam_eventually_eq_comp_evalAt_complex.lean | a67f482d4665361d28ba76a9a78c69fbeb332e9a | uniqueness/composition identity for local-parameter place charts (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_finset_forall_exists_localParam_eq_complex.lean | 2f15303b425371c6290f760d05deb661e92e3403 | finite cover of the complex place space by local-parameter charts (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_finset_forall_exists_localParam_eq_complex.lean | 4ee594116ad2632549dd6cabad853e4a9ee87836 | finite cover of the complex place space by local-parameter charts (proof) |
| Theorems/Thm_AlgebraicCurve_Place_connectedSpace_of_chartedSpace_of_meromorphicOrderAt_eq_ord_complex.lean | f9fcca7f4ab6e7b876f3209fb4d8b675a458ecec | connectedness of the complex place space from chartwise meromorphic order identities (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_connectedSpace_of_chartedSpace_of_meromorphicOrderAt_eq_ord_complex.lean | c2bde6dc5903767e9d6f9d2f5bb0024621a0081c | connectedness of the complex place space from chartwise meromorphic order identities (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_forall_ord_eq.lean | 213936f9a52aaef5ea19ff1160783123fd8a025f | element realizing prescribed orders at a finite set of places (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_forall_ord_eq.lean | 79dfa1f36fb2df1d1e35804d4cada1cc4023ff9f | element realizing prescribed orders at a finite set of places (proof) |
| Theorems/Thm_PowerSeries_exists_norm_coeff_le_mul_pow_of_isAlgebraic_complex.lean | b4e979236c7a50c13728891ab489e792193fc352 | exponential coefficient bound for algebraic complex power series (theorem wrapper) |
| P2M/Sol/S_PowerSeries_exists_norm_coeff_le_mul_pow_of_isAlgebraic_complex.lean | 399bc4e290168c88ed6e08aca5574195424ae13a | exponential coefficient bound for algebraic complex power series (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_algHom_laurentSeries_of_deg_eq_one.lean | 28b047d076161f539e04730f553d2b9254648696 | degree-one place induces a Laurent-series algebra homomorphism with prescribed uniformizer (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_algHom_laurentSeries_of_deg_eq_one.lean | 6fc79f8414d1d4b8aad9a9f2a12a33ac417ddf44 | degree-one place induces a Laurent-series algebra homomorphism with prescribed uniformizer (proof) |
| Theorems/Thm_AlgebraicCurve_exists_ordDifferential_ge_neg_one_and_evalAt_eq_of_degree_eq_zero.lean | 2b630ed751c4c296d7b8130c19e21a96e06381eb | differential with controlled order and prescribed evaluation for a degree-zero divisor (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_ordDifferential_ge_neg_one_and_evalAt_eq_of_degree_eq_zero.lean | 377be5a7dec83eda54a6f0320215323a2bd764ce | differential with controlled order and prescribed evaluation for a degree-zero divisor (proof) |
| Theorems/Thm_AlgebraicCurve_exists_regular_pathIntegral_sub_eq_of_abelJacobiDiv_mem_pathPeriodLattice.lean | a84d8b24aa4a6b9acae8a5a63d33dba290cfe9c2 | regular differential with prescribed path-integral difference from Abel–Jacobi period-lattice membership (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_regular_pathIntegral_sub_eq_of_abelJacobiDiv_mem_pathPeriodLattice.lean | cd29479a1634968f3a396afb233015432fc74742 | regular differential with prescribed path-integral difference from Abel–Jacobi period-lattice membership (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_isPrincipal_of_forall_pathIntegral_eq_two_pi_I_mul.lean | afaba3c9166ce1a9461217f59a52b5d72116029a | principal divisor criterion from integral path periods in 2πiℤ (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_isPrincipal_of_forall_pathIntegral_eq_two_pi_I_mul.lean | 95a7597af7518033ff8b46f12853d9e72e7436b6 | principal divisor criterion from integral path periods in 2πiℤ (proof) |
| Theorems/Thm_AlgebraicCurve_Place_analyticAt_evalAt_extChartAt_symm_of_mem.lean | 3e8cfd4c664294101298759c264eda84883bb184 | analyticity of place evaluation in a local manifold chart (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_analyticAt_evalAt_extChartAt_symm_of_mem.lean | 5c3be198a89af365532eb3124dbcb35586eefb74 | analyticity of place evaluation in a local manifold chart (proof) |
| Theorems/Thm_AlgebraicCurve_Place_readDifferential_smul_D_eventuallyEq_chartRead_mul_deriv.lean | 9379c5b80a121d4c7f51488d0b73c3a6a72a1c72 | local differential readout equals divisor-scaled chart readout times derivative (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_readDifferential_smul_D_eventuallyEq_chartRead_mul_deriv.lean | de87f8730724adadd740e53ffda07f314cf5d03e | local differential readout equals divisor-scaled chart readout times derivative (proof) |
| Theorems/Thm_AlgebraicCurve_exists_isPrimitiveAlong_of_mem_regularDifferentials.lean | 6b0813715bcb3e678c3961f5f23e38e8d8cf18d5 | existence of a primitive along a path for a regular differential (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_isPrimitiveAlong_of_mem_regularDifferentials.lean | 75ab49b2e6afca9bd27fa4aa5bcf2aff1fa22c60 | existence of a primitive along a path for a regular differential (proof) |
| Theorems/Thm_AlgebraicCurve_hasCanonicalLocalResidueK.lean | 94fce5ba5ea1e12db18de4b4ad35facb87f626d8 | canonical local residue K structure for the function field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_hasCanonicalLocalResidueK.lean | a5d75600eb56734183da70bdabd5a74c98875521 | canonical local residue K structure for the function field (proof) |
| Theorems/Thm_AlgebraicCurve_exists_loops_pathIntegral_reciprocity_raw.lean | 03f561bc86f86b869a4cd54881086a4bc58f96ab | raw loop path-integral reciprocity formula with residue and cycle terms (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_loops_pathIntegral_reciprocity_raw.lean | c5697e004b39d590288fa99efdf4c48c38e78ad3 | raw loop path-integral reciprocity formula with residue and cycle terms (proof) |
| Theorems/Thm_AlgebraicCurve_exists_isPrimitiveAlong_of_forall_ordDifferential_nonneg.lean | 7b7043728e403833550f32caba5c1a9a0fffde6a | path primitive existence from nonnegative differential order at every place (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_isPrimitiveAlong_of_forall_ordDifferential_nonneg.lean | 70e962376946330b3b8a5c958478ef47c1f6c5c5 | path primitive existence from nonnegative differential order at every place (proof) |
| Theorems/Thm_AlgebraicCurve_isPrimitiveAlong_comp_extChartAt_of_hasDerivAt_readDifferential.lean | 59b287412b77c2f372535e92002125ac1f50c226 | path primitive derivative identity in a local complex chart (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_isPrimitiveAlong_comp_extChartAt_of_hasDerivAt_readDifferential.lean | f34fbbdfc42c94e73f75c8bc65462142fbd0551f | path primitive derivative identity in a local complex chart (proof) |
| Theorems/Thm_Manifold_exists_ne_zero_and_sum_mul_eventuallyEq_zero_of_degree_lt_card.lean | 11747aec4c24297cdbaff8dff278e5c49bfae4bd | nontrivial meromorphic linear combination vanishing to a prescribed divisor order (theorem wrapper) |
| P2M/Sol/S_Manifold_exists_ne_zero_and_sum_mul_eventuallyEq_zero_of_degree_lt_card.lean | 4486a3be2db51ad18fcd7380360ecef217d1c54b | nontrivial meromorphic linear combination vanishing to a prescribed divisor order (proof) |
| Theorems/Thm_AlgebraicCurve_exists_ell_nsmul_eq_of_isAlgClosed_of_transcendental.lean | 76fd7266bf065131bc05c03dffae53b2ab3e4d97 | eventual linear growth identity for Riemann–Roch section dimensions (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_ell_nsmul_eq_of_isAlgClosed_of_transcendental.lean | 0ec94dfbb2ffd5305f6427a1a3cc5ccb7b4f3dee | eventual linear growth identity for Riemann–Roch section dimensions (proof) |
| Theorems/Thm_AlgebraicCurve_ell_sub_ell_le_degree_sub_degree.lean | e005be858a43870d29369a4c26eabf3f1ec6bf9b | Riemann–Roch dimension difference bounded by divisor degree difference (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_ell_sub_ell_le_degree_sub_degree.lean | 4fba50415e5e5ec19cd779ce742b17bc6608ed70 | Riemann–Roch dimension difference bounded by divisor degree difference (proof) |
| Definitions/Def_AlgebraicCurve_CellDissection.lean | 79b8432d0f662a9c8c5faea5b537283b49ce585d | finite cell decomposition, radial regions, oriented edges and path-integral boundary data |
| Theorems/Thm_exists_fundamentalCycles_of_spanningTree.lean | b70b2536af4906a970081e10eceec2bccbc8f0a9 | fundamental cycle basis associated to a spanning tree (theorem wrapper) |
| P2M/Sol/S_exists_fundamentalCycles_of_spanningTree.lean | 7c3ade19319bfdf2c138f8a703c35701c7ff20a0 | fundamental cycle basis associated to a spanning tree (proof) |
| Theorems/Thm_ZMod_chordMatrix_transpose_eq_neg.lean | c5c40d99b9bd2006129f24f89421edeb57df7205 | skew-symmetry of the chord intersection matrix over ZMod (theorem wrapper) |
| P2M/Sol/S_ZMod_chordMatrix_transpose_eq_neg.lean | ef668805058cdbd50bd86aea9f50f58502040bfb | skew-symmetry of the chord intersection matrix over ZMod (proof) |
| Theorems/Thm_AlgebraicCurve_span_real_pathPeriodLattice_eq_top.lean | ac13172bbc0a0fdc1a96969646b5b54bd4bb3ad4 | real span of the path-period lattice is the full period-coordinate space (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_span_real_pathPeriodLattice_eq_top.lean | 6222fb0b792951ab300968ec58cc08665fbde755 | real span of the path-period lattice is the full period-coordinate space (proof) |
| Theorems/Thm_AlgebraicCurve_coeffIn_local_calculus.lean | c1e3ec462b3e25a53139e2b65319a269dda095bd | local differential coefficient calculus in a cell dissection (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_coeffIn_local_calculus.lean | 60cda7a2bcff31ada8a4bbc5d709efbf40e76e06 | local differential coefficient calculus in a cell dissection (proof) |
| Theorems/Thm_AlgebraicCurve_exists_cellDissection.lean | 5f407ab3db4423b18a37bdb391a81d02c0ed5477 | existence of a compatible finite cell dissection of the complex place surface (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_cellDissection.lean | 3a425a9fe3af428fe670d581bfdeadb4f177b910 | existence of a compatible finite cell dissection of the complex place surface (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_exists_tree_cotree.lean | 5bf16b9c16d23a165d6b18c380f608988075a9fa | tree-cotree decomposition of the cell-dissection graph (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_exists_tree_cotree.lean | 9936192a8a4e57e51457123cbf98a30fc5a62bb1 | tree-cotree decomposition of the cell-dissection graph (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_exists_polygonWord.lean | 0ebc2abf3c3de7af22093e58df0ecff75d905a30 | polygon-word representation of the cell-dissection surface (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_exists_polygonWord.lean | cff9d87963bb5fcc0c688018a1e5555a8994909f | polygon-word representation of the cell-dissection surface (proof) |
| Theorems/Thm_AlgebraicCurve_Place_readDifferential_eventuallyEq_div_add_of_ordDifferential.lean | 77b65dab9aea986ef7f8793701f17451104f9656 | local Laurent expansion of a differential with residue term and analytic remainder (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_readDifferential_eventuallyEq_div_add_of_ordDifferential.lean | b395d31b2a03ad17a847857eca7948e9703e8894 | local Laurent expansion of a differential with residue term and analytic remainder (proof) |
| Theorems/Thm_AlgebraicCurve_exists_pairedCellFamily.lean | 8cb8b8fbcb0f04a1926d1590cb2e2436e343e752 | existence of a paired finite cell family with compatible edges, coverage and Euler count (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_pairedCellFamily.lean | 96b238f2c5fd6bb881555eed0671d5ee16aef31e | existence of a paired finite cell family with compatible edges, coverage and Euler count (proof) |
| Theorems/Thm_AlgebraicCurve_Place_sum_fiber_ord_eq_finrank.lean | bf14e5b484531eb237d0d3b46aa6dadea0ff7cea | sum of place orders over a fibre equals the residue-degree-weighted field degree (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_sum_fiber_ord_eq_finrank.lean | dee656785cc6bde897047e0f1b765f4819fc6826 | sum of place orders over a fibre equals the residue-degree-weighted field degree (proof) |
| Theorems/Thm_AlgebraicCurve_Place_sum_ramification_evalAt_eq.lean | 1a2e07daf5ce9a15f34df8c826b54d4fd8175666 | sum of ramification-weighted local evaluations over a place fibre (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_sum_ramification_evalAt_eq.lean | 57eff9a5769c6de7c78c22d0810a88a2d3270a19 | sum of ramification-weighted local evaluations over a place fibre (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_euler_count_grid.lean | d941cd48ac795619b49b0bcf4686641a33194c50 | Euler count identity for the radial cell grid (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_euler_count_grid.lean | 8eaee314da6903c8313c789bd2551dd39eb1ddde | Euler count identity for the radial cell grid (proof) |
| Theorems/Thm_AlgebraicCurve_Place_analyticCoord_of_center.lean | fd0e40d1bc8950716e129f2c7c670038c0476fa2 | analytic coordinate chart centred at a place (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_analyticCoord_of_center.lean | 0cd75437040b513e0fde0c5643c17e7386878537 | analytic coordinate chart centred at a place (proof) |
| Theorems/Thm_AlgebraicCurve_Place_analyticCoord_of_agree.lean | fe1786f3e44daa113cf3c5f13b1341b3d24ba18e | compatibility of analytic coordinates for places agreeing on an overlap (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_analyticCoord_of_agree.lean | dab4891a172c18e3b870693659868dde8bf4e164 | compatibility of analytic coordinates for places agreeing on an overlap (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_rect_sixArcs.lean | 223ea71c31a1f6aa9273cca92a41d6ab747d2a40 | radial region with six-arc rectangular boundary (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_rect_sixArcs.lean | a2ac6e541a10fc033514517923d97ed327dfa921 | radial region with six-arc rectangular boundary (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_recip.lean | e337dcfc80e8559692fd15a91974ff2fb9dd8f74 | reciprocal radial-region chart construction (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_recip.lean | 29c59148e40ddaeff45f83cf58d40f5562a1dd02 | reciprocal radial-region chart construction (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_pow_pullback_laps.lean | 1e40c599f8952565c7bbfada720b6e9f3f4ef03d | radial-region pullback under a power map with lap control (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_pow_pullback_laps.lean | d8a11c97b9ee59f74b622851f5c1c5b67ee2c562 | radial-region pullback under a power map with lap control (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_window_perimeter.lean | f2d1a5e7a3a85767bed594d3558d3f33d748e271 | radial-region window with controlled perimeter and boundary parametrization (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_window_perimeter.lean | 1021dcb1c71b3cda6341391b454ca70efc03b46f | radial-region window with controlled perimeter and boundary parametrization (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_reparam_across_edge.lean | af6baa8a293343e21d1401d7cf02720f23955672 | radial-region reparametrization across a shared edge (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_reparam_across_edge.lean | 101e4c3403fa42e376bc1871972c9a02dc862d2d | radial-region reparametrization across a shared edge (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_reparam_same_side.lean | 4c4476c92bc22958ec0ac4cc0d821658bf839fae | radial-region reparametrization on the same side (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_reparam_same_side.lean | 5d6665778123965b9cbe11c7292cab95aba94de7 | radial-region reparametrization on the same side (proof) |
| Theorems/Thm_AlgebraicCurve_exists_dissectionScaleData.lean | 4cc3ebe8fc1b82214fa5c73c178a9a5a1dff22aa | finite scale and local-coordinate data for a global cell dissection (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_dissectionScaleData.lean | 9ffb04fe0c0b197fa25b40f60a649c42bf6ceda9 | finite scale and local-coordinate data for a global cell dissection (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_grid_geometry.lean | d64346950d1386e6bb95679fbbc288ae262d0a8a | global radial grid geometry with compatible local regions (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_grid_geometry.lean | 06cf929b5a64dfdb45df188e1d0132773c4cfff4 | global radial grid geometry with compatible local regions (proof) |

## 52. Consolidated file-level source-pin supplement through §6.75

This supplement completes the file-level table against the machine-readable external-source registry at the §6.75 HEAD. The earlier sections contained 2,064 distinct paths; the 340 entries below were present in the registry but not yet represented in this reference table. The combined table now covers all 2,404 source pins at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Definitions/Def_AlgebraicGeometry_NeronModelPropertyBundleCarrier.lean | 8a39cd935292a2ca54018723f3fea73e6905c6bc | S5 formal Neron mapping property |
| Definitions/Def_FreyPackage_LevelRaising.lean | b6ab3b3e799c95bc4fecdbe220e022691e3bc0c6 | S5 IsNewAt coefficient condition and level-raising witness |
| Definitions/Def_FreyPackage_LoweringAtUniform.lean | 77cd6c9e6362cad42a69604702729db763427a9f | S5 uniform-level and p-new lowering predicates |
| Definitions/Def_FreyPackage_MazurPrincipleAtPStep.lean | 16e84fdff4b7a5bf58fb2a37d10f4c29820d945a | S5 characteristic-p Mazur principle interface |
| Definitions/Def_HeckeGalois_EichlerShimura.lean | fd4787e3f8f4b817dcea45a1ea3c5a6381d52d4f | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_AtkinLehner.lean | 2388ea8e65b0b038aa87afc72b7f8a2c9c6aee8b | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_AtPPackage.lean | 44bc2140bf3dffb30de2ef0ae22de23521f0afdf | S5 inertia filtration and Eisenstein component predicates |
| Definitions/Def_ModularCurve_CuspidalClass.lean | 7d9cf43200edbbe1745b1d203e26eed9ebbc2cbe | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_Eisenstein.lean | f03fadab758a0a44effa77557b26549a85a9bf34 | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_HeckeModule.lean | 1df2d7bac37814bef58f30b1b70166452372199a | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_HeckeOperator.lean | 7e99a779ff9c11f5493251d03f3d8ab04fb752c7 | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_HeckeOperatorTotal.lean | fbfd972115aa3ce3274d1683b03ea874f8ba9011 | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_JZeroNeronAtPData.lean | 231b7ae9dac8b4447db5e2c073b6c7613e73df1f | S5 J0 Neron reduction data and level-lowering detector |
| Definitions/Def_ModularCurve_JZeroNeronAtPDataCore.lean | a3b5f025d97261fa88c86e8e0788d115ff2176a3 | S5 core Neron data: specialization, Raynaud, Eisenstein component and descent |
| Definitions/Def_ModularCurve_JZeroNeronAtPDataOrdV22.lean | 10b39788ae7e5acfa5d9bc3ee117d94b6c4ae911 | S5 refined Neron toric/finite torsion data |
| Definitions/Def_ModularCurve_JZeroNeronData.lean | 5329bc8a3afb4a8c7fd1c1e77bbe443565d1b70e | S5 Neron data: toric, finite and finite-part torsion, component module |
| Definitions/Def_ModularCurve_JZeroNeronObjectAtP_NeronExtension.lean | 1d2993b3ba759e708a0eb0b069341de5fee6afbf | S5 Neron extension and ExtN definition |
| Definitions/Def_ModularCurve_JZeroNeronObjectAtP.lean | de9d11d096be26ee2ff83743efb9cc457422e4ea | S5 Neron object and finite/toric subgroups in J0(Np) |
| Definitions/Def_ModularCurve_MazurPrincipleCore.lean | 1e8755d4fcfe3d6a9ba07d87c062d808fd54e51c | S5 abstract Mazur principle and lower-level Hecke torsion target |
| Definitions/Def_ModularCurve_MazurStepThree.lean | e26a2139b498f18b1485aa67cd8b31a7aff4b603 | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_MazurStepThreeInputs.lean | 6859433392cc607365b24fb5f227b529f2889c7a | S3 source-level dependency audit |
| Definitions/Def_ModularCurve_ToricDescentData.lean | a9607ddca574da5104f7a29f7404952108b72834 | S5 toric descent, abelian quotient and degeneracy maps |
| Definitions/Def_Patching_CohenMacaulayOfDim.lean | 00786a34f636a1cb9014c0bb3da6f2e727efe003 | S5 Cohen-Macaulay dimension and height patching interfaces |
| Definitions/Def_RibetLevelLowering_CharacterGroupApparatusV2.lean | c886c838762fc63f90be219da93cc3d4d35b87b4 | S5 trace-based ModularRepOfLevelAt interface |
| Definitions/Def_TateCurve_TateParameter.lean | 9e7ebe3390183aaf21a4a803a5527d7dc93daeac | S5 Tate curve and Tate parameter definitions |
| Definitions/Def_TateCurve_TorsionParametrization.lean | d29904af79fd41798963051b58b4e80fd41f86b7 | S5 Tate-curve p-torsion parametrization |
| Definitions/Def_WeierstrassCurve_OddOrderSummingSet.lean | 079bafd85fefdbff508c30fbbcd9e50593e8a448 | S3 source-level dependency audit |
| Definitions/Def_WeierstrassCurve_Velu.lean | 35bd154a52a4e83267a2930da2438ece8cc64a54 | S3 source-level dependency audit |
| FinalCheck.lean | 3ffbd60b8f9736f5569e4dd4774701a114d18266 | inspected source |
| P2M/Sol/S_AlgebraicGeometry_dense_setOf_exists_section_of_isAlgClosed.lean | 579a228e97f5ff626f9814eacd58427f6e18864f | S5 proof using Jacobson-space closed points |
| P2M/Sol/S_AlgebraicGeometry_exists_section_comp_eq_iff_factors_of_universallyClosed_of_valuationRing.lean | a83294b35bbef33ae7308ceec4e9e39860043971 | S5 proof of valuative criterion |
| P2M/Sol/S_AlgebraicGeometry_existsUnique_extension_to_affine_of_isIntegrallyClosed_stalk.lean | 2ac51fa5c34ca853af8b25388f864821fa9e22b5 | S5 proof by normal stalks and height-one extension on affine opens |
| P2M/Sol/S_AlgebraicGeometry_existsUnique_specMap_quotient_mk_comp_eq_of_completeOrthogonalIdempotents.lean | 772f597eb515d175b0588576b5105b66a4dce128 | S5 proof of scheme-map gluing |
| P2M/Sol/S_AlgebraicGeometry_isOpen_irreducibleComponent_of_isDomain_stalk.lean | f445e4835ac93da81762dfebccc693ef7e5f4bfe | S5 proof of the irreducible-component openness result |
| P2M/Sol/S_AlgebraicGeometry_IsSeparated_of_isClosedImmersion_mapDesc_openCover.lean | b8124f6d7c5eb22cfb346eeb8dedb096833f46b0 | S5 proof of separatedness chart criterion |
| P2M/Sol/S_AlgebraicGeometry_locallyOfFiniteType_and_quasiCompact_of_finite_openCover.lean | 68afc1e8e755a5aba104b762495c11303e5734d7 | S5 proof of local and quasi-compact properties |
| P2M/Sol/S_AlgebraicGeometry_mem_of_ringKrullDim_stalk_le_one_of_isDiscreteValuationRing.lean | 94c69a2c0435a85b5bd12d045d1a583ba94cf36f | S5 proof of the dimension-one stalk membership criterion |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_isOpenImmersion_isPullback_of_glue_cocycle.lean | ba46dd5935023635b3e39a05963cb146078a039d | S5 proof of scheme chart gluing |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_opens_extension_of_fromSpecStalk.lean | 012057ebb58b406ced4f771116c7423cea709c20 | S5 proof using germ-injectivity and finite presentation |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_opens_extension_of_mem_image_graph.lean | 3e1646116e6bbfba1af1ea2f1f8bfce61984e244 | S5 proof by birational graph, local DVR stalk and chart gluing |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_opens_extension_of_pointwise_extension_dense.lean | a6b03695149b80682690e1a894f1828261deeae2 | S5 proof of dense pointwise-to-open extension |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_section_comp_eq_of_exists_mem_closure_range.lean | fd0192b238e01b9bc7fda16177e7cc67fc27d02f | S5 proof of closure and section criterion |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_specMap_fixedField_comp_eq_of_forall_comp_eq.lean | 60153f1779a571bc142c4d90c1a2e7c3228a52e4 | S5 proof of fixed-field descent |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_exists_lift_schemeTheoreticImage_of_isDomain.lean | ecae5d94f283ce3db48b0d570212cebfa09060c2 | S5 proof from reduced-source image factorization |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_exists_lift_schemeTheoreticImage_of_isReduced.lean | 5f9d4be04d0a1c0541b538a805cdf39b5d741a83 | S5 proof via kernel containment and closed immersion |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_isIntegral_image_and_isIso_stalkMap_toImage_genericPoint.lean | 11ed97a9e5841da1e92ceefcb4cf6e7ede1f3252 | S5 proof of integral scheme-theoretic image |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_isIso_stalkMap_of_isIso_stalkMap_genericPoint.lean | 5775dff5a0fb334e8d07b782de5d031e4dd90861 | S5 proof of DVR stalk-map isomorphism by fraction field comparison |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_mem_range_of_specializes_of_mem_closure.lean | 9f27705470884e39c0aaf48f2ae387c40b6a0074 | S5 proof via generic points of irreducible components |
| P2M/Sol/S_AlgebraicGeometry_Scheme_isClosed_range_of_not_exists_section_comp_eq.lean | 6179009ca3e4b28328eee6c50705f9fc1e2ebaae | S5 proof of closedness obstruction to extension |
| P2M/Sol/S_AlgebraicGeometry_Scheme_RationalMap_exists_specializes_ringKrullDim_le_one_of_not_mem_domain.lean | 1e640fdabcfd54f48294737290d88e25b2004b56 | S5 proof of the dimension-one specialization lemma |
| P2M/Sol/S_AlgebraicGeometry_Smooth_dense_setOf_exists_section_of_henselianLocalRing_of_isAlgClosed.lean | 2b1dafacf42ef0d4200f77d7d56797a64402b121 | S5 proof of density of Henselian sections |
| P2M/Sol/S_AlgebraicGeometry_Smooth_exists_comp_eq_id_and_specMap_comp_eq_of_henselianLocalRing.lean | 7c1e4e94fdba13ff7e9a8dca0fb2de7b0793ac19 | S5 proof of smooth section lifting |
| P2M/Sol/S_AlgebraicGeometry_Smooth_isDiscreteValuationRing_stalk_of_forall_specializes.lean | a5b31e0158e998e42abf661db83e28c9a3296664 | S5 proof of the local DVR stalk result |
| P2M/Sol/S_AlgebraicGeometry_Smooth_isDomain_and_isIntegrallyClosed_stalk_of_isDiscreteValuationRing.lean | 895bdd42851923b06d5171c287a1fb696c2a0be1 | S5 proof of domain and integral-closedness of stalks |
| P2M/Sol/S_AlgebraicGeometry_Smooth_isReduced_of_isReduced_of_isLocallyNoetherian.lean | 579891f9bf1bbc88c5849388d9be992c3cb5f989 | S5 proof of reducedness for smooth schemes |
| P2M/Sol/S_AlgebraicGeometry_Smooth_isRegularLocalRing_stalk_of_isDiscreteValuationRing.lean | 5729e18084ac8d39e0a5150c22f05f9db0c5c4c6 | S5 proof of regularity of the stalk rings |
| P2M/Sol/S_Bialgebra_existsUnique_counit_apply_eq_one_of_completeOrthogonalIdempotents.lean | 67ea89136462d7d5aace2686781a6b0aa101caa9 | S5 proof of counit-one uniqueness |
| P2M/Sol/S_CuspForm_newformBadPrimeCoeff.lean | cb2521499b743fe2b3226d15f5c9fa86ce331003 | S5 proof assembling Atkin-Lehner and U-operator coefficient cases |
| P2M/Sol/S_CuspForm_qCoeff_eq_zero_of_isNewform_of_sq_dvd.lean | a208815048d9c8d6803ecefed199f2fae878784d | S5 U-operator descent proof of bad-prime coefficient vanishing |
| P2M/Sol/S_CuspForm_qCoeff_sq_eq_one_of_isNewform.lean | 85b63e3c53a05d11426c166b83e6015cdd2aa2ba | S5 Atkin-Lehner proof of coefficient-square identity |
| P2M/Sol/S_fermat_last_theorem.lean | 76bccdf9203deebfb2fa6e3608eb2966f42abaa7 | inspected source |
| P2M/Sol/S_fermatLastTheoremEleven.lean | 7712b238b2b6aed1b8a156f133ae878e10e7320f | S3 source-level dependency audit |
| P2M/Sol/S_fermatLastTheoremFive.lean | f1b6dbf5390f9d37b27dcc096991af1a511d057e | S3 source-level dependency audit |
| P2M/Sol/S_fermatLastTheoremSeven.lean | ddf4a956efe6b44a52991a4355767e215904a3a2 | S3 source-level dependency audit |
| P2M/Sol/S_fermatLastTheoremThirteen.lean | 87fb8ce99af828acc57eacf59bf9f54fa8877e49 | S3 source-level dependency audit |
| P2M/Sol/S_FreyPackage_atPNewLoweringAtUniform.lean | e9313210fb9ecc891bb90a0aac2f720d53d9fad3 | S5 proof reducing uniform p-step to Mazur principle |
| P2M/Sol/S_FreyPackage_frey_exists_decomposition_branch_swap_of_a_mod_eight.lean | adf56ea854af039815cd489721136765c4bed9df | S3 source-level dependency audit |
| P2M/Sol/S_FreyPackage_frey_exists_inertia_not_fixed_at_two.lean | 0bf3da9c6ecf37f2fc6f2fc97bd8c6b888d856f2 | S3 source-level dependency audit |
| P2M/Sol/S_FreyPackage_Mazur_Frey_of_a_mod_eight.lean | 9fecc0a1cf12ad969110dc83f2af3c5b5b3041dd | inspected source |
| P2M/Sol/S_FreyPackage_Mazur_Frey.lean | ffb1dcff0da7a417a7966d1a341d0340096b91ac | inspected source |
| P2M/Sol/S_FreyPackage_mazurPrincipleAtPStep.lean | f55474b5c945e20b78b2eae123f7bd52b0f30d0e | S5 proof invoking finite-flat residual modularity lowering |
| P2M/Sol/S_FreyPackage_modularRepOfLevelNewAtPinned_of_newAt.lean | 2e618e1841087797464a7fb2302cf5f2f8f34ce1 | S5 proof of pinned new-at trace conversion and integral-model comparison |
| P2M/Sol/S_FreyPackage_no_frey_package.lean | 285ecf230276505ab9ddbb0ba025665b68196891 | inspected source |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_cocycle_forall_comp_eq_specMap_comp_of_forall_existsUnique_conv_eq.lean | 7f9f8c24a4c5d5a98c6b3f79aae4b9ee36505a66 | S5 proof of group-law cocycle |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_eq_mul_inv_of_cocycle_of_isLocalRing_of_smooth_of_henselianLocalRing.lean | 23c1c96197bf21613d21f4c636d5b64b703cee09 | S5 proof of smooth-section theorem |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_extension_of_diagonal_difference_extension.lean | 7b90f627ffa0872d6255a6f3f3ae66df82923e69 | S5 proof of global diagonal-difference extension |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_hopfAlgebra_finitePart_schemeKer_of_henselianLocalRing.lean | e7b73012b247d0735792344e85e5774d654d7dde | S5 proof of finite-part Hopf algebra |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_isGreatest_opens_difference_extension.lean | 5e345fa1d7d2da845fa9333668c38e6e1573936a | S5 proof of the greatest open difference-extension locus |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_iso_hom_comp_eq_and_comp_hom_eq_mul.lean | d694ebf154627a7469968a91b985bcf0b0bc8747 | S5 proof of translation isomorphism compatibility |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_opens_diagonal_difference_extension.lean | 24e502dde556989c6e8407e70ba66c14a4f5063b | S5 proof of open diagonal-difference extension |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_glued_charts_mul_eq.lean | 04ea7891f77f709cab10709ad754cf437872e753 | S5 construction and verification of glued relative group law |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_spec_glued_charts.lean | 58881787a2ab17ebe146b79e6a9aea163755d1dc | S5 proof of component map, kernel and additivity |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_isClosedImmersion_lift_fst_mul_of_not_exists_section.lean | e89721f699a6a6e1ccc062fea7862fdaefac815d | S5 proof of overlap closed immersion criterion |
| P2M/Sol/S_HenselianLocalRing_exists_algHom_lift_of_etale.lean | 253afcdc10f78890cf09bcdb93441f7ec6d94a0b | S5 proof by standard-etale presentation and Hensel root lifting |
| P2M/Sol/S_HenselianLocalRing_exists_algHom_lift_of_isSmoothAt.lean | 520adc087db24407343992c3d1ba3f49eb8f6ff1 | S5 proof: reduce smoothness at the prime kernel to a standard-etale localization and invoke the pinned etale Hensel lift |
| P2M/Sol/S_HenselianLocalRing_exists_completeOrthogonalIdempotents_forall_isLocalRing_quotient_of_moduleFinite.lean | 7f3381f71956823f877646cfd85244ebc4b95318 | S5 proof of idempotent decomposition |
| P2M/Sol/S_HenselianLocalRing_existsUnique_isIdempotentElem_mk_eq_of_moduleFinite.lean | 86c9483919c3728c5a481fa013dea1c8b77e2ddf | S5 proof of idempotent lifting |
| P2M/Sol/S_HopfAlgebra_apply_eq_zero_of_bialgHom_of_isLocalRing_of_finrank_eq_prime_pow_of_irreducible.lean | d4d22fa165121f92eec3bf8cb62079c064d63df0 | S5 proof of Hopf character uniqueness |
| P2M/Sol/S_HopfAlgebra_exists_bialgHom_surjective_ker_eq_span_one_sub_of_counit_eq_one_of_isLocalRing_quotient.lean | 5ce24f7891640905b9a08b3828194a90bd7c2ae6 | S5 proof of quotient bialgebra morphism |
| P2M/Sol/S_HopfAlgebra_exists_comul_quotient_bijective_of_completeOrthogonalIdempotents_of_counit_apply_eq_one.lean | 1b1b47d3a17434f3351c09c944ebcea6d0f426a6 | S5 proof of quotient Hopf comultiplication |
| P2M/Sol/S_HopfAlgebra_exists_finiteFlat_ratLocalizedAt_of_padicInt_of_withConv_equiv.lean | 9cb5decc13a0e3d523d820610772bb6bd79d47c0 | S5 Hopf algebra finite-flat base-change proof |
| P2M/Sol/S_HopfAlgebra_existsUnique_bialgHom_forall_apply_comp_eq_of_finrank_eq_prime_pow_of_irreducible.lean | 218a412fca86ffb386b76b964f2d576e712c049b | S5 proof of unique character factorization |
| P2M/Sol/S_HopfAlgebra_natCard_algHom_dvd_natCard_algHom_of_surjective.lean | 1aacbceacdd4d2c83b6929b33afa751c5bb3332a | S5 proof of point-count divisibility |
| P2M/Sol/S_HopfAlgebra_natCard_algHom_eq_finrank_of_charZero.lean | 96a946c9a040dd3e48d152fe139e04ecb6f84f88 | S5 proof of point-count/rank equality |
| P2M/Sol/S_Ideal_height_eq_one_of_isDiscreteValuationRing_localization_atPrime.lean | 05b5bdfc1adf99ab4887756974b3c750f703e7b0 | S5 proof by the one-dimensional local principal ideal ring theorem |
| P2M/Sol/S_IrreducibleSpace_genericPoint_mem_range_of_denseRange.lean | c1bdc27ea8cf3c84be43e3a32c52785beb75f1c7 | S5 proof: finite irreducible components force the target generic point into a dense image |
| P2M/Sol/S_IsCyclotomicExtension_Rat_eleven_pid.lean | be79549cdd96ce13f78acea493c4bba8c387a22f | S3 source-level dependency audit |
| P2M/Sol/S_IsCyclotomicExtension_Rat_seven_pid.lean | 070f401891f7ffa37f5da56901ea1cae5e1c9751 | S3 source-level dependency audit |
| P2M/Sol/S_IsCyclotomicExtension_Rat_thirteen_pid.lean | 2cc8aa1c356010d80e139ed6216d47a8c31d2148 | S3 source-level dependency audit |
| P2M/Sol/S_IsIntegrallyClosed_exists_algebraMap_eq_of_forall_height_eq_one.lean | 8a2687dd8a2e526bc9de622273a8e3c8e030ab21 | S5 proof from associated primes of the denominator ideal |
| P2M/Sol/S_IsIntegrallyClosed_height_eq_one_of_mem_associatedPrimes.lean | 70f0222c316b002a269f5c6ebcc37083001fb128 | S5 proof via DVR localization |
| P2M/Sol/S_IsIntegrallyClosed_isDiscreteValuationRing_localization_of_mem_associatedPrimes.lean | 2fc6e940f7f729015fae57e668f9da00e966229c | S5 proof of DVR localization using the colon ideal |
| P2M/Sol/S_IsIntegrallyClosed_isDiscreteValuationRing_of_maximalIdeal_mem_associatedPrimes.lean | 40e32661590d0a06217a26f5cb4d7085b9343a4a | S5 proof: derive a DVR structure from the associated-prime colon relation and integral closedness |
| P2M/Sol/S_IsLocalRing_IsCohenMacaulayOfDim_ringKrullDim_quotient_add_height.lean | 0fdcc40ddb602f982b2541856c107e3a13a79278 | S5 proof of the Cohen-Macaulay height relation |
| P2M/Sol/S_IsRegularLocalRing_depth_self_eq_ringKrullDim.lean | 9bb9d960927ec74e2926bec3f8d4b8aa4de454cb | S5 proof of the regular-local depth identity |
| P2M/Sol/S_IsRegularLocalRing_spanFinrank_ker_add_ringKrullDim_eq.lean | 2ffb5f7b7a35dc78efb8e7bc43a7ab5b542f0622 | S5 proof of the regular-local dimension formula |
| P2M/Sol/S_ModularCurve_arithmeticGalois_smul_cuspInftyBar.lean | 3ead6d3683eed64ce8fc41c14c62662deccb02e0 | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_arithmeticGalois_smul_cuspZeroBar.lean | 1d9308789d1252b74cbb060c443bc4fcab220e15 | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_componentGroup_subsingleton.lean | 3b2ca851072c5163e95e202ccc440502f122b9b1 | S5 empty-index component-group edge case |
| P2M/Sol/S_ModularCurve_cuspidalClassSurvives_heckeModuleBar.lean | bbb63e7a99e806b6226f5e250df6e61b3fd3e064 | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_deg_cuspInftyBar.lean | 9073b58e82612d0ae98626db44ffd122ed67c411 | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_deg_cuspZeroBar.lean | f3c8f80cd92ca81876ea993f87d005920ab3ec5c | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar.lean | 8f163735661463017a38fa4ae7ee093ea2d250e3 | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_exists_jZeroNeronAtPDataOrdV22_pNew.lean | 2c76831e6c653eef8409ebc6b6a487d7f34cc910 | S5 Neron and degeneracy map data construction |
| P2M/Sol/S_ModularCurve_finite_componentGroup_of_pos.lean | 5647ba0515ed228ae4625c0beac18924d6757b91 | S5 component group finiteness from Kirchhoff count |
| P2M/Sol/S_ModularCurve_hasJZeroNeronAtPDataCore.lean | 12d22f97580f98b49c748edefdfc89378dd06a09 | S5 core Neron data construction |
| P2M/Sol/S_ModularCurve_hasJZeroNeronAtPDataOrdV22.lean | 9fec9d99b0aa8f81b0069e9ab4cb086f166f3688 | S5 refined Neron data proof |
| P2M/Sol/S_ModularCurve_hasLowerLevelTorsion_of_finiteFlat_rankTwo_heckeTorsion.lean | 6cdb2a60b21cf6b5cfe584d7cabeb1be1af302b4 | S5 proof using Raynaud finite part, Eisenstein component module and inertia action |
| P2M/Sol/S_ModularCurve_heckeOperatorsCommuteBar.lean | d0545ad3659e8b56461374e34c5dec1042523d8f | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_inertiaField_comap_isDVR_and_residue_surjective_and_place_fixed.lean | 00b55fb6e3135b32c394ebea7800d8832976c516 | S5 proof of residue extension and fixed place |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_comp_eq_zero_iff_exists_schemeHomOver_shGenLift_eq.lean | a4b980a769fdd349cc1abecc599d165155da2e4c | S5 proof of zero-class lift criterion |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_inertiaInvariants_to_schemeHomOver_specGenericFibreInclusion_bijective.lean | 4957d041a1aafc9640f6c1f59423b4cc3b3060f4 | S5 proof of chart-point and inertia-invariant correspondence |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_jZeroNeronAtPDataOrdV22_toric_eq_fin_eq_of_forall_smul_sub_mem.lean | cd9690a4269c4b750cc51ec73c510141276ec071 | S5 construction of toric and finite torsion subgroups |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_neronGlue.lean | 0579263062e7b558bffc71176d50e94362623596 | S5 Neron glue and component specialization construction |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_nsmul_mem_toricPts_of_mem_finPts.lean | bb71723d560d3a8f6f04cf0b350d8850eec91c51 | S5 finite-to-toric multiple proof via finite fixed points and coset representatives |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_hasLowerLevelTorsion_of_mem_finPts_of_not_mem_toricPts.lean | aa3548b5028d29af804aaab95e999fe0a253e2aa | S5 degeneracy-map case split and lower-level torsion proof |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_heckeTorsion_ne_bot_of_mem_finPts_of_not_mem_toricPts.lean | 4caa41c66c3a5a39b153966d5d786e4802a83925 | S5 proof of nonzero lower-level torsion |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_forall_mul_eq_specMap_forall_specMap_comp_eq_ptsN_of_bialgHom_of_isLocalRing.lean | d23129f5f188965b836755af33c7c1e92ea27942 | S5 proof of Neron group-law compatibility |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_hecke_endomorphism.lean | 89c0c5bbed8c75e12620bacf8915c90eecbe42d9 | S5 Hecke endomorphisms extend to Neron |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_hopfAlgebra_finPts_equiv_forall_specMap_comp_eq_ptsN.lean | 95464b7eacf9e969ae1404bbecded4aaa1fcf533 | S5 proof of finite-part Hopf correspondence |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_isFinite_forall_ptsN_comp_eq_of_hopf.lean | 0a543e4b030af8bf5b0c8f9153e8403ec748bab4 | S5 proof of idempotent component gluing for the finite scheme |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_extN_iff_closure_inter_preimage_closedPoint_nonempty.lean | e595cfb99c86a60cc1c625c1c6136bf05138661a | S5 proof of ExtN characterization |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_extN_of_mem_of_hopf_of_forall_smul_sub_mem.lean | 6713c87fea3c1df6ef24a1cfa7dd0037f23eb2b7 | S5 Hopf-model to ExtN valuative lift |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_finPts_le_finPts.lean | 24b258bb15b9e5617b030218ffeaaeaeb139d80c | S5 finite subgroup closure property |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_inertiaInvariants_le_extPts.lean | 4f8a7a536b13e02dcdc73575f3d7b62348defbe1 | S5 inertia-invariant point fixed-field descent |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_le_finPts_of_hopf_of_forall_smul_sub_mem.lean | e17304a1b4577ecc73a3ee75e0fd697f08b8ec9c | S5 Hopf-model points enter finite subgroup |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_locallyQuasiFinite_quasiCompact_flat_schemeNsmul.lean | 79bb7561b49cd3783b75ab6163d77724c40d5495 | S5 proof of Neron multiplication properties |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_NeronExtension_mem_finPts_iff.lean | 66df8ffc4404f3177f34db84dc605a232c3e7667 | S5 proof of finite torsion membership equivalence |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_nonempty_neronExtension.lean | 7b24a7cb04a2db2e7424dc2952858da57654dbc5 | S5 Neron extension model construction |
| P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_toricPts_le_ker_degeneracyPushforwardPair.lean | 44846ad8a3bb32ab5c6c4982807de7ebc83d6ebd | S5 proof of degeneracy kernel for toric subgroup |
| P2M/Sol/S_ModularCurve_mazurQuotientSpecialization_heckeModuleBar.lean | 21cb9bb83b3f4261fdd510074a819b1a72e9069e | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_moduliPointExists_jQuotVelu_of_mult_two.lean | e9e776579e5cd983151c88a29bc0d3d151caa68a | S3 source-level dependency audit |
| P2M/Sol/S_ModularCurve_natCard_componentGroup_eq_kirchhoffCount.lean | e6f1d46e9c7f85c1b1c69caddb84828a17cf0380 | S5 component-group cardinality via Kirchhoff count |
| P2M/Sol/S_ModularCurve_natCard_jZeroTorsion_mul_eq_pow_of_ssPlaces.lean | ab15f23f7424be1c5592b0928c5fe8dc9f7285ba | S5 proof of torsion cardinality and genus formula |
| P2M/Sol/S_ModularCurve_tateCuspCriterion_jQuotVelu.lean | 91733f5f4ed8e1e28cb8d3ba6cbbe59de2d8e335 | S3 source-level dependency audit |
| P2M/Sol/S_ModularForm_S2_Gamma0_2_eq_zero.lean | 883075bd8ea836b04dd889fb018b17d7d2b0c9b1 | S4-S6 proof-path entry point; declaration-level audit pending |
| P2M/Sol/S_NeronModelInfra_exists_nhds_extension_of_surjective_genericFibreRestrict_of_smooth.lean | 2636b5a244fb84e8f39422ca28b7d0cd75aaff97 | S5 proof of local-neighbourhood extension |
| P2M/Sol/S_NeronModelInfra_exists_opens_extension_of_forall_nhds_extension.lean | 5c8123a78fe73cfa3c223357369a762529cab8f2 | S5 proof of open-neighbourhood extension gluing |
| P2M/Sol/S_NeronModelInfra_genericFibreRestrict_injective_of_flat_of_isSeparated.lean | c6ea78dbbfc3f8236d024f0fb424ad0f8fe0fa7c | S5 proof of generic-fibre uniqueness via scheme-theoretic dominance |
| P2M/Sol/S_NeronModelInfra_NeronModelPropertyBundle_exists_section_comp_eq.lean | 5a46aca291cb444177bb3b37b4b2736eca7c9378 | S5 proof of Neron mapping property extension |
| P2M/Sol/S_NeronModelInfra_neronModelPropertyBundle_of_surjective_genericFibreRestrict_of_henselian.lean | f6dcd1e672ac4d3cb40f425174673c232b92b34f | S5 proof of Neron mapping property |
| P2M/Sol/S_NeronModelInfra_neronUniqueExtension_of_forall_quasiCompact.lean | c547418ff019ff2b90507cfa58530610a00bf2a0 | S5 proof of Neron uniqueness from generic-fibre injectivity |
| P2M/Sol/S_Submodule_not_exists_cofixed_line_of_inertia_and_branch_swap.lean | ddbf26fccbe3616cd3d0adeb665850984d47a921 | S3 source-level dependency audit |
| P2M/Sol/S_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation_of_five_le.lean | d7bf1599007a17ba56b9102d4bb94897f09e82ba | S5 construction of finite-flat Kummer Hopf algebra |
| P2M/Sol/S_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation.lean | fef0d01b56f579b45f56675a5412bf31b821ea7c | S5 p-adic Tate finite-flat torsion proof |
| P2M/Sol/S_ValuationSubring_henselianLocalRing_comap_fixedField_inertiaSubgroupIn.lean | 4c3bd063ac7889a4ab11327e9f2b109dca29fcef | S5 proof of Henselian fixed-field ring |
| P2M/Sol/S_ValuationSubring_isAlgClosed_residueField_algebraicClosure_rat.lean | 900592ce29b3e0ec8194d2774c1865816d07cd3c | S5 proof of residue-field property |
| P2M/Sol/S_ValuationSubring_isDiscreteValuationRing_comap_fixedField_inertiaSubgroupIn.lean | de1ac6f88ff8d67294aa2e0dda3228cb653c9bc1 | S5 proof of fixed-field DVR |
| P2M/Sol/S_WeierstrassCurve_exists_addEquiv_torsion_tateCurve_signTwist_of_tateParameter.lean | b1088d2448498f9bb2b5455bcd59924d15f95ed3 | S5 sign-twist equivariance proof |
| P2M/Sol/S_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_of_multiplicativeReduction_of_peuRamifiee.lean | c9065e67f9056160de7b02677ad969df3dde95ce | S5 Tate-parameter reduction of multiplicative model |
| P2M/Sol/S_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_of_semistable_of_isPeuRamifieeAt.lean | fa4521e36c21ab065b9eb7758d0e61271a8dec88 | S5 good and multiplicative reduction branches for finite-flat torsion |
| P2M/Sol/S_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_signTwist_addEquiv.lean | 48d5fdf2adcca34f8f429af2da781d4edd6e72df | S5 sign-twist finite-flat transfer proof |
| P2M/Sol/S_WeierstrassCurve_exists_hopfAlgebra_rat_torsionBy_withConv_equiv.lean | 5abf577137f8b4bdb229bc07d12cf4eac37c6bf5 | S5 rational torsion Hopf algebra proof |
| P2M/Sol/S_WeierstrassCurve_isResiduallyModularOfLevel_div_of_isPeuRamifieeAt_of_five_le.lean | 17d83a76178b2dcc79cb17e43522725b4e1c1e8d | S5 proof from finite-flat model to lower-level Hecke torsion |
| P2M/Sol/S_WeierstrassCurve_mazurStepThree_not_inZeroComponentAt.lean | 487cb23e86902f431d7cebdd9211b5c40653f0a7 | S3 proof of the specialized Mazur/Eisenstein step via J0(p), cuspidal class, Eisenstein quotient and Tate cusp criterion |
| P2M/Sol/S_WeierstrassCurve_modularity_of_semistableModel.lean | 10050373d3d09a3e30124be553113772d70d799f | S4-S6 proof-path entry point; declaration-level audit pending |
| P2M/Util.lean | 0a73367f78bc165bb5d35e42ca14f5055252e7f6 | Lean proof infrastructure and p2m_exact_reverting tactic |
| PROOF-PATH.md | 5a5d69b8f946ddc7587e300632cf924d6bf3373c | inspected source |
| Theorems/Thm_AlgebraicGeometry_dense_setOf_exists_section_of_isAlgClosed.lean | 715b03c4ce15babef46efc971b8d6a6b9793af1d | S5 closed-point density for locally finite-type schemes over algebraically closed fields |
| Theorems/Thm_AlgebraicGeometry_exists_section_comp_eq_iff_factors_of_universallyClosed_of_valuationRing.lean | e33099d0b7aa38f4227a9000733d8d652d906f5d | S5 valuative lifting through universally closed finite morphisms |
| Theorems/Thm_AlgebraicGeometry_existsUnique_extension_to_affine_of_isIntegrallyClosed_stalk.lean | b253c79eda96b37638caad76891e3cf1f9bd60e3 | S5 Hartogs extension of affine-target morphisms from a codimension-one containing open |
| Theorems/Thm_AlgebraicGeometry_existsUnique_specMap_quotient_mk_comp_eq_of_completeOrthogonalIdempotents.lean | 9b049c33dab313906ae3f061ff249d9ef868b1a7 | S5 gluing of scheme maps over idempotent components |
| Theorems/Thm_AlgebraicGeometry_isOpen_irreducibleComponent_of_isDomain_stalk.lean | 431b60525bc914863b418d51369585edcffa03fc | S5 openness of irreducible components from domain stalks |
| Theorems/Thm_AlgebraicGeometry_IsSeparated_of_isClosedImmersion_mapDesc_openCover.lean | b0495d3dfa193aa32188fc7f25942ec1610cb0d3 | S5 separatedness from closed chart map-descent |
| Theorems/Thm_AlgebraicGeometry_locallyOfFiniteType_and_quasiCompact_of_finite_openCover.lean | 6ab9976ae33cd9b662543b2601499a2ae9c03e64 | S5 local finite type and quasi-compactness from finite chart cover |
| Theorems/Thm_AlgebraicGeometry_mem_of_ringKrullDim_stalk_le_one_of_isDiscreteValuationRing.lean | fe92109c0adeb40949f6cdd351ee55879d816ffd | S5 membership in opens from stalk Krull dimension at most one |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_isOpenImmersion_isPullback_of_glue_cocycle.lean | 87f61e2d2b4b33b0e9be54fd451467e0e9f068a8 | S5 gluing open scheme charts along a transition cocycle |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_opens_extension_of_fromSpecStalk.lean | 424df512a43549f2363ba1707902204874177d8a | S5 spreading out a morphism from a point stalk to an open neighbourhood |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_opens_extension_of_mem_image_graph.lean | 71e05228411b61ff0ac12e39845023e235f54066 | S5 extension near a point from the scheme-theoretic image of a generic-fibre graph |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_opens_extension_of_pointwise_extension_dense.lean | 7d952ebae1c68f631036d2a84235c3499a54e04d | S5 local extension from pointwise extension on a dense set |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_section_comp_eq_of_exists_mem_closure_range.lean | 0007195711d1e8adfe11a577475a89689786d474 | S5 valuative section from closure meeting the closed fibre |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_section_comp_eq_of_exists_specMap_comp_eq_of_isLocalHom.lean | 45a7f52864594bd79db650bea0746b6f8e7dbfe6 | S5 section factorization through a local homomorphism |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_specMap_fixedField_comp_eq_of_forall_comp_eq.lean | 955d9b37d8e31e88b31b061ead5c20df49ff100c | S5 descent of invariant scheme points to fixed field |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_exists_lift_schemeTheoreticImage_of_isDomain.lean | f501620247379e2f24dc0ebef9f874b309dae1da | S5 lifting through scheme-theoretic image for integral source |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_exists_lift_schemeTheoreticImage_of_isReduced.lean | 8182de97e3ea9a181d9365ee8d775138d900fce6 | S5 lifting a map through its scheme-theoretic image for reduced source |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_isIntegral_image_and_isIso_stalkMap_toImage_genericPoint.lean | 4a68edd9df1d4397abf681a185fbc570f15d2bd6 | S5 integrality and generic-point stalk isomorphism for quasi-compact immersions |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_isIso_stalkMap_of_isIso_stalkMap_genericPoint.lean | 6370c924547a727967c0fd789da5a38734a7c1da | S5 stalk-map isomorphism propagates from the generic point to a DVR stalk |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_mem_range_of_specializes_of_mem_closure.lean | 9ebb8c7307330464aab96abf1186d697cc956b12 | S5 closure and specialization criterion for landing in an image |
| Theorems/Thm_AlgebraicGeometry_Scheme_isClosed_range_of_not_exists_section_comp_eq.lean | e134a898a443e9c378453889600f094bffed1d2c | S5 closed generic-point image when no valuation-ring extension exists |
| Theorems/Thm_AlgebraicGeometry_Scheme_RationalMap_exists_specializes_ringKrullDim_le_one_of_not_mem_domain.lean | f4ae625b11f65166a00755fc95d2d8753f1013d5 | S5 rational-map indeterminacy gives a specialization with dimension at most one |
| Theorems/Thm_AlgebraicGeometry_Smooth_dense_setOf_exists_section_of_henselianLocalRing_of_isAlgClosed.lean | b06c661f2eff69802343f68330629244d1776567 | S5 density of sections through the closed fibre over a Henselian local ring |
| Theorems/Thm_AlgebraicGeometry_Smooth_exists_comp_eq_id_and_specMap_comp_eq_of_henselianLocalRing.lean | 80047361c1371320ecad220e62b8c266650037f3 | S5 smooth sections over Henselian local rings |
| Theorems/Thm_AlgebraicGeometry_Smooth_isDiscreteValuationRing_stalk_of_forall_specializes.lean | 93d776b5b0818e76d76fa56d7ee6f87f0e12525d | S5 DVR structure of the stalk at a unique closed-fibre specialization |
| Theorems/Thm_AlgebraicGeometry_Smooth_isDomain_and_isIntegrallyClosed_stalk_of_isDiscreteValuationRing.lean | b48766f6e5f3a98cec20a1f781dbfd0ad762a3b8 | S5 integrally closed domain stalks on smooth DVR models |
| Theorems/Thm_AlgebraicGeometry_Smooth_isReduced_of_isReduced_of_isLocallyNoetherian.lean | 421d5f7018a832c74059f40c74fff9b8b07b4420 | S5 smoothness preserves reducedness over locally Noetherian bases |
| Theorems/Thm_AlgebraicGeometry_Smooth_isRegularLocalRing_stalk_of_isDiscreteValuationRing.lean | 6ae2888530e8ff28f069127cd298a3dc93ea905b | S5 regularity of local stalks on smooth DVR schemes |
| Theorems/Thm_Bialgebra_existsUnique_counit_apply_eq_one_of_completeOrthogonalIdempotents.lean | 2c8a80dbcaa139f2084583d2088f1042ff563157 | S5 counit-one idempotent uniqueness |
| Theorems/Thm_CuspForm_qCoeff_eq_zero_of_isNewform_of_sq_dvd.lean | 419da2ba5278987c71143dd45418cb25bca326b4 | S5 q^2 |
| Theorems/Thm_CuspForm_qCoeff_sq_eq_one_of_isNewform.lean | 558c73e4e48220bdb2f83980e78567c703c8f940 | S5 q |
| Theorems/Thm_fermatLastTheoremEleven.lean | fad28f566fb50aafe87f82b2b2b9ef75df0f64b8 | inspected source |
| Theorems/Thm_fermatLastTheoremFive.lean | de130a0d45d8e4c6731d749a62fcea19eedba67c | inspected source |
| Theorems/Thm_fermatLastTheoremSeven.lean | 38f8259c56a11dc15facf24e64073fb3bddde37b | inspected source |
| Theorems/Thm_fermatLastTheoremThirteen.lean | a668c5630f777324b413ed072ff2b34dbfdd6678 | inspected source |
| Theorems/Thm_FLT_fermatLastTheorem.lean | 7812cd61951c94e51093a5eb14f650cb8929d004 | inspected source |
| Theorems/Thm_flt_regular.lean | 07ab5cba78608f61022fe563d4808fbe9630f133 | S3 source-level dependency audit |
| Theorems/Thm_FreyPackage_atPNewLoweringAtUniform.lean | 47ee8ffb109c8017cd2421e33df145838d780c74 | S5 uniform-level p-step theorem wrapper |
| Theorems/Thm_FreyPackage_frey_exists_decomposition_branch_swap_of_a_mod_eight.lean | edba84e3667007a18ab4f1a7124eb809c2c1b092 | S3 source-level dependency audit |
| Theorems/Thm_FreyPackage_frey_exists_inertia_not_fixed_at_two.lean | 22ec06150dfa405c0aaaa322adef5dbc004b7569 | S3 source-level dependency audit |
| Theorems/Thm_FreyPackage_frey_isModular.lean | 1f6a04d17046ed1770b6c667b490423ac08962f9 | S4-S6 proof-path entry point; declaration-level audit pending |
| Theorems/Thm_FreyPackage_Mazur_Frey.lean | 6616e476a9bf5209d709c3c35e87b209b1d25f2a | inspected source |
| Theorems/Thm_FreyPackage_mazurPrincipleAtPStep.lean | 67fd10f2331e74f4b8490f4357f9e58608c77ccb | S5 characteristic-p Mazur principle wrapper |
| Theorems/Thm_FreyPackage_modularRepOfLevelNewAtPinned_of_newAt.lean | b8074d03f067010a98dc159d9f4aa594fd96fd08 | S5 conversion to pinned new-at trace package |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_cocycle_forall_comp_eq_specMap_comp_of_forall_existsUnique_conv_eq.lean | 454c32ac80c9497bd4ee3d4dcc33b8c2764ba36f | S5 group-law cocycle theorem |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_eq_mul_inv_of_cocycle_of_isLocalRing_of_smooth_of_henselianLocalRing.lean | 8e5faf093cf1c486ae31b24a151e2628571fcb8b | S5 Henselian smooth-section theorem |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_extension_of_diagonal_difference_extension.lean | 2ad7b0032c5baea4496a123cb5cafe20a0d2cb39 | S5 global extension from diagonal-difference data |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_hopfAlgebra_finitePart_schemeKer_of_henselianLocalRing.lean | fa287b3c5173f372eb06c27a8256db25ea1fb005 | S5 Hopf algebra for finite part of special fibre |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_isGreatest_opens_difference_extension.lean | 5d01398f17ba6000dda84dd8cdcabb4e130e48f8 | S5 greatest open locus for extending the diagonal difference |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_iso_hom_comp_eq_and_comp_hom_eq_mul.lean | 6f3ba76b3cd4990605eff537c52a4fdd3b8ef115 | S5 generic-fibre translation isomorphism compatibility |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_opens_diagonal_difference_extension.lean | 5d8bf4460d41dfe8796fe4b7f574946584340c82 | S5 extending diagonal-difference data over open subsets |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_glued_charts_mul_eq.lean | 0ff92d5b3a97a800e24dc08c50a15fe9b8b30c64 | S5 group law glued from chart multiplication |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_spec_glued_charts.lean | 94909211d02b1fb55209f9a99d92d5af09512f13 | S5 component-group map from glued chart indices |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_isClosedImmersion_lift_fst_mul_of_not_exists_section.lean | 6a9e6bc11fadbd2855b2e519726aac569beb9ee1 | S5 non-extension criterion for overlap closed immersion |
| Theorems/Thm_HenselianLocalRing_exists_algHom_lift_of_etale.lean | 1d85f111d37aaf4215601bfc4aeddf19696c646f | S5 Henselian lifting of residue-field algebra maps through etale algebras |
| Theorems/Thm_HenselianLocalRing_exists_algHom_lift_of_isSmoothAt.lean | 6c608e861b5f85d183441189dac523eceef7ce99 | S5 theorem wrapper: lift a residue-field algebra map through a Henselian local ring under smoothness at its kernel |
| Theorems/Thm_HenselianLocalRing_exists_completeOrthogonalIdempotents_forall_isLocalRing_quotient_of_moduleFinite.lean | e82fd9bf018ad902e8db3be942beb08ade81e973 | S5 Henselian decomposition into complete orthogonal idempotents |
| Theorems/Thm_HenselianLocalRing_existsUnique_isIdempotentElem_mk_eq_of_moduleFinite.lean | 98efca9968320f11d297ba8eaf2a2cdae385ebd1 | S5 idempotent lifting over finite local quotients |
| Theorems/Thm_HopfAlgebra_apply_eq_zero_of_bialgHom_of_isLocalRing_of_finrank_eq_prime_pow_of_irreducible.lean | 01a144dae6b4da2e57749ab73f64deb84616c0ca | S5 unique Hopf characters in prime-power rank |
| Theorems/Thm_HopfAlgebra_exists_bialgHom_surjective_ker_eq_span_one_sub_of_counit_eq_one_of_isLocalRing_quotient.lean | d0e7445c4d92bb279a709c7c038703c0c348fbfa | S5 quotient bialgebra morphism |
| Theorems/Thm_HopfAlgebra_exists_comul_quotient_bijective_of_completeOrthogonalIdempotents_of_counit_apply_eq_one.lean | ccf398ca3de41a9f1f687e9df6a7a1df23e95f61 | S5 quotient Hopf comultiplication |
| Theorems/Thm_HopfAlgebra_exists_finiteFlat_ratLocalizedAt_of_padicInt_of_withConv_equiv.lean | da1a0b791b01172c26d42dc4159d20a901be66ec | S5 base change of finite-flat Hopf model to ratLocalizedAt p |
| Theorems/Thm_HopfAlgebra_existsUnique_bialgHom_forall_apply_comp_eq_of_finrank_eq_prime_pow_of_irreducible.lean | 04df730284bc2d9f542e335d1f864bb73c6bc505 | S5 unique bialgebra character factorization |
| Theorems/Thm_HopfAlgebra_natCard_algHom_dvd_natCard_algHom_of_surjective.lean | b06ca95f1ae0274d1699ada72baf479483eefd51 | S5 point-count divisibility under surjective Hopf map |
| Theorems/Thm_HopfAlgebra_natCard_algHom_eq_finrank_of_charZero.lean | 8e502979ddbdc3e2b7898c5f4bffc261e761cca0 | S5 count of algebra-valued points equals Hopf rank |
| Theorems/Thm_Ideal_height_eq_one_of_isDiscreteValuationRing_localization_atPrime.lean | a03713c943179af95c57d05f947a803c8f185e2a | S5 height-one dimension of primes with DVR localization |
| Theorems/Thm_IrreducibleSpace_genericPoint_mem_range_of_denseRange.lean | 000c3738418898d21303791e714cf7e109a126a9 | S5 theorem wrapper: generic point belongs to a dense continuous image |
| Theorems/Thm_IsCyclotomicExtension_Rat_eleven_pid.lean | 5a551a2d4bcfd29289e0b86e662f3b214748c225 | S3 source-level dependency audit |
| Theorems/Thm_IsCyclotomicExtension_Rat_seven_pid.lean | c33798fa9d338e2fff3661fdf5be09802475bfff | S3 source-level dependency audit |
| Theorems/Thm_IsCyclotomicExtension_Rat_thirteen_pid.lean | 6955c7861fd5c2997115da7da5395a692e5f0d5b | S3 source-level dependency audit |
| Theorems/Thm_IsIntegrallyClosed_exists_algebraMap_eq_of_forall_height_eq_one.lean | 8b6d9cd0773b952038c7a7213fcf03f57311ad70 | S5 integrally closed domain fraction-field element criterion at height-one primes |
| Theorems/Thm_IsIntegrallyClosed_height_eq_one_of_mem_associatedPrimes.lean | caa17d1748ac1cac4cf1a85a1a25fe2ca8bedfbf | S5 height-one property for associated primes in normal Noetherian domains |
| Theorems/Thm_IsIntegrallyClosed_isDiscreteValuationRing_localization_of_mem_associatedPrimes.lean | e915c76185d709af70879bc8a5ca1c819598466f | S5 DVR localization at associated primes of a principal quotient |
| Theorems/Thm_IsIntegrallyClosed_isDiscreteValuationRing_of_maximalIdeal_mem_associatedPrimes.lean | c419488707a6fbff44a7a9605c832d601bc64bd3 | S5 theorem wrapper: local DVR criterion from the maximal ideal being an associated prime |
| Theorems/Thm_IsLocalRing_IsCohenMacaulayOfDim_ringKrullDim_quotient_add_height.lean | fee90ab81c9ce4f83d15febf71f533775f38cac1 | S5 Cohen-Macaulay quotient dimension and height relation |
| Theorems/Thm_IsRegularLocalRing_depth_self_eq_ringKrullDim.lean | e1bd1983e86e7acbbe8695ea1f4f15231a7cec6a | S5 depth equals Krull dimension in a regular local ring |
| Theorems/Thm_IsRegularLocalRing_spanFinrank_ker_add_ringKrullDim_eq.lean | a7a7b716a435cc66ba867b9912e0799a132e55cc | S5 Krull-dimension formula for regular local quotients |
| Theorems/Thm_ModularCurve_arithmeticGalois_smul_cuspInftyBar.lean | 7453fdeeceb4558fd9ee6707baa420bdd70b7ee9 | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_arithmeticGalois_smul_cuspZeroBar.lean | beff0b3c975d37bca14ee79597ccff8f9bd6e234 | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_cuspidalClassSurvives_heckeModuleBar.lean | db6df619ca89addb4100fd5a72df794960ae01d7 | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_deg_cuspInftyBar.lean | 7d03aca7de4173c207284671dc94f29730437212 | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_deg_cuspZeroBar.lean | b254b710a00fc79bf24e6b506d7a00c771ef4572 | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar.lean | 0da4d9bcea36d1cbb3a576bc10fd8e3a2a2a7574 | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_exists_jZeroNeronAtPDataOrdV22_pNew.lean | 187986023d21d70229b8dffec8e1c075b111d6e2 | S5 construction of J0(Np) Neron data |
| Theorems/Thm_ModularCurve_finite_componentGroup_of_pos.lean | 390c01f64c92517f790f711d7558062cbc4d555e | S5 finiteness of the graph component group |
| Theorems/Thm_ModularCurve_hasJZeroNeronAtPDataCore.lean | 6bf442dececd2f50f53177f6f2e175a9ad2aaf7b | S5 Neron data core theorem wrapper |
| Theorems/Thm_ModularCurve_hasJZeroNeronAtPDataOrdV22.lean | 25836eef2746960c04a68b17b14f6a48d41d7090 | S5 refined Neron data theorem wrapper |
| Theorems/Thm_ModularCurve_hasLowerLevelTorsion_of_finiteFlat_rankTwo_heckeTorsion.lean | 1ed38b2127098d6647e432cc4b4ed0f64114e3bc | S5 finite-flat rank-two torsion descent theorem |
| Theorems/Thm_ModularCurve_heckeOperatorsCommuteBar.lean | b4fd7a0ae68d3185ad79d4fb75528374ed36849e | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_inertiaField_comap_isDVR_and_residue_surjective_and_place_fixed.lean | 558363d242cd89e5cacb34286dab92e7a1b72745 | S5 fixed-field residue extension and fixed place |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_comp_eq_zero_iff_exists_schemeHomOver_shGenLift_eq.lean | 4f4e9212ceddcf118e9d70212e746d4ada5fa483 | S5 zero component class criterion for existence of chart-zero lift |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_inertiaInvariants_to_schemeHomOver_specGenericFibreInclusion_bijective.lean | 3fc7c6352a4a6f0b6b85b870409bce3d4008eb70 | S5 generic-fibre chart points identified with inertia invariants |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_jZeroNeronAtPDataOrdV22_toric_eq_fin_eq_of_forall_smul_sub_mem.lean | dbdc98f1cfaf0b40279d3b864ebe1ce034f65ba0 | S5 finite/toric decomposition theorem |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_nsmul_mem_toricPts_of_mem_finPts.lean | 64ab1fbe5c6b9594038f8d0df8a32c3742e79cc2 | S5 finite-to-toric multiple lemma |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_hasLowerLevelTorsion_of_mem_finPts_of_not_mem_toricPts.lean | c891652bb74d3612b6943c04554b6ac52dc81b44 | S5 lower-level torsion from finite non-toric point |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_heckeTorsion_ne_bot_of_mem_finPts_of_not_mem_toricPts.lean | 5ce86127d5ce666115157f63010f446eebc9eae6 | S5 nonzero lower-level Hecke torsion from finite non-toric point |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_forall_mul_eq_specMap_forall_specMap_comp_eq_ptsN_of_bialgHom_of_isLocalRing.lean | cdf561de6cc2eaed80ae643923c3102da7c336c7 | S5 Neron morphism from quotient bialgebra |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_hopfAlgebra_finPts_equiv_forall_specMap_comp_eq_ptsN.lean | 8e2bea57cd43ba25725590bda0feefd205671218 | S5 finite-part Hopf algebra/point correspondence |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_exists_isFinite_forall_ptsN_comp_eq_of_hopf.lean | 6a61edb1d0adf38714df49af86ae7a6aed583d9f | S5 finite-flat Hopf model gives a finite scheme mapping to Neron |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_extN_iff_closure_inter_preimage_closedPoint_nonempty.lean | 14c31fed4bab831ca0225d11614a7572fdf0c0f6 | S5 valuative characterization of ExtN |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_locallyQuasiFinite_quasiCompact_flat_schemeNsmul.lean | 44e136beb2d260fedd2df351705e8f4a2956cc56 | S5 locally quasi-finite and flat Neron multiplication |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_NeronExtension_mem_finPts_iff.lean | cea69dce963b3d96bcb63a8cfbcf756fddcd5dc5 | S5 finPts membership criterion |
| Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_toricPts_le_ker_degeneracyPushforwardPair.lean | 10d7d8f6ea56091dd4fbe769451b9458612bfceb | S5 toric points lie in both degeneracy pushforward kernels |
| Theorems/Thm_ModularCurve_mazurQuotientSpecialization_heckeModuleBar.lean | 8c44403252eb7f7d6a6b0319600238cebf4be1d8 | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_moduliPointExists_jQuotVelu_of_mult_two.lean | fb10d2f9caca49fd2e816757bf92393ebc70f701 | S3 source-level dependency audit |
| Theorems/Thm_ModularCurve_natCard_jZeroTorsion_mul_eq_pow_of_ssPlaces.lean | 4859df2fa30ad307b247e55ba53cccd9182bf115 | S5 torsion cardinality from supersingular node places |
| Theorems/Thm_ModularCurve_tateCuspCriterion_jQuotVelu.lean | 9f6a2d7ebcb65b6e4ad594d224fe9d347c29edbb | S3 source-level dependency audit |
| Theorems/Thm_ModularForm_S2_Gamma0_2_eq_zero.lean | 308964318e901e3f9395f40e4b9b389b4a0320c7 | S4-S6 declaration header; source identity checked at the pinned upstream commit |
| Theorems/Thm_NeronModelInfra_exists_nhds_extension_of_surjective_genericFibreRestrict_of_smooth.lean | 51cf6baf2fdf78f638f97f6372623e037043b6a1 | S5 local extension around points using smoothness and generic-fibre surjectivity |
| Theorems/Thm_NeronModelInfra_exists_opens_extension_of_forall_nhds_extension.lean | 1350d4d52c07caddfdc7da4e9da729a873732322 | S5 gluing local extensions to open-subscheme extensions |
| Theorems/Thm_NeronModelInfra_genericFibreRestrict_injective_of_flat_of_isSeparated.lean | a5514885afbdab525c14ae3dd16038bc6e5bac69 | S5 injectivity of generic-fibre restriction |
| Theorems/Thm_NeronModelInfra_NeronModelPropertyBundle_exists_section_comp_eq.lean | bd4ce87740df9987b3eb243c3abe5d1c014bd63d | S5 Neron mapping property extension theorem |
| Theorems/Thm_NeronModelInfra_neronModelPropertyBundle_of_surjective_genericFibreRestrict_of_henselian.lean | 2bf6f657bf42c6a93b967a221ee7e4dabbb81125 | S5 Henselian Neron model property theorem |
| Theorems/Thm_NeronModelInfra_neronUniqueExtension_of_forall_quasiCompact.lean | ec833230ff916797fc052f959480903f1accab8c | S5 Neron uniqueness for quasi-compact smooth test schemes |
| Theorems/Thm_Submodule_not_exists_cofixed_line_of_inertia_and_branch_swap.lean | 2ff0d1dcabb7635c19f3b78547f99df635e1894a | S3 source-level dependency audit |
| Theorems/Thm_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation_of_five_le.lean | 8cb55b454b5b3dbb070dfd59f6cf45f64680763a | S5 p>=5 Kummer-Hopfalgebra finite-flat theorem |
| Theorems/Thm_TateCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_dvd_valuation.lean | 33edd357c4f9f2754c9db37d39694d49d5d28af6 | S5 Tate-curve finite-flat torsion theorem |
| Theorems/Thm_ValuationSubring_henselianLocalRing_comap_fixedField_inertiaSubgroupIn.lean | 19d2ccfe27dbfae7343e3c6fd8c7d38ca0e4609f | S5 fixed-field valuation ring Henselian |
| Theorems/Thm_ValuationSubring_isAlgClosed_residueField_algebraicClosure_rat.lean | 4952be2e452c4eb4db966642c4e4cb8e97e4482d | S5 fixed-place residue field algebraically closed |
| Theorems/Thm_ValuationSubring_isDiscreteValuationRing_comap_fixedField_inertiaSubgroupIn.lean | 283208af8188c41c5a7e48a97f0138209175d9ac | S5 fixed-field valuation ring is a DVR |
| Theorems/Thm_WeierstrassCurve_exists_addEquiv_torsion_tateCurve_signTwist_of_tateParameter.lean | 632bc4fdfdc60ecba899abe04ff1d4179a96245d | S5 transport of p-torsion through Tate-curve sign twist |
| Theorems/Thm_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_of_multiplicativeReduction_of_peuRamifiee.lean | 17486554e8952f513767a25a68273a78cf2d6008 | S5 multiplicative-reduction finite-flat torsion theorem |
| Theorems/Thm_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_of_semistable_of_isPeuRamifieeAt.lean | 6f98e1835d0a4acdc047f952ac46292d5e601b7d | S5 finite-flat p-torsion prolongation theorem |
| Theorems/Thm_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_padicInt_of_signTwist_addEquiv.lean | a5dbbf59df957bea08c534f4157601293795c9f1 | S5 finite-flat transport across sign-twist equivalence |
| Theorems/Thm_WeierstrassCurve_exists_hopfAlgebra_rat_torsionBy_withConv_equiv.lean | 353e1ae82c15e64ed71ceea7a98514a8074ab0c0 | S5 rational Hopf algebra model for torsion |
| Theorems/Thm_WeierstrassCurve_isResiduallyModularOfLevel_div_of_isPeuRamifieeAt_of_five_le.lean | 0549f60a55fb291a9a0c807bf2a4b9c474b8cbc0 | S5 residual modularity level-division theorem wrapper |
| Theorems/Thm_WeierstrassCurve_mazurStepThree_not_inZeroComponentAt.lean | e2907ace6e782134912a095b84f4d5f9ba9ec1fd | S3 specialized Mazur/Eisenstein theorem wrapper: exclusion from the identity component at the residual prime |
| Theorems/Thm_WeierstrassCurve_modularity_of_semistableModel.lean | cf9263491f5a4c437773e6261b74c0e5fea58390 | S4-S6 declaration header; source identity checked at the pinned upstream commit |
| Theorems/Thm_AlgebraicCurve_Place_exists_ord_neg_of_transcendental.lean | 12d2f93eae44fb87151b9ac23a42d410ca93f04e | S5 paired-cell-family: existence of a place of negative order for a transcendental element (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_ord_neg_of_transcendental.lean | 2dd6754065764ba02741bf4f80a5c4a3899d876d | S5 paired-cell-family: existence of a place of negative order for a transcendental element (proof) |
| Theorems/Thm_AlgebraicCurve_finsum_ramificationIndexAlong_sub_one_eq.lean | f393e25216b804db12db523a4aadf4f60d433abe | S5 paired-cell-family: finite sum of ramification-index excess over a place fibre (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_finsum_ramificationIndexAlong_sub_one_eq.lean | 05584d447baff1290eeffd44b874448cba483125 | S5 paired-cell-family: finite sum of ramification-index excess over a place fibre (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_refine_exact.lean | 3aaeff6a71bc9533f0cc6c6dad0422d13f55773a | S5 paired-cell-family: exact refinement of radial regions (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_refine_exact.lean | 15c86d716c590607352b1642506e28e9030c9ef4 | S5 paired-cell-family: exact refinement of radial regions (proof) |
| Theorems/Thm_AlgebraicCurve_isCoveringMapOn_evalAt.lean | 9ac5a3845950c6e6c16cf897abda1f651c66e2a1 | S5 paired-cell-family: evaluation map is a covering map away from its branch locus (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_isCoveringMapOn_evalAt.lean | a2ad4247775058931c2b74b8f0696c94dcaf0a49 | S5 paired-cell-family: evaluation map is a covering map away from its branch locus (proof) |
| Theorems/Thm_AlgebraicCurve_exists_localCoordinate_evalAt_eq_pow.lean | 7e62be60723ac355f6a29e2bd9d0f0510fd0ecee | S5 paired-cell-family: local coordinate identifies evaluation with a power map (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_localCoordinate_evalAt_eq_pow.lean | 411721ec4e13f29585647be1fda2cd8592c98a5c | S5 paired-cell-family: local coordinate identifies evaluation with a power map (proof) |
| Theorems/Thm_Homeomorph_exists_sheet_decomposition.lean | ffc02e84d3b120f241cb6518635ebe66c1f1a71f | S5 paired-cell-family: homeomorphic decomposition into covering sheets (theorem wrapper) |
| P2M/Sol/S_Homeomorph_exists_sheet_decomposition.lean | d008189a49eedf9e7620f48f4620958295129174 | S5 paired-cell-family: homeomorphic decomposition into covering sheets (proof) |
| Theorems/Thm_Complex_exists_trivialization_add_pow.lean | 17ddbdfcf9cc65b5ee2a84d88626222ff2199a86 | S5 paired-cell-family: complex star-convex trivialization compatible with a power map (theorem wrapper) |
| P2M/Sol/S_Complex_exists_trivialization_add_pow.lean | 2cbec3f5dad005d9cdd5aa399386e9ec23035814 | S5 paired-cell-family: complex star-convex trivialization compatible with a power map (proof) |
| Theorems/Thm_AlgebraicCurve_Place_deg_ne_zero_of_finiteDimensional_adjoin.lean | 8a77c5485302c125732ddff51f951e26c898fdaf | S5 paired-cell-family: nonzero degree of a place after finite-dimensional adjunction (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_deg_ne_zero_of_finiteDimensional_adjoin.lean | a498f2006f463fb0f552210fa5ff5c139fca2bba | S5 paired-cell-family: nonzero degree of a place after finite-dimensional adjunction (proof) |
| Theorems/Thm_AlgebraicCurve_exists_D_ne_zero.lean | 640685e2ce67ea4e08da59b768f8be058cfe5737 | S5 paired-cell-family: existence of a nonzero divisor (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_exists_D_ne_zero.lean | d48f30cb62f82f450df14b6987097bcf53059d57 | S5 paired-cell-family: existence of a nonzero divisor (proof) |
| Theorems/Thm_AlgebraicCurve_functionFieldRiemannRoch_of_isAlgClosed.lean | 681dce491a4fcb8b2677fa30d328d86238d84a10 | S5 paired-cell-family: function-field Riemann–Roch over an algebraically closed field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_functionFieldRiemannRoch_of_isAlgClosed.lean | d6da498567999af8ec0878c6b37be220506f21e2 | S5 paired-cell-family: function-field Riemann–Roch over an algebraically closed field (proof) |
| Theorems/Thm_AlgebraicCurve_instHasCanonicalDivisorRatFuncPerfectField.lean | 1322a1a6afa8bf559dc197183c541a039fd820f2 | S5 paired-cell-family: canonical divisor structure for a rational function field over a perfect field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_instHasCanonicalDivisorRatFuncPerfectField.lean | b58bc2076f4781299414bd026d92aa9f1a7976f5 | S5 paired-cell-family: canonical divisor structure for a rational function field over a perfect field (proof) |
| Theorems/Thm_AlgebraicCurve_genus_ratFunc_eq_zero.lean | 39766d1281ece53e086b09d8990893083671643c | S5 paired-cell-family: genus of a rational function field is zero (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_genus_ratFunc_eq_zero.lean | 07256da35809ceacf46587df970d75ba7cdbcc6b | S5 paired-cell-family: genus of a rational function field is zero (proof) |
| Theorems/Thm_AlgebraicCurve_degree_canonicalDivisor_eq_of_isAlgClosed.lean | 1849ea3a017a483ae33ff133aab421c539a529d9 | S5 paired-cell-family: canonical-divisor degree from Riemann–Roch over an algebraically closed field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_degree_canonicalDivisor_eq_of_isAlgClosed.lean | 7d877896596bda6d21d18e0138664a1ae04086c5 | S5 paired-cell-family: canonical-divisor degree from Riemann–Roch over an algebraically closed field (proof) |
| Theorems/Thm_AlgebraicCurve_isCurveOver_of_transcendental_of_perfectField.lean | f6b3c7345399249f6063c411530530b6d3418538 | S5 paired-cell-family: curve-over criterion from transcendence over a perfect base field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_isCurveOver_of_transcendental_of_perfectField.lean | 961f351be968fd270a4cf2f514b0b4d1b0a92f4b | S5 paired-cell-family: curve-over criterion from transcendence over a perfect base field (proof) |
| Theorems/Thm_AlgebraicCurve_genusFF_eq_of_algEquiv.lean | 3ece5497dec962d21c5f6cfcc943e0df1bf17a72 | S5 paired-cell-family: function-field genus invariance under algebra equivalence (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_genusFF_eq_of_algEquiv.lean | 3b2f4514a992c5fdd21f93cfd96f6555ca1f1585 | S5 paired-cell-family: function-field genus invariance under algebra equivalence (proof) |
| Theorems/Thm_AlgebraicCurve_Place_card_fiber_eq_finrank_adjoin_of_ord_eq_one.lean | e7ce8303c1ca85580bd0b8cb7ac07c6f925a49a8 | S5 paired-cell-family: cardinality of a place fibre equals the adjunction degree at order one (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_card_fiber_eq_finrank_adjoin_of_ord_eq_one.lean | 6a9e7a865148f025e1664155dbaf87b1c968381a | S5 paired-cell-family: cardinality of a place fibre equals the adjunction degree at order one (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_comap_eq_toValuationSubring.lean | 94f41868fac6019e772bc51a7dfde07096352300 | S5 paired-cell-family: place existence with valuation-subring comap equality (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_comap_eq_toValuationSubring.lean | 42c56e545b0563a858264c3bd0bd214d92210608 | S5 paired-cell-family: place existence with valuation-subring comap equality (proof) |
| Theorems/Thm_AlgebraicCurve_Place_exists_ord_algebraMap_eq_mul_ord.lean | b48ea15468ce9572d2b47af1e14698e48319807b | S5 paired-cell-family: order of algebra-map values under place extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_exists_ord_algebraMap_eq_mul_ord.lean | 18f703362688b3105955e9ac27bbfad93aa9363d | S5 paired-cell-family: order of algebra-map values under place extension (proof) |
| Theorems/Thm_AlgebraicCurve_Place_inertiaDeg_pos_of_finiteDimensional.lean | 4f6a406c002ed221fb1173d6134dd78cab6a28ea | S5 paired-cell-family: positivity of inertia degree in a finite-dimensional extension (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_inertiaDeg_pos_of_finiteDimensional.lean | 5e1ad2a2312727ddd93303e96b154b21c763a139 | S5 paired-cell-family: positivity of inertia degree in a finite-dimensional extension (proof) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_deg_ne_zero.lean | d8593ee647455d6aa2c47795572f3634615b6c7c | S5 paired-cell-family: nonzero degree of a rational-function-field place (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_deg_ne_zero.lean | 94177620d04ccec09662adc852bd0d9a9d6165ac | S5 paired-cell-family: nonzero degree of a rational-function-field place (proof) |
| Theorems/Thm_AlgebraicCurve_genus_ratFunc_eq_zero_of_perfectField.lean | ff864ba33c763d32ffc6486b1fe737e5191d4438 | S5 paired-cell-family: genus-zero rational-function field over a perfect field (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_genus_ratFunc_eq_zero_of_perfectField.lean | a7d52b68151ba03cf97c9b6166ef2cc01840c569 | S5 paired-cell-family: genus-zero rational-function field over a perfect field (proof) |
| Theorems/Thm_AlgebraicCurve_Place_evalAt_algebraMap_eq_evalAt_restrict.lean | 5c3c6ad57320edad1c39d3fc4fe8ce28d1e9c4b5 | S5 paired-cell-family: evaluation at an algebra-map element agrees with restriction evaluation (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_evalAt_algebraMap_eq_evalAt_restrict.lean | 7d4fa43667c12fb23a0af1ac3a3cf17047dae628 | S5 paired-cell-family: evaluation at an algebra-map element agrees with restriction evaluation (proof) |

## 53. File-level pins for S5 raw path-integral reciprocity boundary, jump, residue and cycle dependencies (§6.76)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_CellDissection_two_pi_I_mul_sum_residue_mul_primitive_eq_sum_jump_mul_edgeInt.lean | 3327a1f3d9b33c41ee2210adcee9f9657eb7a22e | S5 raw reciprocity: residue–primitive integral sum equals jump–edge integral sum (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_two_pi_I_mul_sum_residue_mul_primitive_eq_sum_jump_mul_edgeInt.lean | 5cbb744bcd045dae1b1f68e1c4a2c91cd33649e9 | S5 raw reciprocity: residue–primitive integral sum equals jump–edge integral sum (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_exists_int_pathIntegral_sub_primitive_eq_sum_jump.lean | 1c0db139983f2e61dbacfca3d0fb1d0ed7046377 | S5 raw reciprocity: cell-edge integral minus primitive equals accumulated jumps (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_exists_int_pathIntegral_sub_primitive_eq_sum_jump.lean | 50ca7e709d5b5ad5d94931d1befbd8411844b266 | S5 raw reciprocity: cell-edge integral minus primitive equals accumulated jumps (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_exists_loop_pathIntegral_eq_sum_cycle_mul_edgeInt.lean | fecfc9933881d0122149c548060f10fa2ad3847d | S5 raw reciprocity: loop path integral represented by cycle coefficients and edge integrals (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_exists_loop_pathIntegral_eq_sum_cycle_mul_edgeInt.lean | e51503caaa3848828e2d2c5666fc9e60463e4ecf | S5 raw reciprocity: loop path integral represented by cycle coefficients and edge integrals (proof) |
| Theorems/Thm_AlgebraicCurve_pathIntegral_finset_sum_smul.lean | 5e1caba9ede374be944b257ed3e7f21ed3befd99 | S5 raw reciprocity: path integration commutes with finite sums and scalar multiplication (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_pathIntegral_finset_sum_smul.lean | b7150723df2d042015284e261eddc0eab4de15fe | S5 raw reciprocity: path integration commutes with finite sums and scalar multiplication (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_intervalIntegral_bdryIntegrand_neg_eq_neg_edgeInt.lean | 3ccba30669224354a55328fe4a41f7558472a1eb | S5 raw reciprocity: oriented interval boundary integral equals the signed edge integral (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_intervalIntegral_bdryIntegrand_neg_eq_neg_edgeInt.lean | 9b4f53425768c42f6553553eee7d4b7de0c838f6 | S5 raw reciprocity: oriented interval boundary integral equals the signed edge integral (proof) |
| Theorems/Thm_AlgebraicCurve_RadialRegion_exists_isOpen_starConvex_subset.lean | 2823b51e44eb6993f9ba90ffdeadc41aa650e283 | S5 raw reciprocity: open star-convex radial neighbourhood inside a prescribed region (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RadialRegion_exists_isOpen_starConvex_subset.lean | dd454de0491d9d5dc64c9506ffcd69b070720776 | S5 raw reciprocity: open star-convex radial neighbourhood inside a prescribed region (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_exists_int_pathIntegral_eq_sum_periods_add_sum_residues.lean | c59cb611fcf9f62a427d405ecd6f8a62f5999579 | S5 raw reciprocity: cell path integral decomposes into period and residue contributions (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_exists_int_pathIntegral_eq_sum_periods_add_sum_residues.lean | e65bf495a6fde248bc92a630a860f8affdcd967d | S5 raw reciprocity: cell path integral decomposes into period and residue contributions (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_exists_primitives_jump_eq_zero_of_dualTree.lean | 03e51eba856154281de1e2323f8474856d5ac20e | S5 raw reciprocity: dual-tree primitive construction has zero jump (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_exists_primitives_jump_eq_zero_of_dualTree.lean | e921c073a16117519a949af46608c33b99313eb4 | S5 raw reciprocity: dual-tree primitive construction has zero jump (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_jump_kirchhoff_and_wordFormula_of_primitives.lean | 1c55a704a5cda722020643c38dcf337a5529f273 | S5 raw reciprocity: Kirchhoff jump balance and polygon-word edge formula (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_jump_kirchhoff_and_wordFormula_of_primitives.lean | 8e449d9ac5e2e776370afd0d5a5850cdc47d2c1a | S5 raw reciprocity: Kirchhoff jump balance and polygon-word edge formula (proof) |
| Theorems/Thm_Complex_integral_radial_loop_eq_two_pi_I_mul_sum_residue.lean | b2a05c53165324648a62ec7ba58bc59b664403e3 | S5 raw reciprocity: radial loop integral equals two-pi-i times the residue sum (theorem wrapper) |
| P2M/Sol/S_Complex_integral_radial_loop_eq_two_pi_I_mul_sum_residue.lean | cfb51a8f04a38c24e57aa4b5398abf920e819615 | S5 raw reciprocity: radial loop integral equals two-pi-i times the residue sum (proof) |
| Theorems/Thm_Complex_exists_hasDerivAt_of_starConvex.lean | eae4bb03ff9c08b86c454f9075714b06baafbeea | S5 raw reciprocity: existence of a holomorphic primitive on a star-convex domain (theorem wrapper) |
| P2M/Sol/S_Complex_exists_hasDerivAt_of_starConvex.lean | c00c9229974f7bed8c96d1273a07ca57e17774c7 | S5 raw reciprocity: existence of a holomorphic primitive on a star-convex domain (proof) |
| Theorems/Thm_AlgebraicCurve_CellDissection_kirchhoff_and_jump_formula_of_arc_values.lean | 1daa6ee0fead022b605c4996d3d4f4196b67ac1a | S5 raw reciprocity: Kirchhoff and jump formula from prescribed arc values (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_CellDissection_kirchhoff_and_jump_formula_of_arc_values.lean | 4c24e28f3a2983bf08e4d940bcb448bc06e7eff3 | S5 raw reciprocity: Kirchhoff and jump formula from prescribed arc values (proof) |
| Theorems/Thm_Complex_integral_radial_loop_eq_two_mul_I_mul_setIntegral.lean | 50fb7dba26942e14090edf6c51f23b6d91f8a02d | S5 raw reciprocity: radial loop integral as twice-i times the radial set integral (theorem wrapper) |
| P2M/Sol/S_Complex_integral_radial_loop_eq_two_mul_I_mul_setIntegral.lean | 18019b5d80c7d3edd0e55e5bd469c1b324e96566 | S5 raw reciprocity: radial loop integral as twice-i times the radial set integral (proof) |

## 54. File-level pins for the exact paired-cell principal-divisor dependency (§6.77)

Both entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_hasPrincipalDivisors_of_transcendental.lean | fe0a745c795c0c9dc87c63898e0f54d4e5be0cee | Exact principal-divisor existence theorem for a transcendental element (wrapper) |
| P2M/Sol/S_AlgebraicCurve_hasPrincipalDivisors_of_transcendental.lean | 60f2531824c2d05c203acdb4d5fa138f0d3e4362 | Exact principal-divisor existence proof for a transcendental element |

## 55. File-level Mathlib pins for S5 PID, dual-basis, determinant and quotient-cardinality dependencies (§6.79)

Repository: `leanprover-community/mathlib4`  
Commit: `db584cd6d46c92f209a44c0f1c829460d327499d`  
This is a separate source record from the 2,432-file external FLT tree. The 85 additions below are direct-import and selected PID/Noetherian/Smith-normal-form support modules for the already-pinned 21-file Mathlib core set.

| Mathlib source file | Blob SHA | Role |
|---|---|---|
| Mathlib/LinearAlgebra/Dimension/StrongRankCondition.lean | 142d9b679805fad09776456ea850699c0edfa534 | Direct import of FreeModule.PID: basis cardinality and strong rank condition |
| Mathlib/LinearAlgebra/FreeModule/Basic.lean | 5bfdafe4fd012b226d9bf9a44d851dcd98a87fe5 | Direct import of FreeModule.PID: construction of Module.Free from a basis |
| Mathlib/LinearAlgebra/FreeModule/Finite/Quotient.lean | 1a48ef0b595772bdd88112d9cb81979db94ec102 | Direct import of CardQuotient/IdealQuotient: full-rank quotient decomposition by Smith coefficients |
| Mathlib/Data/Int/Associated.lean | e5e2b20ca58523cad386e5298273e9d609eafa5a | Direct import of CardQuotient: associated integers and absolute-value classification |
| Mathlib/Data/Int/NatAbs.lean | 79682208c1934122fe3ab119768d8fad65bd16ef | Direct import of CardQuotient: integer natural-absolute-value homomorphism |
| Mathlib/LinearAlgebra/BilinearMap.lean | 3e8b3394998a39376747a3ab7fd6465dbad8a229 | Direct import of Dual.Defs: bilinear maps and dual pairing constructions |
| Mathlib/LinearAlgebra/Span/Defs.lean | 451ec1d3bdfbcfdcab853f49996c26555403f0b4 | Direct import of Dual.Defs and DivisionRing linear-map support: module spans |
| Mathlib/Tactic/CrossRefAttribute.lean | 699b1acad9a119ad6e11905a1336ebe2f4ad5c9a | Direct import of Dual.Defs: declaration cross-reference infrastructure |
| Mathlib/Algebra/Module/LinearMap/DivisionRing.lean | 93715bcffc1caeb3e6f1a683dc7b8ff3877442a4 | Direct import of Dual.Lemmas: linear maps to a division ring |
| Mathlib/LinearAlgebra/Basis/Basic.lean | b0fa1439a882d2dfc0e300b12ebc13c06c8f137d | Direct import of Dual.Lemmas and Matrix.ToLin: basis representation and coordinates |
| Mathlib/LinearAlgebra/Dimension/ErdosKaplansky.lean | defc91af3f6d26439c0cc2ce4476608b5dc454dc | Direct import of Dual.Lemmas: cardinality/rank results for dual spaces |
| Mathlib/LinearAlgebra/Dual/Basis.lean | e53f0baea62686945bb8057ed40067dcb48978f1 | Direct import of Dual.Lemmas: explicit dual basis and dual-basis coordinate evaluation |
| Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean | 6c25b2c94354e59763d4c687223144db9a5f66c2 | Direct import of Dual.Lemmas: finite-dimensional quotient and rank identities |
| Mathlib/LinearAlgebra/FreeModule/Finite/Basic.lean | f8947cfa58ba7ba62ec2998db19067637c14467a | Direct import of Dual.Lemmas: Module.Finite.of_basis |
| Mathlib/LinearAlgebra/FreeModule/StrongRankCondition.lean | 6d6e235b90102714d0103dfadb5cdcfcc5f8eff6 | Direct import of Dual.Lemmas: finite-type modules over strong-rank-condition rings |
| Mathlib/LinearAlgebra/Matrix/InvariantBasisNumber.lean | ff223f9dc9ef872315d63eca26078ac9b89240fe | Direct import of Dual.Lemmas: invariant basis number and matrix rank condition |
| Mathlib/LinearAlgebra/Projection.lean | 04b8f4e112f5df907f3106c950b0af3ac212f2a9 | Direct import of Dual.Lemmas: projective complements and module projections |
| Mathlib/LinearAlgebra/SesquilinearForm/Basic.lean | e7b501403596c6aee084ffe263f1854c17d28816 | Direct import of Dual.Lemmas: orthogonality and sesquilinear-form infrastructure |
| Mathlib/RingTheory/Finiteness/Projective.lean | 7e2bf92a9b53028f1979bba7e4169c07a922f06c | Direct import of Dual.Lemmas: finite projective module splitting |
| Mathlib/RingTheory/LocalRing/Basic.lean | 63430eac95cd99d02c6b061eaf783ec0650aa587 | Direct import of Dual.Lemmas: local-ring unit/nonunit criteria |
| Mathlib/RingTheory/TensorProduct/Maps.lean | ddf98d68e24918292c73d26e49562830d51bde37 | Direct import of Dual.Lemmas: tensor-product linear and algebra maps |
| Mathlib/Algebra/Algebra/Subalgebra/Tower.lean | 1a2d94599704424901da21bd4cf5fb922e87d2b8 | Direct import of Matrix.ToLin: algebra towers and scalar restriction |
| Mathlib/Algebra/Module/Projective.lean | c6bd0bb04be016d8db64242a4c6175242c72a927 | Direct import of Matrix.ToLin and InvariantBasisNumber: projective module lifting |
| Mathlib/Data/Finite/Sum.lean | 674e91adacfcb60d6a63257caaee13c7a199b8b3 | Direct import of Matrix.ToLin: finite sum indexing |
| Mathlib/Data/Matrix/Block.lean | 6da760144a3f2bd0704ae4c904c7cd1d9fdac6f7 | Direct import of Matrix.ToLin and Matrix.Determinant.Basic: block matrix operations |
| Mathlib/LinearAlgebra/Basis/Fin.lean | 1320a0a72144a37d2d864400a03117402555f008 | Direct import of Matrix.ToLin: finite-index basis constructions |
| Mathlib/LinearAlgebra/Basis/Prod.lean | 03595d952427d429b9f88849ea9f6b749b119e7a | Direct import of Matrix.ToLin: product bases and free-module products |
| Mathlib/LinearAlgebra/Basis/SMul.lean | d48b6c6be61b074c80d5bd44aee7e47a179833cb | Direct import of Matrix.ToLin: scalar actions on bases |
| Mathlib/LinearAlgebra/Matrix/Notation.lean | 0508d8071067df2d1a5c168f9a4a09e7c0e23e3e | Direct import of Matrix.ToLin/Matrix.Determinant.Basic: finite matrix notation and row/column operations |
| Mathlib/LinearAlgebra/Matrix/StdBasis.lean | a43a5810ca8761121591fc8ed1dda42887a564e2 | Direct import of Matrix.ToLin and FreeModule.Finite.Basic: standard matrix bases |
| Mathlib/RingTheory/AlgebraTower.lean | 115298b1016d527450806833b24e6a0b8f4b9052 | Direct import of Matrix.ToLin: finite scalar-tower basis extension |
| Mathlib/RingTheory/Ideal/Span.lean | ab0d0df7f1a1c29ec6eb9588a3cc0cf2efdfde2a | Direct import of Matrix.ToLin: ideal span and principal-ideal support |
| Mathlib/LinearAlgebra/Basis/Submodule.lean | 9675e3ef19ff73031699ff9ffdf5882a1fc3e531 | Direct import of Matrix.Basis/StrongRankCondition: bases of submodules |
| Mathlib/LinearAlgebra/Matrix/Reindex.lean | 4a4a01fbfa0961c47eb577f3346f7994cb240623 | Direct import of Matrix.Basis/Determinant: reindexing finite matrices |
| Mathlib/GroupTheory/GroupAction/Ring.lean | 7c2610e440e2b068ecd4b2d979ff416835b60e66 | Direct import of Matrix.Basis: ring actions and scalar towers |
| Mathlib/LinearAlgebra/GeneralLinearGroup/Basic.lean | 987a5336156c21d534573c452dbc347d2d311ad0 | Direct import of Determinant: the general linear group as linear equivalences |
| Mathlib/LinearAlgebra/Matrix/Dual.lean | 7cca7027e5c97ee325b61c37db59eebb0ea46f34 | Direct import of Determinant: transpose corresponds to the dual linear map |
| Mathlib/LinearAlgebra/Matrix/NonsingularInverse.lean | b3ea61392d1cea6611deddfcf2c1da7938f3d9e6 | Direct import of Determinant: invertibility and determinant nonvanishing |
| Mathlib/LinearAlgebra/Matrix/ToLinearEquiv.lean | 5aa01b1e6aa10ffbcfef920a8e58e61035f844ca | Direct import of Determinant: matrix representations as linear equivalences |
| Mathlib/RingTheory/Finiteness/Cardinality.lean | a97a315cef6e9055272ae4d471293eafb952cf80 | Direct import of Determinant/Dual.Lemmas: finite module presentations and cardinality |
| Mathlib/Tactic/FieldSimp.lean | 9622a688c192e987bac24cf48545b909fdae00b2 | Direct import of Determinant: field-simplification tactic and lemmas |
| Mathlib/LinearAlgebra/GeneralLinearGroup/AlgEquiv.lean | 27ba036b5d0b8884e9eb3f9eee28c9adc27b8cb1 | Direct import of Determinant: algebra equivalences of endomorphism groups |
| Mathlib/RingTheory/SimpleRing/Matrix.lean | a2aa2796f017165a5a2d27a0688c57a396e98052 | Direct import of Determinant: simple matrix-ring theory |
| Mathlib/Data/Matrix/Basic.lean | 54f5e239dbde0d05d623dbc76a89b45501379fe4 | Direct import of Matrix.Determinant.Basic: matrix ring and linear structure |
| Mathlib/LinearAlgebra/Matrix/RowCol.lean | 8d46f17c0fda13907cf636579784081b0a32c20f | Direct import of Matrix.Determinant.Basic: row/column operations |
| Mathlib/GroupTheory/Perm/Fin.lean | e2582a29d62569d765f5f5e5daa0426b8d8e41cb | Direct import of Matrix.Determinant.Basic: finite permutation determinant support |
| Mathlib/LinearAlgebra/Alternating/Basic.lean | fb400ee7e5888328effef2d282b3dfe18371253a | Direct import of Matrix.Determinant.Basic: alternating multilinear maps |
| Mathlib/LinearAlgebra/Matrix/SemiringInverse.lean | c88a6e455f8181c62bf5c3ae687296380b9eee4e | Direct import of Matrix.Determinant.Basic: determinant and semiring inverse calculus |
| Mathlib/Data/Matrix/Basis.lean | 4cf260f92e83013775b08ac444af2e685252df62 | Direct import of Matrix.StdBasis: coordinate single-entry matrix basis |
| Mathlib/LinearAlgebra/Quotient/Pi.lean | d1a9e16241f2050002e1afb275487d5b275f6dbf | Direct import of FreeModule.Finite.Quotient: quotient of finite products of modules |
| Mathlib/RingTheory/Noetherian/Orzech.lean | eb3f64234d857f965f10ee268d20fe99a4c25462 | Noetherian/Orzech support: injective surjective endomorphisms on Noetherian modules |
| Mathlib/RingTheory/OrzechProperty.lean | facc0d1a7bd74db9236f89d9e20dd3b91e1b2c31 | Noetherian/Orzech support: finite-ring and module endomorphism property |
| Mathlib/RingTheory/PrincipalIdealDomain.lean | a3857b75db71ae803869bcad1c43908f6b47c900 | PID support: principal ideals, Euclidean-domain instances and Noetherian ring structure |
| Mathlib/LinearAlgebra/Dimension/FreeAndStrongRankCondition.lean | 5ea999facd4c73517dd9ab3fb50ea445d3a50789 | Dimension/free-module support for strong rank condition |
| Mathlib/LinearAlgebra/Basis/Defs.lean | 4428deb1f33dff65f8ebb359dbea82dd56e9a4d6 | Basis definition and basis-to-finsupp equivalence |
| Mathlib/LinearAlgebra/LinearIndependent/Defs.lean | 7aa2a50b4add8f54e839dd5b18624e7512ba7339 | Linear-independence definitions used in basis and rank arguments |
| Mathlib/LinearAlgebra/LinearIndependent/Lemmas.lean | 300b8a01f365c20c1d95eeb9275d120c19479c10 | Linear-independence and dual-space lemmas |
| Mathlib/LinearAlgebra/Dimension/Basic.lean | f6e875d4f717fc1b201b07a83b8e65ecf9963863 | Module rank and finite-dimensional basis cardinality |
| Mathlib/LinearAlgebra/Dimension/DivisionRing.lean | 2e6f917a2ce024df6575ccb3b68377ab31bd0f1e | Division-ring dimension and rank-nullity support |
| Mathlib/RingTheory/FiniteType.lean | 1ba1ee31b366013dd88b2f93382762a8c07d8f9c | Finite-type algebra support beneath strong rank condition |
| Mathlib/Algebra/Algebra/Defs.lean | ed95babadabe6225b79e535044f186a338044184 | Algebra and scalar-map definitions used by free modules |
| Mathlib/LinearAlgebra/Dimension/Finrank.lean | 9d3c800da753634e2b5913731996053678b8e879 | Finite rank and rank/finrank conversion |
| Mathlib/RingTheory/Noetherian/Basic.lean | e2457ce2c3363d29576ca8202ace38adf5e8ae9a | Noetherian module foundations and finite-generation criteria |
| Mathlib/RingTheory/Noetherian/UniqueFactorizationDomain.lean | feb875a2bc7d6890a45dfdfb3946dd220fb2ccb8 | Noetherian UFD and well-founded divisibility support |
| Mathlib/RingTheory/Ideal/Nonunits.lean | 0c2acbd0278c37fae6b6055c878fe169064a5534 | Ideal nonunit characterization for principal-ideal support |
| Mathlib/RingTheory/Ideal/Prod.lean | 97eda3d056ea003db1ccff0eedad31d659d191f7 | Product ideals used by Noetherian and PID proofs |
| Mathlib/Algebra/EuclideanDomain/Basic.lean | 1af3e541f14667ef4f25cdc7925c6bdc001fa0de | Euclidean-domain divisibility and quotient/remainder support |
| Mathlib/Algebra/EuclideanDomain/Field.lean | 4d0ea217367aacaf0b2d021fd95888be25a877fd | Field instances for Euclidean domains |
| Mathlib/Algebra/GCDMonoid/Finset.lean | 2307eea5f10e0757f205b29aece1869f0c25a8de | Finite gcd/lcm support for PID constructions |
| Mathlib/LinearAlgebra/InvariantBasisNumber.lean | 61512f8a35ca17ddf3cab6a51e544fc574d96ff1 | Strong rank and invariant basis number from Orzech/Noetherian/PID properties |
| Mathlib/LinearAlgebra/Dimension/Subsingleton.lean | 06d50a8fb21c56d004f5fb16f43f5929efa3d93c | Zero-rank and subsingleton dimension facts |
| Mathlib/Algebra/GroupWithZero/Associated.lean | e3ffb429a6396f51b63cab9570d1fac18069e5bf | Associated elements and unit-equivalence facts |
| Mathlib/LinearAlgebra/Dimension/Constructions.lean | b3f30440e9fa016ac167564f92d2ea54ec34fe5f | Rank and finrank of submodules and quotients |
| Mathlib/RingTheory/Noetherian/Defs.lean | 2349fb89d4b146497401ef10a2126c7e8eda3813 | Noetherian module definition and submodule finite-generation criterion |
| Mathlib/RingTheory/UniqueFactorizationDomain/Ideal.lean | 7cfc828023914cb23efba911c800ddd2d34e4916 | Unique-factorization-domain ideal divisibility foundation |
| Mathlib/RingTheory/Finiteness/Finsupp.lean | 2082f82178c711a4aabc4a01331396354047f1ad | Finite-generation and finiteness of modules via Finsupp maps |
| Mathlib/RingTheory/Finiteness/Basic.lean | 3f21935a1d41da0598e44635bc1af8a167dc5017 | Finite-generation basics for modules |
| Mathlib/Algebra/Order/SuccPred/PartialSups.lean | be021e32a91bc270d3f66e46642e2888ca345917 | Partial-supremum order support used in Noetherian/Orzech proofs |
| Mathlib/Algebra/Module/Submodule/IterateMapComap.lean | 669f714ed2679d437ecf959072fefe06561f872f | Iterated map/comap criterion used by Noetherian/Orzech |
| Mathlib/Order/PartialSups.lean | a0efb70ce9a1f01f2a86e63eb3b86a5dafec0762 | Partial-supremum order lemma used in the Noetherian/Orzech property |
| Mathlib/Algebra/Module/TransferInstance.lean | 11c1737f4af53367103ab963ad2faed7cd79ea78 | Transfer of module/projective instances along equivalences |
| Mathlib/RingTheory/Ideal/Quotient/Basic.lean | cf606703c0e42ecc621a9fb70588c2e6741c8ba0 | Ideal quotient foundations in the invariant-basis-number path |
| Mathlib/LinearAlgebra/Finsupp/Pi.lean | e7b6192a1346f11ae3cbb32d5cdf0e2db90935f2 | Finsupp/Pi module structure used by invariant basis number |
| Mathlib/LinearAlgebra/Quotient/Basic.lean | d7616ee73dc6c99e9539f8ea2f8ad2b1e4f71729 | Quotient module and linear equivalence foundations |
| Mathlib/LinearAlgebra/Matrix/Adjugate.lean | 6f4e185c30b71c0456eedc2ce671df792c615797 | Matrix adjugate identities underpinning nonsingular inverse/determinant support |

## 56. File-level pins for S5 component-group and Eisenstein numerator dependencies (§6.80)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_natCard_componentGroup_eq_eisensteinNumerator.lean | ee074d348262bdbd22b6cd4738985bfe72c8cf00 | S5 modular component group: component-group cardinality from Kirchhoff count and Eisenstein numerator (theorem wrapper) |
| P2M/Sol/S_ModularCurve_natCard_componentGroup_eq_eisensteinNumerator.lean | f3dda7a9699f13861d25086d47190ec799e57689 | S5 modular component group: component-group cardinality from Kirchhoff count and Eisenstein numerator (proof) |
| Theorems/Thm_ModularCurve_kirchhoffCount_eq_eisensteinNumerator_of_massFormula.lean | c94d93d108123ecc326874b97546008c7365fc51 | S5 modular component group: Kirchhoff count under the width-mass formula (theorem wrapper) |
| P2M/Sol/S_ModularCurve_kirchhoffCount_eq_eisensteinNumerator_of_massFormula.lean | be4f2231b8973508acca487e55ef538d87c08447 | S5 modular component group: Kirchhoff count under the width-mass formula (proof) |

## 57. File-level source pins for S5 overlap and relative-group-law dependencies (§6.81)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_comp_mul_eq_mul_comp_of_comp_one_eq_one_of_abelianSchemePropertyBundle.lean | c3ea6eac04bd2113129fcadd74694e729a80d39b | S5 relative group-law overlap: scheme-hom composition respects multiplication when it preserves the identity (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_comp_mul_eq_mul_comp_of_comp_one_eq_one_of_abelianSchemePropertyBundle.lean | 87943d8f933e7271bcf4d6e9633d4732fa190cf8 | S5 relative group-law overlap: scheme-hom composition respects multiplication when it preserves the identity (proof) |
| Theorems/Thm_GoodReductionJacobian_exists_relativeGroupLaw_one_eq_of_forall_exists_away.lean | da9748e9915703a4dfd4cabb95a70e4be4ee4252 | S5 relative group-law overlap: glue locally defined relative group laws with prescribed identity (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_exists_relativeGroupLaw_one_eq_of_forall_exists_away.lean | 1e6cd01ab39955868487196cef381e43848e947f | S5 relative group-law overlap: glue locally defined relative group laws with prescribed identity (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_eq_of_one_eq_of_abelianSchemePropertyBundle.lean | a6f7fbcdf32c71bbc3478240e79ec537930750a1 | S5 relative group-law overlap: relative group laws are equal when their identity sections agree (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_eq_of_one_eq_of_abelianSchemePropertyBundle.lean | af1760ae58d85e0dd73aef3162c739890ca81eb5 | S5 relative group-law overlap: relative group laws are equal when their identity sections agree (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_comp_eq_of_isOpenImmersion_of_abelianSchemePropertyBundle.lean | 2182cbdbc73b32d96ca2ee8472f6dc70ebd74c17 | S5 relative group-law overlap: extend a compatible morphism from an open immersion (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_comp_eq_of_isOpenImmersion_of_abelianSchemePropertyBundle.lean | 1b021a7bc48d2448d128380da9e1456f21308f44 | S5 relative group-law overlap: extend a compatible morphism from an open immersion (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_eq_snd_comp_of_comp_eq_const_of_isProper.lean | 86356acde5a88275463a0501797ba3a6d2e902b0 | S5 relative group-law overlap: factor a morphism through the second pullback projection under properness (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_eq_snd_comp_of_comp_eq_const_of_isProper.lean | 4cd1da35db3a9604629b3070e4a6c49fe6808f7f | S5 relative group-law overlap: factor a morphism through the second pullback projection under properness (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_isOpenImmersion_geometricallyConnected_range_eq_connectedComponent.lean | f49c330c90aa4df31452c4b152e3efceb802cca9 | S5 relative group-law overlap: construct the geometrically connected component subgroup as an open immersion (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_isOpenImmersion_geometricallyConnected_range_eq_connectedComponent.lean | 756bb8bfa529d7012499079df01c0430b89fd98b | S5 relative group-law overlap: construct the geometrically connected component subgroup as an open immersion (proof) |
| Theorems/Thm_GoodReductionJacobian_AbelianSchemePropertyBundle_baseChange_of_field.lean | 7615158418e0ee8a395c2a13a0b2317399c90f4d | S5 relative group-law overlap: base change of an abelian-scheme property bundle along a field extension (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_AbelianSchemePropertyBundle_baseChange_of_field.lean | bce61b26b12840e2598d30021684c8739e6602a6 | S5 relative group-law overlap: base change of an abelian-scheme property bundle along a field extension (proof) |
| Theorems/Thm_GoodReductionJacobian_abelianSchemePropertyBundle_fibreStr.lean | 75e2ebbbb119ed2fdbfd8cec8fea03e80cc48310 | S5 relative group-law overlap: identify the abelian-scheme property bundle on a fibre (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_abelianSchemePropertyBundle_fibreStr.lean | 08e30402494ec04ba6b8ff39f56675abf4b29c20 | S5 relative group-law overlap: identify the abelian-scheme property bundle on a fibre (proof) |
| Theorems/Thm_GoodReductionJacobian_AbelianSchemePropertyBundle_geometricallyIntegral.lean | e50865fccc9f7bcab228c2616d4aec073c4a9094 | S5 relative group-law overlap: geometric integrality of an abelian-scheme property bundle (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_AbelianSchemePropertyBundle_geometricallyIntegral.lean | 32e82f786470b3f66873c4db8b8b2a02f3de4b7a | S5 relative group-law overlap: geometric integrality of an abelian-scheme property bundle (proof) |
| Theorems/Thm_AlgebraicGeometry_mem_of_isSeparated_of_forall_smoothProperCurve_opens_mem.lean | 5c0694258d9922c616b8ac4d80db8bb1ddb949c8 | S5 relative group-law overlap: membership in a separated scheme from smooth proper curve opens (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_mem_of_isSeparated_of_forall_smoothProperCurve_opens_mem.lean | ad88080a82389cad0c80622072005419651c77e1 | S5 relative group-law overlap: membership in a separated scheme from smooth proper curve opens (proof) |
| Theorems/Thm_AlgebraicGeometry_isIntegral_of_isLocallyNoetherian_of_connectedSpace_of_forall_isDomain_stalk.lean | 54fd12bb33f7de3f8aa0131434c1a8acedc5719a | S5 relative group-law overlap: integrality from connectedness and domain stalks (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_isIntegral_of_isLocallyNoetherian_of_connectedSpace_of_forall_isDomain_stalk.lean | 314838c33a899c6eb93b1026307ae49ab70f1dff | S5 relative group-law overlap: integrality from connectedness and domain stalks (proof) |
| Theorems/Thm_AlgebraicGeometry_Smooth_isRegularLocalRing_stalk.lean | a97bb224b105f37c049bbdda9dd4a8dee58fd708 | S5 smooth/Henselian foundation: regularity of the local ring at a smooth stalk (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Smooth_isRegularLocalRing_stalk.lean | 820a0c420f991585a4073784dfbcbf44bbca4533 | S5 smooth/Henselian foundation: regularity of the local ring at a smooth stalk (proof) |
| Theorems/Thm_IsRegularLocalRing_isDomain.lean | bbecd9ef87461700ade82d4bda16003f21bf4be6 | S5 regular-local foundation: a regular local ring is a domain (wrapper) |
| P2M/Sol/S_IsRegularLocalRing_isDomain.lean | 5060784191b53dd6e21234e748958f2342024be8 | S5 regular-local foundation: a regular local ring is a domain (proof) |
| Theorems/Thm_AlgebraicGeometry_geometricallyIntegral_of_isAlgClosed.lean | 10a7b2d503a59cd6755a3199a89c308f04b1b24e | S5 geometric integrality foundation over an algebraically closed field (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_geometricallyIntegral_of_isAlgClosed.lean | a46eb032aa59a634f450cd5692e7e05c3cdad6ec | S5 geometric integrality foundation over an algebraically closed field (proof) |
| Theorems/Thm_AlgebraicGeometry_GeometricallyIrreducible_geometricallyConnected.lean | 7c0cc225ae74eb6015f6ec0b69402ea5a1e21652 | S5 geometric connectedness from geometric irreducibility (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_GeometricallyIrreducible_geometricallyConnected.lean | 79bfce8e0c38947a4598606ea8f9e22281b66082 | S5 geometric connectedness from geometric irreducibility (proof) |
| Theorems/Thm_AlgebraicGeometry_GeometricallyConnected_descendsAlong_surjective.lean | e044a6b33e275f4d6654e851ef2fd05594a3b7aa | S5 geometric connectedness descends along a surjective morphism (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_GeometricallyConnected_descendsAlong_surjective.lean | b7fc9ba9ee8d8ce919b885986047a99a769dc7ee | S5 geometric connectedness descends along a surjective morphism (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_appTop_of_universallyClosed_of_geometricallyReduced_of_geometricallyConnected.lean | e1d7cb8ceb252c720e36e232185674a9175abb04 | S5 scheme-map bijectivity foundation from properness and geometric fibres (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_appTop_of_universallyClosed_of_geometricallyReduced_of_geometricallyConnected.lean | 2c3c8608c5e00369fc54d211d8b748b074962fb7 | S5 scheme-map bijectivity foundation from properness and geometric fibres (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_app_of_isProper_of_flat_of_forall_bijective_appTop_fiberToSpecResidueField.lean | c5447e18865ad84704d1fc9123f4658a4e17c9e8 | S5 scheme-map bijectivity foundation from proper flat fibres (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_app_of_isProper_of_flat_of_forall_bijective_appTop_fiberToSpecResidueField.lean | f13b35efd95c89e0b635344733b1bf5e0c95bd50 | S5 scheme-map bijectivity foundation from proper flat fibres (proof) |

## 58. File-level source pins for S5 overlap, regular-local and proper-flat fibre dependencies (§6.82)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_opens_diagonal_difference_extension_of_forall_ringKrullDim_le_one.lean | 04dfc985c70f17f397d01370cfaa0c6ca0bc6c4c | S5 overlap dependency: extend relative group law across the diagonal under local Krull-dimension bounds (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_opens_diagonal_difference_extension_of_forall_ringKrullDim_le_one.lean | e6b20e022efa5bb2ccc1040228b7cb86bc780187 | S5 overlap dependency: extend relative group law across the diagonal under local Krull-dimension bounds (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_extension_of_diagonal_difference_extension_of_dense.lean | 8db7326fee1a6a5cfc8d94e1dc18c3287636e665 | S5 overlap dependency: extend relative group law from dense diagonal-difference data (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_extension_of_diagonal_difference_extension_of_dense.lean | 107d4fffe7ce9c55e6974e19df97d60dd08be73a | S5 overlap dependency: extend relative group law from dense diagonal-difference data (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_PartialMap_mem_domain_toRationalMap_of_valuationRing_stalk.lean | f20bf38c8e996de9bcb77ab1100d5efede73afa5 | S5 overlap dependency: extend a partial map at a valuation-ring stalk to a rational map (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_PartialMap_mem_domain_toRationalMap_of_valuationRing_stalk.lean | bdf5afa298049eed9c8fec0be6b298e1624a93dc | S5 overlap dependency: extend a partial map at a valuation-ring stalk to a rational map (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_appTop_pullback_snd_of_bijective_appTop.lean | daf69e6bd49c17c15101a5209f74f1044509e1ad | S5 proper pullback dependency: bijectivity of the second projection on global sections (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_appTop_pullback_snd_of_bijective_appTop.lean | 7c3de33fc259a0e120ff95cca0602460148fd4f2 | S5 proper pullback dependency: bijectivity of the second projection on global sections (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_isOpenImmersion_irreducibleSpace_range_eq_connectedComponent_finiteIndex.lean | ddb82909c0baf4553a3e77663b0f95787cdee97d | S5 component subgroup dependency: finite-index irreducible-component subgroup as an open immersion (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_isOpenImmersion_irreducibleSpace_range_eq_connectedComponent_finiteIndex.lean | 6db04898e3b97021bdf190b36973058bb82a4e4b | S5 component subgroup dependency: finite-index irreducible-component subgroup as an open immersion (proof) |
| Theorems/Thm_AlgebraicGeometry_GeometricallyIrreducible_of_irreducibleSpace_of_isAlgClosed.lean | a86bb74209cadecddc9cd8962a4136d8765515df | S5 geometric-fibre dependency: geometric irreducibility over an algebraically closed field (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_GeometricallyIrreducible_of_irreducibleSpace_of_isAlgClosed.lean | b16b74a8ae92561dc285f20884ad4858f11f5ad8 | S5 geometric-fibre dependency: geometric irreducibility over an algebraically closed field (proof) |
| Theorems/Thm_Ideal_exists_isPrime_le_and_le_and_ringKrullDim_quotient_eq_one.lean | 781333faf80c5dbd666487c95475b213d2d8d038 | S5 associated-prime dependency: prime ideal between two nested ideals with one-dimensional quotient (wrapper) |
| P2M/Sol/S_Ideal_exists_isPrime_le_and_le_and_ringKrullDim_quotient_eq_one.lean | 690a868bf566cae3b65584c859fbe2072eee149a | S5 associated-prime dependency: prime ideal between two nested ideals with one-dimensional quotient (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_smoothProperCurve_opens_hom_comp_eq_of_ringKrullDim_eq_one.lean | c971284db4f9ef993ec1044414c726f0b87f16d0 | S5 smooth proper curve dependency: produce an open smooth-proper curve from a one-dimensional ring (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_smoothProperCurve_opens_hom_comp_eq_of_ringKrullDim_eq_one.lean | c846c8ea9b5489354ebcc68934bbe9581ccb7d0d | S5 smooth proper curve dependency: produce an open smooth-proper curve from a one-dimensional ring (proof) |
| Theorems/Thm_isRegularLocalRing_localization_atPrime_of_isStandardSmooth.lean | 4cccc07d54a625da158fd60af6fa13f7469f1cd1 | S5 standard-smooth dependency: regularity of a localization at a prime (wrapper) |
| P2M/Sol/S_isRegularLocalRing_localization_atPrime_of_isStandardSmooth.lean | cf606248a8a0b6fbf3102209d44ab5bd18a01659 | S5 standard-smooth dependency: regularity of a localization at a prime (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_appTop_of_isProper_of_flat_of_locallyOfFinitePresentation_of_isLocalRing.lean | 6285cfd0216b104f359b430b733e4a6c75c2025e | S5 proper-flat dependency: bijectivity on global sections over a local base (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_appTop_of_isProper_of_flat_of_locallyOfFinitePresentation_of_isLocalRing.lean | b506f16ed25225960b0d9adbebbacab55eeca806 | S5 proper-flat dependency: bijectivity on global sections over a local base (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_appTop_pullback_snd_of_bijective_appTop_fiberToSpecResidueField.lean | 2ae0bca8c6e80abe75875880bb6fad7a942d5d7e | S5 proper-flat dependency: transfer fibrewise bijectivity to the base change pullback (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_appTop_pullback_snd_of_bijective_appTop_fiberToSpecResidueField.lean | 1d390020b5ea9b3c8d61f510f5b4a63942801209 | S5 proper-flat dependency: transfer fibrewise bijectivity to the base change pullback (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_appTop_of_forall_isMaximal.lean | a0a2d1b47dd87e416450175eda7b8af3a1b9de5e | S5 proper-flat dependency: bijectivity when all maximal local fibres are bijective (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_appTop_of_forall_isMaximal.lean | 3718588a8cb3722b629026e6f397c19aaaf8d2b2 | S5 proper-flat dependency: bijectivity when all maximal local fibres are bijective (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_app_of_forall_isAffineOpen.lean | 3fe6f9efe315ed78b7194f747d774c433042e50d | S5 proper-flat dependency: bijectivity checked on affine opens (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_app_of_forall_isAffineOpen.lean | 676f557aed7cada088158b25d49f72a05b1225b5 | S5 proper-flat dependency: bijectivity checked on affine opens (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_app_of_bijective_appTop_morphismRestrict.lean | f0419a52ec6d88dc821bffb984e0c4c8d5e7504b | S5 proper-flat dependency: recover affine-scheme map bijectivity from restricted global sections (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_app_of_bijective_appTop_morphismRestrict.lean | 42904272b1f33eeba1668894fbe615a2ad2db5ea | S5 proper-flat dependency: recover affine-scheme map bijectivity from restricted global sections (proof) |

## 59. File-level source pins for S5 curve-model, associated-prime and standard-smooth regular-local dependencies (§6.83)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_isGreatest_opens_difference_extension_of_dense.lean | 04afc2416c181bf702f7f4a1421ca93ff6a9add0 | S5 overlap dependency: greatest open diagonal-difference extension on a dense locus (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_isGreatest_opens_difference_extension_of_dense.lean | 5549e3e658d61a3b130e8529ed010ce510716a6e | S5 overlap dependency: greatest open diagonal-difference extension on a dense locus (proof) |
| Theorems/Thm_AlgebraCurve_CurveModel_nonempty_of_perfectField.lean | 19be07db891505f59b9d7343c0e00ee57dddaf0c | S5 curve-model dependency: nonemptiness of a curve model over a perfect field (wrapper) |
| P2M/Sol/S_AlgebraCurve_CurveModel_nonempty_of_perfectField.lean | 8f3bac994189efdc6ce7fbc67ced664b7dbe9337 | S5 curve-model dependency: nonemptiness of a curve model over a perfect field (proof) |
| Theorems/Thm_AlgebraicCurve_CurveModel_isProper_smooth_places_affineCover_glued.lean | b8299d7e463706c99f54f0ed7ad8db765da7f941 | S5 curve-model dependency: proper smooth curve model from place affine cover gluing (wrapper) |
| P2M/Sol/S_AlgebraicCurve_CurveModel_isProper_smooth_places_affineCover_glued.lean | 911e7ad078b9bc85ce912cbef1235de725fc5603 | S5 curve-model dependency: proper smooth curve model from place affine cover gluing (proof) |
| Theorems/Thm_RingHom_finiteDimensional_adjoin_range_of_finite_of_forall_mem_range.lean | 24e1edc7278cf38e1f237969a7c63d72f1aacd89 | S5 curve-model dependency: finite-dimensionality of the adjoin range of a finite family (wrapper) |
| P2M/Sol/S_RingHom_finiteDimensional_adjoin_range_of_finite_of_forall_mem_range.lean | d9c41fa6e63fdc296a20ce1c1cec8862645aaa6c | S5 curve-model dependency: finite-dimensionality of the adjoin range of a finite family (proof) |
| Theorems/Thm_Ideal_exists_mem_and_mem_and_radical_span_singleton_isPrime.lean | 11f92b5784a33eca92fc8577f0c6993e1f53fb3a | S5 associated-prime dependency: prime membership in the radical of a principal ideal (wrapper) |
| P2M/Sol/S_Ideal_exists_mem_and_mem_and_radical_span_singleton_isPrime.lean | 0c680c8a857b79f02e6c10bc8340c164262f8d94 | S5 associated-prime dependency: prime membership in the radical of a principal ideal (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_eq_of_mem_irreducibleComponents_of_apply_closedPoint_mem.lean | 5e3279b4d5d82d788836ec14121675473bd0c117 | S5 component group-law dependency: equality of relative group laws on irreducible components at closed points (wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_eq_of_mem_irreducibleComponents_of_apply_closedPoint_mem.lean | fbe5892738a964867fcbc5caad1123c80f7a9ac2 | S5 component group-law dependency: equality of relative group laws on irreducible components at closed points (proof) |
| Theorems/Thm_IntermediateField_mem_adjoin_sum_mul_of_isSeparable_of_algebraicIndependent.lean | c658cc17a147fadda00d57b6b2d536dc6afd117a | S5 algebraic-independence dependency: membership in a separable simple adjoin from a sum-product relation (wrapper) |
| P2M/Sol/S_IntermediateField_mem_adjoin_sum_mul_of_isSeparable_of_algebraicIndependent.lean | 013e0ed82d1ecb0f3f0562eeeee4e78cf7570841 | S5 algebraic-independence dependency: membership in a separable simple adjoin from a sum-product relation (proof) |
| Theorems/Thm_Ideal_exists_ne_zero_and_forall_isMaximal_radical_map_isPrime.lean | fccb0cd7cbb9f94bbcafa385abc324a82d8728aa | S5 associated-prime dependency: nonzero ideal with all maximal local radicals prime (wrapper) |
| P2M/Sol/S_Ideal_exists_ne_zero_and_forall_isMaximal_radical_map_isPrime.lean | 61b0dc7bf22503fa39b2b21806ac43d6e938748d | S5 associated-prime dependency: nonzero ideal with all maximal local radicals prime (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_isReduced_subscheme_vanishingIdeal_and_le_ker.lean | 3c331c662b89ffc13cb1626b637fb27d7ca6299c | S5 component group-law dependency: reduced subscheme vanishing ideal lies in the kernel (wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_isReduced_subscheme_vanishingIdeal_and_le_ker.lean | bc77835b772075ffd6734bf3f8c2ba7e82bd8ad0 | S5 component group-law dependency: reduced subscheme vanishing ideal lies in the kernel (proof) |
| Theorems/Thm_Algebra_IsStandardSmooth_exists_isStandardSmoothOfRelativeDimension_of_field.lean | 852f84e64b128734937464d5d1459420339831c3 | S5 standard-smooth dependency: standard smooth presentation over a field (wrapper) |
| P2M/Sol/S_Algebra_IsStandardSmooth_exists_isStandardSmoothOfRelativeDimension_of_field.lean | 2045fc8905f132aba5f57ba5bc6a646c5c0e8fc4 | S5 standard-smooth dependency: standard smooth presentation over a field (proof) |
| Theorems/Thm_isRegularLocalRing_localization_atPrime_mvPolynomial.lean | 191c2ccd5220179c38a11705a7d906d38ce9aac5 | S5 standard-smooth dependency: regularity of prime localization in a multivariable polynomial ring (wrapper) |
| P2M/Sol/S_isRegularLocalRing_localization_atPrime_mvPolynomial.lean | 174dc2c70baecfafa5cbad7b4986457ebbf870aa | S5 standard-smooth dependency: regularity of prime localization in a multivariable polynomial ring (proof) |
| Theorems/Thm_isRegularLocalRing_localization_atPrime_of_etale_of_comap.lean | 4c64e9e6af1f2943ab6acd25d806523401276d45 | S5 standard-smooth dependency: regularity of an etale localization above a prime (wrapper) |
| P2M/Sol/S_isRegularLocalRing_localization_atPrime_of_etale_of_comap.lean | cbd33883a775af95415fb49832932c475c873cbc | S5 standard-smooth dependency: regularity of an etale localization above a prime (proof) |
| Theorems/Thm_MvPolynomial_exists_ne_zero_and_forall_irreducible_map_of_irreducible_map_algebraicClosure.lean | 80a17ca672b2b23c279a87afd4ad1c279c4ce7dd | S5 associated-prime dependency: nonzero polynomial preserving irreducibility under algebraic-closure specialization (wrapper) |
| P2M/Sol/S_MvPolynomial_exists_ne_zero_and_forall_irreducible_map_of_irreducible_map_algebraicClosure.lean | 81361a0e4a4463b1933b789e7501cca2d55eb621 | S5 associated-prime dependency: nonzero polynomial preserving irreducibility under algebraic-closure specialization (proof) |
| Theorems/Thm_Ideal_height_add_ringKrullDim_quotient_eq_ringKrullDim_of_finiteType.lean | 0f7ab834fc113a5b8e31c492de6f880b351134d8 | S5 associated-prime dependency: ideal height plus quotient dimension for finite-type algebras (wrapper) |
| P2M/Sol/S_Ideal_height_add_ringKrullDim_quotient_eq_ringKrullDim_of_finiteType.lean | ccb0d8fcfb64cf483d47528d2e5f5dafc3c49355 | S5 associated-prime dependency: ideal height plus quotient dimension for finite-type algebras (proof) |
| Theorems/Thm_Ideal_natCast_le_ringKrullDim_quotient_of_mem_minimalPrimes_map_of_algebraicIndependent.lean | 5c85990a643d1ccab88739f3d832602af5ef9598 | S5 associated-prime dependency: lower bound on quotient dimension from algebraic independence (wrapper) |
| P2M/Sol/S_Ideal_natCast_le_ringKrullDim_quotient_of_mem_minimalPrimes_map_of_algebraicIndependent.lean | bd57735a546901621b9fbf76a8c9cc39a22218f4 | S5 associated-prime dependency: lower bound on quotient dimension from algebraic independence (proof) |
| Theorems/Thm_Algebra_exists_monic_irreducible_map_algebraicClosure_hypersurfaceModel_of_forall_isSeparable.lean | 2a6eb95cc9a4d3e7928aa5edfaf84061ec728cb0 | S5 associated-prime dependency: monic irreducible polynomial in algebraic closure for separable finite-type extension (wrapper) |
| P2M/Sol/S_Algebra_exists_monic_irreducible_map_algebraicClosure_hypersurfaceModel_of_forall_isSeparable.lean | 74d2a9fd4d43665ae025436b22634bd4caedbce1 | S5 associated-prime dependency: monic irreducible polynomial in algebraic closure for separable finite-type extension (proof) |
| Definitions/Def_Mathlib_RingTheory_SmoothAlgebraOverFieldRegularStalks.lean | 8079c3e37d022b1ee41bbf1ee21e3a8651ae29d7 | S5 standard-smooth dependency: regular stalks of smooth algebras over a field (definition) |
| Definitions/Def_Mathlib_RingTheory_SmoothFieldFiberRegularStalksStandardSmoothReduction.lean | 61c31a698b00f78cc6e0bb142e9e297c1d77a6bf | S5 standard-smooth dependency: regular local stalks of smooth field fibres and standard-smooth reduction (definition) |
| Definitions/Def_Mathlib_RingTheory_KmfloorsFiberPolynomialRegularAscent.lean | 35f61b668bd6f230cf6699c61e9274ae4bca51d0 | S5 standard-smooth dependency: regularity ascent through the K_m-floors polynomial fibre (definition) |
| Definitions/Def_Mathlib_RingTheory_RegularLocalRingFlatLocalAscent.lean | 4da8d296eebb7932df4a08ce5744541cb38912ca | S5 standard-smooth dependency: regular-local ascent under flat local maps (definition) |

## 60. File-level source pins for S5 regular-local, separability and SubalgebraStages foundations (§6.84)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Definitions/Def_AlgebraicGeometry_RegularLocalRingQuotientNonZeroDivisorAscent.lean | 15786e4f2c3463aeffebe8421df2e794bef5f9f8 | S5 regular-local dependency: quotient ascent from a non-zero-divisor in the maximal ideal (definition) |
| Definitions/Def_Mathlib_RingTheory_RegularLocalRingQuotientRegular.lean | f0767a31dc0f9d096943f8b8237bfed69088a75a | S5 regular-local dependency: regularity and dimension formulas for regular local quotients (definition) |
| Definitions/Def_AlgebraicGeometry_RegularLocalRingRegularSequenceAscent.lean | 616c4a4c67af6fb48f18c0c18355f4699d74693a | S5 regular-local dependency: ascent along regular sequences and quotient lists (definition) |
| Theorems/Thm_Algebra_TensorProduct_isField_of_isSeparable_of_forall_isSeparable_mem_range.lean | 9bfa81d800cf9899b0a2f5da8a179a60c2632d2b | S5 separability dependency: tensor product is a field under the separability-range criterion (theorem wrapper) |
| P2M/Sol/S_Algebra_TensorProduct_isField_of_isSeparable_of_forall_isSeparable_mem_range.lean | 029d320bfb3f99931e46ec1adc8743bf94bcf3fb | S5 separability dependency: tensor product is a field under the separability-range criterion (proof) |
| Theorems/Thm_Algebra_TensorProduct_nilradical_isPrime_of_isAlgebraic_of_forall_isSeparable_mem_range.lean | de026d788abf7d443145c6508d90ccd3323875b7 | S5 separability dependency: tensor-product nilradical is prime for algebraic extensions (theorem wrapper) |
| P2M/Sol/S_Algebra_TensorProduct_nilradical_isPrime_of_isAlgebraic_of_forall_isSeparable_mem_range.lean | 3423103985c45f398da30aad1ab0452a37d8bc78 | S5 separability dependency: tensor-product nilradical is prime for algebraic extensions (proof) |
| Theorems/Thm_Polynomial_irreducible_map_map_algebraicClosure_of_separable_of_forall_isSeparable_mem_range.lean | b5a8ae4fdf3846dbc31fab98158e32e9e2eb8c79 | S5 separability dependency: preserve polynomial irreducibility under algebraic-closure specialization (theorem wrapper) |
| P2M/Sol/S_Polynomial_irreducible_map_map_algebraicClosure_of_separable_of_forall_isSeparable_mem_range.lean | bb4e16097b411d26a4de607958b65025fdc2c1a2 | S5 separability dependency: preserve polynomial irreducibility under algebraic-closure specialization (proof) |
| Definitions/Def_AlgebraicGeometry_SubalgebraStages.lean | cef35b73e8cae219d11072afd6f43bd691d1e502 | S5 proper-flat dependency: inverse system of finitely generated subalgebra stages and pullback maps (definition) |
| Theorems/Thm_AlgebraicGeometry_SubalgebraStages_nonempty_isLimit_cone.lean | 0194d19e1ec6105c2870fed60a32e9095c199710 | S5 proper-flat dependency: nonempty inverse-limit cone of subalgebra stages (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_SubalgebraStages_nonempty_isLimit_cone.lean | 47dacb88dbd5d0eca621743124254e263698c1b4 | S5 proper-flat dependency: nonempty inverse-limit cone of subalgebra stages (proof) |

## 62. File-level source pins for S5 proper-flat subalgebra, flat-localization and Proj-space dependencies (§6.85)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicGeometry_exists_fg_subalgebra_isPullback_of_isAffine_of_locallyOfFinitePresentation.lean | 912ce597105f65d1ad0e91a5c89df0081ae2a335 | S5 proper-flat dependency: finitely presented affine pullback through a finite-type subalgebra (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_fg_subalgebra_isPullback_of_isAffine_of_locallyOfFinitePresentation.lean | 530f9f78c31a59a94729106cbda9deea1a71b087 | S5 proper-flat dependency: finitely presented affine pullback through a finite-type subalgebra (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_fg_subalgebra_isPullback_of_iSup_eq_top_of_locallyOfFinitePresentation.lean | 5629e29d63abde5b20248094cde1d4e22a632e51 | S5 proper-flat dependency: finite-stage pullback when the subalgebra stages have supremum top (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_fg_subalgebra_isPullback_of_iSup_eq_top_of_locallyOfFinitePresentation.lean | 3137cf3aa658be5c097f9ceb915fdf2e3a986271 | S5 proper-flat dependency: finite-stage pullback when the subalgebra stages have supremum top (proof) |
| Theorems/Thm_AlgebraicGeometry_IsClosedImmersion_exists_fg_subalgebra_of_isClosedImmersion_pullback_map.lean | c1f4d38caf38285655543ee2922e605205895e82 | S5 proper-flat dependency: closed immersion descends to a finite subalgebra pullback (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_IsClosedImmersion_exists_fg_subalgebra_of_isClosedImmersion_pullback_map.lean | 78ebe29dd6ab469a18fef9ae48974577de9cbd65 | S5 proper-flat dependency: closed immersion descends to a finite subalgebra pullback (proof) |
| Theorems/Thm_Module_Flat_exists_fg_subalgebra_flat_tensorProduct.lean | 32afd84ebc27c353e92c0e9a9a01660a07afbefc | S5 proper-flat dependency: flatness descends to a finite subalgebra tensor-product pullback (theorem wrapper) |
| P2M/Sol/S_Module_Flat_exists_fg_subalgebra_flat_tensorProduct.lean | d75afe865b1df7aac35bfb0c0e677e1b051c8231 | S5 proper-flat dependency: flatness descends to a finite subalgebra tensor-product pullback (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_isProper_surjective_isOpenImmersion_comp_eq_of_isSeparated.lean | d3a858f60f7d10dd683c75a2016a033084632683 | S5 proper-map dependency: factor a separated proper map as a proper surjection followed by an open immersion (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_isProper_surjective_isOpenImmersion_comp_eq_of_isSeparated.lean | ff5f018955bb9b8cfd4572cd2c35e8d323a89e41 | S5 proper-map dependency: factor a separated proper map as a proper surjection followed by an open immersion (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_isProper_surjective_isOpenImmersion_comp_eq_of_isIntegral.lean | 8906ffbbcaaf924c9cec0469c553a125ff7b60a7 | S5 proper-map dependency: factor an integral proper map as a proper surjection followed by an open immersion (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_isProper_surjective_isOpenImmersion_comp_eq_of_isIntegral.lean | 33308a126ed8e588e88e54cc2e7c9f4de068fb1e | S5 proper-map dependency: factor an integral proper map as a proper surjection followed by an open immersion (proof) |
| Theorems/Thm_Module_Flat_isOpen_setOf_flat_localization_atPrime.lean | f6b5534b9e3a7a141504375ac9b1840baf686c22 | S5 flat-localization dependency: flat loci are open in the prime spectrum (theorem wrapper) |
| P2M/Sol/S_Module_Flat_isOpen_setOf_flat_localization_atPrime.lean | a48b59bfd6171e4b2071ad60652c733329434a00 | S5 flat-localization dependency: flat loci are open in the prime spectrum (proof) |
| Definitions/Def_Mathlib_Algebra_IsDirectLimit.lean | 839a8a01c60918e3990512a408231abad3e0d845 | S5 proper-flat dependency: algebraic direct-limit structure and element comparison (definition) |
| Theorems/Thm_Algebra_exists_finitePresentation_tensorProduct_algEquiv_of_isDirectLimit.lean | 3d4de1a40590172b57238e2ad5aa2fbbe4c9fd9b | S5 proper-flat dependency: finite-presentation tensor-product equivalence through an algebraic direct limit (theorem wrapper) |
| P2M/Sol/S_Algebra_exists_finitePresentation_tensorProduct_algEquiv_of_isDirectLimit.lean | 15ebe17fbc1ec37c9a527c0164cbcf915335be31 | S5 proper-flat dependency: finite-presentation tensor-product equivalence through an algebraic direct limit (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_fg_subalgebra_opens_preimage_eq_of_isCompact.lean | 292b295ccb9cef8523fad18642f477e4aad37a6f | S5 proper-flat dependency: compact-open preimage equality at a finite subalgebra stage (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_fg_subalgebra_opens_preimage_eq_of_isCompact.lean | 96f53acbd1ab391e503702054476f2d885e7dfdb | S5 proper-flat dependency: compact-open preimage equality at a finite subalgebra stage (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_fg_subalgebra_iso_pullback_of_iso_pullback_of_locallyOfFinitePresentation.lean | 127e997eee540fd5583382a5c90d82c7f7615c9d | S5 proper-flat dependency: lift an isomorphism of pullbacks to a finite subalgebra stage (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_fg_subalgebra_iso_pullback_of_iso_pullback_of_locallyOfFinitePresentation.lean | 0a48fce131138b6712edd17e4b2230e1acf78c0d | S5 proper-flat dependency: lift an isomorphism of pullbacks to a finite subalgebra stage (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_isPullback_glue_of_isPullback_of_isOpenImmersion.lean | ddca444727a7d02262b0e1618ff3931648b4b772 | S5 proper-flat dependency: glue pullback squares across an open immersion (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_isPullback_glue_of_isPullback_of_isOpenImmersion.lean | eb956658203548eea3626fcebf475f6a602e7db2 | S5 proper-flat dependency: glue pullback squares across an open immersion (proof) |
| Theorems/Thm_Subalgebra_fg_restrictScalars_and_le_of_fg.lean | ef314205545ce1052d44c62c322f7e239eb5341e | S5 proper-flat dependency: finite generation under restriction of scalars and subalgebra inclusion (theorem wrapper) |
| P2M/Sol/S_Subalgebra_fg_restrictScalars_and_le_of_fg.lean | cb240ab9bc64ea146c0b3b3ab8fdadfe2ab5ebf4 | S5 proper-flat dependency: finite generation under restriction of scalars and subalgebra inclusion (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_fg_subalgebra_isAffine_pullback_of_isAffine_pullback.lean | e3b0e2b91b890f50dab7b6ea55f0afa6f5c73b1f | S5 proper-flat dependency: preserve affine pullbacks through a finite subalgebra stage (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_fg_subalgebra_isAffine_pullback_of_isAffine_pullback.lean | 24c1a4f91385d4807ee1bec603801fc0260ff327 | S5 proper-flat dependency: preserve affine pullbacks through a finite subalgebra stage (proof) |
| Theorems/Thm_Algebra_TensorProduct_exists_fg_subalgebra_surjective_map_of_surjective_map.lean | 72ed241d9cc762414ef70d42ccd73606446643f2 | S5 proper-flat dependency: finite subalgebra stage for a surjective tensor-product map (theorem wrapper) |
| P2M/Sol/S_Algebra_TensorProduct_exists_fg_subalgebra_surjective_map_of_surjective_map.lean | 0178138662692a2e4632192f9549823be74d4d19 | S5 proper-flat dependency: finite subalgebra stage for a surjective tensor-product map (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_fg_subalgebra_hom_pullback_of_hom_pullback_of_locallyOfFinitePresentation.lean | e26167983417b0978fa0ec9effcd7df02f0098a1 | S5 proper-flat dependency: lift a pullback map to a finite subalgebra stage (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_fg_subalgebra_hom_pullback_of_hom_pullback_of_locallyOfFinitePresentation.lean | 99ba3857da24ced6bfd6d34785678784436a1916 | S5 proper-flat dependency: lift a pullback map to a finite subalgebra stage (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_fg_subalgebra_pullback_fst_comp_eq_of_locallyOfFiniteType.lean | 0a28808069c7b32f3333a03fbf50fc4e0c735f97 | S5 proper-flat dependency: preserve the first pullback projection under a finite subalgebra stage (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_fg_subalgebra_pullback_fst_comp_eq_of_locallyOfFiniteType.lean | 73deccb79f1a8e6657352c72a6d2e55df4ccc162 | S5 proper-flat dependency: preserve the first pullback projection under a finite subalgebra stage (proof) |
| Theorems/Thm_Module_Flat_exists_fg_subalgebra_flat_localization_tensorProduct.lean | 1b04c9bc32683bbcada770e014df8ae7c1fce36c | S5 flat-localization dependency: finite subalgebra stage remains flat after localization/tensor product (theorem wrapper) |
| P2M/Sol/S_Module_Flat_exists_fg_subalgebra_flat_localization_tensorProduct.lean | 90a8c11e453d091c3f068746a2f82c8817b097b9 | S5 flat-localization dependency: finite subalgebra stage remains flat after localization/tensor product (proof) |
| Theorems/Thm_Module_Flat_exists_ne_zero_flat_localization_tensorProduct.lean | 6106a5b4d71b5f89ffbfbb7c67717d1c26b88a8c | S5 flat-localization dependency: preserve flatness after localizing at a nonzero element and tensoring (theorem wrapper) |
| P2M/Sol/S_Module_Flat_exists_ne_zero_flat_localization_tensorProduct.lean | 640495f3573c56f5234dbff6f62acb0f692760f6 | S5 flat-localization dependency: preserve flatness after localizing at a nonzero element and tensoring (proof) |
| Theorems/Thm_Module_flat_of_comap_maximalIdeal_rTensor_injective.lean | 91c6c087efba636928601fe3a52516c27b030a4d | S5 flat-localization dependency: flatness criterion from injectivity after residue-field tensoring (theorem wrapper) |
| P2M/Sol/S_Module_flat_of_comap_maximalIdeal_rTensor_injective.lean | d6950a5219ec3b6c644f7167d9dc09080bef4b39 | S5 flat-localization dependency: flatness criterion from injectivity after residue-field tensoring (proof) |
| Definitions/Def_AlgebraicGeometry_ProjSpace.lean | 61587d9d7e498e5ca026f0531ca368b4d3c5cc6b | S5 proper-map dependency: Proj-space scheme and morphism interface (definition) |
| Theorems/Thm_AlgebraicGeometry_ProjSpace_exists_algHom_away_apply_ratio_eq.lean | 915ce52d9cdd0896f589e17a2e03bb97c649b76f | S5 proper-map dependency: construct the affine-local Proj map with the projective coordinate ratio identity (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_ProjSpace_exists_algHom_away_apply_ratio_eq.lean | c5b3a59546f3e14b8839c54845f4cef35b8f95af | S5 proper-map dependency: construct the affine-local Proj map with the projective coordinate ratio identity (proof) |

## 63. File-level pins for S5 generic-point, scheme-theoretic image and DVR fraction-field dependencies (§6.86)

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_isIso_stalkMap_genericPoint_of_isReduced_of_forall_specializes_of_forall_exists_div.lean | 17051260277ad3dbdb520dbb137b8ec44f7b05a4 | S5 generic-image/Hartogs dependency: Generic-point stalk-map isomorphism from reducedness, specialization control and quotient representation (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_isIso_stalkMap_genericPoint_of_isReduced_of_forall_specializes_of_forall_exists_div.lean | 8551bc25569059b5b9e9dc8186e0bc4b3e44a340 | S5 generic-image/Hartogs dependency: Generic-point stalk-map isomorphism from reducedness, specialization control and quotient representation (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_ker_eq_vanishingIdeal_closure_singleton_genericPoint.lean | 18f024dc463deb9dc3b1b6438431ce9463233df2 | S5 generic-image/Hartogs dependency: Kernel of a scheme morphism as the vanishing ideal of the generic-image closure (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_ker_eq_vanishingIdeal_closure_singleton_genericPoint.lean | 3fe10b88238303b0a5a4280f0371b255cc4f8c09 | S5 generic-image/Hartogs dependency: Kernel of a scheme morphism as the vanishing ideal of the generic-image closure (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_stalkMap_genericPoint_surjective_of_forall_exists_div.lean | 8b1af31c0b39d3a179a4ffa3a276e75b46247d57 | S5 generic-image/Hartogs dependency: Generic-point stalk-map surjectivity from quotient representation by sections (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_stalkMap_genericPoint_surjective_of_forall_exists_div.lean | 40774b8a430fb69b114a1730b84e67727cb447fe | S5 generic-image/Hartogs dependency: Generic-point stalk-map surjectivity from quotient representation by sections (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_fromSpecStalk_specializes_and_mem_iff_residue_eq_zero_and_eq_genericPoint_iff.lean | 90e8f354a337083dfc55772f4fbeaba91db7e144 | S5 generic-image/Hartogs dependency: Specialization and residue characterization of points of a scheme stalk spectrum (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_fromSpecStalk_specializes_and_mem_iff_residue_eq_zero_and_eq_genericPoint_iff.lean | df4866f32613a064e73cff4b319c5b39a6e12a81 | S5 generic-image/Hartogs dependency: Specialization and residue characterization of points of a scheme stalk spectrum (proof) |
| Theorems/Thm_AlgebraicGeometry_isOpenImmersion_of_locallyQuasiFinite_of_isIntegrallyClosed_stalk_of_denseRange.lean | f271734fbe6bb416679c444271ecc6a10e21673a | S5 generic-image/Hartogs dependency: Open immersion from dense-range section, locally quasi-finite map and integrally closed stalks (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_isOpenImmersion_of_locallyQuasiFinite_of_isIntegrallyClosed_stalk_of_denseRange.lean | 0afcdd7b4cbfd2a3a2b967c9aeb81d28ea1f7368 | S5 generic-image/Hartogs dependency: Open immersion from dense-range section, locally quasi-finite map and integrally closed stalks (proof) |
| Theorems/Thm_AlgebraicGeometry_isAffineOpen_of_dense_of_ringKrullDim_le_one.lean | d84599d4063c34cc55afcca8b2aea3438f93755d | S5 generic-image/Hartogs dependency: Dense open subset of a Noetherian spectrum of dimension at most one is affine (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_isAffineOpen_of_dense_of_ringKrullDim_le_one.lean | 4b553d8cf75b16f40ee347696f43dd46c540c84f | S5 generic-image/Hartogs dependency: Dense open subset of a Noetherian spectrum of dimension at most one is affine (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_isOpenImmersion_of_formallySmooth_stalk_of_isFractionRing_of_isDiscreteValuationRing.lean | eb19c24d3a06a70b3c8aba9bd71ad42b75edac17 | S5 generic-image/Hartogs dependency: Local open-immersion neighbourhood from a formally smooth DVR/fraction-field stalk map (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_isOpenImmersion_of_formallySmooth_stalk_of_isFractionRing_of_isDiscreteValuationRing.lean | 05634cf95001af7927701f8fe937c167484f918a | S5 generic-image/Hartogs dependency: Local open-immersion neighbourhood from a formally smooth DVR/fraction-field stalk map (proof) |
| Theorems/Thm_AlgebraicGeometry_isIntegral_of_flat_of_isIntegral_pullback_specMap_of_isFractionRing.lean | a43ac64a3cf54c4cf95e52a1ae1f472d84894022 | S5 generic-image/Hartogs dependency: Integrality descends from the fraction-field pullback along a flat morphism (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_isIntegral_of_flat_of_isIntegral_pullback_specMap_of_isFractionRing.lean | 6447f2414a2d5aa4ba94deb4f43c2925a01e3e45 | S5 generic-image/Hartogs dependency: Integrality descends from the fraction-field pullback along a flat morphism (proof) |
| Theorems/Thm_AlgebraicGeometry_isIntegral_pullback_specMap_algebraMap_of_isFractionRing_of_flat.lean | b886391c5e57c8d6c8fbc2ac2bfeefbe59e083b1 | S5 generic-image/Hartogs dependency: Integrality of the generic-fibre pullback of an integral flat scheme (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_isIntegral_pullback_specMap_algebraMap_of_isFractionRing_of_flat.lean | b42978321c630c06dafb6cae7ff8717bffd44d50 | S5 generic-image/Hartogs dependency: Integrality of the generic-fibre pullback of an integral flat scheme (proof) |
| Theorems/Thm_AlgebraicGeometry_bijective_appTop_of_isProper_of_flat_of_bijective_appTop_pullback_fractionRing.lean | 6502f1a80691d39103f65b1a74df9b9d61651870 | S5 generic-image/Hartogs dependency: Global-sections bijectivity from proper flatness and fraction-field base change (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_bijective_appTop_of_isProper_of_flat_of_bijective_appTop_pullback_fractionRing.lean | dd0970ee9ab2c5cbccb0b1efe293d03fff105d3a | S5 generic-image/Hartogs dependency: Global-sections bijectivity from proper flatness and fraction-field base change (proof) |

## 64. File-level pins for S5 Cech and proper global-sections helpers (§6.87)

| Path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicGeometry_IsIntegral_isIntegrallyClosed_sections_of_forall_isIntegrallyClosed_stalk.lean | 0255e57e03cf6cd7dc7ba56bb6dce220bae6709b | S5 generic-image/Hartogs recursive dependency: Integrally closed affine sections from integrally closed stalks on an integral scheme (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_IsIntegral_isIntegrallyClosed_sections_of_forall_isIntegrallyClosed_stalk.lean | f3f5c0e39c4d11f67fbca5890225ab932f45ed42 | S5 generic-image/Hartogs recursive dependency: Integrally closed affine sections from integrally closed stalks on an integral scheme (proof) |
| Theorems/Thm_IsDiscreteValuationRing_bijective_algebraMap_of_flat_of_isLocalHom_of_isFractionRing.lean | 014f3400c1ab0e410a94cec9c1ed37f7d3c79681 | S5 generic-image/Hartogs recursive dependency: Bijectivity of a flat local algebra map between fraction-ring models of a DVR (theorem wrapper) |
| P2M/Sol/S_IsDiscreteValuationRing_bijective_algebraMap_of_flat_of_isLocalHom_of_isFractionRing.lean | a473342f439f7146fffe078fd56f1f44b74ae4fb | S5 generic-image/Hartogs recursive dependency: Bijectivity of a flat local algebra map between fraction-ring models of a DVR (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_isOpenImmersion_of_isIso_stalkMap_of_locallyOfFiniteType.lean | 7e99c5415f6aff2275f39c6a3459255c73ab0d67 | S5 generic-image/Hartogs recursive dependency: Local open immersion near a point where the stalk map is an isomorphism (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_isOpenImmersion_of_isIso_stalkMap_of_locallyOfFiniteType.lean | f95c6fa7b2076c469f5152ed4e4af7234d8b812c | S5 generic-image/Hartogs recursive dependency: Local open immersion near a point where the stalk map is an isomorphism (proof) |
| Theorems/Thm_AlgebraicGeometry_finite_appTop_of_isProper_of_isNoetherianRing.lean | 6d7e01881a86f8273f6dc2bdd1f4c7217f3a4eb1 | S5 generic-image/Hartogs recursive dependency: Finiteness of global sections for a proper scheme over a Noetherian ring (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_finite_appTop_of_isProper_of_isNoetherianRing.lean | ac03f9c78e5ba93f99a72daaa1c8d247a3e29d6f | S5 generic-image/Hartogs recursive dependency: Finiteness of global sections for a proper scheme over a Noetherian ring (proof) |
| Theorems/Thm_AlgebraicGeometry_isPushout_appTop_pullback_fst_appTop_pullback_snd_of_flat.lean | 9b3ab48de94da0e21a10eb47141327a7d7f0f326 | S5 generic-image/Hartogs recursive dependency: Global-sections pushout for a flat base change over a compact quasi-separated scheme (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_isPushout_appTop_pullback_fst_appTop_pullback_snd_of_flat.lean | 60280a2441d46929564cc3a16a46d068c8d7f8c3 | S5 generic-image/Hartogs recursive dependency: Global-sections pushout for a flat base change over a compact quasi-separated scheme (proof) |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_unit_of_isProper.lean | c428c9cb03ad16e1fc2273124940b1a4380483b4 | S5 generic-image/Hartogs recursive dependency: Cech finiteness of the unit O-module presheaf for a proper morphism (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_unit_of_isProper.lean | 3102ea0682f6ac53e798a35301d49867d508b1ac | S5 generic-image/Hartogs recursive dependency: Cech finiteness of the unit O-module presheaf for a proper morphism (proof) |
| Definitions/Def_AlgebraicGeometry_OrderedAffineCoverCech.lean | 501e7295345c1073611e607326fd5e4b555bcda6 | S5 generic-image/Hartogs supporting definition: Ordered finite affine covers and their Cech intersections, faces and restriction data |

## 65. File-level pins for S5 Cech finite-proper induction and O-module presheaf constructions (§6.88)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Definitions/Def_AlgebraicGeometry_OModulePresheafConstructions.lean | b456867006924dba4912988b4633291f9b4b3313 | S5 supporting definitions for O-module presheaf products, kernels, images, cokernels, exact sequences, restrictions and pushforwards |
| Definitions/Def_AlgebraicGeometry_OModulePresheafHom.lean | 9f4ce01c888df06b10271eb2c40b664177e5eaac | S5 supporting O-module presheaf morphisms, affine morphisms, short exact sequences and cochain maps |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_of_forall_integral.lean | e72f12f00b85d25a8264f86206cc8da4abfbed1e | S5 proof of Cech finiteness by Noetherian induction on closed supports and ideal-power devissage |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_of_isProper.lean | ddf5313cd6d1541f33210da5f1c884cea0bf3439 | S5 proof reducing proper Cech finiteness to integral closed subschemes, closed-immersion pushforward and the unit presheaf |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_preimage_of_ih.lean | e2ba29fe288acd93121ed55e77ce45431ce77d21 | S5 proof transferring a support induction hypothesis to the preimage affine cover under a closed immersion |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_pushforward_iff.lean | bb44074fe831f7b2101d15a4222b36c3fd1f33f2 | S5 proof of the closed-immersion pushforward Cech equivalence via the cochain equivalence |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_unit_of_isIntegral_of_ih.lean | 12ed4f2345c29117f118b7de26b88240b709e2bf | S5 proof of proper-integral unit Cech finiteness via projective-space Cech and Leray support |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_forall_integral.lean | f8cb94104e4b22152e2aecce3fd0855f6f0acab7 | S5 theorem wrapper for Noetherian induction from integral closed-subscheme Cech finiteness |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_isProper.lean | 18324b6b69b143f0f71df2fc06e233c99e6dc125 | S5 theorem wrapper for Cech finiteness of coherent quasicoherent O-module presheaves over a proper morphism |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_preimage_of_ih.lean | 9af60c7245fe4cedc65ff142813059b4ab6ca85c | S5 theorem wrapper transferring the support induction hypothesis to a closed subscheme preimage cover |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_pushforward_iff.lean | f55e3aa0b25dacb3b77bcffd6437a4173fab3bcd | S5 theorem wrapper equating Cech finiteness before and after closed-immersion pushforward |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_unit_of_isIntegral_of_ih.lean | 2b5c1844dba1a7e82bed5610e5aa3d30507cbc7c | S5 theorem wrapper for Cech finiteness of the unit presheaf on a proper integral scheme under a strict-support induction hypothesis |

## 66. File-level pins for S5 ideal-power Cech, Chow/Leray and spectral-sequence support (§6.89)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Definitions/Def_AlgebraicGeometry_OModulePresheafIdealFiltration.lean | e88b39292068436af72b10558f36238492e97efc | S5 supporting ideal-sheaf annihilators, ideal sections, powers and O-module presheaf ideal-power quotients |
| Definitions/Def_AlgebraicGeometry_OModulePresheafLerayDoubleComplex.lean | e2a43d5e76e897763c9b52f9c84817b01f51e656 | S5 Leray double-complex construction for ordered affine covers and relative cohomology presheaves |
| Definitions/Def_AlgebraicGeometry_ProjSpaceCover.lean | fdd7889a9d62f43f21b0aa7854618828480bf728 | S5 standard ordered affine cover of projective space and its basic-open coordinates |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_hasDevissageStep.lean | 153992781b7ed5454aaa3756be96e3825292cd6d | S5 theorem wrapper for existence of an O-module presheaf devissage step |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_pushforward_of_isIntegral_of_ih.lean | a877068833fbaf8f32a29b89a715969a2039c491 | S5 theorem wrapper for Cech finiteness of a closed-subscheme pushforward from the integral unit case and support induction |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_forall_cechFinite_idealPowQuot.lean | 4f4257b72218bd45c5349d3a32c56d8a973fd53e | S5 theorem wrapper reducing Cech finiteness to all ideal-power quotient stages |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isCoherent_idealPowQuot.lean | e48aa2714fad1cbb55bca4f6cd00987d727e6674 | S5 theorem wrapper preserving coherence for ideal-power quotient presheaves over locally Noetherian schemes |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isQuasicoherent_idealPowQuot.lean | 16ffc74b194b21c0542f3ca4edb2e4a9c8461030 | S5 theorem wrapper preserving quasicoherence for ideal-power quotient presheaves |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_supportedIn_idealPowQuot.lean | 2b31890590bae4ffce027fad43f4fb12e4891e03 | S5 theorem wrapper preserving closed support under ideal-power quotient |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_mid.lean | bc27ed6744c24480b388456b979b2cc3edd983ed | S5 theorem wrapper proving Cech finiteness of the middle term of an affine short exact sequence from both outer terms |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_iff_of_cochain_equiv.lean | dc0272ca0278ef110c67310cb80d6b79faa24db3 | S5 theorem wrapper transporting Cech finiteness across degreewise cochain equivalences commuting with differentials |
| Theorems/Thm_AlgebraicGeometry_ChowDatum_nonempty.lean | ec031348b3d369069f2f40cac332f59681bfd960 | S5 theorem wrapper for existence of a Chow datum on a proper integral scheme |
| Theorems/Thm_AlgebraicGeometry_ChowDatumProj_nonempty_of.lean | 8bbe90f341906428ff5bd9f9de4dcf9a3d4b9bad | S5 theorem wrapper converting a Chow datum into a projective Chow datum |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_unit_of_isClosedImmersion_proj.lean | 10319b45de02589e185ce32326aee282beca9d38 | S5 theorem wrapper for Cech finiteness of the unit presheaf pulled back along a closed immersion into projective space |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_HTot_equiv.lean | ab06b2360bc01569eb8de932dbda3e6913bdb603 | S5 theorem wrapper identifying total-complex cohomology with Cech cohomology for a Leray double complex |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_E2I_equiv.lean | 8ebc93da1b78f19b56bb0bde1cc087a9814eccdb | S5 theorem wrapper identifying the E2 page with relative Cech cohomology in the Leray double complex |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_isCoherent_relHPresheaf_chow.lean | 5173bed842c70e274eb8d1d09def6656936ff9bf | S5 theorem wrapper for coherence of the relative Leray cohomology presheaf under a proper integral Chow setup |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_isQuasicoherent_relHPresheaf_chow.lean | a58a1647dd009e202b00f9b1d6587603abacca44 | S5 theorem wrapper for quasicoherence of the relative Leray cohomology presheaf |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_supportedIn_relHPresheaf_chow.lean | 62d5454196660d16fed7cb7128500b8a97b3a503 | S5 theorem wrapper for the closed-complement support bound on positive-degree relative Leray cohomology |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_exists_chowSES.lean | ca4afefbbaf8c7eaa6a53d7d2bd08e5a21510eb2 | S5 theorem wrapper constructing a coherent quasicoherent short exact sequence from the Chow/Leray relative cohomology presheaf |
| Theorems/Thm_DoubleComplex_Convergence_finite_E2_q0.lean | c6bab3ae614847b33039f5bbf6b426349d4d3249 | S5 theorem wrapper for finite generation on the q=0 row of a bounded convergent double-complex spectral sequence |
| Theorems/Thm_DoubleComplex_boundedSpectralSequence.lean | 398bfef9284ba98e087795f516691bcba792de86 | S5 theorem wrapper packaging boundedness data for a double-complex spectral sequence |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_left.lean | b21b8080552c1dd50c543b356236c5f308529429 | S5 theorem wrapper proving Cech finiteness of the left term of an affine short exact sequence from the middle and right terms |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_hasDevissageStep.lean | d64f018f66ff19a8ef11e89931dbac45fc2770f0 | S5 proof of the existence of a devissage step for a coherent O-module presheaf |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_pushforward_of_isIntegral_of_ih.lean | 7bf59a4fbd0f35e01735cfe5545d94bb3582c0cb | S5 proof of Cech finiteness for integral closed-subscheme pushforward using basic-open free sections and affine short exact sequences |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_of_forall_cechFinite_idealPowQuot.lean | b9ca07321029f60069458a78a60eb9a13df7d8f1 | S5 proof reducing Cech finiteness to the ideal-power filtration and affine short exact sequence arguments |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_isCoherent_idealPowQuot.lean | 5dd5fa129162a3c530cb9d32c47fbc24990faf13 | S5 proof of coherence for ideal-power quotient presheaves |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_isQuasicoherent_idealPowQuot.lean | 2957d5a2afc51d476992c51c053b4dbaf807bfda | S5 proof of quasicoherence for ideal-power quotient presheaves |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_supportedIn_idealPowQuot.lean | ed2edd4659abff7f1450569f5cf22f42f6ab0c81 | S5 proof that ideal-power quotients retain the support bound |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_mid.lean | 90fab22ff553b636fff532b2665799b70b4b1c61 | S5 proof of the middle-term Cech finiteness criterion for an affine short exact sequence |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_iff_of_cochain_equiv.lean | a4049f902a74da58a0628971ee722a6e38ebbabd | S5 proof transporting Cech finiteness through a degreewise cochain equivalence |
| P2M/Sol/S_AlgebraicGeometry_ChowDatum_nonempty.lean | d0b834de4434963d611df7384d7b077934d32b44 | S5 proof constructing a finite affine cover and Chow datum for a proper integral scheme |
| P2M/Sol/S_AlgebraicGeometry_ChowDatumProj_nonempty_of.lean | 8bb2b3de1d27ef3d4fe2f8a005dd857038922a41 | S5 proof lifting a Chow datum to a projective Chow datum |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_unit_of_isClosedImmersion_proj.lean | 1d3c3116820232926ddd603d21012458041f6c1a | S5 proof of Cech finiteness for a projective closed-immersion pullback of the unit presheaf |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_HTot_equiv.lean | 4f11bbbc37b3a17547bd7538e0471c4c9953881b | S5 proof of the total-cohomology equivalence for the Leray double complex |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_E2I_equiv.lean | 8fe048a63b4c090f6ea976e88ebba4e417010f01 | S5 proof of the E2-to-relative-cohomology equivalence for the Leray double complex |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_isCoherent_relHPresheaf_chow.lean | 5337a4afac04cd3c98a72adc8fafbf2d26391c32 | S5 proof of coherence for the Chow/Leray relative cohomology presheaf |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_isQuasicoherent_relHPresheaf_chow.lean | 9dbbfbf196dea12e643119c186d46dc2ee9fdb1e | S5 proof of quasicoherence for the Chow/Leray relative cohomology presheaf |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_supportedIn_relHPresheaf_chow.lean | b11f6eeb75bbfeffcf1fae4d0c349a6bbbee5972 | S5 proof of the support bound for positive-degree Chow/Leray relative cohomology |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_exists_chowSES.lean | 460dd7cb93f54eb03ef1a1f2edf352b5d0920f71 | S5 proof constructing the Chow/Leray short exact sequence |
| P2M/Sol/S_DoubleComplex_Convergence_finite_E2_q0.lean | 3485f752e1f298a7d06af3edc3710ce42d9161ea | S5 proof that finite convergence and finite higher rows imply finite q=0 E2 terms |
| P2M/Sol/S_DoubleComplex_boundedSpectralSequence.lean | ae48b6a4c080fa66341b0fe9afcea87ae0317ced | S5 proof of the bounded double-complex spectral-sequence interface |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_left.lean | 42d4fe3dc3f9f30a368ba426e3b5c519ebbe025a | S5 proof of the left-term Cech finiteness criterion for an affine short exact sequence |

## 67. File-level pins for S5 Leray, ordered-cover and projective Cech foundations (§6.90)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Definitions/Def_AlgebraicGeometry_DoubleComplex.lean | 4c4ddbdc52687c1d986c4f50cf24b3ae070fa7fc | S5 bounded double-complex structure with horizontal/vertical differentials, square-zero and commutation laws |
| Definitions/Def_AlgebraicGeometry_OModulePresheafLerayBicomplex.lean | b2d553630d66e94666ece5ec8e0e64086bea3f78 | S5 Leray double complex, relative cohomology presheaf and restriction-to-preimage constructions |
| Definitions/Def_AlgebraicGeometry_OrderedAffineCoverOf.lean | 3b49083cff710cabc65c2daf4af2af1ac8876100 | S5 finite ordered affine cover of an open subscheme and its Cech cochain structures |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_AffSES_exists_connectingHom.lean | f077f7371b1e3b86b0b124fbeac3592e35014bb7 | S5 connecting homomorphisms and kernel/range exactness for affine short exact sequences of O-module presheaves |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_dV_comp_biAug.lean | 243b9d32732b3f1b8ef7fc8b795c9607a6c6d4b6 | S5 compatibility of the Leray vertical differential with the bi-augmentation map |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_exists_hom_relHPresheaf_zero.lean | 7d626b0575c3d8ee60c8891d850bd5e13631c7ee | S5 degree-zero relative Leray cohomology presheaf isomorphism to the pulled-open presheaf |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_relHPresheaf_obj_equiv_of_isAffineOpen.lean | 863a70142b104b1b6b5d6d489bf9dfc386ec8084 | S5 affine-open objectwise equivalences between relative Leray cohomology and preimage Cech cohomology |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_rows_exact.lean | 7641123c7b3eb7ddcf70bad40af269b6e56c7f45 | S5 exactness of horizontal Leray rows and injectivity of the bi-augmentation |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_right.lean | 37442d32c181c9cabcf21a72ca17fcc637298ca1 | S5 Cech finiteness of the quotient term in an affine short exact sequence over a Noetherian base |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_d_comp_d.lean | 6a0ee6b9ff965d4b9548982d25df07288eec93d3 | S5 proof that the O-module presheaf Cech differential squares to zero |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_exists_basicOpen_sections_free_of_isIntegral.lean | 26a65e67be6b9de45001194d392e5c60deca1391 | S5 generic freeness of sections on a basic open over an integral proper closed subscheme |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_exists_idealPowSub_eq_bot.lean | c8602d2523d9d58d07088fed113a0aa4dcb5f83a | S5 nilpotence of a sufficiently high ideal power on a coherent quasicoherent presheaf supported on a closed subset |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isCoherent_coker.lean | d79b80b9140e1caf94f03877076b7a2b1f955485 | S5 coherence of the cokernel of an O-module presheaf morphism under a coherent target hypothesis |
| Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isQuasicoherent_coker.lean | daec37617255a774f80da2861fd78b84fad286c5 | S5 quasicoherence of the cokernel of a morphism between quasicoherent O-module presheaves |
| Theorems/Thm_AlgebraicGeometry_ProjSpace_isPullback_map.lean | 07dfca36c6435dc0c7d61f88e01687b41d07ff3e | S5 pullback square for the base-change map on projective space |
| Theorems/Thm_AlgebraicGeometry_ProjSpace_map_preimage_basicOpen_X.lean | 6f51109019a60e3cd630418dedc3ad6069280c89 | S5 formula for preimages of projective-space coordinate basic opens under base change |
| Theorems/Thm_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_ker_d_succ_le_range_d_of_isAffineOpen.lean | cbabfbdb0d481438312014a3ede5d397888c7f0d | S5 local exactness of the Cech differential complex on affine-open intersections |
| Theorems/Thm_AlgebraicGeometry_Scheme_isIntegral_subscheme_vanishingIdeal.lean | de242fa47e2db15511cf914d34e51f2864636d87 | S5 integrality of the vanishing-ideal subscheme of an irreducible closed subset |
| Theorems/Thm_Module_Finite_of_ker_le_range_of_isNoetherianRing.lean | 8e30526d63ea6f4f5c97e6a744b07ceef89fa8f4 | S5 finite generation from a kernel/range exactness condition over a Noetherian ring |
| Theorems/Thm_ProjSpaceCech_GradedModule_finite_cohomology_of_isFG.lean | a388e8b5a0de0f8a50711020a74f5575bb1a26c4 | S5 finite generation of projective-space Cech cohomology for finitely generated graded modules |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_AffSES_exists_connectingHom.lean | b62a57508664474b9d1259d0fcd0a02dd1a0b68d | S5 proof constructing connecting homomorphisms for the cohomology long exact sequence of an affine short exact sequence |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_dV_comp_biAug.lean | e8b335fd30573cd6cf30cfded5679936abf506a0 | S5 proof of compatibility between the Leray vertical differential and bi-augmentation |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_exists_hom_relHPresheaf_zero.lean | e2b6a60991066484bbeff2539c200374baa3b031 | S5 proof constructing the degree-zero relative Leray cohomology presheaf isomorphism |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_relHPresheaf_obj_equiv_of_isAffineOpen.lean | ad1836790308c234474b00f7a83a20afb0b4bf89 | S5 proof of the affine-open relative Leray/preimage Cech cohomology equivalences |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_Leray_rows_exact.lean | d9ca6902ee5d429d04f12e854f87044c86509b76 | S5 proof that the Leray double-complex rows are exact |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_right.lean | 38332ecfad093f42c4d976001447977c8a6892a4 | S5 proof of Cech finite generation for the right term of an affine short exact sequence |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_d_comp_d.lean | edf372bcebc04316b3429f4296e7d6baa3e0665a | S5 proof of the Cech differential square-zero identity |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_exists_basicOpen_sections_free_of_isIntegral.lean | 5fb2373171012d7fb6080ad909973b31353ec1cf | S5 proof of basic-open generic freeness over the integral closed-subscheme support |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_exists_idealPowSub_eq_bot.lean | 0d0f5b2264e6d6dab44c0684d90d7dbc2d91de05 | S5 proof that powers of the vanishing ideal annihilate a coherent quasicoherent supported presheaf |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_isCoherent_coker.lean | 766f59b692d1283fba898e1ba6c1fbd4d17d2b75 | S5 proof of coherence for the cokernel presheaf |
| P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_isQuasicoherent_coker.lean | e8b84e00980de1fd9cc5f0f41370870b6caa1bcb | S5 proof of quasicoherence for the cokernel presheaf |
| P2M/Sol/S_AlgebraicGeometry_ProjSpace_isPullback_map.lean | 2a5873e10f0572572754f30e347157001ad85524 | S5 proof of the projective-space base-change pullback square |
| P2M/Sol/S_AlgebraicGeometry_ProjSpace_map_preimage_basicOpen_X.lean | ace108ec00b46413b0a5772f579c4cdac85687e5 | S5 proof of the preimage formula for projective-space coordinate basic opens |
| P2M/Sol/S_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_ker_d_succ_le_range_d_of_isAffineOpen.lean | 7f51259dd215943ecae4c2b6db797f6d3b1ffe5a | S5 proof of Cech exactness on affine-open intersections of an ordered affine cover |
| P2M/Sol/S_AlgebraicGeometry_Scheme_isIntegral_subscheme_vanishingIdeal.lean | e5e010b53afa631610820e20c6a43043634b7c1a | S5 proof that irreducible closed support has an integral vanishing-ideal subscheme |
| P2M/Sol/S_Module_Finite_of_ker_le_range_of_isNoetherianRing.lean | c2fb2ab93a80817d9c4dac4749a9791f9aa58532 | S5 proof of finite generation from a kernel/range criterion over a Noetherian ring |
| P2M/Sol/S_ProjSpaceCech_GradedModule_finite_cohomology_of_isFG.lean | f1efbba83b537f6dd2b50dbe687d91604b09a18f | S5 proof of finite generation of projective-space Cech cohomology for finitely generated graded modules |

## 68. File-level pins for S5 projective-Cech twist and graded-module closure (§6.91)

All entries below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Definitions/Def_AlgebraicGeometry_ProjSpaceCechTwist.lean | 18a463605b9a3cf4c4b5d4ee9ee8cb9a443f9bc5 | S5 projective-space Cech twist monomial exponents, negative supports, sections, restrictions and cohomology |
| Definitions/Def_AlgebraicGeometry_ProjSpaceCechGradedModule.lean | 1b17ef18bb63d9e8a2c4c442e4dd54d6272ebeef | S5 graded modules, polynomial-variable actions, graded sections, projective Cech complexes, cohomology and presentations |
| Theorems/Thm_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_ker_d_zero_eq_range_aug.lean | 4f4b855a2a5ec199e875a509a7c23556d2314ef0 | S5 equality of the degree-zero Cech differential kernel and the augmentation range for an ordered affine cover |
| Theorems/Thm_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_aug_injective.lean | c3720c74332a3ea5cf401727e80a7e9d4f6d7691 | S5 injectivity of the ordered affine-cover Cech augmentation |
| Theorems/Thm_ProjSpaceCech_GradedModule_d_sq.lean | f349de80c434eda0233054c5be731d0faf0cf373 | S5 square-zero identity for the projective Cech differential on graded modules |
| Theorems/Thm_ProjSpaceCech_GradedModule_Presentation_finite_H_of_ses.lean | 07020afc12fc661b6dbff5507020e17496d6ce58 | S5 finite generation of graded-module Cech cohomology from the finite free and presentation-kernel terms of a short exact sequence |
| Theorems/Thm_ProjSpaceCech_GradedModule_Presentation_ker_isFG.lean | 1f7a5458dc81219869f3d1eac28ad7d1b90867dc | S5 finite generation of the kernel in a graded-module presentation over a Noetherian polynomial ring |
| Theorems/Thm_ProjSpaceCech_GradedModule_finite_cohomology_pi_FD.lean | 4fcbc613b9ccde3a115c81d15eb027b98260cc21 | S5 finite generation of Cech cohomology for a finite product of graded free modules |
| Theorems/Thm_ProjSpaceCech_GradedModule_nonempty_HEquiv_pi.lean | 15672549fc556dbb7c7b559aae4458cd491f7276 | S5 linear equivalence between cohomology of a finite product and the product of cohomologies |
| Theorems/Thm_ProjSpaceCech_GradedModule_finite_cohomology_FD.lean | 22e5d296cb3bd8ef9a787697c55f662a6a4380ce | S5 finite generation of projective Cech cohomology for a graded free module |
| Theorems/Thm_ProjSpaceCech_GradedModule_nonempty_HEquiv_FD.lean | a33d2feaedb05d3d39609db87446d3786155fbc7 | S5 linear equivalence between the Cech cohomology of a twist and its graded free-module model |
| Theorems/Thm_ProjSpaceCech_Twist_finite_cohomology.lean | 195e0cafe39f4c9330b43672e030fb7ff6b8f647 | S5 finite generation of projective-space Cech cohomology for a fixed twist |
| Theorems/Thm_ProjSpaceCech_Twist_d_sq.lean | 9aebddf1f8797d45a33869ee6044c8032cce6742 | S5 square-zero identity for the projective-space twist Cech differential |
| P2M/Sol/S_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_ker_d_zero_eq_range_aug.lean | 407b2760b83aceebb2563d3e01fcc5105127d81f | S5 proof of degree-zero ordered-cover Cech exactness at the augmentation |
| P2M/Sol/S_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_aug_injective.lean | 94c366ddee5a29545e677b5a0eb93914f37536e7 | S5 proof of injectivity of the ordered affine-cover augmentation |
| P2M/Sol/S_ProjSpaceCech_GradedModule_d_sq.lean | ec5e8d2b1360cfcbbb9b450ba2cc010afe9cabe2 | S5 proof of square-zero for the graded-module projective Cech differential |
| P2M/Sol/S_ProjSpaceCech_GradedModule_Presentation_finite_H_of_ses.lean | e529a83af51840c4888514eeb89c0df2aed0ff4b | S5 proof of finite generation for Cech cohomology from a graded-module presentation exact sequence |
| P2M/Sol/S_ProjSpaceCech_GradedModule_Presentation_ker_isFG.lean | aec0c3bc35be0231daa6a1ebb3f7457ded558a21 | S5 proof of finite generation of the kernel graded module in a finite presentation |
| P2M/Sol/S_ProjSpaceCech_GradedModule_finite_cohomology_pi_FD.lean | 9a92eaf029d274e5679ab48b4a900c6d85059d17 | S5 proof of finite cohomology for a finite product of graded free modules |
| P2M/Sol/S_ProjSpaceCech_GradedModule_nonempty_HEquiv_pi.lean | 46be5190bbe532e6dbd9cf3430b2a70a6cb95eb7 | S5 proof of the cohomology/product linear equivalence for graded modules |
| P2M/Sol/S_ProjSpaceCech_GradedModule_finite_cohomology_FD.lean | 40b74e70738a66e84e075be2a30eb1aaed607604 | S5 proof of finite cohomology for a fixed graded free module by comparison with the twist |
| P2M/Sol/S_ProjSpaceCech_GradedModule_nonempty_HEquiv_FD.lean | 69abb65e6ab1a889328b148111703b3b536d7a3d | S5 proof of the twist/graded-free-module cohomology equivalence |
| P2M/Sol/S_ProjSpaceCech_Twist_finite_cohomology.lean | b613c7f93f49a22c6692353bc96bf8c41c977db9 | S5 proof of finite generation for projective-space twist Cech cohomology |
| P2M/Sol/S_ProjSpaceCech_Twist_d_sq.lean | d23a13a26f1bca69743b6314580fb43457294773 | S5 proof of square-zero for the projective twist Cech differential |

## 69. File-level pins for S5 Hecke divisor-action inertia-degree support (§6.92)

Both entries are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_inertiaDegAlong_eq_one_laurentBaseChange.lean | a707835f2f1b4c428870fe0bf12f5128fbf6ad89 | S5 Hecke divisor-map dependency: inertia degree one for an integral Laurent-base-change map over an algebraically closed coefficient field (theorem wrapper) |
| P2M/Sol/S_ModularCurve_inertiaDegAlong_eq_one_laurentBaseChange.lean | f1606e6f27dc9200ad563d921a43ebcdab101c1e | S5 Hecke divisor-map dependency: reduces the inertia-degree identity to degree-one places over algebraically closed fields (proof) |

## 70. File-level pins for S5 constant-field span and principality descent (§6.95)

All entries are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_mem_span_range_algebraMap_of_constantFieldExtension.lean | a29294df828192a567d66ac18445f199a81395f2 | S5 constant-field divisor descent: theorem wrapper placing elements regular at all non-lifted places in the span of the lower function field |
| P2M/Sol/S_AlgebraicCurve_mem_span_range_algebraMap_of_constantFieldExtension.lean | 4f6c13f36eb5c07cbbd71d2c4216e3dd485feefc | S5 constant-field divisor descent: trace-dual-basis proof of the span criterion from valuation nonnegativity away from lifted places |
| Theorems/Thm_AlgebraicCurve_Divisor_isPrincipal_of_constantFieldExtension.lean | 17e1cc53ef574305cc4f7c9e20f0f1576f5fadca | S5 constant-field divisor descent: principality descends when coefficients match at lifted places and vanish off the image |
| P2M/Sol/S_AlgebraicCurve_Divisor_isPrincipal_of_constantFieldExtension.lean | 115c470094edb4ca1b5b8fa8554100198a01acc4 | S5 constant-field divisor descent: constructs the descended principal generator using unique place lifting, the span criterion and an effective degree-zero divisor |

## 71. File-level pins for S5 constant-field genus comparison (§6.96)

All four entries are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_genusFF_le_of_constantFieldExtension_of_isAlgClosed.lean | cad825e5de17fc500ad9bdb37f61bfdfbf69431c | S5 constant-field genus comparison: upper-extension genus is no greater than the lower function-field genus |
| P2M/Sol/S_AlgebraicCurve_genusFF_le_of_constantFieldExtension_of_isAlgClosed.lean | 229cede8b8bd4f0da746c775a0eb39e1fe381344 | S5 constant-field genus comparison proof via constant-field place lifting, divisor mapDomain, index-of-specialty and Riemann–Roch dimension equality |
| Theorems/Thm_AlgebraicCurve_le_genusFF_of_constantFieldExtension_of_isAlgClosed.lean | 940465d32d8a8355aa9bc094a6d0cd41089530cd | S5 constant-field genus comparison: lower function-field genus is no greater than the upper extension genus |
| P2M/Sol/S_AlgebraicCurve_le_genusFF_of_constantFieldExtension_of_isAlgClosed.lean | deedf87ec2f94ef7b36c5b7e493345d163aa23fa | S5 constant-field genus comparison proof via Stichtenoth genus divisor transport and Riemann–Roch index bounds |

## 72. File-level pins for S5 constant-field genus comparison and Stichtenoth support (§6.97)

All fourteen entries are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_Place_exists_comap_algebraMap_eq_of_constantFieldExtension_of_isAlgClosed.lean | 3b260290746ca8a6f28d2ffee45fb9c6b396b75d | S5 constant-field genus dependency: unique place lift across the constant-field extension with valuation-order preservation |
| P2M/Sol/S_AlgebraicCurve_Place_exists_comap_algebraMap_eq_of_constantFieldExtension_of_isAlgClosed.lean | 30f1d4c95cb07e396670bfa2b86daa1965f98b1d | S5 proof of unique place extension under algebraically closed constants, using separable transcendental coordinates and valuation extension |
| Theorems/Thm_AlgebraicCurve_ell_mapDomain_eq_of_constantFieldExtension_of_isAlgClosed.lean | 060ac62c844a18df06b4cecc0f997f490e5ac4bc | S5 constant-field genus dependency: Riemann–Roch dimension invariance for divisor mapDomain under the lifted places |
| P2M/Sol/S_AlgebraicCurve_ell_mapDomain_eq_of_constantFieldExtension_of_isAlgClosed.lean | 977aabb8cf5a6f30b6ec94317b6dfd16fbf663f0 | S5 proof of Riemann–Roch dimension invariance by trace-dual span and adele-bounded quotient comparison |
| Theorems/Thm_AlgebraicCurve_exists_indexOfSpecialty_mapDomain_eq_zero_of_constantFieldExtension_of_isAlgClosed.lean | 04c590e15c7119eb737918c4f2bc3c8a5628e629 | S5 constant-field genus dependency: existence of a divisor whose lifted mapDomain has zero index of speciality |
| P2M/Sol/S_AlgebraicCurve_exists_indexOfSpecialty_mapDomain_eq_zero_of_constantFieldExtension_of_isAlgClosed.lean | f6570ee65a985746f014ad551de8dbe53c1fa62b | S5 proof constructing an index-zero divisor through the Stichtenoth genus and degree-one-place inputs |
| Theorems/Thm_AlgebraicCurve_indexOfSpecialty_eq_zero_of_genusReached.lean | 817a68cf44354c63e5172e7b272d47057d47a81c | S5 theorem reducing a Riemann-genus-reached divisor to zero index of speciality |
| P2M/Sol/S_AlgebraicCurve_indexOfSpecialty_eq_zero_of_genusReached.lean | 35a12b6c3c420d7eedef34f1af5f2e3cc673bc86 | S5 proof of zero index of speciality from genus reached and finite-dimensional zero-divisor L-space |
| Theorems/Thm_AlgebraicCurve_Place_deg_eq_one_of_isAlgClosed_of_finite.lean | c670d924e5ef5e3ddecf76c3cd08d87501088ab6 | S5 theorem that finite residue places over algebraically closed constants have degree one |
| P2M/Sol/S_AlgebraicCurve_Place_deg_eq_one_of_isAlgClosed_of_finite.lean | 0ed67b566e5008a4a9c932655e92a8b29f5ca228 | S5 short proof of degree one from algebraic closedness and finite residue degree |
| Theorems/Thm_AlgebraicCurve_finiteDimensional_lSpace.lean | ac1d65646ef4048bc38dee9d2f9dff211a9adeb9 | S5 theorem propagating finite dimensionality from the zero-divisor L-space to every divisor L-space |
| P2M/Sol/S_AlgebraicCurve_finiteDimensional_lSpace.lean | 7394318da82786bf2388bc7303eda4c25a4f45c8 | S5 proof of finite-dimensional Riemann–Roch spaces via bounded adeles and the global function subspace |
| Theorems/Thm_AlgebraicCurve_exists_riemannGenusReachedAt_nsmul_single_of_stichtenothGenusExists.lean | 01fcb03b56b1e07e62445205b10051f384559c10 | S5 auxiliary theorem producing a genus-reached multiple of a single place from Stichtenoth genus existence |
| P2M/Sol/S_AlgebraicCurve_exists_riemannGenusReachedAt_nsmul_single_of_stichtenothGenusExists.lean | ab845c51c88e1083889b451dd27953c697dc5464 | S5 short proof reducing the Stichtenoth genus witness to a multiple of a single place |

## 73. File-level pins for S5 constant-field linear independence and Riemann–Roch support (§6.98)

All fourteen entries are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_linearIndependent_of_constantFieldExtension_of_isAlgClosed.lean | 2cf995f8d67dee4d317a39941e5aac49162ec81d | S5 constant-field genus support: linear independence is preserved when extending algebraically closed constants |
| P2M/Sol/S_AlgebraicCurve_linearIndependent_of_constantFieldExtension_of_isAlgClosed.lean | 32155d675f7bfff07c0a27a1fbd426cc216c8435 | S5 proof of constant-field linear independence using a separating transcendental and coefficient independence |
| Theorems/Thm_AlgebraicCurve_Place_exists_toValuationSubring_eq_comap_ringHom_of_isSeparable.lean | 3fcae882f984edc3cc5ba17be2d35722cbe29e9a | S5 constant-field genus support: constructs a place whose valuation subring is the pullback of a target valuation under a separable finite-type field map |
| P2M/Sol/S_AlgebraicCurve_Place_exists_toValuationSubring_eq_comap_ringHom_of_isSeparable.lean | d8799c71b950df08d1a6de44a3c4c8bbe1007fdf | S5 proof of valuation-subring pullback place construction from a transcendental generator and separable finite extension |
| Theorems/Thm_AlgebraicCurve_exists_finiteDimensional_isSeparable_adjoin_of_constantFieldExtension_of_isAlgClosed.lean | 8c8d33f4a5a9b5f720c0680971b4bbcf3c440e4e | S5 constant-field genus support: chooses a transcendental generator whose induced finite function-field extension is separable |
| P2M/Sol/S_AlgebraicCurve_exists_finiteDimensional_isSeparable_adjoin_of_constantFieldExtension_of_isAlgClosed.lean | ec83869b622da113bf978aa13cde16e7fed3c36d | S5 proof of separable transcendental generator existence using algebraically closed perfect constants |
| Theorems/Thm_AlgebraicCurve_mem_span_range_algebraMap_of_constantFieldExtension_of_isAlgClosed.lean | bea194d79386ab62b4c7a8ffe354352b9755ad42 | S5 constant-field genus support: trace-span criterion for elements regular at all non-lifted places |
| P2M/Sol/S_AlgebraicCurve_mem_span_range_algebraMap_of_constantFieldExtension_of_isAlgClosed.lean | 92e26f9b9796e148a47512eb26f007f74cabd4c1 | S5 proof of the constant-field span criterion through trace-dual basis and valuation regularity |
| Theorems/Thm_AlgebraicCurve_lSpace_mapDomain_subset_span_image_lSpace_of_constantFieldExtension_of_isAlgClosed.lean | 7eb066c97dbc8c629e9acd19af1bfe3f427170ea | S5 constant-field genus support: upper L-space after divisor mapDomain lies in the span of the lower L-space image |
| P2M/Sol/S_AlgebraicCurve_lSpace_mapDomain_subset_span_image_lSpace_of_constantFieldExtension_of_isAlgClosed.lean | 61ace4f720fd444be5bff2ede8425c92f0af1919 | S5 proof of L-space mapDomain span inclusion from the constant-field span criterion and Riemann–Roch membership |
| Theorems/Thm_AlgebraicCurve_exists_indexOfSpecialty_nsmul_single_eq_zero_of_genusReached.lean | 2dd71c3563a25b79b072c56cd0ef6c739c7a1687 | S5 constant-field genus support: finds a multiple of a single place with zero index of speciality from a genus-reached divisor |
| P2M/Sol/S_AlgebraicCurve_exists_indexOfSpecialty_nsmul_single_eq_zero_of_genusReached.lean | 74519a7ada70855eeebd4c7327dbeefb4d594546 | S5 proof of the zero-index single-place multiple using finite-dimensional omega-space support |
| Theorems/Thm_AlgebraicCurve_omegaSpace_finite_of_genusReached.lean | 7fd8b2eb6cfc50fa573809f8d9c105b1bbafe8e8 | S5 supporting theorem: finite dimensionality of the omega space under a genus-reached hypothesis |
| P2M/Sol/S_AlgebraicCurve_omegaSpace_finite_of_genusReached.lean | ec2cb48f6fdd12b117545a81cccdd78527b8ba9d | S5 supporting proof of omega-space finite dimensionality using the genus-reached adele/Riemann–Roch argument |

## 74. File-level pins for S5 Riemann–Roch coefficient and valuation-sum dependencies (§6.99)

All four entries are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicCurve_mem_riemannRochSpace_of_sum_basis_smul_algebraMap_mem_mapDomain.lean | 567398ca76ddaa24015b4d00488e7f52c6698949 | S5 recursive Riemann–Roch dependency (§6.99): recovers lower Riemann–Roch-space membership of each coefficient from an upper-space linear combination (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_mem_riemannRochSpace_of_sum_basis_smul_algebraMap_mem_mapDomain.lean | ac99daeeb7e62801c8d22ded02ab7767adcbfb18 | S5 recursive Riemann–Roch dependency (§6.99): recovers lower Riemann–Roch-space membership of each coefficient from an upper-space linear combination (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_sum_algebraMap_mul_le_ord_of_linearIndependent_of_constantFieldExtension.lean | 1c34901fede569a948ef21c067e19de09ec9ded2 | S5 recursive Riemann–Roch dependency (§6.99): valuation-order bound and nonvanishing for sums with linearly independent constant coefficients (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_sum_algebraMap_mul_le_ord_of_linearIndependent_of_constantFieldExtension.lean | 222e350c6e8bd17974c36402a361b433370a8bc5 | S5 recursive Riemann–Roch dependency (§6.99): valuation-order bound and nonvanishing for sums with linearly independent constant coefficients (proof) |

## 75. Period-lattice quotient and torsion-cardinality source pins (§6.100)

All thirty theorem/solution entries and the definition below are source blobs at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ModularCurve_exists_injective_heckeEquivariant_addMonoidHom_jZero_quotient_periodLattice.lean | 99df9780a9eb534df3b9068dc7177d1de6b15e5d | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Hecke-equivariant injection of JZero into the dual cusp-form module modulo the period lattice. (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_injective_heckeEquivariant_addMonoidHom_jZero_quotient_periodLattice.lean | 741665889497b88de3a4a6e1dff6e59732db9c56 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Hecke-equivariant injection of JZero into the dual cusp-form module modulo the period lattice. (proof) |
| Theorems/Thm_ModularCurve_exists_injective_heckeEquivariant_addMonoidHom_jZero_pic0_complex.lean | 9abd65cc35f68c30363181eee37a301ca4c69bd1 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Hecke-equivariant injection from JZero to Pic0 over the complex Laurent base change. (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_injective_heckeEquivariant_addMonoidHom_jZero_pic0_complex.lean | b2a5dcfdfcd1dcf3169b834b2f095cbcf1086126 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Hecke-equivariant injection from JZero to Pic0 over the complex Laurent base change. (proof) |
| Theorems/Thm_ModularCurve_exists_injective_heckeEquivariant_addMonoidHom_pic0_complex_quotient_periodLattice.lean | cc337d09304510479e74dafbb89251f9c6bcda25 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Injective Hecke-equivariant hom from the complex Pic0 group to the dual cusp-form quotient by periods. (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_injective_heckeEquivariant_addMonoidHom_pic0_complex_quotient_periodLattice.lean | 8412143544d43d868cf7d941bcbd1769540917a | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Injective Hecke-equivariant hom from the complex Pic0 group to the dual cusp-form quotient by periods. (proof) |
| Theorems/Thm_ModularCurve_exists_heckeEquivariant_addEquiv_pic0_complex_quotient_periodLattice.lean | 76a945421a83ac052f9e349d701a61cb7113c4ad | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Hecke-equivariant Pic0/period-quotient equivalence through the complex-place dictionary and Abel–Jacobi period map. (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_heckeEquivariant_addEquiv_pic0_complex_quotient_periodLattice.lean | ecb908726b45c89dc253cf09b4c8e63cc36df2bd | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Hecke-equivariant Pic0/period-quotient equivalence through the complex-place dictionary and Abel–Jacobi period map. (proof) |
| Theorems/Thm_ModularCurve_exists_basis_periodLattice_linearIndependent_real_span_eq_top.lean | 822b44d1cf6ddb108b330b89ce0c17d96a2ede73 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Integral basis of the period lattice whose image is real-linearly independent and spans the ambient real space. (theorem wrapper) |
| P2M/Sol/S_ModularCurve_exists_basis_periodLattice_linearIndependent_real_span_eq_top.lean | 11e9dd5b0ec5f2bd395c58fe13f6e749d3d4f26d | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Integral basis of the period lattice whose image is real-linearly independent and spans the ambient real space. (proof) |
| Theorems/Thm_Submodule_natCard_torsionBy_quotient_eq_pow_finrank.lean | 60e2ae12819f7628f78dfb1dbb5af745071ef669 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Exact cardinality of n-torsion in a quotient by a finite free Z-lattice. (theorem wrapper) |
| P2M/Sol/S_Submodule_natCard_torsionBy_quotient_eq_pow_finrank.lean | 0c8326b3f6e40ca9a6b400b25f8f9fd797fa7128 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Exact cardinality of n-torsion in a quotient by a finite free Z-lattice. (proof) |
| Theorems/Thm_AlgebraicCurve_Divisor_exists_torsion_descent_of_constantFieldExtension_of_finite.lean | 5502731801801b6315b2324cf0ce88ed4688cd1a | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Descends an n-torsion divisor-principality relation across a finite constant-field extension. (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Divisor_exists_torsion_descent_of_constantFieldExtension_of_finite.lean | 110de72988aa404fc795e70d30f3c6c0510874e5 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Descends an n-torsion divisor-principality relation across a finite constant-field extension. (proof) |
| Theorems/Thm_AlgebraicCurve_Place_deg_eq_one_iff_surjective_algebraMap_residueField.lean | 953d29750be59eadef04ba7c225a0eaf5eb0efed | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Characterizes degree-one places by surjectivity of the constant field map into the residue field. (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_deg_eq_one_iff_surjective_algebraMap_residueField.lean | e7ef78a81d7aead56a050f4ee8c0881407f55283 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Characterizes degree-one places by surjectivity of the constant field map into the residue field. (proof) |
| Theorems/Thm_AlgebraicCurve_ell_le_ell_sub_single_add_deg.lean | f70f102c2ad4a9bc0fa49b7b8fffd9e4002724d9 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): One-place Riemann–Roch dimension inequality. (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_ell_le_ell_sub_single_add_deg.lean | c3d42b07c01917b6712ccb7b693f625f78ba9672 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): One-place Riemann–Roch dimension inequality. (proof) |
| Theorems/Thm_AlgebraicCurve_RationalFunctionField_finiteDimensional_lSpace_zero_of_constantsAreBase.lean | e42064581f0acc7187b29627fe4b727d627620fc | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Finite-dimensionality of the zero-divisor L-space for a rational-function field when constants are the base field. (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_RationalFunctionField_finiteDimensional_lSpace_zero_of_constantsAreBase.lean | cbe11c0f6e81d9a03b9f948c14e0ea4818f0f379 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Finite-dimensionality of the zero-divisor L-space for a rational-function field when constants are the base field. (proof) |
| Theorems/Thm_AlgebraicCurve_lSpace_eq_bot_of_degree_neg.lean | fa5ccd8ced16502f832785c17ac5cd7a68567795 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Vanishing of divisor L-spaces for negative-degree divisors. (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_lSpace_eq_bot_of_degree_neg.lean | 5cc3a204f1746460d37480a724acd496b685ed1b | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Vanishing of divisor L-spaces for negative-degree divisors. (proof) |
| Theorems/Thm_AlgebraicCurve_Place_ord_smul_of_ne_zero.lean | b4d98c3d5d59b200e14f3a1e3dc1686b1ca506ff | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Place order is invariant under multiplication by a nonzero base-field scalar. (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_ord_smul_of_ne_zero.lean | b4d4f714f82e999baf184370ce0150e8993a26a6 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Place order is invariant under multiplication by a nonzero base-field scalar. (proof) |
| Theorems/Thm_AlgebraicCurve_Place_mk_mem_maximalIdeal_iff.lean | a060fab160e20434602fc475cba69e2f09662654 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Characterizes maximal-ideal membership in a place valuation ring by zero or positive order. (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_Place_mk_mem_maximalIdeal_iff.lean | d63a0c2b963a48e82ee093d92695e0281dcbf098 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Characterizes maximal-ideal membership in a place valuation ring by zero or positive order. (proof) |
| Theorems/Thm_IsAlgClosed_exists_algEquiv_apply_eq_add_algebraMap_of_transcendental.lean | b830a0a96a1f750d508f1f5af3e41fe99e14b297 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Automorphism of an algebraically closed extension translating a transcendental element by a base-field scalar. (theorem wrapper) |
| P2M/Sol/S_IsAlgClosed_exists_algEquiv_apply_eq_add_algebraMap_of_transcendental.lean | b659a61f8b4443b90fddd3c866b37e1a79ec3c69 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Automorphism of an algebraically closed extension translating a transcendental element by a base-field scalar. (proof) |
| Theorems/Thm_AlgebraicCurve_SemilinearAut_exists_baseAut_eq_of_constantFieldExtension.lean | 19214bf9bd31aef5de4378b1ef5aa9553ff42578 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Lifts a base-field automorphism to a semilinear automorphism of the function-field extension. (theorem wrapper) |
| P2M/Sol/S_AlgebraicCurve_SemilinearAut_exists_baseAut_eq_of_constantFieldExtension.lean | 99f0042cfaed5b01f5adfe55cfceba30ab412502 | S5 period-lattice quotient/torsion-cardinality dependency (§6.100): Lifts a base-field automorphism to a semilinear automorphism of the function-field extension. (proof) |
| Definitions/Def_AlgebraicCurve_PoleDivisorPackage.lean | d9bfb4cc7f834f8d4529b63ef4e3d3012fe9a120 | S5 definition dependency (§6.100): packages a transcendence tower, pole divisor and linearly independent L-space family. |

## 76. Henselian finite-part idempotent decomposition (§6.101)

Both theorem/solution source blobs are from `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_HenselianLocalRing_exists_isIdempotentElem_moduleFinite_quotient_of_quasiFinite.lean | 44833aea0a900b4bd8cc3bff9547494e94b1bfa6 | Henselian idempotent decomposition: finite quotient component for a finite-type quasi-finite algebra (theorem wrapper). |
| P2M/Sol/S_HenselianLocalRing_exists_isIdempotentElem_moduleFinite_quotient_of_quasiFinite.lean | 8f2f98839970fae39c9f927ad64c5aca5a2c8b78 | Uses the unique idempotent lift from a finite quotient to construct the finite summand (proof). |

The solution's only direct custom theorem import is `HenselianLocalRing.existsUnique_isIdempotentElem_mk_eq_of_moduleFinite`, whose theorem/solution pair was already pinned. That solution's direct étale-lifting theorem input was also already pinned. The new 241-line solution contains no `sorry`, `admit` or local `axiom` declaration. This closes the selected direct-import edge only; deeper Henselian polynomial lifting and standard-smooth presentation remain open.

## 77. Regular-local depth and patching-system types (§6.102)

| External source file | Blob SHA | Role |
|---|---|---|
| Definitions/Def_Patching_SystemTypes.lean | 013e3b7dfa5db55021deb21f3ea7108f0c0ed9aa | Defines `Module.depth`, `IsAdicTopology`, `Algebra.TopologicallyFG`, and uniformly-bounded-rank/patching-system predicates imported by the regular-local depth theorem and its solution. |

The 59-line definition file imports only Mathlib modules. Both `Thm_IsRegularLocalRing_depth_self_eq_ringKrullDim` and its paired solution import this definition; the wrapper and 2,707-line solution are already pinned with exact upstream SHA matches. The selected associated-prime, normal-localization and DVR theorem/solution files were also checked; their direct custom theorem imports are already pinned. This closes the missing direct definition edge only. The radical-colon-to-exact-colon argument, determinant trick, broader DVR-localization closure and full Mathlib replay remain open.

## 78. External Mathlib sources for DVR colon and determinant support (§6.103)

Both files are pinned at the Mathlib revision used by the immutable external FLT project: `leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d`.

| Mathlib source file | Blob SHA | Role |
|---|---|---|
| Mathlib/RingTheory/IntegralClosure/Algebra/Basic.lean | 18d7ea9e81a6550d1fce6cf7d1981be31ad60e99 | §6.103 external Mathlib source: invariant finite-submodule integrality criterion `isIntegral_of_smul_mem_submodule`, the determinant-trick step in the associated-prime-to-DVR argument. |
| Mathlib/RingTheory/DiscreteValuationRing/TFAE.lean | dc8da4b5591c2126eb7b18f4f9cfb7bd0a15ba64 | §6.103 external Mathlib source: `IsDiscreteValuationRing.TFAE`, used to infer the DVR property from principality of the maximal ideal. |

## 79. Henselian polynomial regular-local criterion and direct proof dependencies (§6.104)

All twelve theorem/solution source blobs below are from anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_IsLocalRing_isRegularLocalRing_of_formallySmooth_of_formallyUnramified_polynomial_of_henselianLocalRing.lean | 4d6182e88278ef0e78bfcbca4ddc446646e85a00 | S5 Henselian polynomial/regular-local dependency (§6.104): regular-local criterion for a polynomial algebra over a Henselian DVR under formal smoothness, formal unramifiedness and essential finite type (theorem wrapper) |
| P2M/Sol/S_IsLocalRing_isRegularLocalRing_of_formallySmooth_of_formallyUnramified_polynomial_of_henselianLocalRing.lean | 9c827ddeb763b0583ff59b4072a593f8a1ae6426 | S5 Henselian polynomial/regular-local dependency (§6.104): regular-local criterion for a polynomial algebra over a Henselian DVR under formal smoothness, formal unramifiedness and essential finite type (proof) |
| Theorems/Thm_HenselianLocalRing_existsUnique_section_and_ker_eq_span_of_formallySmooth_of_formallyUnramified.lean | 4af694c9f946b3ef31efcd8f1b52df17a61de72d | S5 Henselian polynomial/regular-local dependency (§6.104): unique Henselian section with prescribed residue and kernel generated by the lifted polynomial coordinate (theorem wrapper) |
| P2M/Sol/S_HenselianLocalRing_existsUnique_section_and_ker_eq_span_of_formallySmooth_of_formallyUnramified.lean | eb844b7dfc3fb43219f4a63bad0eb66507286491 | S5 Henselian polynomial/regular-local dependency (§6.104): unique Henselian section with prescribed residue and kernel generated by the lifted polynomial coordinate (proof) |
| Theorems/Thm_IsRegularLocalRing_quotient_span_singleton_map_of_leftInverse_of_irreducible.lean | ea4b67916d94db2c6089e539fb7f877158516003 | S5 Henselian polynomial/regular-local dependency (§6.104): regular-locality and dimension drop in a quotient by the image of a DVR uniformizer under a split map (theorem wrapper) |
| P2M/Sol/S_IsRegularLocalRing_quotient_span_singleton_map_of_leftInverse_of_irreducible.lean | c2b1f2f72d00e89ff856e8ac0040d0d2e58d4db1 | S5 Henselian polynomial/regular-local dependency (§6.104): regular-locality and dimension drop in a quotient by the image of a DVR uniformizer under a split map (proof) |
| Theorems/Thm_IsRegularLocalRing_isDomain_and_isIntegrallyClosed_of_ringKrullDim_le_one.lean | 8683cc65d2fae654877325385a0b401a4333ea3d | S5 Henselian polynomial/regular-local dependency (§6.104): regular local rings of Krull dimension at most one are domains and integrally closed (theorem wrapper) |
| P2M/Sol/S_IsRegularLocalRing_isDomain_and_isIntegrallyClosed_of_ringKrullDim_le_one.lean | b8051cec5a77f8cf665c2615b881d7aa97a27312 | S5 Henselian polynomial/regular-local dependency (§6.104): regular local rings of Krull dimension at most one are domains and integrally closed (proof) |
| Theorems/Thm_HenselianLocalRing_of_moduleFinite_of_isLocalRing.lean | 6c81d4bff7a647c42cf353973f31bcdda70afd0e | S5 Henselian polynomial/regular-local dependency (§6.104): Henselianity transfers to a finite local algebra over a Henselian ring (theorem wrapper) |
| P2M/Sol/S_HenselianLocalRing_of_moduleFinite_of_isLocalRing.lean | 2b6a7134c2225967c68d66f8bf20866a971c894f | S5 Henselian polynomial/regular-local dependency (§6.104): Henselianity transfers to a finite local algebra over a Henselian ring (proof) |
| Theorems/Thm_IsRegularLocalRing_quotient_span_singleton_of_notMem_sq_of_forall_minimalPrimes_notMem.lean | 78da589dd1a41a61cf21fc7d6904ac786756b26e | S5 Henselian polynomial/regular-local dependency (§6.104): regularity of a local quotient by an element in the maximal ideal but outside its square and all minimal primes (theorem wrapper) |
| P2M/Sol/S_IsRegularLocalRing_quotient_span_singleton_of_notMem_sq_of_forall_minimalPrimes_notMem.lean | f619812559ed440627c8fb12be726e66595c2578 | S5 Henselian polynomial/regular-local dependency (§6.104): regularity of a local quotient by an element in the maximal ideal but outside its square and all minimal primes (proof) |

## 80. Neron chart overlap, inertia and smooth-stalk proof dependencies (§6.105)

The thirteen source entries below are from anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2. The section-lifting wrapper is pinned from an earlier pass; this section adds its previously missing solution file only.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_ValuationSubring_exists_dvr_subring_mem_inertiaSubgroupIn_iff_forall_apply_eq.lean | a7d20145eebc30a7836c671a2f67289c7b2a1750 | S5 Neron-glue, overlap and inertia dependency (§6.105): constructs the DVR subring of the algebraic closure fixed by the inertia subgroup and characterizes its elements by inertia invariance (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_exists_dvr_subring_mem_inertiaSubgroupIn_iff_forall_apply_eq.lean | 445d272fe22f87084bf934fe9f102853cb5bf443 | S5 Neron-glue, overlap and inertia dependency (§6.105): constructs the DVR subring of the algebraic closure fixed by the inertia subgroup and characterizes its elements by inertia invariance (proof) |
| Theorems/Thm_ValuationSubring_valuation_sub_lt_one_of_mem_inertiaSubgroupIn.lean | d9a66936c98b6b28098eb9c873a414447810b2fd | S5 Neron-glue, overlap and inertia dependency (§6.105): shows an inertia automorphism changes an integral element by a difference of valuation strictly below one (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_valuation_sub_lt_one_of_mem_inertiaSubgroupIn.lean | 9eff43f5685b910cb046208fd2437b7468d60808 | S5 Neron-glue, overlap and inertia dependency (§6.105): shows an inertia automorphism changes an integral element by a difference of valuation strictly below one (proof) |
| Theorems/Thm_ValuationSubring_mem_inertiaSubgroupIn_of_valuation_sub_lt_one.lean | 494924ea9f089e7807fcd49cb383c758ac0613aa | S5 Neron-glue, overlap and inertia dependency (§6.105): recovers inertia subgroup membership from preservation of the valuation ring and strict valuation bounds on residue differences (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_mem_inertiaSubgroupIn_of_valuation_sub_lt_one.lean | 08254d5986e5dc765fbaece40a03750fc002b91a | S5 Neron-glue, overlap and inertia dependency (§6.105): recovers inertia subgroup membership from preservation of the valuation ring and strict valuation bounds on residue differences (proof) |
| Theorems/Thm_ValuationSubring_exists_ideal_ringOfIntegers_inertia_eq_map_restrictNormalHom.lean | 9bddf65fc5e17a3b454c8847654b8c37f00a2f67 | S5 Neron-glue, overlap and inertia dependency (§6.105): constructs a maximal ideal in a finite Galois ring of integers and identifies the induced inertia subgroup (theorem wrapper) |
| P2M/Sol/S_ValuationSubring_exists_ideal_ringOfIntegers_inertia_eq_map_restrictNormalHom.lean | 2c5489294ab41fc3c2dacc6af2efbe5924e138d4 | S5 Neron-glue, overlap and inertia dependency (§6.105): constructs a maximal ideal in a finite Galois ring of integers and identifies the induced inertia subgroup (proof) |
| Theorems/Thm_Algebra_Smooth_isDomain_and_isIntegrallyClosed_of_isLocalization_atPrime.lean | 3bbfac41f8559324a83c639601ac9d144c1545ac | S5 Neron-glue, overlap and inertia dependency (§6.105): proves that prime localizations of smooth algebras over a UFD are domains and integrally closed via an etale localization (theorem wrapper) |
| P2M/Sol/S_Algebra_Smooth_isDomain_and_isIntegrallyClosed_of_isLocalization_atPrime.lean | 7ebfa163dd51cc50caaef0dc892258b4352bbe99 | S5 Neron-glue, overlap and inertia dependency (§6.105): proves that prime localizations of smooth algebras over a UFD are domains and integrally closed via an etale localization (proof) |
| Theorems/Thm_Algebra_Etale_isDomain_and_isIntegrallyClosed_of_isLocalization_atPrime.lean | 2302f67fa92ac5da92650386ffa29c00dbf1fe23 | S5 Neron-glue, overlap and inertia dependency (§6.105): proves that prime localizations of etale algebras over integrally closed domains are domains and integrally closed (theorem wrapper) |
| P2M/Sol/S_Algebra_Etale_isDomain_and_isIntegrallyClosed_of_isLocalization_atPrime.lean | f9ef98209ed98f5cb7a3ea34e59c281f1bfa317f | S5 Neron-glue, overlap and inertia dependency (§6.105): proves that prime localizations of etale algebras over integrally closed domains are domains and integrally closed (proof) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_section_comp_eq_of_exists_specMap_comp_eq_of_isLocalHom.lean | 1f0883839bfd11199b613ffeead139db57e88373 | S5 Neron-glue, overlap and inertia dependency (§6.105): proof body for the previously pinned section-lifting wrapper, reducing to the closed-range section criterion (proof) |

## 82. Generic-graph image, birational DVR-stalk and fromSpecStalk chart-extension dependencies (§6.107)

All twenty theorem/solution entries and the WeakNeronModel definition below are from anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_NeronModelInfra_isIso_stalkMap_imageInc_fst_of_fst_eq.lean | 180541e539cf55d90d29e20108cb7464646b5b55 | isomorphism of the stalk map from the scheme-theoretic image into the pullback along a morphism whose first projection agrees |
| P2M/Sol/S_NeronModelInfra_isIso_stalkMap_imageInc_fst_of_fst_eq.lean | 816b77ea630568baf30b1ba29aa9fbd166d136fb | proof of the generic-point stalk-image isomorphism using integral image and the DVR stalk criterion |
| Theorems/Thm_NeronModelInfra_exists_nhds_extension_chart_of_catchesIndexOnePoints.lean | 7aea691de198b5d6d442cb2a74bc0820f8a75865 | extends a generic-fibre chart map to a neighbourhood of a closed-fibre point under the index-one catch condition |
| P2M/Sol/S_NeronModelInfra_exists_nhds_extension_chart_of_catchesIndexOnePoints.lean | 400b953ae7f1bc3f8653f82e1b00ec3b5f1e14b2 | proof of the chart-neighbourhood extension using the index-one stalk, fromSpecStalk spreading and irreducible-component control |
| Theorems/Thm_AlgebraicGeometry_Scheme_Hom_eq_of_fromSpecStalk_genericPoint_comp_eq.lean | 9049dc1312c7b954af905a980ccc65c4834d757e | identifies scheme morphisms from the generic-point composite on a local Spec stalk |
| P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_eq_of_fromSpecStalk_genericPoint_comp_eq.lean | 027ffb4b51b7a39f99091ade06d024cf61d776d0 | proof of equality of scheme morphisms from a generic-point stalk comparison |
| Theorems/Thm_NeronModelInfra_isIndexOneExtension_stalk_of_smooth_of_forall_specializes.lean | 5434022fc6a2a9a12065306049e297cb9cb8bf80 | shows the relevant local extension ring is index one under smoothness and specialization hypotheses |
| P2M/Sol/S_NeronModelInfra_isIndexOneExtension_stalk_of_smooth_of_forall_specializes.lean | 10d3a68fcdff4602eb9068ab1ccabe1501144aac | proof of index-one local extension using smooth DVR stalks and regular-local ring criteria |
| Theorems/Thm_NeronModelInfra_not_mem_closure_image_fst_closure_range_of_forall_not_exists_extension_of_isIntegral.lean | 2d55f901d4fcb46f05addfcc0af07e4e3e3ddc9c | shows a closed-fibre point is outside the closure of the scheme-theoretic image range when no local extension exists |
| P2M/Sol/S_NeronModelInfra_not_mem_closure_image_fst_closure_range_of_forall_not_exists_extension_of_isIntegral.lean | d867f40685bd22c1bdc05f5117609df4d2519b4d | proof of the integral closed-range obstruction through the stalk-image isomorphism and neighbourhood extension |
| Definitions/Def_NeronModelInfra_WeakNeronModel.lean | 317269f696f1554debb2c7fb1b7c3536ab96d65d | definition package for weak Neron models, including the generic-fibre morphism, special-fibre data and model conditions |
| Theorems/Thm_NeronModelInfra_exists_nhds_extension_of_isIso_stalkMap_imageInc_fst.lean | 564db42fb8676ea18105de191c368cccbe6dda71 | extends the generic-fibre comparison to a neighbourhood from an isomorphism on a stalk of the image inclusion |
| P2M/Sol/S_NeronModelInfra_exists_nhds_extension_of_isIso_stalkMap_imageInc_fst.lean | 07494ee7a82c75fc902e5c0c56f388755e117bc8 | constructs the local extension by the open-immersion criterion for an isomorphism on a stalk |
| Theorems/Thm_NeronModelInfra_isOpenImmersion_toImage_and_range_toImage_and_range_imageInc_of_genericFibre.lean | 10189dea7b53015a24f5bcf75640dcec14b49dd4 | identifies the image closure of the generic-fibre pullback map as an open immersion with the prescribed range |
| P2M/Sol/S_NeronModelInfra_isOpenImmersion_toImage_and_range_toImage_and_range_imageInc_of_genericFibre.lean | 66c446ea83ac212aecb50b2de88319aab53ff7c1 | proof of the open-immersion and image-range description over the generic fibre |
| Theorems/Thm_AlgebraicGeometry_mem_image_of_mem_closure_image_of_forall_specializes.lean | 1175ce18b7685c06096083ef5bf990149d78d9a1 | constructible-image closure criterion when the target point specializes to every point in the image |
| P2M/Sol/S_AlgebraicGeometry_mem_image_of_mem_closure_image_of_forall_specializes.lean | ed27737adfb66c88cc7718d85332d1b67c9ca1d3 | proof of the constructible-image closure criterion by constructible induction |
| Theorems/Thm_NeronModelInfra_not_mem_closure_image_fst_closure_range_of_forall_not_exists_extension.lean | 3d31eb29a36786ee821f1fa91006797895a898d1 | closed-range obstruction for a pair of generic-fibre charts under the no-local-extension hypothesis |
| P2M/Sol/S_NeronModelInfra_not_mem_closure_image_fst_closure_range_of_forall_not_exists_extension.lean | 6f597e98a36a8645af81ab75ed840758a0e780bc | proof of the general closed-range obstruction from the integral case and smooth-stalk properties |
| Theorems/Thm_Topology_IsConstructible_mem_of_mem_closure_of_forall_specializes.lean | 698ba20cf6051b34385eee96de71ddded2baee81 | constructible subsets contain specialization-stable points lying in their closure |
| P2M/Sol/S_Topology_IsConstructible_mem_of_mem_closure_of_forall_specializes.lean | 5396e279fd36459076e3fde56e7f3479f321dc91 | proof by Boolean-sublattice induction over constructible sets |

## 83. Relative-group-law image and closed-immersion support (§6.108)

All eight theorem/solution source blobs below are from anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_isClosed_range_of_forall_schemeHomOverComp_mul_eq_of_isAlgClosed.lean | d95b12ef850e04ed11ced6cc2a2bb2e3ac551b96 | closed range of a locally finite type quasi-compact homomorphism of relative group laws over an algebraically closed field |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_isClosed_range_of_forall_schemeHomOverComp_mul_eq_of_isAlgClosed.lean | c078855ccd2e1a3e108c6d6afff885eece078e0b | proof of closedness of the range using the relative-group-law correction isomorphism |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_isClosedImmersion_of_mono_of_forall_schemeHomOverComp_mul_eq_of_isAlgClosed.lean | 5b69966bc03c77741e7d0f5611c06c2888cb6850 | closed immersion for a monomorphism of relative group laws with reduced source |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_isClosedImmersion_of_mono_of_forall_schemeHomOverComp_mul_eq_of_isAlgClosed.lean | 0dea18c12775d33ba20128174bfe21976b880244 | proof reducing closed immersion to closed range, the induced image relative group law and a flat open preimage |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_image_of_homomorphism_of_flat.lean | 9177499d52f10293e7f463e198c28a83e7346439 | induced relative group law on the scheme-theoretic image of a flat quasi-compact homomorphism |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_image_of_homomorphism_of_flat.lean | 422478e6024b664c9bf290d641815dfe646f953d | construction of the relative group law on the scheme-theoretic image, preserving commutativity |
| Theorems/Thm_AlgebraicGeometry_exists_nonempty_flat_preimage_iota_comp_of_isReduced_of_locallyOfFiniteType.lean | 802b3608df26b3d13a724df8bd2930ac3d0591eb | nonempty open subset of the base over which the preimage morphism is flat |
| P2M/Sol/S_AlgebraicGeometry_exists_nonempty_flat_preimage_iota_comp_of_isReduced_of_locallyOfFiniteType.lean | 22bb47447cdf1aea199724e7cf5070bdd2ed4f7a | proof of a nonempty flat open preimage by generic flatness |

## 84. Cohen–Macaulay depth, local dimension and prime-height dependencies (§6.109)

All ten theorem/solution source blobs below are from anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_IsLocalRing_ringKrullDim_quotient_span_singleton_add_one_of_forall_minimalPrimes_notMem.lean | e4c3177284564fe8e1db4d9338aa3bdfa5b078cd | local Noetherian dimension drop by a parameter outside every minimal prime: dim(R/(x)) + 1 = dim(R) |
| P2M/Sol/S_IsLocalRing_ringKrullDim_quotient_span_singleton_add_one_of_forall_minimalPrimes_notMem.lean | eba741894fe571eeefc14c863d4133455fa43f80 | proof of the local dimension drop for a parameter outside all minimal primes |
| Theorems/Thm_Module_depth_le_ringKrullDim_quotient_of_mem_associatedPrimes.lean | 0352b6b9b66844f6734f45e1911dcabd24b79b7c | bounds module depth by the Krull dimension of a quotient at an associated prime |
| P2M/Sol/S_Module_depth_le_ringKrullDim_quotient_of_mem_associatedPrimes.lean | cbfb5972ac35352fcb2f5f5321e289cc3028882a | proof of the depth bound at an associated prime |
| Theorems/Thm_Module_depth_quotSMulTop_succ_eq.lean | 34e65ddb881d39116f7215783692315b824f966a | depth drops by one after quotienting a finite module by a regular element in the maximal ideal |
| P2M/Sol/S_Module_depth_quotSMulTop_succ_eq.lean | d1ac4cfe0d9e733acf2bd4cfd9d620144ff0b48b | proof of the one-step depth drop for a regular quotient |
| Theorems/Thm_Module_depth_quotient_eq_depth.lean | c90929be6788eb9e1c6e3d7ce1789b733dadeb2f | depth is unchanged when the module is viewed over a local quotient ring |
| P2M/Sol/S_Module_depth_quotient_eq_depth.lean | 0b960085e6d5da705066670550016f65d91424cf | proof identifying depth over a quotient ring with depth over the original local ring |
| Theorems/Thm_Ideal_height_map_quotientMk_span_singleton_add_one.lean | cc271a938644bee012b8af23fef2d0f7e06e1f4c | prime-ideal height drops by one after quotienting by an element outside every smaller minimal prime |
| P2M/Sol/S_Ideal_height_map_quotientMk_span_singleton_add_one.lean | 793a838e2184c35a643c1321787f186ae180c892 | proof of the prime-ideal height drop, using the local dimension-drop theorem |

## 85. Fppf action, kernel-pair quotient and saturated-slice dependencies (§6.110)

The 77 source entries below are from anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_fppf_quotient_of_sliceQuotient.lean | 8dd15aceeddba1b2ed6c7842c658b5c79be4c339 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_fppf_quotient_of_sliceQuotient (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_fppf_quotient_of_sliceQuotient.lean | 75419556c372c455e5ca078bc6b206fdd3cf7d45 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_fppf_quotient_of_sliceQuotient (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_fppf_quotient_of_isClosedImmersion_of_isAlgClosed.lean | f9c64f2150545354f0a2e2f00b2768dfd5a59381 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_fppf_quotient_of_isClosedImmersion_of_isAlgClosed (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_fppf_quotient_of_isClosedImmersion_of_isAlgClosed.lean | 1951a94660e06717c60e22811176ceca7a4e0c5c | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_fppf_quotient_of_isClosedImmersion_of_isAlgClosed (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_forall_exists_opens_saturated_fppf_quotient_of_isAlgClosed.lean | 9d097882eb1eb5367b7615dd1fd3988e37c15914 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_forall_exists_opens_saturated_fppf_quotient_of_isAlgClosed (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_forall_exists_opens_saturated_fppf_quotient_of_isAlgClosed.lean | adc1be5ff9fe4f932bc7ac7e4c9f0e951ec411f4 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_forall_exists_opens_saturated_fppf_quotient_of_isAlgClosed (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_fppf_quotient_isPullback_action_of_isClosedImmersion.lean | 77eb82a27813b9eaed700ce8e8af35d2a2c7c7b0 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_fppf_quotient_isPullback_action_of_isClosedImmersion (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_fppf_quotient_isPullback_action_of_isClosedImmersion.lean | 76b4492d275446acb5f58419289750a8e38a832b | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_fppf_quotient_isPullback_action_of_isClosedImmersion (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_fppf_quotient_of_forall_exists_quotient_restrict.lean | 8800759a911ecddc2f6466a5d184907d2955649e | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Scheme_exists_fppf_quotient_of_forall_exists_quotient_restrict (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_fppf_quotient_of_forall_exists_quotient_restrict.lean | f7df904e2c03643a45c9c30286afd2f97131b29e | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Scheme_exists_fppf_quotient_of_forall_exists_quotient_restrict (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_action_shear_and_equivalence_of_isClosedImmersion.lean | 10e642d4da442d1c218cebc0ccb61e9d02b1a7f9 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_action_shear_and_equivalence_of_isClosedImmersion (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_action_shear_and_equivalence_of_isClosedImmersion.lean | 32564c942645c0c4f450f0b40f809604ba10a96b | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_action_shear_and_equivalence_of_isClosedImmersion (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_finiteLocallyFree_sliceRelation_of_etale.lean | 0c7223697b6ac000f6121b256ec163526b57293a | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_finiteLocallyFree_sliceRelation_of_etale (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_finiteLocallyFree_sliceRelation_of_etale.lean | 07542674ffec4af05ef5802e1a42c937c22cdb1e | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_saturated_finiteLocallyFree_sliceRelation_of_etale (proof) |
| Theorems/Thm_AlgebraicGeometry_Flat_of_comp_of_flat_of_surjective.lean | 9f511f0937021db30e79fcc951b653d193f4a052 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Flat_of_comp_of_flat_of_surjective (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Flat_of_comp_of_flat_of_surjective.lean | 5405a46f2da50d9ec1f1c2cc75807ebc8ab202eb | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Flat_of_comp_of_flat_of_surjective (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_quotient_of_finiteLocallyFree_equivalenceRelation.lean | efc92375d645d76e3402c0bc13a31da1e6637354 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Scheme_exists_quotient_of_finiteLocallyFree_equivalenceRelation (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_quotient_of_finiteLocallyFree_equivalenceRelation.lean | 46dfb2057f6e8f6482f854d392889f2705a3c482 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Scheme_exists_quotient_of_finiteLocallyFree_equivalenceRelation (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_isAffineOpen_subset_of_finite_of_isAffine.lean | d6a1db013e8949bc9d8226d93eabd9ea990b458e | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_exists_isAffineOpen_subset_of_finite_of_isAffine (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_isAffineOpen_subset_of_finite_of_isAffine.lean | f2da4dda62603203f3f733b93aeb7862ce50598f | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_exists_isAffineOpen_subset_of_finite_of_isAffine (proof) |
| Theorems/Thm_AlgebraicGeometry_isLocallyNoetherian_of_flat_of_surjective_of_quasiCompact.lean | ed9ffac838d6ceea1f71dc2f430437392df0f49e | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_isLocallyNoetherian_of_flat_of_surjective_of_quasiCompact (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_isLocallyNoetherian_of_flat_of_surjective_of_quasiCompact.lean | 96b45b515d402250c3e2f788da526ec891e8fadb | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_isLocallyNoetherian_of_flat_of_surjective_of_quasiCompact (proof) |
| Theorems/Thm_AlgebraicGeometry_locallyOfFinitePresentation_of_comp_eq_of_isLocallyNoetherian.lean | e6c50b8341d62d757ae5ab0a3ce11236f6798d80 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_locallyOfFinitePresentation_of_comp_eq_of_isLocallyNoetherian (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_locallyOfFinitePresentation_of_comp_eq_of_isLocallyNoetherian.lean | 1caeb4f780ca803fa10b80318c510a664a921742 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_locallyOfFinitePresentation_of_comp_eq_of_isLocallyNoetherian (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_isSeparated_and_quasiCompact_of_isPullback_action_of_surjective.lean | 2caadd6c80c9db2a43425aa0c8e339017ba9d9d9 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_isSeparated_and_quasiCompact_of_isPullback_action_of_surjective (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_isSeparated_and_quasiCompact_of_isPullback_action_of_surjective.lean | 12664052384110e87a259ad72fd50aa951917a9c | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_isSeparated_and_quasiCompact_of_isPullback_action_of_surjective (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_etale_isSeparated_quasiCompact_pullback_snd_action_slice.lean | 04d315711f77f1813f2d4dafda26881f5914ec67 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_etale_isSeparated_quasiCompact_pullback_snd_action_slice (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_etale_isSeparated_quasiCompact_pullback_snd_action_slice.lean | 46296ee8b87b6b3dfdeb497c471ff48cb8f25828 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_etale_isSeparated_quasiCompact_pullback_snd_action_slice (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_affine_etale_slice_of_isAlgClosed.lean | 6d1da9a6b63623b2dad718095fd897da878aadc4 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_affine_etale_slice_of_isAlgClosed (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_affine_etale_slice_of_isAlgClosed.lean | 58d73cdcc44ac7bbe3afb850da730b7d3c2cc4cc | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_affine_etale_slice_of_isAlgClosed (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_base_mem_of_forall_isFinite_morphismRestrict_le_of_stable.lean | 385a017d93546d5b963bd8ec175056dac9d7b2fd | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_base_mem_of_forall_isFinite_morphismRestrict_le_of_stable (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_base_mem_of_forall_isFinite_morphismRestrict_le_of_stable.lean | 1fabef8bf7d33d3495b5f56248ae45ce449d2257 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_base_mem_of_forall_isFinite_morphismRestrict_le_of_stable (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_iso_pullback_action_slice_swap.lean | f95eac1cfec45161cecd3d5c18936572600ee186 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_iso_pullback_action_slice_swap (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_iso_pullback_action_slice_swap.lean | 2241ff0098ca6f2c4cb9693ea3da066fdee7b478 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_iso_pullback_action_slice_swap (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_opens_isFinite_morphismRestrict_action_slice_maximal_stable.lean | ef70bce801278ef5e1aad1f3b7eb8d5ee2e6294b | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_isFinite_morphismRestrict_action_slice_maximal_stable (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_opens_isFinite_morphismRestrict_action_slice_maximal_stable.lean | 8e565e8379db181b3ee62d12bea48578a2fb61d9 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_isFinite_morphismRestrict_action_slice_maximal_stable (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_isFinite_flat_locallyOfFinitePresentation_pullback_action_slice_of_preimage_eq.lean | 6664347671610a26d35c6a7f81fc266b9f5280a2 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_isFinite_flat_locallyOfFinitePresentation_pullback_action_slice_of_preimage_eq (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_isFinite_flat_locallyOfFinitePresentation_pullback_action_slice_of_preimage_eq.lean | 77c01558893a7206175b592bc1090e1d1b0f050b | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_isFinite_flat_locallyOfFinitePresentation_pullback_action_slice_of_preimage_eq (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_preimage_eq_preimage_and_isFinite_pullback_snd_action_slice_of_stable.lean | 9dffd1d674c8317eefa0a53034c89e72b40412b8 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_preimage_eq_preimage_and_isFinite_pullback_snd_action_slice_of_stable (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_preimage_eq_preimage_and_isFinite_pullback_snd_action_slice_of_stable.lean | b0576e09f3f39a3f261d7ab136651059c0f04afe | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_preimage_eq_preimage_and_isFinite_pullback_snd_action_slice_of_stable (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_pullback_action_slice_mono_and_equivalence_of_preimage_eq.lean | 6d7f6f7f139d0cf654dd6387336ebdfba3bcb643 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_pullback_action_slice_mono_and_equivalence_of_preimage_eq (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_pullback_action_slice_mono_and_equivalence_of_preimage_eq.lean | 6820eaebfa8aebbc0db068702491b4cb66da683f | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_pullback_action_slice_mono_and_equivalence_of_preimage_eq (proof) |
| Theorems/Thm_AlgebraicGeometry_Flat_of_comp_of_isAffineHom_of_flat_of_surjective.lean | bd9de53f55d45539b8a822c5267d8785fc159b83 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Flat_of_comp_of_isAffineHom_of_flat_of_surjective (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Flat_of_comp_of_isAffineHom_of_flat_of_surjective.lean | f12e74b723329b29ba30d9737656dc1642792625 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Flat_of_comp_of_isAffineHom_of_flat_of_surjective (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_affine_quotient_of_finiteLocallyFree_equivalenceRelation.lean | 4aad967e839605ae336744e628071b1ae1a4d7f8 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Scheme_exists_affine_quotient_of_finiteLocallyFree_equivalenceRelation (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_affine_quotient_of_finiteLocallyFree_equivalenceRelation.lean | 076986cf9f7feb8a48764aad0dd3d1155a568232 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Scheme_exists_affine_quotient_of_finiteLocallyFree_equivalenceRelation (proof) |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_invariant_isAffineOpen_of_finiteLocallyFree_equivalenceRelation.lean | 456505ee482e3336bd11d63c91ddc63ccb681861 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Scheme_exists_invariant_isAffineOpen_of_finiteLocallyFree_equivalenceRelation (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_invariant_isAffineOpen_of_finiteLocallyFree_equivalenceRelation.lean | 24caf24da665e7295d7a047b25b4a742e6343eba | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_Scheme_exists_invariant_isAffineOpen_of_finiteLocallyFree_equivalenceRelation (proof) |
| Theorems/Thm_Module_Flat_of_flat_of_faithfullyFlat_right.lean | 8c607706a3cbfa32dbde43f3f93d3cfb3449557f | S5 fppf kernel-pair quotient/action dependency (§6.110): Module_Flat_of_flat_of_faithfullyFlat_right (theorem wrapper) |
| P2M/Sol/S_Module_Flat_of_flat_of_faithfullyFlat_right.lean | 4c9ba9d5d2e9c21cac3c0a0ae1aa8186d3f5c2f2 | S5 fppf kernel-pair quotient/action dependency (§6.110): Module_Flat_of_flat_of_faithfullyFlat_right (proof) |
| Theorems/Thm_RingHom_isPushout_eqLocus_of_finiteLocallyFree_equivalenceRelation.lean | d093a75932ea9b11d549dc9c183f632f804d3935 | S5 fppf kernel-pair quotient/action dependency (§6.110): RingHom_isPushout_eqLocus_of_finiteLocallyFree_equivalenceRelation (theorem wrapper) |
| P2M/Sol/S_RingHom_isPushout_eqLocus_of_finiteLocallyFree_equivalenceRelation.lean | b7ea1fe1892c200a9b309444df9d9a15b5ca2a77 | S5 fppf kernel-pair quotient/action dependency (§6.110): RingHom_isPushout_eqLocus_of_finiteLocallyFree_equivalenceRelation (proof) |
| Theorems/Thm_AlgebraicGeometry_LocallyQuasiFinite_exists_isFinite_morphismRestrict_of_irreducibleSpace.lean | 0c3f28cb748a2daf7b98f6ac22d0b64df6148256 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_LocallyQuasiFinite_exists_isFinite_morphismRestrict_of_irreducibleSpace (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_LocallyQuasiFinite_exists_isFinite_morphismRestrict_of_irreducibleSpace.lean | c2f994140f4e0360ce4d2c0e6e262df111e3c034 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_LocallyQuasiFinite_exists_isFinite_morphismRestrict_of_irreducibleSpace (proof) |
| Theorems/Thm_AlgebraicGeometry_exists_etale_opensInclusion_comp_of_formallyUnramified_stalkMap_of_smoothOfRelativeDimension.lean | d1cc76afaef474fc8ceab59e4d824ed61de290d0 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_exists_etale_opensInclusion_comp_of_formallyUnramified_stalkMap_of_smoothOfRelativeDimension (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_exists_etale_opensInclusion_comp_of_formallyUnramified_stalkMap_of_smoothOfRelativeDimension.lean | 11a425193f74983619f8204fa9a7d9b3e9610b95 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_exists_etale_opensInclusion_comp_of_formallyUnramified_stalkMap_of_smoothOfRelativeDimension (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_affine_formallyUnramified_stalkMap_action_one.lean | 9e5d51a5f241c14ca61c8cd8e846946cb3ca5ec7 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_affine_formallyUnramified_stalkMap_action_one (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_affine_formallyUnramified_stalkMap_action_one.lean | 2f84f052e8c3f5cdea1398be4b7d972b6fece73e | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_affine_formallyUnramified_stalkMap_action_one (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_opens_etale_preimage_snd_action_of_etale_nhds.lean | c9c2508a02c5e5e7cd7d8905a1a076146c7aa008 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_etale_preimage_snd_action_of_etale_nhds (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_opens_etale_preimage_snd_action_of_etale_nhds.lean | 905f578d3cd729ef8a8f82063a5dc902b6512721 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_exists_opens_etale_preimage_snd_action_of_etale_nhds (proof) |
| Theorems/Thm_Algebra_Etale_of_formallyUnramified_of_isStandardSmoothOfRelativeDimension.lean | 75aa8228796677b8bfcb617f82acbb5e9668f17c | S5 fppf kernel-pair quotient/action dependency (§6.110): Algebra_Etale_of_formallyUnramified_of_isStandardSmoothOfRelativeDimension (theorem wrapper) |
| P2M/Sol/S_Algebra_Etale_of_formallyUnramified_of_isStandardSmoothOfRelativeDimension.lean | 993f3567d1bfbe93cdedf4d04cbc17c862e19b07 | S5 fppf kernel-pair quotient/action dependency (§6.110): Algebra_Etale_of_formallyUnramified_of_isStandardSmoothOfRelativeDimension (proof) |
| Theorems/Thm_Algebra_FormallySmooth_etale_aeval_of_basis_kaehlerDifferential.lean | 0930a3409ad72d99e1a626e596fcf47c77c9193e | S5 fppf kernel-pair quotient/action dependency (§6.110): Algebra_FormallySmooth_etale_aeval_of_basis_kaehlerDifferential (theorem wrapper) |
| P2M/Sol/S_Algebra_FormallySmooth_etale_aeval_of_basis_kaehlerDifferential.lean | e2b69ca3d8922be2173d46aadc7f6f3ff1d6f924 | S5 fppf kernel-pair quotient/action dependency (§6.110): Algebra_FormallySmooth_etale_aeval_of_basis_kaehlerDifferential (proof) |
| Theorems/Thm_Algebra_QuasiFinite_exists_not_mem_finite_awayMap_of_mem_minimalPrimes.lean | 84c45925c1769703eb34d8ed5908aa0128fb5210 | S5 fppf kernel-pair quotient/action dependency (§6.110): Algebra_QuasiFinite_exists_not_mem_finite_awayMap_of_mem_minimalPrimes (theorem wrapper) |
| P2M/Sol/S_Algebra_QuasiFinite_exists_not_mem_finite_awayMap_of_mem_minimalPrimes.lean | d4eff6b7972ddc309c53ec208b31faa9f0f0cd5b | S5 fppf kernel-pair quotient/action dependency (§6.110): Algebra_QuasiFinite_exists_not_mem_finite_awayMap_of_mem_minimalPrimes (proof) |
| Theorems/Thm_AlgebraicGeometry_SmoothOfRelativeDimension_nonempty_basis_kaehlerDifferential_stalk.lean | 468dece1263f9ce418eb92f0838aedd174b6456c | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_SmoothOfRelativeDimension_nonempty_basis_kaehlerDifferential_stalk (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_SmoothOfRelativeDimension_nonempty_basis_kaehlerDifferential_stalk.lean | aef97e81142b074eba1e684970d660662a929c19 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_SmoothOfRelativeDimension_nonempty_basis_kaehlerDifferential_stalk (proof) |
| Theorems/Thm_AlgebraicGeometry_maximalIdeal_stalk_pullback_le_of_sections.lean | 4ba82d768e489b6ef9f5982d7198acb65ec5db96 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_maximalIdeal_stalk_pullback_le_of_sections (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_maximalIdeal_stalk_pullback_le_of_sections.lean | f2984cd2b7dc159c853d04f1c7988066a5b25ca5 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_maximalIdeal_stalk_pullback_le_of_sections (proof) |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_germ_mul_sub_fst_sub_snd_mem_maximalIdeal_sq.lean | 23b9fb7190f88470102114ea7a31d41bd8648e32 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_germ_mul_sub_fst_sub_snd_mem_maximalIdeal_sq (theorem wrapper) |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_germ_mul_sub_fst_sub_snd_mem_maximalIdeal_sq.lean | e78a9a173aea986cbea165df9e336f9c57545185 | S5 fppf kernel-pair quotient/action dependency (§6.110): GoodReductionJacobian_RelativeGroupLaw_germ_mul_sub_fst_sub_snd_mem_maximalIdeal_sq (proof) |
| Theorems/Thm_AlgebraicGeometry_maximalIdeal_stalk_pullback_eq_map_stalkMap_fst_sup_map_stalkMap_snd_of_section.lean | ebac026b9eea1e63302d7153e9abac11ea185986 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_maximalIdeal_stalk_pullback_eq_map_stalkMap_fst_sup_map_stalkMap_snd_of_section (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_maximalIdeal_stalk_pullback_eq_map_stalkMap_fst_sup_map_stalkMap_snd_of_section.lean | a28778257b70d03212d41f7835df61558c880f05 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_maximalIdeal_stalk_pullback_eq_map_stalkMap_fst_sup_map_stalkMap_snd_of_section (proof) |
| Theorems/Thm_AlgebraicGeometry_maximalIdeal_stalk_pullback_le_of_sections_of_isAffine.lean | 28793c57604f48a659b9fc9d88f1e7678ab3c2ea | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_maximalIdeal_stalk_pullback_le_of_sections_of_isAffine (theorem wrapper) |
| P2M/Sol/S_AlgebraicGeometry_maximalIdeal_stalk_pullback_le_of_sections_of_isAffine.lean | a9ed70e9b3c22502798ce0580551205641ad0953 | S5 fppf kernel-pair quotient/action dependency (§6.110): AlgebraicGeometry_maximalIdeal_stalk_pullback_le_of_sections_of_isAffine (proof) |
| Definitions/Def_GoodReductionJacobian_RelativeGroupLawAction.lean | 9ae71227fcb3db0e839b3b658c6cd7c87ec415cd | S5 fppf kernel-pair quotient/action dependency (§6.110): relative group-law action structure used to form the action relation and quotient |

## 86. Small-fppf site, representable sheaf and commutative relative-group-law sections (§6.111)

All five source entries below are from anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2.

| External source file | Blob SHA | Role |
|---|---|---|
| Definitions/Def_AlgebraicGeometry_FppfSiteCohomology.lean | bdb53bed0799166505eac7335ba256e49ce77242 | small fppf site, topology and sheaf-cohomology support definition |
| Theorems/Thm_AlgebraicGeometry_Scheme_isSheaf_smallFppfTopology_forget_op_comp_yoneda_obj.lean | 99ef2b88e36a5fb6401c6c23849fe54d79e62ddf | representable presheaves on a scheme's small fppf site satisfy the sheaf condition |
| P2M/Sol/S_AlgebraicGeometry_Scheme_isSheaf_smallFppfTopology_forget_op_comp_yoneda_obj.lean | 544f666d31de29afd260d21bfcbaf247c4e608c9 | proof of the small fppf sheaf condition for the forgetful Yoneda presheaf |
| Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_sheaf_smallFppfTopology_sectionsEquiv_of_isCommutative.lean | 4c5a6cd2e01c921febd350c7335979442c5ad4df | sheaf of sections of a commutative relative group law on the small fppf site |
| P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_sheaf_smallFppfTopology_sectionsEquiv_of_isCommutative.lean | be091132c0ed82147ec29cab211ce7ead345de53 | proof of the section-sheaf construction, compatible with multiplication, restriction and integer multiples |

## 87. Fppf Amitsur-triviality and section descent dependencies (§6.112)

All seventeen source entries below are from anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2.

| External source file | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_AlgebraicGeometry_exists_section_of_fppfAmitsurTrivial.lean | 22568d24457b4e547f729cee4ca4e6b223597101 | root section-existence theorem from an exact fppf sheaf sequence and the Amitsur-triviality hypothesis |
| P2M/Sol/S_AlgebraicGeometry_exists_section_of_fppfAmitsurTrivial.lean | c4529e0e6f03b54179a8b31ab341c2bfa41830d6 | proof of section existence using the fppf covering and sheaf descent helpers |
| Theorems/Thm_AlgebraicGeometry_Scheme_bijective_pi_map_of_fppf_sheaf.lean | 3e55fa1874d468c555157e9678ea0dea97437cf0 | finite-product decomposition is detected bijectively by an fppf sheaf |
| P2M/Sol/S_AlgebraicGeometry_Scheme_bijective_pi_map_of_fppf_sheaf.lean | 52b8222e4ca2180eb2028befd27901d4ce97aeb0 | proof of the fppf sheaf finite-product bijectivity criterion |
| Theorems/Thm_AlgebraicGeometry_Scheme_exists_ofArrows_mem_fppfPrecoverage_of_mem_fppfTopology.lean | cbf34eb41396c9c18a13a67b140f3c18d0869086 | refines an fppf-topology sieve to a finite fppf precoverage family of affine Spec maps |
| P2M/Sol/S_AlgebraicGeometry_Scheme_exists_ofArrows_mem_fppfPrecoverage_of_mem_fppfTopology.lean | 166556bf6347e133ac573184ee53c8081a9e28f5 | proof extracting a finite affine fppf precoverage family from an fppf covering sieve |
| Theorems/Thm_AlgebraicGeometry_Scheme_singleton_sigma_mem_fppfPrecoverage.lean | 3cdbef639cc5b4cf1095ac14ad3f9c50735224c9 | combines a finite affine fppf precoverage family into one product-Spec covering map |
| P2M/Sol/S_AlgebraicGeometry_Scheme_singleton_sigma_mem_fppfPrecoverage.lean | f9fc63a91eb8312f101c888f421e34a5592db644 | proof combining a finite fppf family into the finite-product Spec cover |
| Theorems/Thm_AlgebraicGeometry_Scheme_existsUnique_section_of_map_i1_eq_map_i2.lean | 07ca95d429cb93bed3e911b6a5f3e56d7686b7f3 | faithfully-flat Amitsur equalizer: a section agreeing on the two tensor-product maps descends uniquely |
| P2M/Sol/S_AlgebraicGeometry_Scheme_existsUnique_section_of_map_i1_eq_map_i2.lean | c92e72fba85457ccd1ac1eaa964f62d6227532b3 | proof of unique section descent from equality along the two faithfully-flat Amitsur cofaces |
| Theorems/Thm_AlgebraicGeometry_fppf_exists_section_of_map_eq_unit.lean | 1e347e75721fc316e7746b0f29d110a43e742c52 | constructs a section of a sheaf morphism from a unit-valued local section over Spec Z |
| P2M/Sol/S_AlgebraicGeometry_fppf_exists_section_of_map_eq_unit.lean | c528fbf7c65f7959a4f6c20392bf6f39939404bb | proof extending a generator section to a morphism from the constant Z sheaf |
| Definitions/Def_AlgebraicGeometry_FppfKummerProp17.lean | a8d7c3ee457867b684834001b746d06a4fe629ba | Fppf Kummer/Prop. 17 construction from fppf cohomology and Gm representability |
| Definitions/Def_AlgebraicGeometry_FppfAmitsurTrivial.lean | 243a0e00e638608362f8566c20edeee70b2c85bd | Amitsur cocycle-triviality predicate for a sheaf over faithfully-flat tensor squares |
| Definitions/Def_Algebra_DescentCofaces.lean | 256dbbb8431f3723542ab7d2776876a63be30441 | tensor-square/cube coface maps and their Amitsur identities |
| Definitions/Def_AlgebraicGeometry_FppfCohomologyLES.lean | b304f16a0ab61dc7f2db76c92725d21f9ac02648 | fppf cohomology long-exact-sequence and restriction-map infrastructure |
| Definitions/Def_AlgebraicGeometry_FppfGmRepresentable.lean | 6952b0dd5c0a1512cb3a1121812d36a018b4a8b3 | representability and sheaf infrastructure for the fppf multiplicative group |

## 87. Faithfully-flat DescentCofaces cocycle/coboundary source chain (§6.113)

These 20 theorem-wrapper/solution blobs are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They close the selected direct source-import graph beneath `Algebra.DescentCofaces.exists_finite_flat_unramified_nonempty_ringHom_iff_isCoboundary`. The supporting `Definitions/Def_Algebra_DescentCofaces.lean` was already pinned in the existing registry and is not duplicated here.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_Algebra_DescentCofaces_exists_finite_flat_unramified_nonempty_ringHom_iff_isCoboundary.lean` | `3b6aa58963459ac4e5f16e33d8495b1f7a0298da` | S5 faithfully-flat DescentCofaces cocycle/coboundary criterion (§6.113): theorem wrapper |
| `P2M/Sol/S_Algebra_DescentCofaces_exists_finite_flat_unramified_nonempty_ringHom_iff_isCoboundary.lean` | `c5d540a678d6f8963cf8d971249a231b5d161b9b` | S5 faithfully-flat DescentCofaces cocycle/coboundary criterion (§6.113): proof |
| `Theorems/Thm_PrimeSpectrum_exists_completeOrthogonalIdempotents_forall_apply_eq_iff.lean` | `ff364a20ae865130cfaec4768e633f38fd8746f8` | S5 §6.113 PrimeSpectrum: locally constant fibres to complete orthogonal idempotents (theorem wrapper) |
| `P2M/Sol/S_PrimeSpectrum_exists_completeOrthogonalIdempotents_forall_apply_eq_iff.lean` | `4c9bd0a9686f4a418b9c4e23ad363e3c7100e809` | S5 §6.113 PrimeSpectrum: locally constant fibres to complete orthogonal idempotents (proof) |
| `Theorems/Thm_PrimeSpectrum_exists_locallyConstant_forall_apply_eq_iff.lean` | `dfa88b375cc661530a4a52fe45089680ed85f9a0` | S5 §6.113 PrimeSpectrum: complete orthogonal idempotents to locally constant fibres (theorem wrapper) |
| `P2M/Sol/S_PrimeSpectrum_exists_locallyConstant_forall_apply_eq_iff.lean` | `aa77446b106d7a541f2dce908fd81be7df72933b` | S5 §6.113 PrimeSpectrum: complete orthogonal idempotents to locally constant fibres (proof) |
| `Theorems/Thm_PrimeSpectrum_sum_map_mul_map_eq_map_of_forall_comap_add.lean` | `19d119bdacd20264ca43de5bd8aad104e64b26e9` | S5 §6.113 PrimeSpectrum: additive coface maps induce idempotent convolution identity (theorem wrapper) |
| `P2M/Sol/S_PrimeSpectrum_sum_map_mul_map_eq_map_of_forall_comap_add.lean` | `be538b046358a750f5c9fb52b81807b6bcf6ff03` | S5 §6.113 PrimeSpectrum: additive coface maps induce idempotent convolution identity (proof) |
| `Theorems/Thm_PrimeSpectrum_forall_sub_apply_eq_iff.lean` | `560907285ba5d959c32992c394b70be4db91a9cb` | S5 §6.113 PrimeSpectrum: subtraction and idempotent convolution criterion (theorem wrapper) |
| `P2M/Sol/S_PrimeSpectrum_forall_sub_apply_eq_iff.lean` | `da08ccf49b25fe97dd772d24fb804cf05c39237b` | S5 §6.113 PrimeSpectrum: subtraction and idempotent convolution criterion (proof) |
| `Theorems/Thm_Module_FaithfullyFlat_exists_submodule_forall_mem_iff_sum_mul_tmul_isBaseChange.lean` | `ddd7537591ef52818d234e130f7b3fd26d543558` | S5 §6.113 faithfully-flat descent: equalizer submodule and base-change criterion (theorem wrapper) |
| `P2M/Sol/S_Module_FaithfullyFlat_exists_submodule_forall_mem_iff_sum_mul_tmul_isBaseChange.lean` | `f6851e7f4351fab6011dd315292c9b410365e703` | S5 §6.113 faithfully-flat descent: equalizer submodule and base-change criterion (proof) |
| `Theorems/Thm_Module_FaithfullyFlat_exists_completeOrthogonalIdempotents_eq_sum_tmul_of_isBaseChange.lean` | `16694ceb870f32efb2706237de046d57e887ac52` | S5 §6.113 faithfully-flat descent: reconstruction of complete orthogonal idempotents (theorem wrapper) |
| `P2M/Sol/S_Module_FaithfullyFlat_exists_completeOrthogonalIdempotents_eq_sum_tmul_of_isBaseChange.lean` | `91ebfadb616db5e7b1f6888eb364045b0f9eb23b` | S5 §6.113 faithfully-flat descent: reconstruction of complete orthogonal idempotents (proof) |
| `Theorems/Thm_Module_FaithfullyFlat_isBaseChange_eqLocus_of_descentDatum.lean` | `9cc9989a2a047ccd8eeb31a332bda5d60868a4f8` | S5 §6.113 faithfully-flat descent: descent-datum equalizer-locus base-change criterion (theorem wrapper) |
| `P2M/Sol/S_Module_FaithfullyFlat_isBaseChange_eqLocus_of_descentDatum.lean` | `96f13f142793685a61747c3c53c18a615fbe30fc` | S5 §6.113 faithfully-flat descent: descent-datum equalizer-locus base-change criterion (proof) |
| `Theorems/Thm_Algebra_FormallyUnramified_nonempty_ringHom_int.lean` | `76afe28b8335e5e3ba8e8535aaefe68d8c0dda17` | S5 §6.113 formally-unramified integer-point criterion (theorem wrapper) |
| `P2M/Sol/S_Algebra_FormallyUnramified_nonempty_ringHom_int.lean` | `9e2fa5304fedaa651e57018f68b6c75eeb09eda4` | S5 §6.113 formally-unramified integer-point criterion (proof) |
| `Theorems/Thm_NumberField_finrank_eq_one_of_forall_isUnramifiedAt.lean` | `e9bb600495a747fb0af359804d6a8e9358ff6d12` | S5 §6.113 NumberField rank-one criterion under universal unramifiedness (theorem wrapper) |
| `P2M/Sol/S_NumberField_finrank_eq_one_of_forall_isUnramifiedAt.lean` | `f0ccf44dd302229daf818ec36755f059fe254c64` | S5 §6.113 NumberField rank-one criterion under universal unramifiedness (proof) |

## 88. Geometric faithfully-flat descent tensor and graded-algebra support (§6.114)

These six theorem-wrapper/solution blobs are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. Each theorem is a direct import of the solution for `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`. The equalizer solution reuses the §6.113 pin for `Module.FaithfullyFlat.isBaseChange_eqLocus_of_descentDatum`; the other two solutions have no direct custom theorem/definition imports.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_Algebra_bijective_tensorProduct_equalizer_of_faithfullyFlat_of_cocycle.lean` | `c6a9cdea7e284b398ed9dab4bc26d0aff01eb7af` | S5 §6.114 geometric faithfully-flat descent support: graded tensor equalizer under a cocycle (theorem wrapper) |
| `P2M/Sol/S_Algebra_bijective_tensorProduct_equalizer_of_faithfullyFlat_of_cocycle.lean` | `8fa137c28e2785663bf2310943e875740b563cf2` | S5 §6.114 geometric faithfully-flat descent support: graded tensor equalizer under a cocycle (proof; imports §6.113 equalizer-locus base change) |
| `Theorems/Thm_Algebra_TensorProduct_descent_datum_trans_symm_of_apply_tmul.lean` | `98ed5590e6d0d8d7cf5ce544146eb4e83a3123e1` | S5 §6.114 tensor descent-datum comparison identity from pure tensors (theorem wrapper) |
| `P2M/Sol/S_Algebra_TensorProduct_descent_datum_trans_symm_of_apply_tmul.lean` | `0dfae81be08cbdebbb2916f37e579fffd9073514` | S5 §6.114 tensor descent-datum comparison identity from pure tensors (proof) |
| `Theorems/Thm_GradedAlgebra_bijective_tensorProduct_lift_of_forall_isBaseChange.lean` | `7ef27223bd0438d7b043c4a5ca8552ef8deede4f` | S5 §6.114 graded-algebra tensor-product lift from componentwise base-change (theorem wrapper) |
| `P2M/Sol/S_GradedAlgebra_bijective_tensorProduct_lift_of_forall_isBaseChange.lean` | `907712d6983a68ad7f7bf068398f68e549048997` | S5 §6.114 graded-algebra tensor-product lift from componentwise base-change (proof) |

## 89. Geometric faithfully-flat descent graded-subalgebra and Proj support (§6.115)

These four theorem-wrapper/solution blobs are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. Both are direct theorem imports of the solution for `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`; both solutions have no additional direct custom theorem/definition imports.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_Subalgebra_exists_gradedAlgebra_isBaseChange_of_bijective_of_decompose_mem.lean` | `f426c0b2fb73e3b75b379236aaf3f87acdfb7200` | S5 §6.115 geometric faithfully-flat descent support: graded subalgebra/base-change reconstruction from equalizer bijectivity (theorem wrapper) |
| `P2M/Sol/S_Subalgebra_exists_gradedAlgebra_isBaseChange_of_bijective_of_decompose_mem.lean` | `59bf2bb1844413ce2cad7d1dcef2810fa3c4c5d6` | S5 §6.115 geometric faithfully-flat descent support: graded subalgebra/base-change reconstruction from equalizer bijectivity (proof) |
| `Theorems/Thm_HomogeneousIdeal_irrelevant_le_map_of_forall_le_span_image.lean` | `fdcc6262c5390935f26f8f2c9cd4044c5cec74ee` | S5 §6.115 graded Proj support: irrelevant ideal inclusion from positive-degree span generation (theorem wrapper) |
| `P2M/Sol/S_HomogeneousIdeal_irrelevant_le_map_of_forall_le_span_image.lean` | `86cd00c58acd67eaf5ae1ef4747a0b6a5424cae6` | S5 §6.115 graded Proj support: irrelevant ideal inclusion from positive-degree span generation (proof) |

## 90. Geometric descent Proj pullback and homogeneous-localization support (§6.116)

These four theorem-wrapper/solution blobs are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The Proj pullback theorem is a direct import of the geometric faithfully-flat cocycle-descent solution; its solution imports only the homogeneous-localization pushout theorem pinned here. The homogeneous-localization solution has no additional direct custom theorem/definition imports.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_isPullback_projMap_of_isBaseChange.lean` | `02348523e60714220fe330ae1b4a048379db1317` | S5 §6.116 Proj descent support: pullback square for Proj under componentwise graded base change (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_isPullback_projMap_of_isBaseChange.lean` | `347814fbe6ed4017ab04d4de60e35431ae90c541` | S5 §6.116 Proj descent support: pullback square for Proj under componentwise graded base change (proof; uses §6.116 homogeneous-localization pushout) |
| `Theorems/Thm_HomogeneousLocalization_Away_isPushout_map_of_isBaseChange.lean` | `13e8a206fdd40c298131409419dc2c04f6a69d50` | S5 §6.116 homogeneous-localization support: pushout square away from a homogeneous element under graded base change (theorem wrapper) |
| `P2M/Sol/S_HomogeneousLocalization_Away_isPushout_map_of_isBaseChange.lean` | `2d43c5112e9bc5da1046f12773dd67b1e263b73b` | S5 §6.116 homogeneous-localization support: pushout square away from a homogeneous element under graded base change (proof) |

## 91. Module ProjPresentation base-change and section-action support (§6.117)

These five source blobs are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The ProjPresentation definition depends only on the already pinned `Def_AlgebraicGeometry_ProjSpace`. The ProjPresentation base-change theorem reuses the already pinned ProjSpace pullback and basic-open map theorem pairs, plus the section-action pullback helper pinned here. That helper solution has no further direct custom theorem/definition imports.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Definitions/Def_AlgebraicGeometry_ModulesProjPresentation.lean` | `ef3e0622eb05e02359a7fdcc02513aaf5fe02ef2` | S5 §6.117 geometric Proj descent definition: module projective presentation and finite/closed immersion by sections (imports pinned ProjSpace definition) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_ProjPresentation_exists_baseChange_of_isPullback.lean` | `b2b22dc7edcbc18b4b818cc108e995efae9666d7` | S5 §6.117 geometric Proj descent: pullback/base-change of a module ProjPresentation (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_ProjPresentation_exists_baseChange_of_isPullback.lean` | `97acb514797a514cdb2b1ef001d87f607728dd87` | S5 §6.117 geometric Proj descent: pullback/base-change of a module ProjPresentation (proof; reuses pinned ProjSpace maps) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_bijective_smul_unit_app_of_bijective_smul.lean` | `ceefbbd19a28e9a21e16252b409e0c211ecac4b1` | S5 §6.117 module Proj presentation support: pullback preserves a bijective section action (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_bijective_smul_unit_app_of_bijective_smul.lean` | `8e5111f6b44f381d3f00ae95b53d6d223ec3f337` | S5 §6.117 module Proj presentation support: pullback preserves a bijective section action (proof) |

## 92. GradedOAlgebra canonical-map Proj composition graph (§6.118)

These 16 source blobs are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They close the selected direct geometric-root dependency `AlgebraicGeometry.GradedOAlgebra.IsCanonicalToProj_comp_map_eq_comp` and all of its direct custom imports. The graph includes four intermediate theorem/solution pairs, the Proj basic-open product identity pair, and the four-definition chain from the two lower module V2 definitions through the GradedOAlgebra section ring to the canonical map to Proj. The lower module V2 definitions' custom imports are already present in the source registry; the composition helper reuses the §6.117 scalar-action pullback theorem.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Definitions/Def_AlgebraicGeometry_ModulesSectionsTensorV2.lean` | `73118b4df073415ba379bef7d95df438a567eab4` | S5 §6.118 GradedOAlgebra Proj composition: module sections tensor V2 definition (reuses already pinned lower module/sheaf definitions) |
| `Definitions/Def_AlgebraicGeometry_ModulesPullbackMonoidalV2.lean` | `074b6526a9ef95f4ab7400f97e75d6827b628e77` | S5 §6.118 GradedOAlgebra Proj composition: pullback monoidal V2 definition (reuses already pinned lower module/sheaf definitions) |
| `Definitions/Def_AlgebraicGeometry_GradedOAlgebraSectionRing.lean` | `b2f18ca6b5d765a1442ebc4bad4951f2e0f4f83c` | S5 §6.118 GradedOAlgebra Proj composition: section-ring definition (depends on the two pinned V2 module definitions) |
| `Definitions/Def_AlgebraicGeometry_GradedOAlgebraToProj.lean` | `c7fd624cf8b026ab055ff424675422df29fb3a24` | S5 §6.118 GradedOAlgebra Proj composition: canonical morphism to Proj definition (depends on the pinned section-ring definition) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_comp_map_eq_comp.lean` | `7444344e3c85e4a7d9523d04358505a7a356f4d4` | S5 §6.118 direct geometric-root dependency: composition identity for the canonical map to Proj (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_comp_map_eq_comp.lean` | `8c866057912c23c3154866336fa851378c884962` | S5 §6.118 direct geometric-root dependency: composition identity for the canonical map to Proj (proof; imports four support pairs below) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_eq_of_preimage_basicOpen_eq.lean` | `807733cc0ff775cb5974c3d4cce69bc2b3cf0438` | S5 §6.118 Proj composition support: equality of canonical maps from basic-open preimages (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_eq_of_preimage_basicOpen_eq.lean` | `7443ac1ca82ae8607ec3888c1454e082cce67fbb` | S5 §6.118 Proj composition support: equality of canonical maps from basic-open preimages (proof) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_comp_of_commSq.lean` | `a420cc80b950c21dc1e09ecaaf0765ccd99d417d` | S5 §6.118 Proj composition support: canonical-map composition over a commutative square (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_comp_of_commSq.lean` | `c8578be2e390c545ddf9dcf67e846c00d9cab3ca` | S5 §6.118 Proj composition support: canonical-map composition over a commutative square (proof; reuses §6.117 scalar-action helper) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_comp_projMap.lean` | `ff3ecdd0f3c8154c4aa9f1b918f78b482e847f85` | S5 §6.118 Proj composition support: canonical map composed with a Proj map (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_comp_projMap.lean` | `a440c044691971cde95af15e2975fa4e7b2f2f3d` | S5 §6.118 Proj composition support: canonical map composed with a Proj map (proof) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_preimage_basicOpen_comp_projMap_eq.lean` | `61943381237b4d38b55708aafe4cdfc459d8163b` | S5 §6.118 Proj composition support: preimage of a basic open under canonical-map/Proj-map composition (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_preimage_basicOpen_comp_projMap_eq.lean` | `44e5d56636375e504066614ce15aea31b54d50ff` | S5 §6.118 Proj composition support: preimage of a basic open under canonical-map/Proj-map composition (proof; uses the Proj basic-open product identity below) |
| `Theorems/Thm_AlgebraicGeometry_Proj_basicOpen_mul_eq_basicOpen_awayToSection.lean` | `4f94af417dd379b6d3dae4c9f88fd2413d54701a` | S5 §6.118 Proj basic-open support: basic-open product identity for away-to-section localization (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Proj_basicOpen_mul_eq_basicOpen_awayToSection.lean` | `1f28bbd345e0cb56b5970869bcea802e439b3704` | S5 §6.118 Proj basic-open support: basic-open product identity for away-to-section localization (proof) |

## 93. Section-ring pullback and invertible-module reconstruction for includeLeft/includeRight (§6.119)

The following 46 paths form the selected dependency graph at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. Forty-two source blobs were newly pinned in §6.119 (20 theorem/solution pairs and two definitions). The pullback frame-on and local-triviality localization theorem/solution pairs were already pinned and are reused, not duplicated. Together they close both direct root imports `GradedOAlgebra.IsSectionRing.exists_algHom_bijective_lift_of_isPullback_includeLeft` and `...`includeRight`.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_algHom_bijective_lift_of_isPullback_includeLeft.lean` | `aff938785ad5defb83a8bac2bac33c4aeded7f27` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_algHom_bijective_lift_of_isPullback_includeLeft.lean` | `1fc2c719d1163fc6868ef977bfd143029915bd78` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_algHom_bijective_lift_of_isPullback_includeRight.lean` | `653ff392c01d5bcabddeddff02b5ef9fca4ffd02` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_algHom_bijective_lift_of_isPullback_includeRight.lean` | `cb2f8cdba015ebf121e3779e70b8873d3bf87cd3` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_algHom_apply_eq_pullback_of_isPullback.lean` | `5c56819c26ef23592cf621cc433207682136b2c2` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_algHom_apply_eq_pullback_of_isPullback.lean` | `071ba2c1d56885972f23f1b750e46062cbe0a413` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_isBaseChange_of_apply_eq_pullback_of_flat.lean` | `f401c18d7dcb3a056a1f9fe86194f4de12af93fe` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_isBaseChange_of_apply_eq_pullback_of_flat.lean` | `63023163e5b836f74cb50fc1914f9ffb9ee67402` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_app_pullbackTensorPowIso_tensorPowMapIso_tensorPowAdd_tensorSections.lean` | `e83d76367f9c5cdd11492476dbe8f0ea2e80ffdf` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_app_pullbackTensorPowIso_tensorPowMapIso_tensorPowAdd_tensorSections.lean` | `81201192a693d5104ee79afca93cfbe3d9f61a1e` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_app_pullbackTensorPowIso_tensorPowMapIso_unitSection.lean` | `da739f2bb8519d228c5b667c46629584db430823` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_app_pullbackTensorPowIso_tensorPowMapIso_unitSection.lean` | `ffd2ff77cc85d3670ea9e4a924388b562bea584a` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_app_pullbackTensorPowIso_tensorPowMapIso_baseScalar_smul.lean` | `c9eab7d29f28c7a208cbf6a1541d089d52c8ddb6` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_app_pullbackTensorPowIso_tensorPowMapIso_baseScalar_smul.lean` | `4d100963dbb135edabad5eb954497b582adc6fe2` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_map_tensorPowAdd_hom_comp_pullbackTensorPowIso_tensorPowMapIso_hom.lean` | `98e92fa6c1ac60e46491191adbafd230211cbac6` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_map_tensorPowAdd_hom_comp_pullbackTensorPowIso_tensorPowMapIso_hom.lean` | `4611a28f626c0d4fffddd66bd56f8cbc947ffe82` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackTensorObjIso_hom_app_pullbackLocalSection_monoidalV2.lean` | `f1bbb26ec47a667e6d7b3e1de21abc8878010c7b` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackTensorObjIso_hom_app_pullbackLocalSection_monoidalV2.lean` | `8ad8f41f0e7f78304fc3bbded9844d5d382ecd67` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_tensorHom_app_tensorSections_monoidalV2.lean` | `f96b0dc25771f603a96d9644b64e378ec720dd28` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_tensorHom_app_tensorSections_monoidalV2.lean` | `a15281fbfc332a6a01422ac742ad1c0ddf3373d8` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackTensorUnitObjIso_hom_app_pullbackLocalSection_unitSection_monoidalV2.lean` | `f2ee23f3729cee57b16ec11ce1546c2dc75a199b` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackTensorUnitObjIso_hom_app_pullbackLocalSection_unitSection_monoidalV2.lean` | `c2a25018e48bd4fc62933ba8a62e63d5982d8a0a` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensorProduct_linearEquiv_sections_pullback_of_flat.lean` | `8f264272f9e0b5441f45d1edfaa51336ef7aae35` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensorProduct_linearEquiv_sections_pullback_of_flat.lean` | `c5dc801da59bca99ed50b2ed020677841c87ef7b` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_eq_of_forall_map_homOfLE_eq_and_exists_of_compatible.lean` | `6d36713a8045c6d285a5011300d557705e6c3052` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_eq_of_forall_map_homOfLE_eq_and_exists_of_compatible.lean` | `af9e085cb53b716e3e97ac4da3bc000fc9fc10de` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensorProduct_linearEquiv_sections_pullback_preimage_of_isAffineOpen.lean` | `27813a1397c7a3dcd96ba79c99f7daf8d021911c` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensorProduct_linearEquiv_sections_pullback_preimage_of_isAffineOpen.lean` | `60b84d1f8e177e149b7276ad356ff87da05610ae` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_IsSeparated_isAffineOpen_inf_and_exists_eq_sum_mul_of_isAffineOpen.lean` | `ae6a2be685207314d3e506c388a40bb9966a9295` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_IsSeparated_isAffineOpen_inf_and_exists_eq_sum_mul_of_isAffineOpen.lean` | `b3dc29bf39a3804b133b502f3f7c758106719335` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_baseChange_sections_linearEquiv_pullback.lean` | `3673107fcb5a0aa291e7d8edd07ffb176374486d` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_baseChange_sections_linearEquiv_pullback.lean` | `7a8788942f99b77b18f9a00fc48547eac6d3563b` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Hom_isAffineOpen_preimage_and_isPushout_of_isPullback.lean` | `f9d8eb0ff9a3705b4178d1fcae2a1baf183b03ef` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_isAffineOpen_preimage_and_isPushout_of_isPullback.lean` | `e750e6b2ef4b05e30db20ba2afa85671586278af` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isQuasicoherent_ofModules_of_locallyTrivial.lean` | `2dcdef16c7185537edf829c6a7def5ece1179d93` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_OModulePresheaf_isQuasicoherent_ofModules_of_locallyTrivial.lean` | `6006d82e013aef115abc59ec435616a888a4e2a4` | §6.119 source pin |
| `Definitions/Def_AlgebraicGeometry_OModulePresheafOfModules.lean` | `25863056ca5c419ca7892b855eb012a5fdad4bed` | §6.119 source pin |
| `Definitions/Def_AlgebraicGeometry_KaehlerModule.lean` | `ffbc98ebe82fb22f61f8757bcbf6c6ab1849f51c` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_tensorPow_monoidalV2.lean` | `f16c0f0b4371d7b5027cc8807150176fd293213a` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_tensorPow_monoidalV2.lean` | `1b7390e841da10f4a638779e75c1aac065c1de55` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_tensor_monoidalV2.lean` | `b6fa9ba0710b23c7d2bbf386a21e33492dc51e33` | §6.119 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_tensor_monoidalV2.lean` | `fe99cc1493ed6f25606be46a11b287462c57e1fb` | §6.119 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_of_pullback_iso_unit.lean` | `0ebb8f65136d99576d946b2c7f74c97cf0d62476` | reused pre-existing source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_isFrameOn_of_pullback_iso_unit.lean` | `2595127844421eafd474b7bc1a53542a34d59c4a` | reused pre-existing source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_locallyTrivial.lean` | `f376f197ba62576eba9fba91f7d0b03528680e9c` | reused pre-existing source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isLocalization_basicOpen_of_locallyTrivial.lean` | `67d919dc8623745baa93ad6ae17db8119fd76c62` | reused pre-existing source pin |

## 94. Section-ring construction and tensor-section monoidal support (§6.120)

These 16 theorem/solution blobs (eight exact pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They close the direct root dependency `AlgebraicGeometry.GradedOAlgebra.exists_isSectionRing` and its FrameOn/tensor-section proof graph. The seven helper pairs establish invertible-module FrameOn monoidality, FrameOn preservation for tensor powers/sections, tensor-power addition compatibility, and right-unitor/associator/sheafify multiplication on tensor sections. Their other custom imports are lower module/sheaf definitions and helper pairs already present in the registry.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_exists_isSectionRing.lean` | `45e5035fa591f1b8fcad9e479b60287fb5af2bb3` | §6.120 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_exists_isSectionRing.lean` | `0bd187e5159a8851c688aba5117b1b20c1742313` | §6.120 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_isFrameOn_monoidalV2.lean` | `2ad04fa03f08e0a54476b93d46d14e90b124c6a8` | §6.120 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_isFrameOn_monoidalV2.lean` | `c7135f2a214d8ecda5dc427578b8b3a50421a084` | §6.120 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_tensorPowSection_monoidalV2.lean` | `e6814af32b3e08ddf5c0d7656d1cb8d5ac10b897` | §6.120 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_tensorPowSection_monoidalV2.lean` | `8cd5f47c02f6fc84babb235c7631a28138d93ef2` | §6.120 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_tensorSections_monoidalV2.lean` | `b930138122ab92c233eab54d61aa4a3f9b494c42` | §6.120 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_tensorSections_monoidalV2.lean` | `f8455e3ce1e2143e1c553607fadcdfb6f89640ab` | §6.120 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_tensorPowAdd_hom_app_tensorSections_tensorPowSection.lean` | `5f775cb549a2b9783334ae46f66f7cfde2173cfd` | §6.120 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_tensorPowAdd_hom_app_tensorSections_tensorPowSection.lean` | `1a9504f7cd70e4fad06e1b76443200ef5afaf7f0` | §6.120 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_rightUnitor_hom_app_tensorSections_monoidalV2.lean` | `fff5f39f29f50b048659a008a99bf3615e80bc04` | §6.120 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_rightUnitor_hom_app_tensorSections_monoidalV2.lean` | `bda622622c082d67e1680dea7f0cad47ed8a850c` | §6.120 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_associator_hom_app_tensorSections_monoidalV2.lean` | `5c0c18546c73ff02f8a119670a85ffe8c0319435` | §6.120 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_associator_hom_app_tensorSections_monoidalV2.lean` | `0fb0c1a008cbe54f233d0f597bac506a23bf8648` | §6.120 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_sheafify_mu_app_tensorSections_monoidalV2.lean` | `a2b9d0c4729e5c94f865f29069bd6f168a50290e` | §6.120 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_sheafify_mu_app_tensorSections_monoidalV2.lean` | `c4f1a684c1afe33e3c6b0316583492f15580a00d` | §6.120 source pin |

## 95. Canonical-to-Proj construction and isomorphism support (§6.121)

These thirty source blobs (fifteen theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They close the direct `IsSectionRing.exists_isCanonicalToProj` and `IsCanonicalToProj.isIso` root dependencies and their construction, basic-open, local restriction, closedness and dense-range helpers. The lower Proj/GradedOAlgebra definitions and the §6.118/§6.119/§6.120 Proj, FrameOn and local-map supports are reused from the existing registry.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_isCanonicalToProj.lean` | `a62eb480e5502220c2651bf1bd1e63dd352c1b63` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_isCanonicalToProj.lean` | `75c7200689a4c4910978366b2543f43a783ae8ae` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_isIso.lean` | `4e954356100de308da50437eaa7ed8652e0624c3` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_isIso.lean` | `c2eb9e8d91d6b026d3d7ca6ec9f47b011d3fba70` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_ClosedImmersionBySections_exists_iSup_eq_top_isFrameOn_of_isSectionRing.lean` | `8309a97744caf232d169e071feb356b000f0d2ca` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_ClosedImmersionBySections_exists_iSup_eq_top_isFrameOn_of_isSectionRing.lean` | `3f0e562b4669e849ca4884fac5095067d886fa1d` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_ringHom_smul_map_pow_eq.lean` | `ee2ede9d3799765bc2688fec0ba223498abd336f` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_ringHom_smul_map_pow_eq.lean` | `1f63daf4c23cc5055508ca9bac56505faf451d1b` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_isUnit_of_isFrameOn_smul.lean` | `052a368130eb763592834b27392763a8b83e641b` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_isUnit_of_isFrameOn_smul.lean` | `6ee01eb20b7f6dc69b8584f76b5a0003d2d9f182` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_Proj_fromOfGlobalSections_appLE_awayToSection_mk_mul_pow.lean` | `b8dae4914ad6d468fe43452b406ecac065eac4ee` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Proj_fromOfGlobalSections_appLE_awayToSection_mk_mul_pow.lean` | `67ebd46e9b0998425c275f2676fa5dce4039f469` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_Proj_hom_ext_of_forall_exists_basicOpen.lean` | `c38a427c222e00274e892b4fff70249120b93cbb` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Proj_hom_ext_of_forall_exists_basicOpen.lean` | `97b5ba9e28d5f7fc186710751d253d4b0f5f0376` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_of_iSup_monoidalV2.lean` | `b4b9f88d4302ec790dd5aea840b4a52d5eba5f50` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_of_iSup_monoidalV2.lean` | `85beec04cc22855cbeedc7fcae292724ba7c52c6` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_preimage_basicOpen_eq_preimage_of_projPresentation_of_isClosedImmersion.lean` | `b2ef879fdb3a67515c6f82f9b959df562558e04f` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_preimage_basicOpen_eq_preimage_of_projPresentation_of_isClosedImmersion.lean` | `e0f618602d569d4eb6d7706660cb2979a862db5a` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_exists_smul_map_pow_eq_map_of_section.lean` | `1096667723232c054a2dad086bcd433da24cb094` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_exists_smul_map_pow_eq_map_of_section.lean` | `fa605b6ce8fa81efce6d27b11743c3dcdfe74a2c` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_exists_pow_mul_eq_zero_of_map_eq_zero.lean` | `3cd6579f1799dbeb4374a9fd9a99d8736e551a3f` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_exists_pow_mul_eq_zero_of_map_eq_zero.lean` | `abb95c4601cc4b4a552649c317432872bd3c4766` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_exists_pow_eq_zero_of_preimage_basicOpen_eq_bot.lean` | `ad66a7490b7dd8f7b4d2a6154fedf81e33fff5e3` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_exists_pow_eq_zero_of_preimage_basicOpen_eq_bot.lean` | `40c436076b3abf3de7c0f7c3e5493a08323c3685` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_isIso_morphismRestrict_basicOpen_of_isAffineOpen.lean` | `9b93b20df6eb01bf3fee3ca6288a2bf35ad4e0f0` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_isIso_morphismRestrict_basicOpen_of_isAffineOpen.lean` | `418e94432acb707230ace68596afc4080e3770f0` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_universallyClosed.lean` | `07a5b2f51ed901284632bbadffee7688275a0143` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_universallyClosed.lean` | `b502c312cf87ab4fa8725a7329098fc86d067043` | §6.121 source pin |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_denseRange.lean` | `fbef71709a6409b2fbca1fbb94a23e6c2f36bdd9` | §6.121 source pin |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsCanonicalToProj_denseRange.lean` | `5f54faecfcc22863b1437a9e4ce68d799bc0070f` | §6.121 source pin |

## 96. Invertible-module cocycle pullback and faithfully-flat descent support (§6.122)

These 30 theorem/solution blobs (fifteen exact pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They close the direct root import `Scheme.Modules.IsInvertible.exists_isInvertible_pullback_iso_of_cocycle_of_isPullback` and the affine faithful-flat descent, stack, local-frame/rank-one and cocycle equalizer source chain. Lower rank-one section, Neron carrier and RelativePicard/TildePullback/DescentCofaces sources are reused from the existing registry.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_isInvertible_pullback_iso_of_cocycle_of_isPullback.lean` | `9bcfb67c88db00a57d0e5fcb9cdccf7eea920347` | §6.122 invertible-module cocycle pullback (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_isInvertible_pullback_iso_of_cocycle_of_isPullback.lean` | `1fdfef554a44d74f6809e40ff8f0499deb64cac3` | §6.122 invertible-module cocycle pullback (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_iso_toDescentData_of_isAffineHom_of_flat_of_surjective.lean` | `dcf5f0ff20f9135c86db53f4f66fa64205940ee7` | §6.122 affine faithfully-flat descent-data isomorphism for invertible modules (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_iso_toDescentData_of_isAffineHom_of_flat_of_surjective.lean` | `6199096a10d04858e306ec7f0d7dca7da5e5d9eb` | §6.122 affine faithfully-flat descent-data isomorphism for invertible modules (proof) |
| `Theorems/Thm_CommRingCat_isPushout_tensorProduct_tensorProduct.lean` | `683a39169d1e9bcc159869b605a78dadc8e60952` | §6.122 tensor-product pushout in CommRingCat (theorem wrapper) |
| `P2M/Sol/S_CommRingCat_isPushout_tensorProduct_tensorProduct.lean` | `3c22b748b38913700b57871c41cb8e9c992ff405` | §6.122 tensor-product pushout in CommRingCat (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_descentData_obj_eq_of_cocycle_of_isPullback.lean` | `c43063b7bc62eb0b8d3c28e97dd2ed803f434a35` | §6.122 descent datum object equality under cocycle and pullback (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_descentData_obj_eq_of_cocycle_of_isPullback.lean` | `49bc8616e8514f8ccb196871f2b03956bd59abb9` | §6.122 descent datum object equality under cocycle and pullback (proof) |
| `Theorems/Thm_CategoryTheory_Pseudofunctor_DescentData_exists_iso_toDescentData_obj_of_isStackFor_of_forall_exists_iso_pullFunctor_obj.lean` | `43db8dca94410638ba1d71b9831e3a9b0e324851` | §6.122 stack descent datum object isomorphism (theorem wrapper) |
| `P2M/Sol/S_CategoryTheory_Pseudofunctor_DescentData_exists_iso_toDescentData_obj_of_isStackFor_of_forall_exists_iso_pullFunctor_obj.lean` | `d7ca1c8fa1832b0ee374f99d723cbe508503750d` | §6.122 stack descent datum object isomorphism (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_iso_toDescentData_of_isAffine_of_isAffineHom_of_flat_of_surjective.lean` | `3e4bb8755a13922bbcb57da883367dc77dd914ff` | §6.122 affine faithfully-flat descent-data isomorphism for invertible modules (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_iso_toDescentData_of_isAffine_of_isAffineHom_of_flat_of_surjective.lean` | `48306bc21609971e82eda5fcd0f2fd2517c3c2df` | §6.122 affine faithfully-flat descent-data isomorphism for invertible modules (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isStackFor_openCover.lean` | `a5d6b345f6679b7c33081230e632a33996b7ddfb` | §6.122 module stack condition for open covers (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isStackFor_openCover.lean` | `09e8ca0d5d3101545408c3d3ac47000a427bae13` | §6.122 module stack condition for open covers (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_toDescentData_map_bijective_of_isAffineHom_of_flat_of_surjective.lean` | `d08083270413e2eb95e225fd65ade86ead4de4ae` | §6.122 invertible-module descent-data map bijectivity (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_toDescentData_map_bijective_of_isAffineHom_of_flat_of_surjective.lean` | `2d01a70e7dc6143774b551a8e6ec2a4249a3050e` | §6.122 invertible-module descent-data map bijectivity (proof) |
| `Theorems/Thm_AlgebraicGeometry_tilde_pullback_map_pullbackSpecIso_hom_comp_pullbackSpecIso_hom.lean` | `8523d43282f1f4987d8becca5a5bdc87ed11a07d` | §6.122 tilde pullback map compatibility with pullbackSpecIso (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_tilde_pullback_map_pullbackSpecIso_hom_comp_pullbackSpecIso_hom.lean` | `8e633fa342a38f7c886b31652537608d10a9a0b4` | §6.122 tilde pullback map compatibility with pullbackSpecIso (proof) |
| `Theorems/Thm_Module_FaithfullyFlat_exists_submodule_isBaseChange_of_cocycle.lean` | `ff6d97818884715b07dc7d59f2e8055c74b51f1e` | §6.122 faithfully-flat cocycle equalizer submodule base change (theorem wrapper) |
| `P2M/Sol/S_Module_FaithfullyFlat_exists_submodule_isBaseChange_of_cocycle.lean` | `4cb3a0f110bc72532983dbc6ae65a072fbac7b6a` | §6.122 faithfully-flat cocycle equalizer submodule base change (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isInvertible_tilde_of_projective_rankOne.lean` | `fdd264f44da8d3300e5508581acdcd7671b804c6` | §6.122 locally free rank-one projective module is invertible after tilde (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isInvertible_tilde_of_projective_rankOne.lean` | `b6ad218259249e92930dc222943ed1db7322b276` | §6.122 locally free rank-one projective module is invertible after tilde (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_toDescentData_map_bijective_of_openCover.lean` | `c2f9085a6c3dbc03890176e42616c1978e1dd31a` | §6.122 descent-data map bijective for open covers (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_toDescentData_map_bijective_of_openCover.lean` | `6fd608858b7822c70f8561914fb6936bcba9c844` | §6.122 descent-data map bijective for open covers (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_toDescentData_essSurj_of_openCover.lean` | `3a1705b32f009b60e508788f435854e3b47813cd` | §6.122 descent-data essential surjectivity for open covers (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_toDescentData_essSurj_of_openCover.lean` | `a9f8724bd640306355e7b4f30574741282978b6b` | §6.122 descent-data essential surjectivity for open covers (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_toDescentData_map_bijective_unit_of_flat_of_surjective.lean` | `c48b297d4606b512a704bf503c2be0b51a22fbd2` | §6.122 descent-data map bijective for flat surjective unit (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_toDescentData_map_bijective_unit_of_flat_of_surjective.lean` | `75ebfbb7b0d9a8a08dc69b39133624e073422d5c` | §6.122 descent-data map bijective for flat surjective unit (proof) |
| `Theorems/Thm_Module_Invertible_of_invertible_tensorProduct_of_faithfullyFlat.lean` | `e3f230cb0b0b37a39396da33c09ce155356e0e43` | §6.122 invertibility from faithfully-flat tensor product (theorem wrapper) |
| `P2M/Sol/S_Module_Invertible_of_invertible_tensorProduct_of_faithfullyFlat.lean` | `9200ddf8ce0f1aac3aad84289df3e95cf33f6dfb` | §6.122 invertibility from faithfully-flat tensor product (proof) |

## 97. Section-ring cocycle symmetry and tensor-product comparison support (§6.123)

These 31 exact source blobs (fourteen theorem/solution pairs and three supporting definitions) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They close the selected section-ring cocycle comparison path through the tensor-product comparison identity, graded tensor lift, section-evaluation/pullback compatibility, pullback-module cocycle composition, tensor-power pullback and unit-section coherence. Existing ProjPresentation, RelativePicard, module monoidal V2 and lower section/tensor definitions are reused from the registry.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_cocycle_trans_symm_of_cocycle.lean` | `2f0aebf1116a2bda381a087966d407e525be9b15` | §6.123 section-ring cocycle symmetry under faithfully-flat base change (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_cocycle_trans_symm_of_cocycle.lean` | `8c9b0fdb259b7c55825091b71c5e867b74f1a679` | §6.123 section-ring cocycle symmetry under faithfully-flat base change (proof) |
| `Theorems/Thm_Algebra_TensorProduct_cocycle_trans_symm_of_comparison_identities.lean` | `401fcef530190b98fb1af0e26bcc0adfcacdeffd` | §6.123 tensor-product cocycle symmetry from comparison identities (theorem wrapper) |
| `P2M/Sol/S_Algebra_TensorProduct_cocycle_trans_symm_of_comparison_identities.lean` | `8ee84298b9e1abd986e781ae078660b1589d74ef` | §6.123 tensor-product cocycle symmetry from comparison identities (proof) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_algHom_bijective_lift_tensorProduct_of_isPullback.lean` | `c7ff214996495ab50eb1e7b2567f923ab04ac54f` | §6.123 section-ring algebra-hom tensor-product lift under a pullback square (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_IsSectionRing_exists_algHom_bijective_lift_tensorProduct_of_isPullback.lean` | `8059463badf6b804ddfc8f306c5dacd38369eb6c` | §6.123 section-ring algebra-hom tensor-product lift under a pullback square (proof) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_ringHom_apply_eq_of_apply_eq_pullback.lean` | `a906213e6d93a4d68d6064265f7d04e042226c39` | §6.123 equality of graded algebra maps from section-evaluation pullback agreement (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_ringHom_apply_eq_of_apply_eq_pullback.lean` | `800427c8842f731e4637b30b1ba121a279535a09` | §6.123 equality of graded algebra maps from section-evaluation pullback agreement (proof) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_apply_comp_eq_pullback_comp_of_apply_eq_pullback.lean` | `803405de5cc2f1c7b91afb63224a3dd2e4bffc00` | §6.123 compatibility of graded algebra-map composition with pullback evaluation (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_apply_comp_eq_pullback_comp_of_apply_eq_pullback.lean` | `e9ebbbd8780f4908334608bfa4ae262e936fdca7` | §6.123 compatibility of graded algebra-map composition with pullback evaluation (proof) |
| `Theorems/Thm_AlgebraicGeometry_GradedOAlgebra_apply_eq_pullback_congr_hom.lean` | `869b76c46f3ca4892d175374c15ca9e8ec633304` | §6.123 section-evaluation pullback congruence under hom equality (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_GradedOAlgebra_apply_eq_pullback_congr_hom.lean` | `d7254aa82c7654046a4ac5ea6a2f724e790703c7` | §6.123 section-evaluation pullback congruence under hom equality (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullback_iso_trans_eq_of_cocycle.lean` | `7f6a3ce29a1e7840e732d368128608ccbb633377` | §6.123 composition of pullback module isomorphisms from a cocycle (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullback_iso_trans_eq_of_cocycle.lean` | `fd4f4a48521a682b3dc672045065fe9a4d0b17f7` | §6.123 composition of pullback module isomorphisms from a cocycle (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_app_pullbackTensorPowIso_tensorPowMapIso_comp.lean` | `bf9193bfdb87da182ffcbb333c195e6e81e3f4ab` | §6.123 pullback tensor-power section-evaluation compatibility (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_app_pullbackTensorPowIso_tensorPowMapIso_comp.lean` | `b2eda051c96e214a1f43d58b3bc26ae5837a21bc` | §6.123 pullback tensor-power section-evaluation compatibility (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_unit_app_comp_pullbackComp_inv.lean` | `779359d250d23dfdeb55d3880ba3a8c6953211a1` | §6.123 unit-section adjunction compatibility under composed pullback (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_unit_app_comp_pullbackComp_inv.lean` | `54bff5de3cf8ff2989a91c8576062cae5dfe0754` | §6.123 unit-section adjunction compatibility under composed pullback (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackTensorPowIso_trans_tensorPowMapIso_comp.lean` | `ac3013b4567c6a8b4668e183e52343d507694cd0` | §6.123 composition of tensor-power pullback and map isomorphisms (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackTensorPowIso_trans_tensorPowMapIso_comp.lean` | `69142c98b4014b18670840efb794b622f239cd31` | §6.123 composition of tensor-power pullback and map isomorphisms (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackComp_app_tensorObj.lean` | `1fcab2c6dbe83dea81f5bb7838bfa8561dfcb304` | §6.123 pullback-composition comparison on tensor objects (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackComp_app_tensorObj.lean` | `18767b10dfca72d25d7bab2b059d92b54f2f2b2e` | §6.123 pullback-composition comparison on tensor objects (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackComp_hom_app_comp_pullbackUnitIso_hom.lean` | `1517f26a85f373298d261fe3e75bd017b5957dd6` | §6.123 pullback-composition and pullback-unit isomorphism compatibility (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackComp_hom_app_comp_pullbackUnitIso_hom.lean` | `ef693ef0058ad3e5f9f5acdf4fe52236736475f3` | §6.123 pullback-composition and pullback-unit isomorphism compatibility (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackTensorUnitObjIso_eq_pullbackUnitIso.lean` | `d91eae9b4875b70aeedbc17cf1623f663fbe6801` | §6.123 tensor-unit pullback isomorphism comparison (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackTensorUnitObjIso_eq_pullbackUnitIso.lean` | `7bd62e5b4f64a6256befe4bb0cc21a6e537000e9` | §6.123 tensor-unit pullback isomorphism comparison (proof) |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_pullbackUnitIso_hom_app_pullbackLocalSection_toUnitSection_monoidalV2.lean` | `742ea8525ab2cad5da606b58c9f12b318e41ec62` | §6.123 pullback-unit map on local unit sections for monoidal V2 (theorem wrapper) |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_pullbackUnitIso_hom_app_pullbackLocalSection_toUnitSection_monoidalV2.lean` | `8bf90d55b714f2644ae95b231b5ca019b536762c` | §6.123 pullback-unit map on local unit sections for monoidal V2 (proof) |
| `Definitions/Def_AlgebraicGeometry_ModulesSectionZeroSchemeV2.lean` | `04941585673ceb1649a49e171ea1def97f20e126` | §6.123 V2 section-zero scheme and ideal-sheaf module support definition |
| `Definitions/Def_AlgebraicGeometry_ModulesSectionZeroScheme.lean` | `06ae010a4d2c9d60830391194dcf5a73f7a2d339` | §6.123 section-zero scheme and unit-section infrastructure definition |
| `Definitions/Def_AlgebraicGeometry_IdealSheafModuleV2.lean` | `d48d4057caeb8ebeca5151c1ebc27203541e1c3a` | §6.123 V2 ideal-sheaf module infrastructure definition |

## 98. Geometric faithfully-flat descent root wrapper and proof (§6.124)

These two exact source blobs pin the wrapper and proof of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`. Its selected direct custom imports include the already pinned graded section-ring construction, tensor equalizer, canonical-to-Proj construction/isomorphism, Proj pullback, invertible-module cocycle pullback, ProjPresentation base change, graded tensor/base-change helpers, both section-ring pullback lifts, tensor descent-datum comparison and the §6.123 section-ring cocycle symmetry result. The direct custom theorem/definition imports in the root solution resolve to the existing registry after §§6.113–6.124; this is source-import closure, not an external Lean replay.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_exists_descent_of_faithfullyFlat_of_cocycle.lean` | `645f0087952518d774165730b2366a2f9f0c2749` | §6.124 faithfully-flat geometric descent root theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_exists_descent_of_faithfullyFlat_of_cocycle.lean` | `dce7aeefde5fc92f60270f5ac99b7fa9fc3ee45d` | §6.124 faithfully-flat geometric descent root proof |

## 99. Discrete valuation ring, inertia and fixed-field Mathlib foundations (§6.127)

Seven proof-critical Mathlib modules are pinned at `leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d`. They support the explicit DVR criterion, fixed-field/fixing-subgroup correspondence, valuation and inertia groups, residue-field action, and algebraic-closure/Galois setup used by the audited S5 valuation chain. Other general Mathlib imports remain version-anchored by the repository's Mathlib commit and are not expanded into the file-level pin graph.

| Mathlib source file | Blob SHA | Audited role |
|---|---|---|
| `Mathlib/RingTheory/DiscreteValuationRing/Basic.lean` | `70c655827665ef8489b94d7c4eca1fd74ca54f79` | DVR criterion and irreducible-generator factorization used in the fixed-field subring proof |
| `Mathlib/FieldTheory/Galois/Infinite.lean` | `c8a3b0151ec9807401efaa05ad6746996585988c` | Infinite-Galois fixed-field and fixing-subgroup correspondence for the closed inertia subgroup |
| `Mathlib/FieldTheory/Galois/Basic.lean` | `2e094fd9f18736f2428d2146cc3b9ed17b2e42b5` | Algebraic Galois automorphism and fixed-field infrastructure over Q |
| `Mathlib/FieldTheory/IsAlgClosed/AlgebraicClosure.lean` | `b307f21014be3f0d63af3973f5ebcb5c1ce41bcc` | Algebraic-closure instances and Galois structure over the rational field |
| `Mathlib/RingTheory/Valuation/RamificationGroup.lean` | `526324963c84efb3d60a279fb7e868d0aa351178` | Valuation decomposition/inertia groups and ramification-group structures |
| `Mathlib/RingTheory/LocalRing/ResidueField/Basic.lean` | `f0629b389ce617a1fd9766ccd8c2655d493d842a` | Residue-field action and kernel criterion for inertia |
| `Mathlib/RingTheory/Valuation/ValuationSubring.lean` | `b65b444cac3bbd25df81094b3b330a1709d3f009` | Valuation-subring membership, units, maximal ideal and valuation inequalities |

## 100. Frobenius/dual-number Picard kernel and support layer (§6.128)

Twenty-six exact source blobs are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`: eleven theorem/solution pairs and four supporting definitions. This closes the selected target theorem's direct custom imports and the direct custom imports of its norm-module dual-number criterion helper. The selected files were checked for `sorry`, `admit`, `axiom` and `unsafe` tokens; none were found. The seven support proof bodies still have eleven unpinned direct theorem imports, listed in the current S5 handoff/dependency map; §6.128 does not claim recursive closure of those lower layers.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_schemeHomOverComp_eq_one_of_dualNumber_of_classifies_rigidify_normModule_of_finrank_eq_char.lean` | `fe0d7676475a894eff0b40885958e105652091c6` | Picard dual-number norm-module kernel criterion wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_schemeHomOverComp_eq_one_of_dualNumber_of_classifies_rigidify_normModule_of_finrank_eq_char.lean` | `4c832e0c914a8e66e917005abee10d8a704bd15b` | Picard norm-module dual-number kernel proof |
| `Theorems/Thm_ModularCurve_DRModelPackageLevel_eq_of_isClosed_of_comp_one_fibreMap0_pi_apply_eq.lean` | `a14a9ec7a607d344f11ced006e529ba692f7c756` | Closed-point injectivity from Frobenius place equality wrapper |
| `P2M/Sol/S_ModularCurve_DRModelPackageLevel_eq_of_isClosed_of_comp_one_fibreMap0_pi_apply_eq.lean` | `0b5505dc6d7803f2f935803dd5bcd98223666ecf` | Closed-point injectivity via placeOfPoint bijection proof |
| `Theorems/Thm_ModularCurve_DRModelPackageLevel_nonempty_twoAffineOpenCover_fibre0.lean` | `8f635572cc2cb499da4839a4efdc0e137ba2005a` | Affine two-chart cover of the special fibre wrapper |
| `P2M/Sol/S_ModularCurve_DRModelPackageLevel_nonempty_twoAffineOpenCover_fibre0.lean` | `ae36aaa9f8051c2095baefc1610b6f20d1c3998a` | Pullback of finite/infinite Igusa charts gives affine cover |
| `Theorems/Thm_AlgebraicGeometry_SmoothOfRelativeDimension_topologicalKrullDim_le.lean` | `0db39c07107f2cd7e0221c49679d7745ce487cf7` | Smooth relative-dimension to topological Krull-dimension wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothOfRelativeDimension_topologicalKrullDim_le.lean` | `b18282f3dec500477f08d53be0c1bdb865cba37b` | Krull-dimension bound from standard smoothness and Kähler differentials |
| `Theorems/Thm_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_basicOpen_refinement_basis_pushforward.lean` | `3945feba2aab02e842afa1e8b6f21e4f17cafe14` | Basic-open refinement and pushforward-basis wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_basicOpen_refinement_basis_pushforward.lean` | `77abd26b5188e855f4556421a921f22d9a8cb407` | Finite-flat pushforward basis refinement proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_isFrameOn_and_map_eq_oneAddEpsMul_smul_of_nonempty_pullback_iso_unit.lean` | `8836c18221187fd6f6a625068bb8c0ce7749a204` | Dual-number frame and one-plus-epsilon scalar comparison wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_isFrameOn_and_map_eq_oneAddEpsMul_smul_of_nonempty_pullback_iso_unit.lean` | `5cff68874f24455f9c5427e313a7020819bac18d` | Rigidified line-bundle frame construction on the dual-number thickening |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_forall_basis_pushforward_dualNumberThickening_of_forall_basis.lean` | `ec2afb462ac9a1682da5cc14427c81ea67faaba6` | Basis transport to the dual-number thickening wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_forall_basis_pushforward_dualNumberThickening_of_forall_basis.lean` | `c8f0d8ec003376b92112ea8cb97bf11b01a5d216` | Basis transport through the dual-number thickening proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_isFrameOn_normModule_and_map_eq_oneAddEpsMul_trace_smul.lean` | `8d8c43a098c9b74e0cffbb3193eab10081305ea2` | Norm-module frame/trace comparison wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_isFrameOn_normModule_and_map_eq_oneAddEpsMul_trace_smul.lean` | `9d7ed0d7703df4db774b9095acfcab53420ded5a` | Norm-module frame identity from trace and transition data |
| `Theorems/Thm_AlgebraicGeometry_trace_eq_zero_of_finrank_eq_char_of_forall_isClosed_eq.lean` | `a4aa93d414a29f8023cc781259cedf01fca375db` | Trace-zero criterion for finite flat rank equal to characteristic wrapper |
| `P2M/Sol/S_AlgebraicGeometry_trace_eq_zero_of_finrank_eq_char_of_forall_isClosed_eq.lean` | `382a3df79667237dac830e4218959590b7d01328` | Trace-zero proof via local Artinian fibres and Jacobson arguments |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_nonempty_iso_tensorUnit_of_map_eq_mul.lean` | `5a5543fec73000ec42a3cc214e957c0941340409` | Two-chart frame cocycle criterion for tensor-unit triviality wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_nonempty_iso_tensorUnit_of_map_eq_mul.lean` | `b75b87877ec670ef7690639ff86271b62b6d69b7` | Two-chart section and transition cocycle trivialization proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_nonempty_pullbackAlong_one_iso.lean` | `66f141b4458c205cacd29a2a46ba6bc0b0fead1a` | Identity section trivializes the represented relative Picard class wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_RepresentsRelSubPic_nonempty_pullbackAlong_one_iso.lean` | `24b79b6ba506a6742c53d66188e4ab2f4ca8bc78` | Relative Picard identity-class proof |
| `Definitions/Def_AlgebraicGeometry_RigKerDualNumber.lean` | `e013ca809c21cf34c834d01ebc463418c7d62c64` | Rigidified kernel on dual-number thickenings definition |
| `Definitions/Def_AlgebraicGeometry_TwoAffineOpenCoverH1BaseChange.lean` | `66eb2c29d6fbb8fb76559c5ed8d73d8ce45a8323` | Two-chart H1 base-change transition infrastructure definition |
| `Definitions/Def_AlgebraicGeometry_PicDualNumberDeformationClassSpec.lean` | `65d1a8b72d43ca92217220b761202148cecb5042` | Picard dual-number deformation-class specification |
| `Definitions/Def_AlgebraicGeometry_RelPicardStageHom.lean` | `c4e61b157055ae7ab3d2883544036dcf1b3afd9a` | Relative Picard stage morphism infrastructure |

## 101. Picard norm-module dual-number theorem support closure (§6.129)

Thirty-two exact source blobs (sixteen theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. This closes the eleven previously open direct theorem imports of the seven §6.128 support proof bodies, the four additional theorem dependencies exposed by those solutions, and the final projective module square-zero base-change pair. The direct custom theorem/definition imports of all sixteen pairs resolve to entries already present in the registry. Selected source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_Module_exists_forall_notMem_and_linearIndependent_and_smul_mem_span_of_finrank_baseChange_eq.lean` | `c6a9700f7e6d376b2360ecea1299ee6ac90eb0b3` | finite-module basis selection outside a finite set of maximal ideals wrapper |
| `P2M/Sol/S_Module_exists_forall_notMem_and_linearIndependent_and_smul_mem_span_of_finrank_baseChange_eq.lean` | `b4ddc69bde9df6f12eefde591301fd93fcc83b1d` | CRT-based local basis lift and linear independence proof |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_baseChange_sections_linearEquiv_pushforward_tensorUnit_of_affineOpen_le.lean` | `4ce13acbf6fca0001fb04a9c385a7d8200825e5a` | base-change equivalence for sections of a pushforward tensor-unit module wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_baseChange_sections_linearEquiv_pushforward_tensorUnit_of_affineOpen_le.lean` | `7e39a92e1a7fec6abf9a520136a012eacd609043` | base-change equivalence of pushforward sections proof |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_forall_exists_basis_map_eq_of_forall_isAffineOpen.lean` | `55fd079a55f845653b17496a8dbda3c201ac9341` | basis existence and restriction compatibility on affine-open covers wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_forall_exists_basis_map_eq_of_forall_isAffineOpen.lean` | `261d605a314c8471f5320fd6867aa8e08fdf75a1` | affine-cover basis construction proof |
| `Theorems/Thm_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_stage_baseChangeIsos_structureSheaf.lean` | `6be0be3af6815e747807d51a41f2656ebb3b86a6` | two-chart structure-sheaf stage base-change isomorphisms wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_stage_baseChangeIsos_structureSheaf.lean` | `5b39aebb135b0ffef513d2b73c155cc270eab542` | tensor-product affine pullback and stage structure-sheaf isomorphism proof |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_exists_isUnit_map_eq_mul_of_iso_tensorUnit.lean` | `fe5358910da3cc91331b58a422c36819259b28cd` | frame-section transition unit criterion wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_exists_isUnit_map_eq_mul_of_iso_tensorUnit.lean` | `c27b913ba7b197d94ce3eba8b33c1df02313241b` | frame-section transition unit criterion proof |
| `Theorems/Thm_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_isFrameOn_pullback_stage_of_map_eq_smul.lean` | `b5733e09160e755779368ac7ff0f0771e2746b39` | two-chart pullback of a frame section under stage scalar comparison wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_isFrameOn_pullback_stage_of_map_eq_smul.lean` | `4548e600f81599dd4795b9e92bdab09052c6857f` | pullback local-section and frame comparison proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_Scheme_Modules_IsInvertible_nonempty_iso_unit_of_dualNumber_of_reduction.lean` | `e556adcf864462fa8e2c37824e29ed4fa1ffab27` | invertible-module trivialization from a dual-number reduction wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_Scheme_Modules_IsInvertible_nonempty_iso_unit_of_dualNumber_of_reduction.lean` | `8baf5b60867f2c02f24971c845b2c47531691d23` | lift of a trivialization across the square-zero extension proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_existsUnique_eq_appLE_add_eps_mul_appLE_of_isAffineOpen.lean` | `c8cfc0dd362e527b9dfa9748a8838b63e6e97e05` | unique affine-open stage-map description in dual-number coordinates wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_existsUnique_eq_appLE_add_eps_mul_appLE_of_isAffineOpen.lean` | `5dc6a59ced505f1c6a0be2c38c29bca9202961f9` | affine-open stage-map uniqueness proof |
| `Theorems/Thm_Algebra_norm_one_add_eps_tmul.lean` | `4941b227bb76abb2bf58c558a07859b25e664280` | norm of a one-plus-epsilon tensor perturbation wrapper |
| `P2M/Sol/S_Algebra_norm_one_add_eps_tmul.lean` | `4ebc70ad345c73b549b4d7383d349d1b8a2dbc6e` | one-plus-epsilon tensor norm identity proof |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_of_iSup.lean` | `1850924dc209a0ead04e291ee100f2036962b913` | frame condition on a supremum of opens wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_of_iSup.lean` | `b316d3171cab487468ad9b2fbef829fdaa0fb121` | restriction and gluing proof for a frame over a union |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsFrameOn_exists_isUnit_smul_eq.lean` | `3ac866512ab70909d56fdc7db0b37e358c87221e` | frame-section unit scalar criterion wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsFrameOn_exists_isUnit_smul_eq.lean` | `2c66017a48bc2b82132dadd1cc56738123daf89a` | frame-section unit scalar criterion proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_isPullback_baseChangeSnd.lean` | `15c2a867d3267b183876af7110c0c86350939228` | relative Picard base-change square along the second projection wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_isPullback_baseChangeSnd.lean` | `cd0ea0350b36458fd5bf40869c2b2f30c27b90ce` | relative Picard base-change pullback proof |
| `Theorems/Thm_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_baseChangeIsos_structureSheaf.lean` | `d8a7400ca35ab53ef4fa1bbdd1b5fc2662b9d2b4` | two-affine-cover structure sheaf base-change isomorphisms wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_TwoAffineOpenCover_exists_baseChangeIsos_structureSheaf.lean` | `023d853f6c7158cb90b481ee71da96bf72f60366` | Cech-kernel and H0/H1 base-change equivalences proof |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_iso_unit_of_pullback_squareZero.lean` | `867fc35c70107214e0e475be8741194a212d32d4` | invertible-module descent over a square-zero pullback wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_nonempty_iso_unit_of_pullback_squareZero.lean` | `3600d295abf28409cc6d6bec8980b4887613ffa2` | projective module lift through square-zero quotient proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_algEquiv_sections_stage_baseChange_of_isAffineOpen.lean` | `010f94948e68a0c54098d73c9e76c23f5a9a72ee` | affine-open stage algebra equivalence after base change wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_algEquiv_sections_stage_baseChange_of_isAffineOpen.lean` | `c9b71460db3d85124abc8d14759deab6de26eefd` | affine-open algebra-equivalence and stage transport proof |
| `Theorems/Thm_Module_Projective_nonempty_linearEquiv_of_baseChange_quotient_of_squareZero.lean` | `7f7e3f7514e722c2cc3341f57da445ae1a859130` | projective module equivalence after square-zero quotient base change wrapper |
| `P2M/Sol/S_Module_Projective_nonempty_linearEquiv_of_baseChange_quotient_of_squareZero.lean` | `ebec7d8d489f2ea3ba7d3cb6a6537a8ff96deb63` | projective module base-change equivalence proof |

## 102. Joint-zero abq-fibre, toric cardinality and lower-level torsion graph (§6.131)

Thirty-two exact FLT source blobs (sixteen theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The package covers the finite upper bound for the simultaneous zero locus of the degeneracy pushforward pair, the lower cardinality bound for the toric subgroup, the nonzero abq-fibre implication, and the two lower-level torsion routes. It also pins the twelve immediate theorem/solution helpers imported by the finite-bound and nonzero-fibre proofs. The four relevant root theorem/solution pairs' direct custom imports now resolve to the immutable source registry. The selected 32 files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens. Fourteen lower dependencies remain open and are listed in the current S5 machine status.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_finite_and_natCard_le_pow_toricRank_of_ptsSp_symm_fibreMap_abqFibre_eq_zero.lean` | `6a360564cdffed38aecf195bbfd7c06e212f60f0` | §6.131 joint-zero locus finite-cardinality upper-bound wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_finite_and_natCard_le_pow_toricRank_of_ptsSp_symm_fibreMap_abqFibre_eq_zero.lean` | `89c1d6609df6fb900c8d25c67d1e3cb9cd1755db` | §6.131 finite joint-zero locus and p^toricRank upper-bound proof |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_pow_toricRank_le_card_toricPts.lean` | `0473a440fe35be2024875f690f3fdb7adb50bacc` | §6.131 lower cardinality bound for the toric point subgroup wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_pow_toricRank_le_card_toricPts.lean` | `9397999b64652762fb65a0185ed8b966f4652c5e` | §6.131 character-injectivity and toric point cardinality lower-bound proof |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_hasLowerLevelTorsion_of_ptsSp_symm_fibreMap_abqFibre_ne_zero.lean` | `d1cdc8fcac92ef99075518a3fa69d54de03e5d97` | §6.131 lower-level torsion from a nonzero abq-fibre wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_hasLowerLevelTorsion_of_ptsSp_symm_fibreMap_abqFibre_ne_zero.lean` | `35ed6ddeaddc0cc05f768ad10589b974661ec602` | §6.131 Frobenius/Hecke reduction and lower-level torsion proof |
| `Theorems/Thm_ModularCurve_hasLowerLevelTorsion_of_mem_heckeTorsion_of_degeneracyPushforwardPair_ne_zero.lean` | `397273da5ac66bb77bab6458fe9c8000e542582f` | §6.131 alternative lower-level torsion from nonzero Hecke degeneracy pair wrapper |
| `P2M/Sol/S_ModularCurve_hasLowerLevelTorsion_of_mem_heckeTorsion_of_degeneracyPushforwardPair_ne_zero.lean` | `3ce4a30db4d93ea04009180db34953f832a77d9e` | §6.131 Hecke torsion transfer from nonzero degeneracy pushforward proof |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_locallyQuasiFinite_schemeKerStr_kerPairLaw.lean` | `6371b1335de0a9c60d4ed737d111219f5ffed331` | §6.131 local quasi-finiteness of the scheme-kernel structure wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_locallyQuasiFinite_schemeKerStr_kerPairLaw.lean` | `961c49d2f8f88c0a7a038b92319cb37c6a5e376c` | §6.131 local quasi-finiteness proof for the degeneracy-kernel scheme |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_isOpenImmersion_torus_kerPair_degeneracyHom.lean` | `286822b2208f667a42315807c4828dfa67c278ca` | §6.131 torus-kernel open-immersion wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_isOpenImmersion_torus_kerPair_degeneracyHom.lean` | `7620daa3ee9985bd8e5f734786059e2975455772` | §6.131 torus-kernel open-immersion proof |
| `Theorems/Thm_AlgebraicGeometry_finite_and_natCard_sections_closedPoint_mem_le_of_finrank_opens_le.lean` | `e80d507a71bfae899a6a7bdd4a77ff5d3a6a8b59` | §6.131 finite section count bound on closed points wrapper |
| `P2M/Sol/S_AlgebraicGeometry_finite_and_natCard_sections_closedPoint_mem_le_of_finrank_opens_le.lean` | `7ded780a82de21464da48c7fd89f29102eb9dae2` | §6.131 finite section count bound on closed points proof |
| `Theorems/Thm_AlgebraicGeometry_SplitTorus_moduleFinite_and_finrank_sections_preimage_opensRange_schemeKer_eq_pow.lean` | `8eda472c1444e50a8ecb7adc429d7081af1cda21` | §6.131 module-finiteness and section-rank bound for the split-torus kernel wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SplitTorus_moduleFinite_and_finrank_sections_preimage_opensRange_schemeKer_eq_pow.lean` | `e7aecc201d825bb8d9325951ac02bbc2fc7d1214` | §6.131 split-torus kernel module-finiteness and rank proof |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_comp_degeneracyHom_eq_degeneracyHom_comp.lean` | `220e53a2dc6d79dca4d9f3df526e4618c1a5db4d` | §6.131 composition relation for degeneracy maps wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_comp_degeneracyHom_eq_degeneracyHom_comp.lean` | `fd0b5113cbc9a2c7c083a929684fc744a01a971a` | §6.131 degeneracy composition identity via geometric-point comparison proof |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_LevelData_reductionModL_smul_eq_ptsSp_symm_schemeHomOverComp.lean` | `587f1f0f5562e3cf26489ad05cd5514fd7e381f8` | §6.131 level-data reduction compatibility wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_LevelData_reductionModL_smul_eq_ptsSp_symm_schemeHomOverComp.lean` | `7b5b3ac5fbd7b6ae8fe79fb9062629814860ebc2` | §6.131 level-data reduction compatibility proof |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_ptsSp_symm_schemeHomOverComp_frobSp.lean` | `f43f3676773f3288ea2629455c9da4b0629680a3` | §6.131 Frobenius action on geometric special-fibre points wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_ptsSp_symm_schemeHomOverComp_frobSp.lean` | `154f5fd891d7c643209b665e8ce1d8d3964338c2` | §6.131 Frobenius action on geometric special-fibre points proof |
| `Theorems/Thm_AlgebraicGeometry_exists_comp_eq_of_surjective_of_locallyOfFiniteType_of_isAlgClosed.lean` | `3b54446433c714cc7df19edd2bab0bbc65ece811` | §6.131 geometric-point lifting for surjective locally finite type maps wrapper |
| `P2M/Sol/S_AlgebraicGeometry_exists_comp_eq_of_surjective_of_locallyOfFiniteType_of_isAlgClosed.lean` | `a9f04127c1731635156dfdae817b21f838c0e8d6` | §6.131 geometric-point lifting proof |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_addMonoidHom_finPts_eq_ptsSp_symm_fibreMap_abqFibre.lean` | `0ea3444d948fbcdd29ad29684c9257b0e3ea1580` | §6.131 additive map from finite points to abq-fibre points wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_addMonoidHom_finPts_eq_ptsSp_symm_fibreMap_abqFibre.lean` | `ac5da53ce92b8446e7fad9d199428ab4419ee515` | §6.131 finite-point to abq-fibre homomorphism proof |
| `Theorems/Thm_ModularCurve_MTorsionNeBot_of_surjective_of_finite.lean` | `63c9794c5b9a90da6d98f4061b30cf5297b5ff6b` | §6.131 nontrivial torsion kernel under finite surjectivity wrapper |
| `P2M/Sol/S_ModularCurve_MTorsionNeBot_of_surjective_of_finite.lean` | `8be4253bfa4079cb26de66f84afeff3392e27ec0` | §6.131 finite-surjection torsion-kernel proof |
| `Theorems/Thm_ModularCurve_surjOn_reductionModL_torsion_pow.lean` | `3fdf66209cd63a48e55b0bae1a1c0fbfc48fbd51` | §6.131 surjectivity of reduction on torsion powers wrapper |
| `P2M/Sol/S_ModularCurve_surjOn_reductionModL_torsion_pow.lean` | `4229203c30eaf495789ef7ac2499220d0ab5a09a` | §6.131 torsion-power reduction surjectivity proof |
| `Theorems/Thm_ModularCurve_jZeroTorsionFinite.lean` | `8c534487b8c9e88381361c04156030fe9c31842b` | §6.131 finiteness of J-zero torsion wrapper |
| `P2M/Sol/S_ModularCurve_jZeroTorsionFinite.lean` | `dd95b8114336f8a9e11f6f26d186fb6dcd11555f` | §6.131 J-zero torsion finiteness proof |

## 103. Néron-kernel counting, valuation lifting and Frobenius torsion foundations (§6.132)

Twenty-eight exact FLT source blobs (fourteen theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They cover the direct support layer for the §6.131 joint-zero cardinality estimate and lower-level torsion proof: valuation Krull-dimension, finite geometric-section criterion, base change of the scheme-kernel pair, special-fibre kernel finiteness/rank, open immersion, section-count estimates, valuation-ring residue lift, Hecke action commutation, the J-zero abelian-scheme model bundle, Hopf-algebra torsion structure, finite-flat multiplication, Abel-Jacobi torsion cardinality and the localized DVR. Their own next theorem imports remain explicit open work.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_ValuationSubring_krullDimLE_one_of_isAlgebraic_rat.lean` | `3db3d6f25bf27d3addd4e4484796f0db6ee21dc1` | Krull-dimension bound for algebraic extensions of Q wrapper |
| `P2M/Sol/S_ValuationSubring_krullDimLE_one_of_isAlgebraic_rat.lean` | `197ecdca4af0a98094cf0662b03595e2200899c5` | Krull-dimension bound proof |
| `Theorems/Thm_AlgebraicGeometry_isFinite_of_finite_setOf_exists_section_of_isAlgClosed.lean` | `e11701970f1425a55d10c555b13beaf8fb4a28ac` | Finiteness from a finite geometric section set wrapper |
| `P2M/Sol/S_AlgebraicGeometry_isFinite_of_finite_setOf_exists_section_of_isAlgClosed.lean` | `ede2f7663099763f5d577dd0fbd9379513c451a5` | Finiteness from finite geometric sections proof |
| `Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_isPullback_schemeKer_kerPairLaw_baseChange.lean` | `29bbea6237f19ed68757d1edbc6a0d19dc8129c7` | Base-change pullback identification for the scheme-kernel pair wrapper |
| `P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_isPullback_schemeKer_kerPairLaw_baseChange.lean` | `d7b2751fadb3d038f543b2fb2506b887d81f0ade` | Base-change pullback identification proof |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_isFinite_schemeKerStr_kerPairLaw_special_and_finrank_le.lean` | `d77b21e57fd1f5a10d131b3d1beb3472f3243581` | Finiteness and special-fibre rank bound for the Néron scheme-kernel wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_isFinite_schemeKerStr_kerPairLaw_special_and_finrank_le.lean` | `100b7520bb7dbed659ba277bd269b8a4d86afb5e` | Finiteness and special-fibre rank proof for the Néron scheme-kernel |
| `Theorems/Thm_AlgebraicGeometry_isOpenImmersion_of_isClosedImmersion_of_isReduced_of_finite_index.lean` | `4e16168e1ea56039d5fcabc73eb491a2224a290c` | Open immersion from closed immersion and finite index wrapper |
| `P2M/Sol/S_AlgebraicGeometry_isOpenImmersion_of_isClosedImmersion_of_isReduced_of_finite_index.lean` | `129eb3a417318eb620266ad24bfba3e84d341dfc` | Reduced finite-index closed-immersion argument |
| `Theorems/Thm_AlgebraicGeometry_finite_and_natCard_sections_le_of_finrank_specialFibre_le.lean` | `c1cd6a0da83a3aac584e631f26ead07bf9352f31` | Finite section-count bound from special-fibre rank wrapper |
| `P2M/Sol/S_AlgebraicGeometry_finite_and_natCard_sections_le_of_finrank_specialFibre_le.lean` | `aa91ea06f94d4c090186bc89b68b6d29b5e6a8a7` | Finite section-count bound from special-fibre rank proof |
| `Theorems/Thm_AlgebraicGeometry_SchemeHomOver_eq_of_isSeparated_of_valuationRing_of_fst_eq.lean` | `b32b1591c84e9ede83faef1a167828378791f82c` | Uniqueness over a valuation ring for a separated target wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SchemeHomOver_eq_of_isSeparated_of_valuationRing_of_fst_eq.lean` | `2e8c63fa080e51a6d0a5e03d36edb95c798c21ba` | Separated-target uniqueness over a valuation ring proof |
| `Theorems/Thm_ModularCurve_smulCommClass_JZero_of_heckeOperatorsCommuteBar.lean` | `e035c34ce17e89b355940029b3b8b36542d4a0d5` | Hecke-operator commutation action on J-zero points wrapper |
| `P2M/Sol/S_ModularCurve_smulCommClass_JZero_of_heckeOperatorsCommuteBar.lean` | `fcc0d79c8bc3c1194274d36f5307cf3d25f00873` | Hecke action commutation proof |
| `Theorems/Thm_ModularCurve_exists_abelianSchemePropertyBundle_model_jZero.lean` | `2cf22e7130b0b930405f5b17c97439ecdac95462` | Abelian-scheme property bundle for the J-zero model wrapper |
| `P2M/Sol/S_ModularCurve_exists_abelianSchemePropertyBundle_model_jZero.lean` | `30860e585a076c0bc484bda0b7d8c42143b61b44` | Abelian-scheme property bundle construction for the J-zero model |
| `Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_hopfAlgebra_torsion_of_isFinite_of_flat_schemeNsmul.lean` | `9aec3a8fbf677d8b1ccff0b3618a8efa8523f1a6` | Hopf-algebra torsion structure for finite flat scheme multiplication wrapper |
| `P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_hopfAlgebra_torsion_of_isFinite_of_flat_schemeNsmul.lean` | `61d8681c56c4e977ac33d774c20cc6448372a3b8` | Hopf-algebra torsion structure proof |
| `Theorems/Thm_ModularCurve_isFinite_and_flat_schemeNsmul_pow_of_jZeroC_points.lean` | `60d81060cf1f87b996a2e39440e60f1bb3d6cf5d` | Finite-flat scheme multiplication by a prime power on J-zero points wrapper |
| `P2M/Sol/S_ModularCurve_isFinite_and_flat_schemeNsmul_pow_of_jZeroC_points.lean` | `5dc5ae71c0b698e58397abb1207290a7b7502c2f` | Finite-flat scheme multiplication proof |
| `Theorems/Thm_ValuationRing_exists_algHom_lift_residue_of_finite_flat.lean` | `f7853f0fc932aac73c765fc16c3e5dbd9b7bc326` | Lift from residue field through a finite flat algebra wrapper |
| `P2M/Sol/S_ValuationRing_exists_algHom_lift_residue_of_finite_flat.lean` | `d3fe1e1a55164be8087405ef8f43d3a8207849d5` | Finite-flat residue-field algebra lift proof |
| `Theorems/Thm_ModularCurve_JZero_exists_abelJacobiCard.lean` | `7af6e702941c4690e9da314ce89a853f176b107d` | Cardinality of J-zero torsion via Abel-Jacobi wrapper |
| `P2M/Sol/S_ModularCurve_JZero_exists_abelJacobiCard.lean` | `182f5e83d940a2732a69922597af9050b377168d` | Abel-Jacobi torsion-cardinality proof |
| `Theorems/Thm_GaloisRep_isDiscreteValuationRing_ratLocalizedAt.lean` | `c172ab2c9e62cdde46095e047da8660d912080c9` | Discrete valuation ring at a rational prime localization wrapper |
| `P2M/Sol/S_GaloisRep_isDiscreteValuationRing_ratLocalizedAt.lean` | `b5ffcb4aaa6550de72c2c8977734410e7a7b4c89` | DVR structure at a rational prime localization proof |

## 104. Compact valuation, scheme-kernel rank and section-count closure (§6.133)

Fourteen exact source blobs (seven theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The package closes the compact valuation/counting/rank dependencies beneath §6.132: Krull-dimension of a valuation-subring comap, finite scheme-kernel rank for an open torus immersion, finite section-count bounds by tensor-product rank, and residue-pullback equality of section ranks. It also pins the three direct theorem helpers used by these proofs: the comap/transcendence-degree dimension estimate, algebra-hom cardinality versus tensor rank, and the global-sections pullback/tensor-product equivalence. The selected seven wrapper/solution pairs were source-scanned; no `sorry`, `admit`, `axiom` or `unsafe` token was found.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_ValuationSubring_ringKrullDim_le_toENat_trdeg_rat_add_one.lean` | `3db3d6f25bf27d3addd4e4484796f0db6ee21dc1` | §6.133 Krull-dimension bound for an algebraic extension of Q wrapper |
| `P2M/Sol/S_ValuationSubring_ringKrullDim_le_toENat_trdeg_rat_add_one.lean` | `197ecdca4af0a98094cf0662b03595e2200899c5` | §6.133 Krull-dimension bound proof |
| `Theorems/Thm_AlgebraicGeometry_isFinite_schemeKerStr_and_finrank_le_of_isOpenImmersion_torus.lean` | `fd0e1d89cccbdfcc3edb085ce37d697f19974b58` | §6.133 finite scheme-kernel and section-rank bound for an open torus immersion wrapper |
| `P2M/Sol/S_AlgebraicGeometry_isFinite_schemeKerStr_and_finrank_le_of_isOpenImmersion_torus.lean` | `c0591c35a94b4555732a8d40f8aff522fec1f820` | §6.133 finite scheme-kernel rank proof |
| `Theorems/Thm_AlgebraicGeometry_finite_and_natCard_le_finrank_tensorProduct_sections_of_isFinite.lean` | `dbbfed7f049404a0e92659949c6e8d1d28a98bab` | §6.133 finite section-count bound by tensor-product rank wrapper |
| `P2M/Sol/S_AlgebraicGeometry_finite_and_natCard_le_finrank_tensorProduct_sections_of_isFinite.lean` | `f7057bcfeb1fff08bb11c18cf8fd77c475d36cad` | §6.133 finite section-count bound by tensor-product rank proof |
| `Theorems/Thm_AlgebraicGeometry_finrank_sections_eq_finrank_tensorProduct_of_isPullback_residue_of_isFinite.lean` | `5093e42b9f965f02408e97ad9155f6219344016e` | §6.133 equality of section rank and residue tensor-product rank wrapper |
| `P2M/Sol/S_AlgebraicGeometry_finrank_sections_eq_finrank_tensorProduct_of_isPullback_residue_of_isFinite.lean` | `d2edb59ae32a37ef6d94fd55f6ad5635f23376bc` | §6.133 residue-pullback section-rank equality proof |
| `Theorems/Thm_ValuationSubring_ringKrullDim_le_ringKrullDim_comap_add_trdeg.lean` | `8d301a57e6f21462170d9867e14c9a7bc08c2574` | §6.133 Krull-dimension bound for a valuation-subring comap and transcendence degree wrapper |
| `P2M/Sol/S_ValuationSubring_ringKrullDim_le_ringKrullDim_comap_add_trdeg.lean` | `d6031c18472c907e343ba7afdb0b9fde28b1387a` | §6.133 valuation-subring/comap transcendence-degree dimension proof |
| `Theorems/Thm_Algebra_card_algHom_le_finrank_residueField_tensorProduct.lean` | `5aec9638bdd275756cccc189835431a9097b43e8` | §6.133 bound on algebra homomorphisms by residue-field tensor rank wrapper |
| `P2M/Sol/S_Algebra_card_algHom_le_finrank_residueField_tensorProduct.lean` | `67dc55a1d2947e0b1ceec0f5173c482376491d09` | §6.133 algebra homomorphism cardinality versus tensor rank proof |
| `Theorems/Thm_AlgebraicGeometry_exists_algEquiv_globalSections_pullback_spec_tensorProduct.lean` | `3ce4b3e0867ad5e5ce3b91c863b79e167aff6f42` | §6.133 global-sections algebra equivalence for a pullback spectrum/tensor product wrapper |
| `P2M/Sol/S_AlgebraicGeometry_exists_algEquiv_globalSections_pullback_spec_tensorProduct.lean` | `e78a5bdc9f2567f85e6d496a85ac0525b78a31ec` | §6.133 global-sections pullback/tensor-product algebra equivalence proof |

## 105. J-zero abelian-scheme model construction boundary (§6.134)

Six exact source blobs (three theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They are the direct theorem dependencies of the J-zero abelian-scheme property bundle: relative Jacobian existence from smooth relative-dimension-one finite-map data, the smooth proper model construction for the J-zero modular curve through the Igusa chart package, and the curve-over property for the full modular function field. All three wrapper/solution pairs match the immutable upstream snapshot. Their proofs expose fifteen next theorem imports, which remain open and are tracked in `data/audit-status.json`.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_exists_relJacobian_of_smoothOfRelativeDimension_one_of_finiteMapData.lean` | `1641930f3764fdf34d9048eff1aa536ef26f75f0` | §6.134 relative Jacobian existence for a smooth relative-dimension-one curve wrapper |
| `P2M/Sol/S_AlgebraicGeometry_exists_relJacobian_of_smoothOfRelativeDimension_one_of_finiteMapData.lean` | `31d7c9c9d002f803e8a3e30edffb6d57f8de2808` | §6.134 relative Jacobian construction from finite-map data proof |
| `Theorems/Thm_ModularCurve_exists_smoothProperModel_jZero_relCurve_finiteMapData_ratCurveModel.lean` | `f09c0d93cd1d7e6930e901fec3452353d77b714b` | §6.134 smooth proper model for the J-zero modular curve wrapper |
| `P2M/Sol/S_ModularCurve_exists_smoothProperModel_jZero_relCurve_finiteMapData_ratCurveModel.lean` | `97b21dd19ee005ac3295742226a5eac345e286e8` | §6.134 Igusa-chart construction of the smooth proper J-zero model proof |
| `Theorems/Thm_ModularCurve_isCurveOver_modularFunctionFieldFullC.lean` | `41173fb5673fba0c827f5677d0e852bf629673b6` | §6.134 curve-over property for the full modular function field wrapper |
| `P2M/Sol/S_ModularCurve_isCurveOver_modularFunctionFieldFullC.lean` | `b07f980fc84035bd9f8e5ea78a777c2aba667c35` | §6.134 curve-over property for the full modular function field proof |

## 106. Relative Picard representability, finite-etale charts and Abel-Jacobi group law (§6.135)

Fourteen exact source blobs (seven theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. They are the direct theorem imports of the relative Jacobian construction from finite-map data: Zariski sheaf property of the relative Picard presheaf, open representability charts, properness/geometric connectedness and smoothness of the relative Picard, finite-etale chart sections, finite-etale descent of representability, etale reducedness, and the Abel-Jacobi relative group law. All selected source files match the immutable snapshot and contain no `sorry`, `admit`, `axiom` or `unsafe` token. The next proof layer remains open and is recorded in the S5 machine status.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_representsRelSubPic_algEquivZeroCut_of_finiteMapData_of_isReduced.lean` | `6a35be29cef4a0dc9046eb327bd9c1eb32141501` | §6.135 relative Picard representability from finite-map data wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_representsRelSubPic_algEquivZeroCut_of_finiteMapData_of_isReduced.lean` | `fd32efb3926529bb6aaf8c5f0298402e2915e47c` | §6.135 relative Picard representability and zero-cut construction proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_finite_etale_hasChartSections_of_finiteMapData.lean` | `e95456f215bc99748623557c2a4b96eddf9a1c18` | §6.135 finite-etale chart sections for the relative Picard wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_finite_etale_hasChartSections_of_finiteMapData.lean` | `9a600affebaeb84f3fc3403eb20950cf32c98c3d` | §6.135 Riemann-Roch chart sections over finite-etale covers proof |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_FiniteMapData_exists_baseChange.lean` | `8cc5ba02e7905b7aa863f69e2414ec3695265804` | §6.135 smooth proper finite-map curve data base-change wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_FiniteMapData_exists_baseChange.lean` | `b0e91012f6551a3cdc3d3cf32668a71e58b7a729` | §6.135 smooth proper finite-map curve data base-change proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_isAffineOpen_of_representsRelSubPic_algEquivZeroCut_of_finiteMapData.lean` | `0ba29058cd597305db41f549335f3d3e4025a905` | §6.135 affine-open representability locus for the relative Picard wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_isAffineOpen_of_representsRelSubPic_algEquivZeroCut_of_finiteMapData.lean` | `2775dcaeb1d980e23f31172951cc883c5f69d447` | §6.135 affine-open representability locus proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_representsRelSubPic_of_finite_etale_descent_of_finiteMapData.lean` | `d3030f8649e96275bd2d259e73eb8fef580ee9de` | §6.135 relative Picard representability by finite-etale descent wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_representsRelSubPic_of_finite_etale_descent_of_finiteMapData.lean` | `53fa55829a811b4892e5d867df78784173ed384c` | §6.135 representability descent along finite-etale covers proof |
| `Theorems/Thm_Algebra_Etale_isReduced_of_isReduced_of_isNoetherianRing.lean` | `90a0b4caa899ca43c3ac104b2b2efedffb653658` | §6.135 reducedness preservation for etale algebras over Noetherian rings wrapper |
| `P2M/Sol/S_Algebra_Etale_isReduced_of_isReduced_of_isNoetherianRing.lean` | `eab1ce6b866e5daa3bb340ccd7ef91adc734d5d2` | §6.135 etale reducedness proof |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_relativeGroupLaw_abelJacobi_of_representsRelSubPic.lean` | `46242f687c7bab97ada98dcc496a32ecdfc65768` | §6.135 relative group law on the relative Picard via Abel-Jacobi wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_relativeGroupLaw_abelJacobi_of_representsRelSubPic.lean` | `314e414be43337c8188f2afeb2b41a96c1e3e16f` | §6.135 relative Picard group law and Abel-Jacobi construction proof |

## 107. Relative Picard, Riemann-Roch and Abel-Jacobi direct support imports (§6.136)

Seventy-four exact source blobs (37 theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. This is the complete set of 37 direct theorem imports of the seven §6.135 relative-Jacobian/Picard support proofs. The pinned layer covers the Zariski sheaf property, affine-limit and locally-finite-presentation criteria, relative Picard chart/section results, Euler-characteristic and Cartier-divisor support, finite-etale descent, Riemann-Roch criteria, separatedness, and Abel-Jacobi/Poincare compatibility. Each wrapper and solution SHA was re-fetched from the immutable upstream snapshot and matched exactly. All 37 solution files were scanned; none contains `sorry`, `admit`, `axiom` or `unsafe` tokens.

A combined custom-import scan of the 37 solution bodies against the full package and current registry leaves **103 lower source imports**: 15 definitions and 88 theorem modules. They are the next recursive layer and are not included in §6.136.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_RelPicard_isSheaf_relSubPicPresheaf_algEquivZeroCut_zariski_of_bijective_sections.lean` | `b58eb94a04a54b3a8c45904714cb2d80bd08a55a` | §6.136 AlgebraicGeometry_RelPicard_isSheaf_relSubPicPresheaf_algEquivZeroCut_zariski_of_bijective_sections wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_isSheaf_relSubPicPresheaf_algEquivZeroCut_zariski_of_bijective_sections.lean` | `1f97084695a7fd2cdcd3b76b02d26c4feb33fca9` | §6.136 AlgebraicGeometry_RelPicard_isSheaf_relSubPicPresheaf_algEquivZeroCut_zariski_of_bijective_sections solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_bijective_algebraMap_sections_baseChange_of_finiteMapData.lean` | `f6f9e4bf6cf7b58346895693f8e95d8f02420856` | §6.136 AlgebraicGeometry_SmoothProperCurve_bijective_algebraMap_sections_baseChange_of_finiteMapData wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_bijective_algebraMap_sections_baseChange_of_finiteMapData.lean` | `0bcbd58436eb29af22bebb3319a84a22dca18fba` | §6.136 AlgebraicGeometry_SmoothProperCurve_bijective_algebraMap_sections_baseChange_of_finiteMapData solution |
| `Theorems/Thm_AlgebraicGeometry_AffineLimit_homIsLFP_of_locallyOfFinitePresentation.lean` | `16ed38cdfe1ebb5baa80fc1611652055f422716d` | §6.136 AlgebraicGeometry_AffineLimit_homIsLFP_of_locallyOfFinitePresentation wrapper |
| `P2M/Sol/S_AlgebraicGeometry_AffineLimit_homIsLFP_of_locallyOfFinitePresentation.lean` | `9e85953e2e569a27c92bd1085f6d5ffa24c167be` | §6.136 AlgebraicGeometry_AffineLimit_homIsLFP_of_locallyOfFinitePresentation solution |
| `Theorems/Thm_AlgebraicGeometry_AffineLimit_presheafULift_isOpenImmersion_and_isLocallySurjective_of_locallyOfFiniteType.lean` | `579590c3b073255c813e81f4ca2bd64c60aa84a9` | §6.136 AlgebraicGeometry_AffineLimit_presheafULift_isOpenImmersion_and_isLocallySurjective_of_locallyOfFiniteType wrapper |
| `P2M/Sol/S_AlgebraicGeometry_AffineLimit_presheafULift_isOpenImmersion_and_isLocallySurjective_of_locallyOfFiniteType.lean` | `9f0fb9d325da86c765afc5192c42a46ff158e0cf` | §6.136 AlgebraicGeometry_AffineLimit_presheafULift_isOpenImmersion_and_isLocallySurjective_of_locallyOfFiniteType solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_isLFPSurj_relSubPicPresheaf_algEquivZeroCut.lean` | `c465e5d0cb5af84d13463262471e97a03b6a0a62` | §6.136 AlgebraicGeometry_RelPicard_isLFPSurj_relSubPicPresheaf_algEquivZeroCut wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_isLFPSurj_relSubPicPresheaf_algEquivZeroCut.lean` | `ca64b8acdd75e113aa71948eb4895ed24a64a93e` | §6.136 AlgebraicGeometry_RelPicard_isLFPSurj_relSubPicPresheaf_algEquivZeroCut solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_isLFPInj_relSubPicPresheaf_algEquivZeroCut.lean` | `1258c13519b8afc2bb1c49557246aa02bf0e5a7b` | §6.136 AlgebraicGeometry_RelPicard_isLFPInj_relSubPicPresheaf_algEquivZeroCut wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_isLFPInj_relSubPicPresheaf_algEquivZeroCut.lean` | `d4073059f2dcb9223c8af5b82256d969f084baa6` | §6.136 AlgebraicGeometry_RelPicard_isLFPInj_relSubPicPresheaf_algEquivZeroCut solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_openChart_relSubPicPresheaf_algEquivZeroCut_of_relEffCartierDiv.lean` | `4354febfaea3129e21120096819f1eb8cf574a43` | §6.136 AlgebraicGeometry_RelPicard_exists_openChart_relSubPicPresheaf_algEquivZeroCut_of_relEffCartierDiv wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_openChart_relSubPicPresheaf_algEquivZeroCut_of_relEffCartierDiv.lean` | `3d206c78fd2df3d832ada912877d8efd663e7829` | §6.136 AlgebraicGeometry_RelPicard_exists_openChart_relSubPicPresheaf_algEquivZeroCut_of_relEffCartierDiv solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_eulerChar_fibre_sectionTwist_tensor_idealModule_eq_one.lean` | `e07434230a8cccc8c55cd27518acc9a4d7d6a581` | §6.136 AlgebraicGeometry_RelPicard_eulerChar_fibre_sectionTwist_tensor_idealModule_eq_one wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_eulerChar_fibre_sectionTwist_tensor_idealModule_eq_one.lean` | `bf824e7d2695f18d5d5b35a470b9bbda63e1b693` | §6.136 AlgebraicGeometry_RelPicard_eulerChar_fibre_sectionTwist_tensor_idealModule_eq_one solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_chart_subsingleton_H1_fibre.lean` | `e4a4514372398d81ea19fb3c14dd66107243d2f3` | §6.136 AlgebraicGeometry_RelPicard_exists_chart_subsingleton_H1_fibre wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_chart_subsingleton_H1_fibre.lean` | `a3c4c7742a8b30a0025ca2370b28bc80ed3a6395` | §6.136 AlgebraicGeometry_RelPicard_exists_chart_subsingleton_H1_fibre solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_HasChartSections_forall_geometricFibre_riemannRoch_imp_eq.lean` | `c1f7fcbf6e48098a834dbb29766584a771110a87` | §6.136 AlgebraicGeometry_RelPicard_HasChartSections_forall_geometricFibre_riemannRoch_imp_eq wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_HasChartSections_forall_geometricFibre_riemannRoch_imp_eq.lean` | `85b409caa94ec82471fcf47d940f907eab7a46f1` | §6.136 AlgebraicGeometry_RelPicard_HasChartSections_forall_geometricFibre_riemannRoch_imp_eq solution |
| `Theorems/Thm_AlgebraicGeometry_RelEffCartierDiv_exists_I_eq_prodKerGraph.lean` | `a917bc6ea2bac90deac127c74001075ece17890d` | §6.136 AlgebraicGeometry_RelEffCartierDiv_exists_I_eq_prodKerGraph wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelEffCartierDiv_exists_I_eq_prodKerGraph.lean` | `579540d204361007a41deaf01eaef3a5ba16d4b1` | §6.136 AlgebraicGeometry_RelEffCartierDiv_exists_I_eq_prodKerGraph solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_isSeparated_of_representsRelSubPic_algEquivZeroCut_of_finiteMapData.lean` | `8238e203a9db24429b91e43ab9fdb3f7d321cb15` | §6.136 AlgebraicGeometry_RelPicard_isSeparated_of_representsRelSubPic_algEquivZeroCut_of_finiteMapData wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_isSeparated_of_representsRelSubPic_algEquivZeroCut_of_finiteMapData.lean` | `0dc4f75d743b7c4c7b715c73417e75517f5be5c6` | §6.136 AlgebraicGeometry_RelPicard_isSeparated_of_representsRelSubPic_algEquivZeroCut_of_finiteMapData solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_surjective_of_poincare_pullbackAlong_iso_twistModule.lean` | `b6dcbcb6c05b5f80f8704602fb880f8571fb0887` | §6.136 AlgebraicGeometry_RelPicard_surjective_of_poincare_pullbackAlong_iso_twistModule wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_surjective_of_poincare_pullbackAlong_iso_twistModule.lean` | `2acd5ee4b392e386c17ccdd839e733759acbd27e` | §6.136 AlgebraicGeometry_RelPicard_surjective_of_poincare_pullbackAlong_iso_twistModule solution |
| `Theorems/Thm_AlgebraicGeometry_RelEffCartierDiv_exists_isUniversal.lean` | `a8a01d88e16f20f01a2ccf93fa5199655382a06a` | §6.136 AlgebraicGeometry_RelEffCartierDiv_exists_isUniversal wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelEffCartierDiv_exists_isUniversal.lean` | `12515655bb56793db872dbb60df21a3907f24d5d` | §6.136 AlgebraicGeometry_RelEffCartierDiv_exists_isUniversal solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_FiniteMapData_exists_isAffineOpen_le_preimage_of_finset.lean` | `5a77dce37e5683e8efde40fd80714572542f0c65` | §6.136 AlgebraicGeometry_SmoothProperCurve_FiniteMapData_exists_isAffineOpen_le_preimage_of_finset wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_FiniteMapData_exists_isAffineOpen_le_preimage_of_finset.lean` | `acdf81bfb823a11eb432fa1d79f399895effac1c` | §6.136 AlgebraicGeometry_SmoothProperCurve_FiniteMapData_exists_isAffineOpen_le_preimage_of_finset solution |
| `Theorems/Thm_AlgebraicGeometry_RelEffCartierDiv_isInvertible_twistModule_and_nonempty_pullback_iso.lean` | `2e903b2d30f3e9728cc04e2cb792a09ab1957692` | §6.136 AlgebraicGeometry_RelEffCartierDiv_isInvertible_twistModule_and_nonempty_pullback_iso wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelEffCartierDiv_isInvertible_twistModule_and_nonempty_pullback_iso.lean` | `be2972e7b4fef62d3d1ffce4f3bdceceb78266df` | §6.136 AlgebraicGeometry_RelEffCartierDiv_isInvertible_twistModule_and_nonempty_pullback_iso solution |
| `Theorems/Thm_AlgebraicGeometry_RelEffCartierDiv_isAlgEquivZero_twistModule_fibre.lean` | `3e8589da1cb35a0160b731136d4c84405ad5a879` | §6.136 AlgebraicGeometry_RelEffCartierDiv_isAlgEquivZero_twistModule_fibre wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelEffCartierDiv_isAlgEquivZero_twistModule_fibre.lean` | `cab400723fe0d5edd499dd6f7858e0651038d0a2` | §6.136 AlgebraicGeometry_RelEffCartierDiv_isAlgEquivZero_twistModule_fibre solution |
| `Theorems/Thm_AlgebraicGeometry_RelEffCartierDiv_IsUniversal_isProper.lean` | `25b022a9033e512fb2242cdd3e10ef4613bc966f` | §6.136 AlgebraicGeometry_RelEffCartierDiv_IsUniversal_isProper wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelEffCartierDiv_IsUniversal_isProper.lean` | `c9466396bf22e42b974b79ae9497d48a19dee375` | §6.136 AlgebraicGeometry_RelEffCartierDiv_IsUniversal_isProper solution |
| `Theorems/Thm_AlgebraicGeometry_RelEffCartierDiv_IsUniversal_geometricallyConnected.lean` | `2d169d44daa398e3896e9cf0d6cc2fa6830a338d` | §6.136 AlgebraicGeometry_RelEffCartierDiv_IsUniversal_geometricallyConnected wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelEffCartierDiv_IsUniversal_geometricallyConnected.lean` | `0c55c263887ec796838ad0e4ee40440cd12eaee0` | §6.136 AlgebraicGeometry_RelEffCartierDiv_IsUniversal_geometricallyConnected solution |
| `Theorems/Thm_AlgebraicGeometry_GeometricallyConnected_of_comp_of_surjective.lean` | `33f345c9044280f10c92e8fdb60af8f1bafb3cc5` | §6.136 AlgebraicGeometry_GeometricallyConnected_of_comp_of_surjective wrapper |
| `P2M/Sol/S_AlgebraicGeometry_GeometricallyConnected_of_comp_of_surjective.lean` | `cf87512e4c68f53d6b0f4f4787ab95df405402a0` | §6.136 AlgebraicGeometry_GeometricallyConnected_of_comp_of_surjective solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_RigidifiedLineBundle_exists_of_squareZero_of_twoAffineOpenCover.lean` | `2b893cf0bf3f35d8608a7d251de7b86a69e5294f` | §6.136 AlgebraicGeometry_RelPicard_RigidifiedLineBundle_exists_of_squareZero_of_twoAffineOpenCover wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_RigidifiedLineBundle_exists_of_squareZero_of_twoAffineOpenCover.lean` | `f3a0ac97a3fb5c517f47ed916c36e880491b1191` | §6.136 AlgebraicGeometry_RelPicard_RigidifiedLineBundle_exists_of_squareZero_of_twoAffineOpenCover solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_isSheafFor_relSubPicPresheaf_algEquivZeroCut_finiteEtale_of_finiteMapData.lean` | `521eff66ba6a9278e2a9774f17969dc9650c3397` | §6.136 AlgebraicGeometry_RelPicard_isSheafFor_relSubPicPresheaf_algEquivZeroCut_finiteEtale_of_finiteMapData wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_isSheafFor_relSubPicPresheaf_algEquivZeroCut_finiteEtale_of_finiteMapData.lean` | `90c5e7fd8572ab9e63728d478ecd0b69a1869967` | §6.136 AlgebraicGeometry_RelPicard_isSheafFor_relSubPicPresheaf_algEquivZeroCut_finiteEtale_of_finiteMapData solution |
| `Theorems/Thm_AlgebraicGeometry_exists_representableBy_of_representableBy_restrict_finiteEtale.lean` | `4aee57b89296f445e55a7ac1f32835fffa299531` | §6.136 AlgebraicGeometry_exists_representableBy_of_representableBy_restrict_finiteEtale wrapper |
| `P2M/Sol/S_AlgebraicGeometry_exists_representableBy_of_representableBy_restrict_finiteEtale.lean` | `e91e11e84fe793b22dd04b0bbdf9c5aa543e5cab` | §6.136 AlgebraicGeometry_exists_representableBy_of_representableBy_restrict_finiteEtale solution |
| `Theorems/Thm_AlgebraicGeometry_smooth_isProper_geometricallyConnected_of_finiteEtale_baseChange.lean` | `71c235246362058bb6fb628a96b90038b34d850e` | §6.136 AlgebraicGeometry_smooth_isProper_geometricallyConnected_of_finiteEtale_baseChange wrapper |
| `P2M/Sol/S_AlgebraicGeometry_smooth_isProper_geometricallyConnected_of_finiteEtale_baseChange.lean` | `738bbe212d54a8708d25415f72a956954afea3f0` | §6.136 AlgebraicGeometry_smooth_isProper_geometricallyConnected_of_finiteEtale_baseChange solution |
| `Theorems/Thm_AlgebraicGeometry_RelEffCartierDiv_isInvertible_I.lean` | `876748774a240e0a04c99098f5d29846555e3c5d` | §6.136 AlgebraicGeometry_RelEffCartierDiv_isInvertible_I wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelEffCartierDiv_isInvertible_I.lean` | `3911152f4c48b3c674e47375b79ff6d247b3af58` | §6.136 AlgebraicGeometry_RelEffCartierDiv_isInvertible_I solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_abelJacobi_of_representsRelSubPic.lean` | `bc64c34157ca56cd5c1708a9f02727f66eaeddad` | §6.136 AlgebraicGeometry_RelPicard_exists_abelJacobi_of_representsRelSubPic wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_abelJacobi_of_representsRelSubPic.lean` | `7e946f9fb40169494247216af1e213be8371e840` | §6.136 AlgebraicGeometry_RelPicard_exists_abelJacobi_of_representsRelSubPic solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_baseChange_points_mul_poincare_compat.lean` | `99134eca6eb0991f16c633486b93aa54f62db4af` | §6.136 AlgebraicGeometry_RelPicard_baseChange_points_mul_poincare_compat wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_baseChange_points_mul_poincare_compat.lean` | `42f0e11d969ebed530c26bfd7a597342356786ad` | §6.136 AlgebraicGeometry_RelPicard_baseChange_points_mul_poincare_compat solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_pic0_equiv_points_abelJacobi_of_curveModel.lean` | `0776262cd8eb3bd8ac5b91539d8d4b74015e7f52` | §6.136 AlgebraicGeometry_RelPicard_exists_pic0_equiv_points_abelJacobi_of_curveModel wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_pic0_equiv_points_abelJacobi_of_curveModel.lean` | `b2f72c32a5e4fb4b29d8e873f33ba39d062af394` | §6.136 AlgebraicGeometry_RelPicard_exists_pic0_equiv_points_abelJacobi_of_curveModel solution |
| `Theorems/Thm_AlgebraicCurve_essFiniteType_functionField.lean` | `f5c788601296e96869694e59dce970807cb3b711` | §6.136 AlgebraicCurve_essFiniteType_functionField wrapper |
| `P2M/Sol/S_AlgebraicCurve_essFiniteType_functionField.lean` | `36917f85ad3ed514769f710e7bc06b25ad1dcd21` | §6.136 AlgebraicCurve_essFiniteType_functionField solution |
| `Theorems/Thm_AlgebraicGeometry_RelPicard_exists_representsRelSubPic_baseChange.lean` | `a84fb2a748793aa7b81bb9d4f3321454aed16aa8` | §6.136 AlgebraicGeometry_RelPicard_exists_representsRelSubPic_baseChange wrapper |
| `P2M/Sol/S_AlgebraicGeometry_RelPicard_exists_representsRelSubPic_baseChange.lean` | `a2e9a215dd9c99d4c65d886007d3bf5c16caf1f7` | §6.136 AlgebraicGeometry_RelPicard_exists_representsRelSubPic_baseChange solution |
| `Theorems/Thm_Algebra_Etale_exists_finite_etale_faithfullyFlat_tensorProduct_algEquiv_pi.lean` | `eb7aaa864ced0576396605954bc69005beb92d4b` | §6.136 Algebra_Etale_exists_finite_etale_faithfullyFlat_tensorProduct_algEquiv_pi wrapper |
| `P2M/Sol/S_Algebra_Etale_exists_finite_etale_faithfullyFlat_tensorProduct_algEquiv_pi.lean` | `e64e9f94fcd0734b5f631ccc6dd24a75e9c50eac` | §6.136 Algebra_Etale_exists_finite_etale_faithfullyFlat_tensorProduct_algEquiv_pi solution |
| `Theorems/Thm_AlgebraicCurve_exists_canonicalDivisor_genus_riemannRoch.lean` | `eb51fbb7c69e04c4cd73443507124dcdce149b2f` | §6.136 AlgebraicCurve_exists_canonicalDivisor_genus_riemannRoch wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_canonicalDivisor_genus_riemannRoch.lean` | `feab50bae086d9c3d2dee8cc6edde8d9427d67ee` | §6.136 AlgebraicCurve_exists_canonicalDivisor_genus_riemannRoch solution |
| `Theorems/Thm_AlgebraicCurve_RROpens_exists_injective_ell_sub_sum_single_eq_one_of_le_card.lean` | `3f8ff036cd39c1564f291e7b58d5a48912f69a32` | §6.136 AlgebraicCurve_RROpens_exists_injective_ell_sub_sum_single_eq_one_of_le_card wrapper |
| `P2M/Sol/S_AlgebraicCurve_RROpens_exists_injective_ell_sub_sum_single_eq_one_of_le_card.lean` | `644190fac1c8ea6c9dc966c78f00451b82640794` | §6.136 AlgebraicCurve_RROpens_exists_injective_ell_sub_sum_single_eq_one_of_le_card solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_exists_curveModel_iso_pullback_of_isAlgClosed.lean` | `8384efd183d843fbeb0d7705c1ec54021eeb11e8` | §6.136 AlgebraicGeometry_SmoothProperCurve_exists_curveModel_iso_pullback_of_isAlgClosed wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_exists_curveModel_iso_pullback_of_isAlgClosed.lean` | `fb36feb4b6d4f7dc6a24d89c83b76772aab5f38c` | §6.136 AlgebraicGeometry_SmoothProperCurve_exists_curveModel_iso_pullback_of_isAlgClosed solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_exists_genus_forall_geometricFibre_riemannRoch_imp_eq_of_finiteMapData.lean` | `47218747e1712b83c46d1c2a525f0fb16fc36a8b` | §6.136 AlgebraicGeometry_SmoothProperCurve_exists_genus_forall_geometricFibre_riemannRoch_imp_eq_of_finiteMapData wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_exists_genus_forall_geometricFibre_riemannRoch_imp_eq_of_finiteMapData.lean` | `f13d5f1f099270b1d2bee21d8eb42e2f0486c581` | §6.136 AlgebraicGeometry_SmoothProperCurve_exists_genus_forall_geometricFibre_riemannRoch_imp_eq_of_finiteMapData solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_exists_finite_etale_isClosedImmersion_le_finrank_of_finiteMapData.lean` | `84023f97a91c04a4eb086be10ba50a660fe17ee2` | §6.136 AlgebraicGeometry_SmoothProperCurve_exists_finite_etale_isClosedImmersion_le_finrank_of_finiteMapData wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_exists_finite_etale_isClosedImmersion_le_finrank_of_finiteMapData.lean` | `5d693fe0453af015c10611dbc576b73393f34035` | §6.136 AlgebraicGeometry_SmoothProperCurve_exists_finite_etale_isClosedImmersion_le_finrank_of_finiteMapData solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_exists_sections_injective_of_tensorProduct_algEquiv_pi.lean` | `e74adf2bbfaec2f1b917040dc17a907b6a9ab832` | §6.136 AlgebraicGeometry_SmoothProperCurve_exists_sections_injective_of_tensorProduct_algEquiv_pi wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_exists_sections_injective_of_tensorProduct_algEquiv_pi.lean` | `5ce056defe580c33ac99e05d4c31c9dad8f6a907` | §6.136 AlgebraicGeometry_SmoothProperCurve_exists_sections_injective_of_tensorProduct_algEquiv_pi solution |

## 108. Affine-limit, relative Cartier-divisor and Picard definition support (§6.137)

Eighteen exact source files are pinned at the immutable upstream snapshot `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. This includes the fifteen definition imports beneath §6.136: AffineLimit, CoherentBaseChange, DescentAction, FGSubalgebra, LocalRepresentabilityULift, relative effective Cartier-divisor functor/sum/support/twist structures, relative Picard Abel-Jacobi/chart/Theta families, the relative sub-Picard presheaf, smooth-proper curve finite-map data, and OverTotalPresheaf. It also pins the SymmetricPower definition imported by Cartier-divisor sums and the theorem/solution pair for invertibility of the inverse ideal sheaf module. All source blobs match the upstream snapshot. The 15 definitions contain no `sorry`, `admit`, `axiom` or `unsafe` tokens; the added theorem solution is also free of these markers. Direct custom imports of this definitions-support package resolve to the existing registry or these pins.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Definitions/Def_AlgebraicGeometry_AffineLimit.lean` | `76d61bb54cff4da82e7b666ba63de29c79f51116` | §6.137 AffineLimit support definition |
| `Definitions/Def_AlgebraicGeometry_CoherentBaseChange.lean` | `dd4bf25c2c29764465611e22ae485a8ec8ce40b1` | §6.137 coherent base-change definition |
| `Definitions/Def_AlgebraicGeometry_DescentAction.lean` | `cdc1595acd4e1982e28ccbaeb8a170db16da0fa3` | §6.137 finite-etale descent action definition |
| `Definitions/Def_AlgebraicGeometry_FGSubalgebra.lean` | `728c24234a01069238b96c83ce38824a5f4f2adc` | §6.137 finitely generated subalgebra support definition |
| `Definitions/Def_AlgebraicGeometry_LocalRepresentabilityULift.lean` | `4d66beb678aa14199c4d3472561e1127a7eac7a2` | §6.137 local representability lift definition |
| `Definitions/Def_AlgebraicGeometry_RelEffCartierDivFunctor.lean` | `8805213dbd42491a7ba07962a4b1e280f899f57b` | §6.137 relative effective Cartier divisor functor definition |
| `Definitions/Def_AlgebraicGeometry_RelEffCartierDivSum.lean` | `2c231d8f63a80a8d4b402ddd29c2101392f6dda9` | §6.137 relative effective Cartier divisor sum definition |
| `Definitions/Def_AlgebraicGeometry_RelEffCartierDivSupportedIn.lean` | `b4f6441d76f47092ff2a75260a86a5f304052166` | §6.137 supported-in Cartier divisor subfunctor definition |
| `Definitions/Def_AlgebraicGeometry_RelEffCartierDivTwist2.lean` | `3e334553248ad4de4df5cc9baf8b9e08553467dd` | §6.137 relative effective Cartier twist-module definition |
| `Definitions/Def_AlgebraicGeometry_RelPicardAbelJacobiFamily.lean` | `f017ef2f370bf65baff6483f5a9e6a6aa233402f` | §6.137 relative Picard Abel-Jacobi family definition |
| `Definitions/Def_AlgebraicGeometry_RelPicardChartSections.lean` | `43da995a3c8f04f95704044f6aeb3e83dd1b6c02` | §6.137 relative Picard chart-section family definition |
| `Definitions/Def_AlgebraicGeometry_RelPicardThetaBundle.lean` | `577458cf0ec876cc316d13436d6d4ca755176d6d` | §6.137 relative Picard theta bundle definition |
| `Definitions/Def_AlgebraicGeometry_RelSubPicPresheaf.lean` | `716be27fd5789573c9acf335d7e9e3f1a5ece809` | §6.137 relative sub-Picard presheaf definition |
| `Definitions/Def_AlgebraicGeometry_SmoothProperCurveFiniteMapData.lean` | `12c8888276cb8345eeb1ea0752d99405dd89b116` | §6.137 smooth proper curve finite-map data definition |
| `Definitions/Def_CategoryTheory_OverTotalPresheaf.lean` | `4b18fca6b492b0f7dd53dee56068f90175321bf2` | §6.137 over-category total presheaf definition |
| `Definitions/Def_AlgebraicCurve_SymmetricPower.lean` | `2e73d33272e0b4621a0618c9a2ba93420859d8b9` | §6.137 symmetric-power definition imported by Cartier divisor sums |
| `Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_isInvertible_invModule.lean` | `47b5815605ea9b505a4ce53a672d7778d9e76e1f` | §6.137 inverse-module invertibility theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_isInvertible_invModule.lean` | `5c0ce9e8c1f08902d7aaed9d047c8c73c7d9534b` | §6.137 inverse-module invertibility proof |

## 109. Curve-model, divisor-class and affine-cover theorem pairs (§6.138)

Eighteen exact source files (nine theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The group covers the curve-model genus identity, the H0 section-rank/ideal-kernel tensor identity, divisor-class map construction, the rational-function-field polynomial map, stalk-range equality, closed-point range, affine-open refinement, affine-open cover supremum and a principal-divisor sum construction. Every wrapper and solution SHA was fetched from the immutable upstream snapshot; no selected solution contains `sorry`, `admit`, `axiom` or `unsafe` markers. The combined direct-import scan leaves twenty unpinned theorem modules, recorded in `data/audit-status.json`.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicCurve_CurveModel_eq_genusFF_of_forall_ell_sub_ell_eq.lean` | `a955e0da5342106d55e77bd14fce4a1ed3611d2b` | §6.138 AlgebraicCurve_CurveModel_eq_genusFF_of_forall_ell_sub_ell_eq wrapper |
| `P2M/Sol/S_AlgebraicCurve_CurveModel_eq_genusFF_of_forall_ell_sub_ell_eq.lean` | `232b34d35b110b335a85bc2f1ce66bc29f67e30f` | §6.138 AlgebraicCurve_CurveModel_eq_genusFF_of_forall_ell_sub_ell_eq solution |
| `Theorems/Thm_AlgebraicCurve_CurveModel_finrank_H0_sectionsOf_invModule_prod_ker_tensor_module_prod_ker_eq_ell.lean` | `2445a4590bbd7917a62637138c9b0fad0fbb258f` | §6.138 AlgebraicCurve_CurveModel_finrank_H0_sectionsOf_invModule_prod_ker_tensor_module_prod_ker_eq_ell wrapper |
| `P2M/Sol/S_AlgebraicCurve_CurveModel_finrank_H0_sectionsOf_invModule_prod_ker_tensor_module_prod_ker_eq_ell.lean` | `afc2d13e8d3cc33524e2e0bdfd7984baf447207d` | §6.138 AlgebraicCurve_CurveModel_finrank_H0_sectionsOf_invModule_prod_ker_tensor_module_prod_ker_eq_ell solution |
| `Theorems/Thm_AlgebraicCurve_CurveModel_exists_divisorClassMap.lean` | `ea0b729d453bc9a5d863d3032bce0ec710461645` | §6.138 AlgebraicCurve_CurveModel_exists_divisorClassMap wrapper |
| `P2M/Sol/S_AlgebraicCurve_CurveModel_exists_divisorClassMap.lean` | `9831d6b1e9a4a79201f89ef4d10bff1b7ec81088` | §6.138 AlgebraicCurve_CurveModel_exists_divisorClassMap solution |
| `Theorems/Thm_AlgebraicCurve_FunctionField_exists_ratFuncAlgHom_apply_X_eq.lean` | `8326f8aa420d79af6b85234c904ae93f5d3aa570` | §6.138 AlgebraicCurve_FunctionField_exists_ratFuncAlgHom_apply_X_eq wrapper |
| `P2M/Sol/S_AlgebraicCurve_FunctionField_exists_ratFuncAlgHom_apply_X_eq.lean` | `8fad11018a30a23288331fb015e83929c8535839` | §6.138 AlgebraicCurve_FunctionField_exists_ratFuncAlgHom_apply_X_eq solution |
| `Theorems/Thm_AlgebraicCurve_eq_of_range_stalk_eq.lean` | `09d93f8783a6f150f00551bb104ba28d943bdf7f` | §6.138 AlgebraicCurve_eq_of_range_stalk_eq wrapper |
| `P2M/Sol/S_AlgebraicCurve_eq_of_range_stalk_eq.lean` | `90b3977db68c4e027a2d1268512c02e1c45e7faf` | §6.138 AlgebraicCurve_eq_of_range_stalk_eq solution |
| `Theorems/Thm_AlgebraicCurve_exists_closedPoint_range_stalk_eq.lean` | `e1da87a4a59c176a61b730731d206bef7aa0f243` | §6.138 AlgebraicCurve_exists_closedPoint_range_stalk_eq wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_closedPoint_range_stalk_eq.lean` | `dd3bdb2c45a92b1e9c7959daf09087fc218243ae` | §6.138 AlgebraicCurve_exists_closedPoint_range_stalk_eq solution |
| `Theorems/Thm_AlgebraicCurve_exists_isAffineOpen_forall_mem_of_finset.lean` | `4f0ca37ebc9a705bc3eb2d103e4c854b7f9308e6` | §6.138 AlgebraicCurve_exists_isAffineOpen_forall_mem_of_finset wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_isAffineOpen_forall_mem_of_finset.lean` | `2bed712b494805c7e6ac593846741ac0a56800a6` | §6.138 AlgebraicCurve_exists_isAffineOpen_forall_mem_of_finset solution |
| `Theorems/Thm_AlgebraicCurve_exists_isAffineOpen_sup_eq_top.lean` | `44119bb65b97fd0b4edc00a34ba0d6510e9979d4` | §6.138 AlgebraicCurve_exists_isAffineOpen_sup_eq_top wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_isAffineOpen_sup_eq_top.lean` | `ded970d3a94b1ed9ca7befd2417de36f765e55c0` | §6.138 AlgebraicCurve_exists_isAffineOpen_sup_eq_top solution |
| `Theorems/Thm_AlgebraicCurve_exists_list_isPrincipal_sub_sum_single_sub_smul_single.lean` | `bd688a3fb5599cf51b50db5231e5bb60b2119cda` | §6.138 AlgebraicCurve_exists_list_isPrincipal_sub_sum_single_sub_smul_single wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_list_isPrincipal_sub_sum_single_sub_smul_single.lean` | `dbdbd65108b2f3d609252b42d461ab2d2faf2a4b` | §6.138 AlgebraicCurve_exists_list_isPrincipal_sub_sum_single_sub_smul_single solution |

## 110. Curve-model valuation, Cech and invertible-module dependencies (§6.139)

Forty exact source files (nineteen theorem/solution pairs and two definitions) are pinned at the immutable upstream snapshot `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The theorem layer covers genus/function-field compatibility, curve-over criteria, constants and place maps, Cech section ranks, invertible-module tensor identities, stalk/valuation arguments, affine-open complements and effective principal-divisor sums. The two added definitions provide divisor Cech sections and the places-of construction. All selected wrapper/solution/definition SHAs match upstream; no selected proof/definition contains `sorry`, `admit`, `axiom` or `unsafe` markers. Direct imports were compared against the full 20-pair package and current registry; seventeen theorem modules remain open.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicCurve_eq_genusFF_of_forall_ell_sub_ell_eq.lean` | `9cdfa9f78f4f9138f60c61bb926096cd46af0e71` | §6.139 AlgebraicCurve_eq_genusFF_of_forall_ell_sub_ell_eq wrapper |
| `P2M/Sol/S_AlgebraicCurve_eq_genusFF_of_forall_ell_sub_ell_eq.lean` | `1d25350c3efaaca291ccc6b91884b446b74e6183` | §6.139 AlgebraicCurve_eq_genusFF_of_forall_ell_sub_ell_eq solution |
| `Theorems/Thm_AlgebraicCurve_isCurveOver_of_isIntegral_of_smoothOfRelativeDimension_one.lean` | `0993c64c7a284b2f1409c90228ac66577ce1cea3` | §6.139 AlgebraicCurve_isCurveOver_of_isIntegral_of_smoothOfRelativeDimension_one wrapper |
| `P2M/Sol/S_AlgebraicCurve_isCurveOver_of_isIntegral_of_smoothOfRelativeDimension_one.lean` | `8227867887c779a852296ab81c4e9530e38055c2` | §6.139 AlgebraicCurve_isCurveOver_of_isIntegral_of_smoothOfRelativeDimension_one solution |
| `Theorems/Thm_AlgebraicCurve_constantsAreBase_of_deg_eq_one.lean` | `28ddfc882297edf7b2c2f2e259627a59df61624d` | §6.139 AlgebraicCurve_constantsAreBase_of_deg_eq_one wrapper |
| `P2M/Sol/S_AlgebraicCurve_constantsAreBase_of_deg_eq_one.lean` | `b7a8a4abe14b0dded8040428e6d379a543f39621` | §6.139 AlgebraicCurve_constantsAreBase_of_deg_eq_one solution |
| `Theorems/Thm_AlgebraicCurve_isCurveOver_of_ringEquiv_functionField_of_isIntegral_of_smoothOfRelativeDimension_one.lean` | `fb0dc25e08195ef219245e782b93c145fa3567da` | §6.139 AlgebraicCurve_isCurveOver_of_ringEquiv_functionField_of_isIntegral_of_smoothOfRelativeDimension_one wrapper |
| `P2M/Sol/S_AlgebraicCurve_isCurveOver_of_ringEquiv_functionField_of_isIntegral_of_smoothOfRelativeDimension_one.lean` | `5f6f9c397f24e2761b9272a4b9b4c907481c204c` | §6.139 AlgebraicCurve_isCurveOver_of_ringEquiv_functionField_of_isIntegral_of_smoothOfRelativeDimension_one solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_mul_invModule_iso_tensor.lean` | `bdd35a099d1d0a37ad482aac3703fada9c48e6fe` | §6.139 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_mul_invModule_iso_tensor wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_mul_invModule_iso_tensor.lean` | `57a3e06256950f8cf3a1e3c075f530827a29dab6` | §6.139 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_mul_invModule_iso_tensor solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_mul_module_iso_tensor.lean` | `a68cf374f0279df4fde1af9897643b73ce2d3401` | §6.139 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_mul_module_iso_tensor wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_mul_module_iso_tensor.lean` | `e12cf2cbabfcb93ca1e3db768abc5a69e3b0ea69` | §6.139 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_nonempty_mul_module_iso_tensor solution |
| `Theorems/Thm_AlgebraicCurve_exists_placeEquiv_ord_eq_and_ell_mapDomain_eq.lean` | `ebabe1ef40d6fcdab4b8dbfb39729f5ab040a094` | §6.139 AlgebraicCurve_exists_placeEquiv_ord_eq_and_ell_mapDomain_eq wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_placeEquiv_ord_eq_and_ell_mapDomain_eq.lean` | `4e75ec37b20976de6216e67aeffbb67b78fe36c9` | §6.139 AlgebraicCurve_exists_placeEquiv_ord_eq_and_ell_mapDomain_eq solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_divisor_range_eq_lSpaceOn.lean` | `33dabb46fe3bd6b41e9708454c920a6cf8aed89f` | §6.139 AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_divisor_range_eq_lSpaceOn wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_divisor_range_eq_lSpaceOn.lean` | `775d60e0b4925e94f80a4b383d044dc5159c5c3e` | §6.139 AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_divisor_range_eq_lSpaceOn solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_unit_range_eq_lSpaceOn_zero.lean` | `7bd771cf400c50d54844adbe719bc8dc3af631eb` | §6.139 AlgebraicGeometry_Scheme_Modules_exists_unit_range_eq_lSpaceOn_zero wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_unit_range_eq_lSpaceOn_zero.lean` | `20068794afa3a8340d2bc792174c6b9c728d6956` | §6.139 AlgebraicGeometry_Scheme_Modules_exists_unit_range_eq_lSpaceOn_zero solution |
| `Theorems/Thm_AlgebraicCurve_finrank_H0_H1_sectionsOf_of_range_eq_lSpaceOn.lean` | `c333964e2e28657200cebc6b0136d8309aead18f` | §6.139 AlgebraicCurve_finrank_H0_H1_sectionsOf_of_range_eq_lSpaceOn wrapper |
| `P2M/Sol/S_AlgebraicCurve_finrank_H0_H1_sectionsOf_of_range_eq_lSpaceOn.lean` | `4a094141796703c6419bd1d33264f8b75ff7b182` | §6.139 AlgebraicCurve_finrank_H0_H1_sectionsOf_of_range_eq_lSpaceOn solution |
| `Theorems/Thm_AlgebraicCurve_ell_add_of_forall_eq_ord.lean` | `c4d13562580f70da98d8318f5047eb1062220552` | §6.139 AlgebraicCurve_ell_add_of_forall_eq_ord wrapper |
| `P2M/Sol/S_AlgebraicCurve_ell_add_of_forall_eq_ord.lean` | `180bbd8da6812ee9bb0a34f042c70efe8f7f1d9d` | §6.139 AlgebraicCurve_ell_add_of_forall_eq_ord solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isPrincipal_sub_sub_of_presentations_tensor.lean` | `57a7b2f2ceec22bf3da898d7f9d2a43cb3e549cd` | §6.139 AlgebraicGeometry_Scheme_Modules_isPrincipal_sub_sub_of_presentations_tensor wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isPrincipal_sub_sub_of_presentations_tensor.lean` | `7b5ebf8e927a380f656574cc20643c882c02d0b8` | §6.139 AlgebraicGeometry_Scheme_Modules_isPrincipal_sub_sub_of_presentations_tensor solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_isPrincipal_sub_single_of_presentation_ker_pow.lean` | `373780f99ffdc2014571e30dc7064098d1002665` | §6.139 AlgebraicGeometry_Scheme_Modules_isPrincipal_sub_single_of_presentation_ker_pow wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_isPrincipal_sub_single_of_presentation_ker_pow.lean` | `7442da2cabd6b9ee950c85c783adc46bfd4ba93a` | §6.139 AlgebraicGeometry_Scheme_Modules_isPrincipal_sub_single_of_presentation_ker_pow solution |
| `Theorems/Thm_AlgebraicCurve_isClosed_singleton_of_ne_genericPoint.lean` | `79a3d2b53b5c750f6ace242000ba731894849f56` | §6.139 AlgebraicCurve_isClosed_singleton_of_ne_genericPoint wrapper |
| `P2M/Sol/S_AlgebraicCurve_isClosed_singleton_of_ne_genericPoint.lean` | `7e259b78cd1fd178851f352a3f0b3575af990599` | §6.139 AlgebraicCurve_isClosed_singleton_of_ne_genericPoint solution |
| `Theorems/Thm_AlgebraicCurve_isAffineOpen_of_maximal_domain.lean` | `e0a5b90cc9c007efd5530c94095d8334e7bb5659` | §6.139 AlgebraicCurve_isAffineOpen_of_maximal_domain wrapper |
| `P2M/Sol/S_AlgebraicCurve_isAffineOpen_of_maximal_domain.lean` | `deafbac2f20af26458f990c2495962bc4cf87bb2` | §6.139 AlgebraicCurve_isAffineOpen_of_maximal_domain solution |
| `Theorems/Thm_AlgebraicCurve_exists_transcendental_mem_range_stalk_iff_ne.lean` | `2fb90f97a3509707eeaf921f6928a785f5db79e9` | §6.139 AlgebraicCurve_exists_transcendental_mem_range_stalk_iff_ne wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_transcendental_mem_range_stalk_iff_ne.lean` | `7a11de42a35e935053cbdbdd30098b5a8ff1de55` | §6.139 AlgebraicCurve_exists_transcendental_mem_range_stalk_iff_ne solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Opens_range_algebraMap_functionField_eq_iInf.lean` | `d3943bd0cd140bcfbec12f5405c5e02667be5b7f` | §6.139 AlgebraicGeometry_Scheme_Opens_range_algebraMap_functionField_eq_iInf wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Opens_range_algebraMap_functionField_eq_iInf.lean` | `5ab1e04c740d38fabc5341c94367b4cab54e41b3` | §6.139 AlgebraicGeometry_Scheme_Opens_range_algebraMap_functionField_eq_iInf solution |
| `Theorems/Thm_AlgebraicCurve_finite_compl_of_isOpen.lean` | `e628747e922bcbe26b581b7bdadd85ecdd6f0e23` | §6.139 AlgebraicCurve_finite_compl_of_isOpen wrapper |
| `P2M/Sol/S_AlgebraicCurve_finite_compl_of_isOpen.lean` | `bc3630bc68dd6adbbf353e34366c11f574aca7ff` | §6.139 AlgebraicCurve_finite_compl_of_isOpen solution |
| `Theorems/Thm_AlgebraicCurve_RROpens_exists_effective_sub_add_smul_single_mem_principal.lean` | `aced83fb171c11ff52a408807780f878c9e21072` | §6.139 AlgebraicCurve_RROpens_exists_effective_sub_add_smul_single_mem_principal wrapper |
| `P2M/Sol/S_AlgebraicCurve_RROpens_exists_effective_sub_add_smul_single_mem_principal.lean` | `8ecae5746779854471c7d0e1f1b917c9306ee161` | §6.139 AlgebraicCurve_RROpens_exists_effective_sub_add_smul_single_mem_principal solution |
| `Definitions/Def_AlgebraicCurve_CechSectionsOfDivisor.lean` | `88b798142018c2dfebbe528864809a18c11715ee` | §6.139 Cech sections for divisor definition |
| `Definitions/Def_AlgebraicCurve_PlacesOf.lean` | `25b347cd8ac902947e15443bb698bcb1aa5854ea` | §6.139 places-of divisor support definition |

## 111. Recursive curve-model, Cech and invertible-module dependencies (§6.140)

Fifty exact source files (25 theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The group closes the seventeen direct theorem imports below §6.139 and eight recursively exposed support pairs. All blob SHAs were fetched from the immutable upstream snapshot; selected source scans found no placeholder or axiom tokens.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicCurve_exists_transcendental_isSeparable_of_finrank_kaehlerDifferential_eq_one.lean` | `3ad8e3132323e499e4765bc467b1cefcb4b6ded0` | §6.140 AlgebraicCurve_exists_transcendental_isSeparable_of_finrank_kaehlerDifferential_eq_one theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_transcendental_isSeparable_of_finrank_kaehlerDifferential_eq_one.lean` | `1b09999a7ad032ec9446b7200fc12e14511f106d` | §6.140 AlgebraicCurve_exists_transcendental_isSeparable_of_finrank_kaehlerDifferential_eq_one solution |
| `Theorems/Thm_AlgebraicCurve_range_algebraMap_functionField_eq_iInf_of_isAffineOpen.lean` | `c9d8418af183a52a6dc36321855262d5113e7679` | §6.140 AlgebraicCurve_range_algebraMap_functionField_eq_iInf_of_isAffineOpen theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_range_algebraMap_functionField_eq_iInf_of_isAffineOpen.lean` | `19a3460831d64213331cb041c8c188060502a1fc` | §6.140 AlgebraicCurve_range_algebraMap_functionField_eq_iInf_of_isAffineOpen solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_dual_tensor.lean` | `0d8a8dd639c5e1a9c7f4d8231c2b0aa9ab730483` | §6.140 AlgebraicGeometry_Scheme_Modules_IsInvertible_dual_tensor theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_dual_tensor.lean` | `575bb3e4a700be6b39581aed4ce61517ac3ddc44` | §6.140 AlgebraicGeometry_Scheme_Modules_IsInvertible_dual_tensor solution |
| `Theorems/Thm_AlgebraicCurve_Place_exists_not_mem_and_forall_ne_mem.lean` | `ce14999e165b8ee9b0e94d547986483bb005ebf1` | §6.140 AlgebraicCurve_Place_exists_not_mem_and_forall_ne_mem theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_Place_exists_not_mem_and_forall_ne_mem.lean` | `62aa626c58dd21ba87378fc1b191863921aaa452` | §6.140 AlgebraicCurve_Place_exists_not_mem_and_forall_ne_mem solution |
| `Theorems/Thm_AlgebraicCurve_cechRiemannRoch_of_genusReached.lean` | `d4180b5877a4dba5a9636199b0dabd3741f5d100` | §6.140 AlgebraicCurve_cechRiemannRoch_of_genusReached theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_cechRiemannRoch_of_genusReached.lean` | `10fbf9fd3210230de2c0fe983c0d4ffb316ff433` | §6.140 AlgebraicCurve_cechRiemannRoch_of_genusReached solution |
| `Theorems/Thm_AlgebraicCurve_exists_place_range_stalk_eq.lean` | `6d44a7222b9d4f4b3a2275cc99aa22048269483e` | §6.140 AlgebraicCurve_exists_place_range_stalk_eq theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_place_range_stalk_eq.lean` | `baf49adb4226f1d17e716f548cef4d96d57c7e21` | §6.140 AlgebraicCurve_exists_place_range_stalk_eq solution |
| `Theorems/Thm_AlgebraicCurve_nonempty_linearEquiv_cechH0_and_cechH1_sectionsOf_of_range_eq_lSpaceOn.lean` | `8d253d527033a005406d0b6d90faf0cbbb16b962` | §6.140 AlgebraicCurve_nonempty_linearEquiv_cechH0_and_cechH1_sectionsOf_of_range_eq_lSpaceOn theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_nonempty_linearEquiv_cechH0_and_cechH1_sectionsOf_of_range_eq_lSpaceOn.lean` | `6feaf835860d03d604858dee326ba25ea955d8d9` | §6.140 AlgebraicCurve_nonempty_linearEquiv_cechH0_and_cechH1_sectionsOf_of_range_eq_lSpaceOn solution |
| `Theorems/Thm_AlgebraicCurve_placesOf_union_eq_univ_of_sup_eq_top.lean` | `5ac435e761c47517118c7c85e4025c1e9902d05e` | §6.140 AlgebraicCurve_placesOf_union_eq_univ_of_sup_eq_top theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_placesOf_union_eq_univ_of_sup_eq_top.lean` | `d57ea82f3b3e203ea27ed9fdbddc7223fb2b39f0` | §6.140 AlgebraicCurve_placesOf_union_eq_univ_of_sup_eq_top solution |
| `Theorems/Thm_AlgebraicGeometry_IsAffineOpen_range_algebraMap_functionField_eq_iInf.lean` | `8c58c61e46c09b9c87498aba56f22af1c1d8d44e` | §6.140 AlgebraicGeometry_IsAffineOpen_range_algebraMap_functionField_eq_iInf theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_IsAffineOpen_range_algebraMap_functionField_eq_iInf.lean` | `c0e273b8543c2ec7ae2a05c0febec7a9f0a33962` | §6.140 AlgebraicGeometry_IsAffineOpen_range_algebraMap_functionField_eq_iInf solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Hom_ord_eq_of_ker_pow_ideal_eq_span.lean` | `44d96f6086905d0d49fbc5ce7fb10b9d297240fe` | §6.140 AlgebraicGeometry_Scheme_Hom_ord_eq_of_ker_pow_ideal_eq_span theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Hom_ord_eq_of_ker_pow_ideal_eq_span.lean` | `4db5a7dffbc9d958e55d24947be66a01a2bd3833` | §6.140 AlgebraicGeometry_Scheme_Hom_ord_eq_of_ker_pow_ideal_eq_span solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_exists_divisor_range_invModule_eq_lSpaceOn.lean` | `e957c981a44983347d93fc7d355e0f88b1cce7e3` | §6.140 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_exists_divisor_range_invModule_eq_lSpaceOn theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_exists_divisor_range_invModule_eq_lSpaceOn.lean` | `f5099b365636942132de05662cf8bf308851c53c` | §6.140 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_exists_divisor_range_invModule_eq_lSpaceOn solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_exists_divisor_range_module_eq_lSpaceOn.lean` | `664654d11d41d2a64c41d0bdadd55b2b803ac3a3` | §6.140 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_exists_divisor_range_module_eq_lSpaceOn theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_exists_divisor_range_module_eq_lSpaceOn.lean` | `edd12b4f619b126e6f27c7ac1693c6c2699e1e9c` | §6.140 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_exists_divisor_range_module_eq_lSpaceOn solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_eq_mul_and_eq_add_ord_of_presentations.lean` | `e815f2fac7f84656fa1fab363ff59ed46f7a9f82` | §6.140 AlgebraicGeometry_Scheme_Modules_exists_eq_mul_and_eq_add_ord_of_presentations theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_eq_mul_and_eq_add_ord_of_presentations.lean` | `919a011cd68ebe738a32e9211f647745085aed16` | §6.140 AlgebraicGeometry_Scheme_Modules_exists_eq_mul_and_eq_add_ord_of_presentations solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Opens_finite_preimage_singleton_toSpecPolynomial.lean` | `974318aa26bfbdc991585a12206fa4be071daef1` | §6.140 AlgebraicGeometry_Scheme_Opens_finite_preimage_singleton_toSpecPolynomial theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Opens_finite_preimage_singleton_toSpecPolynomial.lean` | `57556a63c2da503b7687a9b15050db7b8e86d450` | §6.140 AlgebraicGeometry_Scheme_Opens_finite_preimage_singleton_toSpecPolynomial solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Opens_isProper_toSpecPolynomial_of_maximal.lean` | `ddae6b68a9452d9044d7d86b4306a6eedc0c398d` | §6.140 AlgebraicGeometry_Scheme_Opens_isProper_toSpecPolynomial_of_maximal theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Opens_isProper_toSpecPolynomial_of_maximal.lean` | `91f6f869a89f533e788a081dfe8f41ecd28fb187` | §6.140 AlgebraicGeometry_Scheme_Opens_isProper_toSpecPolynomial_of_maximal solution |
| `Theorems/Thm_AlgebraicGeometry_not_isAffine_of_isProper_of_smoothOfRelativeDimension_one.lean` | `f0aa496fa6263b9efd588c3bf20c85a60a70ae87` | §6.140 AlgebraicGeometry_not_isAffine_of_isProper_of_smoothOfRelativeDimension_one theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_not_isAffine_of_isProper_of_smoothOfRelativeDimension_one.lean` | `a3a828b6a306563ac55019496ab7d56cb1d0ea50` | §6.140 AlgebraicGeometry_not_isAffine_of_isProper_of_smoothOfRelativeDimension_one solution |
| `Theorems/Thm_AlgebraicGeometry_valuationRing_stalk_of_smoothOfRelativeDimension_one.lean` | `b46e7ef333dff280854d8803772ce7def2042a13` | §6.140 AlgebraicGeometry_valuationRing_stalk_of_smoothOfRelativeDimension_one theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_valuationRing_stalk_of_smoothOfRelativeDimension_one.lean` | `142d234ec9ed6448a26ae78dcb3214a6adaae407` | §6.140 AlgebraicGeometry_valuationRing_stalk_of_smoothOfRelativeDimension_one solution |
| `Theorems/Thm_AlgebraicCurve_one_le_deg.lean` | `313de4816097b99f0d1b49f469363c69a385ce65` | §6.140 AlgebraicCurve_one_le_deg theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_one_le_deg.lean` | `bc0d1f52a1eee80a333f841c748509628c031c5e` | §6.140 AlgebraicCurve_one_le_deg solution |
| `Theorems/Thm_AlgebraicCurve_RiemannGenusReachedAt_eq_of_ge.lean` | `362a4a98550163698d24e9011e6e287e85ee0802` | §6.140 AlgebraicCurve_RiemannGenusReachedAt_eq_of_ge theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_RiemannGenusReachedAt_eq_of_ge.lean` | `8726b7eaace4552496310139d4944bad94e13850` | §6.140 AlgebraicCurve_RiemannGenusReachedAt_eq_of_ge solution |
| `Theorems/Thm_AlgebraicCurve_finite_H1_of_genusReached.lean` | `7e86eff82a72211f326656ee251c76c6c9b7461d` | §6.140 AlgebraicCurve_finite_H1_of_genusReached theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_finite_H1_of_genusReached.lean` | `552bc6ecb685929e309a838da20120cbb081e5af` | §6.140 AlgebraicCurve_finite_H1_of_genusReached solution |
| `Theorems/Thm_AlgebraicCurve_cechH1ToH1_bijective.lean` | `e6bb66f42c1484f380c09e64d31bcdead4966af5` | §6.140 AlgebraicCurve_cechH1ToH1_bijective theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_cechH1ToH1_bijective.lean` | `1362c8145b0731d4c1e8b24a5d01b01cda9b5551` | §6.140 AlgebraicCurve_cechH1ToH1_bijective solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_exists_forall_eq_mul_of_presentations.lean` | `f12237709cede32073a28e91ee5cc1ed9a76068b` | §6.140 AlgebraicGeometry_Scheme_Modules_exists_forall_eq_mul_of_presentations theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_exists_forall_eq_mul_of_presentations.lean` | `28c1c26699bbd280d9563e25d5d8928373008bd2` | §6.140 AlgebraicGeometry_Scheme_Modules_exists_forall_eq_mul_of_presentations solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_zeroSchemeIdeal_invModuleSection.lean` | `4a0f7763bdd05accde1b93db0875d17aea9229e2` | §6.140 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_zeroSchemeIdeal_invModuleSection theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_zeroSchemeIdeal_invModuleSection.lean` | `2d8456f16e2ace59143fbc298219e0a4c8e417ad` | §6.140 AlgebraicGeometry_Scheme_IdealSheafData_IsInvertible_zeroSchemeIdeal_invModuleSection solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_coeffIdeal_le_and_ideal_zeroSchemeIdeal_eq.lean` | `5acb7e7848a6a4faa73c0ecaaf6bb16151764508` | §6.140 AlgebraicGeometry_Scheme_Modules_IsInvertible_coeffIdeal_le_and_ideal_zeroSchemeIdeal_eq theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_coeffIdeal_le_and_ideal_zeroSchemeIdeal_eq.lean` | `b3395efbd8222c27b906bda1ff7e3b34bb103740` | §6.140 AlgebraicGeometry_Scheme_Modules_IsInvertible_coeffIdeal_le_and_ideal_zeroSchemeIdeal_eq solution |
| `Theorems/Thm_AlgebraicCurve_exists_mem_lSpaceOn_adicValuation_eq_of_riemannGenusReachedAt.lean` | `ed56f604f5c96e231bb8f23aa2f3db081f24db08` | §6.140 AlgebraicCurve_exists_mem_lSpaceOn_adicValuation_eq_of_riemannGenusReachedAt theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_mem_lSpaceOn_adicValuation_eq_of_riemannGenusReachedAt.lean` | `51eb74a0f1fa7aba7c44313b6477460c31753261` | §6.140 AlgebraicCurve_exists_mem_lSpaceOn_adicValuation_eq_of_riemannGenusReachedAt solution |

## 112. Adelic, Cech and invertible-module source dependencies (§6.141)

Twenty-six exact source files (thirteen theorem/solution pairs) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The group closes the eight direct theorem imports identified after §6.140 and five additional theorem pairs exposed by their solution imports. All wrapper/solution SHAs were fetched from the immutable upstream snapshot; selected source scans found no placeholder or axiom tokens.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicCurve_mem_adeleSpace_iff_mem_repartitions.lean` | `d8ad4c3213db4cbdd1508d1ba64f9f70c957906b` | §6.141 AlgebraicCurve_mem_adeleSpace_iff_mem_repartitions theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_mem_adeleSpace_iff_mem_repartitions.lean` | `1e66be81b925584abb4a3ac5f4a9d271577d7bf3` | §6.141 AlgebraicCurve_mem_adeleSpace_iff_mem_repartitions solution |
| `Theorems/Thm_AlgebraicCurve_mem_repartitionsOf_iff_coe_mem_adeleBdd.lean` | `7d0366b9ae8b13c38f30e7c0042d7a4e5c8e80cc` | §6.141 AlgebraicCurve_mem_repartitionsOf_iff_coe_mem_adeleBdd theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_mem_repartitionsOf_iff_coe_mem_adeleBdd.lean` | `e1717f7b337cc50abe9197adc37fde88f76deb6c` | §6.141 AlgebraicCurve_mem_repartitionsOf_iff_coe_mem_adeleBdd solution |
| `Theorems/Thm_AlgebraicCurve_exists_forall_adicValuation_sub_le_of_riemannGenusReachedAt.lean` | `36e25634d5500faf63e2aafab6a0860aef401716` | §6.141 AlgebraicCurve_exists_forall_adicValuation_sub_le_of_riemannGenusReachedAt theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_exists_forall_adicValuation_sub_le_of_riemannGenusReachedAt.lean` | `534a0b7e5b5386a757cac33602fe135e24494e81` | §6.141 AlgebraicCurve_exists_forall_adicValuation_sub_le_of_riemannGenusReachedAt solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_ev_app_and_isIso_curry_braiding_ev.lean` | `169f58df5cba1eac6e97ac17f1bd04ef19d2b98e` | §6.141 AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_ev_app_and_isIso_curry_braiding_ev theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_ev_app_and_isIso_curry_braiding_ev.lean` | `9af8302ac02119d923428d965a7673dcb9343c01` | §6.141 AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_ev_app_and_isIso_curry_braiding_ev solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_ofUnitSection_sectionDual_app.lean` | `1d979495994be0275126ef13bea69524bffe0718` | §6.141 AlgebraicGeometry_Scheme_Modules_ofUnitSection_sectionDual_app theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_ofUnitSection_sectionDual_app.lean` | `36c14c79cc588bbf9c83b52aadb4ef551749ace0` | §6.141 AlgebraicGeometry_Scheme_Modules_ofUnitSection_sectionDual_app solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_exists_comap_eq_of_openCover.lean` | `534592f1784a5cc3e9dd84b5b886c32360dcbc10` | §6.141 AlgebraicGeometry_Scheme_IdealSheafData_exists_comap_eq_of_openCover theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_exists_comap_eq_of_openCover.lean` | `9906c6d1a9168218c8736a3e3d9a97688737ee62` | §6.141 AlgebraicGeometry_Scheme_IdealSheafData_exists_comap_eq_of_openCover solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_IdealSheafData_ideal_comap_of_le.lean` | `65c76e790486b1374e094a3e49f20191161218fc` | §6.141 AlgebraicGeometry_Scheme_IdealSheafData_ideal_comap_of_le theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_IdealSheafData_ideal_comap_of_le.lean` | `aa3e1b167ad8a2a1e4f8da040ab0951a74e523f3` | §6.141 AlgebraicGeometry_Scheme_IdealSheafData_ideal_comap_of_le solution |
| `Theorems/Thm_AlgebraicCurve_Place_exists_forall_adicValuation_sub_eq.lean` | `b7247357d50a19a95f65531d71454bfdcbc2de5e` | §6.141 AlgebraicCurve_Place_exists_forall_adicValuation_sub_eq theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_Place_exists_forall_adicValuation_sub_eq.lean` | `cb285e68860b0650ee01f714924045f6e9070548` | §6.141 AlgebraicCurve_Place_exists_forall_adicValuation_sub_eq solution |
| `Theorems/Thm_AlgebraicCurve_adeleSpace_eq_of_genusReached.lean` | `33cb3c05435753ac3ae86023f6d20180ce12cfc9` | §6.141 AlgebraicCurve_adeleSpace_eq_of_genusReached theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_adeleSpace_eq_of_genusReached.lean` | `2b670e654a16c927c58dd6496e5576a022031edf` | §6.141 AlgebraicCurve_adeleSpace_eq_of_genusReached solution |
| `Theorems/Thm_CategoryTheory_MonoidalClosed_isIso_ev_app_and_isIso_curry_braiding_ev_of_tensor_iso_unit.lean` | `435af343d428ec11f8c36f1b170e6773e9c991d6` | §6.141 CategoryTheory_MonoidalClosed_isIso_ev_app_and_isIso_curry_braiding_ev_of_tensor_iso_unit theorem wrapper |
| `P2M/Sol/S_CategoryTheory_MonoidalClosed_isIso_ev_app_and_isIso_curry_braiding_ev_of_tensor_iso_unit.lean` | `700a1744181bc8f8af4a348151b6aad3c760ddcb` | §6.141 CategoryTheory_MonoidalClosed_isIso_ev_app_and_isIso_curry_braiding_ev_of_tensor_iso_unit solution |
| `Theorems/Thm_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensor_inverse.lean` | `5cb4666d0bad3884625fe02d31e93e43b4f56379` | §6.141 AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensor_inverse theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensor_inverse.lean` | `24ce4d0a72a255be8b42d7d485854a730a582347` | §6.141 AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensor_inverse solution |
| `Theorems/Thm_AlgebraicCurve_Place_exists_forall_adicValuation_sub_le.lean` | `2f6ac57f4c319ffa2da5e0557392704244c69eb2` | §6.141 AlgebraicCurve_Place_exists_forall_adicValuation_sub_le theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_Place_exists_forall_adicValuation_sub_le.lean` | `c6b9e71952d12d7df0a8d0b21e03dbd1a0ad388b` | §6.141 AlgebraicCurve_Place_exists_forall_adicValuation_sub_le solution |
| `Theorems/Thm_AlgebraicCurve_Place_exists_forall_ord_eq_finset.lean` | `da8480d74103de5e4e9f50d082d5d45d2d531913` | §6.141 AlgebraicCurve_Place_exists_forall_ord_eq_finset theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_Place_exists_forall_ord_eq_finset.lean` | `2b98312f0d34cd227a163da4f194e9c6decb1544` | §6.141 AlgebraicCurve_Place_exists_forall_ord_eq_finset solution |

## 113. J-zero Igusa and characteristic-p model dependencies (§6.142)

Seventeen exact source files (eight theorem/solution pairs and one definition) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. These close the direct theorem/definition imports of the J-zero model roots. Every wrapper/solution/definition SHA was fetched from the immutable upstream snapshot; selected theorem proof scans found no placeholder or axiom tokens.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_algEquiv_rat_tensor_chartAlg_chartRing.lean` | `ca6c58f11ead12e6b051db7b98993e5bb451261c` | theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_algEquiv_rat_tensor_chartAlg_chartRing.lean` | `2c9d0eca5c1ff33f47e8af16eb2b5eb52fa714eb` | solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_genericFibreIso_chartPin_galoisCompat_and_ratPlaceCompat.lean` | `bd98d7cf5d7e0157c4415b6fa5c06517228d64b7` | theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_genericFibreIso_chartPin_galoisCompat_and_ratPlaceCompat.lean` | `b0b7d594ba8eb44fd8b94a32b52100c84733205d` | solution |
| `Theorems/Thm_ModularCurve_CharPModel_finiteDimensional_adjoin_jBar.lean` | `6ac986a35815a682f0024c7150411c983909727a` | theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_finiteDimensional_adjoin_jBar.lean` | `38388e2f8a92977a5eeb0ed8c3bca9c45149f856` | solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_spBase_and_cuspChart_centrePin_of_genericFibre_iso_ofGenerator.lean` | `9c68ad2d56b6fd6bf5a4735cc55c73e19d0d0e1f` | theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_spBase_and_cuspChart_centrePin_of_genericFibre_iso_ofGenerator.lean` | `482f5a0379146f0610260f7a50abb02b2bcb032f` | solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_coeffEmb_sub_mem_nonunits_pointEquivPlace_ofGenerator_of_chartPin.lean` | `493b3e28364593ea158e4ffd1ceb116198711948` | theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_coeffEmb_sub_mem_nonunits_pointEquivPlace_ofGenerator_of_chartPin.lean` | `11565817a1a8d7435fa00692fcc674ad2fe64f8d` | solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_pointReduction_eq_congr_spPlace_of_cuspChart_centrePin.lean` | `6ca1a372db0f57c306c3d5a8d2e1c80e0946ea6c` | theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_pointReduction_eq_congr_spPlace_of_cuspChart_centrePin.lean` | `919dfef771461a1d92da71174f659173bfc2671b` | solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_schemeHomOver_finiteMapData_levelSetsGenericallyEtale.lean` | `121b84d04388f4186c3521854fe8d1c61f96b481` | theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_schemeHomOver_finiteMapData_levelSetsGenericallyEtale.lean` | `4594dc4ac2d7783f03450677e2b225afeef68edb` | solution |
| `Theorems/Thm_ModularCurve_CharPModel_FibreModel_isPlaceReductionModL_congr_spPlace.lean` | `a1e0abd3c0cd33dca242c97112fa788e39ff7b85` | theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_FibreModel_isPlaceReductionModL_congr_spPlace.lean` | `ab7cd94184ca18ca8b984378b14d727543cc2062` | solution |
| `Definitions/Def_JacJ1_ChartAlgebra.lean` | `21630cb986f4754c4f7f78e32958b41fd2332692` | chart-algebra definition |

## 114. J-zero Igusa model source dependencies (§6.143)

Fifty-one exact source files (24 theorem/solution pairs and three definitions) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. Every wrapper, solution and definition blob SHA was fetched from the immutable upstream snapshot; selected source scans found no placeholder or axiom tokens.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_genericFibreIso_chartPin_and_galoisCompat.lean` | `8eadc6708e721b935e41e7961d2ad2fcb853057c` | §6.143 ModularCurve_IgusaScheme_exists_genericFibreIso_chartPin_and_galoisCompat theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_genericFibreIso_chartPin_and_galoisCompat.lean` | `479b956b6e8edbd52abcb3f4299866a324134a6a` | §6.143 ModularCurve_IgusaScheme_exists_genericFibreIso_chartPin_and_galoisCompat solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_genericFibreIso_rat_chartPin.lean` | `c4e73b54f8ca709d23da8d202f7c36727edd90db` | §6.143 ModularCurve_IgusaScheme_exists_genericFibreIso_rat_chartPin theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_genericFibreIso_rat_chartPin.lean` | `ea113fec632d3031bfbe70ddfaaaa9d749bb8afb` | §6.143 ModularCurve_IgusaScheme_exists_genericFibreIso_rat_chartPin solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_ratPlaceCompat_of_chartPins.lean` | `ba44203de7fe231c2b124ec826b8aea863b66395` | §6.143 ModularCurve_IgusaScheme_ratPlaceCompat_of_chartPins theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_ratPlaceCompat_of_chartPins.lean` | `67088840c647bc127ac6008ee8c949bf2b3cac69` | §6.143 ModularCurve_IgusaScheme_ratPlaceCompat_of_chartPins solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_iso_glued_pullback_igusaTo_of_algEquiv_chartAlg_chartRing.lean` | `de0bc72bb4e4d7e8b8d997c378d16080c9458a2a` | §6.143 ModularCurve_IgusaScheme_exists_iso_glued_pullback_igusaTo_of_algEquiv_chartAlg_chartRing theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_iso_glued_pullback_igusaTo_of_algEquiv_chartAlg_chartRing.lean` | `51aaf416f63b8b8dea2b78114852b450674a15ed` | §6.143 ModularCurve_IgusaScheme_exists_iso_glued_pullback_igusaTo_of_algEquiv_chartAlg_chartRing solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing_apply_tmul.lean` | `51158ec3b14e9c2a6c98c69526ec39bc48539c06` | §6.143 ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing_apply_tmul theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing_apply_tmul.lean` | `cf7970d12fbd7eb18d38c047a9f7dcdd6b7f2c5d` | §6.143 ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing_apply_tmul solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg_of_lift.lean` | `4a533d2b48c8fee8cbba2297108e35fe6d27610c` | §6.143 ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg_of_lift theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg_of_lift.lean` | `f1d4c46d2734cac9e625cc6b1fa76e2c6d6817a1` | §6.143 ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg_of_lift solution |
| `Theorems/Thm_ModularCurve_CharPModel_FibreModel_coe_piFin_eq_coeffRed.lean` | `11b86e838eba310b668de6b60796ce8e296da74f` | §6.143 ModularCurve_CharPModel_FibreModel_coe_piFin_eq_coeffRed theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_FibreModel_coe_piFin_eq_coeffRed.lean` | `bdafaf8e63e33ae1324424a3eb56c7b3a42a4a8e` | §6.143 ModularCurve_CharPModel_FibreModel_coe_piFin_eq_coeffRed solution |
| `Theorems/Thm_ModularCurve_CharPModel_FibreModel_coe_piInf_eq_coeffRed_of_cuspChart.lean` | `808272ff25194367312c7070324c6f89316ad668` | §6.143 ModularCurve_CharPModel_FibreModel_coe_piInf_eq_coeffRed_of_cuspChart theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_FibreModel_coe_piInf_eq_coeffRed_of_cuspChart.lean` | `83ba04dd0082ad8519a709a055c91b775ae2b3e8` | §6.143 ModularCurve_CharPModel_FibreModel_coe_piInf_eq_coeffRed_of_cuspChart solution |
| `Theorems/Thm_ModularCurve_mem_integralCoeffs_of_integral_affineBaseFin.lean` | `c5e6ffe840bb1ec1098879ccc184f5af61f468fe` | §6.143 ModularCurve_mem_integralCoeffs_of_integral_affineBaseFin theorem wrapper |
| `P2M/Sol/S_ModularCurve_mem_integralCoeffs_of_integral_affineBaseFin.lean` | `83f9204da4ec44c90a078d71da75c909fd021c53` | §6.143 ModularCurve_mem_integralCoeffs_of_integral_affineBaseFin solution |
| `Theorems/Thm_ModularCurve_mem_integralCoeffs_of_integral_affineBaseInf.lean` | `81d0340d926ca8e82c459578f8731ddac6539606` | §6.143 ModularCurve_mem_integralCoeffs_of_integral_affineBaseInf theorem wrapper |
| `P2M/Sol/S_ModularCurve_mem_integralCoeffs_of_integral_affineBaseInf.lean` | `f72b015249a728666e4df9bd0528230902443735` | §6.143 ModularCurve_mem_integralCoeffs_of_integral_affineBaseInf solution |
| `Theorems/Thm_AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iota0.lean` | `e1ab1c7dabd4d9f94f1f4c637e484b30e65aa4b7` | §6.143 AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iota0 theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iota0.lean` | `b274ff2c2a63371595722f0dc4863d90bc9b7f9e` | §6.143 AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iota0 solution |
| `Theorems/Thm_AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iotaInf.lean` | `bbb557d5b03c64826db1b4b599d8811b00afe389` | §6.143 AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iotaInf theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iotaInf.lean` | `98d3d5407692a7d48b3e16fe71585577f3b29828` | §6.143 AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iotaInf solution |
| `Theorems/Thm_ModularCurve_jqModC_ne_zero.lean` | `b4ed1eb3e9cd1bc2b816d1d5042b2111deef9ef4` | §6.143 ModularCurve_jqModC_ne_zero theorem wrapper |
| `P2M/Sol/S_ModularCurve_jqModC_ne_zero.lean` | `7d64c1030e874d829b91e647abbd8901b9302863` | §6.143 ModularCurve_jqModC_ne_zero solution |
| `Theorems/Thm_ModularCurve_finiteDimensional_adjoin_jqModC.lean` | `b53df81a65ccb16fc67a3b9e385f2c23f4f13147` | §6.143 ModularCurve_finiteDimensional_adjoin_jqModC theorem wrapper |
| `P2M/Sol/S_ModularCurve_finiteDimensional_adjoin_jqModC.lean` | `65ab725c3bc2f31c6eefb2a6344e555f03d792f6` | §6.143 ModularCurve_finiteDimensional_adjoin_jqModC solution |
| `Theorems/Thm_ModularCurve_isSeparable_adjoin_jqModC_of_isAlgebraic.lean` | `6896d5d573293ed2bc9b24be53946f1d0e304b00` | §6.143 ModularCurve_isSeparable_adjoin_jqModC_of_isAlgebraic theorem wrapper |
| `P2M/Sol/S_ModularCurve_isSeparable_adjoin_jqModC_of_isAlgebraic.lean` | `24c00ce4f79b1783387e41373c3c0622873bddb7` | §6.143 ModularCurve_isSeparable_adjoin_jqModC_of_isAlgebraic solution |
| `Theorems/Thm_ValuationSubring_exists_ratLocalizedAt_ringHom_of_liesOverPrime.lean` | `91a97bccc7e28533858c1b5307a9629b9e27cf8d` | §6.143 ValuationSubring_exists_ratLocalizedAt_ringHom_of_liesOverPrime theorem wrapper |
| `P2M/Sol/S_ValuationSubring_exists_ratLocalizedAt_ringHom_of_liesOverPrime.lean` | `e5ba38db99a00d0aa934ca6982e8b55a9ce1981b` | §6.143 ValuationSubring_exists_ratLocalizedAt_ringHom_of_liesOverPrime solution |
| `Theorems/Thm_ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_finChart_centrePin.lean` | `cdb3885a3d583f754f0715850523f948028dcef0` | §6.143 ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_finChart_centrePin theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_finChart_centrePin.lean` | `27f26da8e407653d6fb75ecad09282d4b131710f` | §6.143 ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_finChart_centrePin solution |
| `Theorems/Thm_ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_infChart_centrePin_of_mem_maximalIdeal.lean` | `1a4a2d27b515ae6627f24c724ebfa69881f81bdf` | §6.143 ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_infChart_centrePin_of_mem_maximalIdeal theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_infChart_centrePin_of_mem_maximalIdeal.lean` | `83666b25b774ba1b317bc93b7fc6d61201f9d348` | §6.143 ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_infChart_centrePin_of_mem_maximalIdeal solution |
| `Theorems/Thm_ModularCurve_IgusaScheme_exists_eq_spec_map_comp_iotaFin_or_iotaInf_of_mem_maximalIdeal.lean` | `f8f849f400b035fa55bc53360a8e048a7eaabf25` | §6.143 ModularCurve_IgusaScheme_exists_eq_spec_map_comp_iotaFin_or_iotaInf_of_mem_maximalIdeal theorem wrapper |
| `P2M/Sol/S_ModularCurve_IgusaScheme_exists_eq_spec_map_comp_iotaFin_or_iotaInf_of_mem_maximalIdeal.lean` | `4403b2ca7cce05ed359c13327665172cffa04576` | §6.143 ModularCurve_IgusaScheme_exists_eq_spec_map_comp_iotaFin_or_iotaInf_of_mem_maximalIdeal solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_exists_finiteMapData_le_isUnit_of_twoAffineOpenCover.lean` | `f29a31b2a751a638307c394cdc15d9cbc5376f32` | §6.143 AlgebraicGeometry_SmoothProperCurve_exists_finiteMapData_le_isUnit_of_twoAffineOpenCover theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_exists_finiteMapData_le_isUnit_of_twoAffineOpenCover.lean` | `60bfceaa3c0ba287bd11394ec2d64fd94546af02` | §6.143 AlgebraicGeometry_SmoothProperCurve_exists_finiteMapData_le_isUnit_of_twoAffineOpenCover solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_exists_polynomial_isUnit_aeval_imp_etale_levelSet.lean` | `0b72736ab4920f2411a87b41d3d5bf4e713d54b8` | §6.143 AlgebraicGeometry_SmoothProperCurve_exists_polynomial_isUnit_aeval_imp_etale_levelSet theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_exists_polynomial_isUnit_aeval_imp_etale_levelSet.lean` | `417fe6338a893e252a649c8b59f52fa16869bd33` | §6.143 AlgebraicGeometry_SmoothProperCurve_exists_polynomial_isUnit_aeval_imp_etale_levelSet solution |
| `Theorems/Thm_ModularCurve_CharPModel_FibreModel_mapDomain_spPlace_eq_ord_coeffMap.lean` | `6d7a89a3693db91560c170bbf70984a1de25a905` | §6.143 ModularCurve_CharPModel_FibreModel_mapDomain_spPlace_eq_ord_coeffMap theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_FibreModel_mapDomain_spPlace_eq_ord_coeffMap.lean` | `7e8c383738c5a03dbc84825b18e87a6cb48155ae` | §6.143 ModularCurve_CharPModel_FibreModel_mapDomain_spPlace_eq_ord_coeffMap solution |
| `Theorems/Thm_AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iota0_comap.lean` | `7bad91152a7b1d1af6133b50af9a6ac7f3c8c6b8` | §6.143 AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iota0_comap theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iota0_comap.lean` | `2510a1776bef27c1b76b725018d50d316d40192e` | §6.143 AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iota0_comap solution |
| `Theorems/Thm_AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iotaInf_comap.lean` | `a4671fd70f4c16fa138155ced96a4879894a6822` | §6.143 AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iotaInf_comap theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iotaInf_comap.lean` | `0f5312b26c3f42dd231fbcfc6f4e39427c21c77d` | §6.143 AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iotaInf_comap solution |
| `Definitions/Def_ModularCurve_SpecializationMap.lean` | `9350722e8a304f48b91bb4bcc8b642a093c44720` | §6.143 modular-curve specialization map definition |
| `Definitions/Def_ModularCurve_FibreModelCuspChart.lean` | `18b2fb30cdab532953878e5a4f127600b203e8a8` | §6.143 fibre-model cusp-chart definition |
| `Definitions/Def_ModularCurve_CharPReduction.lean` | `0f2b6e623e89a4a2dae0308de17dc21c96249acb` | §6.143 characteristic-p reduction definition |

## 115. Regular-prolongation, modular-polynomial and two-chart dependencies (§6.144)

Fifty-five exact source files (27 theorem/solution pairs and one definition) are pinned at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. Every wrapper, solution and definition SHA matches the immutable upstream snapshot; selected source scans found no placeholder or axiom tokens.

| External FLT source file | Blob SHA | Audited role |
|---|---|---|
| `Theorems/Thm_AlgebraicCurve_RegularProlongation_residue_integralClosure_surjective_of_genusFF_eq.lean` | `b0ae04c7075cff58d1adbfbc9aec2d8da153ef8a` | §6.144 AlgebraicCurve_RegularProlongation_residue_integralClosure_surjective_of_genusFF_eq theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_RegularProlongation_residue_integralClosure_surjective_of_genusFF_eq.lean` | `cbdd3976f1564828e9a00a0e7b6bee79b23f236a` | §6.144 AlgebraicCurve_RegularProlongation_residue_integralClosure_surjective_of_genusFF_eq solution |
| `Theorems/Thm_AlgebraicCurve_RegularProlongation_exists_monic_coeff_natDegree_le_of_forall_valuationSubring.lean` | `141d878b94bb444ca0e749ea21dd9a6176d90adc` | §6.144 AlgebraicCurve_RegularProlongation_exists_monic_coeff_natDegree_le_of_forall_valuationSubring theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_RegularProlongation_exists_monic_coeff_natDegree_le_of_forall_valuationSubring.lean` | `58941bbf538c3c9573504e4d2997fe812bd087cd` | §6.144 AlgebraicCurve_RegularProlongation_exists_monic_coeff_natDegree_le_of_forall_valuationSubring solution |
| `Theorems/Thm_AlgebraicCurve_RegularProlongation_eq_integers_of_forall_mem_adjoin_iff.lean` | `a8bf91e62e530bdf97841dea4f8ce448a9423a6e` | §6.144 AlgebraicCurve_RegularProlongation_eq_integers_of_forall_mem_adjoin_iff theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_RegularProlongation_eq_integers_of_forall_mem_adjoin_iff.lean` | `c4da995b6c509add5e1843c7fc0b24947f066d8a` | §6.144 AlgebraicCurve_RegularProlongation_eq_integers_of_forall_mem_adjoin_iff solution |
| `Theorems/Thm_ModularCurve_modularFunctionFieldC_eq_modularFunctionFieldFullC_of_charZero.lean` | `1c809cb1a8117d3a6fd97ad7ccd0c2d0f063dba8` | §6.144 ModularCurve_modularFunctionFieldC_eq_modularFunctionFieldFullC_of_charZero theorem wrapper |
| `P2M/Sol/S_ModularCurve_modularFunctionFieldC_eq_modularFunctionFieldFullC_of_charZero.lean` | `f71fa751c9939d7578eee0cf0e05419a501697c0` | §6.144 ModularCurve_modularFunctionFieldC_eq_modularFunctionFieldFullC_of_charZero solution |
| `Theorems/Thm_ModularCurve_CharPReduction_mem_modularLocalized_of_eval2_monic.lean` | `ea189650c9cec07f16ec4351e77269a58fed1fbc` | §6.144 ModularCurve_CharPReduction_mem_modularLocalized_of_eval2_monic theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPReduction_mem_modularLocalized_of_eval2_monic.lean` | `f33847d0f0ec76641bad44326c88b0fc95277f2d` | §6.144 ModularCurve_CharPReduction_mem_modularLocalized_of_eval2_monic solution |
| `Theorems/Thm_ModularCurve_finrank_adjoin_jqNModC_eq_dedekindPsi_of_socket.lean` | `62a5f086bbc3d678bd58d3795e3f019a1aefb720` | §6.144 ModularCurve_finrank_adjoin_jqNModC_eq_dedekindPsi_of_socket theorem wrapper |
| `P2M/Sol/S_ModularCurve_finrank_adjoin_jqNModC_eq_dedekindPsi_of_socket.lean` | `d4fcd25e06b8423b8a4898c293433f52edd1d1c4` | §6.144 ModularCurve_finrank_adjoin_jqNModC_eq_dedekindPsi_of_socket solution |
| `Theorems/Thm_ModularCurve_StarBank_starBank.lean` | `08da4e6bf949fe5fc791b280d117201df983fa33` | §6.144 ModularCurve_StarBank_starBank theorem wrapper |
| `P2M/Sol/S_ModularCurve_StarBank_starBank.lean` | `550c735673a56b7147fddf7202484a4b9d14de78` | §6.144 ModularCurve_StarBank_starBank solution |
| `Theorems/Thm_Polynomial_natDegree_le_of_aeval_mul_inv_pow_mem_adjoin_inv.lean` | `efcd7515d6021689c9ade234cea5ebc3a84abb1d` | §6.144 Polynomial_natDegree_le_of_aeval_mul_inv_pow_mem_adjoin_inv theorem wrapper |
| `P2M/Sol/S_Polynomial_natDegree_le_of_aeval_mul_inv_pow_mem_adjoin_inv.lean` | `8d45eb617828d3ff702d9b95225dba34ddd65a3d` | §6.144 Polynomial_natDegree_le_of_aeval_mul_inv_pow_mem_adjoin_inv solution |
| `Theorems/Thm_ModularCurve_ModularPolynomialData_natDegree_coeff_le.lean` | `986862bab4b7619c34fdaf52c7359d19b23a5c0d` | §6.144 ModularCurve_ModularPolynomialData_natDegree_coeff_le theorem wrapper |
| `P2M/Sol/S_ModularCurve_ModularPolynomialData_natDegree_coeff_le.lean` | `3c6e2e26a2aa181089ea5772b49b42e4cf9ecd1e` | §6.144 ModularCurve_ModularPolynomialData_natDegree_coeff_le solution |
| `Theorems/Thm_ModularCurve_swapBivar_eq_of_evalSymm.lean` | `b863827cbe66bd9159fc4830ba996b0137be2380` | §6.144 ModularCurve_swapBivar_eq_of_evalSymm theorem wrapper |
| `P2M/Sol/S_ModularCurve_swapBivar_eq_of_evalSymm.lean` | `b8b48290f238c198bc82ec0b783b765365b9b3b0` | §6.144 ModularCurve_swapBivar_eq_of_evalSymm solution |
| `Theorems/Thm_ModularCurve_coeff_coeff_swapBivar.lean` | `8d5fab3f053b4bedec0bd5bf73fb81ac9c9dc7a1` | §6.144 ModularCurve_coeff_coeff_swapBivar theorem wrapper |
| `P2M/Sol/S_ModularCurve_coeff_coeff_swapBivar.lean` | `16ef426476bbc66dc360bde1a6e81cdb378b1baa` | §6.144 ModularCurve_coeff_coeff_swapBivar solution |
| `Theorems/Thm_ModularCurve_CharPReduction_modularRedLocHom_mem.lean` | `628ed10ea0d5d59d7c6e7298dc74e3dc86201985` | §6.144 ModularCurve_CharPReduction_modularRedLocHom_mem theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPReduction_modularRedLocHom_mem.lean` | `ca2e46eabe7c4bfa8333bc5381998abd9bdb0caf` | §6.144 ModularCurve_CharPReduction_modularRedLocHom_mem solution |
| `Theorems/Thm_ModularCurve_CharPModel_exists_monic_eval2_inv_mul_inv_pow_eq_zero.lean` | `0c03d8f49e36e218108e53840a629def3f740a86` | §6.144 ModularCurve_CharPModel_exists_monic_eval2_inv_mul_inv_pow_eq_zero theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_exists_monic_eval2_inv_mul_inv_pow_eq_zero.lean` | `9f46f1522b2b93f3bb083a865bc095f3d3d26044` | §6.144 ModularCurve_CharPModel_exists_monic_eval2_inv_mul_inv_pow_eq_zero solution |
| `Theorems/Thm_ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero.lean` | `c67ac757c5bf2b4db7bf72b874f759d26c9e0d8d` | §6.144 ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero.lean` | `ddefdca8c92512ffae49f5e82463171ff3ef64f0` | §6.144 ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero solution |
| `Theorems/Thm_ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero_inv.lean` | `c211ee5288a6fe2adb66c3532ea7e1b8bd99b1ef` | §6.144 ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero_inv theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero_inv.lean` | `ce6becbe37e68f56def26aaf2f3203f36bac6a9c` | §6.144 ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero_inv solution |
| `Theorems/Thm_ModularCurve_exists_forall_coeff_smul_mem_of_forall_ord_neg.lean` | `2d80f4f279dbbe8ffdab747992c040dda95be3c0` | §6.144 ModularCurve_exists_forall_coeff_smul_mem_of_forall_ord_neg theorem wrapper |
| `P2M/Sol/S_ModularCurve_exists_forall_coeff_smul_mem_of_forall_ord_neg.lean` | `8b4310cebfd5fe5c015cb79a6d44ec87b53a2f8b` | §6.144 ModularCurve_exists_forall_coeff_smul_mem_of_forall_ord_neg solution |
| `Theorems/Thm_ModularCurve_isSeparable_jqNModC_of_separable_phi_map.lean` | `e5bf71191706302188aa96dfdcece162b3870959` | §6.144 ModularCurve_isSeparable_jqNModC_of_separable_phi_map theorem wrapper |
| `P2M/Sol/S_ModularCurve_isSeparable_jqNModC_of_separable_phi_map.lean` | `4c28ffccde63a726ba4fd8a86cf295aae537ac7a` | §6.144 ModularCurve_isSeparable_jqNModC_of_separable_phi_map solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_exists_forall_le_exists_section_invModule_disjoint_of_twoAffineOpenCover.lean` | `c62e69f8b9418ee52f0fbaa3edc7ba5fdc4c2d52` | §6.144 AlgebraicGeometry_SmoothProperCurve_exists_forall_le_exists_section_invModule_disjoint_of_twoAffineOpenCover theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_exists_forall_le_exists_section_invModule_disjoint_of_twoAffineOpenCover.lean` | `8129c527aef14774a8d586304d8c9298d4c050e9` | §6.144 AlgebraicGeometry_SmoothProperCurve_exists_forall_le_exists_section_invModule_disjoint_of_twoAffineOpenCover solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_exists_twoChartPoleDatum_of_section_invModule.lean` | `5ca622dc06b57fd8385e5ba0649fe8c14889a5a7` | §6.144 AlgebraicGeometry_SmoothProperCurve_exists_twoChartPoleDatum_of_section_invModule theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_exists_twoChartPoleDatum_of_section_invModule.lean` | `66bc3d4596af82048a7a0b046583a103de7556b5` | §6.144 AlgebraicGeometry_SmoothProperCurve_exists_twoChartPoleDatum_of_section_invModule solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_flat_aeval_of_twoChartPoleDatum.lean` | `c5c9c91186cb1fe2ec877e4c4463995ce9455576` | §6.144 AlgebraicGeometry_SmoothProperCurve_flat_aeval_of_twoChartPoleDatum theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_flat_aeval_of_twoChartPoleDatum.lean` | `3b4e1efc8541911110d70faf6b102a8c62bc7725` | §6.144 AlgebraicGeometry_SmoothProperCurve_flat_aeval_of_twoChartPoleDatum solution |
| `Theorems/Thm_AlgebraicGeometry_SmoothProperCurve_finrank_levelSet_field_of_twoChartPoleDatum.lean` | `b8167e191b98686979b60d822d86074382f621ee` | §6.144 AlgebraicGeometry_SmoothProperCurve_finrank_levelSet_field_of_twoChartPoleDatum theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_SmoothProperCurve_finrank_levelSet_field_of_twoChartPoleDatum.lean` | `85795f8ce00a3a3b4cc145f5d6d5e51aea76388c` | §6.144 AlgebraicGeometry_SmoothProperCurve_finrank_levelSet_field_of_twoChartPoleDatum solution |
| `Theorems/Thm_Algebra_levelSet_finite_free_finrank_of_flat_polynomial.lean` | `1f502ce63ee7c2bb36801aa2285adf7205b2d653` | §6.144 Algebra_levelSet_finite_free_finrank_of_flat_polynomial theorem wrapper |
| `P2M/Sol/S_Algebra_levelSet_finite_free_finrank_of_flat_polynomial.lean` | `2e3a07e099db999f0505ec00ce981d390cd0dabd` | §6.144 Algebra_levelSet_finite_free_finrank_of_flat_polynomial solution |
| `Theorems/Thm_AlgebraicCurve_RegularProlongation_ord_residue_le_sum_ord_of_isIntegral_adjoin.lean` | `58acff1b90b495199b7c4f425f44aadcd0c8bedb` | §6.144 AlgebraicCurve_RegularProlongation_ord_residue_le_sum_ord_of_isIntegral_adjoin theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_RegularProlongation_ord_residue_le_sum_ord_of_isIntegral_adjoin.lean` | `3387ed844af2ba55ef55808eb1d0acd8aca1a039` | §6.144 AlgebraicCurve_RegularProlongation_ord_residue_le_sum_ord_of_isIntegral_adjoin solution |
| `Theorems/Thm_AlgebraicCurve_RegularProlongation_sum_ord_eq_sum_ord_residue_of_isIntegral_adjoin.lean` | `9282237019eec5ab1607d8cb328beed5291891c9` | §6.144 AlgebraicCurve_RegularProlongation_sum_ord_eq_sum_ord_residue_of_isIntegral_adjoin theorem wrapper |
| `P2M/Sol/S_AlgebraicCurve_RegularProlongation_sum_ord_eq_sum_ord_residue_of_isIntegral_adjoin.lean` | `030c76fa5ff91c5cd5d2c8ecc8d6acf36799f3b4` | §6.144 AlgebraicCurve_RegularProlongation_sum_ord_eq_sum_ord_residue_of_isIntegral_adjoin solution |
| `Theorems/Thm_ValuationSubring_exists_le_forall_mem_iff_apply_mem.lean` | `8e2095dedc06dcbefae6c856886178da55d86f9f` | §6.144 ValuationSubring_exists_le_forall_mem_iff_apply_mem theorem wrapper |
| `P2M/Sol/S_ValuationSubring_exists_le_forall_mem_iff_apply_mem.lean` | `7bb1cc6388a4c4163983388cf79f552c5397824e` | §6.144 ValuationSubring_exists_le_forall_mem_iff_apply_mem solution |
| `Theorems/Thm_ModularCurve_jqNModC_prime_not_mem_adjoin_of_charZero.lean` | `d76f441b1a4943305fd12cef0f28f7d1a434df33` | §6.144 ModularCurve_jqNModC_prime_not_mem_adjoin_of_charZero theorem wrapper |
| `P2M/Sol/S_ModularCurve_jqNModC_prime_not_mem_adjoin_of_charZero.lean` | `225633c42ac95f98de5916f8c5026b0d67ec606f` | §6.144 ModularCurve_jqNModC_prime_not_mem_adjoin_of_charZero solution |
| `Theorems/Thm_ModularCurve_CharPModel_chart_dichotomy_jBar.lean` | `0edb967f4a5358f0218cfea1862baf2dd03c75b9` | §6.144 ModularCurve_CharPModel_chart_dichotomy_jBar theorem wrapper |
| `P2M/Sol/S_ModularCurve_CharPModel_chart_dichotomy_jBar.lean` | `6bac9d22688729edfbce985ee89c6ee14ec39046` | §6.144 ModularCurve_CharPModel_chart_dichotomy_jBar solution |
| `Definitions/Def_ValuationSubring_RatPlaceCenterHelpers.lean` | `2656a5ac90386d3ab5aca95e7ae11b9ccea1fcec` | §6.144 rational-place centre helper definition |

## 116. S3 root-theorem wrapper pins for the bounded proof-spine matrix

All six theorem wrappers below were fetched and SHA-checked at the immutable upstream FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. Their corresponding solution files are already represented in the registry. The matrix records their exact contracts and role in the S3 root composition.

| External source path | Blob SHA | Role |
|---|---|---|
| `Theorems/Thm_FreyPackage_frey_no_cofixed_large.lean` | `8a7b6f2bbccdb1cbe5f91e9ffab5c127f5cc3bf4` | S3 large-prime root theorem wrapper: no Galois-stable cofixed line for p ≥ 17 |
| `Theorems/Thm_FreyPackage_Mazur_Frey_of_a_mod_eight.lean` | `9ee637b4e76c36d0c3bc30e79343130983ad13ea` | S3 local a mod 8 irreducibility wrapper |
| `Theorems/Thm_FreyPackage_frey_no_cofixed_of_a_mod_eight.lean` | `3cf723e5eeb0b8115866e55dab3bde5ef241bf2f` | S3 local a mod 8 cofixed-line exclusion wrapper |
| `Theorems/Thm_FreyPackage_frey_reducible_hasCofixedLine.lean` | `17feeec2346da9d8b051ce73666c11d50a32ad74` | S3 bridge from reducible residual representation to a stable cofixed submodule |
| `Theorems/Thm_FreyPackage_frey_no_cofixed_small.lean` | `de035b3700dd399d375f168efa346afbc0e3c9bc` | S3 exceptional-prime exclusion wrapper for p = 5, 7, 13 |
| `Theorems/Thm_FreyPackage_frey_no_cofixed_eleven.lean` | `759c572124017f1221af929d59274c6e2cb6e8cf` | S3 exceptional-prime exclusion wrapper for p = 11 |

## 117. S5 root proof-support sources and residual-modularity branch (§6.145)

The following five files were fetched from the exact external snapshot and SHA-checked. They are direct proof-critical sources for the S5 residual-prime interface and odd-prime residual-modularity division theorem. Text scans of these five files found no sorry, admit, axiom or unsafe token; this is a static source observation, not a Lean rebuild.

| External source path | Blob SHA | Role |
|---|---|---|
| P2M/Sol/S_FreyPackage_atPNewLowering.lean | ae0e307910574297051ea122ac220136df1964dd | S5 finite-at-p proof body implementing AtPNewLowering via the uniform local construction |
| Theorems/Thm_WeierstrassCurve_isResiduallyModularOfLevel_div_of_isUnramifiedAt_sqf.lean | 45129dc000f19257d721afe7fb9ff2ed783da78c | Residual-modularity level-division wrapper for an unramified prime on a squarefree level |
| P2M/Sol/S_WeierstrassCurve_isResiduallyModularOfLevel_div_of_isUnramifiedAt_sqf.lean | 3b3495afa280c4b2f875855c085d30b3af8ff5ee | Proof body splitting q congruent to 1 and not congruent to 1 modulo p |
| Theorems/Thm_WeierstrassCurve_isResiduallyModularOfLevel_div_of_cast_eq_one_of_isUnramifiedAt_sqf.lean | c97c038dcd8da2b4bc01a1961bd27603712ac637 | q congruent to 1 modulo p residual-modularity division wrapper |
| P2M/Sol/S_WeierstrassCurve_isResiduallyModularOfLevel_div_of_cast_eq_one_of_isUnramifiedAt_sqf.lean | f82fc4beff0448732350590dd89368da8c45e059 | CastEqOneDescent proof body (1126 lines) |

The complete S5 root contract and evidence path is in proof_audit/S5_ROOT_EVIDENCE_MATRIX.md. Deeper CastEqOneDescent, toric/Hecke, Néron and finite-flat branches remain open for content-level comparison.

## 118. S5 q ≡ 1 auxiliary-prime route (§6.146)

The following ten files form the direct proof path used by CastEqOneDescent.roadA: auxiliary-prime selection, level raising at q', the two-new eigenform/lower-level torsion step, support transfer, and final MazurFamilies lowering at q'. All files were fetched at the immutable external source and their blob SHAs match the values below. Text scans found no sorry, admit, axiom or unsafe token; this is static source evidence, not an external Lean replay.

| External source path | Blob SHA | Role |
|---|---|---|
| Theorems/Thm_WeierstrassCurve_exists_prime_isGoodPrimeFor_dvd_apOfModel_dvd_add_one.lean | aacff937a34107629d6e9540fa613778b8ef42f7 | Auxiliary-prime existence wrapper |
| P2M/Sol/S_WeierstrassCurve_exists_prime_isGoodPrimeFor_dvd_apOfModel_dvd_add_one.lean | 9f7757afb750a7fa2d3ca4c8775ef6233387fc9e | Frobenius-density construction of q' |
| Theorems/Thm_WeierstrassCurve_exists_newAt_congruentEigenform_of_levelRaisingCongruence.lean | 2ceb1f198fa31c9fec81aab3f24cbf0d036fc1b5 | Level-raising output at q' |
| P2M/Sol/S_WeierstrassCurve_exists_newAt_congruentEigenform_of_levelRaisingCongruence.lean | df52ad2a5cdc886d56170a03439b26f22415dc5d | Level-raising proof body |
| Theorems/Thm_WeierstrassCurve_exists_hasLowerLevelTorsion_jZero_of_twoNewEigenformCongruence_sqf_five.lean | baa5d2ae88c208f9b7ad51316ae473a1653817f8 | Two-new eigenform to lower-level torsion contract |
| P2M/Sol/S_WeierstrassCurve_exists_hasLowerLevelTorsion_jZero_of_twoNewEigenformCongruence_sqf_five.lean | 00bff475e1f09ca8fa7fd1424b85b89a6ab1fe24 | Cerednik–Drinfeld and toric/Hecke torsion proof body |
| Theorems/Thm_ModularCurve_supportTransfer_jZero.lean | c6a14fddcdf046ad9ae79b169c14c97f7a788312 | Lower-level torsion/support transfer contract |
| P2M/Sol/S_ModularCurve_supportTransfer_jZero.lean | e2a4bebfbf85f0fce9a8d0176121a1d70c254221 | Hecke/Galois support-transfer proof body |
| Theorems/Thm_ModularCurve_isResiduallyModularOfLevel_div_of_mazurFamilies.lean | 96125af4bbf433e8c07178616930ff54c4122473 | Non-1-mod-p auxiliary-prime lowering contract |
| P2M/Sol/S_ModularCurve_isResiduallyModularOfLevel_div_of_mazurFamilies.lean | 706daf1df25423ebb8c1fd7b21fcce1393116b4d | Mazur-principle/toric-dichotomy proof body |

The detailed proof path and q-new/q-old split are recorded in [S5_ROOT_EVIDENCE_MATRIX.md](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md). The exact comparison with Ribet Theorems 1.1, 5.3 and 6.1 remains open.

## 119. Mathlib analytic trust boundary for the S5 Frobenius-density chain

The external FLT source at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2` pins `leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d` in its `lake-manifest.json`. The following Mathlib files were inspected at that exact commit because their declarations form the lower trust boundary of the already-present FLT `summable_degOne_term` and `degOneSum_add_log_isBigO` proof bodies. This is a selective proof-critical source record, not a recursive Mathlib import closure or an independent replay.

| Mathlib source file | Blob SHA | Role |
|---|---|---|
| `Mathlib/NumberTheory/NumberField/DedekindZeta.lean` | `21e3ce4065fab4d988590783bff7c43a0b8cc968` | Dedekind zeta function and Dirichlet class-number formula; its docstring cites Marcus, *Number Fields*, Chapter 7 |
| `Mathlib/NumberTheory/NumberField/Ideal/Asymptotics.lean` | `ae19ab8ba5f47e77df8f2aeaf31d248960f13bc8` | Ideal-count-by-norm asymptotic, summed over ideal classes using Minkowski embeddings and lattice covolumes |
| `Mathlib/NumberTheory/LSeries/SumCoeff.lean` | `7a380fec0c884850fe133966d253cf9f1b89a369` | General Abelian theorem converting linear partial-sum asymptotics and nonnegative coefficients into an L-series residue limit |
| `Mathlib/Algebra/Module/ZLattice/Covolume.lean` | `dcdd7b8ea7fba5b14a100d8c77d7110b1e3cc65e` | Geometry-of-numbers lattice-point counting limit used in the ideal-count asymptotic |

The FLT proof-body hashes for the two degree-one wrappers and the intermediate reduction are recorded in [S5_ROOT_EVIDENCE_MATRIX.md §10.6](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md).
## 120. Frobenius² fixed points and finite-to-toric cardinality chain

All entries below are pinned to FLT revision `6e837e75355538c7f80bab5b956861e86c4eacc2`. They are the root-level proof bodies behind the finite-to-toric scalar used by the abq lower-torsion bridge. This is a source trace, not a complete transitive dependency audit or an independent Lean replay.

| FLT source file | Blob SHA | Role |
|---|---|---|
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_finite_fixedPoints_frobSp_comp_self.lean` | `facde2d179a06e515db218d3e94ae05b686fbdbb` | Néron Frobenius² fixed-point contract |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_finite_fixedPoints_frobSp_comp_self.lean` | `db5a69d50ae485120f528d65b7e66e6389d54e33` | Reduction to modular-function-field Frobenius |
| `P2M/Sol/S_ModularCurve_finite_fixedPoints_frobeniusPushforwardModL_comp_self.lean` | `69230148e0e4c2e80974ba7d21800178d7740779` | Finite-field embedding and Pic0/resultant fixed-point argument |
| `P2M/Sol/S_AlgebraicCurve_Pic0_exists_monic_natCard_fixedPoints_iterate_eq_resultant_of_pushforwardAlong_frobenius.lean` | `99c8ec3c71f64ad1ca8ec60cfe28d11026001b44` | General Pic0 characteristic-polynomial/resultant proof |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_nsmul_mem_toricPts_of_mem_finPts.lean` | `bb71723d560d3a8f6f04cf0b350d8850eec91c51` | Kernel cosets, torus quotient and factorial scalar |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_finite_and_card_le_of_kernel_coset_representatives.lean` | `772b63cbeeb924e743c5ce2aeb3dce95fb2d24cb` | Scheme-kernel and Henselian section count |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_isFinite_schemeKerStr_kerPairLaw_special_and_finrank_le.lean` | `100b7520bb7dbed659ba277bd269b8a4d86afb5e` | Torus open-and-closed immersion and special-fibre rank bound |
| `P2M/Sol/S_AlgebraicGeometry_isFinite_schemeKerStr_and_finrank_le_of_isOpenImmersion_torus.lean` | `c0591c35a94b4555732a8d40f8aff522fec1f820` | General torus/kernel scheme calculation |
| `P2M/Sol/S_AlgebraicGeometry_finite_and_natCard_sections_le_of_finrank_specialFibre_le.lean` | `aa91ea06f94d4c090186bc89b68b6d29b5e6a8a7` | Henselian generic-to-special fibre section bound |

The theorem contracts and the full role-by-role chain are in [S5_ROOT_EVIDENCE_MATRIX.md §10.7](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md).
## 121. S4 weight-one, Hecke–Galois, deformation and patching proof spine

The theorem contracts, solution bodies and three supporting definitions below were fetched at immutable upstream FLT revision `6e837e75355538c7f80bab5b956861e86c4eacc2`. This is selected direct support, not a recursive import closure. The 32 theorem/proof files were text-scanned for `sorry`, `admit`, `axiom` declarations and `unsafe` tokens; none were found. Static inspection only; no external Lean 4.33.1 replay is claimed.

| Theorem contract | Wrapper blob SHA | Solution source | Solution blob SHA | Role |
|---|---|---|---|---|
| `Theorems/Thm_FLT_No2BridgeWiring_weightOneNewformExists_levelAtThree_not_cube_dvd.lean` | `45a4edb2d3c2cf5ae08e153be5de8c0a6256ba92` | `P2M/Sol/S_FLT_No2BridgeWiring_weightOneNewformExists_levelAtThree_not_cube_dvd.lean` | `eba88fdc95d240c88f2a297ec571bb09f2853a35` | χ₋₃ weight-one eigensystem, integral lattice, good-prime trace congruence and conditional inertia package. |
| `Theorems/Thm_FLT_AbstractIntegralStructure_exists_weight_two_eigenform_congruent_of_isLatticeRealized.lean` | `122befe0ba0e03ee32c449616ee798df8f4416d8` | `P2M/Sol/S_FLT_AbstractIntegralStructure_exists_weight_two_eigenform_congruent_of_isLatticeRealized.lean` | `e9a2553778fa0e5972a5ee4e315264ea571951f2` | Converts integral weight-one Hecke lattice into normalized weight-two newform and maximal ideal above 3. |
| `Theorems/Thm_WeierstrassCurve_exists_heckeGaloisRepDatum_of_isResiduallyModularOfLevel_capped.lean` | `7612ad9d43ac304212b63b1e7c3cecaccef862e5` | `P2M/Sol/S_WeierstrassCurve_exists_heckeGaloisRepDatum_of_isResiduallyModularOfLevel_capped.lean` | `be00efb9b05a43c125740c713f29aa4176fe9d60` | Builds bad-prime set, capped level, Hecke character and Hecke–Galois datum; W3Glue builds Frey residual representation and Frobenius characteristic polynomials. |
| `Theorems/Thm_CuspForm_exists_galoisRep_of_point.lean` | `ed0943eaf4c1f491fbd5f7f6e92c89c14c01d076` | `P2M/Sol/S_CuspForm_exists_galoisRep_of_point.lean` | `875c3e5b98af6211ef1b3f89854ae619be60bb60` | Constructs finite DVR coefficient extension and two-dimensional adic Galois representation, unramified outside N and p. |
| `Theorems/Thm_CuspForm_exists_heckeGaloisRepDatum_pi_eq_and_isUnramifiedAt_of_exists_galoisRep_of_point.lean` | `26109fa50b03405cd685fbd35ea1af9d8edff490` | `P2M/Sol/S_CuspForm_exists_heckeGaloisRepDatum_pi_eq_and_isUnramifiedAt_of_exists_galoisRep_of_point.lean` | `d15e2a857db2c5341db766977ee8f396e18402a6` | Promotes adic representation and Hecke map to HeckeGaloisRepDatum, retaining map and unramified-away-from-N property. |
| `Theorems/Thm_CuspForm_HeckeGaloisRepDatum_residual_isEquiv_baseChangeAlong_residualGaloisRepOf.lean` | `026368351a6dbc1aeb0b11841f3070a922846b2c` | `P2M/Sol/S_CuspForm_HeckeGaloisRepDatum_residual_isEquiv_baseChangeAlong_residualGaloisRepOf.lean` | `876297e79256732ca20475e5c887ca80b78feafa` | Identifies Hecke-datum residual representation with Frey p-torsion by absolute irreducibility, Frobenius polynomials and density. |
| `Theorems/Thm_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_ordinaryCondition.lean` | `ce476ec47dcfa8fa4a3312a0eb1d9cd7d0b35ae5` | `P2M/Sol/S_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_ordinaryCondition.lean` | `d6cd383acdb5431be7fab8db109da9041e34b35d` | Derives ordinary p-local condition, cyclotomic determinant and unramifiedness outside S from semistable Frey representation. |
| `Theorems/Thm_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_flatCondition_of_ne_two.lean` | `137a7074444c6ab04c0222779b44538f8b5a8263` | `P2M/Sol/S_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_flatCondition_of_ne_two.lean` | `752feb6225bd2242c85bf9143a19f9bd8448fed6` | Derives finite-flat p-local Hopf condition, cyclotomic determinant and unramifiedness outside S for good p with p|a_p. |
| `Theorems/Thm_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_inertia_moves_torsion_of_eq_three_capped_of_not_cube_dvd.lean` | `05b25a5878aca1582969e675f454312967185918` | `P2M/Sol/S_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_inertia_moves_torsion_of_eq_three_capped_of_not_cube_dvd.lean` | `d44b4a6d3d4dd433d892b3ab0d66f001a0d268f0` | p=3 patching with conditional inertia-fixed-torsion exclusion when 9 divides starting level; outputs Hecke–Galois and Taylor–Wiles patching data. |
| `Theorems/Thm_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_not_sq_dvd_capped_of_not_cube_dvd.lean` | `11d545f6b4a297a23e1849266f9ed46fc6f9f7f4` | `P2M/Sol/S_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_not_sq_dvd_capped_of_not_cube_dvd.lean` | `38e3b293456308ee261125a5cde4c9bd7425fc16` | p∈{3,5}, p²∤M₀ patch path; constructs finite coefficient extension, Hecke datum and patching data. |
| `Theorems/Thm_WeierstrassCurve_nonempty_deformationRingData_ordinaryCondition_of_isSemistableModel.lean` | `deb07e59fec99fd5aa6aacc801108c6d407cc370` | `P2M/Sol/S_WeierstrassCurve_nonempty_deformationRingData_ordinaryCondition_of_isSemistableModel.lean` | `94e4a4329a77696d9c5972522f0c20584c06bbf0` | Constructs universal ordinary deformation-ring datum. |
| `Theorems/Thm_WeierstrassCurve_nonempty_deformationRingData_flatCondition_of_isSemistableModel.lean` | `ce77239eddcc58ce75b69748f39abba74cb6047a` | `P2M/Sol/S_WeierstrassCurve_nonempty_deformationRingData_flatCondition_of_isSemistableModel.lean` | `459626e722c4be652ee8cee69215aeae4f127d93` | Constructs universal finite-flat deformation-ring datum. |
| `Theorems/Thm_GaloisRep_DeformationRingData_exists_surjective_algHom_of_heckeGaloisRepDatum.lean` | `44ff7aadab1dc3590d99455ffe211c8072f0cf7f` | `P2M/Sol/S_GaloisRep_DeformationRingData_exists_surjective_algHom_of_heckeGaloisRepDatum.lean` | `55a1cf73bf3ecc9a4d9fbbdc9e9041a785169ac4` | Universal deformation property and Hecke datum give local deformation-ring-to-Hecke-algebra map. |
| `Theorems/Thm_WeierstrassCurve_isModularModelOfLevel_of_patchingDatum.lean` | `b52039f2b391e688a91dd39d8a23c39ed2378572` | `P2M/Sol/S_WeierstrassCurve_isModularModelOfLevel_of_patchingDatum.lean` | `8ed7bc6c8911cb52bda73cc11496fbc5158c6828` | Patched module proves R→T bijective; Frobenius matching constructs normalized weight-two form. |
| `Theorems/Thm_WeierstrassCurve_isModularModelOfLevel_conductorLevel_of_not_cube_dvd_of_modRepIsIrreducible_of_not_sq_dvd.lean` | `7fc80b9d100d6f66bd0565d2e559a3444630f669` | `P2M/Sol/S_WeierstrassCurve_isModularModelOfLevel_conductorLevel_of_not_cube_dvd_of_modRepIsIrreducible_of_not_sq_dvd.lean` | `4e34038171064df8cbc87a816196d5917ed49b47` | Removes auxiliary level factors under local support and exponent conditions. |
| `Theorems/Thm_WeierstrassCurve_isModularModelOfExactConductorLevel_of_level_conductorLevel.lean` | `95c8cdbbb32c2df23b2f3d80b30ba970021221f9` | `P2M/Sol/S_WeierstrassCurve_isModularModelOfExactConductorLevel_of_level_conductorLevel.lean` | `a629924b126f355f88527560130477734c948005` | Exact squarefree discriminant-support conductor target. |

| Definition source | Blob SHA | Role |
|---|---|---|
| `Definitions/Def_GaloisRep_DeformationRingData.lean` | `96516e01f35e9b2ebff11ec480480054826003c3` | S4 complete local universal deformation ring and mapping property. |
| `Definitions/Def_CuspForm_HeckeGaloisRepDatum.lean` | `4c2fe87db4cf09766c1f480ca1421af15a28a4a3` | S4 Hecke map, residual compatibility, adic Galois representation and Frobenius polynomials. |
| `Definitions/Def_Algebra_PatchingDatum.lean` | `9556a753af871ed626420f3c3ce63a2a8920cb56` | S4 Taylor–Wiles power-series level system and finite module presentations. |

The ordinary/flat local-condition definitions were already pinned in the shared S5 source group; their roles in `data/source-pins.json` now identify their S4 use. See [S4_ROOT_EVIDENCE_MATRIX.md §§6–8](../proof_audit/S4_ROOT_EVIDENCE_MATRIX.md) for the proof-spine and exact literature boundary.
## 122. S3 Mazur/Eisenstein and p=2 direct proof support

The selected wrappers, proof bodies and definitions below were fetched at external FLT revision `6e837e75355538c7f80bab5b956861e86c4eacc2`. These pins cover the direct content-bearing S3 transitions beneath the specialised large-prime and local p=2 arguments. They do not form a transitive import closure; lower Néron/Fppf, characteristic-ℓ fibre-model and p=2 field/NodeChord constructors remain open.

| Theorem contract | Wrapper blob SHA | Solution source | Solution blob SHA | Role |
|---|---|---|---|---|
| `Theorems/Thm_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar_of_fg_of_isTorsion.lean` | `2db2c94a33da372d748d9d447332761553075216` | `P2M/Sol/S_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar_of_fg_of_isTorsion.lean` | `64ad79223d5aacd99cb6eafa4abfea60ad08a399` | Finite invariants from finite generation plus torsion. |
| `Theorems/Thm_ModularCurve_cuspidalClassSurvives_heckeModuleBar_of_inputs.lean` | `9601de53c08ce803933bb3cea57ec742baa8c502` | `P2M/Sol/S_ModularCurve_cuspidalClassSurvives_heckeModuleBar_of_inputs.lean` | `63c3b4a6ba141e13561fb9e71ae33251d4222d19` | Assembles nonzero cuspidal class, Eisenstein annihilation and kernel/torsion disjointness. |
| `Theorems/Thm_ModularCurve_eisensteinIdeal_smul_cuspidalClass_heckeModuleBar.lean` | `34f4e25e2e7b3516bb26b6a54ffce72d407fd1ea` | `P2M/Sol/S_ModularCurve_eisensteinIdeal_smul_cuspidalClass_heckeModuleBar.lean` | `f9298012564dd0c1f2b6b6bd181358e20fa205bc` | Eisenstein ideal annihilates the cuspidal class. |
| `Theorems/Thm_ModularCurve_eisensteinKernelSubmodule_disjoint_eisensteinTorsion_heckeModuleBar.lean` | `322627667c6b5a034178f524aea5e27070babe30` | `P2M/Sol/S_ModularCurve_eisensteinKernelSubmodule_disjoint_eisensteinTorsion_heckeModuleBar.lean` | `86b71e3b426f307d50e7824fc2f18a8dc541e5c9` | Eisenstein-kernel image is disjoint from torsion. |
| `Theorems/Thm_ModularCurve_mazurQuotientSpecialization_heckeModuleBar_of_doorV2.lean` | `8ac0876bdb2f4948c258d4b978f7f3efd65cf5e7` | `P2M/Sol/S_ModularCurve_mazurQuotientSpecialization_heckeModuleBar_of_doorV2.lean` | `20170f2d0de50a6b528b2aa4db3fdef2c3fd2a34` | Builds quotient specialization interface from torsion, Raynaud and cusp-rule data. |
| `Theorems/Thm_ModularCurve_exists_jZeroGoodReductionSpecialization_doorPredicates.lean` | `df7ff12c66cfed943d6a7a354acc3c0a444b5b74` | `P2M/Sol/S_ModularCurve_exists_jZeroGoodReductionSpecialization_doorPredicates.lean` | `27e11aae2b96f7c0ba93e25cdf4fc5be862b7992` | Builds characteristic-ℓ fibre specialization and torsion/Raynaud/cusp-rule fields. |
| `Theorems/Thm_ModularCurve_exists_jKummerRow_admissibleChain_bounded_heckeModuleBar_v5.lean` | `49c5ee36b51a3f220878622b87894f84e0b7d913` | `P2M/Sol/S_ModularCurve_exists_jKummerRow_admissibleChain_bounded_heckeModuleBar_v5.lean` | `c195b82774152561e7b02f9fa77f19db1b8f289b` | Constructs q-primary filtration from Néron–Fppf torsion sheaf and Kummer rows. |
| `Theorems/Thm_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar.lean` | `d1397b4a786ab8b8183f8d7d6e7513b8194d4958` | `P2M/Sol/S_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar.lean` | `0c0b32a71499702136da3547615671d819912198` | Derives rational Eisenstein torsion from per-prime Kummer packages. |
| `Theorems/Thm_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar_of_perPrimeFinite.lean` | `60ead3cc368f484f6620cfcaed5d81f7f8637fb0` | `P2M/Sol/S_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar_of_perPrimeFinite.lean` | `454492f9a51b6481ab98e8d3ce842e6656760fdf` | Combines prime stabilization, H¹ bounds, local torsion and Hecke scalar. |
| `Theorems/Thm_ModularCurve_heckeDivBar_cuspidalDivisor_of_prime.lean` | `28c7449a6c1d483406bab16512d6f979b74b5d69` | `P2M/Sol/S_ModularCurve_heckeDivBar_cuspidalDivisor_of_prime.lean` | `d1780e42d832598b2c70051d9248edd1d34d0c6b` | For ℓ≠p computes Hecke action on cuspidal divisor as 1+ℓ. |
| `Theorems/Thm_ModularCurve_heckeDivBar_cuspidalDivisor_self_of_prime.lean` | `cb3373b4e90b1ecb9319b2b70b5eb6deb1c9043c` | `P2M/Sol/S_ModularCurve_heckeDivBar_cuspidalDivisor_self_of_prime.lean` | `4075f691e7f8cdd246c563bc92c28baf957ddab2` | For ℓ=p computes Hecke action on cuspidal divisor as identity. |
| `Theorems/Thm_ModularCurve_heckePic0Bar_cuspidalClass.lean` | `02f20507603a1d3655173781c09fa0cc605980a6` | `P2M/Sol/S_ModularCurve_heckePic0Bar_cuspidalClass.lean` | `4b2a46fe2f546473f3eb3746e11532f89b3d0f88` | Transfers distinct-prime Hecke divisor identity to Pic⁰. |
| `Theorems/Thm_ModularCurve_heckePic0Bar_cuspidalClass_self.lean` | `399c07644d39ee42d6d64f50026a01421c874705` | `P2M/Sol/S_ModularCurve_heckePic0Bar_cuspidalClass_self.lean` | `11b346e690a434cd078a09f018ce7f94ebbe7dbd` | Transfers p-self Hecke divisor identity to Pic⁰. |
| `Theorems/Thm_WeierstrassCurve_veluQuotient_oddOrderSummingSet_discriminant_prod_veluU_pow.lean` | `d3a11369d406cc8dd079c62cb68ef15f8ebc53e4` | `P2M/Sol/S_WeierstrassCurve_veluQuotient_oddOrderSummingSet_discriminant_prod_veluU_pow.lean` | `0c42a9282f1033d6d64cc213bb1f7c7c52b17d1e` | Exact Vélu discriminant/product identity. |
| `Theorems/Thm_WeierstrassCurve_valuation_prod_veluU_oddOrderSummingSet_of_multiplicative.lean` | `1172edb13853373e316d635746fb06321b1872d4` | `P2M/Sol/S_WeierstrassCurve_valuation_prod_veluU_oddOrderSummingSet_of_multiplicative.lean` | `ab3a0dd4ff56f94ffde05be3e8aa3101d9c6929d` | Determines Vélu U-product valuation by component case. |
| `Theorems/Thm_WeierstrassCurve_valuation_veluQuotient_oddOrderSummingSet_c4_of_multiplicative.lean` | `ea773524e0a277cc460da87cb4b9e59932f86057` | `P2M/Sol/S_WeierstrassCurve_valuation_veluQuotient_oddOrderSummingSet_c4_of_multiplicative.lean` | `3cc425db800fb824f7030fb6592f50b7f6b8dde8` | Vélu quotient c₄ has unit valuation in multiplicative reduction. |
| `Theorems/Thm_WeierstrassCurve_exists_criticalCentre_of_multiplicativeReduction.lean` | `72a10fb796ab0b6100d5d0d7e307722fcc00012d` | `P2M/Sol/S_WeierstrassCurve_exists_criticalCentre_of_multiplicativeReduction.lean` | `e3a454fddddd39651f2791c4a538ec90c9e926d4` | Constructs node/critical centre with valuation and inertia-fixation properties. |
| `Theorems/Thm_WeierstrassCurve_valuation_pow_eq_of_torsion_of_not_inZeroComponentAt.lean` | `2abcea2bade6b27952678df48b5fe02d9b888cab` | `P2M/Sol/S_WeierstrassCurve_valuation_pow_eq_of_torsion_of_not_inZeroComponentAt.lean` | `94e0bb0c302237deddfc439eca64e6321c1f553c` | Relates torsion-point distance from critical centre to discriminant valuation. |
| `Theorems/Thm_WeierstrassCurve_valuation_discriminant_eq_of_criticalCentre.lean` | `4258bbee3a3bf608dc124fb3105a45116f2f78d0` | `P2M/Sol/S_WeierstrassCurve_valuation_discriminant_eq_of_criticalCentre.lean` | `44b470a7f315fed83d13d4896c70308bb1754d63` | Derives discriminant valuation from critical-centre node equation. |
| `Theorems/Thm_WeierstrassCurve_inZeroComponentAt_add_of_level_eq_of_branch_ne.lean` | `9fd9e11ec7f60c7347b5fe9acf78e6f7013e8b18` | `P2M/Sol/S_WeierstrassCurve_inZeroComponentAt_add_of_level_eq_of_branch_ne.lean` | `3d072d79d3734a624a6571e2af048f28b902b5d6` | Local chord/branch addition criterion at critical centre. |

| Definition source | Blob SHA | Role |
|---|---|---|
| `Definitions/Def_ModularCurve_JZeroGoodReductionV2.lean` | `1e38caad7bad75b851724e5f6d8bf91688ed26fa` | Specialization datum: Pic⁰ map, inertia/Frobenius compatibility and torsion behavior. |
| `Definitions/Def_ModularCurve_StepThreeDoorPredicates.lean` | `d334d837c36c1223b055d934fe38c79ee9f2817c` | Predicates for torsion bijectivity, Pic⁰ torsion, Raynaud and cusp rule. |
| `Definitions/Def_MazurAdmissible_GaloisModule.lean` | `f97a1aafbc240bb60d21be894f8e175983ef95ce` | Open Galois action and admissible trivial/cyclotomic filtration with q-sized factors. |
| `Definitions/Def_ModularCurve_JZeroNeronPrimaryTorsionSheaf.lean` | `3b44af7bb798e21de036d4460c89e4a07688d13a` | Néron/Fppf q-primary torsion sheaf, Hopf models, Kummer rows and H⁰/H¹ pins. |
| `Definitions/Def_ModularCurve_FppfKummerInterface.lean` | `56ec2f71e1fd1b44008a5dac5551755e42d46d86` | Kummer row interface linking torsion groups and Fppf cohomology. |

The degree-one `moduliPointExists_jQuotVelu_of_mult_two` pair was already pinned in the S3 source group and is included in [S3_ROOT_EVIDENCE_MATRIX.md §8](../proof_audit/S3_ROOT_EVIDENCE_MATRIX.md) for completeness. The lower Kummer–Néron/Fppf constructors, CharPModel.FibreModel/Raynaud/PlaceSpecialization constructors and local p=2 inertia-field/NodeChord support remain material open obligations.