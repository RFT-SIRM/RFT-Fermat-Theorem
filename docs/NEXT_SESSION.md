# RFT-Fermat-Theorem — next-session handoff

**Snapshot:** 28 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`  
**Last verified checkpoint:** `3601030aea20f5916dcae5e77874959da9baea51`  
**External source:** `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`  
**External Mathlib:** `db584cd6d46c92f209a44c0f1c829460d327499d`

This is the operational handoff. Historical section notes remain in [CHANGELOG.md](../CHANGELOG.md) and the detailed stage audits. Do not use an old continuation note as the current task list.

## 1. Verify the live state first

At session entry, inspect the actual `main` HEAD and the CI run attached to that exact SHA. Do not assume the checkpoint above is still HEAD. The last verified checkpoint was `3601030`; Actions run [52309629363](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52309629363) succeeded on that exact commit.

That run passed:
- local Lean target and statement bridge build plus the local axiom audit;
- Python 3.11 registry, source-pin, documentation and test checks;
- Python 3.13 registry, source-pin, documentation and test checks.

It did not rebuild the external FLT Lean 4.33.1 project.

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

## 3. Immediate task — complete the S5 literature comparison and classify open branches

**The S5 root matrix is now complete at the root-contract/proof-path boundary.** Read [S5_ROOT_EVIDENCE_MATRIX.md](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md) before starting; do not rebuild it or repeat S3/S4.

The next proof-critical comparison is specific:

1. Compare the q ≡ 1 (mod P.p) CastEqOneDescent route with Ribet's Theorems 5.3 and 1.1. The matrix records the exact formal split; the theorem-by-theorem classical match remains open.
2. Compare the residual-prime finite-flat/Néron/Raynaud assumptions in AtPNewLowering with Ribet's Theorem 6.1 (printed p. 469). Preserve the equality of residual characteristic and lowered prime in the Frey application.
3. Classify the remaining S5 branches as central proof-critical or deferred: both-degeneracy-pushforwards-zero abq fibre, reduction-surjectivity, Frobenius/decomposition, Chebotarev/Eisenstein and deeper Néron/Mathlib foundations.
4. Keep the exact logical boundary of the S5/S6 interface: the public S5 theorem advertises a nonzero level-two cusp form, while its actual proof derives a contradiction from the level-one/level-two vanishing results and obtains the existential by false elimination. Do not describe it as a construction.

Do not recursively pin all imports. Only add a source pin when a named step in this comparison requires its exact statement or proof body. The §6.144 47-module frontier remains deferred.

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
- The source registry now contains 3,696 external FLT source pins, 3,408 unique S5 paths and 115 Mathlib file pins in the S5 matrix commit; the last pre-update verified checkpoint contained 3,691 and 3,403 respectively.
- Never claim a new proof of FLT or an external replay that has not been performed.
