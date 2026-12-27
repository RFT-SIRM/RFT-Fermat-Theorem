# Roadmap

Work proceeds through acceptance-gated stages. Do not promote a stage because a document or file exists; promote it only when its stated gate has passed.

## R0 — Research foundation

**COMPLETE — LOCAL FOUNDATION AND BASELINE CI PASSED**

| Deliverable | Status |
|---|---|
| Exact FLT target and domain conventions | COMPLETE |
| External Lean source and Mathlib revisions pinned | COMPLETE |
| Primary bibliography and license boundary | COMPLETE |
| Claims registry and integrity checks | COMPLETE |
| Local Lean target bridge | COMPLETE; kernel checked |
| First CI run | PASSED — Python 3.11/3.13, Lean build, axiom audit |

## R1 — External formalization audit

**IN PROGRESS**

| Session | Task | Acceptance gate |
|---|---|---|
| S1 | Inspect the exact target declaration and final bridge file | Elaborated target types recorded |
| S2 | Map the top-level reduction and Frey package construction | Exact hypotheses and declarations recorded |
| S3 | Audit residual irreducibility and the exceptional prime ranges | Each prime range and fallback proof identified |
| S4 | Audit modularity and the 3–5 switch | Restricted modularity statements and dependencies recorded |
| S5 | Audit level lowering and the level-two cusp-form contradiction | Exact level and local conditions recorded |
| S6 | Inspect source tree, imports and axiom boundary | Reproducible static audit record complete |
| S7 | Compare the external proof map with the primary papers | Differences and scope limitations documented |

The full external build and checker run are not acceptance gates for ordinary CI. Their resource requirements are beyond standard hosted runners and must be assessed separately.

## R2 — Classical reconstruction

**NOT STARTED**

1. Reconstruct exponent reduction.
2. Derive and normalize the Frey package from a hypothetical counterexample.
3. Verify the discriminant, conductor and semistability conditions used.
4. Reconstruct the irreducibility argument with all prime cases.
5. Reconstruct the precise modularity and residual modularity steps.
6. Reconstruct level lowering to level two and the final contradiction.

Acceptance requires a complete chain with exact hypotheses and references. A theorem name or informal summary is insufficient.

## R3 — Local Lean verification

**LOCAL STATEMENT BRIDGE COMPLETE; FURTHER FORMAL WORK OPEN**

- Build the exact target and positive/nonzero bridge — COMPLETE.
- Record local axiom output — [propext].
- Add independently authored lemmas only when their statements and assumptions are clear.
- Keep every local result separate from the external FLT theorem.

## R4 — Independent verification and release readiness

**NOT STARTED**

- Freeze source pins and generated evidence.
- Re-run the local workflow from a clean checkout.
- Audit all links, metadata, licensing and claims.
- Publish a pre-release only when the local checks pass and all external/local boundaries are explicit.

## R5 — Further research

Any new number-theoretic contribution must begin with an exact proposition, literature comparison and dependency audit. No result is promoted from analogy or numerical evidence alone.


## Verified local baseline — 27 December 2026

[GitHub Actions run 52065505171](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52065505171) passed on commit `6a5c252302f43c586bf27d3ae22b3af687befbdc`: Python 3.11, Python 3.13, the Lean 4.37.1 / Mathlib v4.37.1 local target build, and the axiom audit. The external full FLT proof was not rebuilt by this workflow.


## S1–S3 source-audit progress

- [x] S1: exact target, divisor reduction, exponent 3/4 branches and prime-exponent hand-off inspected.
- [x] S2: Frey package normalization, integral model, Δ, c₄ and semistability criterion inspected.
- [ ] S3: complete the p ≥ 17 cofixed-line dependency audit. The representation definition, fixed/cofixed reduction, special mod-8 branch and small-prime cases have been inspected; the large-prime proof's complete imported dependency graph remains open.

See [proof_audit/STAGE_01_03_AUDIT.md](proof_audit/STAGE_01_03_AUDIT.md) and [references/PINNED_SOURCES.md](references/PINNED_SOURCES.md).

## S4–S6 declaration-level audit

The upstream proof-path is mapped in [proof_audit/STAGE_04_06_SOURCE_MAP.md](proof_audit/STAGE_04_06_SOURCE_MAP.md). This is a navigation map, not a completed audit. Acceptance requires opening each theorem declaration and proof file, recording its complete hypotheses and output type, and pinning the file blob SHA. Only then may S4, S5 or S6 be marked SOURCE_AUDITED.
