<h1 align="center">RFT-Fermat-Theorem</h1>

<p align="center"><sub>EXACT STATEMENT / SOURCE-PINNED AUDIT / RECONSTRUCTION ROADMAP / LEAN VERIFICATION</sub></p>

<p align="center">
  <a href="FLT_STATEMENT.md"><img src="docs/badges/flt-target.svg?v=20261228-light" width="151" height="31" alt="FLT target: statement and conventions fixed"></a>&nbsp;&nbsp;
  <a href="proof_audit/PROOF_SPINE.md"><img src="docs/badges/frey-route.svg?v=20261228-light" width="151" height="31" alt="Frey route: six stages mapped"></a>&nbsp;&nbsp;
  <a href="proof_audit/DECLARATION_MAP.md"><img src="docs/badges/galois-audit.svg?v=20261228-light" width="151" height="31" alt="Galois representation: source map"></a>&nbsp;&nbsp;
  <a href="proof_audit/STAGE_04_06_SOURCE_MAP.md"><img src="docs/badges/modularity.svg?v=20261228-light" width="151" height="31" alt="Modularity: source map"></a>&nbsp;&nbsp;
  <a href="proof_audit/STAGE_04_06_SOURCE_MAP.md"><img src="docs/badges/level-lowering.svg?v=20261228-light" width="151" height="31" alt="Level lowering: source map"></a>
</p>

<p align="center">
  <a href="RFTFermat/Target.lean"><img src="docs/badges/lean-bridge.svg?v=20261228-light" width="151" height="31" alt="Lean 4: local statement bridge checked"></a>&nbsp;&nbsp;
  <a href="references/PINNED_SOURCES.md"><img src="docs/badges/pinned-source.svg?v=20261228-light" width="151" height="31" alt="Upstream FLT source: immutable commit pinned"></a>&nbsp;&nbsp;
  <a href="proof_audit/CLASSICAL_RECONSTRUCTION.md"><img src="docs/badges/classical-audit.svg?v=20261228-light" width="151" height="31" alt="Classical proof reconstruction: outline only"></a>&nbsp;&nbsp;
  <a href="CLAIMS_AND_EVIDENCE.md"><img src="docs/badges/evidence-ledger.svg?v=20261228-light" width="151" height="31" alt="Evidence: claims and status register"></a>&nbsp;&nbsp;
  <a href="https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/workflows/ci.yml"><img src="docs/badges/ci-workflow.svg?v=20261228-light" width="151" height="31" alt="Project integrity: open workflow and checks"></a>
</p>

<p align="center"><sub>RESEARCH SNAPSHOT · 28 DECEMBER 2026 · SOURCE AUDIT THROUGH §6.144 · LOCAL STATEMENT BRIDGE CHECKED</sub></p>

**Research snapshot: 28 December 2026** · **Status: S1/S2/S6 source-audited; S3/S4/S5 partially source-audited; classical reconstruction not started.**

RFT-Fermat-Theorem is a mathematical research and verification project devoted to Fermat's Last Theorem (FLT). It examines the published proof architecture of Frey, Serre, Ribet, Wiles and Taylor–Wiles, together with the public Lean 4 formalization pinned in [references/PINNED_SOURCES.md](references/PINNED_SOURCES.md).

A complete machine-checked Lean formalization of FLT is already publicly available. This repository **does not claim a new proof of FLT** and does not present the external formalization as an RFT-SIRM result. Its purpose is to inspect the exact source, map the proof dependencies, compare formal hypotheses with the mathematical literature, reconstruct the proof in readable form, and maintain a separate local verification record.

## The theorem

For every natural-number exponent n greater than 2, there are no positive integers a, b, c satisfying

`a^n + b^n = c^n`.

The local Lean target is aligned with Mathlib's `FermatLastTheorem` formulation over the natural numbers. The positive-natural and nonzero-natural presentations are connected by a small local Lean theorem. Exact quantifiers and conventions are fixed in [FLT_STATEMENT.md](FLT_STATEMENT.md).

## Current evidence

| Stage | Status | Current boundary |
|---|---|---|
| S1 — exponent reduction | SOURCE_AUDITED | Exact target and exponent 3/4/odd-prime reduction inspected. |
| S2 — Frey package | SOURCE_AUDITED | Normalization, integral model, discriminant, c₄ and semistability criterion inspected. |
| S3 — residual irreducibility | PARTIALLY_SOURCE_AUDITED | Direct large-prime support is pinned: finite Eisenstein invariants, Kummer–Néron/Fppf torsion, cuspidal Hecke/Pic⁰ action, characteristic-ℓ specialization and Vélu/Tate cusp criterion; p=2 critical-centre/valuation/chord layer also mapped (§8, PINNED_SOURCES §122). Remaining: lower Néron/Fppf and fibre-model constructors, local inertia-field/NodeChord support and exact classical hypothesis comparison. |
| S4 — modularity | PARTIALLY_SOURCE_AUDITED | Direct weight-one/weight-two, residual Hecke–Galois, ordinary/flat deformation, patching/R→T and conductor proof bodies are pinned and traced (§6 of the S4 matrix). Remaining boundary: exact Wiles/Taylor–Wiles local-hypothesis comparison; global and quadratic-restriction absolute irreducibility are not conflated. |
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | q ≡ 1 detour, q'-removal ↔ Ribet 6.1, finite-flat characteristic-p E[p] model and abq-to-lower-torsion bridge are mapped. Both prime selectors use the implemented FrobeniusDensity chain. Degree-one analytic wrappers and the Frobenius² fixed-point / kernel-coset / scheme-kernel / factorial scalar chain are source-traced (§10.6–§10.7). Remaining work is the lower DR/Čech/Igusa/Picard/Néron/Raynaud and component-group construction, supersingular-node/toric-rank support and material classical comparisons. The Ribet 5.3 helper mismatch is explicit. |
| S6 — final contradiction | SOURCE_AUDITED | The level-two weight-two vanishing argument and its exact output type inspected. |

The machine-readable stage register is [data/audit-status.json](data/audit-status.json). A status of `SOURCE_AUDITED` means static inspection of pinned declarations and proof files; it does not mean a local rebuild of the external project.

## Verified checkpoint and source inventory

The bounded source-audit snapshot is committed on `main` at [`f028a10`](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/commit/f028a10fd3b8b29ad8129d57dd58e7538923b506). Its exact-SHA Project integrity run [52361660967](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52361660967) passed all three jobs: the local Lean 4.37.1 statement bridge and axiom audit, Python 3.11 project checks, and Python 3.13 project checks. This closes the bounded-snapshot CI gate. The workflow does not rebuild or replay the external FLT Lean 4.33.1 project. Release-preparation changes are kept separately and must pass their own workflow before a version tag is created.

The current registry snapshot contains **3,786 external FLT source pins**, **3,418 unique S5 source paths**, and **115 Mathlib file pins**. These counts describe source provenance and inventory; they are not a measure of mathematical completion or a claim that every transitive dependency has been audited.

## Project finish policy

The bounded R1-B evidence snapshot is recorded in [proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md](proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md). It closes the finite reporting scope only: root contracts, direct material inputs, literature comparisons or explicit unresolved labels, and the deferred-dependency classification are consolidated there. It does not close the lower dependency graphs or promote S3, S4 or S5.

The 47 theorem modules and one definition exposed by §6.144 are preserved as a **deferred dependency frontier**, not as the automatic next task. Reopen an individual item only if a named root inference requires its mathematical content or a concrete source discrepancy makes it material. See [docs/FINISH_CRITERIA.md](docs/FINISH_CRITERIA.md), [ROADMAP.md](ROADMAP.md), and [docs/NEXT_SESSION.md](docs/NEXT_SESSION.md).

The S3, S4 and S5 root-contract matrices and the S5/S6 output interface are recorded. S3 now lists the five separate theorem-level inputs consumed by the specialized Mazur step; Hecke commutativity and degree-one cusp-place identities are support lemmas, not an extra input. In S5, both prime selectors use the explicit FrobeniusDensity chain; the abq-fibre transition is traced through both degeneracy cases to `fin_heckeTorsion_detectsLowerLevel`. The FLT-side degree-one summability and logarithmic-asymptotic proof bodies are present and traced in §10.6, with their pinned Mathlib trust boundary recorded there. The Frobenius² fixed-point theorem, finite kernel-coset representatives, scheme-kernel/section bound and factorial scalar step are implemented and source-traced in §10.7, not missing branches. The remaining S5 boundary is the lower DR/Čech/Igusa/Picard/Néron/Raynaud and component-group construction, plus supersingular-node/toric-rank and material classical-hypothesis comparisons. The Ribet 5.3 contract mismatch is explicit. S3/S4 primary-literature comparisons and lower support gates remain open, so S3, S4 and S5 remain partial. This bounded snapshot is **not** a complete transitive audit, a human-readable proof, or an independent replay of the external Lean project.

## Research architecture

| Document | Purpose |
|---|---|
| [Proof spine](proof_audit/PROOF_SPINE.md) | Six-stage mathematical route and current audit coverage. |
| [Declaration map](proof_audit/DECLARATION_MAP.md) | Exact external theorem entry points and their audit status. |
| [S1–S3 audit](proof_audit/STAGE_01_03_AUDIT.md) | Target, Frey package and residual irreducibility evidence. |
| [S3 root evidence matrix](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md) | Exact S3 root contracts, finite case split, local p = 2 route and five-input Mazur/Eisenstein interface. |
| [S4 root evidence matrix](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md) | Exact modularity predicates, both restricted lifts, 3–5 switch contracts, proof branches and open R=T/patching inputs. |
| [S4–S6 audit](proof_audit/STAGE_04_06_AUDIT.md) | Modularity, level lowering and final contradiction evidence. |
| [S4–S6 source map](proof_audit/STAGE_04_06_SOURCE_MAP.md) | Navigation through the selected source dependencies. |
| [S5 root matrix](proof_audit/S5_ROOT_EVIDENCE_MATRIX.md) | Exact S5 contracts, the q ≡ 1 auxiliary-prime route, and the Ribet comparison boundary. |
| [S5 dependency map](proof_audit/S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) | Detailed S5 branches and deferred dependency work. |
| [Bounded source-audit snapshot](proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md) | Consolidated S3–S6 root contracts, literature boundaries, open support and §6.144 disposition. |
| [Pinned sources](references/PINNED_SOURCES.md) | Immutable external source and Mathlib blob registry. |
| [Claims and evidence](CLAIMS_AND_EVIDENCE.md) | Public claims, statuses and their limits. |
| [Current status](CURRENT_STATUS.md) | Latest verified repository and audit state. |
| [Roadmap](ROADMAP.md) | Acceptance gates and the bounded finish boundary. |
| [Open problems](OPEN_PROBLEMS.md) | Unresolved mathematical-audit and verification obligations. |
| [Finish criteria](docs/FINISH_CRITERIA.md) | Explicit stop rules and bounded deliverable. |
| [Next-session handoff](docs/NEXT_SESSION.md) | Exact starting instructions for the next work session. |

## Reproduce the local checks

Python project-integrity checks:

```bash
python scripts/check_project.py
python -m unittest discover -s tests -v
```

Lean statement check:

```bash
lake exe cache get
lake build RFTFermat
lake env lean RFTFermat/AxiomAudit.lean
```

The local Lean project checks the statement bridge only. It does not rebuild the external FLT development. The external source uses Lean 4.33.1 and its pinned Mathlib revision; this repository's local statement bridge uses Lean 4.37.1 / Mathlib v4.37.1.

## Research authorship

**Evgeny Zaprudnov** · RFT-SIRM  
ORCID: [0009-0007-8052-390X](https://orcid.org/0009-0007-8052-390X)

Original repository material is licensed under Apache-2.0. External papers, formalizations, libraries and repositories retain their own authorship and licensing. See [NOTICE](NOTICE) and [LICENSE](LICENSE).

---

**Exact statements. Explicit dependencies. Evidence-bound conclusions.**
