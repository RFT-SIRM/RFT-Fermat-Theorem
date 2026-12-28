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
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.127 cover source-audited Hecke/Abel–Jacobi, Cech/Leray/Proj, genus/Riemann–Roch, Henselian/regular-local, Hartogs/stalk, relative-group-law image, selected fppf quotient/sheaf, faithfully-flat cocycle descent, Néron chart/transition/group-law gluing, and the inertia-invariant/fixed-field point identification. §§6.113–6.124 close the selected geometric descent source-import graph. §§6.125–6.127 review the Néron chart/group-law glue, inertia-invariant point construction and DVR of the inertia-fixed valuation subring at exact upstream SHAs. The selected custom dependencies match the registry; §6.127 adds seven proof-critical Mathlib file pins at the fixed Mathlib snapshot. The reviewed selected custom proof bodies contain no `sorry`, `admit`, `axiom` or `unsafe` token. These are source-body audits, not external Lean replay. Other fppf/descent branches, remaining chart-data and model-specific hypotheses, deeper transitive Mathlib foundations, special-fibre, Frobenius/abq, literature comparison and external Lean replay remain open. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact theorem, index-three calculation, norm to weight six and Mathlib rank-zero input inspected. |

Detailed records: [S1–S3](proof_audit/STAGE_01_03_AUDIT.md), [S4–S6](proof_audit/STAGE_04_06_AUDIT.md), [pinned sources](references/PINNED_SOURCES.md), [machine-readable status](data/audit-status.json).

## Local verification

- Local Lean 4.37.1 / Mathlib v4.37.1 checks the statement bridge only.
- The local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- Last verified green CI on `main` before §6.127: `681715d173d9c1e15a6e39b76813c3c1137a36e1`, Actions run [52277333215](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52277333215) completed successfully on that exact SHA. This validates registry consistency, repository tests and the local statement bridge; it does not replay the external Lean 4.33.1 project.
- Local CI does not download or rebuild the external FLT proof.

## Remaining acceptance gates

1. Complete S3's p≥17 and exceptional-prime dependency graph.
2. Trace both S4 lifting proofs through their deformation, Hecke/Galois and patching imports; compare exact hypotheses with primary sources.
3. Complete the raw path-integral reciprocity boundary/edge/jump/residue/cycle dependency chain; finish the remaining Frobenius/decomposition and both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy branches; compare Chebotarev/Eisenstein and Ribet hypotheses with primary sources and the Néron-model lemmas. Full upstream Lean replay remains a separate acceptance gate.
4. Write the complete classical reconstruction with every hypothesis and reference.
5. Run final clean-checkout CI and review citations, licensing, metadata and claims.

The external source reports resource requirements well beyond an ordinary hosted runner. Those are upstream-reported observations, not measurements made here. No independent RFT-SIRM proof of FLT is claimed.

- Current source inventory after §§6.123–6.127: 3,184 external FLT source pins, 2,902 unique S5 source paths and 115 Mathlib file pins. §6.127 adds seven Mathlib pins; §§6.125–6.126 required no new pins.
- Historical CI records before earlier audit slices:
- Last verified green baseline before §6.77: `5c1b146ba2d5d04fdb158be87e405b1303515911`, Actions run [52133708982](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52133708982) succeeded on that exact HEAD. The immediately preceding §6.76 HEAD `eea1dc56e5afb6bb181b755acb94dcea9284ad4a` had run [52134112995](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52134112995) still in progress at the latest check; neither run replays the external upstream Lean 4.33.1 project.

- Last verified green CI baseline before §§6.79–6.80: `2d876a9a5a1846ea75ec6201fdddfc37cafb15b4`, Actions run [52135297528](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52135297528) succeeded on this exact HEAD. The §6.79 commit run [52137245183](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52137245183) was still in progress at the latest check. Neither is the external Lean 4.33.1 replay.
- Last verified green baseline before §6.81: `1dd13f72dd804f44f10d52465640c92809271020`, Actions run [52137245183](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52137245183) succeeded on this exact SHA; this validates local registry/tests and statement bridge, not the external Lean 4.33.1 replay.
- Last verified green baseline before §§6.81–6.82: `1dd13f72dd804f44f10d52465640c92809271020`, Actions run [52137245183](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52137245183) succeeded on that exact SHA; this is local CI/statement-bridge validation, not external Lean 4.33.1 replay.
- Last verified green baseline before §§6.81–6.83: `1dd13f72dd804f44f10d52465640c92809271020`, Actions run [52137245183](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52137245183) succeeded on this exact SHA; local CI/statement-bridge validation is distinct from external Lean 4.33.1 replay.

## Current S5 state after §6.128 — 28 December 2026

The selected `schemeHomOverComp_frob_eq_of_dualNumber` source boundary now has exact pins for its four missing direct theorem/solution dependencies, the Picard norm-module dual-number criterion's seven theorem/solution helpers and four supporting definitions. This adds **26** exact external FLT pins: **3,210** total FLT pins, **2,928** unique S5 source paths and **115** Mathlib file pins. The outer target's selected direct custom imports now resolve to the registry. The Picard/norm-module helper layer still has eleven lower theorem imports to audit; they are recorded explicitly in `data/audit-status.json` and `docs/NEXT_SESSION.md`. This is not full transitive closure and not the external Lean 4.33.1 replay. S5 remains `PARTIALLY_SOURCE_AUDITED`.


## Current S5 state after §6.129 — 28 December 2026

The §6.128 Frobenius/dual-number target's Picard norm-module support graph is now closed at the custom theorem/definition source level. §6.129 pins **16 theorem/solution pairs (32 files)**: the eleven previously open direct theorem imports, four additional theorem pairs exposed by their solutions, and the final projective square-zero base-change pair. These add **32** external FLT pins: **3,242** total FLT pins, **2,960** unique S5 source paths and **115** Mathlib file pins. The direct custom theorem/definition imports of the selected support pairs resolve to the registry. This does not discharge the outer theorem's explicit hypotheses, prove all broader S5 obligations, or constitute the external Lean 4.33.1 replay. S5 remains `PARTIALLY_SOURCE_AUDITED`.


## Current S5 state after §6.130 — 28 December 2026

The Frobenius norm-homomorphism/pushforward theorem proof body is now reviewed at the exact upstream source SHA. Its 36 direct custom imports resolve to existing pins; no new pins were required. Current registry counts remain **3,242** external FLT pins, **2,960** unique S5 paths and **115** Mathlib pins. The theorem's explicit Poincaré, finite-flat rank-`p`, norm-compatibility and Jacobian-specialization assumptions remain assumptions. The joint-zero abq-fibre branch and external Lean 4.33.1 replay remain open. S5 stays `PARTIALLY_SOURCE_AUDITED`.


## Current S5 state after §6.131 — 28 December 2026

The joint-zero abq-fibre/toric-kernel argument and both lower-level torsion routes now have their selected root and immediate helper source-import layers pinned. §6.131 adds **16 theorem/solution pairs (32 files)**: four root/support pairs and twelve direct-import helpers. Registry counts are now **3,274** external FLT source pins, **2,992** unique S5 source paths and **115** Mathlib file pins. The selected roots' direct custom imports resolve to the immutable source registry. Fourteen lower theorem dependencies below the support layer remain open and are listed in `data/audit-status.json` / `docs/NEXT_SESSION.md`. This is not full transitive closure and not the external Lean 4.33.1 replay. S5 remains `PARTIALLY_SOURCE_AUDITED`.


## Current S5 state after §6.132 — 28 December 2026

§6.132 adds **14 theorem/solution pairs (28 files)** beneath the §6.131 joint-zero/torsion support layer. Registry counts are now **3,302** external FLT source pins, **3,020** unique S5 source paths and **115** Mathlib file pins. The new source layer covers valuation Krull-dimension, geometric-section finiteness, scheme-kernel base change and special-fibre rank, open immersion, section-count estimates, valuation-ring residue lifting, Hecke action commutation, the J-zero abelian-scheme bundle, Hopf torsion, finite-flat scheme multiplication, Abel-Jacobi torsion cardinality and the localized DVR. Twenty-five lower theorem imports remain explicitly open in `data/audit-status.json`. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.


## Current S5 state after §6.133 — 28 December 2026

§6.133 adds **seven theorem/solution pairs (14 files)**, including their three direct theorem helpers, to close the compact valuation/counting/rank subgraph beneath §6.132. Registry counts are now **3,316** external FLT source pins, **3,034** unique S5 source paths and **115** Mathlib file pins. Twenty-one deeper theorem imports remain open: the J-zero model/abelian-scheme foundation, finite-flat scheme-multiplication/fibre lemmas, modular-function-field and period-lattice/Abel-Jacobi branches, and Hecke commutation support. They are enumerated in `data/audit-status.json`. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.


## Current S5 state after §6.134 — 28 December 2026

§6.134 pins the three direct theorem/solution dependencies of the J-zero abelian-scheme property bundle: relative Jacobian existence, the smooth proper J-zero modular-curve model and the full modular-function-field curve-over theorem. This adds **three pairs (six files)**: **3,322** external FLT pins, **3,040** unique S5 paths and **115** Mathlib pins. The model-construction proofs still have fifteen unpinned theorem imports; these are listed in `data/audit-status.json`. The model branch is therefore not transitively closed. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.


## Current S5 state after §6.135 — 28 December 2026

§6.135 adds **seven theorem/solution pairs (14 files)** directly beneath the relative Jacobian/abelian-scheme model construction: relative Picard representability, Zariski sheaf property, open charts, properness/geometric connectedness, smoothness, finite-etale chart sections/descent, etale reducedness and Abel-Jacobi group law. Registry counts are now **3,336** external FLT source pins, **3,054** unique S5 source paths and **115** Mathlib file pins. These direct model imports now resolve to pins. Their next representability/Riemann–Roch/Cartier-divisor/Abel-Jacobi dependencies remain open and are listed in `data/audit-status.json`. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.


## Current S5 state after §6.136 — 28 December 2026

§6.136 adds **37 theorem/solution pairs (74 files)**, closing the direct theorem imports of the seven §6.135 relative Picard/finite-etale support proofs. Every upstream blob SHA was re-fetched and matched; the 37 selected solution files contain no `sorry`, `admit`, `axiom` or `unsafe` token. Registry counts are now **3,410** external FLT source pins, **3,128** unique S5 source paths and **115** Mathlib pins. A union scan of the full §6.136 proof package leaves **103** lower custom imports (**15 definitions and 88 theorem modules**). S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.


## Current S5 state after §6.137 — 28 December 2026

§6.137 adds **18 source files**: fifteen previously missing definitions, the additional SymmetricPower definition, and the theorem/solution pair for inverse-module invertibility. The definitions support branch beneath the §6.136 Picard proofs now has its direct custom imports pinned. Registry counts are **3,428** external FLT source pins, **3,146** unique S5 source paths and **115** Mathlib pins. The remaining S5 work is concentrated in 87 lower theorem modules across curve-model, Cartier-divisor, Picard/Abel-Jacobi, Cech and square-zero base-change dependencies. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.


## Current S5 state after §6.138 — 28 December 2026

§6.138 adds **nine theorem/solution pairs (18 files)** in the curve-model/divisor-class branch. Registry counts are now **3,446** external FLT source pins, **3,164** unique S5 paths and **115** Mathlib pins. A direct-import comparison for the nine newly pinned solutions leaves **20** theorem modules open in this subgraph; the exact names are recorded in `data/audit-status.json`. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.


## Current S5 state after §6.139 — 28 December 2026

§6.139 adds **19 theorem/solution pairs plus two definitions (40 files)** in the curve-model, valuation, Cech, invertible-module and principal-divisor support graph. Registry counts are now **3,486** external FLT source pins, **3,204** unique S5 paths and **115** Mathlib pins. A registry-aware import scan leaves **17** theorem modules open beneath this tranche. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.

## Current S5 state after §6.140 — 28 December 2026

§6.140 adds **25 theorem/solution pairs (50 exact source files)**: the seventeen direct theorem imports beneath §6.139 and eight recursively exposed Cech/Riemann–Roch, valuation and invertible-module support pairs. Registry counts are now **3,536** external FLT source pins, **3,254** unique S5 source paths and **115** Mathlib file pins. All selected upstream blob SHAs match the immutable snapshot; source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens. The combined registry-aware import scan leaves **eight** lower theorem modules open; their exact names are in `data/audit-status.json`. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.

## Current S5 state after §6.141 — 28 December 2026

§6.141 adds **13 theorem/solution pairs (26 exact source files)**: the eight direct theorem imports beneath §6.140 and five recursively exposed adelic, Riemann–Roch, tensor-inverse and Place/valuation support pairs. Registry counts are now **3,562** external FLT source pins, **3,280** unique S5 paths and **115** Mathlib file pins. All selected upstream blob SHAs match the immutable snapshot; source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens. The combined custom-import union of the 13 selected solutions resolves to the live registry or files in this batch. This closes only this local source-import branch. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.

## Current S5 state after §6.142 — 28 December 2026

§6.142 adds **eight theorem/solution pairs and one definition (17 exact source paths)** beneath the J-zero model roots. Registry counts are now **3,579** external FLT source pins, **3,297** unique S5 paths and **115** Mathlib file pins. All selected wrapper/solution/definition SHAs match the immutable upstream snapshot; theorem source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens. Their combined import union exposes **25** direct missing paths (22 theorem modules and three definitions); two further PlaceOfPoint theorem pairs are exposed recursively by one generic-fibre helper. This branch remains open pending those imports. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.

## Current S5 state after §6.143 — 28 December 2026

§6.143 adds **24 theorem/solution pairs and three definitions (51 exact source files)** beneath the J-zero Igusa model roots. Registry counts are now **3,630** external FLT source pins, **3,348** unique S5 paths and **115** Mathlib file pins. All selected upstream blob SHAs match the immutable snapshot; source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens. The full combined import union resolves to the registry or this package except for **27 new theorem modules and one supporting definition**. The J-zero/Igusa model branch remains open. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.

## Current S5 state after §6.144 — 28 December 2026

§6.144 adds **27 theorem/solution pairs and one definition (55 exact source files)** beneath the modular-curve/J-zero frontier. Registry counts are now **3,685** external FLT source pins, **3,403** unique S5 source paths and **115** Mathlib file pins. All 55 selected upstream blob SHAs match the immutable snapshot; source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens. The complete import union resolves to the live registry or this package except for **47 theorem modules and one definition**. The J-zero/Igusa branch remains open. S5 remains `PARTIALLY_SOURCE_AUDITED`; external Lean 4.33.1 replay remains outstanding.
