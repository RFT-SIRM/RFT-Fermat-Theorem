# RFT-Fermat-Theorem — next-session handoff

**Snapshot:** 28 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`  
**Last verified main baseline before the bounded snapshot commit:** `e16bcb142822e61b1b783c4b013aded583c3ffb6`  
**Baseline integrity CI:** [run 52359014132 — success on the exact baseline SHA](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52359014132)
**Snapshot report:** [BOUNDED_SOURCE_AUDIT_SNAPSHOT.md](../proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md)  
The commit containing the snapshot must be validated by its own exact-SHA Project integrity run.
**External source:** `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`  
**External Mathlib:** `db584cd6d46c92f209a44c0f1c829460d327499d`

This is the operational handoff. Historical section notes remain in [CHANGELOG.md](../CHANGELOG.md) and the detailed stage audits. Do not use an old continuation note as the current task list.

## 1. Verify the live state first

At session entry, inspect the live `main` HEAD and the Project integrity run attached to that exact SHA. The last verified baseline before the snapshot was `e16bcb142822e61b1b783c4b013aded583c3ffb6`; run [52359014132](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52359014132) passed all three jobs on that commit. Do not reuse that baseline result as evidence for a later commit.

The workflow checks the local Lean statement bridge and runs Python 3.11/3.13 registry, source-pin, documentation and test checks. It does not replay the external FLT Lean 4.33.1 development.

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

## 3. Bounded snapshot recorded; residual stage work remains separate

The finite R1-B evidence report is consolidated in [BOUNDED_SOURCE_AUDIT_SNAPSHOT.md](../proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md). It records the S3 five-input Mazur/Eisenstein interface, the direct S4 proof-body crosswalk and unresolved Wiles/Taylor–Wiles clauses, the S5 conductor descent and Ribet comparison boundary, the exact contradiction-producing S5/S6 interface, and the §6.144 disposition.

Do not repeat the direct S3/S4 crosswalks or reopen the bounded report by default. The remaining stage-level work is explicit: S3 lower Néron/Fppf/Kummer, fibre-model/Raynaud/PlaceSpecialization and p=2 inertia-field/NodeChord support plus classical comparison; S4 clause-level Wiles/Taylor–Wiles comparison; S5 lower DR/relative-Picard/Čech/Igusa/Néron/Raynaud/component-group and supersingular-node/toric-rank support plus material Ribet comparison. Keep S3/S4/S5 partial and the 47-module §6.144 frontier deferred. R2 classical reconstruction and R4 independent external Lean replay remain separate workstreams.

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

The bounded snapshot is now recorded in [BOUNDED_SOURCE_AUDIT_SNAPSHOT.md](../proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md), using the stopping rules in [FINISH_CRITERIA.md](FINISH_CRITERIA.md). Its evidence scope is complete only as a bounded report; the commit containing it must pass the Project integrity workflow on its exact SHA. The report explicitly labels unresolved literature clauses, lower proof-critical support and the §6.144 deferred frontier.

After that exact-SHA CI gate passes, do not reopen R1-B by default. Keep deeper transitive closure, full classical reconstruction and external Lean replay as separate open workstreams. Do not label them complete.

## 7. Fixed evidence boundaries

- The classical FLT theorem is established in the mathematical literature.
- The external Lean formalization is pinned but has not been rebuilt or replayed by this repository.
- The local Lean package checks the statement bridge only; its axiom report is `[propext]`.
- `SOURCE_AUDITED` means static source inspection, not a local kernel build.
- S3, S4 and S5 remain `PARTIALLY_SOURCE_AUDITED`; S1, S2 and S6 remain `SOURCE_AUDITED`.
- The source registry contains 3,786 external FLT source pins, 3,418 unique S5 source paths and 115 Mathlib file pins. These are provenance counts only.
- Never claim a new proof of FLT or an external replay that has not been performed.
