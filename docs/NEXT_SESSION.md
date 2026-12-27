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
- The last confirmed green `main` baseline entering Section 6.44 is commit `1e97291209001c0d76a09b778001c931bba955ea`; Actions run [52121511147](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52121511147) succeeded on this exact SHA. Check Section 6.44's exact HEAD after publication.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected source slices 6.22–6.44 cover both Abel–Jacobi directions and selected dependencies. Sections 6.40–6.44 add converse and recursive support layers (20, 24, 28, 40 and 61 pins). The next recursive import frontier is 26 theorem modules and nine definitions in residue/Riemann–Roch, cusp normal forms, j-bar valuations, differential integrality, q-expansion bounds, rational-place descent and Petersson correction. Hecke divisor action, prime-level norm/finiteness, constant-field, Frobenius, abq-fibre/degeneracy, Chebotarev/Eisenstein/Ribet and full Lean replay remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. Section 6.44 adds 26 theorem-wrapper/solution pairs and nine supporting definitions (61 pins) below the Abel–Jacobi converse branch. The theorem pairs cover residue-theorem/Riemann–Roch, cusp-space normal forms, j-bar local orders, differential valuation and integrality, Dedekind-psi valuation sums, regular-differential criteria, q-expansion analytic-order bounds and Gamma0 realization, rational-place descent, and Petersson multiplier correction. The nine definitions provide local residue, differential structures, q-expansion differential, place completion, the v2 local-residue instance, Weil/Kähler support, exact fundamental-domain volume, Gamma0 Hecke homomorphism and curve correspondence. All 61 paths match the fixed upstream tree and all theorem wrappers have unique solution files. Next inspect these proof bodies/definitions recursively; the resulting exact frontier is 26 theorem modules and nine definitions, stored in data/audit-status.json. Then continue Hecke divisor action, prime-level norm/finiteness/separability, constant-field, Frobenius, abq-fibre/degeneracy and Chebotarev/Eisenstein/Ribet. Full upstream Lean replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.
