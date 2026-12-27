# Current status

**Snapshot: 27 December 2026**

This is a dated research snapshot. Update it only when the underlying source revision or local evidence changes.

## 1. Mathematical status

Fermat's Last Theorem is an established theorem. The classical proof route is due to the work of Frey, Serre, Ribet, Wiles and Taylor–Wiles. The primary papers are listed in references/PRIMARY_SOURCES.md.

## 2. External Lean formalization

A complete Lean 4 formalization is published at:

- Repository: https://github.com/anthropics/fermats-last-theorem
- Pinned commit: 6e837e75355538c7f80bab5b956861e86c4eacc2
- Lean: leanprover/lean4:v4.33.1
- Mathlib: db584cd6d46c92f209a44c0f1c829460d327499d
- Main declaration: fermat_last_theorem
- Final bridge target: Mathlib's FermatLastTheorem

The external source reports zero sorry declarations in its proof package and an axiom boundary consisting of Lean's three standard axioms: propext, Classical.choice and Quot.sound.

## 3. Independent verification record

Andrew V. Sutherland's MIT verification page, last updated 14 December 2026, reports that the pinned commit was checked in three theorem forms: integers, positive naturals and Mathlib's own FLT statement. It reports successful builds and successful checker runs, including Lean-kernel replay, Comparator and independent checker tooling.

This is an external verification record. RFT-Fermat-Theorem has not rerun those resource-intensive checks.

## 4. Local RFT-Fermat-Theorem status

- Repository foundation and source pins: established.
- Exact mathematical target: recorded.
- External six-stage proof spine: mapped from the pinned source documentation.
- Full theorem-by-theorem dependency audit: in progress.
- Classical reconstruction: outline only; not complete.
- Local Lean statement bridge: implemented as a statement-level result, not as a proof of FLT.
- Local Lean build and CI: pending first workflow result.
- Independent full proof of FLT by this repository: not claimed.

## 5. Resource boundary

The external README reports a from-scratch build of 60,475 modules and 13,499,329 lines. It reports a peak memory use of approximately 153 GB for the build and approximately 230 GB for the Comparator sequence. Those figures are upstream-reported resource observations, not measurements made by this repository.

The ordinary GitHub-hosted CI therefore checks this repository's small local Lean target, documentation, source-pin registry and tests. It does not download or rebuild the full external proof tree.

## 6. Next acceptance gate

Complete a source-level map of the external theorem dependency graph, verify the exact hypotheses used in each of the six proof stages, and record any difference between the natural-language proof map and the elaborated Lean statements. See ROADMAP.md.
