# Claims and evidence ledger

The machine-readable claim registry is [data/claims.json](data/claims.json). The stage register is [data/audit-status.json](data/audit-status.json). Both must agree with the evidence in the source-audit documents.

## Status vocabulary

| Status | Meaning |
|---|---|
| ESTABLISHED_DEFINITION | The exact target or convention is fixed. This is not a proof of the target. |
| EXTERNAL_FORMALIZATION | A theorem is formally proved in a named external source; it is not thereby a local RFT-SIRM theorem. |
| EXTERNAL_VERIFICATION | A separate verification record reports checking the pinned external artifact. |
| LEAN_CHECKED_LOCAL | The theorem is built by the Lean kernel in this repository at the recorded revision. |
| LEAN_CHECKED_IMPORTED | A local theorem uses an upstream theorem at an exact pinned revision. |
| HUMAN_RECONSTRUCTED | A complete classical proof has been written and checked against all stated dependencies. |
| WRITTEN_PROOF | A complete written proof is present but has not met the independent verification requirements. |
| EXACT_CERTIFICATE | An exact finite computation establishes the stated finite claim only. |
| NUMERICALLY_REPRODUCED | A finite numerical experiment is repeatable under its stated settings. |
| PROPOSED | A precisely described candidate has not been proved. |
| OPEN | A proof or decisive verification remains incomplete. |
| NOT_ESTABLISHED | The available evidence does not establish the stronger claim. |
| REFUTED | A verified counterexample or contradiction refutes the stated claim. |
| SOURCE_AUDITED | Exact pinned declarations and selected proof files were statically inspected and cross-referenced. |
| PARTIALLY_SOURCE_AUDITED | Some declarations or proof branches were inspected, but material dependencies remain open. |

## Current claim ledger

| ID | Claim | Status | Scope |
|---|---|---|---|
| FLT-DEF-001 | The classical FLT target and conventions are fixed. | ESTABLISHED_DEFINITION | Statement and domain conventions only. |
| FLT-EXT-001 | A complete Lean 4 FLT formalization is published at the pinned external commit. | EXTERNAL_FORMALIZATION | External source only; not a locally reproduced build. |
| FLT-EXT-002 | A separate MIT verification record reports successful independent checks of the pinned formalization in three equivalent statement forms. | EXTERNAL_VERIFICATION | External report only; its sequence has not been rerun here. |
| FLT-LOCAL-001 | The positive-natural target is equivalent to Mathlib's nonzero-natural FLT statement. | LEAN_CHECKED_LOCAL | Local Lean 4.37.1 / Mathlib v4.37.1 statement bridge; current main integrity run 52334370838 passed on commit d9b657bc8cde6c8b9c89deef4fc48a7b89973936. |
| FLT-RECON-001 | A complete independent classical reconstruction is present. | OPEN | The current proof map is an outline, not a complete reconstruction. |
| FLT-RFT-001 | This repository has independently proved Fermat's Last Theorem. | NOT_ESTABLISHED | No such claim is made. |
| FLT-SOURCE-001 | The six-stage source crosswalk is recorded against immutable external source files. | SOURCE_AUDITED | S1/S2/S6 source-audited; S3/S4/S5 partial. All statuses describe static source inspection, not a local external rebuild. |

## Last verified main baseline before the bounded snapshot commit

The pre-closeout main commit [`e16bcb142822e61b1b783c4b013aded583c3ffb6`](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/commit/e16bcb142822e61b1b783c4b013aded583c3ffb6) passed [GitHub Actions run 52359014132](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52359014132) with all three jobs successful:

- Lean 4.37.1 / Mathlib v4.37.1 built the local target and completed the local statement-bridge axiom audit.
- Python 3.11 validated the registry, source pins, documentation and tests.
- Python 3.13 validated the same project-integrity checks.

The bridge axiom report is `[propext]`. This does not replay the external Lean 4.33.1 development.

## Source-audit status

| Stage | Status | Evidence boundary |
|---|---|---|
| S1 — target and exponent reduction | SOURCE_AUDITED | Exact target and reduction chain inspected. |
| S2 — Frey package | SOURCE_AUDITED | Package normalization, integral model, discriminant and semistability criterion inspected. |
| S3 — residual irreducibility | PARTIALLY_SOURCE_AUDITED | Direct Mazur/Eisenstein support is pinned: finite invariant subgroup, Kummer–Néron/Fppf torsion package, cuspidal Hecke divisor/Pic⁰ action, specialization predicates and constructor, degree-one modular point and Vélu/Tate valuation criterion. The p=2 critical-centre/valuation/chord layer is also mapped. | Remaining lower Néron/Fppf/Kummer and fibre-model constructors, local inertia-field/NodeChord support and exact primary-source comparison. |
| S4 — modularity | PARTIALLY_SOURCE_AUDITED | Direct weight-one/weight-two, residual Hecke–Galois, ordinary/flat deformation, patching/R→T and conductor proof bodies are pinned in S4 matrix §6 / PINNED_SOURCES §121. Remaining boundary: exact Wiles/Taylor–Wiles local-hypothesis comparison; global residual absolute irreducibility is not the same condition as absolute irreducibility after restriction to the specified quadratic field. |
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Root routes, q' ↔ Ribet 6.1 comparison, finite-flat p-step, abq-to-lower-torsion bridge and both FrobeniusDensity prime selectors are mapped. Degree-one analytic proof bodies are source-traced to pinned Mathlib. Frobenius² fixed-point, finite kernel-coset representatives, scheme-kernel/section bound and factorial scalar steps are implemented and source-traced (§10.7). Remaining material support is lower DR/Čech/Igusa/Picard/Néron/Raynaud and component-group construction, supersingular-node/toric-rank inputs and exact classical comparisons. The two-new helper is not a Ribet 5.3 restatement. |
| S6 — final contradiction | SOURCE_AUDITED | Exact level-two vanishing proof and output type inspected. |

## Evidence boundary

- Static source inspection is not a local Lean build.
- The local Lean package checks statement equivalence only.
- The external build, Comparator and independent-kernel sequence have not been replayed by this repository.
- Source-pin counts are provenance inventory, not proof-completion metrics.
- The bounded audit snapshot described in [docs/FINISH_CRITERIA.md](docs/FINISH_CRITERIA.md) does not promote S3/S4/S5 or the human reconstruction to complete.
- A bookkeeping test validates the registry only; it is not evidence for FLT.


## S4 root contract record

The exact modularity predicates, p = 3 and p ∈ {3,5} restricted lifting contracts, public 3–5 switch theorem, both root-proof branches and the S4-to-S5 conductor-level output are documented in [proof_audit/S4_ROOT_EVIDENCE_MATRIX.md](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md). The 16 direct theorem/solution pairs and three supporting definitions are now content-audited and pinned in matrix §6 / PINNED_SOURCES §121. S4 remains PARTIALLY_SOURCE_AUDITED because the Wiles/Taylor–Wiles local-hypothesis comparison and deeper dependencies remain open.



## S3 root contract record

The S3 root theorem contracts and direct support crosswalk are documented in [proof_audit/S3_ROOT_EVIDENCE_MATRIX.md](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md). The specialized Mazur/Eisenstein step consumes five distinct theorem-level inputs; Hecke commutativity and degree-one cusp-place identities are supporting lemmas, not a sixth input. The lower Néron/Fppf/Kummer, fibre-model and p = 2 inertia-field/NodeChord support and the primary-literature comparison remain open; S3 remains PARTIALLY_SOURCE_AUDITED. The consolidated disposition is in [the bounded snapshot](proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md).
