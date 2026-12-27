# RFT-Fermat-Theorem — continuation handoff

Snapshot: 27 December 2026  
Repository: https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
Default branch: Основной  
Research author: Evgeny Zaprudnov · RFT-SIRM Research  
ORCID: https://orcid.org/0009-0007-8052-390X

## Start each session

1. Inspect the live default branch, HEAD SHA and latest Actions runs.
2. Read README.md, CURRENT_STATUS.md, ROADMAP.md and this handoff.
3. Open the exact pinned external source files before making mathematical claims.
4. Work on one acceptance gate at a time.
5. Inspect the exact diff before any source update.

## Verified foundation

- The exact FLT statement and domain conventions are recorded.
- The complete external Lean formalization is pinned at 6e837e75355538c7f80bab5b956861e86c4eacc2.
- MIT's separate verification record is pinned by URL and date.
- The six-stage proof route and declaration entry-point map are recorded. The regular-prime source used for p = 7, 11, 13 is separately pinned.
- The local Lean target bridge is kernel-checked with Lean 4.37.1 / Mathlib v4.37.1.
- The local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- CI run 52065505171 passed on commit 6a5c252302f43c586bf27d3ae22b3af687befbdc.
- The external full proof build has not been replayed locally.
- Full classical reconstruction is not complete.

## Immediate next task — finish S3, then start S4

1. Continue the full audit of P2M/Sol/S_FreyPackage_frey_no_cofixed_large.lean: inspect the entire 1,451-line proof and every imported theorem wrapper.
2. Open the exact declaration and proof of WeierstrassCurve.mazurStepThree_not_inZeroComponentAt and trace its modular-curve / Néron-model dependencies.
3. Complete the source audit of the stable-submodule fixed/cofixed dichotomy and the p=2 local inertia branch.
4. Inspect the full flt_regular statement and the exact cyclotomic PID dependencies for p=7, 11, 13.
5. Only after S3 is closed, move to S4: exact modularity definition, residual modularity, modularity-lifting hypotheses and the 3–5 switch.
## Important constraints

- Do not claim this repository has proved FLT.
- Do not mark the external formalization as locally built.
- Do not use standard CI runners for the multi-hundred-gigabyte external checker sequence.
- Do not copy external Lean source into this repository.
- Keep mathematical proof, formal verification, local test results and software integration as separate evidence categories.


## S4–S6 source-map entry points

After S3 is complete, use [proof_audit/STAGE_04_06_SOURCE_MAP.md](../proof_audit/STAGE_04_06_SOURCE_MAP.md) to audit:

- S4: semistable modularity, residual modularity, the two restricted modularity-lifting theorems and the 3–5 switch.
- S5: the squarefree conductor-level statement, odd-prime and p-level removal, finite-flat / peu-ramifiée hypotheses, and the trace-congruence meaning of “arises from”.
- S6: exact type and proof of the vanishing theorem for weight-two cusp forms at level two.

The stage map only records the upstream proof-path. Do not mark any of S4–S6 audited until exact declarations, proofs, hypotheses and local dependencies are inspected and file blob hashes are pinned.


## S3 — large-prime dependency audit

Start from [S3_LARGE_PRIME_CALL_INVENTORY.md](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), which was mechanically extracted from the immutable 1,451-line proof file. Treat it only as an index.

1. Classify every qualified identifier as theorem, definition, structure field, projection or local variable.
2. Open the exact theorem declaration and proof file for every immediate external dependency.
3. Trace the specialised Mazur/Eisenstein input into modular-curve, Jacobian, Néron-model and component-group dependencies.
4. Record exact hypotheses, proof source, imported dependencies and blob SHA in the source registry.
5. Keep S3 partial until the complete p ≥ 17 dependency graph has been reviewed.
