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
| Baseline Python and Lean CI | PASSED on the recorded baseline |

## R1 — External formalization audit

**IN PROGRESS**

| Stage | Task | Current status | Remaining acceptance gate |
|---|---|---|---|
| S1 | Target and exponent reduction | SOURCE_AUDITED | Reopen only if source pins change. |
| S2 | Frey package and semistable integral model | SOURCE_AUDITED | Keep conductor/modularity claims in their later stages. |
| S3 | Residual irreducibility | PARTIALLY_SOURCE_AUDITED | Finish p≥17 Mazur/Eisenstein imports and the p=2 valuation/critical-centre chain; complete the literature/hypothesis comparison for p=5 and p=7/11/13. |
| S4 | Semistable modularity | PARTIALLY_SOURCE_AUDITED | Trace restricted lifting proofs through patching/deformation imports; compare with primary-paper hypotheses. |
| S5 | Level lowering | PARTIALLY_SOURCE_AUDITED | Finish AtPNewLowering and bad-prime newform dependencies; compare with Ribet's hypotheses. |
| S6 | Level-two cusp-form contradiction | SOURCE_AUDITED | Exact theorem, index-three calculation and weight-six norm argument inspected. |
| S7 | Primary-literature comparison | NOT_STARTED | Compare restricted formal statements with Wiles/Taylor–Wiles, Ribet and residual modularity sources. |

The detailed stage evidence is in [STAGE_01_03_AUDIT.md](proof_audit/STAGE_01_03_AUDIT.md), [STAGE_04_06_AUDIT.md](proof_audit/STAGE_04_06_AUDIT.md), and [data/audit-status.json](data/audit-status.json).

The full external build and checker run are not acceptance gates for ordinary CI. Their resource requirements exceed standard hosted runners and must be assessed separately.

## R2 — Classical reconstruction

**NOT STARTED**

1. Reconstruct exponent reduction with no omitted even or small-prime cases.
2. Derive and normalize the Frey package from a hypothetical counterexample.
3. Verify the discriminant, conductor and semistability conditions used.
4. Reconstruct residual irreducibility for each prime range.
5. State precisely the restricted modularity theorem used and its hypotheses.
6. Reconstruct level lowering to level two and the final contradiction.

Acceptance requires a complete chain with exact hypotheses and references. A theorem name or informal summary is insufficient.

## R3 — Local Lean verification

**LOCAL STATEMENT BRIDGE COMPLETE; FURTHER FORMAL WORK OPEN**

- Build the exact target and positive/nonzero bridge — COMPLETE.
- Record local axiom output — [propext].
- Add independently authored lemmas only when their statements and assumptions are precise.
- Keep every local result separate from the external FLT theorem.

## R4 — Independent verification and release readiness

**NOT STARTED**

- Freeze source pins and generated evidence.
- Re-run the local workflow from a clean checkout.
- Audit all links, metadata, licensing and claims.
- Publish a pre-release only when local checks pass and external/local boundaries are explicit.

## R5 — Further research

Any new number-theoretic contribution must begin with an exact proposition, literature comparison and dependency audit. No result is promoted from analogy or numerical evidence alone.

## Verified local baseline — 27 December 2026

[GitHub Actions run 52072233845](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52072233845) passed on commit 833c237dd0a0c43cb1f8e80956cb2acf0b702d53. It is the latest confirmed green baseline before the current source-audit commits. New commits must be assessed against their own exact HEAD. The external full FLT proof was not rebuilt by this workflow.
