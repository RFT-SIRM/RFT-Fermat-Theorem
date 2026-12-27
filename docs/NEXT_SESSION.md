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
- Last verified green baseline: `53ef8041725e01bad7b20ea85d6199821e8c49c0`, Actions run [52132346639](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52132346639) succeeded on this exact SHA. The §6.75 run on `5c1b146ba2d5d04fdb158be87e405b1303515911` is [52133708982](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52133708982) and was still running at the latest check.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | §§6.22–6.76 cover selected Abel–Jacobi, valuation/residue, Tate, Hahn-series, Hecke/modular-polynomial, Frobenius, constant-field/Pic0, local-chart, path-period and cell-dissection layers. §6.75 closes the paired-cell-family direct import graph (22 pairs/44 pins); §6.76 closes the nine direct theorem imports of `exists_loops_pathIntegral_reciprocity_raw` plus four recursive support pairs (13 pairs/26 pins). These are source-header closures only. The large 2,389-line raw reciprocity proof, exact edge orientation/residue/jump conventions and final period/residue combination need detailed review and upstream replay. Chebotarev/Eisenstein/Ribet, remaining abq/Frobenius gates and full external Lean replay remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. §§6.49–6.74 add the selected Tate, Hahn-series, Hecke, constant-field, Abel–Jacobi, local-chart and cell-dissection dependencies. §6.75 closes the paired-cell-family source-header imports (22 theorem/solution pairs, 44 pins). §6.76 adds thirteen theorem/solution pairs (26 pins) for the nine direct imports of `exists_loops_pathIntegral_reciprocity_raw` and their four recursive residue/star-convex/Kirchhoff/set-integral dependencies. The next step is to audit the exact statements, assumptions and proof bodies for the residue, edge-orientation, jump, cycle and period-decomposition identities, then check their combination in the final reciprocity argument. Full upstream Lean replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.
