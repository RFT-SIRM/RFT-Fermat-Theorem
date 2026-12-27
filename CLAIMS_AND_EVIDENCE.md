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
| FLT-LOCAL-001 | The positive-natural target is equivalent to Mathlib's nonzero-natural FLT statement. | OPEN | Local Lean source is present; status becomes LEAN_CHECKED_LOCAL only after the local kernel build is observed. |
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
