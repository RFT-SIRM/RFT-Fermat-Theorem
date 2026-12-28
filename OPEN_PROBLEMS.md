# Open obligations

The theorem is established in the literature. The open items below concern this repository's source audit, classical reconstruction and local verification record.

## S3 — residual irreducibility

1. Continue below the four inputs to the specialised Mazur/Eisenstein theorem: finite-generation/torsion, cuspidal-class disjointness, door-v2 specialization, and the Vélu valuation lemmas.
2. Close the imported valuation/critical-centre chain beneath the Frey inertia and decomposition-branch-swap proofs at 2.
3. Complete the hypothesis-by-hypothesis literature comparison for the now-inspected exponent-5 Z[φ] descent and the p=7,11,13 regular-prime/Kummer/PID routes. The direct proof-body pass, Minkowski bounds and exceptional-prime certificates are recorded in the S3 map.
4. Compare the exact residual-irreducibility statement and all prime-range/local hypotheses with primary literature.

The current source-level map and its limits are recorded in [S3 dependency map](proof_audit/S3_MAZUR_EISENSTEIN_DEPENDENCY_MAP.md). S3 remains partially source-audited.

## S4 — semistable modularity

1. Trace the imported dependency graph beneath both restricted p=3 and p∈{3,5} modularity-lifting proofs.
2. Inspect the deformation-ring, Hecke/Galois representation, patching and Taylor–Wiles inputs consumed by those proofs.
3. Compare the exact formal modularity and residual-modularity hypotheses with the corresponding primary-paper statements.
4. Preserve the distinction between the abstract ThreeFiveSwitchCurve predicate and the public auxiliary-curve theorem.

## S5 — level lowering

1. Close deeper Mathlib PID/free-module, dual-basis, quotient-cardinality, determinant and Noetherian dependencies beneath the now-pinned character-lattice, Gram-map, component-group and Kirchhoff-count chain.
2. Close the remaining transitive overlap closed-immersion, relative-group-law correction and Neron chart-gluing proof trees beneath the now-pinned structural definitions, glue theorem and unique chart-index import.
3. Close the general standard-smooth presentation and the Henselian polynomial lifting theorem beneath the standard-etale smooth residue-map lift.
4. Close associated-prime existence, normality under localization, radical-colon to exact-colon, determinant trick and DVR localization foundations.
5. Close the affine Hartogs fraction-field criterion and the scheme-theoretic sheaf/affine-cover gluing infrastructure.
6. Close generic-graph scheme-theoretic image, birational DVR-stalk and fromSpecStalk spreading-out transitive imports.
7. Close regular-local/Cohen-Macaulay dimension and fppf kernel-pair descent below diagonal-difference extension.
8. The selected nested frame/norm/Cech/K0 dependency slice is source-pinned in map section 6.23: sheafification-adjunction and determinant frames; dual-frame evaluation; pullback-local-section and composition; finite norm-section multiplicativity and norm-module frame maps; locally trivial two-affine-cover base change and Cech H0/H1 kernel-cokernel comparison; Mumford finite/flat/projective K0, kernel/cokernel base change and flat-complex truncation. Section 6.24 separately records the selected supersingular-place/divisor, genus/cardinality and finite-flat norm-rank/DVR proof slice. These are direct theorem/proof source coverage, not full Mathlib transitive closure or an upstream Lean replay.
9. The q-expansion/Hecke/PhiGen and field-generation slices are source-pinned (map 6.22). Sections 6.25–6.34 cover dual-number/Ribet-matrix, Frobenius norm-pushforward, Poincare ideal-sheaf, Igusa/generic-fibre and JZero period-map/Hecke-stable lattice foundations. Sections 6.35–6.39 cover complex-place identification and Abel–Jacobi necessity support. Section 6.40 pins the converse theorem and nine immediate proof dependencies (20 pins); §6.41 pins 12 direct converse pairs (24 pins); §6.42 adds 13 theorem/proof pairs and two definitions (28 pins); §6.43 adds 17 pairs and six definitions (40 pins); §6.44 adds 26 pairs and nine definitions (61 pins); §6.45 adds 39 theorem/proof pairs and ten definitions (88 pins), covering residue trace/Riemann–Roch, Weierstrass ramification and j-bar valuation, place differential-order identities, Dedekind-psi sums, q-expansion coefficient bounds, rational-place descent and Petersson period correction. All 88 paths were checked against the fixed upstream tree and all wrappers have unique solution matches. Section 6.86 adds ten theorem/proof pairs (20 pins) for generic-point stalk maps, scheme-theoretic image, vanishing ideals, DVR and flat/proper fraction-field criteria. Section 6.87 pins six helper theorem/proof pairs and OrderedAffineCoverCech (13 pins). Section 6.88 pins the proper Cech-finiteness theorem, its four helper theorem/proof pairs, and OModulePresheafConstructions plus OModulePresheafHom (12 pins). Section 6.89 adds 20 theorem/solution pairs and three definitions (43 pins), covering ideal-power quotient/devissage, affine short-exact-sequence Cech finiteness, cochain equivalence, Chow/projective-Chow, Leray relative cohomology and bounded double-complex spectral sequences. Section 6.90 adds 17 theorem/solution pairs and three definitions (37 pins), closing the §6.89 imports. Section 6.91 adds the two projective-Cech Twist/GradedModule definitions and eleven theorem/solution pairs (24 pins), closing the recursively inspected ordered-cover augmentation and projective-Cech graded-module/cohomology imports. No additional unpinned custom import appeared in those eleven solution bodies. This closes only the inspected Cech/Leray/Proj dependency slice; the separate Hecke map-domain divisor relation and prime-level norm branches, constant-field/Frobenius/abq, Hartogs/fppf descent, literature comparison and external Lean replay remain open. Wider S5 branches and full upstream Lean replay also remain open. The Hecke map-domain divisor relation, prime-level integrality/finiteness/norm, constant-field and Frobenius branches, abq-fibre/degeneracy, deeper Hartogs/fppf descent, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay remain open.
10. Finish the prime-selection/Chebotarev and Eisenstein-component support chain; compare local hypotheses line-by-line with Ribet Theorem 6.1 and the Neron-model lemmas.
11. Trace S3/S4 assumptions into the final theorem without strengthening trace congruence to representation isomorphism.

Sections 6.93–6.94 now record source-body audits of the Hecke divisor-map theorem, the prime-level `HeckeInputsAlong` bundle and the Abel–Jacobi converse. The converse proof constructs a prescribed-order meromorphic function and removes its multiplier via a cusp-form exponential correction; its five selected solution headers have all direct custom imports pinned. This is not an external Lean replay or a primary-literature comparison. Remaining obligations include constant-field divisor/place/genus/Riemann–Roch/valuation, Frobenius/decomposition, abq-fibre/reduction-surjectivity/degeneracy, Hartogs/sheaf gluing, fppf descent, deeper Mathlib foundations and Chebotarev/Eisenstein/Ribet comparison.

Section 6.95 adds the constant-field span criterion and its principal-divisor descent consumer (4 exact pins). This closes that one named wrapper/solution layer only. The proof depends on unique place lifting, the already-pinned Gauss/linear-independence and place-valuation inputs; their recursive solution bodies are the next audit step. The wider constant-field place/genus/Riemann–Roch/constant-reduction, Frobenius/decomposition, abq-fibre/reduction-surjectivity/degeneracy, Hartogs/fppf, deeper Mathlib and Chebotarev/Eisenstein/Ribet obligations remain open.

Section 6.96 pins the two genus inequalities comparing a function field with its constant-field extension (4 exact pins). The solutions transport degree-zero-index divisors and preserve Riemann–Roch dimensions. Their six direct theorem imports remain open, together with further constant-field place/ramification/residue, genus/Riemann–Roch, constant-reduction, Frobenius/decomposition, abq-fibre/reduction-surjectivity/degeneracy, Hartogs/fppf, deeper Mathlib and literature/replay obligations.

Section 6.97 adds seven theorem/solution pairs for constant-field genus comparison and its Place/Riemann–Roch/Stichtenoth support. Six theorem wrappers remain unpinned for recursive review: constant-field linear independence, separable valuation lifting, finite-dimensional separable adjunction, constant-field span, L-space mapDomain span inclusion and the index-zero single-place criterion. Their proof bodies and descendants remain open, together with constant reduction, Frobenius/decomposition, abq-fibre, Hartogs/fppf, deeper Mathlib foundations and literature/replay acceptance.

Section 6.98 adds seven wrapper/solution pairs for constant-field linear independence, separable place lifting, separable transcendental generators, the trace-span criterion, Riemann–Roch L-space transport and the genus-reached omega/single-place support. The next open direct import is the Riemann–Roch membership theorem; its solution exposes a valuation-sum inequality helper. These remain under source review, as do constant reduction, Frobenius/decomposition, abq-fibre, Hartogs/fppf, deeper Mathlib and full replay/literature gates.

The detailed source route and remaining boundary are recorded in [S5 p-step dependency map](proof_audit/S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md). S5 remains partially source-audited.

## S5 §6.92 — Hecke divisor-map support

The source-level Hecke support now includes the inertia-degree-one theorem/solution pair required by the pointwise Hecke divisor-action proof. The map-domain divisor relation and prime-level `HeckeInputsAlong` wrapper/solution are pinned, and their selected direct imports are represented in the registry. Full theorem-contract/content review, any deeper source imports, the prime-level norm/literature comparison, and external Lean replay remain open.

## S7–S8 — literature comparison and classical reconstruction

1. Write the general-exponent reduction with no omitted even or small-prime cases.
2. Derive and normalize the Frey package from a hypothetical primitive counterexample.
3. Verify the discriminant, conductor and semistability conditions used.
4. Reconstruct residual irreducibility for each prime range.
5. State precisely the restricted modularity theorem used and all local hypotheses.
6. Reconstruct level lowering, including the prime equal to the representation characteristic.
7. Derive the final contradiction from the exact level-two weight-two cusp-form vanishing result.

Acceptance requires every implication, hypothesis and literature reference to be explicit. A theorem name or informal summary is insufficient.

## Local formalization

1. Keep the local target bridge and its axiom output pinned.
2. Add further local lemmas only after the intended theorem has a precise statement and a source or original proof.
3. Keep the full FLT theorem marked NOT_ESTABLISHED locally unless a complete independently authored proof is actually checked here.

## Verification resources

The external full build, Comparator and independent-kernel runs are not part of the regular workflow. Reassess only if a suitably provisioned machine is available and the pinned upstream instructions still apply.


## S3 specialized Mazur/Eisenstein dependency

The direct theorem/proof pair for `WeierstrassCurve.mazurStepThree_not_inZeroComponentAt` is pinned in [data/source-pins.json](data/source-pins.json). Its inspected core uses the Eisenstein quotient, cuspidal class survival, quotient specialization and Tate cusp criterion. The transitive dependency graph underneath these inputs remains an acceptance obligation; S3 is not complete.


Section 6.99 adds the Riemann–Roch coefficient-recovery theorem and the valuation-order estimate it consumes (two theorem/solution pairs, four exact pins). Together with §§6.97–6.98, the selected constant-field genus/Riemann–Roch solution headers now have no observed unpinned direct custom theorem imports. This closes only the inspected source-import boundary; deeper constant-field reduction, Frobenius/decomposition, abq-fibre/reduction-surjectivity/degeneracy, Hartogs/sheaf and fppf descent, wider Mathlib dependencies, literature comparison and full external Lean 4.33.1 replay remain open. S5 remains partially source-audited.


Historical closure note: The six theorem wrappers listed as open at the §6.97 checkpoint were subsequently pinned with their solutions in §6.98; the two Riemann–Roch/valuation descendants were then pinned in §6.99.

Historical closure note: The two helper pairs listed as the next imports at the §6.98 checkpoint were subsequently pinned in §6.99.


Section 6.100 pins fifteen theorem/solution pairs (30 exact source entries) and one `PoleDivisorPackage` definition for the period-lattice quotient/torsion-cardinality route. The selected JZero/Pic0/period-lattice maps, real-spanning basis, quotient torsion count, constant-field divisor torsion descent and eight direct Place/Riemann–Roch/constant-field helpers now have their observed direct custom theorem/definition imports source-pinned. Finite scheme-kernel section counts, special-fibre finiteness/flatness, reduction and supersingular-place descendants, Frobenius/decomposition, geometric abq-fibre/degeneracy, Hartogs/fppf, wider Mathlib, literature comparison and full external Lean 4.33.1 replay remain open. S5 remains partially source-audited.


Section 6.101 adds the Henselian-local idempotent decomposition theorem/solution pair (two exact pins) needed below the finite-part Hopf-algebra construction. The unique idempotent-lift theorem and its étale-lifting input were already pinned. This closes that selected direct-import edge only; deeper standard-smooth/Henselian lifting, finite scheme-kernel section counts and special-fibre flatness remain open, as do reduction/supersingular-place, Frobenius/decomposition, geometric abq fibre/degeneracy, Hartogs/fppf, wider Mathlib, literature comparison and full external Lean replay. S5 remains partially source-audited.


Section 6.102 adds the missing 59-line `Patching_SystemTypes` definition pin, imported by the already-pinned `IsRegularLocalRing.depth_self_eq_ringKrullDim` theorem wrapper and its 2,707-line solution. The selected associated-prime, normal-localization, depth-equals-Krull-dimension and DVR theorem/solution pairs were source-inspected and their direct custom theorem imports now resolve to registry entries. The selected standard-smooth/Henselian lifting pairs were likewise checked and their direct custom imports are pinned. Remaining in this branch: radical-colon-to-exact-colon, determinant trick, general Henselian polynomial lifting, broader DVR/regular-local and Mathlib transitive dependencies. S5 remains partially source-audited.


Section 6.103 resolves the previously listed radical-colon/exact-colon and determinant-trick items for the selected associated-prime-to-DVR proof. The radical-colon conversion is already an in-file lemma in the pinned FLT solution; the determinant-trick integrality theorem and the DVR TFAE criterion are now pinned as exact source files at the external Mathlib revision. The selected DVR localization theorem/solution pair's direct custom imports are pinned. Broader DVR localization and transitive Mathlib foundations remain open, along with general Henselian polynomial lifting, standard-smooth presentation, Hartogs/sheaf, generic image/birational DVR, fppf descent, special-fibre/reduction/Frobenius/abq, literature comparison and full external Lean replay. S5 remains partially source-audited.


Section 6.104 pins six theorem/solution pairs (12 exact source entries) for the selected polynomial regular-local criterion over a Henselian DVR and its five recursively exposed theorem imports. The root theorem retains its formal smoothness, formal unramifiedness, essential finite-type and residue compatibility hypotheses. The selected solution headers have no unpinned direct custom theorem or definition import; the three other supporting wrappers they use were already pinned. This closes only that selected source-import boundary. General standard-smooth presentation and other Henselian polynomial-lifting consumers remain open, as do broader DVR/Mathlib transitive dependencies, Hartogs/sheaf, generic-image/birational DVR, fppf descent, special-fibre/reduction/Frobenius/abq, literature comparison and external Lean 4.33.1 replay. S5 remains partially source-audited.


Section 6.105 adds six theorem/solution pairs and one previously missing solution body (13 exact source pins) beneath the Neron-glue chart/overlap path. These cover inertia-fixed DVR subrings, valuation/inertia characterizations, the finite-Galois ring-of-integers inertia ideal, the generic-graph closure section criterion, smooth DVR stalks and smooth/etale localization normality. Their selected solution headers have no unpinned direct custom theorem or definition imports. This closes only the selected direct source-import boundary; deeper Mathlib scheme gluing/pullback infrastructure, full relative-group-law correction and overlap closed-immersion proof trees, and the original Jacobian chart model/Hecke-monodromy construction remain open, together with Hartogs/fppf, generic image/birational DVR, special-fibre/reduction/Frobenius/abq, literature comparison and external Lean 4.33.1 replay. S5 remains partially source-audited.


Section 6.106 closes the selected affine Hartogs extension and rational-map codimension-one specialization source path at the direct custom-import boundary. The pinned Hartogs solution contains the complete fraction-field/height-one argument, localization of normality, construction of integral affine opens, uniqueness on dense overlaps, and local-to-global assembly via `Scheme.Cover.glueMorphisms`. The rational-map theorem's selected direct dependency is the Hartogs wrapper; the Hartogs solution's height-one criterion and that criterion's associated-prime height theorem are also pinned. This is source-level inspection; deeper Mathlib Noetherian, normality, associated-prime, height-one and scheme-theoretic foundations still require the separate proof-replay gate. The next source-audit boundary is generic-graph scheme-theoretic image, birational DVR-stalk and fromSpecStalk spreading-out transitive imports.


Section 6.107 adds ten theorem/solution pairs and one `WeakNeronModel` definition (21 exact source pins) beneath the generic-graph scheme-theoretic image, birational DVR-stalk and fromSpecStalk chart-extension path. The selected direct custom theorem/definition imports now resolve to these entries or prior pins: the stalk-map isomorphism, local chart extension, index-one stalk criterion, generic-fibre open-immersion/range formula, closed-range obstruction, constructible specialization and topology lemma are all source-pinned. The broader relative-group-law correction and open-overlap chart proof graph remain open, as do deeper Mathlib scheme-theoretic transitive foundations, regular-local/Cohen–Macaulay depth, fppf kernel-pair descent, special-fibre/reduction/Frobenius/abq, literature comparison and external Lean 4.33.1 replay. S5 remains partially source-audited.


Section 6.108 adds four theorem/solution pairs (eight exact source pins) for closed range, closed immersion, the induced relative group law on the scheme-theoretic image, and a nonempty flat open preimage. The selected solution headers resolve to these additions or prior pins; no unpinned direct custom theorem/definition imports remain. This closes the selected group-image/closed-range/closed-immersion layer only. The full relative-group-law correction/cocycle identities, open-overlap chart comparisons, glued relative group law and `exists_neronGlue` proof remain open, together with deeper Mathlib scheme gluing/pullback, original Jacobian chart model/Hecke-monodromy construction, fppf descent and the external Lean 4.33.1 replay.


Section 6.109 adds five theorem/solution pairs (10 exact source pins) closing the selected Cohen–Macaulay quotient-height and local dimension/depth/height chain beneath diagonal-difference extension. The added statements cover local dimension drop by a parameter outside all minimal primes, the depth bound at an associated prime, depth decrement by a regular element, quotient-module depth invariance, and prime-ideal height decrement. Their direct imports resolve to the five pairs or the already-pinned `Patching_CohenMacaulayOfDim` and `Patching_SystemTypes` definitions. No unpinned direct custom theorem/definition import remains in the selected Cohen–Macaulay proof chain. The fppf kernel-pair descent, saturated-open quotient/action, and sheaf-comparison proof graph remain open, as do deeper regular-local/Cohen–Macaulay Mathlib foundations and the separate external Lean replay.


Section 6.110 adds 38 theorem/solution pairs and the `RelativeGroupLawAction` definition (77 exact source pins) for the selected FPPF quotient of the closed-subgroup action. The selected direct import chain now covers action-shear/equivalence relation, finite-locally-free étale slice, saturated local quotient opens, affine quotient and finite-locally-free pushout, local quotient gluing, and the global fppf quotient map with pullback kernel pair and coequalizer property. Recursive helpers cover flatness, locally Noetherian/finite-presentation transfer, étale/formally-unramified stalk maps, locally-quasi-finite finite restrictions, Kähler differential bases and stalk maximal-ideal comparisons. The selected proof headers have no unpinned direct custom theorem/definition imports. This does not close general fppf sheaf descent for other actions, deeper Mathlib transitive foundations, the full group-law cocycle/open-overlap gluing, finite scheme-kernel/special-fibre, reduction/Frobenius/abq, or the separate external Lean replay.


Section 6.111 adds five exact source pins for the small-fppf sheaf interface: the FppfSiteCohomology definition; the representable-Yoneda sheaf theorem/solution; and the theorem/solution constructing a sheaf of sections of a commutative RelativeGroupLaw. The sheaf equivalence preserves multiplication, restriction and integer multiples. These direct imports resolve to this section or the previously pinned RelativeGroupLawKernel definition. This does not close noncommutative relative-group-law sections, arbitrary fppf sheaf descent, Amitsur/cocycle module descent or other quotient actions.


Section 6.112 adds 17 exact source pins for the selected `exists_section_of_fppfAmitsurTrivial` proof graph: the root theorem/solution, five helper theorem/solution pairs and five support definitions. The proof chain refines fppf sieves to finite affine covers, uses fppf-sheaf finite-product bijectivity and singleton product-Spec precoverage, descends a section by the faithfully-flat Amitsur equalizer, and uses the Spec ℤ unit-section helper. The definitions capture tensor cofaces, the Amitsur-triviality predicate, Kummer Prop. 17, fppf cohomology LES and Gm representability. This closes the selected direct import graph only. The theorem still assumes Amitsur triviality for every faithfully-flat finite-presentation ℤ-algebra; proving that condition for the relevant sheaves and closing other fppf/cocycle/module/Picard descent consumers remain open.


Section 6.113 adds 20 exact source pins (ten theorem/solution pairs) for the selected `Algebra.DescentCofaces.exists_finite_flat_unramified_nonempty_ringHom_iff_isCoboundary` graph. Under its stated faithful-flatness and coface-cocycle hypotheses, the theorem constructs a finite flat formally unramified ℤ-algebra and relates existence of a map to ℤ to the cocycle being a coboundary. The direct support graph covers PrimeSpectrum/idempotent correspondences, faithful-flat equalizer/base-change, formal-unramified integer points and the NumberField rank-one input; all direct custom imports close against these pins and the pre-existing DescentCofaces definition. This is a source-level closure of one algebraic cocycle/coboundary slice only. The larger geometric `exists_descent_of_faithfullyFlat_of_cocycle` consumer, its module/line-bundle/Picard dependencies, general fppf sheaf descent, relative-group-law open-overlap gluing, deeper Mathlib foundations and external Lean replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


Section 6.114 adds six exact source pins (three theorem/solution pairs) for three directly imported components of the geometric faithfully-flat cocycle-descent consumer: the faithfully-flat graded tensor equalizer, tensor descent-datum comparison from pure tensors, and the graded-algebra tensor-product lift from componentwise base-change. The equalizer solution uses the §6.113 equalizer-locus base-change theorem; the other two solutions have no further direct custom imports. These pins close only this selected support slice. The geometric root solution still has twelve direct theorem imports and three custom definitions unpinned; the full section-ring/Proj and invertible-module/Picard descent graph remains open. S5 remains PARTIALLY_SOURCE_AUDITED, and no external Lean 4.33.1 replay is claimed.


Section 6.115 adds four exact pins (two theorem/solution pairs) for two further direct imports of the geometric faithfully-flat cocycle-descent solution. The first establishes graded-subalgebra/base-change data from bijectivity of the tensor equalizer and closure under homogeneous decomposition. The second transports the homogeneous irrelevant ideal by proving its inclusion from positive-degree span generation. Both selected solutions contain no direct custom theorem/definition imports. The root geometric descent solution still has ten other direct theorem imports and three custom definitions unpinned; its section-ring/Proj and invertible-module/RelativePicard descent graph remains open. S5 remains PARTIALLY_SOURCE_AUDITED. No external Lean 4.33.1 replay is claimed.


Section 6.116 adds four exact source pins (two theorem/solution pairs) for the Proj-map pullback source chain in the geometric faithfully-flat cocycle-descent consumer. The direct Proj theorem establishes the relevant pullback square from componentwise graded base-change and an irrelevant-ideal inclusion; its solution imports the homogeneous-localization pushout theorem pinned alongside it. The homogeneous-localization solution has no further direct custom theorem/definition imports. Nine other theorem imports and three custom definitions remain in the geometric root solution; section-ring/Proj, invertible-module/RelativePicard and general descent dependencies remain open. S5 remains PARTIALLY_SOURCE_AUDITED. No external Lean 4.33.1 replay is claimed.


Section 6.117 adds five exact source pins for a complete selected module-ProjPresentation base-change slice: the ProjPresentation definition, its base-change theorem/solution, and the section-action pullback theorem/solution. The definition depends only on the already pinned ProjSpace definition; the base-change proof reuses already pinned ProjSpace map/pullback theorem pairs and the new section-action helper. Eight other direct theorem imports and two custom definitions remain in the larger geometric faithfully-flat root solution; section-ring/Proj and invertible-module/RelativePicard descent are not closed. S5 remains PARTIALLY_SOURCE_AUDITED. No external Lean 4.33.1 replay is claimed.
