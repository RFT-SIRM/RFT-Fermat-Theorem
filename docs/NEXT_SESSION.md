# RFT-Fermat-Theorem — continuation handoff

Snapshot: 27 December 2026  
Repository: https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
Default branch at creation: Основной  
Research author: Evgeny Zaprudnov · RFT-SIRM Research  
ORCID: https://orcid.org/0009-0007-8052-390X

## Start each session

1. Inspect the live default branch, HEAD SHA and latest Actions runs.
2. Read README.md, CURRENT_STATUS.md, ROADMAP.md and this handoff.
3. Open the exact pinned external source files before making mathematical claims.
4. Work on one acceptance gate at a time.
5. Inspect the exact diff before any source update.

## Current state

- The repository was empty before the research foundation was created.
- The exact FLT statement and domain conventions are recorded.
- The complete external Lean formalization is pinned at 6e837e75355538c7f80bab5b956861e86c4eacc2.
- MIT's separate verification record is pinned by URL and date.
- The six-stage proof route is mapped from the upstream proof-path document.
- The local Lean project is intended to contain only a statement formulation bridge.
- Full external replay has not been run locally.
- Full classical reconstruction is not complete.

## Immediate next task

Complete R1/S1–S3:
1. Inspect Theorems/Thm_fermat_last_theorem.lean, FinalCheck.lean and the exact source modules for exponent reduction and the Frey package.
2. Record declaration-level source links and exact hypotheses in a theorem dependency table.
3. Inspect the irreducibility proof across the ranges p ≥ 17, p = 5, 7, 11, 13, and its special local branch.
4. Update the proof map only after each declaration has been opened.

## Important constraints

- Do not claim this repository has proved FLT.
- Do not mark the external formalization as locally built.
- Do not use standard CI runners for the multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep mathematical proof, formal verification, local test results and software integration as separate evidence categories.
