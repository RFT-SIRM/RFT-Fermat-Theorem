# Claims and evidence ledger

The machine-readable registry is data/claims.json. This page defines the status vocabulary and records the present boundary.

## Status vocabulary

| Status | Meaning |
|---|---|
| ESTABLISHED_DEFINITION | The exact target or convention is fixed. This is not a proof of the target. |
| EXTERNAL_FORMALIZATION | A theorem is formally proved in a named external source; the result is not thereby a local RFT-SIRM theorem. |
| EXTERNAL_VERIFICATION | A separate verification record reports checking the pinned external artifact. |
| LEAN_CHECKED_LOCAL | The theorem is built by the Lean kernel in this repository at the recorded revision. |
| LEAN_CHECKED_IMPORTED | A local theorem uses an upstream theorem at an exact pinned revision. |
| HUMAN_RECONSTRUCTED | A complete classical proof has been written and checked against all stated dependencies. |
| WRITTEN_PROOF | A complete written proof is present, but has not met the independent verification requirements. |
| EXACT_CERTIFICATE | An exact finite computation establishes the stated finite claim only. |
| NUMERICALLY_REPRODUCED | A finite numerical experiment is repeatable under its stated settings. |
| PROPOSED | A precisely described candidate has not been proved. |
| OPEN | A proof or decisive verification remains incomplete. |
| NOT_ESTABLISHED | The available evidence does not establish the stronger claim. |
| REFUTED | A verified counterexample or contradiction refutes the stated claim. |

## Current ledger

| ID | Claim | Status | Scope |
|---|---|---|---|
| FLT-DEF-001 | The classical FLT target and conventions are fixed. | ESTABLISHED_DEFINITION | Statement and domain conventions only. |
| FLT-EXT-001 | A complete Lean 4 FLT formalization is published at the pinned external commit. | EXTERNAL_FORMALIZATION | External source only; not a locally reproduced build. |
| FLT-EXT-002 | An MIT verification record reports successful independent checks of the pinned formalization in three equivalent statement forms. | EXTERNAL_VERIFICATION | External verification report dated 14 December 2026. |
| FLT-LOCAL-001 | The positive-natural target is equivalent to Mathlib's nonzero-natural FLT statement. | LEAN_CHECKED_LOCAL | Lean 4.37.1 / Mathlib v4.37.1; CI run 52065505171 passed; axiom audit reports [propext]. |
| FLT-RECON-001 | A complete independent classical reconstruction is present. | OPEN | The current proof map is an outline, not a complete reconstruction. |
| FLT-RFT-001 | This repository has independently proved Fermat's Last Theorem. | NOT_ESTABLISHED | No such claim is made. |

## Required fields for each claim

Every entry in data/claims.json must include:
- a unique identifier;
- an exact statement;
- a permitted status;
- scope and assumptions;
- at least one pinned source or an explicit reason that no external source applies;
- a source revision where the source is versioned;
- remaining obligations;
- the next verification step.

A test of this registry validates the bookkeeping only. It is not evidence for the mathematical theorem.


## Recorded local verification

The local statement bridge was checked on commit `6a5c252302f43c586bf27d3ae22b3af687befbdc` by [GitHub Actions run 52065505171](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52065505171). Python 3.11 and 3.13 integrity jobs passed; Lean 4.37.1 / Mathlib v4.37.1 built the local target; the local axiom audit reported `[propext]`. This verifies the local formulation bridge only.


### Source-audit status

| Status | Meaning |
|---|---|
| SOURCE_AUDITED | Exact pinned source declarations and selected proof files were opened and cross-referenced. This is not a local build or an independent proof. |

| Claim ID | Claim | Status | Evidence boundary |
|---|---|---|---|
| FLT-SOURCE-001 | The exponent reduction and Frey-package construction are documented against immutable external source files. | SOURCE_AUDITED | S1 and S2 source-audited; S3 partially audited. The p ≥ 17 dependency graph and S4–S6 remain open. |

The detailed record is [proof_audit/STAGE_01_03_AUDIT.md](proof_audit/STAGE_01_03_AUDIT.md).

### Machine-readable stage boundary

The six-stage status is maintained in [data/audit-status.json](data/audit-status.json). It deliberately separates local kernel verification from external source inspection and proof-path navigation.


## S4–S6 audit evidence

The declaration-level record is [proof_audit/STAGE_04_06_AUDIT.md](proof_audit/STAGE_04_06_AUDIT.md). It records the exact trace-based modularity predicate, the restricted 3–5 lifting conditions, both level-removal paths, the valuation identity used for odd-prime local reduction, and the level-two cusp-form contradiction.

S4 and S5 remain partial because the transitive lifting dependencies and primary-paper comparisons are not complete. S6 is source-audited at the static declaration/proof level. None of these statuses represents a local rebuild of the external FLT project.
