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
- Verified green pre-pass main commit: 98f457ec9150212de1df358885c0611efe780b38; Actions run [52094594278](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52094594278) succeeded before this S3 documentation pass. Check the exact new HEAD's own run after each commit.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.28 cover q-expansion/Hecke/PhiGen, sheaf/frame/norm/Cech/K0, supersingular/genus/norm-rank/DVR, dual-number/Ribet-matrix reduced pullback, the two-hop Frobenius norm-pushforward layer, its Poincare ideal-sheaf subtree, and Igusa local smoothness/flatness/integrality. Section 6.28 adds four theorem-wrapper/solution pairs (eight pins). Remaining gates: Igusa generic-fibre chart/model/Galois compatibility and its q-expansion/function-field imports; JZero Hecke/period-lattice and constant-field divisor/place; Laurent/Kähler and Frobenius-separability imports; both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy; adelic/valuation foundations; Chebotarev/Eisenstein/Ribet comparison; full upstream Lean replay. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. Sections 6.22–6.27 record q-expansion/Hecke/PhiGen, sheaf/frame/norm/Cech/K0, supersingular/genus/norm-rank/DVR, dual-number/Ribet-matrix reduced pullback, the direct two-hop norm-to-Frobenius dependency layer and its nested Poincare ideal-sheaf proof subtree. Section 6.28 closes the local Igusa smoothness/flatness/integrality slice (four theorem-wrapper/solution pairs). Next, trace the Igusa generic-fibre curve-model/Galois-compatible isomorphism through essential finite type, jBar/jNBar adjunction, coefficient embeddings, curve-over/transcendental finite-dimensionality, and chart-algebra comparison. Then close JZero Hecke/period-lattice and constant-field divisor/place, Laurent-base-change/Kähler, and Frobenius-separability branches. Finally handle the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case, complete Chebotarev/Eisenstein prime selection, compare exact local hypotheses with Ribet Theorem 6.1 and the Neron-model lemmas, and arrange full upstream Lean replay. Full replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue on the working branch; do not merge or promote to main until the complete acceptance review is finished.
