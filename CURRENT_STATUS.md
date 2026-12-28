# Current status

**Snapshot: 28 December 2026**  
**Repository:** RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`

Fermat's Last Theorem is established in the literature. This repository audits the published proof and maintains a separate local statement-verification record; it does not claim a new proof.

## Latest verified main-branch checkpoint

- Exact `main` HEAD: [`b83c00a48416038f89ad91508bba0a36e8a44f7d`](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/commit/b83c00a48416038f89ad91508bba0a36e8a44f7d).
- GitHub Actions: [run 52349150364](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52349150364), completed `success` on that exact SHA.
- All three jobs passed: local Lean statement bridge/axiom audit, Python 3.11 and Python 3.13 project-integrity checks.

The CI validates this repository's statement bridge and integrity checks; it does not rebuild or replay the external FLT Lean 4.33.1 project.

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

## Next bounded action

The direct S4 proof-body gate is closed and pinned in S4 matrix §6 / PINNED_SOURCES §121. Do not reopen those source bodies or expand their routine import graph. The only S4 residual is the precisely recorded Wiles/Taylor–Wiles local-hypothesis comparison.

Finish remaining R1-B proof-spine gates: (i) S3's p ≥ 17 specialised Mazur/Eisenstein support and p=2 valuation/critical-centre chain, with exact primary-source comparisons; (ii) S5's lower LevelModel/DR/relative-Picard construction, Igusa/place-specialization/ProlongationTuple, toric-monodromy/child assembly, supersingular count/genus and Raynaud/component-group fields; and (iii) exact S5/S6 output-interface comparison. Reopen a lower source only for a named theorem hypothesis, output or classical mismatch. Keep §6.144 deferred.

Historical section-by-section changes remain in [CHANGELOG.md](CHANGELOG.md); this file is the concise current snapshot.
