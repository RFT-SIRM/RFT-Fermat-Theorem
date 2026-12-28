# RFT-Fermat-Theorem — next-session handoff

**Snapshot:** 28 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`  
**Current verified main HEAD:** `d9b657bc8cde6c8b9c89deef4fc48a7b89973936`  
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

## 3. Immediate task — classify the remaining S5 support branches

The q ≡ 1 (mod P.p) route is mapped in [S5_ROOT_EVIDENCE_MATRIX.md](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md): choose q' ≡ -1 (mod P.p), raise the level at q', split the q-new/q-old cases, transfer lower-level JZero torsion/support, then remove q' through MazurFamilies.

The local comparisons now recorded are:

1. **Auxiliary q'-removal:** contract-level correspondence with Ribet Theorem 6.1. The only optional follow-up is the explicit identification of the constructed two-dimensional module V with the paper's `ρ_m`; do not reopen the source branch broadly.
2. **Two-new torsion helper:** its `HasLowerLevelTorsion` conclusion and hypotheses differ from Ribet Theorem 5.3's dimension-two `J₀(N)[m]` conclusion and non-lower-modularity hypothesis. The matrix records this as a non-equivalence boundary. Do not pursue an artificial theorem bridge unless a named root-transition inference requires it.
3. **Residual-characteristic p-step:** `IsPeuRamifieeAt` plus semistability constructs a finite-flat Hopf model of E[p] over ℤ_(p), used in the JZero lower-torsion and Np→N transfer. This is the finite-at-p route, not the q'≠p unramified route. The direct theorem contracts and source blobs are listed in §10.3 of the S5 matrix. The deeper Néron/Raynaud support graph remains partial and should be reopened only for a proof-critical transition.

The abq-fibre branch is no longer an unclassified handoff item. Its two degeneracy cases, zero-case cardinality argument, nonzero abq map, lower-level Hecke-torsion output, and use by `fin_heckeTorsion_detectsLowerLevel` are traced in [S5_ROOT_EVIDENCE_MATRIX.md §10.4](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md). The bounded next S5 task is the Chebotarev/Eisenstein prime-selection branch; reopen deeper DR-model/Néron/Čech/Igusa support only where a named transition requires it. Keep the 47 theorem modules and one definition exposed by §6.144 deferred. The S3/S4 primary-source comparisons and material lower support gates remain open.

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
