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
- Declaration-level source map: records the upstream theorem route and source-reported entry points; the full elaborated-type audit remains open.
- Upstream provenance includes the regular-prime formalization used for p = 7, 11, 13.
- Classical reconstruction: outline only; not complete.
- Local Lean statement bridge: kernel-checked locally; it proves only equivalence of formulations, not FLT.
- Local Lean toolchain: Lean 4.37.1; Mathlib v4.37.1 at the pinned commit.
- Local axiom audit: RFTFermat.positiveNat_iff_target reports [propext].
- Verified CI baseline for this status snapshot: [run 52070958921](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52070958921) passed on commit `7864dcfad1fbf9ae6e4f5c708885b7f12553bead` (Python 3.11 and 3.13: 16 tests each; Lean build: 2,887 jobs; local axiom output: `[propext]`).
- Independent full proof of FLT by this repository: not claimed.

## 5. Resource boundary

The external README reports a from-scratch build of 60,475 modules and 13,499,329 lines. It reports a peak memory use of approximately 153 GB for the build and approximately 230 GB for the Comparator sequence. Those figures are upstream-reported resource observations, not measurements made by this repository.

The ordinary GitHub-hosted CI checks this repository's small local Lean target, documentation, source-pin registry and tests. It does not download or rebuild the full external proof tree.

## 6. Next acceptance gate

Complete the declaration-level audit of exponent reduction, Frey-package construction and residual irreducibility. The exact entry points are collected in proof_audit/DECLARATION_MAP.md; the next-session handoff is docs/NEXT_SESSION.md.


## S1–S3 source audit

Detailed record: [proof_audit/STAGE_01_03_AUDIT.md](proof_audit/STAGE_01_03_AUDIT.md).

- **S1 complete at source-inspection level:** theorem type, Mathlib divisor reduction, exponent 3 and 4 exceptions, and p ≥ 5 hand-off were inspected.
- **S2 complete at source-inspection level:** Frey package fields, constructor normalization, Weierstrass models, discriminant, c₄ and the exact semistability predicate were inspected.
- **S3 partially audited:** F_p irreducibility predicate, cofixed-line conversion, special a mod 8 branch and small-prime exceptions were inspected. The 1,451-line p ≥ 17 proof and its imported dependency graph remain open.
- File-level hashes for the opened external Lean and Mathlib files are recorded in data/source-pins.json and references/PINNED_SOURCES.md.

This is source inspection, not a local rebuild of the external proof and not a new proof of FLT.

## S1–S3 source-audit progress

Detailed record: [proof_audit/STAGE_01_03_AUDIT.md](proof_audit/STAGE_01_03_AUDIT.md).

- **S1 source-audited:** exact theorem type, Mathlib divisor reduction, separate exponent-three/four branches, and the p ≥ 5 hand-off.
- **S2 source-audited:** Frey package fields, constructor normalization, integral Weierstrass model, discriminant, c₄ and exact semistability predicate.
- **S3 partially source-audited:** irreducibility predicate, cofixed-line conversion, special a mod 8 branch and small-prime dispatch. The 1,451-line p ≥ 17 proof and its complete dependency graph remain open.

These statuses describe static source inspection. They do not mean the external formalization was rebuilt locally.


## S3 large-prime proof inventory

A mechanical identifier inventory has been extracted from the pinned 1,451-line source file [P2M/Sol/S_FreyPackage_frey_no_cofixed_large.lean](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/P2M/Sol/S_FreyPackage_frey_no_cofixed_large.lean). The local navigation record is [S3_LARGE_PRIME_CALL_INVENTORY.md](proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md). It is explicitly an extracted call inventory, not a completed audit of the imported theorem types or proofs. S3 remains partial.


## Machine-readable six-stage status

The authoritative stage-by-stage evidence boundary is stored in [data/audit-status.json](data/audit-status.json). S1/S2 are source-audited, S3 is partial, and S4–S6 remain source maps pending declaration-level review.
