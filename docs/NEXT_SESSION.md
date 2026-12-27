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
- Last verified green baseline before §6.90 is `79f068d50ec173b929c8ca84baa376c86610769b`; Actions run [52181905220](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52181905220) completed successfully on that exact SHA. Verify the §6.90 run against its exact published HEAD; the repository CI is not the external Lean 4.33.1 replay.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.90 cover Abel–Jacobi/Hecke, local algebra, ideal-power Cech devissage, Chow/Leray and projective Cech finite-generation. §6.90 adds 17 theorem/solution pairs and three definitions (37 pins), closing the §6.89 imports. Its solution files expose nine further theorem wrappers (two ordered-cover augment exactness lemmas and seven projective-Cech graded-module/cohomology lemmas). Broader Hartogs/fppf, Hecke/norm/Frobenius, primary literature comparison and full external Lean replay remain open. |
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

The §6.90 proof bodies reveal these nine theorem-wrapper imports. Their wrapper blob SHAs were checked against the immutable upstream tree; audit the paired solution bodies and their own imports before pinning:

- Theorems/Thm_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_ker_d_zero_eq_range_aug.lean — upstream blob 4f4b855a2a5ec199e875a509a7c23556d2314ef0
- Theorems/Thm_AlgebraicGeometry_Scheme_OrderedAffineCoverOf_aug_injective.lean — upstream blob c3720c74332a3ea5cf401727e80a7e9d4f6d7691
- Theorems/Thm_ProjSpaceCech_GradedModule_d_sq.lean — upstream blob f349de80c434eda0233054c5be731d0faf0cf373
- Theorems/Thm_ProjSpaceCech_GradedModule_Presentation_finite_H_of_ses.lean — upstream blob 07020afc12fc661b6dbff5507020e17496d6ce58
- Theorems/Thm_ProjSpaceCech_GradedModule_Presentation_ker_isFG.lean — upstream blob 1f7a5458dc81219869f3d1eac28ad7d1b90867dc
- Theorems/Thm_ProjSpaceCech_GradedModule_finite_cohomology_pi_FD.lean — upstream blob 4fcbc613b9ccde3a115c81d15eb027b98260cc21
- Theorems/Thm_ProjSpaceCech_GradedModule_nonempty_HEquiv_FD.lean — upstream blob a33d2feaedb05d3d39609db87446d3786155fbc7
- Theorems/Thm_ProjSpaceCech_Twist_finite_cohomology.lean — upstream blob 195e0cafe39f4c9330b43672e030fb7ff6b8f647
- Theorems/Thm_ProjSpaceCech_Twist_d_sq.lean — upstream blob 9aebddf1f8797d45a33869ee6044c8032cce6742
