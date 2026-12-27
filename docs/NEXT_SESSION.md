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
- The last confirmed green main baseline entering the JZero period-map/Hecke foundation pass is commit `08a27ecbf1e9863a286841c3d8aa37dac34dc38d`; Actions run [52110910871](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52110910871) succeeded. Check the exact new HEAD's own run after each commit.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.34 cover q-expansion/Hecke/PhiGen, sheaf/frame/norm/Cech/K0, supersingular/genus/norm-rank/DVR, dual-number/Ribet-matrix, Frobenius norm-pushforward, Poincare ideal-sheaf, Igusa geometry, generic-fibre curve-over/essential finite type, and the JZero period-map/Hecke-stable lattice finite-dimensionality foundation. Section 6.34 adds nine theorem-wrapper/solution pairs and two definitions (20 pins). Remaining gates: parent Hecke-equivariant Pic0/complex-period-lattice proof complex-place dictionary and Abel–Jacobi dependencies; prime-level Hecke integrality/finiteness and norm/separability; constant-field divisor/place genus/Riemann–Roch; Frobenius separability/decomposition; abq-fibre/degeneracy; Chebotarev/Eisenstein/Ribet comparison; full upstream Lean replay. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. Sections 6.22–6.33 record the selected q-expansion, sheaf/frame/norm/Cech/K0, supersingular/genus/norm-rank/DVR, dual-number/Ribet-matrix, Frobenius norm-pushforward, Poincare ideal-sheaf, Igusa, and generic-fibre curve-over/essential-finite-type proof slices. Section 6.34 closes the JZero period-map foundation: equivariant primitives, fullness of the additive period-map range, Hecke stability of the period lattice, and finite-dimensionality of cusp forms through arithmetic modular forms and q-expansion vanishing (nine theorem/proof pairs plus two definitions). Next, trace the Hecke-equivariant Pic0/complex-period-lattice proof through the complex-place dictionary and Abel–Jacobi/principal-divisor equivalence; separately close the prime-level Hecke integrality/finiteness and norm/separability inputs. Then work the constant-field divisor/place, genus/Riemann–Roch and valuation support; proceed to Frobenius/decomposition, the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case, Chebotarev/Eisenstein prime selection, and the Ribet/Neron hypothesis comparison. Full upstream Lean replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue on the working branch; do not merge or promote to main until the complete acceptance review is finished.
