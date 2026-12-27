# Current status

**Snapshot: 27 December 2026**

Fermat's Last Theorem is established in the literature. This repository audits the published proof and maintains a separate local statement-verification record; it does not claim a new proof.

## External Lean formalization

- Repository: https://github.com/anthropics/fermats-last-theorem
- Pinned commit: 6e837e75355538c7f80bab5b956861e86c4eacc2
- Lean: leanprover/lean4:v4.33.1
- Mathlib: db584cd6d46c92f209a44c0f1c829460d327499d
- Main declaration: fermat_last_theorem

An external MIT verification record reports successful checks of three equivalent statement forms. This repository has not rerun the external build, Comparator or independent-kernel sequence.

## Local stage status

| Stage | Status | Evidence boundary |
|---|---|---|
| S1 — target and exponent reduction | SOURCE_AUDITED | Exact target, exponent 3/4 branches and prime-exponent hand-off inspected. |
| S2 — Frey package | SOURCE_AUDITED | Package normalization, integral model, discriminant, c4 and semistability predicate inspected. |
| S3 — residual irreducibility | PARTIALLY_SOURCE_AUDITED | p=5 quadratic-field descent and p=7,11,13 regular-prime/PID proof bodies inspected; full p≥17 graph, p=2 transitive chain and literature comparison remain open. |
| S4 — modularity | PARTIALLY_SOURCE_AUDITED | Trace predicates, restricted lifting interfaces and 3–5 switch inspected; transitive lifting imports and literature comparison remain open. |
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.79 cover q-expansion/Hecke/PhiGen, geometric/JZero, Abel–Jacobi, valuation/residue, Tate, Hahn-series, modular-polynomial/Frobenius, constant-field/Pic0, local charts and cell-dissection. §6.78 audits raw reciprocity sign composition, Riemann pairing, lattice determinant and hypothesis boundary. §6.79 maps the component-group lattice determinant/cardinality chain through Gram-map injectivity, explicit dual basis, PID/Smith-normal-form quotient cardinality, determinant/transpose and the Kirchhoff rank-one update; the Mathlib record now has 106 exact file pins at the upstream manifest commit. The source-level chain is mapped, but no external Lean 4.33.1 replay was performed. Overlap, smooth/Henselian, associated-prime, Hartogs, generic-image, regular-local/fppf, Chebotarev/Eisenstein/Ribet, Frobenius/abq and full replay remain open. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact theorem, index-three calculation, norm to weight six and Mathlib rank-zero input inspected. |

Detailed records: [S1–S3](proof_audit/STAGE_01_03_AUDIT.md), [S4–S6](proof_audit/STAGE_04_06_AUDIT.md), [pinned sources](references/PINNED_SOURCES.md), [machine-readable status](data/audit-status.json).

## Local verification

- Local Lean 4.37.1 / Mathlib v4.37.1 checks the statement bridge only.
- The local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- Last verified green baseline before §6.79: `2d876a9a5a1846ea75ec6201fdddfc37cafb15b4`, Actions run [52135297528](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52135297528) succeeded on this exact HEAD. It validates the repository's registry/tests and local statement bridge, not the external upstream Lean 4.33.1 replay.
- Local CI does not download or rebuild the external FLT proof.

## Remaining acceptance gates

1. Complete S3's p≥17 and exceptional-prime dependency graph.
2. Trace both S4 lifting proofs through their deformation, Hecke/Galois and patching imports; compare exact hypotheses with primary sources.
3. Complete the raw path-integral reciprocity boundary/edge/jump/residue/cycle dependency chain; finish the remaining Frobenius/decomposition and both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy branches; compare Chebotarev/Eisenstein and Ribet hypotheses with primary sources and the Néron-model lemmas. Full upstream Lean replay remains a separate acceptance gate.
4. Write the complete classical reconstruction with every hypothesis and reference.
5. Run final clean-checkout CI and review citations, licensing, metadata and claims.

The external source reports resource requirements well beyond an ordinary hosted runner. Those are upstream-reported observations, not measurements made here. No independent RFT-SIRM proof of FLT is claimed.

- Current source inventory: 2,432 external FLT source pins, 2,323 S5 paths, and 106 Mathlib file pins at `db584cd6d46c92f209a44c0f1c829460d327499d`; the three counts are separate inventories.
- Last verified green baseline before §6.77: `5c1b146ba2d5d04fdb158be87e405b1303515911`, Actions run [52133708982](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52133708982) succeeded on that exact HEAD. The immediately preceding §6.76 HEAD `eea1dc56e5afb6bb181b755acb94dcea9284ad4a` had run [52134112995](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52134112995) still in progress at the latest check; neither run replays the external upstream Lean 4.33.1 project.
