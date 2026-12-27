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
- The last confirmed green `main` baseline entering the Abel–Jacobi converse pass is commit `3ddf90d675ba81e32ef17c7156523dc6527dfc41`; Actions run [52116747622](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52116747622) succeeded on this exact SHA. Check the exact new HEAD's own run after each commit.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.40 cover the selected q-expansion/Hecke, geometric/JZero, complex-place and both Abel–Jacobi directions. Section 6.36 adds nine theorem/proof pairs and two definitions (20 pins); §6.37 adds 13 pairs and one definition (27 pins); §6.38 adds 14 pairs and two definitions (30 pins); §6.39 adds three analytic pairs (six pins); §6.40 adds ten theorem/proof pairs (20 pins) for the converse meromorphic-function/principality construction. Remaining gates: 12 direct custom theorem/definition inputs and descendants under the converse proof; Hecke divisor-action; prime-level Hecke norm/integrality/finiteness; constant-field genus/Riemann–Roch; Frobenius/decomposition; abq-fibre/degeneracy; Chebotarev/Eisenstein/Ribet comparison; full upstream Lean replay. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. Sections 6.22–6.39 record the selected q-expansion/Hecke, geometric/JZero, complex-place and Abel–Jacobi necessity source graph. Section 6.40 pins the converse `isPrincipal_of_abelJacobi_mem_periodLattice` theorem and nine immediate proof dependencies (10 theorem/proof pairs; 20 pins). The proof reconstructs a meromorphic function with prescribed ramification-weighted orders from a degree-zero residue system, removes its multiplier using a cusp-form exponential correction under the period-lattice condition, realizes the invariant function through a modular-form quotient/Laurent-base-change element, and proves off-dictionary orders vanish. Next close the 12 immediate custom imports identified in `data/audit-status.json`: curve-over for Laurent base change; nonzero and zero residue-sum constructions; logarithmic-derivative integration; parabolic-period and real-period rigidity; finite-dimensional parabolic-hom/cusp-form comparison; multiplier norm/Petersson correction; place ramification/inertia bounds; cusp-order characterization; and q-expansion order. Inspect each proof body before adding recursive descendants. Then close the Hecke map-domain divisor relation and prime-level Hecke norm/finiteness/separability. Finish the constant-field genus/Riemann–Roch/valuation branch, Frobenius/decomposition, the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case, Chebotarev/Eisenstein prime selection and Ribet/Neron comparison. Full upstream Lean replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.
