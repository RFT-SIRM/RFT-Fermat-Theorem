# Changelog

## 0.1.0 — release preparation — 31 December 2026

- Prepare the first versioned research archive without changing the mathematical scope or promoting any audit stage.
- Align Zenodo, Citation File Format, Python project and Lean package versions at `0.1.0`; standardize the public author affiliation as `RFT-SIRM`.
- Add the GitHub repository as a Zenodo related work and record the software language, open-access status and Apache-2.0 license.
- Strengthen project validation to check version consistency across all four metadata surfaces, the Zenodo creator and related identifier, and the published external source-pin count.
- Reconcile the bounded-snapshot checkpoint with exact-SHA CI run `52361660967`; retain the external Lean replay and the incomplete S3/S4/S5 and classical-reconstruction work as explicit limitations.
- This entry records release preparation only. No GitHub tag, GitHub Release or Zenodo record is created by this commit.

## Pre-release development baseline — 27 December 2026

- Establish the exact FLT target and statement conventions.
- Pin the external Lean formalization, source provenance and independent verification record.
- Add a six-stage source-level proof map and declaration-level audit entry points.
- Add a local Lean statement bridge against Mathlib with an axiom report.
- Add claims registry, documentation-link validation, Python tests and Lean CI.
- Add citation and Zenodo pre-release metadata.

This was an internal pre-release development snapshot, not a published GitHub or Zenodo release. The full external FLT proof is not locally reproduced, and this repository does not claim a new proof.


### Source-audit update — 27 December 2026

- Added declaration-level S4–S6 source audit and corresponding immutable source pins.
- Recorded restricted modularity-lifting and level-lowering hypotheses without promoting them to broader statements.
- Audited the level-two cusp-form vanishing proof at declaration/proof level.
- Updated evidence-status checks and the project handoff.
- S4/S5 remain partial where transitive dependencies and literature comparisons are open; the external formalization has not been rebuilt locally.

### S5 source-audit update — 27 December 2026

- Traversed the direct imports of the 39 theorem solutions and ten supporting definitions introduced in §6.45; re-fetched and matched all 88 upstream blob SHAs.
- Added three place-transcendence/separability theorem-proof pairs (six exact pins) as §6.46, with the remaining recursive import branches explicitly left open.
- Preserved S5 as PARTIALLY_SOURCE_AUDITED and kept full external Lean replay as a separate acceptance gate.

### S5 source-audit update — 27 December 2026

- Added eleven theorem-wrapper/solution pairs (22 exact pins) for place residue evaluation and divisor evaluation identities; reused the previously pinned maximal-ideal criterion.
- Completed the direct custom-import inventory of the pinned rational-function-field degree-one proof file while keeping its full proof replay and transitive graph open.
- Updated the live source map, audit status and continuation handoff; S5 remains PARTIALLY_SOURCE_AUDITED.

### S5 source-audit update — 27 December 2026

- Added the `Place.ordDiff_eq_ord_diffCoeff` theorem-wrapper/solution pair (two exact pins).
- Verified that all eight direct custom imports of the solution were already pinned; no duplicate valuation dependencies were added.
- Recorded the four outstanding direct Tate residue/completion helper pairs as the next source-audit frontier. S5 remains PARTIALLY_SOURCE_AUDITED.

### S5 source-audit update — 27 December 2026

- Added 22 theorem-wrapper/solution pairs (44 exact source pins) to close the paired-cell-family dependency graph at source-import-header level.
- Covered the seven remaining direct helpers from §6.74 and their recursive place/valuation, fibre, Riemann–Roch/genus and analytic-coordinate dependencies.
- Synchronized the complete file-level pin reference against the machine-readable registry: all 2,404 source paths now appear in `references/PINNED_SOURCES.md`.
- Kept S5 PARTIALLY_SOURCE_AUDITED; the raw reciprocity boundary/jump/residue/cycle chain and full upstream Lean replay remain open.

### S5 source-audit update — 27 December 2026

- Added thirteen theorem-wrapper/solution pairs (26 exact pins) for the raw path-integral reciprocity boundary, edge-orientation, jump, residue, cycle and period-decomposition layer.
- Closed the nine direct custom theorem imports of `exists_loops_pathIntegral_reciprocity_raw` and the four recursively required support pairs at source-header level.
- Updated the source map, audit status, complete pin reference, current status and continuation handoff. S5 remains PARTIALLY_SOURCE_AUDITED; proof-body review and upstream Lean replay remain open.

### S5 source-audit correction — 27 December 2026

- Added the exact `hasPrincipalDivisors_of_transcendental` wrapper/solution pair imported by `finsum_ramificationIndexAlong_sub_one_eq`; this is distinct from the `_of_isSeparable` variant.
- Verified that all direct custom imports of its 800-line solution are already pinned.
- Updated the consolidated pin reference, current status, changelog and continuation handoff; S5 remains PARTIALLY_SOURCE_AUDITED.

### S5 source-audit update — 27 December 2026

- Recorded a source-level content audit of raw reciprocity, including the positive radial residue sign, true/false edge orientation, jump/flow signs, the skew-matrix sign reversal, Riemann pairing and determinant-unit argument.
- Recorded the exact input boundary (`hF`, function-field, canonical-divisor, compact/connected manifold and period-basis assumptions) and scanned the raw solution plus thirteen §6.76 helper solutions for `sorry`, `admit`, local `axiom` and `unsafe` tokens; none were found in those 14 files.
- Kept external Lean 4.33.1 replay, independent proof verification and classical comparison as open gates. S5 remains PARTIALLY_SOURCE_AUDITED.

### S5 source-audit update — 27 December 2026

- Added 85 exact file pins for the Mathlib PID/free-module, dual-basis, determinant, Smith-normal-form, quotient-cardinality and Noetherian/Orzech support layer at the upstream manifest commit.
- Audited the component-group cardinality path from positive weighted Gram pairing through the dual-basis range matrix and the Smith-normal-form quotient-cardinality theorem to the absolute Gram determinant.
- Audited the Kirchhoff determinant step as a rank-one update over `ℚ` followed by injective cast back to `ℤ`; S5 remains PARTIALLY_SOURCE_AUDITED and the external Lean 4.33.1 replay remains open.

### S5 source-audit update — 27 December 2026

- Added the component-group cardinality/Eisenstein-numerator wrapper/solution pair and the Kirchhoff-count mass-formula wrapper/solution pair (four exact source pins).
- Audited the 74-line arithmetic reduction under the stated width and mass identity assumptions and confirmed its immediate project imports are already pinned.
- Recorded that the mass identity and fibre-width restrictions remain theorem hypotheses; no independent arithmetic or literature claim is made. S5 remains PARTIALLY_SOURCE_AUDITED.

### S5 source-audit update — 27 December 2026

- Added eighteen exact theorem-wrapper/solution pairs (36 file pins) for relative-group-law gluing, overlap compatibility, abelian-scheme base change/fibre structure, geometric integrality/connectedness, regular-local stalks and proper-flat scheme-map bijectivity.
- Extracted all direct custom imports from the new solution headers and recorded the remaining recursive helper frontier.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay or independent proof verification is claimed.

### S5 source-audit update — 27 December 2026

- Added fourteen theorem-wrapper/solution pairs (28 exact pins) for diagonal-difference/open extension, valuation-ring rational-map specialization, component-subgroup, associated-prime/smooth-curve, standard-smooth regular-local and proper-flat fibre-bijectivity dependencies.
- Extracted the direct custom imports of all fourteen solution headers and recorded the remaining recursive frontier.
- Kept S5 PARTIALLY_SOURCE_AUDITED; the external Lean 4.33.1 replay remains separate.

### S5 source-audit update — 27 December 2026

- Added eighteen theorem-wrapper/solution pairs and four supporting definitions (40 exact pins) for curve-model, associated-prime, standard-smooth and regular-local support.
- Traversed direct imports of the new solution files and recorded the next recursive frontier.
- Kept S5 PARTIALLY_SOURCE_AUDITED; the external Lean 4.33.1 replay remains a separate gate.

### S5 source-audit update — 27 December 2026

- Added three regular-local quotient/regular-sequence support definitions and three separability/TensorProduct theorem-wrapper/solution pairs.
- Added the SubalgebraStages definition and its nonempty limit-cone theorem-wrapper/solution pair.
- Re-fetched and matched all twelve upstream blob SHAs; recorded the closed direct custom-import chains and left the broader proper-flat dependency graph open.
- S5 remains PARTIALLY_SOURCE_AUDITED; no full external Lean replay or FLT proof claim is made.

### S5 source-audit update — 27 December 2026

- Added seven proper-flat bridge theorem-wrapper/solution pairs and thirteen supporting theorem pairs plus the direct-limit and ProjSpace definitions (42 exact source pins).
- Closed the direct custom-import graph for affine/finite-stage pullback, closed-immersion, flat-localization and proper-map factorization interfaces, reusing the §6.84 SubalgebraStages cone.
- Recorded the remaining deeper finite-presentation/direct-limit and later Hartogs/fppf/arithmetic comparison gates. S5 remains PARTIALLY_SOURCE_AUDITED.



### S5 source-audit update — 28 December 2026

- Added twelve exact upstream pins for the proper Cech-finiteness theorem, its four helper theorem/proof pairs, and the OModule-presheaf construction and morphism definitions (§6.88).
- Audited the theorem contracts and proof decomposition: Noetherian induction on closed supports, integral closed subschemes, closed-immersion pushforward, proper-integral unit-presheaf Cech finiteness and preimage support transfer.
- Recorded the 23 further unpinned custom imports exposed by the helper solution headers as the next recursive source-audit frontier.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no full upstream Lean 4.33.1 replay or new FLT proof claim is made.


### S5 source-audit update — 28 December 2026

- Added 20 theorem-wrapper/solution pairs and three supporting definitions (43 exact pins) for ideal-power quotient devissage, affine exact-sequence Cech finiteness, Chow/projective-Chow data, Leray cohomology and double-complex spectral-sequence support (§6.89).
- Closed the 23 direct custom imports exposed by the §6.88 helper solution headers.
- Recorded the next 21 direct imports from the §6.89 solution/definition headers; the ProjSpace definition was already pinned, leaving twenty additional source files to inspect.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay or FLT proof claim is made.


### S5 source-audit update — 28 December 2026

- Added seventeen theorem-wrapper/solution pairs and three supporting definitions (37 exact pins) for ordered affine-cover Cech cohomology, affine short exact sequences, ideal-power annihilation, integral-support generic freeness, Leray bicomplex maps and projective Cech finite-generation inputs (§6.90).
- Closed the twenty remaining project files exposed by the §6.89 import scan (with the ProjSpace foundation already pinned from an earlier slice).
- Recorded nine new theorem-wrapper imports revealed recursively by the §6.90 proof bodies.
- Kept S5 PARTIALLY_SOURCE_AUDITED; this source-text audit is not an external Lean replay or a claim of a new FLT proof.


### S5 source-audit update — 28 December 2026

- Added the two previously unpinned ProjSpaceCech Twist and GradedModule definitions plus eleven theorem-wrapper/solution pairs (24 exact pins) for ordered-cover augmentation exactness, graded-module presentations, product cohomology, twist comparison and finite cohomology (§6.91).
- Corrected the §6.90 recursive frontier from nine to eleven wrappers after inspecting the `finite_cohomology_pi_FD` proof imports.
- Confirmed the eleven solution bodies have no further unpinned custom imports within this audited branch.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay or FLT proof claim is made.


### S5 source-audit update — 28 December 2026

- Added the exact inertia-degree-one theorem-wrapper/solution pair (two immutable source pins) required by the single-place Hecke divisor-action proof (§6.92).
- Recurred through the selected Hecke map-domain and prime-level-input solution headers; this pair was the only unpinned custom import found in the inspected set.
- Kept the full Hecke divisor-map content review, prime-level norm/literature comparison, broader S5 obligations and external Lean 4.33.1 replay open. S5 remains PARTIALLY_SOURCE_AUDITED.


### S5 source-audit update — 28 December 2026

- Completed source-body review of the Hecke divisor-map/Abel–Jacobi lift and the prime-level `HeckeInputsAlong` construction (§6.93), preserving the exact alpha/beta integrality, finiteness, ramification–inertia, norm, separability and principal-divisor hypotheses.
- Completed source-body review of the Abel–Jacobi converse (§6.94): slash-invariant residue construction, multiplier character, Petersson/cusp-form exponential correction, and valuation recovery from Laurent-base-change realization.
- Verified that the five selected converse solution headers have no unpinned direct custom imports and scanned the reviewed wrapper/solution text for `sorry`, `admit` and local `axiom` tokens; none were found.
- These are source-level content checks, not external Lean 4.33.1 replay or primary-literature verification. S5 remains PARTIALLY_SOURCE_AUDITED.


### S5 source-audit update — 28 December 2026

- Added four exact pins for the constant-field span criterion and its divisor-principality descent consumer (§6.95).
- Audited the trace-dual-basis reconstruction, unique place lifting, Gauss valuation inequality and effective degree-zero divisor argument, preserving the curve/function-field and algebraically closed constant-field hypotheses.
- Confirmed that the helper's remaining direct custom imports were already pinned; their recursive proof bodies remain open for the next pass.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no full external Lean replay or literature comparison is claimed.


### S5 source-audit update — 28 December 2026

- Added four exact source pins for the two genus comparison theorem/solution pairs under algebraically closed constant-field extension (§6.96).
- Audited both directions: transport of an index-of-speciality-zero divisor, preservation of degree/Riemann–Roch dimension and the Stichtenoth genus-divisor bound.
- Recorded six further unpinned theorem imports from the two solution headers as the next recursive source-audit frontier.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay or literature comparison is claimed.


### S5 source-audit update — 28 December 2026

- Added seven theorem-wrapper/solution pairs (14 exact pins) for the two constant-field genus inequalities and their place-lifting, Riemann–Roch, index-of-speciality, finite-residue and Stichtenoth support (§6.97).
- Closed the six direct theorem imports exposed by the §6.96 genus comparison solution headers, plus the transitive Stichtenoth single-place helper.
- Recorded six further unpinned theorem wrappers exposed by the new solution headers as the next recursive source-audit frontier.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay or literature comparison is claimed.


### S5 source-audit update — 28 December 2026

- Added seven theorem-wrapper/solution pairs (14 exact pins) for constant-field linear independence, separable place lifting, separable transcendental generation, the trace-span criterion, L-space mapDomain inclusion and genus-reached omega/single-place support (§6.98).
- Closed the six imports exposed by §6.97 and added the omega-space finite-dimensionality dependency required by the single-place branch.
- Recorded the next Riemann–Roch membership theorem and its valuation-sum helper as the immediate recursive source-audit frontier.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay or literature comparison is claimed.


### S5 source-audit update — 28 December 2026

- Added two theorem-wrapper/solution pairs (4 exact pins) for coefficient-wise Riemann–Roch membership and its valuation-order/nonvanishing helper (§6.99).
- Closed the two direct custom theorem imports exposed by the §6.98 L-space mapDomain proof; their remaining custom dependencies were already pinned.
- Together with §§6.97–6.98, the selected constant-field genus/Riemann–Roch solution headers now have no observed unpinned direct custom theorem imports. The nine-pair source scan found no `sorry`, `admit` or local `axiom` declarations.
- Kept S5 PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay or literature comparison is claimed.


### S5 source-audit update — 28 December 2026 (§6.100)

- Added fifteen theorem-wrapper/solution pairs (30 exact pins) and the `PoleDivisorPackage` definition (one pin) for the period-lattice quotient and torsion-cardinality path.
- Covered the Hecke-equivariant JZero/Pic0/period-quotient maps, real-spanning integral period-lattice basis, generic quotient torsion count, constant-field divisor torsion descent and eight immediate Place/Riemann–Roch/constant-field helpers.
- Their observed direct custom theorem/definition imports resolve to the new pins or prior registry entries; the selected proof sources contain no `sorry`, `admit` or local `axiom` declarations.
- Kept S5 PARTIALLY_SOURCE_AUDITED; finite scheme-kernel/flatness, special-fibre, reduction, Frobenius/abq, literature and external Lean replay gates remain open.


### S5 source-audit update — 28 December 2026 (§6.101)

- Added one theorem-wrapper/solution pair (2 exact pins) for Henselian-local idempotent decomposition of a finite-type quasi-finite algebra.
- The solution uses the previously pinned unique idempotent-lift theorem; its étale-lifting input is also already pinned.
- Rechecked the finite-part Hopf-algebra, global-sections, relative-group-law scheme-kernel and closed-point uniqueness interfaces; their direct theorem/definition imports were already pinned and were not duplicated.
- Kept S5 PARTIALLY_SOURCE_AUDITED; deeper Henselian lifting, finite scheme-kernel/special-fibre geometry, reduction/Frobenius/abq, literature and external Lean replay remain open.


### S5 source-audit update — 28 December 2026 (§6.102)

- Added the 59-line `Definitions/Def_Patching_SystemTypes.lean` definition pin used by both the `depth_self_eq_ringKrullDim` theorem wrapper and its solution.
- Verified the wrapper/solution exact upstream SHAs, and rechecked the selected associated-prime, normal-localization and DVR theorem/solution pairs.
- The selected standard-smooth/Henselian lifting pairs also have exact source pins and no missing observed direct custom theorem imports.
- Kept S5 PARTIALLY_SOURCE_AUDITED; radical-colon/exact-colon, determinant trick, general polynomial lifting, broader DVR/Mathlib, literature comparison and external Lean replay remain open.


### S5 source-audit update — 28 December 2026 (§6.103)

- Confirmed that the radical-colon-to-exact-colon conversion is already fully defined as a local helper in the pinned associated-prime/DVR proof solution; it is not a missing theorem file.
- Pinned the two exact external Mathlib source files for the finite-submodule integrality criterion used as the determinant trick and for `IsDiscreteValuationRing.TFAE`, at Mathlib revision `db584cd6d46c92f209a44c0f1c829460d327499d`.
- Rechecked the associated-prime and DVR-localization theorem/solution pairs; the selected localization solution's direct custom theorem import is already pinned.
- Kept S5 PARTIALLY_SOURCE_AUDITED; broader DVR/Mathlib transitive closure and the remaining proof, literature and replay gates remain open.


### S5 source-audit update — 28 December 2026 (§6.104)

- Added six theorem-wrapper/solution pairs (12 exact pins) for the selected polynomial regular-local criterion over a Henselian DVR and five direct proof dependencies.
- Covered unique Henselian section/kernel-span, regular-local quotient under a split DVR map, dimension-at-most-one regular-local domain/normality, Henselianity of finite local extensions, and the regular-local quotient criterion outside the square of the maximal ideal and all minimal primes.
- Verified that the selected solution headers import no unpinned direct custom theorem or definition; the additional Henselian smooth-point, regular-local domain and complete-idempotent wrappers were already pinned.
- Kept S5 PARTIALLY_SOURCE_AUDITED; general standard-smooth/Henselian lifting, deeper Mathlib, literature and external Lean replay remain open.


### S5 source-audit update — 28 December 2026 (§6.105)

- Added six theorem-wrapper/solution pairs and one missing solution body for a previously pinned wrapper (13 exact source pins) beneath the Neron-glue chart/overlap proof path.
- Covered the inertia-fixed DVR subring, valuation/inertia equivalences, the maximal ideal and inertia subgroup in finite Galois rings of integers, closed-range section lifting from generic-graph closure, smooth DVR stalks and normality of smooth/etale prime localizations.
- The selected proof bodies introduce no new unpinned direct custom theorem or definition import; their remaining direct dependencies are in the existing registry or this section.
- Kept S5 PARTIALLY_SOURCE_AUDITED; deeper Mathlib scheme gluing, relative-group-law correction/overlap, original chart-model, literature and external Lean replay remain open.


### S5 source-audit update — 28 December 2026 (§6.106)

- Verified exact upstream pins for the affine Hartogs extension theorem/solution and the rational-map specialization theorem/solution.
- Confirmed that the Hartogs solution's sole direct custom theorem import is the already-pinned height-one fraction-field criterion, whose solution imports the already-pinned associated-prime height-one theorem.
- Inspected the 423-line Hartogs solution: affine height-one denominator argument, integral-closure localization, integral affine-neighbourhood construction, uniqueness on overlaps, and `Scheme.Cover.glueMorphisms` local-to-global assembly.
- Removed the affine Hartogs/sheaf-affine-cover task from S5 remaining obligations. No new source pins were required; deeper Mathlib transitive foundations and external Lean replay remain open.


### S5 source-audit update — 28 December 2026 (§6.107)

- Added ten theorem-wrapper/solution pairs (20 exact pins) and the `WeakNeronModel` definition (one pin) for the generic-graph scheme-theoretic image, birational DVR-stalk, index-one extension and fromSpecStalk chart-neighbourhood chain.
- Recursively covered the generic-point stalk-image isomorphism, local chart extension, equality from `fromSpecStalk`, closed-range obstruction, generic-fibre open-immersion/range formula, constructible-image specialization and the constructible topology lemma.
- Verified the selected solution headers' direct custom theorem/definition imports resolve to these new pins or previously pinned sources; no `sorry`, `admit` or local `axiom` declarations were found in the checked files.
- Kept S5 PARTIALLY_SOURCE_AUDITED; broader relative-group-law chart correction/overlap, Mathlib scheme foundations, fppf, literature and external Lean replay remain open.


### S5 source-audit update — 28 December 2026 (§6.108)

- Added four theorem-wrapper/solution pairs (8 exact pins) for closed range of relative-group-law homomorphisms, closed immersion under monicity/reducedness, the induced relative group law on a scheme-theoretic image, and a nonempty flat open preimage.
- Verified all solution headers' direct theorem/definition imports resolve to the new pairs or existing pins; generic-flatness support uses the already-pinned `Module.Flat.exists_ne_zero_flat_localization_tensorProduct` theorem.
- Kept the broader correction/cocycle, open-overlap chart comparison and Neron glue proof trees open; S5 remains PARTIALLY_SOURCE_AUDITED.


### S5 source-audit update — 28 December 2026 (§6.109)

- Added five theorem-wrapper/solution pairs (10 exact pins) for the Cohen–Macaulay quotient-height theorem and diagonal-difference regular-local dimension/depth chain.
- Covered local dimension drop by a parameter outside all minimal primes, depth bounded by quotient dimension at an associated prime, depth decrement for a regular element, depth invariance over a local quotient, and prime-height decrement.
- Confirmed the Cohen–Macaulay proof's direct custom imports resolve to these five pairs and the already-pinned Patching_SystemTypes / Patching_CohenMacaulayOfDim definitions. The selected direct import chain now closes.
- Kept fppf kernel-pair descent, saturated quotient/action, sheaf comparison, broader Mathlib foundations and external Lean replay open.


### S5 source-audit update — 28 December 2026 (§6.110)

- Added 38 theorem-wrapper/solution pairs (76 exact pins) and the `RelativeGroupLawAction` definition (one pin) for the selected fppf action/kernel-pair quotient graph.
- Covered action-shear and equivalence relation, finite-locally-free étale slices, saturated quotient opens, affine and finite-equivalence-relation quotients, local-to-global fppf quotient gluing, and the global quotient map with pullback kernel pair/coequalizer property.
- Recursively pinned flatness and finite-presentation transfer, affine/étale slice and stalk criteria, finite restrictions of locally quasi-finite maps, Kähler-differential bases, maximal-ideal pullback comparisons and the relative-group-law germ correction.
- Kept general fppf sheaf descent for other actions, deeper Mathlib foundations, full group-law open-overlap/cocycle gluing and external Lean replay open.


### S5 source-audit update — 28 December 2026 (§6.111)

- Added the small-fppf site/cohomology definition and two theorem-wrapper/solution pairs (5 exact pins).
- Closed the representable-Yoneda small-fppf sheaf interface and constructed the sheaf of sections of a commutative RelativeGroupLaw, compatible with multiplication, restriction and integer multiples.
- Confirmed the selected direct custom imports resolve to the new site/sheaf pins or the previously pinned RelativeGroupLawKernel definition.
- Kept general fppf sheaf descent, noncommutative cases, Amitsur/cocycle module descent, broader quotient actions and external Lean replay open.


### S5 source-audit update — 28 December 2026 (§6.112)

- Added five theorem-wrapper/solution pairs (10 pins) and five support definitions (5 pins) for the selected fppf Amitsur section-existence chain.
- Covered finite fppf-cover refinement, finite-product sheaf bijectivity, singleton product-Spec precoverage, faithfully-flat Amitsur equalizer/unique section and the Spec ℤ unit-section helper.
- Recorded the exact hypothesis boundary: the section-existence result assumes Amitsur triviality for the kernel sheaf over all faithfully-flat finite-presentation ℤ-algebras; the proof source closure does not establish that hypothesis in general.
- Kept other faithfully-flat cocycle/module/Picard descent, general fppf sheaf descent, relative-group-law chart gluing and external Lean replay open.


### S5 source-audit update — 28 December 2026 (§6.113)

- Added ten theorem-wrapper/solution pairs (20 exact pins) for the faithfully-flat DescentCofaces cocycle/coboundary criterion.
- Closed the selected direct dependency graph through PrimeSpectrum fibre/idempotent correspondences, faithfully-flat equalizer/base-change, formally-unramified integer points and the NumberField rank-one support; reused the already pinned DescentCofaces definition.
- Inspected all ten solution bodies at the exact upstream snapshot; no `sorry`, `admit` or local `axiom` declaration was found.
- Kept the larger geometric faithfully-flat module/line-bundle/Picard descent consumers, general fppf descent, relative-group-law chart gluing, deeper Mathlib transitive foundations and external Lean 4.33.1 replay open.


### S5 source-audit update — 28 December 2026 (§6.114)

- Added three theorem-wrapper/solution pairs (six exact pins) directly imported by the geometric faithfully-flat cocycle-descent solution.
- Closed the selected tensor equalizer, descent-datum comparison and graded-algebra base-change lift support. The equalizer solution reuses the §6.113 faithfully-flat equalizer-locus base-change pin.
- Inspected the three solution bodies and found no `sorry`, `admit` or local `axiom` declaration.
- Kept the geometric root theorem, its twelve other theorem imports, three custom definitions, section-ring/Proj construction, invertible-module/Picard descent and external Lean replay open.


### S5 source-audit update — 28 December 2026 (§6.115)

- Added two theorem-wrapper/solution pairs (four exact pins) directly imported by the geometric faithfully-flat cocycle-descent solution.
- Pinned the graded-subalgebra/base-change reconstruction from equalizer bijectivity and the homogeneous irrelevant-ideal inclusion from positive-degree span generation.
- Inspected both solution bodies; neither has direct custom theorem/definition imports or `sorry`, `admit` or local `axiom` tokens.
- Kept the geometric root theorem's ten remaining theorem imports, three custom definitions, section-ring/Proj bridge, invertible-module/RelativePicard descent and external replay open.


### S5 source-audit update — 28 December 2026 (§6.116)

- Added two theorem-wrapper/solution pairs (four exact pins) for the geometric descent Proj pullback and its homogeneous-localization pushout support.
- Closed the selected direct dependency chain from `GradedOAlgebra.isPullback_projMap_of_isBaseChange` to `HomogeneousLocalization.Away.isPushout_map_of_isBaseChange`.
- Inspected both solution bodies; no further direct custom theorem/definition imports, `sorry`, `admit` or local `axiom` declarations were found in the supporting homogeneous-localization proof.
- Kept the geometric root's nine other theorem imports, three custom definitions, remaining section-ring/Proj/invertible-module/RelativePicard descent and external replay open.


### S5 source-audit update — 28 December 2026 (§6.117)

- Added five exact source pins for the module ProjPresentation base-change theorem/solution, its definition and the supporting section-action pullback theorem/solution.
- Reused the previously pinned ProjSpace definition and ProjSpace map/pullback theorem pairs; the newly pinned section-action helper has no further custom imports.
- Inspected the relevant wrappers and helper solution; no `sorry`, `admit` or local `axiom` declaration was found in the selected helper body.
- Kept the geometric root's eight other direct theorem imports, two custom definitions, remaining section-ring/Proj and invertible-module/RelativePicard descent and external replay open.


### S5 source-audit update — 28 December 2026 (§6.118)

- Added 16 exact source pins closing the selected canonical-map-to-Proj composition dependency graph used by the geometric faithfully-flat descent consumer.
- Pinned four intermediate Proj composition theorem/solution pairs, the Proj basic-open product identity pair and four GradedOAlgebra/module V2 definitions; reused all lower module/sheaf dependencies already in the registry.
- Closed the selected direct custom theorem/definition imports for `IsCanonicalToProj_comp_map_eq_comp`; no unsafe declaration tokens were found in the inspected solution bodies.
- Kept the geometric root's seven other direct theorem imports, remaining section-ring/Proj and invertible-module/RelativePicard descent, and external replay open.


### S5 source-audit update — 28 December 2026 (§6.119)

- Added 42 exact source pins: 20 theorem/solution pairs and two definitions.
- Closed both direct section-ring pullback imports `includeLeft` and `includeRight`, together with their shared tensor-power, section-linear-equivalence, affine-open and invertible-module dependency graph.
- Reused two pre-existing theorem/solution pairs: the pullback frame-on helper and locally-trivial basic-open localization; lower Cech/module/Proj/RelativePicard/ExteriorPower/ModulesDet dependencies also remain reused.
- Inspected the custom imports of all 20 new solution files; all resolve to the new paths or the existing source registry. No `sorry`, `admit` or local `axiom` token was found in the selected proof bodies.
- Kept five direct theorem imports in the geometric root, the root wrapper/solution itself and the external Lean 4.33.1 replay open.


### S5 source-audit update — 28 December 2026 (§6.120)

- Added 16 exact source pins (eight theorem/solution pairs) for the direct `GradedOAlgebra.exists_isSectionRing` root dependency and its FrameOn/tensor-section helper graph.
- Pinned the invertible-module FrameOn monoidal construction, tensor-power and tensor-section FrameOn criteria, tensor-power addition compatibility, right-unitor and associator on sections, and sheafify multiplication on sections.
- Reused lower module/sheaf/monoidal definitions and the already pinned tensorHom/inverse-image support; no lower dependencies were duplicated.
- Inspected all eight solution bodies; no `sorry`, `admit` or local `axiom` declaration was found.
- Kept four direct theorem imports of the geometric root, the root wrapper/solution itself and external Lean 4.33.1 replay open.


### S5 source-audit update — 28 December 2026 (§6.121)

- Added 30 exact source pins (15 theorem/solution pairs) closing the direct canonical-to-Proj construction and canonical-to-Proj isomorphism imports.
- Pinned supporting closed-immersion/frame-generation, section-ring scalar-power, frame/unit, Proj global-section/basic-open, local restriction-isomorphism, universal-closedness and dense-range pairs.
- Reused the existing GradedOAlgebra/Proj definitions, §6.118 basic-open product identity, §6.120 FrameOn tensor-section support and §6.119 compatible-local-map equality.
- Inspected all fifteen solution bodies; no `sorry`, `admit` or local `axiom` declaration was found.
- Kept the invertible-module cocycle pullback and section-ring cocycle symmetry imports, root wrapper/solution and external Lean replay open.


### S5 source-audit update — 28 December 2026 (§6.122)

- Added 30 exact source pins (15 theorem/solution pairs) for invertible-module cocycle pullback and its faithful-flat descent graph.
- Pinned the affine descent-data isomorphism, tensor-product pushout, cocycle object equality, generic stack descent, open-cover stack and map criteria, tilde pullback, faithful-flat cocycle equalizer, projective rank-one tilde invertibility and flat-surjective unit map.
- Reused pre-existing rank-one/section theorem pairs and Neron/RelativePicard/TildePullback/DescentCofaces definitions.
- Inspected all fifteen solution bodies; no `sorry`, `admit` or local `axiom` declaration was found.
- Kept only the section-ring cocycle symmetry import, geometric root wrapper/solution and external Lean 4.33.1 replay open.


### S5 source-audit update — 28 December 2026 (§6.123)

- Added fourteen theorem-wrapper/solution pairs and three supporting definitions (31 exact pins) for section-ring cocycle symmetry and its tensor-product, graded lift, section-evaluation, pullback-module and unit/tensor coherence dependencies.
- Re-fetched the selected source blobs at the immutable upstream snapshot and matched all 31 SHAs; direct custom imports resolve to these entries or earlier pins. The selected source files contain no `sorry`, `admit` or local `axiom` declarations.
- Kept S5 PARTIALLY_SOURCE_AUDITED; this is source-import closure, not the external Lean 4.33.1 replay.

### S5 source-audit update — 28 December 2026 (§6.124)

- Pinned the theorem wrapper and proof for `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle` (two exact source blobs).
- Verified that all direct custom theorem and definition imports of the selected root wrapper/solution resolve in the immutable source registry after §§6.113–6.123.
- The selected root proof has no `sorry`, `admit` or local `axiom` token. This closes the root's direct source-import boundary only; broader S5 dependencies and external Lean replay remain open.


### S5 source-body audit — 28 December 2026 (§6.125)

- Reviewed the already-pinned `ModularCurve.JZeroNeronObjectAtP.exists_neronGlue` wrapper/solution and `GoodReductionJacobian.RelativeGroupLaw.exists_relativeGroupLaw_glued_charts_mul_eq` wrapper/solution at the immutable upstream snapshot.
- Verified all 19 unique direct custom imports of the Néron-glue wrapper/solution against exact source pins. The reviewed wrapper/proof bodies contain no `sorry`, `admit`, `axiom` or `unsafe` token.
- Audited normalized component representatives, correction sections, transition-isomorphism identity/composition, chart gluing, separatedness and relative-group-law operations. No new pins were necessary.
- This is source-body review, not an external Lean 4.33.1 replay. S5 remains PARTIALLY_SOURCE_AUDITED.


### S5 source-body audit — 28 December 2026 (§6.126)

- Reviewed the inertia-invariant to generic-fibre point bijection and its fixed-field factorization helper at the immutable external snapshot.
- Verified all six relevant theorem/definition blobs match the existing exact source pins; no new pins were needed.
- Checked that the fixed-field helper factors an inertia-invariant Spec-point map by restricting its affine-open global-section map to the fixed field. The Néron-specific proof uses the supplied Jacobian point equivalence, Galois equivariance and addition compatibility to prove homomorphism, injectivity and surjectivity.
- The reviewed theorem/solution bodies contain no `sorry`, `admit`, `axiom` or `unsafe` token. This remains source-level inspection, not the external Lean 4.33.1 replay.


### S5 DVR and inertia-fixed subring source audit — 28 December 2026 (§6.127)

- Reviewed the wrapper/solution for `ValuationSubring.isDiscreteValuationRing_comap_fixedField_inertiaSubgroupIn` and the lower theorem/solution constructing the DVR subring of inertia-fixed elements.
- Audited the finite-Galois subextension and ring-of-integers bridge, the residue/inertia characterization, fixed-field factorization, valuation-step lemma, ramification-index comparison, and the resulting irreducible/uniformizer factorization criterion.
- Verified all selected custom theorem/definition blobs against the immutable upstream FLT snapshot. Added seven proof-critical Mathlib file pins at `db584cd6d46c92f209a44c0f1c829460d327499d`; general transitive Mathlib closure remains outside the file-level source-pin graph.
- The reviewed selected custom proof bodies contain no `sorry`, `admit`, `axiom` or `unsafe` token. This is source-level audit, not external Lean 4.33.1 replay. S5 remains PARTIALLY_SOURCE_AUDITED.


### S5 Frobenius/dual-number direct import audit — 28 December 2026 (§6.128)

- Added 26 exact external source pins: four direct theorem/solution dependencies of `schemeHomOverComp_frob_eq_of_dualNumber`, seven theorem/solution helpers in the Picard norm-module dual-number criterion, and four supporting definitions.
- Reviewed the relevant proof statements and key proof bodies: closed-point injectivity through the placeOfPoint bijection, affine special-fibre cover by pullback of the two Igusa charts, smooth relative-dimension to Krull-dimension bound, trace-zero argument and Picard norm-module assembly.
- Verified selected source blobs against the immutable FLT snapshot; no selected file contains `sorry`, `admit`, `axiom` or `unsafe` tokens.
- The next lower Picard support layer still has eleven unpinned theorem imports. Those remain explicit open obligations; §6.128 is not a transitive proof closure or an external Lean replay.


### S5 Picard norm-module support import closure — 28 December 2026 (§6.129)

- Added 32 exact source pins for sixteen theorem/solution pairs: the eleven open theorem imports from §6.128, four further theorem pairs exposed by their solutions, and the final projective square-zero base-change pair.
- Verified the selected wrapper/solution files at the immutable FLT source snapshot; all direct custom theorem/definition imports resolve to the registry, and source scans contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- This closes the selected Picard norm-module support custom-import graph only. Outer theorem hypotheses, broader S5 branches and external Lean 4.33.1 replay remain separate.


### S5 Frobenius norm-pushforward source-body audit — 28 December 2026 (§6.130)

- Reviewed the exact pinned wrapper and 375-line solution of `frobeniusNormHom_eq_frobeniusPushforwardModL_symm`.
- Verified both blob SHAs against the registry and all 36 direct custom imports of the solution against the existing pins. No new pins were required; the selected files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- Audited the reduction/Frobenius setup, relative-Picard group-law compatibility, divisor-class closure induction, proper extension of point divisors, Frobenius-place reduction identity and Abel–Jacobi/Poincaré comparison.
- Recorded the explicit Poincaré, finite-flat rank-`p`, norm-compatibility and Jacobian-specialization hypotheses as assumptions. The joint-zero abq-fibre branch and external Lean 4.33.1 replay remain open.


### S5 joint-zero abq-fibre and lower-level torsion audit — 28 December 2026 (§6.131)

- Added 32 exact source pins for sixteen theorem/solution pairs: joint-zero finite-cardinality upper bound, toric point cardinality lower bound, nonzero abq-fibre to lower-level torsion, the alternate Hecke-torsion route, and twelve direct proof helpers.
- Verified wrapper/solution SHAs at the immutable upstream FLT snapshot and checked the selected 32 files for `sorry`, `admit`, `axiom` and `unsafe` tokens; none were found.
- Confirmed the root proof compares the finite joint-zero locus upper bound with the toric subgroup lower bound to force a nonzero abq-fibre for points outside `toricPts`.
- Fourteen lower theorem dependencies of these support proofs remain explicit open items. §6.131 closes the selected source-import layer only; external Lean 4.33.1 replay remains NOT_RUN.


### S5 Néron-kernel and Frobenius torsion foundation pins — 28 December 2026 (§6.132)

- Added 28 exact source pins for fourteen theorem/solution pairs beneath the §6.131 joint-zero/torsion branch.
- The selected layer covers the valuation Krull-dimension helper, finite geometric-section criterion, scheme-kernel base change, special-fibre kernel finiteness/rank, open-immersion and section-count estimates, valuation-ring residue lift, Hecke action commutation, J-zero model bundle, Hopf torsion structure, finite-flat multiplication, Abel-Jacobi torsion cardinality and localized DVR.
- Selected wrapper/solution blobs match the immutable upstream snapshot; source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- Twenty-five lower theorem imports remain explicit open obligations. This is source pinning, not transitive closure or external Lean 4.33.1 replay.


### S5 compact valuation/counting/rank closure — 28 December 2026 (§6.133)

- Added fourteen exact source pins for seven theorem/solution pairs: valuation-comap Krull dimension, finite scheme-kernel rank, finite section-count by tensor rank, residue-pullback section-rank equality, and their three direct helpers.
- Checked exact wrapper/solution SHAs at the immutable upstream snapshot; selected files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- The compact valuation/counting/rank subgraph is source-pinned through its direct helper layer. Twenty-one larger model, finite-flat, modular-function-field, period-lattice and Hecke dependencies remain open; external Lean 4.33.1 replay remains NOT_RUN.


### S5 J-zero abelian-scheme model boundary — 28 December 2026 (§6.134)

- Added six exact pins for three theorem/solution pairs directly imported by the J-zero abelian-scheme property bundle: relative Jacobian existence, smooth proper J-zero modular curve model, and the full modular-function-field curve-over property.
- Verified source blob SHA against the immutable upstream snapshot and scanned selected proof bodies; no `sorry`, `admit`, `axiom` or `unsafe` token was found.
- Fifteen lower theorem imports remain open, including relative-Picard representability/descent and Igusa chart/fibre-model dependencies. This is an immediate source boundary, not a transitive model closure.


### S5 relative Picard and finite-etale dependency layer — 28 December 2026 (§6.135)

- Added fourteen exact source pins for seven theorem/solution pairs directly imported by the relative Jacobian construction.
- The layer covers relative Picard representability, Zariski sheaf property, open charts, properness/geometric connectedness, smoothness, finite-etale chart sections and descent, etale reducedness and the Abel-Jacobi relative group law.
- Exact wrapper/solution blobs match the immutable upstream source; selected files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- Deeper representability, Riemann-Roch, Cartier-divisor and Poincare compatibility imports remain open; external Lean 4.33.1 replay remains NOT_RUN.


### S5 relative Picard direct-support source closure — 28 December 2026 (§6.136)

- Added 74 exact source pins for 37 theorem/solution pairs directly imported by the seven §6.135 relative-Picard and finite-etale support proofs.
- Re-fetched and verified every wrapper/solution blob SHA against the immutable upstream snapshot; no selected proof body contains `sorry`, `admit`, `axiom` or `unsafe` tokens.
- The combined proof-body import scan leaves 103 direct custom imports open (15 definitions and 88 theorem modules). Transitive closure and external Lean 4.33.1 replay remain incomplete.


### S5 affine-limit and relative Picard definition support — 28 December 2026 (§6.137)

- Added 18 exact source pins: fifteen definitions imported by the §6.136 relative-Picard support proofs, SymmetricPower, and the inverse-module invertibility theorem/solution pair.
- Re-fetched and verified every blob SHA against the immutable upstream snapshot; no tactic placeholders or axiom markers were found in the selected definitions/proof.
- The direct-import boundary of this definitions support branch is now resolved. The remaining theorem dependency graph is still open; external Lean 4.33.1 replay remains NOT_RUN.


### S5 curve-model and divisor-class source layer — 28 December 2026 (§6.138)

- Added 18 exact source pins for nine theorem/solution pairs in curve-model genus, divisor-class, function-field, stalk/closed-point range, affine-open and principal-divisor support.
- Re-fetched upstream SHAs and scanned proof bodies; no `sorry`, `admit`, `axiom` or `unsafe` markers were found.
- Twenty lower theorem imports remain open in this subgraph; external Lean 4.33.1 replay remains NOT_RUN.


### S5 curve-model valuation/Cech support — 28 December 2026 (§6.139)

- Added 40 exact source pins: nineteen theorem/solution pairs and two definitions in the curve-model, valuation, Cech, invertible-module and principal-divisor support graph.
- Re-fetched source blobs at the immutable upstream snapshot; all SHA values matched and no `sorry`, `admit`, `axiom` or `unsafe` markers were found in the selected proof/definition files.
- Seventeen lower theorem imports remain open; external Lean 4.33.1 replay remains NOT_RUN.

### S5 recursive curve-model, Cech and invertible-module support — 28 December 2026 (§6.140)

- Added 50 exact source pins for 25 theorem/solution pairs: the 17 direct imports beneath §6.139 and eight recursively exposed support pairs.
- Re-fetched all 50 upstream blobs at the immutable FLT snapshot and matched their Git blob SHAs; the selected files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- A registry-aware import scan leaves eight lower theorem modules open. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.

### S5 adelic, Cech and invertible-module import closure — 28 December 2026 (§6.141)

- Added 26 exact source pins for 13 theorem/solution pairs: the eight direct imports exposed by §6.140 and five recursively exposed support pairs.
- Re-fetched all 26 wrapper and solution blobs at the immutable FLT snapshot and matched their Git blob SHAs; selected files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- The combined registry-aware custom-import union for the 13 pairs resolves to existing pins or this batch. This closes the selected source-import branch only; broader S5 obligations and external Lean 4.33.1 replay remain open.

### J-zero Igusa and characteristic-p model dependencies — 28 December 2026 (§6.142)

- Added eight exact theorem/solution pairs and the JacJ1_ChartAlgebra definition (17 source paths) imported directly by the J-zero model roots.
- Re-fetched all seventeen upstream blobs at the immutable FLT snapshot and matched their SHA values; selected theorem proof scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- The combined import scan exposes 25 lower dependencies (22 theorem modules and three definitions), plus two recursively exposed PlaceOfPoint pairs. The J-zero/Igusa model branch is not transitively closed.

### J-zero Igusa model source-import tranche — 28 December 2026 (§6.143)

- Added 51 exact source pins: 24 theorem/solution pairs and three definitions underpinning the generic-fibre, chart-algebra, cusp-chart, characteristic-p reduction and place-specialisation layer.
- Re-fetched all 51 upstream blobs at the immutable FLT snapshot and matched their Git blob SHAs; source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.
- Follow-up inspection of the 34 theorem/solution sources exposed by the import scan leaves 27 genuinely unpinned theorem modules and one supporting definition; six similarly named definitions were already present in the live registry. The J-zero/Igusa model branch remains open; external Lean 4.33.1 replay remains outstanding.
- Corrected the truncated blob SHA for the iotaInf PlaceOfPoint solution in the machine registry and consolidated pin table after the CI validator identified the missing final hexadecimal character.

### Regular-prolongation, modular-polynomial and two-chart support — 28 December 2026 (§6.144)

- Added 55 exact source pins: 27 theorem/solution pairs and the rational-place centre helper definition.
- All wrappers, solutions and the definition match blob SHAs from the immutable FLT snapshot; scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens in the selected sources.
- Their combined registry-aware import union exposes 47 further theorem modules and one definition. These remain the next frontier; S5 is not complete and external Lean 4.33.1 replay remains outstanding.


### Documentation and bounded closeout policy — 28 December 2026

- Synchronized the README, roadmap, current status, open obligations, claims ledger and session plan with the verified source-audit checkpoint at commit `7dd00c4c2532c7bd55d6086dc80aac8ea37d7b2f`.
- Replaced the stale continuation queue with an operational handoff for the S3 → S4 → S5 → S6 theorem-to-evidence crosswalk.
- Added explicit bounded-audit finish criteria. The 47 theorem modules and one definition exposed by §6.144 are retained as a deferred frontier, not an automatic next pin batch.
- Preserved the S1/S2/S6 SOURCE_AUDITED and S3/S4/S5 PARTIALLY_SOURCE_AUDITED status map.
- Recorded the successful local CI checkpoint (run 52299496811) without presenting it as a replay of the external Lean 4.33.1 proof.


### S3 root-contract matrix and six exact wrapper pins — 28 December 2026

- Added [S3_ROOT_EVIDENCE_MATRIX.md](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md), recording the exact irreducibility/cofixed-line predicates, the Mazur_Frey case split, the specialised p ≥ 17 Mazur/Eisenstein contract and the p = 2 inertia/branch-swap argument.
- Added six theorem-wrapper blob pins fetched and SHA-checked at the immutable external FLT snapshot; their matching solution files were already pinned.
- Added the official bibliographic record for Mazur's 1977 Modular curves and the Eisenstein ideal as a structural comparator only. No exact theorem equivalence is claimed.
- Kept S3 PARTIALLY_SOURCE_AUDITED; lower proof dependencies and hypothesis-level primary-source comparisons remain open. The next bounded matrix task is S4.


### S4 root-contract matrix — 28 December 2026

- Added [S4_ROOT_EVIDENCE_MATRIX.md](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md), recording the exact modularity and residual-modularity predicates, the mod-3/mod-5 irreducibility split, both restricted modularity-lifting contracts, the public 3–5 switch and the two root-proof consumers.
- Recorded the exact squarefree conductor-level output and its conversion into the S5 modular-representation input.
- Distinguished the abstract ThreeFiveSwitchCurve predicate, the public threeFiveSwitchCurve theorem and the separate ThreeFiveSwitchCurveAtThreeConditioned definition. The audited root consumers call the public theorem.
- Listed the direct weight-one/weight-two and deformation/Hecke/patching support wrappers that are not yet represented in the local source-pin registry; no recursive pin batch was added.
- Added page-level Wiles and Taylor–Wiles comparison references. S4 remains PARTIALLY_SOURCE_AUDITED pending content audit of those support bodies and hypothesis-by-hypothesis literature comparison.
- Updated the operational handoff to proceed to the S5 root matrix and S5/S6 output interface.


### S5 q ≡ 1 auxiliary-prime support route (§6.146) — 28 December 2026

- Expanded CastEqOneDescent.roadA: choose a good auxiliary prime q' with p|a_q'(W) and p|q'+1, raise the level at q', handle both q-new and q-old cases, transfer lower-level JZero torsion/support and remove q' through the non-1-mod-p MazurFamilies theorem.
- Added ten exact source pins for auxiliary-prime selection, level raising, the two-new eigenform/lower-level torsion result, JZero support transfer and MazurFamilies lowering. All blob SHAs match the immutable upstream snapshot; text scans found no sorry, admit, axiom or unsafe markers.
- Kept the primary comparison open: the lower-level torsion contract must be compared field-by-field with Ribet Theorem 5.3, and the MazurFamilies/toric-dichotomy input with Theorem 6.1.
- S5 remains PARTIALLY_SOURCE_AUDITED; no complete transitive proof audit or upstream Lean replay is claimed.


### Source-claim and handoff consistency correction — 28 December 2026

- Restored the exact `S3 root-contract matrix` anchor in `FLT-SOURCE-001.next_step`, preserving the S3/S4/S5 matrix references and the newer q ≡ 1 auxiliary-prime route description.
- Kept the integrity test unchanged; no stage status, proof claim or audit boundary was promoted.
- Synchronized the README, current status, roadmap, claims ledger, session plan and next-session handoff with the recorded S5 matrix and the last fully green CI baseline.


### S5 primary-source contract comparison — 28 December 2026

- Added a field-level comparison of the auxiliary q'-removal with Ribet Theorem 6.1, tracing the rank-two Hecke module, local inertia/Frobenius data, toric dichotomy and support-transfer witness through the pinned proof bodies.
- Distinguished this q' != p unramified case from the residual-characteristic p finite-flat/Néron p-step.
- Recorded that the two-new eigenform helper's `HasLowerLevelTorsion` output is not the dimension-two `J₀(N)[m]` conclusion of Ribet Theorem 5.3; no theorem equivalence is claimed, and the exact module/level bridge remains open.
- Kept S5 `PARTIALLY_SOURCE_AUDITED`; no proof, replay, or stage-status claim was promoted.


### S5 residual-characteristic finite-flat comparison — 28 December 2026

- Inspected the exact `IsPeuRamifieeAt` definition and the Frey-specific lemma that supplies p-divisibility of the p-adic discriminant valuation.
- Confirmed that the residual-characteristic p-step uses semistability and constructs a finite, flat, cocommutative Hopf model over `GaloisRep.ratLocalizedAt p` (the ring ℤ_(p)); its algebra-valued points are Galois-equivariantly and additively identified with E[p].
- Traced that model into the finite-flat rank-two Hecke-torsion theorem, the lower-level JZero torsion witness and the Np→N residual-modularity transfer under p²∤M.
- Distinguished the finite-at-p route from the q'≠p unramified route. The external declarations use ℤ_(p); base change to ℤ_p is the standard finite-flat base-change, not a literal restatement in the source declaration.
- Bounded the Ribet 5.3 comparison as a contract mismatch: the two-new helper is not described as an equivalent theorem. S5 remains PARTIALLY_SOURCE_AUDITED; deeper Néron/Raynaud and abq-fibre/Chebotarev branches remain open.


### S5 abq-fibre lower-torsion bridge — 28 December 2026

- Traced the root p-step theorem through the finite-flat/rank-two Hecke-torsion theorem to the Néron-data field `fin_heckeTorsion_detectsLowerLevel`.
- Confirmed that the `JZeroNeronAtPDataOrdV22` constructor receives the `hS1` lower-torsion implication and that the Néron-extension constructor installs it in the structure field later consumed by the rank-two theorem.
- Inspected both cases of `hS1`: a nonzero degeneracy pushforward gives lower-level torsion directly; when both vanish, a non-toric point forces one specialised abq-fibre map to be nonzero.
- Traced the zero-abq contradiction through `trivLocus = toricPts`, obtained from the finite/cardinality upper bound for the zero locus and the matching lower bound for the toric subgroup.
- Traced the nonzero abq map through Hecke compatibility, reduction at good primes and finiteness of the lower-level p-torsion to a nonzero `HasLowerLevelTorsion` witness.
- This closes the previously unspecified abq root transition at static source level. It does not complete the deeper DR-model, Čech/Igusa or Néron/Raynaud support graph, does not run the external Lean build, and does not promote S5 beyond PARTIALLY_SOURCE_AUDITED.

### S5 Frobenius-density selector reconciliation — 28 December 2026

- Inspected the exact q' and p-step good-prime proof bodies: both selectors use the FrobeniusDensity chain, with complex conjugation trace/determinant for q' and residual irreducibility/open-kernel contradiction for the non-Eisenstein p-step prime.
- Traced `FrobeniusDensity.Statement` to the degree-one asymptotic wrapper (`summable_degOne_term` and `degOneSum_add_log_isBigO`) and recorded the analytic lower-source boundary.
- Confirmed that the constructed Néron package supplies `Φ_eisenstein`; the selected Hecke operator is used to remove the corresponding maximal-ideal torsion on the component group.
- Corrected `OPEN_PROBLEMS.md`, the S5 acceptance boundary, the machine stage and claims registries, roadmap and next-session handoff: prime selection and the abq root transition are implemented; remaining work is lower analytic/geometric support. S5 remains PARTIALLY_SOURCE_AUDITED.
- Updated the documented latest green main checkpoint to `ac6de3cc95f7fd3fe0d9a244e05e372a5b1f3ceb`, run `52338187854` (all three jobs passed).
### Degree-one Frobenius-density analytic boundary — 28 December 2026

- Traced the FLT proof bodies for `summable_degOne_term` and `degOneSum_add_log_isBigO`; they are implemented source proofs, not missing analytic branches.
- Recorded the reduction through the ideal-norm Dirichlet series, the prime-ideal degree-one/cut/tail decomposition, and the Dedekind-zeta residue limit.
- Inspected the exact Mathlib pin from the external FLT manifest: the trust boundary is the Dirichlet class-number formula, geometry-of-numbers ideal-count asymptotic, and the generic Abelian theorem for L-series. Exact blob hashes are in S5 matrix §10.6 and `references/PINNED_SOURCES.md` §119.
- Reframed the remaining S5 analytic boundary as an explicit pinned-library trust boundary; the open source work remains the lower geometric Néron/DR/Čech/Igusa/Raynaud and component-group support.
- Preserved all S3/S4/S5 stage statuses and the 47-module §6.144 deferred frontier.

### Frobenius² and finite-to-toric cardinality chain — 28 December 2026

- Inspected the exact FLT proof bodies for Frobenius² fixed-point finiteness, finite kernel-coset representatives, the special-fibre scheme-kernel/rank estimate, Henselian section counting and the factorial scalar step.
- Traced the finite fixed-point result through the modular function field over the finite residue field to the generic Pic0 characteristic-polynomial/resultant theorem.
- Traced the common degeneracy kernel into Frobenius² fixed points using `ribet_coords'`, then to a finite union of torus cosets via the abq-fibre equality criterion.
- Recorded the torus open-and-closed subgroup, the `S.card * m^toricRank` special-fibre rank bound, the Henselian lift to characteristic-zero sections and the factorial annihilator.
- Removed these already-implemented root mechanisms from the open-work list; retained the lower DR/relative-Picard/Igusa/Néron/Raynaud/component-group and supersingular-node/toric-rank boundary.

### S4 direct modularity proof-spine audit — 28 December 2026

- Completed a bounded content audit of 16 direct theorem/solution pairs: p=3 weight-one output; weight-two congruent newform; capped Hecke datum and Frey residual bridge; adic Galois representation; Hecke–Galois datum and residual equivalence; ordinary/flat curve conditions; p=3 and p∈{3,5} patching constructors; deformation rings; R→T; patched modularity; and conductor-level output.
- Added 32 exact theorem/proof blob SHAs and three supporting definition SHAs to `data/source-pins.json` and `references/PINNED_SOURCES.md` §121. Existing ordinary/flat definition roles now identify their shared S4/S5 use.
- Inspected formal local-condition definitions: ordinary and finite-flat p-local conditions, cyclotomic determinant, unramifiedness outside S, and a separate unipotent-inertia predicate in the minimal variants.
- Recorded the Wiles/Taylor–Wiles boundary: formal global residual absolute irreducibility is not the quadratic-restriction condition in Wiles 0.2; current ordinary/flat predicates are not textually Wiles's ramified q≡−1 alternative.
- Preserved S4 PARTIALLY_SOURCE_AUDITED; only exact literature-hypothesis comparison and bounded lower support remain.

### S3 direct Mazur/Eisenstein and p=2 proof-support crosswalk — 28 December 2026

- Pinned 20 direct theorem/solution pairs and five supporting definitions for the finite-invariant, Kummer–Néron/Fppf torsion, cuspidal Hecke/Pic⁰, characteristic-ℓ specialization, Vélu/Tate valuation and p=2 critical-centre/branch layers. The degree-one modular-point pair was already pinned. Added 45 new source pins; the external FLT registry now contains 3,786 files.
- Recorded rational Eisenstein torsion through `KummerPackageV5`, admissible q-primary filtrations and Fppf H⁰/H¹ growth bounds; lower Néron/Fppf constructors remain open.
- Recorded Hecke action on cuspidal divisors (distinct-prime multiplier `1+ℓ`, p-self identity) and Pic⁰ transfer, plus kernel/torsion disjointness.
- Recorded the good-reduction specialization fields and door-v2 composition, degree-one modular-polynomial place, and Vélu discriminant/c₄/product-valuation identities used by Tate's cusp criterion.
- Mapped the p=2 critical-centre/discriminant/torsion-power/chord layer; lower inertia-field automorphism lift and NodeChord slope/residue implementation remain open.
- Kept S3 PARTIALLY_SOURCE_AUDITED and narrowed remaining work to named lower constructors and exact classical hypothesis comparison.


### Bounded source-audit snapshot — 28 December 2026

- Consolidated the S3–S6 root transitions and their exact evidence boundaries in `proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md`.
- Corrected the S3 specialized Mazur-step interface to list five material theorem-level inputs, keeping Hecke commutativity and cusp-place identities as supporting lemmas.
- Recorded the S5/S6 contract precisely: the public nonzero-form existential follows by contradiction with the level-one/level-two weight-two vanishing result; it is not constructed.
- Synchronized the README, current status, roadmap, claims ledger, open obligations, session handoff and machine-readable stage register with the merged S3/S4 crosswalk and current source inventory.
- Classified the 47 theorem-module §6.144 frontier plus one definition as deferred, not as an automatic import batch. Preserved S3/S4/S5 as PARTIALLY_SOURCE_AUDITED.
- The bounded-snapshot main commit `f028a10fd3b8b29ad8129d57dd58e7538923b506` passed exact-SHA Project integrity run `52361660967`; this confirmed the bounded R1-B CI gate without constituting a replay of the external Lean project.
