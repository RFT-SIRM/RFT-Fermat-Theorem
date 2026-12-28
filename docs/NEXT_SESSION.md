# RFT-Fermat-Theorem — next-session handoff

**Snapshot:** 28 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`  
**Current verified main HEAD:** `ac6de3cc95f7fd3fe0d9a244e05e372a5b1f3ceb`  
**Latest integrity CI:** [run 52338187854 — success on the exact HEAD](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52338187854)
**Latest fully verified checkpoint:** `51cc1883d983a44eb65786515197b4b6d71f8dac`; [run 52336450508 passed on that exact SHA](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52336450508). The next session must still inspect live `main` and its own CI run.
**External source:** `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`  
**External Mathlib:** `db584cd6d46c92f209a44c0f1c829460d327499d`

This is the operational handoff. Historical section notes remain in [CHANGELOG.md](../CHANGELOG.md) and the detailed stage audits. Do not use an old continuation note as the current task list.

## 1. Verify the live state first

At session entry, inspect the actual `main` HEAD and the CI run attached to that exact SHA; the current documented checkpoint is `d9b657bc8cde6c8b9c89deef4fc48a7b89973936`, with run [52334370838](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52334370838) successful on that exact commit.

All three jobs passed: local Lean target/statement bridge and axiom audit, plus Python 3.11 and 3.13 registry/source-pin/documentation/test checks. The original Python regression on `f85e6ad` was fixed by restoring the required claim-record phrase; the test itself was not weakened. The subsequent S5 comparison and claims-ledger restoration commits also passed all three jobs. The workflow does not rebuild the external FLT Lean 4.33.1 project.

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

## 3. Immediate task — bounded S5 lower-support audit

The q ≡ 1 (mod P.p) route uses an auxiliary q' to raise the level, split q-new/q-old, transfer lower-level JZero torsion/support, then remove q' through MazurFamilies. The q'≠p unramified step has a contract-level comparison with Ribet Theorem 6.1. The two-new helper is explicitly not equivalent to Ribet 5.3 as stated.

The residual-characteristic p-step separately constructs a finite-flat Hopf model of E[p] over ℤ_(p), feeds it to the finite-flat/rank-two Hecke-torsion result and removes p. The abq hS1 bridge to `fin_heckeTorsion_detectsLowerLevel` is traced through both degeneracy cases in §10.4 of the matrix.

**Both prime selectors are implemented; do not reopen them as missing branches.**

- The q' selector uses `FrobeniusDensity` with complex conjugation (trace 0, determinant −1) to obtain a good q' outside the excluded finite set with `p | a_q'` and `p | q'+1`.
- The p-step good-prime selector uses residual irreducibility and an open Galois kernel with the same Frobenius-density chain to obtain ℓ outside the level with `p ∤ (a_ℓ−(ℓ+1))`. The Néron data constructor supplies `Φ_eisenstein` for the component-group step.

The remaining bounded S5 work is below those mechanisms: inspect the degree-one Frobenius-density analytic proof and its material imports; audit the relative-Picard/DR/Čech/Igusa/Néron/Raynaud and component-group construction; and check the supersingular-node/toric-rank, Frobenius-square fixed-point, finite kernel-coset and section-cardinality foundations where they support an exact root inference. Preserve the partial-source boundary and the 47-module §6.144 deferred frontier.

The S3/S4 primary-source comparisons and material lower-support gates also remain open. Do not start a recursive import-pin batch.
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
