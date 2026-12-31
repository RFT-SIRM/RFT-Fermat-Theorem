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
| S3 — residual irreducibility | PARTIALLY_SOURCE_AUDITED | Direct Mazur/Eisenstein support and p=2 critical-centre layer are pinned in S3 matrix §8 / PINNED_SOURCES §122. Remaining: Néron/Fppf/Kummer constructors, characteristic-ℓ fibre-model/Raynaud specialization, local inertia-field/NodeChord support and primary-source comparison. |
| S4 — semistable modularity | PARTIALLY_SOURCE_AUDITED | Direct weight-one/weight-two, Hecke–Galois, ordinary/flat deformation, patching/R→T and conductor proof bodies are pinned in S4 matrix §6 / PINNED_SOURCES §121. Remaining gate: exact Wiles 0.2 / Taylor–Wiles local-hypothesis comparison; no theorem equivalence is claimed. |
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | q ≡ 1/q' routes, Ribet 6.1 comparison, finite-flat p-step and abq lower-torsion bridge are mapped; both prime selectors are implemented. FLT degree-one analytic wrappers are source-traced to pinned Mathlib. Frobenius² fixed-point finiteness, kernel-coset representatives, scheme-kernel/section bound and factorial scalar step are also implemented (§10.7). Remaining work is lower DR/Čech/Igusa/Picard/Néron/Raynaud and component-group construction, supersingular-node/toric-rank support and material classical comparisons. The Ribet 5.3 helper is not equivalent as stated. |
| S6 — level-two contradiction | SOURCE_AUDITED | Preserve the exact level/weight match with the S5 output. |

The exact evidence and the remaining machine-recorded obligations are in [the stage audits](proof_audit/STAGE_01_03_AUDIT.md), [the S4–S6 audit](proof_audit/STAGE_04_06_AUDIT.md), and [data/audit-status.json](data/audit-status.json).

### R1-B — Bounded source-audit snapshot

**RECORDED — bounded evidence snapshot and exact-SHA CI gate passed; S3, S4 and S5 remain partial**

This is a bounded evidence report, not a declaration that S3, S4 or S5 is complete. Its acceptance criteria are:

1. Record the exact root declarations that connect S3 → S4 → S5 → S6, with source path, statement, hypotheses and produced output.
2. Identify which imported results carry material mathematical content for each transition. Do not recursively enumerate routine helper imports.
3. Compare the restricted S3/S4/S5 theorem hypotheses with the relevant primary sources; list any mismatch or unverified assumption explicitly.
4. Classify every remaining dependency as proof-critical and still open, a routine pinned-library foundation, or a separately deferred branch.
5. Keep all six stage statuses unchanged unless their original acceptance gates are actually met.
6. Run the repository integrity workflow and verify the exact resulting commit and CI run.

The consolidated report is [proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md](proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md). It records the S3 five-input Mazur/Eisenstein interface, the direct S4 proof-body crosswalk and its Wiles/Taylor–Wiles mismatch, the S5 conductor-level descent, and the exact S5/S6 contradiction interface. It also distinguishes the lower proof-critical dependencies from the routine pinned-library trust boundary and the §6.144 deferred frontier.

The S5 matrix records q′ and residual-characteristic p routes, the finite-flat model over ℤ_(p), and the abq-to-lower-torsion bridge. Both prime-selection mechanisms are implemented. The FLT-side degree-one analytic wrappers are source-traced; their exact pinned Mathlib trust boundary is detailed in S5 matrix §10.6. The Frobenius² fixed-point, finite kernel-coset representative, scheme-kernel/section-bound and factorial scalar steps are source-traced in §10.7 and are not open root branches. The remaining S5 material boundary is lower Néron/DR/Čech/Igusa/Picard/Raynaud and component-group construction, supersingular-node/toric-rank support, and exact classical-hypothesis comparisons. The two-new helper remains non-equivalent to Ribet 5.3 as stated. The 47 theorem modules and one definition exposed by §6.144 remain deferred, not an automatic batch.

The stopping rule is in [docs/FINISH_CRITERIA.md](docs/FINISH_CRITERIA.md). R1-B is closed at the bounded evidence-report scope: the snapshot commit `f028a10fd3b8b29ad8129d57dd58e7538923b506` passed exact-SHA Project integrity run [52361660967](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52361660967). S3/S4/S5 remain partial where their deeper dependencies remain unaudited.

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

The bounded-snapshot `main` commit is `f028a10fd3b8b29ad8129d57dd58e7538923b506`; [GitHub Actions run 52361660967](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52361660967) passed on that exact SHA with all three jobs successful. The workflow built the local statement bridge and passed the Python 3.11/3.13 registry, source-pin, documentation and test checks; it did not rebuild the external FLT project.

The current source inventory is 3,786 external FLT source pins, 3,418 unique S5 source paths and 115 Mathlib file pins. Counts are provenance inventory, not mathematical completion. At the next session entry, verify the live `main` SHA and its own Actions result rather than assuming this pre-update checkpoint remains HEAD.
