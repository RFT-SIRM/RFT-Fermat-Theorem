# RFT-Fermat-Theorem — next-session handoff

**Snapshot:** 28 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`  
**Current verified main HEAD:** `b83c00a48416038f89ad91508bba0a36e8a44f7d`  
**Latest integrity CI:** [run 52349150364 — success on the exact HEAD](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52349150364)
**Previous main checkpoint before PR #1 merge:** `ac6de3cc95f7fd3fe0d9a244e05e372a5b1f3ceb`; [run 52338187854 passed on that SHA](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52338187854).
**External source:** `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`  
**External Mathlib:** `db584cd6d46c92f209a44c0f1c829460d327499d`

This is the operational handoff. Historical section notes remain in [CHANGELOG.md](../CHANGELOG.md) and the detailed stage audits. Do not use an old continuation note as the current task list.

## 1. Verify the live state first

At session entry, inspect the actual `main` HEAD and the CI run attached to that exact SHA. At this snapshot, `main` is `b83c00a48416038f89ad91508bba0a36e8a44f7d`, and run [52349150364](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52349150364) passed on that exact commit. The newer PR branch has its own separate CI run; do not treat it as the `main` baseline.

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

## 3. Immediate task — finish the remaining R1-B proof-spine gates

The direct S3 and S4 proof-support crosswalks are recorded and pinned. S3 §8 covers finite Eisenstein invariants, the Kummer–Néron/Fppf torsion mechanism, cuspidal Hecke/Pic⁰ action, characteristic-ℓ specialization, the Vélu/Tate cusp criterion and the p=2 critical-centre/valuation/chord layer. Do not repeat these direct-body audits or recursively pin routine imports.

1. **S3 residual:** finish only lower Néron/Fppf/Kummer sheaf constructors and H⁰/H¹ growth; characteristic-ℓ fibre-model/Raynaud/PlaceSpecialization constructors; and local p=2 inertia-field/NodeChord support. Then finish exact Mazur/Ribenboim/regular-prime hypothesis comparison.
2. **S4 residual:** complete clause-level Wiles 0.2/Taylor–Wiles comparison, preserving distinction between global and quadratic-restriction absolute irreducibility and between formal p-local predicates and Wiles's ramified-prime alternative.
3. **S5/S6:** finish lower LevelModel/DR/relative-Picard/Igusa/place-specialization/toric-monodromy/Raynaud/component-group support and compare exact lower-level residual-torsion output with the level-two vanishing hypothesis.

Keep the 47 theorem-module §6.144 frontier deferred. R2 classical reconstruction and R4 independent external Lean replay remain separate workstreams.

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
