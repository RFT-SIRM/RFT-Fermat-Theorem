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
- The last confirmed green `main` baseline entering Section 6.43 is commit `e55a496019cb786f1c24433e7252b81eb8d92e4b`; Actions run [52120865232](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52120865232) succeeded on this exact SHA. Check the Section 6.43 HEAD's run after publication.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected source slices 6.22–6.43 cover q-expansion/Hecke, geometric/JZero, complex-place and both Abel–Jacobi directions. Section 6.40 adds ten converse pairs (20 pins); §6.41 adds 12 direct converse pairs (24 pins); §6.42 adds 13 pairs and two definitions (28 pins); §6.43 adds 17 pairs and six definitions (40 pins). Remaining recursive layer: 14 theorem imports and seven definitions across algebraic-curve Frobenius/separability, regular differentials, cusp-space/q-expansion, Petersson boundary and coefficient-cocycle support. Hecke divisor action, prime-level norm/finiteness, constant-field, Frobenius/degeneracy, Chebotarev/Eisenstein/Ribet and full Lean replay remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. Section 6.43 adds 17 theorem/proof pairs and six definitions (40 pins) under the Abel–Jacobi converse: separating-transcendence and rational-function curve-over criteria; Riemann–Roch specialization; Gamma0 elliptic fixed-point and cusp-space counts; q-expansion realization and differential injectivity; genus and strict-period identities; Petersson multiplier and edge-integral formulas; canonical-divisor/Riemann–Roch/cusp-space/Hecke-differential definitions; and Gamma0 fundamental-domain volume/Siegel-set cover. The next recursive imports are 14 theorem modules and seven definitions, enumerated in data/audit-status.json. Inspect those exact wrapper/proof bodies and supporting definitions next, retaining HyperbolicMeasure as a child of FundamentalDomainVolume. Then continue the Hecke map-domain divisor relation, prime-level norm/finiteness/separability, constant-field and Frobenius branches, abq-fibre/degeneracy and Chebotarev/Eisenstein/Ribet comparison. Full upstream Lean replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.
