# RFT-Fermat-Theorem — continuation handoff

Snapshot: 28 December 2026  
Repository: https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
Working branch: main  
Pinned external source: anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2

## Start each session

1. Inspect live branch HEAD and latest Actions runs.
2. Read README.md, CURRENT_STATUS.md, ROADMAP.md and this handoff.
3. Open exact pinned external source files before making mathematical claims.
4. Work on one acceptance gate at a time.
5. Inspect the exact diff before each source update.

## Verified foundation

- Exact FLT statement and domain conventions are recorded.
- Complete external Lean formalization and its Mathlib dependency are pinned immutably.
- External independent verification is documented separately; its checker sequence has not been replayed here.
- Local Lean 4.37.1 / Mathlib v4.37.1 checks statement equivalence only.
- Local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- Last verified green baseline before §6.89 is `e8736fec4c62cbd3078b1cee93fedfcbfed03dad`; Actions run [52181363934](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52181363934) completed successfully on that exact SHA. Verify the §6.89 run against its exact published HEAD; the repository CI is not the external Lean 4.33.1 replay.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.89 cover Abel–Jacobi/Hecke, valuation/residue, Tate/Frobenius, component-group/Eisenstein, overlap, proper-flat, generic-image/Hartogs, ideal-power Cech devissage, Chow/Leray and double-complex interfaces. §6.89 adds 20 theorem/solution pairs and three definitions (43 pins), closing the 23 imports from §6.88. Its helper solutions reveal 21 more custom imports; one definition (ProjSpace) is already pinned, while 20 additional project files are next. Broad Hartogs/fppf, Hecke/norm/Frobenius, primary literature comparison and external Lean replay remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. §§6.72–6.77 close selected cell-dissection/paired-cell source imports, and §6.78 records the raw reciprocity sign/hypothesis audit. Next close the remaining S5 Mathlib PID/free-module, dual-basis, determinant, quotient-cardinality and Noetherian dependencies beneath the character-lattice/Gram-map/component-group/Kirchhoff-count chain. Then address the open-overlap/Néron chart gluing, standard-smooth/Henselian lifting, associated-prime/normalization/DVR, Hartogs/sheaf gluing, generic-image/birational DVR, regular-local/Cohen–Macaulay and fppf descent trees. Finish the Chebotarev/Eisenstein/Ribet comparison, Frobenius/abq obligations and full upstream Lean 4.33.1 replay separately.
5. Recursively pin the remaining §6.83 imports: regular-local quotient and regular-sequence ascent; finite-type/algebraic-independence/hypersurface-model helpers for the monic irreducible polynomial theorem; greatest-open and diagonal-difference gluing; proper-flat subalgebra stages, faithfully-flat pullbacks and Noetherian-local criteria. Then complete Hartogs/generic-image and fppf descent, followed by independent Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.


5. Section 6.88 adds the proper Cech-finiteness theorem/proof pair, four helper theorem/proof pairs, and two OModule-presheaf definitions (12 pins). The proper theorem requires a Noetherian base, a proper morphism, and a coherent/quasicoherent O-module presheaf. Its proof uses Noetherian induction on closed supports, reduces to integral closed subschemes, applies closed-immersion pushforward/preimage transport, and proves the integral unit-presheaf case using projective-space Cech/Leray machinery. The four helper solution headers expose 23 further custom imports; the next pass must fetch exact source files, record exact upstream blob SHAs, inspect their theorem contracts and recurse through their solutions. Keep S5 PARTIALLY_SOURCE_AUDITED and full external Lean 4.33.1 replay separate.

## Immediate next S5 imports

The §6.89 solution/definition import headers expose these 21 custom dependencies. The ProjSpace definition is already pinned; the other 20 source files remain open:

- Definitions/Def_AlgebraicGeometry_DoubleComplex.lean — not pinned; upstream blob 4c4ddbdc52687c1d986c4f50cf24b3ae070fa7fc
- Definitions/Def_AlgebraicGeometry_OModulePresheafLerayBicomplex.lean — not pinned; upstream blob b2d553630d66e94666ece5ec8e0e64086bea3f78
- Definitions/Def_AlgebraicGeometry_OrderedAffineCoverOf.lean — not pinned; upstream blob 3b49083cff710cabc65c2daf4af2af1ac8876100
- Definitions/Def_AlgebraicGeometry_ProjSpace.lean — already pinned; upstream blob 61587d9d7e498e5ca026f0531ca368b4d3c5cc6b
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_AffSES_exists_connectingHom.lean — not pinned; upstream blob f077f7371b1e3b86b0b124fbeac3592e35014bb7
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_dV_comp_biAug.lean — not pinned; upstream blob 243b9d32732b3f1b8ef7fc8b795c9607a6c6d4b6
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_exists_hom_relHPresheaf_zero.lean — not pinned; upstream blob 7d626b0575c3d8ee60c8891d850bd5e13631c7ee
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_relHPresheaf_obj_equiv_of_isAffineOpen.lean — not pinned; upstream blob 863a70142b104b1b6b5d6d489bf9dfc386ec8084
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_rows_exact.lean — not pinned; upstream blob 7641123c7b3eb7ddcf70bad40af269b6e56c7f45
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_right.lean — not pinned; upstream blob 37442d32c181c9cabcf21a72ca17fcc637298ca1
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_d_comp_d.lean — not pinned; upstream blob 6a0ee6b9ff965d4b9548982d25df07288eec93d3
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_exists_basicOpen_sections_free_of_isIntegral.lean — not pinned; upstream blob 26a65e67be6b9de45001194d392e5c60deca1391
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_exists_idealPowSub_eq_bot.lean — not pinned; upstream blob c8602d2523d9d58d07088fed113a0aa4dcb5f83a
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isCoherent_coker.lean — not pinned; upstream blob d79b80b9140e1caf94f03877076b7a2b1f955485
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isQuasicoherent_coker.lean — not pinned; upstream blob daec37617255a774f80da2861fd78b84fad286c5
- Theorems/Thm_AlgebraicGeometry_ProjSpace_isPullback_map.lean — not pinned; upstream blob 07dfca36c6435dc0c7d61f88e01687b41d07ff3e
- Theorems/Thm_AlgebraicGeometry_ProjSpace_map_preimage_basicOpen_X.lean — not pinned; upstream blob 6f51109019a60e3cd630418dedc3ad6069280c89
- Theorems/Thm_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_ker_d_succ_le_range_d_of_isAffineOpen.lean — not pinned; upstream blob cbabfbdb0d481438312014a3ede5d397888c7f0d
- Theorems/Thm_AlgebraicGeometry_Scheme_isIntegral_subscheme_vanishingIdeal.lean — not pinned; upstream blob de242fa47e2db15511cf914d34e51f2864636d87
- Theorems/Thm_Module_Finite_of_ker_le_range_of_isNoetherianRing.lean — not pinned; upstream blob 8e30526d63ea6f4f5c97e6a744b07ceef89fa8f4
- Theorems/Thm_ProjSpaceCech_GradedModule_finite_cohomology_of_isFG.lean — not pinned; upstream blob a388e8b5a0de0f8a50711020a74f5575bb1a26c4

These are direct imports only, not yet a complete transitive closure. Inspect each theorem contract and its paired solution before extending the registry.
