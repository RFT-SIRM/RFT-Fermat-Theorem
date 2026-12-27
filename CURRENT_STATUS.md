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
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.78 cover q-expansion/Hecke/PhiGen, geometric/JZero, Abel–Jacobi, valuation/residue, Tate, Hahn-series, modular-polynomial/Frobenius, constant-field/Pic0, local charts and cell-dissection. §§6.75–6.77 close the paired-cell-family finite-ramification source imports; §6.76 pins raw reciprocity boundary/jump/residue/cycle dependencies; §6.78 audits the actual sign composition, Riemann pairing, lattice determinant argument and explicit hypothesis boundary. No sign inconsistency was identified in the inspected chain, and no `sorry`/`admit`/local `axiom`/`unsafe` token was found in the 14 scanned solution files. The 2,389-line raw proof remains conditionally stated, un-replayed in upstream Lean 4.33.1, and dependent on `hF` and the stated geometric hypotheses. Remaining Mathlib PID/free-module, overlap, smooth/Henselian, associated-prime, Hartogs, generic-image, regular-local and fppf descent obligations, plus Chebotarev/Eisenstein/Ribet, Frobenius/abq and full replay remain open. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact theorem, index-three calculation, norm to weight six and Mathlib rank-zero input inspected. |

Detailed records: [S1–S3](proof_audit/STAGE_01_03_AUDIT.md), [S4–S6](proof_audit/STAGE_04_06_AUDIT.md), [pinned sources](references/PINNED_SOURCES.md), [machine-readable status](data/audit-status.json).

## Local verification

- Local Lean 4.37.1 / Mathlib v4.37.1 checks the statement bridge only.
- The local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- Last verified green baseline: `2350543248b6ef85dfa918e0e03843b3fde60add`, Actions run [52134678575](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52134678575) succeeded on this exact SHA. It verifies the repository integrity/test workflow and local statement bridge, not the external upstream Lean 4.33.1 replay.
- Local CI does not download or rebuild the external FLT proof.

## Remaining acceptance gates

1. Complete S3's p≥17 and exceptional-prime dependency graph.
2. Trace both S4 lifting proofs through their deformation, Hecke/Galois and patching imports; compare exact hypotheses with primary sources.
3. Complete the raw path-integral reciprocity boundary/edge/jump/residue/cycle dependency chain; finish the remaining Frobenius/decomposition and both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy branches; compare Chebotarev/Eisenstein and Ribet hypotheses with primary sources and the Néron-model lemmas. Full upstream Lean replay remains a separate acceptance gate.
4. Write the complete classical reconstruction with every hypothesis and reference.
5. Run final clean-checkout CI and review citations, licensing, metadata and claims.

The external source reports resource requirements well beyond an ordinary hosted runner. Those are upstream-reported observations, not measurements made here. No independent RFT-SIRM proof of FLT is claimed.

- Current source inventory: 2,432 immutable source pins and 2,323 S5 paths; these are separate inventories.
- Last verified green baseline before §6.77: `5c1b146ba2d5d04fdb158be87e405b1303515911`, Actions run [52133708982](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52133708982) succeeded on that exact HEAD. The immediately preceding §6.76 HEAD `eea1dc56e5afb6bb181b755acb94dcea9284ad4a` had run [52134112995](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52134112995) still in progress at the latest check; neither run replays the external upstream Lean 4.33.1 project.
