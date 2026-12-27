# RFT-Fermat-Theorem

<p align="center"><sub>EXACT STATEMENT / SOURCE-PINNED AUDIT / CLASSICAL RECONSTRUCTION / LEAN VERIFICATION</sub></p>

**Research snapshot: 27 December 2026** · **Status: foundation established; proof audit in progress**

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