# RFT-Fermat-Theorem — next-session handoff

**Snapshot:** 28 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`  
**Current verified main HEAD:** `ac6de3cc95f7fd3fe0d9a244e05e372a5b1f3ceb`  
**Latest integrity CI:** [run 52338187854 — success on the exact HEAD](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52338187854)
**Previous green checkpoint (superseded by current `main`):** `51cc1883d983a44eb65786515197b4b6d71f8dac`; [run 52336450508 passed on that SHA](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52336450508).
**External source:** `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`  
**External Mathlib:** `db584cd6d46c92f209a44c0f1c829460d327499d`

This is the operational handoff. Historical section notes remain in [CHANGELOG.md](../CHANGELOG.md) and the detailed stage audits. Do not use an old continuation note as the current task list.

## 1. Verify the live state first

At session entry, inspect the actual `main` HEAD and the CI run attached to that exact SHA. At this snapshot, `main` is `ac6de3cc95f7fd3fe0d9a244e05e372a5b1f3ceb`, and run [52338187854](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52338187854) passed on that exact commit. The newer PR branch has its own separate CI run; do not treat it as the `main` baseline.

All three main-branch jobs passed: local Lean target/statement bridge and axiom audit, plus Python 3.11 and 3.13 registry/source-pin/documentation/test checks. The PR red run was traced to one stale `data/claims.json` wording assertion; the test was not weakened, and the exact required phrase was restored. The PR-head run [52340662154](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52340662154) then passed all three jobs. Neither workflow replays the external FLT Lean 4.33.1 development.

## 2. Read the current source of truth

Read, in this order:

1. [CURRENT_STATUS.md](../CURRENT_STATUS.md)
2. [ROADMAP.md](../ROADMAP.md)
3. [FINISH_CRITERIA.md](FINISH_CRITERIA.md)
4. [data/audit-status.json](../data/audit-status.json)
5. [STAGE_01_03_AUDIT.md](../proof_audit/STAGE_01_03_AUDIT.md)
6. [STAGE_04_06_AUDIT.md](../proof_audit/STAGE_04_06_AUDIT.md)
7. [OPEN_PROBLEMS.md](../OPEN_PROBLEMS.md)

Use exact pinned upstream source files to verify declaration types and proof bodies before making mathematical claims.

## 3. Immediate task — bounded S5 geometric lower-support audit

The q ≡ 1 route, q' removal, finite-flat characteristic-p p-step, abq-to-lower-torsion bridge and both FrobeniusDensity prime selectors are already mapped. The q'≠p removal has a contract-level Ribet 6.1 comparison; the two-new helper is not equivalent to Ribet 5.3 as stated.

The degree-one analytic chain is also source-traced. `summable_degOne_term` and `degOneSum_add_log_isBigO` have proof bodies in the external FLT source. Their lower dependency is the exact pinned Mathlib trust boundary: Dirichlet class-number formula, geometry-of-numbers ideal-count asymptotic, and the generic L-series Abelian theorem. See [S5_ROOT_EVIDENCE_MATRIX.md §10.6](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md) and [PINNED_SOURCES.md §119](../references/PINNED_SOURCES.md). Do not reopen these FLT wrappers as missing.

The remaining S5 source work is geometric: relative-Picard/DR/Čech/Igusa/Néron/Raynaud and component-group construction; supersingular-node/toric-rank counts; Frobenius-square fixed-point finiteness; and finite kernel-coset/section-cardinality estimates. Only inspect a lower declaration where the root proof uses a material output or where the exact classical hypothesis needs comparison.

The S3/S4 primary-source comparisons and their material lower-support gates remain open. Keep all stage statuses unchanged and the 47 theorem-module §6.144 frontier deferred; do not launch recursive import-pin batches.
## 4. Dependency rule

Only open a deeper dependency when it is necessary to justify a named inference or to resolve a real mismatch in a root theorem's hypotheses or output. Routine algebraic, sheaf, scheme and Mathlib infrastructure may remain at the pinned external trust boundary when its exact result is not itself a mathematical hinge in the FLT argument.

For every deferred dependency, record:
- the theorem or assumption it supports;
- why it is or is not proof-critical for the central transition;
- whether its source is already pinned;
- what evidence would justify reopening it.

Do not create another large source-pin batch merely to reduce an import count.

## 5. Literature comparison

Compare the restricted S3/S4/S5 statements with the relevant primary sources already listed in [references/PRIMARY_SOURCES.md](../references/PRIMARY_SOURCES.md). Record theorem/page, formal hypotheses, classical hypotheses, conclusion and any difference. Do not describe a specialised formal result as a general theorem.

## 6. Closeout conditions

The next deliverable is the bounded source-audit snapshot defined in [FINISH_CRITERIA.md](FINISH_CRITERIA.md). It is complete only when:
- the root-transition matrix covers S3/S4/S5 and the S5/S6 interface;
- material hypotheses have a primary-source comparison or an explicit unresolved label;
- the §6.144 frontier is classified, not blindly processed;
- stage statuses and claim boundaries remain truthful;
- documentation and machine-readable registers agree;
- the exact final commit has a successful integrity workflow.

At that point, close the bounded snapshot. Keep deeper transitive closure, full classical reconstruction and external Lean replay as separate open workstreams. Do not label them complete.

## 7. Fixed evidence boundaries

- The classical FLT theorem is established in the mathematical literature.
- The external Lean formalization is pinned but has not been rebuilt or replayed by this repository.
- The local Lean package checks the statement bridge only; its axiom report is `[propext]`.
- `SOURCE_AUDITED` means static source inspection, not a local kernel build.
- S3, S4 and S5 remain `PARTIALLY_SOURCE_AUDITED`; S1, S2 and S6 remain `SOURCE_AUDITED`.
- The source registry now contains 3,706 external FLT source pins, 3,418 unique S5 paths and 115 Mathlib file pins in the S5 matrix/auxiliary-prime commit; the last fully green baseline before the ten-pin q ≡ 1 route update contained 3,696 and 3,408 respectively.
- Never claim a new proof of FLT or an external replay that has not been performed.
