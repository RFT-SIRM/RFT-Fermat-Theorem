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
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.77 cover q-expansion/Hecke/PhiGen, geometric/JZero foundations, Abel–Jacobi, place valuation/residue, Tate, Hahn-series ramification, modular-polynomial/Frobenius, constant-field/Pic0, local complex charts, path periods and cell-dissection topology. §§6.72–6.75 close the selected cell-dissection/paired-cell geometry support at direct source-header level; §6.76 records the raw reciprocity boundary/jump/residue/cycle imports; §6.77 adds the exact `hasPrincipalDivisors_of_transcendental` pair omitted from the §6.75 set, closing its finite ramification-sum import. The 2,389-line raw reciprocity proof still needs statement/assumption/sign-convention audit and upstream Lean replay. Full external Lean replay and Chebotarev/Eisenstein/Ribet/abq/Frobenius gates remain open. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact theorem, index-three calculation, norm to weight six and Mathlib rank-zero input inspected. |

Detailed records: [S1–S3](proof_audit/STAGE_01_03_AUDIT.md), [S4–S6](proof_audit/STAGE_04_06_AUDIT.md), [pinned sources](references/PINNED_SOURCES.md), [machine-readable status](data/audit-status.json).

## Local verification

- Local Lean 4.37.1 / Mathlib v4.37.1 checks the statement bridge only.
- The local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- Last verified green baseline: `53ef8041725e01bad7b20ea85d6199821e8c49c0`, Actions run [52132346639](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52132346639) succeeded on this exact SHA. The immediately preceding §6.75 run on `5c1b146ba2d5d04fdb158be87e405b1303515911` is [52133708982](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52133708982) and was still in progress at the latest check.
- Local CI does not download or rebuild the external FLT proof.

## Remaining acceptance gates

1. Complete S3's p≥17 and exceptional-prime dependency graph.
2. Trace both S4 lifting proofs through their deformation, Hecke/Galois and patching imports; compare exact hypotheses with primary sources.
3. Complete the raw path-integral reciprocity boundary/edge/jump/residue/cycle dependency chain; finish the remaining Frobenius/decomposition and both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy branches; compare Chebotarev/Eisenstein and Ribet hypotheses with primary sources and the Néron-model lemmas. Full upstream Lean replay remains a separate acceptance gate.
4. Write the complete classical reconstruction with every hypothesis and reference.
5. Run final clean-checkout CI and review citations, licensing, metadata and claims.

The external source reports resource requirements well beyond an ordinary hosted runner. Those are upstream-reported observations, not measurements made here. No independent RFT-SIRM proof of FLT is claimed.

- Current source inventory: 2,432 pins in the pinned external-source file list and 2,323 paths in the S5 stage map; these are separate inventories.
- Last verified green baseline before §6.77: `5c1b146ba2d5d04fdb158be87e405b1303515911`, Actions run [52133708982](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52133708982) succeeded on that exact HEAD. The immediately preceding §6.76 HEAD `eea1dc56e5afb6bb181b755acb94dcea9284ad4a` had run [52134112995](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52134112995) still in progress at the latest check; neither run replays the external upstream Lean 4.33.1 project.