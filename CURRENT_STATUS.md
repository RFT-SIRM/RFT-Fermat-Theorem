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
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.42 cover q-expansion/Hecke/PhiGen, geometric/JZero foundations, complex-place point identification and both Abel–Jacobi directions. Section 6.36 adds nine theorem/proof pairs and two definitions (20 pins); §6.37 adds 13 pairs and one definition (27 pins); §6.38 adds 14 pairs and two definitions (30 pins); §6.39 adds three analytic pairs (six pins); §6.40 adds ten converse pairs (20 pins); §6.41 adds 12 direct converse pairs (24 pins); §6.42 adds 13 theorem/proof pairs and two definitions (28 pins) for canonical-divisor, differential, Riemann–Roch, realization-growth and Petersson-multiplier support. Its next recursive layer comprises 17 theorem imports and four definitions. Hecke divisor action, prime-level norm/finiteness, constant-field, Frobenius, abq-fibre/degeneracy, Chebotarev/Eisenstein/Ribet and full replay remain open. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact theorem, index-three calculation, norm to weight six and Mathlib rank-zero input inspected. |

Detailed records: [S1–S3](proof_audit/STAGE_01_03_AUDIT.md), [S4–S6](proof_audit/STAGE_04_06_AUDIT.md), [pinned sources](references/PINNED_SOURCES.md), [machine-readable status](data/audit-status.json).

## Local verification

- Local Lean 4.37.1 / Mathlib v4.37.1 checks the statement bridge only.
- The local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- The last verified green `main` baseline entering the source-pin integrity repair is commit `c8a50ac30e27c0630bf5202e5d9b0a42fc265f58`, verified by [Actions run 52119825637](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52119825637). Commit `62011a362ccf176c1ddccbad6351f1359cd685c5` passed the Lean bridge but its registry checks detected three incorrect upstream blob SHAs and one truncated SHA in the historical reference index; this maintenance commit corrects those source identifiers before further proof-audit work.
- Local CI does not download or rebuild the external FLT proof.

## Remaining acceptance gates

1. Complete S3's p≥17 and exceptional-prime dependency graph.
2. Trace both S4 lifting proofs through their deformation, Hecke/Galois and patching imports; compare exact hypotheses with primary sources.
3. Close the Igusa generic-fibre curve-model/Galois compatibility proof and its q-expansion/function-field inputs; then trace JZero Hecke/period-lattice and constant-field divisor/place, Laurent/Kähler and Frobenius-separability trees. Finish the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy, Riemann–Roch/Place/valuation and Chebotarev/Eisenstein dependencies; compare exact hypotheses with Ribet Theorem 6.1 and the Neron-model lemmas. Full upstream Lean replay remains a separate acceptance gate.
4. Write the complete classical reconstruction with every hypothesis and reference.
5. Run final clean-checkout CI and review citations, licensing, metadata and claims.

The external source reports resource requirements well beyond an ordinary hosted runner. Those are upstream-reported observations, not measurements made here. No independent RFT-SIRM proof of FLT is claimed.
