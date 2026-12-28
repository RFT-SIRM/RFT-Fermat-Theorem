# RFT-Fermat-Theorem — next-session handoff

**Snapshot:** 28 December 2026  
**Repository:** https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`  
**Last fully green checkpoint before the q ≡ 1 route update:** `ee5fce6ae6a1cf489abbca8191446d43a153da78`  
**External source:** `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`  
**External Mathlib:** `db584cd6d46c92f209a44c0f1c829460d327499d`

This is the operational handoff. Historical section notes remain in [CHANGELOG.md](../CHANGELOG.md) and the detailed stage audits. Do not use an old continuation note as the current task list.

## 1. Verify the live state first

At session entry, inspect the actual `main` HEAD and the CI run attached to that exact SHA. Do not assume the checkpoint above is still HEAD. The last fully green baseline before the q ≡ 1 route update was `ee5fce6`; Actions run [52328762936](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52328762936) passed on that exact commit.

That run passed the local Lean target/statement bridge and axiom audit, plus both Python 3.11 and 3.13 registry/source-pin/documentation/test jobs. It did not rebuild the external FLT Lean 4.33.1 project.

The later q ≡ 1 route commit `f85e6ad` added ten exact pins and updated the S5 matrix. Its registry validator and Lean job passed, but the two Python jobs failed on one assertion requiring the literal anchor `S3 root-contract matrix` in `FLT-SOURCE-001.next_step`. The claim wording is corrected in the current change; do not weaken or delete the test. Verify the exact CI run on the new `main` head before proceeding.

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

## 3. Immediate task — finish the S5 literature comparison

The q ≡ 1 (mod P.p) formal route is now source-mapped in [S5_ROOT_EVIDENCE_MATRIX.md](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md): choose q' with q' ≡ -1 (mod P.p), raise the level at q', split the q-new/q-old cases, use lower-level JZero torsion/support transfer in the q-new case, then remove q' through MazurFamilies.

The direct contract comparison is now in [S5_ROOT_EVIDENCE_MATRIX.md §10](../proof_audit/S5_ROOT_EVIDENCE_MATRIX.md):

1. The auxiliary q'-removal via `isResiduallyModularOfLevel_div_of_mazurFamilies` has a documented contract-level correspondence with Ribet Theorem 6.1. Do not reopen it as a broad search; reopen only to prove the exact identification of the constructed module V with the paper's `ρ_m` or resolve a concrete mismatch.
2. The two-new helper `exists_hasLowerLevelTorsion_jZero_of_twoNewEigenformCongruence_sqf_five` is **not** identified with Ribet Theorem 5.3. Its `HasLowerLevelTorsion` output differs from Ribet's dimension-two `J₀(N)[m]` conclusion, and the formal input does not state the paper's non-modularity-at-level-N/ℓ hypothesis. The bounded next task is to establish a bridge for the exact module, maximal ideal and level, or record the precise reason they are not equivalent.
3. Finish the separate finite-flat/Néron/Raynaud comparison for the residual-prime `AtPNewLoweringAtUniform` path; this is distinct from the q'≠p unramified case.
4. Classify the remaining abq-fibre/reduction-surjectivity and Chebotarev/Eisenstein branches as proof-critical or deferred.

The ten direct q ≡ 1 route files are SHA-pinned in the source registry and listed in PINNED_SOURCES.md §118. Do not recurse through all imports of those files. Open a further dependency only where one of the theorem-contract comparisons requires it.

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
