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
- Last verified green baseline: `2350543248b6ef85dfa918e0e03843b3fde60add`, Actions run [52134678575](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52134678575) succeeded on this exact SHA. This is repository integrity/test and local statement-bridge validation, not external Lean 4.33.1 replay.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | §§6.22–6.77 cover selected Abel–Jacobi, valuation/residue, Tate, Hahn-series, Hecke/modular-polynomial, Frobenius, constant-field/Pic0, local-chart, path-period and cell-dissection layers. §6.78 records a source-level content/sign audit of raw reciprocity: local residue sign, true/false edge orientation, jump identity, flow minus sign, skew-matrix sign reversal, Riemann pairing, and determinant-unit argument are consistent in the inspected source. The raw theorem's explicit `hF`, compact/connected manifold and function-field assumptions remain application obligations. The raw solution plus thirteen §6.76 helper solutions have no textual `sorry`/`admit`/local `axiom`/`unsafe` hits. No external Lean replay or independent proof verification has been performed. Mathlib PID/free-module, overlap, smooth/Henselian, associated-prime, Hartogs, generic-image, regular-local and fppf descent, Chebotarev/Eisenstein/Ribet, Frobenius/abq and full replay remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. §§6.72–6.77 close selected cell-dissection/paired-cell source imports, and §6.78 records the raw reciprocity sign/hypothesis audit. Next close the remaining S5 Mathlib PID/free-module, dual-basis, determinant, quotient-cardinality and Noetherian dependencies beneath the character-lattice/Gram-map/component-group/Kirchhoff-count chain. Then address the open-overlap/Néron chart gluing, standard-smooth/Henselian lifting, associated-prime/normalization/DVR, Hartogs/sheaf gluing, generic-image/birational DVR, regular-local/Cohen–Macaulay and fppf descent trees. Finish the Chebotarev/Eisenstein/Ribet comparison, Frobenius/abq obligations and full upstream Lean 4.33.1 replay separately.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.

