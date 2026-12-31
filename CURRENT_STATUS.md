# Current status

**Snapshot: 28 December 2026**  
**Repository:** RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`

Fermat's Last Theorem is established in the literature. This repository audits the published proof and maintains a separate local statement-verification record; it does not claim a new proof.

## Latest verified bounded-snapshot checkpoint

- Exact `main` SHA: [`f028a10fd3b8b29ad8129d57dd58e7538923b506`](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/commit/f028a10fd3b8b29ad8129d57dd58e7538923b506).
- GitHub Actions: [run 52361660967](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52361660967), completed successfully on that exact SHA.
- All three jobs passed: local Lean 4.37.1 statement bridge/axiom audit, Python 3.11 and Python 3.13 project-integrity checks.
- The bounded R1-B snapshot acceptance gate is therefore satisfied.

This workflow verifies the local statement bridge, registry, documentation and tests. It does not rebuild or replay the external FLT Lean 4.33.1 project. The subsequent version 0.1.0 release-preparation changes are maintained on a separate branch and require their own CI run.


## Source inventory

| Registry | Count | Meaning |
|---|---:|---|
| External FLT source blobs | 3,786 |
| Unique S5 source paths | 3,418 | S5 paths represented in the selected source registry. |
| Mathlib source blobs | 115 | Selected Mathlib files pinned at the immutable external Mathlib revision. |

Counts measure recorded source inventory, not proof completion.

## External and local toolchains

| Item | Pinned state |
|---|---|
| External FLT source | `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2` |
| External Lean | `leanprover/lean4:v4.33.1` |
| External Mathlib | `db584cd6d46c92f209a44c0f1c829460d327499d` |
| Local Lean | `leanprover/lean4:v4.37.1` |
| Local Mathlib | `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf` |
| Local target | `RFTFermat` statement bridge only |
| Local axiom report | `[propext]` for `RFTFermat.positiveNat_iff_target` |

The external build, Comparator and independent-kernel sequence have not been rerun by this repository.

## Six-stage audit state

| Stage | Status | Verified scope | Open boundary |
|---|---|---|---|
| S1 — target and exponent reduction | SOURCE_AUDITED | Exact statement, exponent 3/4 branches and prime-exponent hand-off. | Reopen only if source pins change. |
| S2 — Frey package | SOURCE_AUDITED | Normalization, integral model, discriminant, c₄ and semistability predicate. | Do not extend this to conductor or modularity-lifting claims. |
| S3 — residual irreducibility | PARTIALLY_SOURCE_AUDITED | Direct p≥17 support is mapped: finite Eisenstein invariants (finite generation + torsion), Kummer–Néron/Fppf q-primary package, cuspidal Hecke divisor/Pic⁰ identities, characteristic-ℓ specialization, degree-one modular-polynomial point and Vélu/Tate cusp criterion. The p=2 critical-centre, discriminant valuation, torsion power and chord/branch layer is also source-pinned. | Remaining: Néron/Fppf/Kummer constructors and growth bounds, characteristic-ℓ fibre-model/Raynaud/PlaceSpecialization support, local inertia-field/NodeChord dependencies and classical hypothesis comparison. |
| S4 — modularity | PARTIALLY_SOURCE_AUDITED | Direct proof spine is source-pinned: Langlands–Tunnell weight-one output, weight-two congruent newform, Frey residual/Hecke–Galois bridge, ordinary/flat p-local conditions, deformation rings, patching/R→T and conductor output. | Remaining boundary: clause-level Wiles 0.2/Taylor–Wiles local-hypothesis comparison, especially quadratic-restriction absolute irreducibility and ramified q ≡ −1 conditions. Do not equate formal types with those statements. |
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Conductor representation, q ≡ 1 route, q'-removal, characteristic-p finite-flat model and abq-to-lower-torsion bridge are recorded. Both prime selectors and the degree-one analytic wrappers are source-traced. The Frobenius² fixed-point theorem, finite coset representatives, scheme-kernel/section bound and factorial scalar step are also implemented (§10.7). | Remaining proof-critical support is lower DR/Čech/Igusa/Picard/Néron/Raynaud and component-group construction, supersingular-node/toric-rank foundations and material classical comparisons. The 47 theorem-module §6.144 frontier remains deferred. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact weight-two vanishing result, index-three calculation and weight-six norm argument. | Preserve the exact output type at the S5/S6 interface. |

The S3 root matrix is [proof_audit/S3_ROOT_EVIDENCE_MATRIX.md](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md); the S4 root matrix is [proof_audit/S4_ROOT_EVIDENCE_MATRIX.md](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md). The six-stage status and obligations are maintained in [data/audit-status.json](data/audit-status.json). Source-audit detail is in [STAGE_01_03_AUDIT.md](proof_audit/STAGE_01_03_AUDIT.md) and [STAGE_04_06_AUDIT.md](proof_audit/STAGE_04_06_AUDIT.md).

## What the evidence does and does not establish

- `SOURCE_AUDITED` means pinned declarations and selected proof files were statically inspected. It is not a local Lean kernel build.
- `PARTIALLY_SOURCE_AUDITED` means material branches remain open; it must not be promoted by source-pin counts.
- The external formalization has not been rebuilt or replayed locally.
- The local Lean package checks statement equivalence only.
- No independent RFT-SIRM proof of FLT is claimed.
- The pinnings and source scans do not establish a complete transitive proof audit or a human-readable reconstruction.

## Bounded snapshot and residual work

The R1-B evidence-report scope is consolidated in [proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md](proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md). The S5/S6 interface is now recorded explicitly: the public S5 existential is obtained by contradiction with the level-one/level-two weight-two vanishing results, not by constructing a nonzero level-two form. S3's specialized Mazur step now lists five distinct theorem-level inputs, with support lemmas kept separate.

The remaining items are stage-level work, not reasons to reopen the bounded report by default: S3 lower Néron/Fppf/Kummer and p=2 inertia-field/NodeChord support plus exact Mazur/Ribenboim/regular-prime comparison; S4 Wiles/Taylor–Wiles clause comparison; and S5 lower DR/relative-Picard/Čech/Igusa/Néron/Raynaud/component-group and supersingular-node/toric-rank support plus material Ribet comparison. Keep S3/S4/S5 `PARTIALLY_SOURCE_AUDITED`, preserve the §6.144 frontier as deferred, and do not start recursive import-pin batches.

Historical section-by-section changes remain in [CHANGELOG.md](CHANGELOG.md); this file is the concise current snapshot.
