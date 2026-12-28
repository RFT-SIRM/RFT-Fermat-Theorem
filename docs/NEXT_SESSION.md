# RFT-Fermat-Theorem — next-session handoff

**Snapshot:** 28 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`  
**Last verified checkpoint:** `3e827102394be182ac287b12b853e10868bfba7f`  
**External source:** `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`  
**External Mathlib:** `db584cd6d46c92f209a44c0f1c829460d327499d`

This is the operational handoff. Historical section notes remain in [CHANGELOG.md](../CHANGELOG.md) and the detailed stage audits. Do not use an old continuation note as the current task list.

## 1. Verify the live state first

At session entry, inspect the actual `main` HEAD and the CI run attached to that exact SHA. Do not assume the checkpoint above is still HEAD. The last verified checkpoint was `3e827102`; Actions run [52306423755](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52306423755) succeeded on that exact commit.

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

## 3. Immediate task — build the S4 root evidence matrix

**Do not start §6.145 by pinning the 47 unresolved imports from §6.144.** That list is a deferred dependency frontier, not the next mandatory batch.

The S3 root-contract matrix is complete at [S3_ROOT_EVIDENCE_MATRIX.md](../proof_audit/S3_ROOT_EVIDENCE_MATRIX.md). Do not repeat it. Build the S4 row next, then S5 and the S5/S6 interface. Recover exact wrappers and solution paths from the existing S4–S6 source audit and pinned registry; fetch and compare the complete source before editing. The S4 entry points already identified in the source audit are:

- **S3:** already recorded in [S3_ROOT_EVIDENCE_MATRIX.md](../proof_audit/S3_ROOT_EVIDENCE_MATRIX.md). Keep its lower-dependency and literature obligations open.
- **S4:** `WeierstrassCurve.modularity_of_semistableModel`, the restricted p = 3 and p ∈ {3,5} modularity-lifting theorems, and the public 3–5 switch output. Preserve the exact distinction between the `ThreeFiveSwitchCurve` predicate and the public auxiliary-curve theorem.
- **S5:** `FreyPackage.level_lowering_to_two`, `FreyPackage.level_lowering_odd_prime_of_conductorLevel`, `FreyPackage.level_lowering_at_p_of_conductorLevel`, and the exact `AtPNewLowering`/newform bad-prime interface consumed by the p-step.
- **S6:** `ModularForm.S2_Gamma0_2_eq_zero` and the exact weight-two cusp-form output produced by S5.

For S4, record the full statement and hypotheses, exact output used by the next stage, proof body, proof-critical imported results, primary-literature comparison and any unresolved difference. Preserve the distinction between restricted formal statements and general textbook theorems.

Do not invent paths or theorem names. Recover exact wrapper and solution paths from the declaration map, source audit and pinned registry, then fetch those exact upstream files.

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
- The source registry contains 3,691 external FLT source pins, 3,403 unique S5 paths and 115 Mathlib file pins at the last verified source checkpoint.
- Never claim a new proof of FLT or an external replay that has not been performed.
