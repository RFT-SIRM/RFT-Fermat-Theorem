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
- Last verified green baseline before §6.88 is `7a00d3de4dd4f1926462ecb4d003b30332216bff`; Actions run [52144995641](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52144995641) succeeded on that exact SHA. Verify the §6.88 run against its exact published HEAD; the repository CI is not the external Lean 4.33.1 replay.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.88 cover Abel–Jacobi/Hecke, valuation/residue, Tate/Frobenius, component-group/Eisenstein, overlap, proper-flat, generic-image/Hartogs and Cech support. §6.88 adds the proper Cech-finiteness theorem, four helper theorem/proof pairs and two OModule-presheaf definitions (12 pins). Its root theorem's direct custom imports are accounted for; the four helper proof bodies expose 23 further unpinned project imports listed below. Broader Hartogs/fppf descent, Hecke/norm/Frobenius branches, primary comparison and external Lean replay remain open. |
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

The four §6.88 helper solution headers expose these 23 unpinned custom imports at the fixed upstream commit:

- Definitions/Def_AlgebraicGeometry_OModulePresheafIdealFiltration.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_hasDevissageStep.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_pushforward_of_isIntegral_of_ih.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_forall_cechFinite_idealPowQuot.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isCoherent_idealPowQuot.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_isQuasicoherent_idealPowQuot.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_supportedIn_idealPowQuot.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_mid.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_iff_of_cochain_equiv.lean
- Definitions/Def_AlgebraicGeometry_OModulePresheafLerayDoubleComplex.lean
- Definitions/Def_AlgebraicGeometry_ProjSpaceCover.lean
- Theorems/Thm_AlgebraicGeometry_ChowDatum_nonempty.lean
- Theorems/Thm_AlgebraicGeometry_ChowDatumProj_nonempty_of.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_unit_of_isClosedImmersion_proj.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_HTot_equiv.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_nonempty_E2I_equiv.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_isCoherent_relHPresheaf_chow.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_isQuasicoherent_relHPresheaf_chow.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_supportedIn_relHPresheaf_chow.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_Leray_exists_chowSES.lean
- Theorems/Thm_DoubleComplex_Convergence_finite_E2_q0.lean
- Theorems/Thm_DoubleComplex_boundedSpectralSequence.lean
- Theorems/Thm_AlgebraicGeometry_OModulePresheaf_cechFinite_of_affSES_left.lean

Do not assume the 23 imports are the complete transitive closure; each newly inspected solution may reveal another layer.
