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
- Last verified green baseline before §6.77: `5c1b146ba2d5d04fdb158be87e405b1303515911`, Actions run [52133708982](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52133708982) succeeded on that exact HEAD. The immediately preceding §6.76 HEAD `eea1dc56e5afb6bb181b755acb94dcea9284ad4a` had run [52134112995](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52134112995) still in progress at the latest check; neither run replays the external upstream Lean 4.33.1 project.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | §§6.22–6.77 cover selected Abel–Jacobi, valuation/residue, Tate, Hahn-series, Hecke/modular-polynomial, Frobenius, constant-field/Pic0, local-chart, path-period and cell-dissection layers. §6.75 closes the paired-cell-family import headers except for the subsequently identified exact `hasPrincipalDivisors_of_transcendental` module; §6.77 adds that wrapper/solution pair and closes the remaining direct custom import in the finite ramification-sum helper. §6.76 pins the raw reciprocity boundary/jump/residue/cycle support, but the 2,389-line raw reciprocity proof still needs detailed statement/assumption/sign review and upstream Lean replay. The later arithmetic comparison and remaining Frobenius/abq gates remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. §§6.72–6.75 close selected cell-dissection and paired-cell-family import layers; §6.76 pins the raw reciprocity theorem's residue, edge-orientation, jump, cycle, period-decomposition and star-convex helper pairs. §6.77 adds the exact principal-divisor pair imported by the finite ramification-sum proof. Next audit theorem statements, hypotheses, orientation/sign conventions and proof bodies for these raw reciprocity identities, then check how the period-lattice and residue terms combine in the final theorem. Full upstream Lean 4.33.1 replay and classical comparison remain separate acceptance gates.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.
