<h1 align="center">RFT-Fermat-Theorem</h1>

<p align="center"><sub>EXACT STATEMENT / SOURCE-PINNED AUDIT / CLASSICAL RECONSTRUCTION / LEAN VERIFICATION</sub></p>

<p align="center">
  <a href="FLT_STATEMENT.md"><img src="docs/badges/flt-target.svg?v=20261227-light" width="151" height="31" alt="FLT target: statement and conventions fixed"></a>&nbsp;&nbsp;
  <a href="proof_audit/PROOF_SPINE.md"><img src="docs/badges/frey-route.svg?v=20261227-light" width="151" height="31" alt="Frey route: six stages mapped"></a>&nbsp;&nbsp;
  <a href="proof_audit/DECLARATION_MAP.md"><img src="docs/badges/galois-audit.svg?v=20261227-light" width="151" height="31" alt="Galois representation: source map"></a>&nbsp;&nbsp;
  <a href="proof_audit/STAGE_04_06_SOURCE_MAP.md"><img src="docs/badges/modularity.svg?v=20261227-light" width="151" height="31" alt="Modularity: source map"></a>&nbsp;&nbsp;
  <a href="proof_audit/STAGE_04_06_SOURCE_MAP.md"><img src="docs/badges/level-lowering.svg?v=20261227-light" width="151" height="31" alt="Level lowering: source map"></a>
</p>

<p align="center">
  <a href="RFTFermat/Target.lean"><img src="docs/badges/lean-bridge.svg?v=20261227-light" width="151" height="31" alt="Lean 4: local statement bridge checked"></a>&nbsp;&nbsp;
  <a href="references/PINNED_SOURCES.md"><img src="docs/badges/pinned-source.svg?v=20261227-light" width="151" height="31" alt="Upstream FLT source: immutable commit pinned"></a>&nbsp;&nbsp;
  <a href="proof_audit/CLASSICAL_RECONSTRUCTION.md"><img src="docs/badges/classical-audit.svg?v=20261227-light" width="151" height="31" alt="Classical proof reconstruction: audit in progress"></a>&nbsp;&nbsp;
  <a href="CLAIMS_AND_EVIDENCE.md"><img src="docs/badges/evidence-ledger.svg?v=20261227-light" width="151" height="31" alt="Evidence: claims and status register"></a>&nbsp;&nbsp;
  <a href="https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/workflows/ci.yml"><img src="docs/badges/ci-workflow.svg?v=20261227-light" width="151" height="31" alt="Project integrity: open workflow and checks"></a>
</p>

<p align="center"><sub>RESEARCH SNAPSHOT · 27 DECEMBER 2026 · LOCAL STATEMENT BRIDGE CHECKED · CLASSICAL RECONSTRUCTION IN PROGRESS</sub></p>

**Research snapshot: 27 December 2026** · **Status: local statement bridge checked; external proof audit in progress**

RFT-Fermat-Theorem is a mathematical research and verification project devoted to Fermat's Last Theorem (FLT). Its starting point is the published proof architecture of Frey, Serre, Ribet, Wiles and Taylor–Wiles, together with the public Lean 4 formalization pinned in [references/PINNED_SOURCES.md](references/PINNED_SOURCES.md).

A complete machine-checked Lean formalization of FLT is already publicly available. This repository therefore **does not claim a new proof of FLT** and does not present the external formalization as an RFT-SIRM result. Its purpose is to inspect the exact source, reconstruct the proof route in a readable mathematical form, audit the strength and dependencies of each step, and build a separate, reproducible local verification record.

## The theorem

For every natural-number exponent n > 2 (equivalently, n ≥ 3), there are no positive integers a, b, c satisfying

`a^n + b^n = c^n`.

The local Lean target is aligned with Mathlib's `FermatLastTheorem` formulation over the natural numbers. The positive-natural and nonzero-natural presentations are connected by a small local Lean theorem. The exact quantifiers and conventions are fixed in [FLT_STATEMENT.md](FLT_STATEMENT.md).

## Research architecture

| Workstream | Purpose |
|---|---|
| [External proof audit](proof_audit/EXTERNAL_FORMALIZATION.md) | Pin the published Lean source, record its theorem statement, proof route, axiom boundary and reported verification. |
| [Proof spine](proof_audit/PROOF_SPINE.md) | Explain the six main mathematical stages from exponent reduction to the level-two cusp-form contradiction. |
| [Declaration map](proof_audit/DECLARATION_MAP.md) | Index exact upstream theorem entry points and their audit status. |
| [S4–S6 source map](proof_audit/STAGE_04_06_SOURCE_MAP.md) | Navigation index for modularity, level lowering and the final contradiction. |
| [S4–S6 declaration audit](proof_audit/STAGE_04_06_AUDIT.md) | Exact modularity predicates, restricted 3–5 lifting, level-lowering interfaces, valuation identity and level-two vanishing proof; S4/S5 partial, S6 source-audited. |
| [Session plan](docs/SESSION_PLAN.md) | Define acceptance-gated research sessions and required outputs. |
| [Current status](CURRENT_STATUS.md) | Record the evidence boundary and latest verified local CI state. |
| [Classical reconstruction](proof_audit/CLASSICAL_RECONSTRUCTION.md) | Rewrite each implication with its hypotheses, definitions, source references and unresolved reader obligations. |
| [Statement comparison](proof_audit/STATEMENT_COMPARISON.md) | Compare the integer, positive-natural and Mathlib formulations without hiding domain changes. |
| [Claims and evidence](CLAIMS_AND_EVIDENCE.md) | Track what is externally formalized, locally checked, reconstructed, merely proposed or still open. |
| [Methodology](METHODOLOGY.md) | Define the source-first research and verification protocol. |
| [Roadmap](ROADMAP.md) | Organize the work into acceptance-gated stages. |
| [Open problems](OPEN_PROBLEMS.md) | Preserve incomplete proof obligations and verification tasks. |

## The proof route under examination

The published formalization follows the classical contradiction strategy:

1. Reduce a hypothetical counterexample to a suitable prime exponent.
2. Normalize the counterexample and construct its Frey elliptic curve.
3. Establish the required irreducibility of the residual Galois representation.
4. Establish modularity in the precise semistable setting required by the argument.
5. Apply level lowering to force a weight-two cusp form at level two.
6. Use the vanishing of the relevant weight-two cusp-form space to obtain the contradiction.

These are not six labels standing in for a proof. Each stage has hypotheses, definitions and dependencies that must be inspected. The source's own account also distinguishes the restricted forms of named classical results that are actually proved from their broader textbook formulations. See [PROOF_SPINE.md](proof_audit/PROOF_SPINE.md).

## Evidence boundary

- The external formalization is pinned to an immutable commit and its reported verification is documented with source links.
- The external build and its independent checker sequence have **not** been rerun by this repository.
- The local Lean project checks the target formulation and small statement bridges. It does **not** prove Fermat's Last Theorem.
- A successful local CI run certifies only the checks executed by this repository's workflows.
- No result from ARITHION, SIRM-Core, SIRM-Security or SIRM-Studio is treated as a substitute for the number-theoretic proof. Those systems are not runtime dependencies of the FLT argument.

## Reproduce the local checks

Python project-integrity checks:

```bash
python scripts/check_project.py
python -m unittest discover -s tests -v
```

Lean statement check (Lean and Mathlib revisions are pinned):

```bash
lake exe cache get
lake build RFTFermat
lake env lean RFTFermat/AxiomAudit.lean
```

The resource-intensive replay of the external proof is deliberately kept separate from ordinary CI. The upstream verification record reports requirements far beyond a standard hosted runner; see [the audit and source pins](proof_audit/EXTERNAL_FORMALIZATION.md).

## Research authorship

**Evgeny Zaprudnov** · RFT-SIRM Research  
ORCID: [0009-0007-8052-390X](https://orcid.org/0009-0007-8052-390X)

Original repository material is licensed under Apache-2.0. External papers, formalizations, libraries and repositories retain their own authorship and licensing. See [NOTICE](NOTICE) and [LICENSE](LICENSE).

---

**Exact statements. Explicit dependencies. No promotion of an unchecked step.**

## S1–S3 source audit

The first three stages now have a source-level audit record: [STAGE_01_03_AUDIT.md](proof_audit/STAGE_01_03_AUDIT.md). S1 and S2 are source-audited; S3 is partial, with the large-prime p ≥ 17 dependency graph still open. Exact external source blob hashes are recorded in the pinned-source registry.

## Evidence-status registry

The six-stage source-inspection state is machine-readable in [data/audit-status.json](data/audit-status.json). S1/S2 and S6 are source-audited; S3/S4/S5 remain partial. The exact S4–S6 record is [STAGE_04_06_AUDIT.md](proof_audit/STAGE_04_06_AUDIT.md). Static source inspection is not a local Lean build, and neither is a new proof of Fermat's Last Theorem.


## S4–S6 declaration audit

The pinned-source audit has moved beyond a proof-path map:

- **S4 — modularity:** the trace-based modularity and residual-modularity predicates, restricted p=3 and p=3-or-5 lifting interfaces, and 3–5 switch route have been inspected. The transitive patching/deformation graph and primary-paper comparison remain open.
- **S5 — level lowering:** the conductor-level representation, odd-prime lowering, separate residual-characteristic p-step, valuation identity, and strong-induction reduction to levels 1 or 2 have been inspected. The complete AtPNewLowering and newform bad-prime dependency chain and Ribet comparison remain open.
- **S6 — contradiction:** the index-three computation for Gamma0(2), norm weight change 2 to 6, level-one rank-zero input, and zero-norm argument have been source-audited.

This is not a local rebuild of the external Lean project. See [the detailed S4–S6 audit](proof_audit/STAGE_04_06_AUDIT.md).
