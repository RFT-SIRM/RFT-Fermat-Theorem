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
- Latest verified green main commit: 532c2869662323a025e96f47c04dc6285c263910; Actions run 52087065423 succeeded on Python 3.11, Python 3.13 and the local Lean statement-bridge job.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs, close the imported valuation/critical-centre chain at 2, and cross-check regular-prime/PID and exponent-5 proofs. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Continue below the pinned component-group/Neron glue, finite-part Hopf, FVect/Hopf-order, Tate/Kummer, ExtN/finPts and algebraic abq chains; next close recursive reduction/cardinality/Hecke/Frobenius imports and geometric abq-fibre/degeneracy, then Chebotarev/Eisenstein and Ribet comparison. See the S5 p-step dependency map. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the local inertia/branch-swap proofs; complete the remaining regular-prime/PID and exponent-5 source checks.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. Continue below the pinned abq helper layer: close finite scheme-kernel section counts, period-lattice basis/Hecke stability, good-place/constant-reduction existence, q-expansion and genus/divisor formulae, Hecke degeneracy-divisor identities and Frobenius specialization; then close the geometric torus/abq special-fibre and flat-surjective degeneracy graph before Chebotarev/Eisenstein and Ribet comparison.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue on the working branch; do not merge or promote to main until the complete acceptance review is finished.
