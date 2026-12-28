# Roadmap

This roadmap separates a bounded source-audit deliverable from the larger goals of a complete transitive audit, a human-readable reconstruction and an independent external replay. No stage is promoted merely because its files or source pins exist.

## R0 — Research foundation

**COMPLETE**

| Deliverable | Status |
|---|---|
| Exact FLT target and domain conventions | COMPLETE |
| External Lean source and Mathlib revisions pinned | COMPLETE |
| Primary bibliography and license boundary | COMPLETE |
| Claims registry and integrity checks | COMPLETE |
| Local Lean target bridge and axiom record | COMPLETE |
| Python and Lean CI baseline | PASSED |

## R1 — External formalization source audit

**IN PROGRESS — selected root contracts are audited; substantial S3/S4/S5 dependencies remain open.**

| Stage | Current status | Remaining acceptance gate |
|---|---|---|
| S1 — target and exponent reduction | SOURCE_AUDITED | Reopen only if the pinned source changes. |
| S2 — Frey package and semistable model | SOURCE_AUDITED | Keep conductor and lifting claims in their later stages. |
| S3 — residual irreducibility | PARTIALLY_SOURCE_AUDITED | The S3 root-contract matrix is recorded in [S3_ROOT_EVIDENCE_MATRIX.md](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md). Deeper Mazur/Eisenstein and p = 2 valuation/critical-centre dependencies, together with the primary-source comparison, remain open. |
| S4 — semistable modularity | PARTIALLY_SOURCE_AUDITED | The root-contract matrix is recorded in [S4_ROOT_EVIDENCE_MATRIX.md](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md). Direct deformation/Hecke/patching proof inputs and the primary-source comparison remain open. |
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | The root evidence matrix records conductor input, odd-prime removal, residual-prime AtPNewLowering, the S5/S6 interface and the Ribet comparison boundary. The q ≡ 1 (mod p) auxiliary-prime route is now source-mapped; its exact match to Ribet Theorem 5.3 and the deeper finite-flat/Néron assumptions remain open. |
| S6 — level-two contradiction | SOURCE_AUDITED | Preserve the exact level/weight match with the S5 output. |

The exact evidence and the remaining machine-recorded obligations are in [the stage audits](proof_audit/STAGE_01_03_AUDIT.md), [the S4–S6 audit](proof_audit/STAGE_04_06_AUDIT.md), and [data/audit-status.json](data/audit-status.json).

### R1-B — Bounded source-audit snapshot

**IN PROGRESS — S3, S4 and S5 root matrices recorded; literature comparison and deferred-dependency classification remain**

This is a bounded evidence report, not a declaration that S3, S4 or S5 is complete. Its acceptance criteria are:

1. Record the exact root declarations that connect S3 → S4 → S5 → S6, with source path, statement, hypotheses and produced output.
2. Identify which imported results carry material mathematical content for each transition. Do not recursively enumerate routine helper imports.
3. Compare the restricted S3/S4/S5 theorem hypotheses with the relevant primary sources; list any mismatch or unverified assumption explicitly.
4. Classify every remaining dependency as proof-critical and still open, a routine pinned-library foundation, or a separately deferred branch.
5. Keep all six stage statuses unchanged unless their original acceptance gates are actually met.
6. Run the repository integrity workflow and verify the exact resulting commit and CI run.

The S3 matrix is [proof_audit/S3_ROOT_EVIDENCE_MATRIX.md](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md), and the S4 matrix is [proof_audit/S4_ROOT_EVIDENCE_MATRIX.md](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md). The S5 matrix now records the q ≡ 1 detour and a contract-level Ribet 6.1 comparison for the auxiliary q'-removal. It explicitly does not identify the two-new torsion helper with Ribet 5.3: the formal output is a lower-level Hecke-torsion witness, while the paper's theorem has a dimension-two conclusion under a non-lower-modularity hypothesis. The next bounded S5 checks are the exact module/level bridge for that 5.3 comparison, the residual-prime finite-flat p-step, and classification of abq-fibre and other proof-critical/deferred branches. The 47 theorem modules and one definition exposed by §6.144 remain a deferred inventory, not a required batch for R1-B.

The stopping rule is in [docs/FINISH_CRITERIA.md](docs/FINISH_CRITERIA.md). R1-B may be closed only when its finite evidence report and integrity checks pass; its conclusion must still state that S3/S4/S5 are partial where their deeper dependencies remain unaudited.

## R2 — Classical reconstruction

**NOT STARTED — separate workstream**

1. Reconstruct exponent reduction, including even and small-prime cases.
2. Derive the primitive normalization and Frey package from a hypothetical counterexample.
3. Derive the invariants, discriminant, conductor and semistability conditions used.
4. Reconstruct residual irreducibility in each prime range.
5. State and justify the exact restricted modularity inputs.
6. Reconstruct both level-lowering steps and the level-two contradiction.

Acceptance requires a complete proof with all hypotheses and references, not a theorem-name summary. See [proof_audit/CLASSICAL_RECONSTRUCTION.md](proof_audit/CLASSICAL_RECONSTRUCTION.md).

## R3 — Local Lean verification

**LOCAL STATEMENT BRIDGE COMPLETE; FULL FLT PROOF NOT IMPLEMENTED LOCALLY**

- The local target and positive/nonzero statement bridge build.
- The local axiom report for the bridge is `[propext]`.
- The local package does not contain an independently authored proof of FLT.

Additional local formalization is separate from auditing the published external proof.

## R4 — Independent verification and release readiness

**NOT STARTED — separate acceptance gate**

- Freeze the source and metadata snapshots.
- Run all repository checks from a clean checkout.
- Review links, claims, licensing, citations and release metadata.
- Assess the external Lean 4.33.1 build/Comparator/independent-kernel replay separately, with suitable resources. It is not performed by ordinary project CI.

## R5 — Further research

Any new mathematical contribution must begin with a precise proposition, a comparison with the literature and an explicit dependency/evidence boundary. Numerical or structural analogy is not proof.

## Verified source-audit checkpoint — 28 December 2026

The last fully green main-branch checkpoint before the q ≡ 1 auxiliary-prime update is commit `ee5fce6ae6a1cf489abbca8191446d43a153da78`; GitHub Actions run [52328762936](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52328762936) passed on that exact SHA with all three jobs successful. The workflow built the local statement bridge and passed the Python 3.11/3.13 registry, source-pin, documentation and test checks; it did not rebuild the external FLT project.

The subsequent q ≡ 1 route update added ten exact pins. The current source inventory is 3,706 external FLT source pins, 3,418 unique S5 source paths and 115 Mathlib file pins. On that update, the registry validator and Lean job passed; both Python test jobs exposed the same stale assertion on the exact S3 root-matrix wording in `FLT-SOURCE-001.next_step`. The correction preserves the assertion and restores the phrase in the claim record.
