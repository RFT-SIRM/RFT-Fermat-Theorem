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
- Last verified green baseline before §6.84: `cee2162aafbeaf1a2926ee6143e4a045c16ebf8a`, Actions run [52139479325](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52139479325) succeeded on this exact HEAD. This validates the repository registry/tests and local Lean statement bridge, not the external upstream Lean 4.33.1 replay.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | §§6.22–6.84 cover selected Abel–Jacobi, Hecke, valuation/residue, Tate, Hahn-series, modular-polynomial/Frobenius, component-group/Eisenstein, overlap and local algebraic-geometry layers. §6.84 closes the direct source-import layer for regular-local quotient/regular-sequence ascent, the separability/TensorProduct polynomial chain and the SubalgebraStages limit cone (12 exact pins). Proper-flat finite-presentation, affine-open/compactness, pullback gluing, closed-immersion, flat/proper, faithfully-flat and adic-completion dependencies remain open, as do Hartogs/generic-image, fppf descent, the Chebotarev/Eisenstein/Ribet comparison and full external Lean 4.33.1 replay. |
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


5. Continue the proper-flat subalgebra graph from §6.84: direct-limit finite-presentation, affine pullback, compact-open preimage and pullback gluing, closed-immersion and flat subalgebra reductions, separated/proper pullbacks, flat localization tensor lemmas, integral proper-open factorization, adic-completion Noetherianity and affine/Proj-space support. Recurse through direct imports, then complete Hartogs/generic-image, fppf descent, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean 4.33.1 replay separately.