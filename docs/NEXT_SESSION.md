# RFT-Fermat-Theorem — continuation handoff

Snapshot: 27 December 2026  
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
- The last confirmed green `main` baseline entering the direct Abel–Jacobi dependency pass is commit `a77ec62163227b4eb5b85e3c72c5328561d4db18`; Actions run [52117355692](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52117355692) succeeded on this exact SHA. Check the next HEAD's own run after publication.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.41 cover the selected q-expansion/Hecke, geometric/JZero, complex-place and both Abel–Jacobi directions. Section 6.40 adds ten converse theorem/proof pairs (20 pins); §6.41 adds 12 immediate converse dependency pairs (24 pins). Remaining direct children below §6.41: 13 theorem pairs and two definitions in canonical-divisor/Riemann–Roch, differential, realization-growth, parabolic-dimension and Petersson-multiplier branches. Hecke divisor action, prime-level norm/finiteness, constant-field genus/Riemann–Roch, Frobenius, abq-fibre/degeneracy, Chebotarev/Eisenstein/Ribet and full upstream Lean replay remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. Section 6.41 pins the 12 immediate custom theorem dependencies below the §6.40 Abel–Jacobi converse proof as 12 theorem-wrapper/solution pairs (24 pins). Reading those solution bodies exposes 13 additional unpinned theorem imports and two definitions: AlgebraicCurve.hasCanonicalDivisor_of_isCurveOver; AlgebraicCurve.dCoordGenerates_of_isCurveOver; AlgebraicCurve.essFiniteType_of_transcendental_of_finiteDimensional; AlgebraicCurve.functionFieldRiemannRoch_of_isAlgClosed_of_transcendental; AlgebraicCurve.exists_ordDifferential_eq_neg_one_of_ne; KaehlerDifferential.exists_unique_smul_D_of_transcendental; ModularCurve.ComplexPlaceDictionary.exists_realize_mul_deriv_realize_eq_div_add; ModularCurve.exists_isBigO_slash_realize_mul_deriv_realize_of_forall_ordDifferential_nonneg; ModularCurve.finrank_parabolicHoms_le_two_mul_genusFormula; CuspForm.genusFormula_le_finrank_gamma0_weight_two; ModularCurve.exists_eq_const_of_norm_multiplier_eq_one; ModularCurve.ComplexPlaceDictionary.exists_norm_multiplier_eq_one_and_abelJacobi_add_petersson_mem_periodLattice; ModularCurve.petersson_mem_periodLattice_iff_re_period_int. Supporting definitions: ModularCurve.CanonicalDivisorUniformizer; AutomorphicForm.Gamma0FundamentalSet. Next inspect each exact theorem wrapper and proof body, follow its own custom imports, and add only verified paths. After closing that converse subtree, close the Hecke map-domain divisor relation and prime-level norm/finiteness/separability; then constant-field, Frobenius/decomposition, abq-fibre/degeneracy and Chebotarev/Eisenstein/Ribet comparison. Full upstream Lean replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.
