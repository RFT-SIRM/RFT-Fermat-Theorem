# Current status

**Snapshot: 28 December 2026**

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
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.118 cover Hecke/Abel–Jacobi, Cech/Leray/Proj, constant-field genus/Riemann–Roch, period-lattice torsion, Henselian finite-part decomposition, regular-local/Cohen–Macaulay depth and height, Neron chart-overlap, affine Hartogs, generic-graph/stalk/fromSpecStalk, relative-group-law image/closed-immersion, selected fppf action/kernel-pair quotient, commutative section sheaf, Amitsur section-existence and faithfully-flat cocycle descent support. §§6.103–6.105 add Mathlib/source pins; §6.106 closes Hartogs/rational-map imports; §6.107 adds 21 generic-image/stalk pins; §6.108 adds eight group-image pins; §6.109 adds ten Cohen–Macaulay/depth/height pins; §6.110 adds 77 action-quotient pins; §6.111 adds five small-fppf site/sheaf pins; §6.112 adds 17 Amitsur section-descent pins; §6.113 adds 20 DescentCofaces cocycle/coboundary pins; §6.114 adds six tensor/graded-algebra pins; §6.115 adds four graded-subalgebra/Proj pins; §6.116 adds four Proj pullback/homogeneous-localization pins; §6.117 adds five module-ProjPresentation/base-change pins; §6.118 adds 16 canonical-map/Proj composition pins. Seven remaining direct theorem imports of the geometric root and full relative-group-law open-overlap/cocycle gluing, general fppf descent, deeper Mathlib foundations, special-fibre, reduction/Frobenius/abq, literature and external Lean replay remain open. All four custom definitions used by the selected geometric root solution are now pinned. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact theorem, index-three calculation, norm to weight six and Mathlib rank-zero input inspected. |

Detailed records: [S1–S3](proof_audit/STAGE_01_03_AUDIT.md), [S4–S6](proof_audit/STAGE_04_06_AUDIT.md), [pinned sources](references/PINNED_SOURCES.md), [machine-readable status](data/audit-status.json).

## Local verification

- Local Lean 4.37.1 / Mathlib v4.37.1 checks the statement bridge only.
- The local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- Last verified green baseline before §6.118: `f62bb19a76ed74c2d5673eef860364356f4a2ecb`, Actions run [52263715233](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52263715233) completed successfully on that exact SHA. This validates registry consistency, repository tests and the local statement bridge; it does not replay the external Lean 4.33.1 project.
- Local CI does not download or rebuild the external FLT proof.

## Remaining acceptance gates

1. Complete S3's p≥17 and exceptional-prime dependency graph.
2. Trace both S4 lifting proofs through their deformation, Hecke/Galois and patching imports; compare exact hypotheses with primary sources.
3. Complete the raw path-integral reciprocity boundary/edge/jump/residue/cycle dependency chain; finish the remaining Frobenius/decomposition and both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy branches; compare Chebotarev/Eisenstein and Ribet hypotheses with primary sources and the Néron-model lemmas. Full upstream Lean replay remains a separate acceptance gate.
4. Write the complete classical reconstruction with every hypothesis and reference.
5. Run final clean-checkout CI and review citations, licensing, metadata and claims.

The external source reports resource requirements well beyond an ordinary hosted runner. Those are upstream-reported observations, not measurements made here. No independent RFT-SIRM proof of FLT is claimed.

- Current source inventory after §6.118: 3,033 external FLT source pins, 2,924 S5 paths and 108 Mathlib file pins.
- Historical CI records before earlier audit slices:
- Last verified green baseline before §6.77: `5c1b146ba2d5d04fdb158be87e405b1303515911`, Actions run [52133708982](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52133708982) succeeded on that exact HEAD. The immediately preceding §6.76 HEAD `eea1dc56e5afb6bb181b755acb94dcea9284ad4a` had run [52134112995](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52134112995) still in progress at the latest check; neither run replays the external upstream Lean 4.33.1 project.

- Last verified green CI baseline before §§6.79–6.80: `2d876a9a5a1846ea75ec6201fdddfc37cafb15b4`, Actions run [52135297528](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52135297528) succeeded on this exact HEAD. The §6.79 commit run [52137245183](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52137245183) was still in progress at the latest check. Neither is the external Lean 4.33.1 replay.
- Last verified green baseline before §6.81: `1dd13f72dd804f44f10d52465640c92809271020`, Actions run [52137245183](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52137245183) succeeded on this exact SHA; this validates local registry/tests and statement bridge, not the external Lean 4.33.1 replay.
- Last verified green baseline before §§6.81–6.82: `1dd13f72dd804f44f10d52465640c92809271020`, Actions run [52137245183](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52137245183) succeeded on that exact SHA; this is local CI/statement-bridge validation, not external Lean 4.33.1 replay.
- Last verified green baseline before §§6.81–6.83: `1dd13f72dd804f44f10d52465640c92809271020`, Actions run [52137245183](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52137245183) succeeded on this exact SHA; local CI/statement-bridge validation is distinct from external Lean 4.33.1 replay.