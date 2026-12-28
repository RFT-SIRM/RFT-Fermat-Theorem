# RFT-Fermat-Theorem — continuation handoff

Snapshot: 28 December 2026  
Repository: https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
Working branch: main  
Pinned external source: anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2

## Start each session

1. Inspect live branch HEAD and latest Actions runs.
2. Read README.md, CURRENT_STATUS.md, ROADMAP.md and this handoff.
3. Open exact pinned external source files before making mathematical claims.
4. §§6.110–6.124 close selected fppf quotient/sheaf and faithfully-flat descent source slices. §6.112 remains conditional on its stated Amitsur-triviality hypothesis. §§6.113–6.123 close the selected algebraic coface/coboundary, tensor/equalizer, Proj, section-ring, module-pullback, unit/tensor coherence and cocycle-symmetry imports; §6.124 pins the geometric root wrapper/solution and verifies all its direct custom theorem/definition imports. §6.125 reviews the already-pinned Néron chart/transition/group-law glue proof bodies; its 19 unique direct custom imports resolve to exact pins. §6.126 reviews the inertia-invariant/generic-fibre bijection and its fixed-field factorization helper; the corresponding source blobs match the registry. These proofs use the supplied Jacobian point equivalence, Galois equivariance and group compatibility as explicit fields. Both are source-body audits, not external Lean replay. Broader S5 obligations remain separate.
5. Inspect the exact diff before each source update.

## Verified foundation

- Exact FLT statement and domain conventions are recorded.
- Complete external Lean formalization and its Mathlib dependency are pinned immutably.
- External independent verification is documented separately; its checker sequence has not been replayed here.
- Local Lean 4.37.1 / Mathlib v4.37.1 checks statement equivalence only.
- Local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- Last verified green CI on `main` before §6.125: `013cfd1943c6ba1a5414437ab8f081f15a29b260`, Actions run [52276410134](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52276410134) completed successfully on that exact SHA. This validates registry consistency, repository tests and the local statement bridge; it does not replay the external Lean 4.33.1 project.
- No independent RFT-SIRM proof of FLT is claimed.
- Sections 6.123–6.124 pin the selected geometric faithfully-flat descent root's source import graph. Section 6.125 audits the Néron chart/transition/group-law proof bodies; see the S5 audit and dependency map. These are selected source-level closures only; broader S5, S3/S4, literature comparison and external replay gates remain open.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.125 cover source-audited Hecke/Abel–Jacobi, Cech/Leray/Proj, genus/Riemann–Roch, Henselian/regular-local, Hartogs/stalk, relative-group-law image, selected fppf quotient/sheaf, faithfully-flat cocycle descent, and Néron chart/transition/group-law gluing. §6.125 inspects the exact Néron-glue and chart-group-law proof bodies and confirms their direct custom imports are pinned. Other fppf branches, remaining chart-data/model-specific hypotheses, deeper Mathlib foundations, special-fibre, Frobenius/abq, literature comparison and external replay remain open. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. §§6.72–6.77 close selected cell-dissection/paired-cell source imports, and §6.78 records the raw reciprocity sign/hypothesis audit. Continue the remaining S5 Mathlib PID/free-module, dual-basis, determinant, quotient-cardinality and Noetherian dependencies beneath the character-lattice/Gram-map/component-group/Kirchhoff-count chain. §§6.104–6.108 close selected Henselian/regular-local, Neron chart-overlap/inertia, Hartogs/generic-image and relative-group-law image/closed-immersion source slices. §6.109 closes the selected Cohen–Macaulay depth/height direct-import chain beneath diagonal-difference extension. The fppf kernel-pair descent, saturated quotient/action and sheaf-comparison proofs remain open, as do other group-law chart-data and open-overlap inputs outside the selected §6.125 construction, deeper Mathlib transitive foundations, fppf, reduction/Frobenius/abq, and the literature/external Lean replay gates.
5. Continue S5 with deeper constant-field reduction and place/valuation foundations beneath §§6.95–6.99, then Frobenius/decomposition and the abq-fibre/reduction-surjectivity/degeneracy branches. Keep Hartogs/sheaf gluing, fppf descent, deeper Mathlib foundations, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean 4.33.1 replay as separate gates.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue from the current `main`; do not create a side branch or change branch configuration unless explicitly requested. Do not mark S5 complete until all dependency, literature-comparison and full-replay acceptance gates are met.


5. Section 6.88 adds the proper Cech-finiteness theorem/proof pair, four helper theorem/proof pairs, and two OModule-presheaf definitions (12 pins). The proper theorem requires a Noetherian base, a proper morphism, and a coherent/quasicoherent O-module presheaf. Its proof uses Noetherian induction on closed supports, reduces to integral closed subschemes, applies closed-immersion pushforward/preimage transport, and proves the integral unit-presheaf case using projective-space Cech/Leray machinery. The four helper solution headers expose 23 further custom imports; the next pass must fetch exact source files, record exact upstream blob SHAs, inspect their theorem contracts and recurse through their solutions. Keep S5 PARTIALLY_SOURCE_AUDITED and full external Lean 4.33.1 replay separate.

## Next S5 acceptance branch

The proper-Cech/Leray/projective-Cech dependency slice across §§6.88–6.91 is pinned at the inspected custom-import boundary. Section 6.92 adds the exact `inertiaDegAlong_eq_one_laurentBaseChange` theorem/solution pair (2 pins), closing the only unpinned custom import found in the selected `heckeDivBar_single_pt` proof header. The direct custom imports observed across the selected Hecke map-domain and prime-level-input solution headers now resolve to pinned modules. Sections 6.93–6.94 review their proof bodies and the Abel–Jacobi converse; the converse's five selected solution headers have no missing direct custom imports. Do not mark S5 complete: continue the constant-field divisor/place/genus/Riemann–Roch/valuation branch, Frobenius/decomposition and abq-fibre/reduction-surjectivity/degeneracy obligations. Keep Hartogs/sheaf gluing, fppf kernel-pair descent, remaining Mathlib foundations, Chebotarev/Eisenstein/Ribet comparison and the external Lean 4.33.1 replay as separate acceptance gates.


## S5 Hecke divisor-map support (§6.92)

The new pin `Theorems/Thm_ModularCurve_inertiaDegAlong_eq_one_laurentBaseChange.lean` and its P2M solution close the only missing custom import found in the inspected single-place Hecke divisor-action proof. Its contract assumes an algebraically closed coefficient field, an integral algebra map between the Laurent-base-change modular-function fields, and a place on the target; the solution reduces the inertia-degree identity to the degree-one-place theorem. The three direct custom imports of this solution (`HeckeOperator`, modular-function-field/full equality, Laurent-base-change equality, and the algebraically closed place-degree input) are already represented in the source registry (the `HeckeOperator` definition is shared with an earlier audit stage).

The next step is content-level review of `ComplexPlaceDictionary.exists_mapDomain_eq_heckeDivBar_abelJacobi_sub_mem_periodLattice` and `heckeInputsAlong_of_prime`. Keep the prime-level hypotheses explicit: alpha/beta integrality, both finite-along properties, the ramification–inertia identity, the norm formula, characteristic-zero separability and the principal-divisor instance. No full upstream Lean replay has been performed.


## S5 Hecke and Abel–Jacobi content audit (§§6.93–6.94)

Section 6.93 records the content review of `ComplexPlaceDictionary.exists_mapDomain_eq_heckeDivBar_abelJacobi_sub_mem_periodLattice`: the lift on `ℍ` is the sum of Hecke-matrix translates (plus the diagonal translate when `ℓ ∤ N`); the pointwise `heckeDivBar_single_pt` identity gives the mapDomain equality; a primitive for each weight-two cusp form identifies periods with endpoint differences; and the lift/dual-Hecke difference is a constant multiple of the Abel–Jacobi value at the base point. The degree-zero condition makes the coefficient sum zero, so the correction vanishes. `heckeInputsAlong_of_prime` is checked as a bundle of alpha/beta integrality, finite-along hypotheses, a beta fundamental ramification–inertia identity, an alpha norm formula, characteristic-zero separability and the principal-divisor instance.

Section 6.94 records the converse `isPrincipal_of_abelJacobi_mem_periodLattice`. Its intermediate meromorphic theorem produces a Gamma0-invariant function with nonzero cusp limits and the prescribed ramification-weighted orders. The construction first obtains a slash-invariant residue form and a meromorphic function with multiplier character; a cusp form and its equivariant primitive supply the exponential correction that kills this character without changing meromorphic orders. The final proof realizes the invariant function as an element of the Laurent-base-change modular-function field, rules out the zero element using the order at `I`, identifies valuations at dictionary places by the meromorphic-order formula, and proves zero order outside their range using the realization-tends-to-zero criterion.

The five selected converse solution headers have all direct custom imports pinned in the current registry. A source-text scan of the reviewed Hecke/converse wrapper and solution files found no `sorry`, `admit` or local `axiom` tokens. These are source-level content checks, not Lean compilation or external kernel replay. The next open source frontier is constant-field arithmetic, Frobenius/decomposition and the abq-fibre/degeneracy branches.


## S5 constant-field principality descent (§6.95)

Section 6.95 pins the theorem/solution pair `mem_span_range_algebraMap_of_constantFieldExtension` and its consumer `Divisor.isPrincipal_of_constantFieldExtension` (4 exact pins). The span criterion assumes both fields are curves over algebraically closed constant fields, characteristic zero on the lower constants, finite function-field extensions generated by a transcendental element, and `F'` generated over `K'` by the image of `F`. If `z ∈ F'` is integral at every place not lying over a place of `F`, it lies in the `K'`-span of the image of `F`. Its solution constructs a finite basis over `K(x)`, base-changes it to `K'(x')`, uses the trace-dual basis, and proves the trace coefficients are regular at every non-lifted place.

The parent principality theorem additionally assumes the upper divisor is principal, its coefficients agree with the lower divisor at every lifted place, and vanish at every place outside the lifted image. Its proof obtains the unique lift of each lower place, applies the span criterion to the principal generator, chooses a nonzero lower-field coordinate, uses the Gauss valuation inequality to dominate the lower divisor by a principal divisor, then concludes from an effective degree-zero difference. The other direct imports observed in the helper solution are already pinned. Next recursively inspect the four place/valuation helper solution bodies listed in `audit-status.json`; no full external Lean replay is implied.


## S5 genus comparison under constant-field extension (§6.96)

Section 6.96 pins both inequalities proving `genusFF K F = genusFF K' F'` under algebraically closed constants, curve hypotheses, finite-type function-field generators and the condition that `F'` is generated over `K'` by the image of `F`.

The `genusFF_le` proof shows `genusFF K' F' ≤ genusFF K F`: it establishes that constants are exactly the base field by the all-places-zero criterion, obtains the Riemann–Roch genus/index package on both sides, lifts a divisor with zero index of speciality, and compares degree and `ell` dimensions after mapDomain. The reverse `le_genusFF` proof starts from a Stichtenoth genus divisor with zero index downstairs, maps it to the extension, preserves degree and Riemann–Roch dimension, then applies the nonnegative speciality-index bound upstairs.

The two solutions expose six next imports (wrapper and solution still unpinned):
- Theorems/Thm_AlgebraicCurve_Place_exists_comap_algebraMap_eq_of_constantFieldExtension_of_isAlgClosed.lean — upstream blob 3b260290746ca8a6f28d2ffee45fb9c6b396b75d
- Theorems/Thm_AlgebraicCurve_ell_mapDomain_eq_of_constantFieldExtension_of_isAlgClosed.lean — upstream blob 060ac62c844a18df06b4cecc0f997f490e5ac4bc
- Theorems/Thm_AlgebraicCurve_exists_indexOfSpecialty_mapDomain_eq_zero_of_constantFieldExtension_of_isAlgClosed.lean — upstream blob 04c590e15c7119eb737918c4f2bc3c8a5628e629
- Theorems/Thm_AlgebraicCurve_indexOfSpecialty_eq_zero_of_genusReached.lean — upstream blob 817a68cf44354c63e5172e7b272d47057d47a81c
- Theorems/Thm_AlgebraicCurve_Place_deg_eq_one_of_isAlgClosed_of_finite.lean — upstream blob c670d924e5ef5e3ddecf76c3cd08d87501088ab6
- Theorems/Thm_AlgebraicCurve_finiteDimensional_lSpace.lean — upstream blob ac1d65646ef4048bc38dee9d2f9dff211a9adeb9

These six are direct imports only; recurse through their paired solutions and preserve their exact place, degree, divisor and Riemann–Roch hypotheses.


## S5 genus comparison and Stichtenoth divisor support (§6.97)

Section 6.97 adds seven theorem/solution pairs (14 exact pins): both inequalities comparing `genusFF` under constant-field extension; unique place lifting; Riemann–Roch `ell`/mapDomain invariance; existence of a divisor with zero transported index of speciality; the genus-reached index-zero criterion; degree-one finite residue places; finite-dimensionality of divisor L-spaces; and a Stichtenoth single-place genus-reached helper.

The newly pinned solutions leave six unpinned direct theorem wrappers:
- Theorems/Thm_AlgebraicCurve_linearIndependent_of_constantFieldExtension_of_isAlgClosed.lean — upstream blob 2cf995f8d67dee4d317a39941e5aac49162ec81d
- Theorems/Thm_AlgebraicCurve_Place_exists_toValuationSubring_eq_comap_ringHom_of_isSeparable.lean — upstream blob 3fcae882f984edc3cc5ba17be2d35722cbe29e9a
- Theorems/Thm_AlgebraicCurve_exists_finiteDimensional_isSeparable_adjoin_of_constantFieldExtension_of_isAlgClosed.lean — upstream blob 8c8d33f4a5a9b5f720c0680971b4bbcf3c440e4e
- Theorems/Thm_AlgebraicCurve_mem_span_range_algebraMap_of_constantFieldExtension_of_isAlgClosed.lean — upstream blob bea194d79386ab62b4c7a8ffe354352b9755ad42
- Theorems/Thm_AlgebraicCurve_lSpace_mapDomain_subset_span_image_lSpace_of_constantFieldExtension_of_isAlgClosed.lean — upstream blob 7eb066c97dbc8c629e9acd19af1bfe3f427170ea
- Theorems/Thm_AlgebraicCurve_exists_indexOfSpecialty_nsmul_single_eq_zero_of_genusReached.lean — upstream blob 2dd71c3563a25b79b072c56cd0ef6c739c7a1687

The six represent constant-field linear independence, separable valuation-subring extension, finite-dimensional separable adjunction, the algebraically closed constant-field span criterion, L-space mapDomain span inclusion, and the index-zero multiple-of-a-single-place criterion. Inspect the wrapper contracts and paired solutions before extending the registry. These are direct imports only; recursive descendants may add further work.

The six wrappers listed above were subsequently pinned with their paired solutions in §6.98. Recursive inspection then found the Riemann–Roch coefficient-recovery and valuation-order helpers, both pinned in §6.99. The section above records the §6.97 checkpoint; it is not the current open frontier.


## S5 constant-field genus and Riemann–Roch support (§6.98)

Section 6.98 adds seven theorem/solution pairs (14 exact pins): preservation of linear independence under constant-field extension; construction of a place by pulling back a valuation subring along a separable finite-type field map; existence of a separable finite-dimensional transcendental generator; the trace-span criterion; L-space mapDomain span inclusion; a zero-index multiple of a single place; and finite-dimensionality of the omega space for a genus-reached divisor.

These close the six §6.97 theorem imports and add the omega-space finite-dimensionality lemma required by the single-place branch. The new L-space proof exposes one direct next import:

- `Theorems/Thm_AlgebraicCurve_mem_riemannRochSpace_of_sum_basis_smul_algebraMap_mem_mapDomain.lean` — wrapper SHA `567398ca76ddaa24015b4d00488e7f52c6698949`; solution SHA `ac99daeeb7e62801c8d22ded02ab7767adcbfb18`.

That solution imports the next valuation-sum inequality theorem:

- `Theorems/Thm_AlgebraicCurve_Place_ord_sum_algebraMap_mul_le_ord_of_linearIndependent_of_constantFieldExtension.lean` — wrapper SHA `1c34901fede569a948ef21c067e19de09ec9ded2`; solution SHA `222e350c6e8bd17974c36402a361b433370a8bc5`.

The second helper's other direct project imports (Place valuation membership/ordering and divisor/curve definitions) are already pinned. Inspect both contracts and full solution bodies before extending the registry.

Both pairs listed as the next imports at the §6.98 checkpoint were subsequently inspected and pinned in §6.99. Their selected constant-field genus/Riemann–Roch solution headers now have no observed unpinned direct custom theorem imports.


## S5 Riemann–Roch coefficient and valuation-sum support (§6.99)

Section 6.99 adds two theorem/solution pairs (4 exact pins) exposed by the §6.98 L-space mapDomain solution:

- `mem_riemannRochSpace_of_sum_basis_smul_algebraMap_mem_mapDomain` proves coefficient-wise membership in the lower Riemann–Roch space from an upper L-space linear combination, under the linearly independent coefficient-family hypothesis.
- `Place.ord_sum_algebraMap_mul_le_ord_of_linearIndependent_of_constantFieldExtension` proves the required nonvanishing and valuation-order bound. Its other direct custom theorem imports are the already pinned place-order membership lemmas.

Together with §§6.97–6.98, the selected constant-field genus/Riemann–Roch solution headers have no observed unpinned direct custom theorem imports. The source scan over the nine selected pairs covers 3,794 lines and found no `sorry`, `admit` or local `axiom` declarations. This remains a source-level audit: no external Lean 4.33.1 replay is claimed. The next S5 work is deeper constant-field reduction/place/valuation foundations, then Frobenius/decomposition and abq-fibre/reduction-surjectivity/degeneracy. Hartogs/sheaf gluing, fppf descent, Mathlib transitive closure, literature comparison and external replay remain separate gates.


## S5 Henselian finite-part idempotent decomposition (§6.101)

Section 6.101 adds one theorem/solution pair (two exact pins) for the Henselian decomposition of a finite-type quasi-finite algebra into a finite open-and-closed part and a complementary part avoiding the closed point. Its 241-line proof uses the already pinned unique idempotent-lift theorem modulo a finite quotient; the latter's étale-lifting dependency is also already pinned. Related finite-part Hopf-algebra, global-sections and relative-group-law kernel interfaces were checked and did not require duplicate pins.

The new pair's 254 source lines contain no `sorry`, `admit` or local `axiom` declarations. This is direct-import source auditing, not a Lean compile or external replay. Next, continue the deeper standard-smooth/Henselian lifting and the finite scheme-kernel section-count/special-fibre flatness proofs, then reduction, supersingular-place and Frobenius/decomposition descendants. The geometric abq fibre/degeneracy, Hartogs/fppf, wider Mathlib, literature comparison and external Lean 4.33.1 replay remain separate open gates. S5 remains PARTIALLY_SOURCE_AUDITED.




## S5 polynomial Henselian regular-local criterion (§6.104)

Section 6.104 adds six theorem/solution pairs (12 exact pins) for the selected polynomial regular-local criterion over a Henselian DVR and five direct helpers. Their source contracts retain formal smoothness, formal unramifiedness, essential finite type and residue-field compatibility. The three additional direct support wrappers—smooth-point Hensel lifting, regular-local domain and complete orthogonal idempotents—were already pinned. No unpinned direct custom theorem or definition import remains in the selected solution headers. Broader standard-smooth/Henselian lifting and Mathlib transitive dependencies remain open; no external Lean replay is claimed.




## S5 Neron chart-overlap, inertia and smooth-stalk source dependencies (§6.105)

Section 6.105 adds six complete theorem/solution pairs plus the missing solution body for one already-pinned wrapper (thirteen exact pins) beneath the existing Neron-glue chain. This covers the inertia-fixed DVR subring and valuation/inertia equivalences, the maximal ideal and inertia subgroup in a finite Galois ring of integers, prime-localized domain/normality of smooth and etale algebras, and section lifting from a local Spec-stalk. The selected proof headers have no unpinned direct custom theorem or definition imports. This closes the selected direct import frontier only; deeper Mathlib scheme-gluing/pullback and relative-group-law correction/overlap proof graphs remain open.




## 30. Affine Hartogs extension, height-one fraction-field criterion and local-to-global gluing (§6.106)

The Hartogs theorem `AlgebraicGeometry.existsUnique_extension_to_affine_of_isIntegrallyClosed_stalk` assumes an integral locally Noetherian source whose stalks are integrally closed domains, an affine target, and an open subset containing every point with stalk Krull dimension at most one. It proves a unique extension from that open to the entire source.

Its 423-line solution is explicit. On an affine scheme it identifies stalks with localizations at prime ideals, proves integral closure of the section ring by checking localizations at maximal ideals, and applies the height-one fraction-field criterion to extend sections across the complement. It then constructs integral affine neighbourhoods for a general source, proves uniqueness on dense overlaps, checks compatibility of the affine pieces on their intersections, and assembles the global morphism through `Scheme.Cover.glueMorphisms`.

The only direct custom theorem imported by that solution is `IsIntegrallyClosed.exists_algebraMap_eq_of_forall_height_eq_one`; the solution of that criterion uses the pinned `IsIntegrallyClosed.height_eq_one_of_mem_associatedPrimes` theorem. The rational-map result `Scheme.RationalMap.exists_specializes_ringKrullDim_le_one_of_not_mem_domain` is a separate pinned wrapper/solution pair and imports only the Hartogs wrapper; it constructs a specialization outside the rational-map domain with stalk dimension at most one. All six theorem/solution files have exact registry SHA matches and no unpinned direct custom theorem or definition import. No new pins were needed.

This closes the selected affine Hartogs and local-to-global sheaf/cover source path at the direct-import boundary. Deeper Mathlib Noetherian, normality, associated-prime, height-one and scheme-theoretic foundations remain outside this source-level closure; full upstream Lean 4.33.1 replay is still a separate gate.




## S5 generic-graph image, birational DVR-stalk and fromSpecStalk chart extension (§6.107)

Ten theorem/solution pairs and one supporting definition (21 exact source pins) now cover the selected direct-import path from the scheme-theoretic image and generic-point stalk isomorphism through birational DVR-stalk, local index-one extension, fromSpecStalk spreading and chart-neighbourhood extension. Their observed custom imports resolve to these entries or previously pinned generic-fibre, smooth-stalk, irreducible-component and Neron endomorphism-extension sources. The topology constructible-image helper is proved by self-contained Boolean-sublattice induction. This closes the selected direct source-import boundary only; the broader relative-group-law correction and open-overlap chart proof graph, fppf and deeper Mathlib scheme-theoretic transitive foundations remain open.




## S5 relative-group-law closed range/image/closed immersion support (§6.108)

Four theorem/solution pairs (8 exact pins) now cover closed range of a relative-group-law homomorphism, a closed-immersion criterion for mono maps with reduced source, the induced relative group law on the scheme-theoretic image of a flat quasi-compact map, and the nonempty flat open-preimage helper. Their selected direct custom theorem imports resolve to this set or prior pins. The generic-flatness helper's only custom import is the already-pinned `Module.Flat.exists_ne_zero_flat_localization_tensorProduct`. No unpinned direct theorem/definition imports or unsafe declaration tokens were found. The broader correction/cocycle and open-overlap chart-gluing proof remains open.


## 35. Cohen–Macaulay depth, local dimension and prime-height chain (§6.109)

The diagonal-difference extension proof imports the Cohen–Macaulay quotient-height theorem, regular-local depth equality, a regular-local dimension/height formula and stalk dimension controls. The selected Cohen–Macaulay theorem's proof previously had four unpinned direct custom imports; the Ideal-height helper opened one further local dimension-drop theorem. Section 6.109 pins those five missing theorem/solution pairs.

The resulting chain now contains exact sources for the depth-at-associated-prime bound, regular-element depth decrement, quotient-module depth invariance, prime-height decrement and local Krull-dimension decrement. The three Module proof bodies depend on the already-pinned Patching_SystemTypes definition; the Cohen–Macaulay proof consumes the already-pinned Patching_CohenMacaulayOfDim definition; the Ideal proof consumes the local dimension-drop pair added here. The selected direct import frontier is closed. The fppf kernel-pair quotient/action/descent graph beneath diagonal-difference extension remains the next open branch.



## S5 Cohen–Macaulay and regular-local depth/height source closure (§6.109)

Five theorem/solution pairs (10 exact pins) now close the direct custom import chain beneath the Cohen–Macaulay quotient-height theorem and diagonal-difference extension. The pairs cover local dimension drop by a parameter, depth bounds at associated primes, depth decrement for regular elements, quotient-module depth invariance, and prime-ideal height decrement. The Cohen–Macaulay solution's imports are covered by these four helpers plus the already-pinned Cohen–Macaulay definition; the Ideal helper imports the newly pinned local dimension theorem; Module depth solutions import only the already-pinned Patching_SystemTypes definition. All source files were checked at the exact external snapshot, and no `sorry`, `admit` or local `axiom` token was found. Fppf kernel-pair descent remains open.


## 36. Fppf action, kernel-pair quotient and saturated-slice source chain (§6.110)

Section 6.110 adds 38 theorem/solution pairs and the `RelativeGroupLawAction` definition (77 exact pins). The selected chain covers the action-shear equivalence relation, étale finite-locally-free slice relations, saturated quotient opens, affine quotient construction, local fppf quotients, scheme-level gluing, and the global quotient map whose self-pullback is the action kernel pair and which satisfies the coequalizer property. Its recursively exposed flatness, local Noetherianity/finite-presentation, affine/étale slice, finite-equivalence-relation pushout, locally-quasi-finite, Kähler and stalk-maximal-ideal dependencies are pinned. The selected direct custom-import boundary is closed; general fppf sheaf descent and deeper Mathlib foundations remain open.



## S5 fppf action, kernel-pair quotient and saturated-slice source closure (§6.110)

Thirty-eight theorem/solution pairs and one supporting definition (77 exact pins) now cover the selected fppf quotient of the closed-subgroup action. The graph runs from the action-shear equivalence relation and étale finite-locally-free slice relations through saturated local quotient opens, affine quotient construction, and scheme-level gluing of local fppf quotients. The global quotient theorem constructs a flat, locally-finitely-presented, quasi-compact, surjective map whose self-pullback is the action kernel pair, together with the coequalizer property.

The recursively inspected support includes flatness under affine/faithfully-flat composition, locally Noetherian and finite-presentation transfer, affine neighbourhoods for finite maps, finite-locally-free equalizer/pushout rings, étale/formally-unramified stalk criteria, locally-quasi-finite finite restrictions, Kähler-differential bases, stalk maximal-ideal comparisons and the relative-group-law germ correction. The `RelativeGroupLawAction` definition is now pinned with this graph. The selected solution headers have no unpinned direct custom theorem/definition imports. This closes this selected action/kernel-pair quotient source path only; general fppf sheaf descent for other actions and deeper Mathlib transitive foundations remain open.


## 37. Small-fppf representable and commutative relative-group-law section sheaf (§6.111)

Section 6.111 pins the fppf site/cohomology definition, the representable-Yoneda sheaf theorem/solution on the small fppf site and the commutative relative-group-law sections-as-a-sheaf theorem/solution. The group law operations, restrictions and integer multiples are preserved by the section equivalence. The selected imports now close; general fppf sheaf descent and Amitsur/cocycle module descent remain open.


## 38. Fppf Amitsur-triviality and section descent (§6.112)

Section 6.112 pins the root section-existence theorem, five theorem/solution helpers and five support definitions (17 entries). The theorem assumes a short-exact sequence of fppf abelian sheaves and Amitsur triviality over every faithfully-flat finite-presentation ℤ-algebra; under this assumption it constructs a splitting section. The selected direct imports are closed. This does not prove Amitsur triviality for arbitrary sheaves or close the separate faithfully-flat module/line-bundle cocycle descent branch.



## S5 fppf Amitsur-triviality section-existence source chain (§6.112)

Seventeen exact source pins now close the selected `exists_section_of_fppfAmitsurTrivial` direct import chain: the root theorem/solution; the finite-cover refinement, finite-product fppf sheaf bijectivity, singleton product-Spec precoverage, faithfully-flat Amitsur equalizer/unique-section and Spec ℤ unit-section helper theorem/solution pairs; and the FppfKummerProp17, FppfAmitsurTrivial, DescentCofaces, FppfCohomologyLES and FppfGmRepresentable definitions. The root result assumes a short-exact sequence of fppf abelian sheaves ending in the constant ℤ sheaf and Amitsur triviality on all faithfully-flat finite-presentation ℤ-algebras; under that hypothesis it constructs a splitting section. The selected direct custom theorem/definition imports are closed. This does not prove the Amitsur-triviality hypothesis in general or close other faithfully-flat cocycle/module/Picard descent consumers.


## 39. Faithfully-flat DescentCofaces cocycle/coboundary criterion (§6.113)

Section 6.113 adds ten theorem/solution pairs (20 exact source pins) for `Algebra.DescentCofaces.exists_finite_flat_unramified_nonempty_ringHom_iff_isCoboundary`. Under p ≠ 0, faithful flatness of A over ℤ and the stated locally constant ZMod p coface-cocycle condition on `PrimeSpectrum (R₂ ℤ A)`, the theorem constructs a finite, flat, formally unramified ℤ-algebra B and characterizes the existence of a ring map B → ℤ by whether the cocycle is a coboundary on `PrimeSpectrum A`.

The selected direct import graph covers four PrimeSpectrum fibre/idempotent helpers, two faithfully-flat Module helpers, an equalizer-locus base-change theorem, a formally-unramified integer-point criterion and the NumberField rank-one support. All 20 blobs are pinned at the exact external snapshot; the pre-existing `Def_Algebra_DescentCofaces` pin is reused. No unsafe declaration tokens were found in the ten inspected solution bodies. This is source inspection, not an external Lean 4.33.1 replay.

Next inspect the larger geometric `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle` consumer and its line-bundle/Picard dependencies. Do not mark the whole module/line-bundle descent branch closed based on this algebraic coface criterion. S5 remains PARTIALLY_SOURCE_AUDITED.


## 40. Geometric faithfully-flat descent tensor and graded-algebra support (§6.114)

Section 6.114 pins three direct theorem dependencies of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`: the faithfully-flat graded tensor equalizer; the tensor descent-datum comparison identity from pure tensors; and the graded-algebra tensor-product lift from componentwise base-change. Their three theorem wrappers and three solutions have exact blob-SHA matches at the upstream snapshot. The equalizer solution reuses the `Module.FaithfullyFlat.isBaseChange_eqLocus_of_descentDatum` theorem pinned in §6.113; the other two solution bodies contain no direct custom theorem/definition imports. No unsafe declaration tokens were found in the inspected solutions.

This does not close the root geometric descent theorem. Its solution still has twelve other direct theorem imports and three custom definitions not yet pinned. The root's section-ring/Proj construction, invertible-module descent, and RelativePicard dependencies remain open. Next continue from the remaining direct imports, preserving the exact root hypotheses. S5 remains PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay is claimed.


## 41. Geometric faithfully-flat descent graded-subalgebra and Proj support (§6.115)

Section 6.115 pins two more theorem/solution pairs directly imported by the geometric faithfully-flat cocycle-descent solution. The first proves existence of a graded algebra structure on the equalizer subalgebra and componentwise base-change from the equalizer bijectivity and homogeneous-component closure hypotheses. The second proves the irrelevant homogeneous ideal of the target is contained in the image of the source irrelevant ideal when each positive-degree component is spanned by images. Both solutions have no further direct custom theorem/definition imports. The inspected bodies contain no unsafe declaration tokens.

The root geometric descent solution still has ten direct theorem imports and three custom definitions not pinned; its section-ring/Proj and invertible-module/RelativePicard descent remains open. No external Lean 4.33.1 replay is claimed. S5 remains PARTIALLY_SOURCE_AUDITED.


## 42. Geometric descent Proj pullback and homogeneous-localization support (§6.116)

Section 6.116 pins the direct Proj-map pullback theorem used by the geometric faithfully-flat cocycle-descent solution, together with its homogeneous-localization pushout helper. The Proj theorem shows the square induced by the graded algebra map and base change is a pullback under componentwise graded base-change and irrelevant-ideal inclusion hypotheses. Its solution imports only `HomogeneousLocalization.Away.isPushout_map_of_isBaseChange`; the helper solution has no further custom theorem/definition imports. All four source blobs match the exact pinned upstream snapshot. No unsafe declaration tokens were found in the selected solutions.

Nine other theorem imports and three custom definitions remain in the geometric root solution. The broader section-ring/Proj construction, invertible-module/RelativePicard descent and external Lean 4.33.1 replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## 43. Module ProjPresentation base-change and section-action support (§6.117)

Section 6.117 pins the `Scheme.Modules.ProjPresentation.exists_baseChange_of_isPullback` theorem/solution, the definition `Def_AlgebraicGeometry_ModulesProjPresentation`, and the supporting `Scheme.Modules.bijective_smul_unit_app_of_bijective_smul` theorem/solution. The definition imports only `Def_AlgebraicGeometry_ProjSpace`, already pinned. The ProjPresentation solution uses the two already pinned ProjSpace map/pullback theorem pairs and the new section-action pullback helper. The helper's solution has no additional direct custom theorem/definition imports. All five source blobs match the exact upstream snapshot.

This closes one direct ProjPresentation theorem import and the corresponding definition/helper support. The geometric root solution still has eight other direct theorem imports and two custom definitions unpinned. The remaining section-ring/Proj, invertible-module/RelativePicard descent and external Lean 4.33.1 replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## 44. GradedOAlgebra canonical-map Proj composition graph (§6.118)

Section 6.118 closes the complete selected source-import graph for `AlgebraicGeometry.GradedOAlgebra.IsCanonicalToProj_comp_map_eq_comp`. It pins the root theorem/solution pair, four intermediate theorem/solution pairs (basic-open preimage equality, composition over a commutative square, composition with `Proj.map`, and the composed-map basic-open preimage identity), the `Proj.basicOpen_mul_eq_basicOpen_awayToSection` theorem/solution pair, and the four custom definitions `ModulesSectionsTensorV2`, `ModulesPullbackMonoidalV2`, `GradedOAlgebraSectionRing`, and `GradedOAlgebraToProj`. The two module V2 definitions reuse lower module/sheaf definitions already pinned; the commutative-square helper reuses the §6.117 scalar-action theorem. The selected direct custom theorem/definition imports are therefore closed. The inspected solution bodies contain no unsafe declaration tokens.

This closes one of the remaining direct theorem imports of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`. Seven other direct theorem imports remain, and the geometric root solution itself has not yet been pinned/replayed. S5 remains PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay is claimed.


## 45. Section-ring pullback and invertible-module reconstruction for includeLeft/includeRight (§6.119)

Section 6.119 closes both symmetric section-ring pullback imports `GradedOAlgebra.IsSectionRing.exists_algHom_bijective_lift_of_isPullback_includeLeft` and `...`includeRight`. Their solutions share the section-ring value/pullback and flat componentwise base-change criteria. The graph pins tensor-power section/unit/scalar compatibility, tensor-section pullback, invertible-module tensor-section equivalence under flat pullback, compatible local-map equality, affine-open preimage and separated-intersection criteria, section-linear-equivalence base change, affine-preimage/pushout support, locally-trivial O-module quasi-coherence, and monoidal tensor/tensor-power invertible-module support. The O-module presheaf and Kaehler-module definitions are also pinned. The `Scheme.Modules.exists_isFrameOn_of_pullback_iso_unit` and `Scheme.Modules.isLocalization_basicOpen_of_locallyTrivial` theorem/solution pairs were already in the registry and are reused.

This section adds 42 exact pins: 20 theorem/solution pairs and two definitions. The 46-path graph includes four reused source paths from two pre-existing theorem/solution pairs. A custom-import scan of the 20 new solution bodies resolves every custom import to the new set or the pre-existing registry. All newly pinned source files match the pinned upstream blobs and contain no `sorry`, `admit` or local `axiom` token. Five direct theorem imports remain in the larger geometric root solution; this does not itself prove or externally replay that root theorem. S5 remains PARTIALLY_SOURCE_AUDITED.


## 46. Section-ring construction and tensor-section monoidal support (§6.120)

Section 6.120 closes the direct root import `AlgebraicGeometry.GradedOAlgebra.exists_isSectionRing` with its FrameOn/tensor-section support graph. It pins the theorem/solution pair for the section-ring construction; invertible-module FrameOn monoidality; FrameOn preservation for tensor powers and tensor sections; tensor-power addition compatibility; right-unitor and associator on tensor sections; and sheafify multiplication on tensor sections. The associator proof reuses the sheafify helper and the previously pinned tensorHom pair; other helper solutions use existing module/sheaf definitions and inverse-image monoidal support. All eight theorem/solution pairs have exact blob SHA matches and the selected solutions contain no `sorry`, `admit` or local `axiom` token.

Four direct theorem imports remain in the larger geometric root: canonical-to-Proj construction, canonical-to-Proj isomorphism, invertible-module cocycle pullback and section-ring cocycle symmetry. S5 remains PARTIALLY_SOURCE_AUDITED; this is source-import closure, not external Lean 4.33.1 replay. Current source inventory: 3,091 external FLT pins, 2,982 S5 paths and 108 Mathlib pins.


## 47. Canonical-to-Proj construction and isomorphism support (§6.121)

Section 6.121 closes the direct root imports `GradedOAlgebra.IsSectionRing.exists_isCanonicalToProj` and `GradedOAlgebra.IsCanonicalToProj.isIso`. It pins their two theorem/solution pairs together with thirteen supporting theorem/solution pairs: the section-ring closed-immersion/frame-generation criterion; section-ring scalar-power identity; frame scalar-unit criterion; global-sections Proj map formula; Proj basic-open hom ext; FrameOn over an iSup; canonical-map basic-open preimage; section scalar-power map identity; two vanishing-power criteria; local basic-open restriction isomorphism; universal closedness; and dense range. Their imports close using the already pinned GradedOAlgebra/Proj definitions, §6.118 Proj basic-open product helper, §6.120 FrameOn tensor-sections support, §6.119 local-map compatibility, and pairs within this section. All fifteen source pairs match the pinned upstream blobs and the inspected solutions contain no `sorry`, `admit` or local `axiom` token.

Two direct theorem imports remain in the geometric root: invertible-module cocycle pullback and section-ring cocycle symmetry. The root wrapper/solution itself and external Lean 4.33.1 replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED. Current source inventory: 3,121 external FLT pins, 3,012 S5 paths and 108 Mathlib pins.


## 48. Invertible-module cocycle pullback and faithfully-flat descent support (§6.122)

Section 6.122 closes the direct root theorem `Scheme.Modules.IsInvertible.exists_isInvertible_pullback_iso_of_cocycle_of_isPullback` with fifteen theorem/solution pairs. The graph covers the affine faithfully-flat descent-data isomorphism, the CommRingCat tensor-product pushout, cocycle descent-data object equality, generic pseudofunctor stack descent, affine-module descent, open-cover stack, invertible-module descent-data map bijectivity, tilde pullback/Spec-isomorphism compatibility, faithful-flat cocycle equalizer submodule, rank-one projective tilde invertibility, open-cover map bijectivity/essential surjectivity and flat-surjective unit map criterion. Lower helpers already in the registry are reused: isIso-from-tildeGamma, projective/finite section criteria, rank-one finrank base-change, and the NeronModelPropertyBundleCarrier, RelativePicard, ModulesTildePullback and DescentCofaces definitions.

All fifteen source pairs match the exact upstream blob SHAs. The selected solution bodies contain no `sorry`, `admit` or local `axiom` tokens. Only one direct theorem import remains in the geometric root: `GradedOAlgebra.IsSectionRing.cocycle_trans_symm_of_cocycle`. S5 remains PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay is claimed.


## S5 Néron chart and relative-group-law glue body audit (§6.125)

The pinned theorem/solution pair `ModularCurve.JZeroNeronObjectAtP.exists_neronGlue` has wrapper SHA `2fa721bbfb8413f8b57b11b041e5a8b4d2553435` and solution SHA `0579263062e7b558bffc71176d50e94362623596`. The pinned `exists_relativeGroupLaw_glued_charts_mul_eq` pair has wrapper SHA `0ff92d5b3a97a800e24dc08c50a15fe9b8b30c64` and solution SHA `04ea7891f77f709cab10709ad754cf437872e753`. All 19 unique direct custom imports of the Néron-glue wrapper/solution are present in the exact source registry. No new pins were added. The inspected proof bodies contain no `sorry`, `admit`, `axiom` or `unsafe` token.

The source proof constructs normalized representatives of the component group, correction sections from the zero-component defect, generic-fibre translations and their identity/composition laws; glues the scheme and its group operations on the chart cover; proves separatedness using the non-extension criterion on distinct charts; and constructs the component-group map. The audited group-law lemma itself glues multiplication/inverse maps and derives associativity, commutativity, unit and inverse laws by generic-fibre comparison and injectivity. Its given hypotheses and all lower transitive foundations remain distinct acceptance gates; external Lean 4.33.1 replay is still NOT_RUN.


## S5 inertia-invariant/generic-fibre point identification (§6.126)

The exact pinned theorem/solution pair `exists_inertiaInvariants_to_schemeHomOver_specGenericFibreInclusion_bijective` has SHAs `3fc7c6352a4a6f0b6b85b870409bce3d4008eb70` and `4957d041a1aafc9640f6c1f59423b4cc3b3060f4`. Its fixed-field helper pair has SHAs `955d9b37d8e31e88b31b061ead5c20df49ff100c` and `60153f1779a571bc142c4d90c1a2e7c3228a52e4`; the Jacobian and Néron-extension definitions also match their exact pins. The proof derives the bijection from the supplied `pts` equivalence, Galois equivariance and group compatibility, factors invariant maps through the inertia fixed field by an affine-open argument, and proves homomorphism/injectivity/surjectivity. No pins were added. The next directly relevant source review is `ValuationSubring.isDiscreteValuationRing_comap_fixedField_inertiaSubgroupIn`, used to establish the strict henselian/DVR base in the Néron construction.


## S5 inertia-fixed DVR construction (§6.127)

Reviewed the theorem/solution pair `ValuationSubring.isDiscreteValuationRing_comap_fixedField_inertiaSubgroupIn` and its lower helper `exists_dvr_subring_mem_inertiaSubgroupIn_iff_forall_apply_eq`, together with the finite-Galois ring-of-integers/inertia bridge and two valuation/inertia equivalence lemmas. All selected FLT source files match the fixed upstream snapshot and the registered custom dependencies. The proof defines the candidate subring as the intersection of the valuation ring with the inertia fixed field; uses a finite Galois subextension and a maximal ideal in its integer ring; proves the prime is not in the square of the induced prime over the fixed field by comparing inertia and ramification indices; obtains a valuation-step relation in the Dedekind integer ring; and shows every nonzero element of the candidate is associated to a power of the rational prime. It then applies the Mathlib DVR criterion. Seven proof-critical Mathlib files have exact pins in §99 of `PINNED_SOURCES.md`. General Mathlib transitive closure and external Lean 4.33.1 replay remain separate gates.

Next concrete target: inspect the open `schemeHomOverComp_frob_eq_of_dualNumber` proof and resolve the explicit Picard norm/trace, chart-separation and dimension imports noted under §6.25 of the S5 dependency map; then continue the Frobenius-pushforward and both-pushforwards-zero abq fibre branches.


## §6.128 — Frobenius/dual-number direct import closure

Pinned 26 exact FLT source blobs at upstream commit `6e837e75355538c7f80bab5b956861e86c4eacc2`: the four missing direct target theorem/solution pairs, seven direct theorem/solution helpers of the Picard norm-module proof, and four supporting definitions. The outer `schemeHomOverComp_frob_eq_of_dualNumber` proof's selected direct custom imports and the Picard norm-module helper's direct imports now resolve to exact source pins. The selected source files contain no `sorry`, `admit`, `axiom` or `unsafe` token.

The Picard norm-module proof remains open below that boundary. Its seven support proof bodies import eleven further unpinned theorem declarations: `Module.exists_forall_notMem_and_linearIndependent_and_smul_mem_span_of_finrank_baseChange_eq`, `Scheme.Modules.exists_baseChange_sections_linearEquiv_pushforward_tensorUnit_of_affineOpen_le`, `Scheme.Modules.forall_exists_basis_map_eq_of_forall_isAffineOpen`, `Scheme.TwoAffineOpenCover.exists_stage_baseChangeIsos_structureSheaf`, `Scheme.Modules.IsFrameOn.exists_isUnit_map_eq_mul_of_iso_tensorUnit`, `Scheme.TwoAffineOpenCover.exists_isFrameOn_pullback_stage_of_map_eq_smul`, `RelPicard.Scheme.Modules.IsInvertible.nonempty_iso_unit_of_dualNumber_of_reduction`, `RelPicard.existsUnique_eq_appLE_add_eps_mul_appLE_of_isAffineOpen`, `Algebra.norm_one_add_eps_tmul`, `Scheme.Modules.IsFrameOn.of_iSup`, and `Scheme.Modules.IsFrameOn.exists_isUnit_smul_eq`. The next pass should inspect their exact theorem/solution bodies and custom imports before pinning. The explicit norm-compatibility condition and the theorem hypotheses remain assumptions of the target statement, not results proved by this section.

CI baseline before §6.128: commit `8996202fc5ad09ff03b3d42eaac3451363fded42`, Actions run [52278285275](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52278285275) — success. This validates repository tests/registry and local statement bridge only; external Lean 4.33.1 replay remains NOT_RUN. S5 stays PARTIALLY_SOURCE_AUDITED.


## §6.129 — Picard norm-module support import closure

Pinned sixteen theorem/solution pairs (32 source files) at the immutable upstream snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. This resolves the eleven open direct theorem imports from §6.128, four further theorem dependencies imported by those proof bodies, and the projective module square-zero base-change pair. All direct custom theorem/definition imports of the selected wrapper/solution files resolve to the source registry; the custom import graph of the Picard norm-module helper is closed to the pinned source boundary. No external Lean 4.33.1 replay is implied, and the explicit hypotheses of the outer Frobenius/dual-number theorem remain separate.

Next: review the already-pinned `ModularCurve.JZeroNeronObjectAtP.LevelModel.symm_fibreMap_frobeniusNormHom_eq_frobeniusPushforwardModL_symm` wrapper and full solution; verify its exact upstream SHA and direct custom import closure; inspect its norm/Frobenius pushforward comparison. Then continue the independent both-pushforwards-zero abq-fibre and reduction-surjectivity branches. S5 remains PARTIALLY_SOURCE_AUDITED.


## §6.130 — Frobenius norm-pushforward proof-body review

Reviewed the exact wrapper/solution pair for `ModularCurve.JZeroNeronObjectAtP.LevelModel.symm_fibreMap_frobeniusNormHom_eq_frobeniusPushforwardModL_symm`: wrapper SHA `46061d046bec7dafea4acd7bffb50d6af22f94c7`, 375-line solution SHA `93681f27af8bad7e51861041e800b58936f52dbc`. Both match the immutable upstream pin registry; all 36 direct custom imports resolve. The proof uses the given Poincaré/norm compatibility, finite-flat rank-`p` special-fibre map and Jacobian specialization equivalence; it proves the equality by checking point-divisors and using closure generation of `Pic⁰`. The explicit hypotheses are not derived by this proof. No pins were added; external Lean 4.33.1 replay remains NOT_RUN.

**Next selected branch:** the joint-zero abq-fibre case. Inspect `ptsSp_symm_fibreMap_abqFibre_ne_zero_of_mem_finPts_of_not_mem_toricPts`: it constructs the simultaneous zero locus of both degeneracy pushforwards, proves it finite with cardinality at most `p ^ toricRank`, compares with the lower cardinality bound for `toricPts`, and derives that a finite p-torsion point outside `toricPts` must have at least one nonzero abq-fibre. Then inspect the two resulting lower-level torsion arguments. Direct source imports in this branch are not yet pinned; do not conflate the joint-zero contradiction with the already-audited norm-pushforward theorem.


## §6.131 — Joint-zero abq-fibre and lower-level torsion source closure

Pinned sixteen theorem/solution pairs (32 exact source blobs) at the immutable upstream snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. The selected graph now includes the joint-zero finite-cardinality upper bound, the `p ^ toricRank` lower bound for toric points, the implication from a nonzero abq-fibre to lower-level torsion, and the alternate Hecke-torsion route. Twelve immediate theorem/solution helpers close the direct custom imports of the finite-bound and torsion proof bodies. The selected root theorem/solution direct custom imports resolve to exact pins; source scans found no `sorry`, `admit`, `axiom` or `unsafe` token.

The joint-zero proof defines the subgroup where both degeneracy pushforwards vanish, proves it is a finite subgroup with cardinality bounded above by `p ^ toricRank), places the toric points inside it, and compares that upper bound with the toric subgroup's lower cardinality bound. Equality of the finite sets forces a finite-torsion point outside `toricPts` to have at least one nonzero abq-fibre. The lower-level torsion proof then uses the Frobenius action, the reduction map and its finite-kernel/surjectivity inputs to produce torsion at a lower level; the alternative Hecke lemma handles a nonzero degeneracy pushforward pair.

Fourteen lower theorem dependencies of the newly pinned support proofs remain open: `ValuationSubring.krullDimLE_one_of_isAlgebraic_rat`; `AlgebraicGeometry.isFinite_of_finite_setOf_exists_section_of_isAlgClosed`; `GoodReductionJacobian.RelativeGroupLaw.exists_isPullback_schemeKer_kerPairLaw_baseChange`; `ModularCurve.JZeroNeronObjectAtP.isFinite_schemeKerStr_kerPairLaw_special_and_finrank_le`; `AlgebraicGeometry.isOpenImmersion_of_isClosedImmersion_of_isReduced_of_finite_index`; `AlgebraicGeometry.finite_and_natCard_sections_le_of_finrank_specialFibre_le`; `AlgebraicGeometry.SchemeHomOver_eq_of_isSeparated_of_valuationRing_of_fst_eq`; `ModularCurve.smulCommClass_JZero_of_heckeOperatorsCommuteBar`; `ModularCurve.exists_abelianSchemePropertyBundle_model_jZero`; `GoodReductionJacobian.RelativeGroupLaw.exists_hopfAlgebra_torsion_of_isFinite_of_flat_schemeNsmul`; `ModularCurve.isFinite_and_flat_schemeNsmul_pow_of_jZeroC_points`; `ValuationRing.exists_algHom_lift_residue_of_finite_flat`; `ModularCurve.JZero_exists_abelJacobiCard`; and `GaloisRep.isDiscreteValuationRing_ratLocalizedAt`. The machine audit lists these as the next source frontier; no recursive closure is claimed.

CI baseline before §6.131: commit `0ac404bdcf2d44bf16d814974f4d09b321b8067a`, Actions run [52280683284](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52280683284) succeeded on that exact SHA. This is local registry/test/statement-bridge CI only; external Lean 4.33.1 replay remains NOT_RUN. S5 remains PARTIALLY_SOURCE_AUDITED.


## §6.132 — Néron-kernel counting and Frobenius-torsion foundations

Added fourteen theorem/solution pairs (28 exact source blobs) at the immutable upstream FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. This pins the next source layer beneath §6.131: the valuation Krull-dimension helper, finite geometric-section criterion, scheme-kernel base change, special-fibre scheme-kernel finite/rank theorem, open-immersion criterion, section-count bounds, valuation-ring residue lift, Hecke action commutation, J-zero abelian-scheme property bundle, Hopf torsion structure, finite-flat scheme multiplication, Abel-Jacobi torsion cardinality and localized DVR. The selected files have exact source pins and no `sorry`, `admit`, `axiom` or `unsafe` token.

The following twenty-five lower theorem dependencies remain unpinned: `ValuationSubring.ringKrullDim_le_toENat_trdeg_rat_add_one`, `AlgebraicGeometry.isFinite_schemeKerStr_and_finrank_le_of_isOpenImmersion_torus`, `AlgebraicGeometry.finite_and_natCard_le_finrank_tensorProduct_sections_of_isFinite`, `AlgebraicGeometry.finrank_sections_eq_finrank_tensorProduct_of_isPullback_residue_of_isFinite`, `AlgebraicGeometry.exists_relJacobian_of_smoothOfRelativeDimension_one_of_finiteMapData`, `ModularCurve.exists_smoothProperModel_jZero_relCurve_finiteMapData_ratCurveModel`, `ModularCurve.isCurveOver_modularFunctionFieldFullC`, `ModularCurve.IsPlaceReductionModL_coordinate_clauses`, `ModularCurve.transcendental_jqNModC`, `ModularCurve.ord_cuspInftyBar`, `ModularCurve.hasPrincipalDivisors_modularFunctionFieldBar_unconditional`, `GoodReductionJacobian.RelativeGroupLaw.exists_grpObj_schemeKer_eq`, `AlgebraicGeometry.exists_hopfAlgebra_flat_of_grpObj_over_spec`, `AlgebraicGeometry.locallyQuasiFinite_of_forall_locallyQuasiFinite_schemeFibreEndo`, `GoodReductionJacobian.RelativeGroupLaw.fibre_schemeNsmul_eq_schemeFibreEndo`, `GoodReductionJacobian.RelativeGroupLaw.fibre_mul_comm`, `GoodReductionJacobian.RelativeGroupLaw.locallyQuasiFinite_schemeNsmul_of_isUnit`, `GoodReductionJacobian.RelativeGroupLaw.locallyQuasiFinite_schemeNsmul_of_finite_torsionSubset`, `GoodReductionJacobian.RelativeGroupLaw.flat_schemeNsmul_of_isFinite`, `AlgebraicCurve.Pic0_finite_torsion_pow_char`, `GaloisRep.irreducible_natCast_ratLocalizedAt`, `ModularCurve.isSeparable_jqNModC_of_good`, `ModularCurve.essFiniteType_modularFunctionFieldFullC`, `ModularCurve.heckeAlg_smul_comm_of_forall_gen`, and `ModularCurve.heckePic0Bar_smul`. Close the compact valuation/counting/rank helpers first, then the larger model construction, finite-flat multiplication and period-lattice/Abel-Jacobi subgraphs. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.


## §6.133 — Compact valuation/counting/rank dependency closure

Pinned seven theorem/solution pairs (14 exact blobs) at the immutable upstream FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. This closes four compact helper results beneath §6.132: the valuation-subring Krull-dimension bound, finite scheme-kernel/rank estimate, finite section-count bound by tensor-product rank, and rank equality after residue-field pullback. Three additional theorem/solution pairs close their direct dependencies: the valuation-comap transcendence-degree dimension inequality, algebra-hom cardinality estimate and global-sections pullback/tensor equivalence. No selected proof contains `sorry`, `admit`, `axiom` or `unsafe` tokens.

The remaining 21 theorem imports are the larger J-zero model/abelian-scheme construction, finite-flat scheme-multiplication and fibre structure, modular-function-field and period-lattice/Abel-Jacobi foundations, and Hecke-commutation lemmas. The exact list is in `data/audit-status.json`. Close the model and finite-flat branch next, without conflating a pinned model theorem with a completed proof of all its inputs. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.


## §6.134 — J-zero abelian-scheme model boundary

Pinned the three direct theorem/solution dependencies of the J-zero abelian-scheme property bundle: relative Jacobian existence, smooth proper model construction for the J-zero modular curve and the curve-over property for the full modular function field. Exact wrapper/solution SHAs match the immutable upstream snapshot. Their direct custom theorem imports expose fifteen missing lower dependencies: seven Picard representability/descent/group-law declarations and eight Igusa/characteristic-p fibre model declarations. The exact names are in the S5 machine audit. This pins the immediate model boundary only; no transitive model construction is claimed. S5 remains PARTIALLY_SOURCE_AUDITED.


## §6.135 — Relative Picard and finite-etale support

Pinned seven theorem/solution pairs (14 exact blobs) at upstream FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. These close the direct theorem imports of the relative Jacobian construction: relative Picard representability from finite-map data; Zariski sheaf property; open representability charts; properness/geometric connectedness; smoothness; finite-etale chart-section existence and representability descent; etale reducedness; and the Abel-Jacobi relative group law.

The next import layer contains representability/sheaf criteria, affine-limit local finite presentation/surjectivity, Riemann-Roch chart-section theorems, finite-etale descent, Cartier-divisor universality and invertibility, plus Poincare/Abel-Jacobi compatibility. The exact missing module names are in `data/audit-status.json`. After this Picard subgraph, continue the eight open Igusa chart/generic-fibre/fibre-model theorem declarations. No transitive closure or external Lean 4.33.1 replay is claimed.


## §6.136 — Relative Picard direct support source closure

Pinned 37 theorem/solution pairs (74 exact blobs) at the immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. This closes the 37 previously unpinned direct theorem imports of the seven §6.135 support proofs. All wrapper/solution SHAs were re-fetched and matched; no `sorry`, `admit`, `axiom` or `unsafe` token was found in the selected solution files.

The next import-depth scan identifies 103 unpinned custom imports (15 definitions and 88 theorem modules). Prioritize the affine-limit/definition and Cartier-divisor foundations, then two-affine-open/Cech and Riemann-Roch, followed by Picard/Abel-Jacobi/Poincare. For each theorem import, pin both its wrapper and solution, then rescan its imports. Do not claim transitive closure until that layer is also audited. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.


## §6.137 — Definition and inverse-module support

Pinned the 15 definition imports identified beneath §6.136, plus the SymmetricPower definition and the inverse-module invertibility theorem/solution pair (18 files). Their wrapper/definition SHAs match the immutable upstream source. The direct import scan of all 15 definitions showed only three absent paths before this batch: SymmetricPower, the inverse-module theorem wrapper and its solution; all other direct imports were already present. The inverse-module proof itself imports only already-pinned definitions and theorem helpers. This closes the definitions support branch at its direct-import boundary.

Next work is the remaining theorem frontier: group the curve-model/genus/function-field results, relative Cartier-divisor support/invertibility, Picard/Abel-Jacobi/Poincare, and two-affine-open/Cech/square-zero module base-change proofs. Recheck the exact registry before each source batch. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.


## §6.138 — Curve-model and divisor-class support

Pinned nine theorem/solution pairs (18 blobs) at the immutable upstream FLT snapshot. All SHAs matched; selected solution bodies contain no `sorry`, `admit`, `axiom` or `unsafe` markers. The layer covers curve-model genus, section-rank/ideal-kernel identities, divisor-class map, function-field map, stalk/closed-point range, affine-open refinements and principal-divisor sums.

Twenty direct theorem imports remain below this layer. They cover genus and function-field compatibility, maximal-ideal/place and divisor-class maps, invertible-module tensor/comap identities, two-affine Cech sections, and principal-divisor constructions. See the S5 machine status for exact names. Fetch and inspect wrapper/solution pairs, then recompute the lower import set against the live registry.


## §6.139 — Curve-model valuation and Cech dependencies

Pinned nineteen theorem/solution pairs and two supporting definitions (40 exact blobs) at the immutable upstream snapshot. The group covers genus/function-field compatibility, curve-over criteria, constants/place maps, Cech section ranks, invertible-module tensor identities, valuation/stalk lemmas, affine-open complements and principal divisor sums. All SHA checks passed and no placeholder/axiom tokens were found in selected proof bodies.

Seventeen theorem imports remain open below this group. They are listed in the S5 machine status and comprise the separability/Kähler differential bridge, function-field range iInf, Cech Riemann-Roch, places-of union, valuation-ring stalk, invertible ideal divisor-range identities and polynomial-spectrum affine-open results. Continue with exact wrapper/solution pairs, re-check the live registry and inspect imports before pinning.

## §6.140 — Recursive curve-model, Cech and invertible-module support

Pinned 25 theorem/solution pairs (50 exact blobs) at the immutable upstream FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. This package closes the seventeen direct theorem imports beneath §6.139 and eight additional support pairs exposed by those solutions. All 50 upstream Git blob SHAs match the pinned snapshot; the selected files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.

A combined registry-aware import scan leaves eight lower theorem imports open:
- `AlgebraicCurve_mem_adeleSpace_iff_mem_repartitions`
- `AlgebraicCurve_mem_repartitionsOf_iff_coe_mem_adeleBdd`
- `AlgebraicCurve_exists_forall_adicValuation_sub_le_of_riemannGenusReachedAt`
- `AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_ev_app_and_isIso_curry_braiding_ev`
- `AlgebraicGeometry_Scheme_Modules_ofUnitSection_sectionDual_app`
- `AlgebraicGeometry_Scheme_IdealSheafData_exists_comap_eq_of_openCover`
- `AlgebraicGeometry_Scheme_IdealSheafData_ideal_comap_of_le`
- `AlgebraicCurve_Place_exists_forall_adicValuation_sub_eq`

Fetch and inspect their exact wrapper/solution pairs, then recompute the union of imports against the full registry. This is source-level dependency coverage only. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.

## §6.141 — Adelic, Cech and invertible-module import closure

Pinned 13 theorem/solution pairs (26 exact blobs) at the immutable upstream FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. This package covers the eight direct theorem imports reported after §6.140 and five additional support pairs discovered by their solution imports. All 26 upstream blob SHAs match the fixed snapshot; selected files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.

The combined registry-aware custom-import union for all thirteen pairs resolves to existing source pins or entries in this package. The selected curve-model/adelic/Cech/valuation/invertible-module source-import branch is therefore closed at this direct-import boundary; this is not full S5 transitive closure or an external Lean replay.

Next, select one remaining independent S5 branch from the machine audit: J-zero/Igusa model construction; Hecke divisor-map, prime-level norm and period-lattice/Abel–Jacobi dependencies; Frobenius/decomposition and joint-zero abq-fibre/reduction/degeneracy; or Chebotarev/Eisenstein and Ribet/Neron hypothesis comparison. Recompute the exact import union against the current registry before adding any paths. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.

The §6.141 package modules are:
- `AlgebraicCurve_mem_adeleSpace_iff_mem_repartitions`
- `AlgebraicCurve_mem_repartitionsOf_iff_coe_mem_adeleBdd`
- `AlgebraicCurve_exists_forall_adicValuation_sub_le_of_riemannGenusReachedAt`
- `AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_ev_app_and_isIso_curry_braiding_ev`
- `AlgebraicGeometry_Scheme_Modules_ofUnitSection_sectionDual_app`
- `AlgebraicGeometry_Scheme_IdealSheafData_exists_comap_eq_of_openCover`
- `AlgebraicGeometry_Scheme_IdealSheafData_ideal_comap_of_le`
- `AlgebraicCurve_Place_exists_forall_adicValuation_sub_eq`
- `AlgebraicCurve_adeleSpace_eq_of_genusReached`
- `CategoryTheory_MonoidalClosed_isIso_ev_app_and_isIso_curry_braiding_ev_of_tensor_iso_unit`
- `AlgebraicGeometry_Scheme_Modules_IsInvertible_exists_tensor_inverse`
- `AlgebraicCurve_Place_exists_forall_adicValuation_sub_le`
- `AlgebraicCurve_Place_exists_forall_ord_eq_finset`

## §6.142 — J-zero Igusa and characteristic-p model imports

Pinned eight theorem/solution pairs and the JacJ1_ChartAlgebra definition (17 exact blobs) at the immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. These are the direct missing theorem/definition imports of the J-zero model roots. Every upstream SHA matches the snapshot; selected theorem proof scans found no `sorry`, `admit`, `axiom` or `unsafe` token.

Their combined import union exposes 25 direct missing paths, comprising 22 theorem modules and three definitions. The generic-fibre rat-place helper additionally imports two unpinned PlaceOfPoint theorem pairs. The complete next source frontier is:
- `ModularCurve_IgusaScheme_exists_genericFibreIso_chartPin_and_galoisCompat`
- `ModularCurve_IgusaScheme_exists_genericFibreIso_rat_chartPin`
- `ModularCurve_IgusaScheme_ratPlaceCompat_of_chartPins`
- `ModularCurve_SpecializationMap`
- `ModularCurve_FibreModelCuspChart`
- `ModularCurve_CharPReduction`
- `ModularCurve_IgusaScheme_exists_iso_glued_pullback_igusaTo_of_algEquiv_chartAlg_chartRing`
- `ModularCurve_IgusaScheme_exists_algEquiv_residueField_tensor_chartAlg_chartRing_apply_tmul`
- `ModularCurve_IgusaScheme_exists_fibreModel_cuspChart_of_chartAlg_of_lift`
- `ModularCurve_CharPModel_FibreModel_coe_piFin_eq_coeffRed`
- `ModularCurve_CharPModel_FibreModel_coe_piInf_eq_coeffRed_of_cuspChart`
- `ModularCurve_mem_integralCoeffs_of_integral_affineBaseFin`
- `ModularCurve_mem_integralCoeffs_of_integral_affineBaseInf`
- `AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iota0`
- `AlgebraicCurve_CurveModel_coe_mem_and_sub_algebraMap_mem_nonunits_of_range_stalk_eq_iotaInf`
- `ModularCurve_jqModC_ne_zero`
- `ModularCurve_finiteDimensional_adjoin_jqModC`
- `ModularCurve_isSeparable_adjoin_jqModC_of_isAlgebraic`
- `ValuationSubring_exists_ratLocalizedAt_ringHom_of_liesOverPrime`
- `ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_finChart_centrePin`
- `ModularCurve_CharPModel_FibreModel_placeFullC_eq_congr_spPlace_of_infChart_centrePin_of_mem_maximalIdeal`
- `ModularCurve_IgusaScheme_exists_eq_spec_map_comp_iotaFin_or_iotaInf_of_mem_maximalIdeal`
- `AlgebraicGeometry_SmoothProperCurve_exists_finiteMapData_le_isUnit_of_twoAffineOpenCover`
- `AlgebraicGeometry_SmoothProperCurve_exists_polynomial_isUnit_aeval_imp_etale_levelSet`
- `ModularCurve_CharPModel_FibreModel_mapDomain_spPlace_eq_ord_coeffMap`
- `AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iota0_comap`
- `AlgebraicCurve_CurveModel_placeOfPoint_ofGenerator_iotaInf_comap`

Process theorem wrappers with their matching solutions and definition modules at the exact snapshot. Recompute the combined custom-import union against the full live registry before pinning. This is a direct-source dependency audit; it is not a completed Igusa/J-zero model proof or external Lean replay. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.

## §6.143 — J-zero Igusa model and characteristic-p import layer

Pinned 24 theorem/solution pairs and three definitions (51 exact source blobs) at upstream snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. Their full registry-aware imports are covered by the §6.143 package and the existing pins. A further scan of the 34 theorem/solution pairs exposed by that import frontier leaves 27 unpinned theorem modules and one definition; the exact frontier is:

- `AlgebraicCurve_RegularProlongation_residue_integralClosure_surjective_of_genusFF_eq`
- `AlgebraicCurve_RegularProlongation_exists_monic_coeff_natDegree_le_of_forall_valuationSubring`
- `AlgebraicCurve_RegularProlongation_eq_integers_of_forall_mem_adjoin_iff`
- `ModularCurve_modularFunctionFieldC_eq_modularFunctionFieldFullC_of_charZero`
- `ModularCurve_CharPReduction_mem_modularLocalized_of_eval2_monic`
- `ModularCurve_finrank_adjoin_jqNModC_eq_dedekindPsi_of_socket`
- `ModularCurve_StarBank_starBank`
- `Polynomial_natDegree_le_of_aeval_mul_inv_pow_mem_adjoin`
- `ModularCurve_ModularPolynomialData_natDegree_coeff_le`
- `ModularCurve_swapBivar_eq_of_evalSymm`
- `ModularCurve_coeff_coeff_swapBivar`
- `ModularCurve_CharPReduction_modularRedLocHom_mem`
- `ModularCurve_CharPModel_exists_monic_eval2_inv_mul_inv_pow_eq_zero`
- `ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero`
- `ModularCurve_CharPModel_exists_eq_const_mul_of_modularRedLocHom_eq_zero_inv`
- `ModularCurve_exists_forall_coeff_smul_mem_of_forall_ord_neg`
- `ModularCurve_isSeparable_jqNModC_of_separable_phi_map`
- `AlgebraicGeometry_SmoothProperCurve_exists_forall_le_exists_section_invModule_disjoint_of_twoAffineOpenCover`
- `AlgebraicGeometry_SmoothProperCurve_exists_twoChartPoleDatum_of_section_invModule`
- `AlgebraicGeometry_SmoothProperCurve_flat_aeval_of_twoChartPoleDatum`
- `AlgebraicGeometry_SmoothProperCurve_finrank_levelSet_field_of_twoChartPoleDatum`
- `Algebra_levelSet_finite_free_finrank_of_flat_polynomial`
- `AlgebraicCurve_RegularProlongation_ord_residue_le_sum_ord_of_isIntegral_adjoin`
- `AlgebraicCurve_RegularProlongation_sum_ord_eq_sum_ord_residue_of_isIntegral_adjoin`
- `ValuationSubring_exists_le_forall_mem_iff_apply_mem`
- `ModularCurve_jqNModC_prime_not_mem_adjoin_of_charZero`
- `ModularCurve_CharPModel_chart_dichotomy_jBar` 
- `Definitions/Def_ValuationSubring_RatPlaceCenterHelpers.lean`

Fetch every theorem wrapper with its matching solution and the single definition from the same immutable snapshot; compare every blob SHA, inspect proof bodies and recompute the import union against the live registry before pinning. The J-zero/Igusa construction remains open. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.

## §6.144 — Regular-prolongation, modular-polynomial and two-chart support

Pinned 27 theorem/solution pairs plus `Definitions/Def_ValuationSubring_RatPlaceCenterHelpers.lean` (55 exact blobs) at immutable upstream snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. All wrapper, solution and definition SHAs match the upstream snapshot; selected files contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.

The full import union of these 55 files resolves to existing pins or this package except for 47 further theorem modules and one definition. The exact import frontier is:
- `AlgebraicCurve_mul_mem_lSpace_add`
- `ValuationSubring_isPrincipalIdealRing_of_finiteDimensional_adjoin`
- `AlgebraicCurve_RegularProlongation_finrank_span_residue_eq_finrank`
- `AlgebraicCurve_Place_mem_toValuationSubring_of_isIntegral_adjoin`
- `AlgebraicCurve_Divisor_degree_eq_finrank_adjoin_of_eq_max_neg_ord`
- `AlgebraicCurve_RegularProlongation_mul_min_ord_residue_le_of_monic`
- `AlgebraicCurve_RegularProlongation_coeff_mem_of_aeval_mem_integers`
- `AlgebraicCurve_RegularProlongation_coe_minpoly_adjoin_coeff_mem_integers`
- `Polynomial_natDegree_aeval_symm_minpoly_adjoin_coeff_le_of_transcendental`
- `AlgebraicCurve_RegularProlongation_transcendental_of_residue_transcendental`
- `ModularCurve_order_jqModC`
- `ModularCurve_coeff_jqModC_pow_of_lt`
- `ModularCurve_coeff_jqModC_pow_self`
- `ModularCurve_qExpand_jqModC_eq_pow_unconditional`
- `ModularCurve_exists_phiIrreducible`
- `ModularCurve_isIntegral_jqNModC_of_modularPolynomialData`
- `ModularCurve_jqNModC_prime_not_mem_adjoin_of_forall_aeval_ne`
- `ModularCurve_package_of_socket`
- `ModularCurve_StarBank_closure`
- `ModularCurve_StarBank_count`
- `ModularCurve_StarBank_deltaNorm`
- `ModularCurve_StarBank_delta_pow_ne`
- `ModularCurve_StarBank_eisInt_not_dvd_num`
- `ModularCurve_StarBank_eisInt_series`
- `ModularCurve_StarBank_hassePolyDescent`
- `ModularCurve_StarBank_onePoint`
- `ModularCurve_StarBank_press`
- `ModularCurve_StarBank_starK`
- `ModularCurve_ModularPolynomialData_evalSymm_of_prime`
- `ModularCurve_CharPModel_exists_eq_const_mul_of_redHom_eq_zero`
- `ModularCurve_CharPModel_ker_eq_map_of_hasGoingDown`
- `ModularCurve_hasPrincipalDivisors_modularFunctionFieldBar_unconditional`
- `PowerSeries_dvd_of_forall_taylorShift_order_le`
- `AlgebraicGeometry_SmoothProperCurve_exists_genus_forall_geometricFibre_riemannRoch_imp_eq_of_twoAffineOpenCover`
- `AlgebraicGeometry_SmoothProperCurve_surjective_unit_app_top_invModule_pow_ker`
- `AlgebraicGeometry_SmoothProperCurve_exists_section_pullback_invModule_pow_ker_notMem_support_of_twoAffineOpenCover`
- `AlgebraicGeometry_Scheme_Modules_IsInvertible_comap_zeroSchemeIdeal`
- `AlgebraicGeometry_SmoothProperCurve_exists_twoChart_of_section_invModule`
- `AlgebraicGeometry_SmoothProperCurve_free_and_finrank_quotient_span_of_generates_ker_pow`
- `AlgebraicGeometry_SmoothProperCurve_transcendental_app_of_twoChart_of_section_mem`
- `AlgebraicGeometry_Scheme_Opens_isAffineOpen_and_finite_aeval_of_twoChart_right`
- `Module_Flat_of_finitePresentation_of_forall_flat_residueField_tensorProduct`
- `AlgebraicGeometry_isDomain_tensorProduct_sections_of_geometricallyIntegral`
- `AlgebraicGeometry_SmoothProperCurve_injective_aeval_tensor_of_twoChartPoleDatum`
- `Algebra_finrank_quotient_span_sub_eq_of_isLocalization_away_of_mul_eq_one`
- `AlgebraicGeometry_SmoothProperCurve_nontrivial_tensor_sections_of_twoChartPoleDatum`
- `AlgebraicCurve_RegularProlongation_existsUnique_place_forall_residue_sub_mem_nonunits`
- `Definitions/Def_Deformations_ContinuousSMulDiscrete.lean`

Fetch each theorem wrapper with its matching solution and the exact definition file, verify blob SHAs against the same snapshot, inspect proof bodies, and recompute the combined import union against the live registry before pinning. The J-zero/Igusa and related modular-function-field work remains open. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.
