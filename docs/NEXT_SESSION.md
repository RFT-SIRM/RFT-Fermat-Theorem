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
- The last confirmed green `main` baseline before Section 6.47 is commit `578e1c11bfea6cb408fb37596d2366f6645bbe96`; Actions run [52126250960](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52126250960) succeeded on this exact SHA. It passed both Python validation/test jobs and the local Lean 4.37.1 statement-bridge job; it did not replay the external Lean 4.33.1 formalization.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Sections 6.22–6.48 cover selected Abel–Jacobi, valuation, residue, divisor-evaluation and differential-order imports. §6.45's 88 direct-import lists and blob SHAs are checked; §6.46 adds six place/transcendence/separability pins; §6.47 adds 22 place-evaluation/divisor-evaluation pins; §6.48 adds the two-file differential-order valuation pair with its direct custom imports already pinned. The rational-function-field degree-one proof's immediate imports are inventoried, but that proof and deeper transitive graphs are not replayed. Tate residue/completion, Hahn-series ramification, modular-polynomial/Vélu/degeneracy, Petersson/q-expansion, Hecke divisor action, prime-level norm/finiteness, constant-field, Frobenius, abq-fibre, Chebotarev/Eisenstein/Ribet and full Lean replay remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. §§6.49–6.52 add the four immediate Tate residue/completion theorem pairs (eight pins) after inspecting their 1,258-, 4,419-, 4,817- and 2,833-line solution bodies; their direct custom imports are pinned. §§6.53–6.56 close the selected Hahn-series ramification divisibility chain with eight pins. §6.57 adds the Hecke divisor-map relation, single-place Hecke divisor formula and alpha/beta place-restriction/ramification pairs (eight pins); their direct custom imports are pinned. §6.60 adds the four direct Frobenius/fibre dependencies of CharLFrobeniusGeomLevel and the characteristic-p q-expansion helper (eight pins), closing that definition's direct imports. The selected prime-level Hecke input assembly graph is now source-pinned through its named alpha/beta, ramification–inertia, norm and separability interfaces. Next audit constant-field divisor/place/genus/Riemann–Roch/valuation, Frobenius/decomposition, and abq-fibre/degeneracy branches; then complete Chebotarev/Eisenstein/Ribet and the full upstream Lean replay. Full upstream Lean replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.
