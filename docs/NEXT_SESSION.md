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

## Immediate next task — R1/S1–S3

1. Inspect Theorems/Thm_fermat_last_theorem.lean and FinalCheck.lean at the pinned external commit.
2. Open the exact source declarations for exponent reduction and the Frey package.
3. Record theorem types, hypotheses and source links in proof_audit/DECLARATION_MAP.md.
4. Inspect residual irreducibility across p ≥ 17, p = 5, 7, 11, 13, and the special local branch.
5. Update the source map only after each declaration has been opened and checked.

## Important constraints

- Do not claim this repository has proved FLT.
- Do not mark the external formalization as locally built.
- Do not use standard CI runners for the multi-hundred-gigabyte external checker sequence.
- Do not copy external Lean source into this repository.
- Keep mathematical proof, formal verification, local test results and software integration as separate evidence categories.
