# S4–S6 source map: modularity, level lowering and contradiction

**External repository:** `anthropics/fermats-last-theorem`  
**Immutable source revision:** `6e837e75355538c7f80bab5b956861e86c4eacc2`  
**Current local status:** see [the S4–S6 declaration audit](STAGE_04_06_AUDIT.md): S4/S5 are partial, S6 is source-audited.

## Status boundary

This file remains the navigation summary. Declaration/proof inspection is recorded in [STAGE_04_06_AUDIT.md](STAGE_04_06_AUDIT.md). That audit marks S4 and S5 partial and S6 source-audited; the partial statuses preserve unreviewed imported dependency graphs and primary-paper comparisons. The accompanying [declaration snapshot](STAGE_04_06_DECLARATION_SNAPSHOT.md) records selected theorem headers, imports, line counts and blob hashes; it does not inspect complete proof bodies or every imported dependency.

S4 and S5 remain `PARTIALLY_SOURCE_AUDITED`; S6 is `SOURCE_AUDITED` at the source-inspection level. The upstream formalization has not been rebuilt or replayed by this repository. No local proof of Fermat's Last Theorem is claimed.

## S4 — Modularity in the required semistable setting

The target is the modularity statement for the Frey curve under the exact nonzero-discriminant and semistable-model hypotheses used by the pinned development.

The mapped entry points include:

- `FreyPackage.frey_isModular`;
- `WeierstrassCurve.modularity_of_semistableModel`;
- `WeierstrassCurve.modThreeOrFiveIrreducible`;
- the Frey-specific residual modularity result with its inertia and discriminant conditions;
- the two restricted modularity-lifting results at conductor level for p = 3 and p ∈ {3, 5};
- `WeierstrassCurve.threeFiveSwitchCurve` and `WeierstrassCurve.isResiduallyModularOfLevel_of_switch`.

The source path uses a residual modularity input, restricted modularity lifting, and a 3–5 switch for the case in which the mod-3 route is unavailable. These are tailored formal statements with level, inertia, irreducibility and divisibility hypotheses. They must not be replaced in the reconstruction by unrestricted textbook versions of Langlands–Tunnell or modularity lifting.

In this formalization, `IsModular` is used through agreement of good-prime Frobenius traces with a normalized weight-two eigenform. This description is intentionally narrower than an unqualified claim about arbitrary modular parametrizations or L-functions.

**Acceptance gate for S4:** record the complete types and proof bodies of the modularity theorem, residual modularity theorem, both lifting theorems and the switch construction; trace every required local hypothesis to the Frey model; compare the restricted conclusions with the corresponding primary-paper statements.

## S5 — Level lowering to level two

The mapped top-level declaration is `FreyPackage.level_lowering_to_two`. Its selected statement header takes modularity of the Frey curve and irreducibility of the residual representation, and concludes the existence of a nonzero weight-two cusp form on Γ₀(2):

`∃ f : CuspForm (CongruenceSubgroup.Gamma0 2) 2, f ≠ 0`.

The source path factors the argument through:

- `FreyPackage.modularRepOfConductorLevel`;
- `FreyPackage.level_lowering_to_two_of_conductorLevel`;
- `FreyPackage.level_lowering_odd_prime_of_conductorLevel`;
- `FreyPackage.level_lowering_at_p_of_conductorLevel`;
- `FreyCurve.isPeuRamifieeAt_odd_of_integralForm`.

The distinction between the odd-prime removal and the residual-prime step is material. The finite-flat / peu-ramifiée condition is part of the local hypothesis and must remain explicit. In the source's terminology, “arises from” is a congruence of Frobenius traces in the stated residue setting; it must not be rewritten as an isomorphism of Galois representations.

**Acceptance gate for S5:** record the exact residual representation, conductor support, prime-by-prime hypotheses, trace-congruence modulus and coefficient field; inspect the finite-flat / peu-ramifiée input and verify that the final theorem's hypotheses are all supplied by S3 and S4.

## S6 — Vanishing of the level-two cusp-form space

The mapped declaration is `ModularForm.S2_Gamma0_2_eq_zero`. Its selected theorem header states that every element of `CuspForm (CongruenceSubgroup.Gamma0 2) 2` is zero. S5 supplies a nonzero element of exactly this space, so the two statements yield the final contradiction.

The pinned proof file imports modular-form norm/trace and dimension-formula material, congruence-subgroup results, group-index results, and finite-field tactics. The declaration snapshot records the selected imports and headers, but the complete dependency and proof audit remains open.

The adjacent level-one vanishing statement `ModularForm.S2_Gamma0_one_eq_zero` is also mapped in the declaration index. Its relation to the level-two argument must be established from the proof body, not inferred from its name.

**Acceptance gate for S6:** inspect the complete level-two theorem proof and its exact supporting dimension/index lemmas; confirm that the cusp-form type and weight agree exactly with the nonzero form produced by S5; identify the actual contradiction step and any coercions or subgroup equalities it uses.

## Pinned source files and known pin boundary

The declaration snapshot covers selected S4, S5 and S6 theorem/proof files at the immutable source revision. All eight file headers currently represented in that snapshot have matching blob hashes in `data/source-pins.json`. The registry records source blobs, not a local build of the upstream project.

Useful local records:

- [External proof spine](PROOF_SPINE.md)
- [Declaration index](DECLARATION_MAP.md)
- [S1–S3 source audit](STAGE_01_03_AUDIT.md)
- [S4–S6 declaration snapshot](STAGE_04_06_DECLARATION_SNAPSHOT.md)
- [Pinned source registry](../references/PINNED_SOURCES.md)
- [Machine-readable audit status](../data/audit-status.json)

## Global evidence boundary

- Fermat's Last Theorem is established; this repository does not claim a new proof.
- S4 and S5 are partial source audits; S6 is a source-audited final contradiction.
- A pinned source hash confirms source identity, not the mathematical correctness of a proof body.
- The external Lean formalization has not been rebuilt or replayed locally here.
- The local Lean target checks statement equivalence only.


## S5 characteristic-p dependency map

The p-step now has a dedicated [dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md). It records the distinction between global newness and the local IsNewAt coefficient condition, the construction of the finite-flat model of E[p], the Néron/toric/finite argument on J0(Np), and the trace-congruence package obtained at J0(N). The map intentionally leaves the remaining transitive Néron, Hopf-algebra and abq-fibre imports open; S5 remains partial.


## S5 Néron extension and finite-part route

Section 6 of the [S5 p-step dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) distinguishes the Neron base shRing A from the original valuation ring A used in ExtN. ExtN is an A-valued extension over shPt A: the inertia-invariant route first extends over shRing A and then base-changes to A, while the finite-flat Hopf route pulls its finite model back to A and applies the valuative criterion. finPts membership is exactly torsion plus ExtN, not finite order alone. All deeper transitive and literature obligations remain open; S5 remains partial.


## S5 global Neron-glue construction

Section 7 of the S5 dependency map tracks the finite component-indexed open charts, generic-fibre transition translations and cocycle, separatedness proof, glued relative group law, additive component map and Henselian mapping-property criterion. It distinguishes generic-fibre surjectivity of the glued model from the full Neron mapping property. Transitive graph and literature-comparison obligations remain open.


## S5 local Néron-mapping criterion

Section 8 of the S5 dependency map records the Henselian local extension mechanism: DVR stalks and integral neighbourhoods, dense sections over the algebraically closed residue field, open-neighbourhood extension, regular-local/Cohen-Macaulay dimension control for the diagonal difference, and fppf descent. The detailed transitive proof trees below the named theorems remain open; S5 remains partial.


## S5 Henselian and Hartogs foundations

Section 9 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the concrete Henselian root-lifting route, graph scheme-theoretic image and birational stalk argument, and the affine Hartogs criterion for morphisms to affine targets. The codimension-one normality criterion also explains the rational-map obstruction used to extend the diagonal difference. The transitive Hensel, associated-prime and scheme-image proof trees remain open.


## S5 direct-import closure beneath graph, Hensel and Hartogs arguments

The S5 source registry now also pins the generic-point dense-range theorem, the smooth-at Henselian algebra lift, and the associated-prime local DVR criterion, each with its theorem wrapper and proof module. These complete the immediate custom theorem-import edges identified in the Section 9 source review; the deeper Mathlib standard-etale, normality and localization foundations remain open.


## S5 Henselian lifting and height-one normality

Section 10 of the S5 dependency map now records the direct algebra behind smooth residue-map lifting and the normal-domain height-one criterion, including standard-etale/Hensel reduction, associated-prime localization, the exact-colon DVR split and the determinant trick. The remaining general presentation, Hensel polynomial and commutative-algebra foundations are still open.


## S5 component-group/Kirchhoff and Neron-glue import chain

Sections 7.8–7.10 of the S5 dependency map trace the component-group quotient from the degree-zero character lattice and positive weighted Gram map through the finite quotient determinant, difference-basis matrix and Kirchhoff count. The immediate custom imports beneath this chain and the Neron-glue chart-index proof are pinned in data/source-pins.json. Fifteen directly imported Mathlib modules are pinned under the separate mathlib-external-flt entry at the Mathlib revision confirmed by the upstream lake-manifest. Full transitive Mathlib and Neron overlap/Hopf branches remain open.


## S5 finite-part Hopf construction and direct import boundary

Section 6.6 of the S5 dependency map records the finite torsion kernel scheme, its relative group law, the affine global-sections Hopf algebra, quotient-Hopf descent, Hopf-Galois criterion, Henselian finite disjoint-open splitting and characteristic-zero etale/p-adic base-change path. The direct custom definitions and theorem/proof pairs inspected for these steps are pinned in data/source-pins.json. The subsequent Hopf-order, character-uniqueness, Tate/Kummer finite-flat and ExtN valuative proof trees remain open.


## S5 Hopf-order and prime-power uniqueness source chain

Section 6.7 of the S5 dependency map now records the integral Hopf-order construction, closure under the Hopf structure maps, convolution-power descent and the characteristic-zero etale/evaluation proof route for prime-power character uniqueness. The immediate definitions and theorem/proof pairs are pinned in data/source-pins.json. The FVect/faithfully-flat base-change and finite-projective Hopf-kernel imports remain open.


## S5 faithfully-flat FVect and point-action source chain

Section 6.8 maps the FVect devissage data from the DVR/Galois p-extension through representation subquotients, the point-character Hopf quotient, construction of a field action on the Hopf algebra, and faithful-flat base-change bijectivity. The direct imported definitions and theorem/proof pairs are pinned in data/source-pins.json. The Hopf-order greatest/least and profile comparison is a separately open layer; finite-flat Tate/Kummer and ExtN remain open.


## S5 greatest/least Hopf-order and FVect comparison chain

Section 6.9 records the greatest integral Hopf order, Cartier-dual/predual least order, FVect generator/profile normal form, Raynaud valuation-profile bound and map/comap order equality. Their direct theorem/proof imports are pinned in data/source-pins.json. Broader Mathlib algebra and Noetherian foundations remain a separate transitive boundary.


## S5 Tate/Kummer finite-flat p-torsion chain

Section 6.10 maps the Kummer carrier and its Hopf/convolution-character proofs, the Tate p-torsion finite-flat prolongation split into p≥5 and p<5, the underlying Tate torsion parametrization, and the sign-twisted Weierstrass transfer to rational localization. The immediate inspected theorem/proof modules are pinned in data/source-pins.json. The NeronExtension ExtN finite-point, valuation and Galois-stability chain remains open.


## S5 NeronExtension ExtN and finPts source chain

Section 6.11 maps the finite ptsN Hopf quotient, ExtN factorization through the valuation ring, the closure-intersection criterion, inertia fixed-field descent, generic-fibre isomorphism, decomposition-group Galois stability and finPts membership/assembly. The eleven missing direct wrapper/proof pins for these interfaces are now recorded in data/source-pins.json. Broader scheme-theoretic Mathlib foundations and the abq-fibre/reduction-surjectivity/degeneracy, Chebotarev/Eisenstein and Ribet comparison branches remain open.


## S5 prime-to-p algebraic abq family

Section 6.12 maps construction of the level-compatible abq homomorphisms, their toric kernel, full torsion range, decomposition-group equivariance and Hecke equivariance. Four supporting definitions and six theorem/proof pairs are now pinned. Direct reduction/torsion/cardinality/Hecke helper imports and the separate geometric abq-fibre/degeneracy map remain open.


## S5 abq reduction, cardinality and Hecke/Frobenius support

Section 6.13 maps the direct reduction/torsion support, exact subgroup cardinalities and period-lattice/genus exponent, decomposition-group and Hecke equivariance, and Frobenius fixed-point argument. Thirty supporting definitions and 26 theorem/proof pairs are now pinned. Deeper imports inside those proof modules and the geometric abqFibre/degeneracy construction remain open.


## S5 geometric abq fibre and degeneracy chain

Section 6.14 maps the relative Picard/torus special-fibre construction, flat-surjective degeneracy morphism, pullback compatibility, and the JZero/JHNeron kernel-pair and pullback-scheme-kernel identifications. Twenty-seven definitions and eight theorem/proof pairs are pinned. The deeper Picard, supersingular-place, Igusa and Frobenius/norm-module helper proofs remain open.

## S5 geometric abq Picard/Igusa/norm-module source layer

Section 6.15 maps the direct wrappers and proofs below the geometric abq construction for reduced kernel pullbacks, Igusa smoothness/integrality, supersingular places, Picard base change, norm modules, Frobenius pushforward and degeneracy decomposition. The 33 source blobs are pinned in data/source-pins.json. Recursive transform, chart, norm-module and dual-number imports remain open.

## S5 sheaf/module frame-kit and Cech source layer

Section 6.17 records the direct theorem/proof interfaces and definitions beneath the norm-module frame kit and two-chart Mumford Cech argument. The 119 file-level pins are in data/source-pins.json. Deeper sheafification/frame-dual/norm-product, affine-cover base-change and finite/flat K0 imports remain open.


## S5 recursive Picard/norm-module and Frobenius source layer

Section 6.16 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) traces the direct source chain from represented Picard transforms through norm-module invertibility, pullback/unit/tensor identities, curve-change and relative group-law base change, and the norm-homomorphism expression involving Frobenius. Thirty-seven additional file pins—three definitions and 17 theorem/proof pairs—are recorded in `data/source-pins.json`. The next open boundary is the deeper frame/sheafification and affine-cover/K0 support, followed by Igusa charts, supersingular divisors, finite-flat rank/DVR, dual-number/Ribet-matrix and Frobenius/decomposition imports. S5 remains partial.


## S5 Igusa properness and two-chart smoothness layer

Section 6.18 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) follows the two-chart valuative criterion, finite-type proof for the finite and inverse chart algebras, residue-field chart-ring equivalences, dimension-one local regularity and glued relative smoothness. The characteristic-zero integrality and geometrically-connected pullback entry points, together with the separate characteristic-`p` domain-tensor route, are also source-pinned. Forty-six additional file pins (23 theorem/proof pairs) are recorded in `data/source-pins.json`; the chart integral-closedness, Subalgebra/Krull-dimension, valuation-root, smooth-stalk, connected-Cech and chart-ring-equivalence imports remain transitive open obligations.


## S5 Igusa chart normality and dimension-one fibre layer

Section 6.19 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) traces both chart algebras' integral-closedness proofs and the one-dimensional fibre argument: quotient/base-change to k[X], finite torsion-free hence flat modules, the associated-prime/height-under-integral-extension divisibility step, and the flat finite-algebra PID dimension criterion. Twenty-two additional file pins (eleven theorem/proof pairs) are recorded in `data/source-pins.json`; earlier associated-prime and DVR-localization pins are reused.


## S5 connected-Cech and residue-chart equivalence layer

Section 6.20 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) traces the idempotent-lifting Cech lemma, finite middle-chart quotient, integrality/valuation-ring proof that common chart elements are constants, and the finite/inverse residue-chart algebra equivalences. Twenty-two extra source pins (eleven theorem/proof pairs) are recorded in `data/source-pins.json`; the remaining imported tensor-normality, cusp-chart/modular-polynomial and coefficient-reduction dependencies are still open.


## S5 special-fibre separability and reduced tensor products

Section 6.21 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) follows the finite/inverse chart reducedness proof through modular-polynomial separability, primitive-coset root identification, Dedekind-ψ degree, q-expansion inputs, squarefree minimal polynomial, DVR adjoin-root reducedness and generic-fibre normality. The 31 theorem/solution pairs and two definitions were resolved against the immutable upstream tree; missing registry entries were added to `data/source-pins.json`. Deeper q-expansion/Hecke, PhiGen and function-field-generation imports remain open.


## S5 q-expansion, Hecke, PhiGen and squarefree function-field generation layer

Section 6.22 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the inspected analytic q-expansion/product proofs, Hecke `HasSum` transforms, slash-invariant coefficient vanishing, cyclotomic PhiGen descent and integrality, prime-level root splitting, q-twist irreducibility, `jqN` minimal-polynomial/relative-rank formulas, modular-polynomial uniqueness and squarefree function-field generation. The current pass adds 128 file pins: 63 theorem-wrapper/solution pairs and two supporting definitions. The two existing `exists_phiIrreducible_evalSymm` and `functionFieldGeneration_iff_full_eq` pairs are reused. This is direct custom-source coverage, not an upstream Lean replay or a full transitive Mathlib audit. The remaining S5 boundary is recorded in the dependency map and `OPEN_PROBLEMS.md`.


## S5 sheafification, frame-dual/norm, norm multiplicativity and Mumford Cech/K0 layer

Section 6.23 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the direct proof bodies for determinant/sheafification frames, dual-frame evaluation, pullback-local-section compatibility, finite norm-section multiplicativity, norm-module frame maps, locally trivial two-affine-cover base change, the Cech H0/H1 kernel-cokernel comparison, and Mumford finite/flat/projective K0 plus flat-complex truncation. The current pass adds 33 theorem-wrapper/solution pairs (66 file pins). Existing presheaf-monoidal, localization/frame-cover and isIso-from-TildeGamma/localization helpers are reused. The full transitive Mathlib graph and upstream Lean replay remain separate acceptance gates.


## S5 supersingular-place divisors, genus/cardinality and finite-flat norm-rank/DVR layer

Section 6.24 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the inspected proof chain for finite supersingular j-values, perfect-field principal divisors and separability, finite/nonempty place fibres, the supersingular count/genus identity, finite-flat chart/rank transfer and smooth one-dimensional DVR stalks. The current pass adds 63 theorem-wrapper/solution pairs (126 file pins), reusing one pre-existing pair. The deeper Riemann–Roch/adelic and general Mathlib transitive foundations are still open; no upstream Lean replay is claimed.


## S5 dual-number/Ribet-matrix tangent criterion and reduced pullback

Section 6.25 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the direct proof bodies for the relative-group-law dual-number tangent criterion under the Ribet-matrix kernel condition, split-torus reducedness of the paired pullback, Poincare pullback trivialization and the rigidification isomorphism. Four theorem-wrapper/solution pairs (eight file pins) were added. The immediate custom imports and definition pins were checked; the deeper Frobenius/decomposition and Picard norm/trace imports remain open.


## S5 Frobenius norm-pushforward and residue-Frobenius dependency slice

Section 6.26 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the proof chain identifying the symmetric Neron-fibre norm map with Frobenius pushforward. The pass adds 20 theorem-wrapper/solution pairs (40 file pins) and four supporting definitions (44 pins total), covering the target proof's nine direct theorem dependencies and the eleven unique immediate theorem imports below them. Recursive helper trees remain open and are enumerated in section 6.26; this does not constitute full transitive closure or an upstream Lean replay.


## S5 Poincare ideal-sheaf pullback subtree

Section 6.27 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the recursive proof support under the Poincare inverse-module pullback: ideal comap/multiplication, invertible powers, inverse-module and pullback-module comparison, local surjectivity, invertible module criteria, monoidal tensor-unit cancellation, and the ideal-module range helper. Nine theorem-wrapper/solution pairs (18 file pins) were added. The existing duality and PresheafOfModules theorem dependencies and all direct definitions were already pinned, closing this branch's selected custom theorem imports.


## S5 Igusa local smoothness/flatness/integrality slice

Section 6.28 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the local geometric proof inputs used by the aggregate Igusa theorem: the smooth-fibre relative-dimension-one result and its irreducible-space criterion, flatness over the Dedekind base, and integrality from the two-chart geometry. Four theorem-wrapper/solution pairs (eight file pins) were added. The separate generic-fibre model/Galois-compatibility dependency remains open.


## S5 Igusa generic-fibre chart-algebra and Galois bridge

Section 6.29 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the two direct chart/model proof modules: the finite/infinite chart algebra equivalences with coefficient-embedding compatibility, followed by the generic-fibre model isomorphism and arithmetic Galois-compatible point/place correspondence. Two theorem-wrapper/solution pairs (four file pins) were added. The one custom theorem import is already pinned; the second solution has none, and all direct definitions were previously pinned. Parent generic-fibre inputs remain open.


## S5 Igusa coefficient and separating-transcendence inputs

Section 6.30 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records three selected field-theoretic inputs: the coefficient identity `coeffEmb_jq`, transfer of finite-dimensionality between simple transcendental adjunctions, and existence of a separating transcendental generator for an essentially finite-type curve-over extension. Three theorem-wrapper/solution pairs (six file pins) were added. All direct definition imports were already pinned, and these solution bodies have no custom theorem imports.


## S5 curve-over criterion and rational-function-field Place subtree

Section 6.31 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the curve-over/transcendental finite-dimensionality criterion and its selected rational-function-field support: finite residue fields, Kähler rank one, finite/infinite places of (K(t)), divisor degree and principal divisors, and the adic-valuation/order/logarithm bridge. Thirty-one theorem-wrapper/solution pairs (62 file pins) and the two missing definitions `RatFuncPlaceInfty` and `RatFuncPlaceClassification` (64 pins total) were added. All custom theorem imports in the selected solution bodies resolve within the slice or to previously pinned §6.30 inputs. The parent essential-finite-type and jBar/jNBar/Laurent/Puiseux inputs remain open.


## S5 essential finite type and jBar/jNBar adjunction subtree

Section 6.32 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the proof of essential finite type via the jBar/jNBar generating pair. Twelve theorem-wrapper/solution pairs (24 file pins) and two supporting definitions (26 pins total) were added: the adjunction equality, full modular-function-field identity and its remaining PhiGen irreducibility helper, Laurent base change, Puiseux ramification, Place/ramification extension, Hahn-series algebraic closure, and rational-function infinity order formulas. The jBar/jNBar proof's direct custom imports resolve to these pairs or to the §6.31 rational-function-field classification; other full-field inputs were already pinned. The separate curve-over/Kähler branch remains open.


## S5 Laurent-base-change principal divisors and Kähler curve-over subtree

Section 6.33 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) closes the direct `isCurveOver_modularFunctionFieldBar` proof inputs: unconditional principal divisors after Laurent base change to the full modular function field, the Laurent-base-change/adjoin tower, and the two Kähler differential results. Twelve theorem-wrapper/solution pairs (24 pins) plus the `DegeneracyTower` definition (25 pins total) cover their recursive custom theorem imports. The seven theorem imports of the long adjoin-pair solution were all matched to proof-body use-sites; its other four definitions were already pinned. Together with §6.32 the selected parent generic-fibre custom theorem graph is now source-pinned, while wider S5 arithmetic and full replay obligations remain open.


## S5 period-map and Hecke-stable lattice foundation

Section 6.34 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the period-map prerequisite layer for JZero divisibility: equivariant primitives, fullness of the period-map range, Hecke stability of the period lattice, and finite-dimensionality of cusp forms on Gamma0. Nine theorem-wrapper/solution pairs (18 file pins) and two period-map definitions (20 pins total) were added. The custom theorem imports close within this set. The complex-place dictionary, Abel–Jacobi/principal-divisor, Hecke divisor-action and prime-level norm/finiteness branches remain open.


## S5 complex-place dictionary construction

Section 6.35 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records construction of the complex-place dictionary from Laurent q-expansions: modular-form quotient representation, realization identity, order-map place construction, Gamma0 degeneracy and q-parameter coefficient uniqueness. Eight theorem-wrapper/solution pairs (16 pins) and the ComplexPlaceDictionary definition (17 pins total) were added. The direct custom theorem imports close within this slice or reuse earlier q-expansion pins. The point-place identification and Abel–Jacobi/Hecke divisor-map branches remain open.

## S5 complex-place point-place identification

Section 6.36 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the selected proof of `ComplexPlaceDictionary_exists_pt_eq_of_mem`: a place containing the coefficient-embedded q-expansion parameter `j` is represented by an upper-half-plane point. Nine theorem-wrapper/solution pairs (18 file pins) and two supporting definitions (20 pins total) were added. The direct six theorem inputs are closed by the new transcendence, finite-dimensionality, intermediate-field integrality and bounded-realization integrality pairs, together with the earlier q-expansion identity and realization formula. Recursive support includes relative-rank transport, the Dedekind-`ψ` rank identity, level-one q-expansion polynomial representation and q-expansion/discriminant integrality. All other selected custom theorem inputs resolve to previously pinned sections. This does not close Abel–Jacobi/Hecke divisor maps, prime-level norm/finiteness, constant-field genus/Riemann–Roch, Frobenius, abq-fibre/degeneracy or Chebotarev/Eisenstein/Ribet obligations; S5 remains partially source-audited.

## S5 Abel–Jacobi necessity direction

Section 6.37 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) records the selected proof of `ComplexPlaceDictionary.abelJacobi_mem_periodLattice_of_isPrincipal`: a principal divisor supported through the complex-place dictionary maps to an Abel–Jacobi sum in the period lattice. The proof uses a modular-form quotient representation, the meromorphic-order period criterion, the ramification/stabilizer identity, point-place orbit equivalence and nonzero cusp limits. Thirteen theorem-wrapper/solution pairs (26 file pins) and the `AbelFibreSum` definition (one pin) were added. Recursive dependencies remain below the Abel-fibre residue/circle-integral proof, period transformation, local j multiplicity, q-expansion quotient membership and Gamma0-orbit separation. The converse period-lattice-to-principal-divisor direction is not included; S5 remains partially source-audited.

## S5 Abel–Jacobi recursive support

Section 6.38 of the S5 dependency map records the selected recursive inputs for the necessity direction. Fourteen theorem-wrapper/solution pairs (28 file pins) and two definitions (30 pins) cover Abel-fibre finiteness and residue calculations, period-integral transformation, local j-orbit separation/multiplicity, q-expansion quotient arithmetic, Gamma0 index and projective-line cardinality, and PeriodPair lattice uniformization. The Dedekind-psi prime-power and coprime theorem pairs were already pinned and are reused. Three custom imports below the level-one residue theorem remain open: the complex dbar/residue integral formula, locally integrable simple-pole criterion, and periodic integral-vanishing theorem. The Abel–Jacobi converse and broader S5 gates remain open.

## S5 Abel–Jacobi analytic closure

Section 6.39 of the S5 dependency map adds three theorem-wrapper/solution pairs (six file pins): holomorphic dbar-integral vanishing, the simple-pole dbar integral, and periodic interval-integral vanishing on the upper half-plane. These discharge the three direct custom theorem inputs left below the level-one residue calculation. The locally integrable simple-pole criterion is the already pinned local disk argument from §6.38. The selected direct custom theorem graph for the Abel–Jacobi necessity direction is now source-pinned through the residue calculation. This remains static source audit; the converse and broader S5 obligations remain open.

## S5 Abel–Jacobi converse

Section 6.40 pins the converse `isPrincipal_of_abelJacobi_mem_periodLattice` theorem and nine immediate proof dependencies: ten theorem-wrapper/solution pairs (20 file pins). The construction passes through a degree-zero slash-invariant residue form, a meromorphic function with multiplier character, a cusp-form exponential period correction, modular-form quotient representation, Laurent-base-change realization and vanishing order outside the complex-place dictionary. Twelve lower direct custom theorem/definition imports remain open for the next dependency pass; the complete converse proof graph and broader S5 are not yet closed.

## S5 Abel–Jacobi converse direct dependencies

Section 6.41 adds 12 theorem-wrapper/solution pairs (24 file pins) for the direct curve-over, residue, logarithmic-derivative, parabolic-period, multiplier, place, cusp and q-order imports below §6.40. Their proof bodies expose 13 additional theorem imports and two definitions in canonical-divisor/Riemann–Roch/differential, realization-growth, parabolic-dimension and Petersson-multiplier branches. These remain the next open dependencies; S5 remains partially source-audited.

## S5 Abel–Jacobi converse canonical-divisor and Petersson support

Section 6.42 adds 13 theorem-wrapper/solution pairs (26 pins) and two definitions (28 pins total). The slice covers canonical-divisor and Kähler-differential structure, function-field Riemann–Roch, realization derivative/growth, parabolic dimension and Petersson-period multiplier support. Its direct proof-body imports expose 17 further theorem modules and four definitions; these are left open for the next source pass.

## S5 Abel–Jacobi converse Riemann–Roch and Petersson layer

Section 6.43 adds 17 theorem-wrapper/solution pairs (34 pins) and six supporting definitions (40 pins), covering rational-function curve-over/Riemann–Roch, elliptic fixed-point and cusp-space counts, regular-differential/q-expansion comparison, genus, parabolic periods, Petersson correction, and modular fundamental-domain boundary integrals. Its recursive imports expose 14 theorem modules and seven definitions; these remain the next open source-audit layer.

## S5 Abel–Jacobi converse residue and q-expansion dependency layer

Section 6.44 adds 26 theorem-wrapper/solution pairs (52 pins) and nine supporting definitions (61 pins). The slice covers residue theorem/Riemann–Roch, cusp-space normal forms, j-bar valuation, differential integrality, q-expansion bounds and Gamma0 realization, rational-place descent, and Petersson multiplier correction. All SHAs and unique proof mappings were verified against the upstream tree. Their recursive imports yield a new open frontier of 26 theorem modules and nine definitions.

## S5 Abel–Jacobi converse valuation and Petersson descendants

Section 6.45 adds 39 theorem-wrapper/solution pairs (78 pins) and ten supporting definitions (88 pins). The slice covers residue-trace and rational-function residue theorems, Weierstrass ramification, place/differential valuation, j-bar and Dedekind-psi identities, q-expansion analytic bounds, Gamma0 realization, rational-place descent, Hecke coefficient identities and Petersson period corrections. All paths and SHAs were checked against the upstream tree; the new proof bodies and definitions still require recursive import audit.

## S5 place-transcendence and separability dependencies

Section 6.46 adds three theorem-wrapper/solution pairs (six file pins) directly below the §6.45 valuation branch. The algebraicity-transfer theorem replaces one transcendental generator with another in a finite-transcendence-degree-one function-field extension; the place theorem proves that nonzero valuation order forces transcendence; and the order-one-place theorem proves separability over a perfect base. Their wrapper/solution mappings and all six blob SHAs were verified against the fixed upstream commit. The direct custom imports of this six-file slice are already pinned or lie inside the slice itself. This does not close the rest of the §6.45 recursive frontier: divisor evaluation/pushforward, place evaluation and differential order, Tate trace, Hahn-series ramification, modular-polynomial/Vélu/degeneracy, and Petersson/q-expansion imports remain open. S5 remains partially source-audited, and full upstream Lean replay remains separate.

## S5 place evaluation and divisor evaluation calculus

Section 6.47 adds eleven theorem-wrapper/solution pairs (22 file pins): five `Place.evalAt` laws and six `Divisor.evalFun` laws. The place lemmas give residue-evaluation congruence, base-field recovery, multiplication at rational places, inversion and integer powers with the exact valuation-subring/nonzero/order hypotheses. The divisor lemmas give addition, function multiplication, nonvanishing, integer scalar multiplication, function integer powers and the single-place quotient formula. The congruence proof uses the previously pinned maximal-ideal/adic-valuation criterion. All 22 new blob SHAs and wrapper/solution correspondences were checked against the pinned upstream revision. Their direct custom imports are contained in the slice or in the current registry. This completes the direct custom-import inventory of the pinned rational-function-field degree-one proof file; it does not certify that proof's full transitive graph or replay its body. The next valuation branch includes `Place.ord_add_eq_of_lt`; Tate, Hahn-series, modular-polynomial/Vélu/degeneracy and Petersson/q-expansion imports remain open. S5 stays partially source-audited.

## S5 differential-order valuation identity

Section 6.48 adds the theorem/solution pair for `Place.ordDiff_eq_ord_diffCoeff` (two exact pins). It converts the order of a Kähler differential into the order of its local coefficient at a place with an order-one parameter, under the upstream characteristic-zero and finite-dimensionality hypotheses. Its eight direct custom imports, including the valuation-addition lemma, were already pinned. The wrapper and solution blob SHAs were verified against the immutable source revision. This closes the direct import boundary of the pair, not an upstream Lean replay.


## S5 Tate commutator finite-dimensionality

Section 6.49 adds the theorem-wrapper/solution pair for `KwF4gRRTateCommFinite` (two exact pins). The 1,258-line solution builds the Tate projector and pole-window framework, reduces finite-dimensionality of the commutator range to a DVR quotient-power/cotangent finiteness statement, and discharges the cotangent quotient using the finite residue-field hypothesis. Its fifteen direct custom definition imports, including completion, divisor, residue and DVR structures, are already pinned. The wrapper/solution mapping and both blob SHAs were checked against the immutable upstream revision. This records the theorem's source route and immediate imports only; the internal helper graph is not independently replayed. S5 remains partially source-audited.

## S5 Tate trace compatibility for separable extensions

Section 6.50 adds the theorem-wrapper/solution pair for `tateTraceCompat_of_isSeparable` (two exact pins). The 4,419-line solution works under an integral separable extension and constructs local completion data, including compatible integral-basis data, to pass from finite-dimensional Tate commutator statements for the two fields to the trace-compatibility block-sum statement. Its fifteen direct custom definition imports are already pinned, and it consumes the §6.49 `tateCommFinite` result as an explicit hypothesis. Wrapper/solution mapping and upstream blob SHAs were checked against the fixed source revision. This closes the pair's direct import inventory only; the internal helper graph and external Lean replay remain open.

## S5 local Tate agreement

Section 6.51 adds the theorem-wrapper/solution pair for `tateAgreement` (two exact pins). Under the upstream `IsCurveOver`, perfect-base-field and finite-residue hypotheses, together with `tateCommFinite`, the 4,817-line solution constructs a Cohen/Laurent completion section, obtains the corresponding Tate kernel data, and applies the kernel-data agreement theorem. Its fifteen direct custom definition imports are already pinned; the required commutator-finiteness theorem was added in §6.49. The wrapper/solution mapping and blob SHAs were checked against the immutable upstream revision. The internal helper proof tree and full upstream replay remain open.

## S5 Tate residue differential chain rule

Section 6.52 adds the theorem-wrapper/solution pair for `tateChainRule` (two exact pins). Under an integral extension with the canonical local residue structures and finite-residue hypotheses, and given Tate commutator-finiteness for the upper field, the 2,833-line solution derives the chain rule from the Tate residue derivation-factor identity. Its fourteen direct custom definition imports were already pinned. The theorem wrapper and proof blob SHAs were checked against the immutable upstream revision. Together §§6.49–6.52 pin the four immediate Tate finite/trace/agreement/chain-rule pairs, but their internal helper proof trees and transitive completion/trace foundations remain open.

## S5 Hahn-series ramification-index invariance

Section 6.53 adds the theorem-wrapper/solution pair for `Place.ramificationIndex_eq_of_restrict_eq` (two exact pins). Under a finite Galois extension, the proof obtains a field automorphism over the restricted field carrying one place to the other and applies invariance of the ramification index under the induced semilinear action. The solution's direct custom imports are the correspondence definition, the place-extension/automorphism existence theorem, and the semilinear ramification-index action theorem; the latter remains the next unpinned dependency. This pair is the only previously missing direct theorem import of the pinned `Place.ord_dvd_of_hahnSeries_embedding_of_isGalois` proof. Blob SHAs and wrapper/solution correspondence were checked against the fixed upstream revision.

## S5 semilinear valuation transport

Section 6.54 adds the theorem-wrapper/solution pair for `SemilinearAut.ord_algebraMap_smul` (two exact pins). Given an intertwining relation between semilinear automorphisms over a field extension, the 17-line solution rewrites the algebra-map value as the action of the upper automorphism on the image of the inverse lower action, then applies the place-order action law. Its only direct custom import is the correspondence definition, already pinned. This closes the last direct theorem import of `SemilinearAut.ramificationIndex_smul`; the wrapper/solution SHAs were checked against the fixed upstream revision.

## S5 semilinear ramification-index invariance

Section 6.55 adds the theorem-wrapper/solution pair for `SemilinearAut.ramificationIndex_smul` (two exact pins). The 24-line solution unfolds the ramification-index predicate and transports its order witnesses in both directions using the inverse and forward semilinear actions; the key valuation transport is `SemilinearAut.ord_algebraMap_smul`, pinned in §6.54. Its only custom definition import is the correspondence structure, already pinned. This closes the direct custom-import chain below `Place.ramificationIndex_eq_of_restrict_eq` and the selected Hahn-series divisibility proof.

## S5 Galois Hahn-series ramification divisibility

Section 6.56 adds the theorem-wrapper/solution pair for `Place.ord_dvd_of_hahnSeries_embedding_of_isGalois` (two exact pins). Under a finite Galois extension of the rational-function field and a Hahn-series embedding with the stated linear coefficient and ramification bound, the 239-line proof constructs an auxiliary Galois extension, extends the embedding, applies the ramification-bound theorem there, and transfers the divisibility back by comparing restricted places and ramification indices. Its nine direct custom imports are now all pinned, including the §§6.53–6.55 ramification-index/semilinear-action chain. This closes the direct custom-import boundary of the selected Galois Hahn-series lemma; the parent bounded-ramification proof remains the next check.

## S5 Hecke divisor action on the Abel–Jacobi period map

Section 6.57 adds four theorem-wrapper/solution pairs (eight exact pins) for the Hecke divisor-map relation. The main theorem `ComplexPlaceDictionary.exists_mapDomain_eq_heckeDivBar_abelJacobi_sub_mem_periodLattice` constructs a lifted finitely supported divisor whose dictionary pushforward is the Hecke divisor, and proves that the difference between its Abel–Jacobi period sum and the dual Hecke action on the original period sum lies in the period lattice. Its proof reduces the divisor identity to the single-place formula `heckeDivBar_single_pt` and uses the existing Hecke-equivariant primitive to establish the period relation. The single-place formula is supported by the alpha and beta degeneracy-place restriction theorems; the beta theorem also supplies the ramification-index relation. The four solution bodies' direct custom imports are already pinned, including the modular-form quotient/realization, point-place, stabilizer and q-expansion inputs. All eight wrapper/solution blob SHAs were checked against the immutable upstream revision. The separate prime-level `heckeInputsAlong_of_prime` integrality/finiteness/norm-separability branch remains open.

## S5 prime-level Hecke input assembly

Section 6.58 adds seven theorem-wrapper/solution pairs (fourteen exact pins) for `heckeInputsAlong_of_prime` and its six immediate inputs. The assembly theorem constructs the alpha and beta degeneracy integrality properties, finite-along properties, the fundamental ramification–inertia identity, the divisor norm formula and separability in characteristic zero. The alpha/beta integrality and finite-along proofs reduce to modular-polynomial data; the ramification and norm-formula proofs reduce to place valuation and ideal-norm infrastructure. All seven theorem pairs and their exact upstream blob SHAs were checked. The next direct frontier consists of the four modular-polynomial-data helper pairs, two place valuation pairs, and the deeper ideal-norm foundations. This does not close the prime-level norm/finiteness/separability graph.

## S5 prime-level Hecke inputs: modular-polynomial and valuation support

Section 6.59 adds seven theorem-wrapper/solution pairs and one supporting definition (fifteen exact pins). The four modular-polynomial-data pairs establish alpha/beta integrality and finite-along properties from symmetric modular-polynomial data; the evaluation identity transports the modular-polynomial equation to the level-dilated q-parameter. The two place lemmas provide a positive-order element and the equivalence between zero order and unit adic valuation, used by the ramification/inertia and norm formulas. The 1,594-line `CharLFrobeniusGeomLevel` definition was also pinned because it is an explicit import of the positive-order theorem wrapper. Its four direct imports concerning Frobenius endomorphisms, Pic0, fibre polynomials and the unconditional Frobenius identity remain open. The wrapper/solution blob SHAs were checked against the fixed upstream revision.

## S5 characteristic-p Frobenius and fibre-polynomial support

Section 6.60 adds four definition modules and two theorem-wrapper/solution pairs (eight exact pins) to close the direct import boundary of `CharLFrobeniusGeomLevel`. The definitions formalize the Frobenius endomorphism package and its place/divisor/Pic0 pullback and pushforward operations, the modular-polynomial fibre reduction/factorization, and Kronecker transport for q-expansions. The geometric Frobenius identity is derived from the characteristic-p power identity for coefficient-mapped Laurent series. The definition's imports are now all pinned. Combined with §§6.58–6.59, the selected `heckeInputsAlong_of_prime` direct theorem graph is pinned through alpha/beta integrality, finite-along, ramification–inertia, divisor norm and separability interfaces. This does not replay Mathlib's transitive ideal-theory foundations or the external Lean project.

## S5 constant-field and Kummer genus-scaling foundation

Section 6.61 adds fourteen theorem-wrapper/solution pairs (twenty-eight exact pins) for the Kummer splitting-field genus-scaling statement and its immediate support. The main theorem assumes a transcendental generator with finite function-field extension, a prime exponent q, that f is not a q-th power, and divisibility of every place order of f by q; for the splitting field of X^q−f it concludes the genus formula `genusFF(F')−1 = q·(genusFF(F)−1)`. The proof constructs the curve-over, canonical-divisor, differential-generation, Riemann–Roch, constantsAreBase, Stichtenoth genus and adelic Weil-duality packages; it then proves the ramification indices are one, applies tame differential nonvanishing and the canonical-divisor Riemann–Hurwitz identity, and identifies geometric genus with function-field genus. The new direct theorem pairs include the curve-over/separability, constant-field, Stichtenoth, Weil duality, genus comparison, canonical-divisor degree, local differential regularity, tame pullback, Riemann–Hurwitz and ramification-index-one inputs. The sum ramification/inertia, divisor norm and place-order norm formulae are also pinned. Their exact wrapper/solution SHAs were checked against the fixed upstream revision. The next transitive layer remains open: RationalFunctionField Stichtenoth genus; index-of-specialty and negative-degree ell; H1 index and canonical-divisor ell/genus; local divisor-multiple; and deeper valuation norm support.

## S5 constant-field genus-scaling: Riemann–Roch and adelic closure

Section 6.62 adds the six remaining direct theorem imports beneath the §6.61 Kummer genus-scaling proof (twelve exact pins). These are the Stichtenoth genus-existence theorem over the rational-function field; the genus-reached adelic index-of-specialty formula; vanishing of the Riemann–Roch section dimension for negative-degree divisors; the identification of the adelic index with the H1 dimension; the canonical-divisor Riemann–Roch identity giving the genus; and the local differential-multiple lemma at a place. Their own immediate custom imports resolve to already pinned definitions and theorem pairs. Together §§6.61–6.62 close the selected direct custom theorem-import graph of the Kummer genus-scaling statement. Deeper Mathlib/adelic and valuation proof foundations remain distinct from this source-pin closure.

## S5 characteristic-nonzero Kummer genus and separable norm support

Section 6.63 adds four theorem-wrapper/solution pairs (eight exact pins): the Kummer genus-scaling variant with `(q : L) ≠ 0`, ramification-index-one under separable extension, the separable place norm formula, and the relative ideal norm formula for a maximal prime. The ramification-index theorem reduces to the separable place norm identity and the relative norm power formula; the latter is a short Dedekind-domain ideal norm calculation. The Kummer genus variant then reuses the §6.61–§6.62 curve/genus/Riemann–Roch foundation and the separable ramification lemma. Its direct custom imports are now pinned. The separate `two_mul_genusFF_sub_one_ge_of_isSplittingField_X_pow_sub_C` inequality still has a larger unclosed ramification/fibre combinatorics layer.

## S5 Kummer splitting-field genus lower bound

Section 6.64 adds the theorem-wrapper/solution pair for `two_mul_genusFF_sub_one_ge_of_isSplittingField_X_pow_sub_C` and four direct ramification/fibre support pairs (ten exact pins). The 430-line proof builds a finite separable splitting field, chooses a finite exceptional set containing all places with nontrivial ramification, and bounds the sum of local ramification contributions over each rational place fibre. The fibre sum is controlled by the extension degree and by the gcd of the exponent with the order of the Kummer element; the resulting inequality gives the genus lower bound. The supporting results identify the sum of ramification indices with the extension degree, identify each ramification index with the local ramification index of the fibre-center ideal, establish a finite exceptional ramification set, and show inertia degree one for rational places. Their direct custom imports are now pinned.

## S5 Pic0 divisibility and abq Hecke-generator surjectivity

Section 6.65 adds three theorem-wrapper/solution pairs (six exact pins): divisibility of the difference of two place divisors by an arbitrary positive integer, multiplication-by-n surjectivity on Pic0 over an algebraically closed characteristic-zero base, and integer multiplication surjectivity on the modular Jacobian `JZero`. The 28-line `jZero_zsmul_surjective` proof reduces to Pic0 divisibility, which in turn reduces to the place-divisor n-divisibility lemma. This closes the direct custom import chain beneath the abq Hecke-generator equivariance theorem. The place-divisibility proof still imports six unpinned constant-field/Abel–Jacobi helpers, so the transitive graph is not closed.

## S5 constant-field descent for Pic0 divisibility

Section 6.66 adds six theorem-wrapper/solution pairs (twelve exact pins) beneath `Place.exists_natCast_dvd_ord_sub_single_sub_single`: finite constant-field descent, construction of a compatible constant-field extension, realization of a place from a valuation-subring pullback, place restriction through the constant-field extension, the complex Abel–Jacobi divisibility theorem, and descent of divisor n-divisibility from the constant-field extension. This closes the named theorem's direct import boundary. The new solution bodies expose deeper open imports: linear independence over constant-field extensions; complex line-integral and Abel–Jacobi path-period infrastructure; genusFF invariance and constant-reduction/place-map/genus-index constructions; and the criterion that a place valuation subring lies in the range of the algebra map. These are the next recursive targets.

## S5 constant-field Abel–Jacobi and valuation support

Section 6.67 adds nine theorem-wrapper/solution pairs and the `ComplexLineIntegral` definition (nineteen exact pins) beneath the constant-field Pic0 divisibility chain. These provide linear independence after constant-field extension, complex charted-order identification, the Abel–Jacobi principal-divisor criterion, existence of a degree-zero representative in the path-period lattice, function-field genus invariance under constant extension, the good constant-reduction place-map identity, existence of constant reduction, the genus/Riemann-index package, and the algebra-map range criterion for a place valuation ring. Their direct wrapper/solution paths and upstream blob SHAs were checked. The new solutions expose the next lower layer: local-parameter/connected-chart, analytic differential and path-integral, genus upper/lower bounds, regular-prolongation residue-surjectivity, valuation-ring retraction/section, and comap/order-algebraMap lemmas.

## S5 complex local-parameter and place-space chart support

Section 6.68 adds five theorem-wrapper/solution pairs (ten exact pins): local parameters with meromorphic order equal to place order; uniqueness/composition of local-parameter place charts; a finite chart cover of the complex place space; connectedness of that place space from chartwise meromorphic-order identities; and realization of prescribed orders on a finite set of places. These close the direct custom-import boundary of the charted-space meromorphic-order theorem. The 1,143-line local-parameter construction still has four direct theorem imports requiring a separate audit: a power-series coefficient bound, a degree-one Hahn/Laurent-series place homomorphism, finite-dimensionality of an adjoined transcendental extension, and transcendence from nonzero place order.

## S5 local-parameter power-series and Laurent-series foundations

Section 6.69 adds the algebraic-power-series coefficient bound and the degree-one place-to-Laurent-series algebra homomorphism (four exact pins). The former supplies exponential coefficient growth for algebraic complex power series; the latter realizes a degree-one place as an order-preserving Laurent-series embedding sending a chosen order-one element to the standard uniformizer. Together with the already pinned finite-dimensionality and nonzero-order transcendence results, these close the four direct imports of the local-parameter construction. The complex charted-order branch is now direct-import closed through its local-parameter stage.

## S5 Abel–Jacobi differential and path-period support

Section 6.70 adds six theorem-wrapper/solution pairs (twelve exact pins) for differential construction with prescribed evaluation, regular path-integral interpolation from Abel–Jacobi period-lattice membership, the principal-divisor criterion from path periods in `2πiℤ`, chartwise analyticity of place evaluation, the local differential readout identity, and primitives along paths for regular differentials. These close several direct imports of the Abel–Jacobi path-period proofs. The remaining direct imports are canonical local residue K, loop path-integral reciprocity, real-span generation of the period lattice, and meromorphic-order/eventual-evaluation comparison.

## S5 canonical local residue, path primitives and raw reciprocity

Section 6.71 adds seven theorem-wrapper/solution pairs (fourteen exact pins): canonical local residue K; raw loop path-integral reciprocity; path primitives under nonnegative differential order; the local-chart primitive derivative identity; a nontrivial meromorphic linear combination with prescribed divisor vanishing; eventual linear growth of Riemann–Roch section dimensions; and the ell-difference degree bound. These close several direct imports of the Abel–Jacobi path-period and principal-divisor modules. The raw reciprocity proof remains a large unclosed 17-module cell-dissection/topology chain, including fundamental cycles, chord matrices, period-lattice span, local calculus, residue/jump/edge-integral formulas, polygon words and tree-cotree decompositions. The path-period principal-divisor proof also still needs meromorphic-order/eventual-evaluation comparison; the Riemann–Roch growth proof still needs its curve-over/constant-field/genus threshold imports.

## S5 cell-dissection topology and period-lattice support

Section 6.72 adds the CellDissection definition and seven theorem-wrapper/solution pairs (fifteen exact pins): fundamental cycles from a spanning tree, skew-symmetry of the chord matrix, real-span generation of the path-period lattice, local coefficient calculus, existence of a compatible cell dissection, tree-cotree decomposition, and polygon-word representation. These are core topological inputs to the raw path-integral reciprocity proof. The next direct imports are the place differential readout/addition identity and paired-cell-family existence; the larger reciprocity proof still depends on the remaining boundary, jump, residue and cycle identities.

## S5 local differential Laurent expansion and paired cell family

Section 6.73 adds the local differential readout theorem with a simple-pole residue term and analytic remainder, plus the 4,731-line paired-cell-family construction (four exact pins). The differential readout closes the last direct import of local coefficient calculus. The paired-cell-family proof constructs compatible paired radial cells, edge identifications, coverage, marked-point interiors and the Euler characteristic count. Its thirteen direct theorem imports remain open: fibre degree/ramification sums, Euler grid count, analytic coordinates, radial-region geometry/reparametrizations, dissection scale data and grid geometry.

## S5 paired-cell-family geometry and fibre counts

Section 6.74 adds thirteen theorem-wrapper/solution pairs (twenty-six exact pins) for the paired-cell-family construction. These supply the fibre degree and ramification sums, Euler count of the radial grid, analytic coordinates at and across places, rectangular six-arc regions, reciprocal and power-pullback regions, controlled window perimeter, edge and same-side reparametrizations, finite dissection scale data, and global grid geometry. The next direct imports are the place negative-order existence theorem, the finite-sum ramification-index identity, exact radial-region refinement, covering-map/local-coordinate power model, homeomorphic sheet decomposition, and a complex star-convex trivialization. The paired-cell-family theorem is not yet transitively closed.

## S5 paired-cell-family transitive geometry and fibre closure

Section 6.75 adds 22 theorem-wrapper/solution pairs (44 exact pins): the seven §6.74 direct helpers plus fifteen recursive place/valuation, finite-fibre, Riemann–Roch/genus, covering-map, local-coordinate and place-evaluation dependencies. The negative-order, ramification-sum, covering-map and fibre-cardinality branches now have their direct custom theorem imports represented in the source registry. All new solution import headers close against the §6.75 paths or previously pinned source modules. This closes the selected paired-cell-family dependency graph at source-header level, not by upstream Lean replay. The next open branch is the raw path-integral reciprocity proof's cell-boundary, edge, jump, residue and cycle identities.

## S5 raw path-integral reciprocity boundary, jump, residue and cycle dependencies

Section 6.76 adds thirteen theorem-wrapper/solution pairs (26 exact pins) beneath `exists_loops_pathIntegral_reciprocity_raw`: radial-loop residue evaluation, radial set-integral representation, star-convex primitives, finite-sum/scalar linearity of path integration, boundary-to-edge orientation, cell jump formulas, cycle/edge representation, period-plus-residue decomposition, dual-tree zero-jump primitives, and Kirchhoff/polygon-word identities. The raw reciprocity solution's nine direct custom theorem imports now resolve, and the radial-loop residue helper's one additional set-integral theorem import is included. These pairs close the selected source-header import graph only; complete proof-body review and external Lean replay remain open.

## S5 exact principal-divisor import correction

Section 6.77 pins the exact `hasPrincipalDivisors_of_transcendental` theorem-wrapper/solution pair imported by the finite ramification-index excess proof. It is distinct from the `_of_isSeparable` variant added earlier. All six direct custom imports of the 800-line solution are already pinned. This removes the final missing direct source-header import in the paired-cell-family finite ramification-sum branch; proof replay remains open.

## S5 raw reciprocity source-level content and sign audit

Section 6.78 reads the raw reciprocity theorem's actual statements and the central proof segments. The inspected signs are consistent: positive radial residue theorem; true-side `edgeInt` and negative false-side boundary integral; jump (J=Ψ_{true}-Ψ_{false}); flow conversion with a minus; and a second minus from the skew matrix when the double sum is transposed, giving the final positive (2πi) Abel–Jacobi term. The Riemann pairing is zero because regular differentials have no local residue contribution. The unimodularity argument uses real spanning plus cardinality to obtain linear independence, then an integer matrix inverse up to (-I), proving the determinant is a unit.

The theorem's explicit assumptions, especially global meromorphic chart compatibility `hF`, compact/connected manifold structure on the place space, the function-field hypothesis and the finite regular-differential basis, remain application obligations. A textual scan of the raw solution and thirteen §6.76 helper solutions found no `sorry`, `admit`, local `axiom` or `unsafe` declaration. No external Lean 4.33.1 proof replay was performed. This closes the source-level content/sign review for the inspected chain only; it does not establish the full theorem independently.

## S5 Mathlib lattice determinant and quotient-cardinality layer

Section 6.79 audits the component-group cardinality proof against the locked Mathlib revision. The proof obtains `c.dualBasis`, explicitly creates `Module.Free` and `Module.Finite` using the basis, and applies `Submodule.natAbs_det_basis_change` to the full-rank range of the injective Gram map. The latter uses Smith normal form over a PID: the quotient is equivalent to a product of `ZMod (natAbs smithCoefficient)`, so its cardinality equals the absolute determinant of the diagonal inclusion. The basis-change matrix is the transpose of the Gram matrix, and determinant is invariant under transpose. The PID route is grounded in `FreeModule.PID`, `InvariantBasisNumber`, Noetherian/Orzech and principal-ideal-domain sources, now file-pinned at the Mathlib commit recorded in the upstream manifest. The Kirchhoff step is a separate rank-one determinant update over `ℚ`, transported to `ℤ` by cast injectivity.

This closes the source-level dependency map for the relevant Mathlib modules; it is not a full transitive Mathlib pin set or upstream Lean 4.33.1 replay.

## S5 component-group cardinality and Eisenstein numerator

Section 6.80 adds the mass-formula arithmetic theorem-wrapper/solution pair and the component-group cardinality theorem-wrapper/solution pair (four exact pins). The arithmetic result is conditional on widths in `{1,2,3}`, subsingleton width-2 and width-3 fibres, and the mass identity `sum 1/e = (p-1)/12`. The proof counts the width-1/2/3 fibres, derives `p = 12n + 6a + 4b + 1`, rewrites the Kirchhoff count and checks the four cases (a,b\in\{0,1\}) against `(p-1)/gcd(p-1,12)`. The outer cardinality result composes that theorem with the prior componentGroup=Kirchhoff identity. All direct custom imports are now pinned. This is a source/import audit; it does not prove the mass identity or perform the independent Chebotarev/Eisenstein/Ribet comparison.

## S5 open-overlap and relative-group-law source layer

Section 6.81 pins eighteen theorem-wrapper/solution pairs for the local relative-group-law gluing theorem, uniqueness from the identity section, multiplication compatibility under composition, open-immersion extension, proper pullback factorization, connected-component subgroup construction, abelian-scheme base change/fibre structure, geometric integrality/connectedness, regular-local stalk foundations and proper/flat bijectivity criteria. All 36 blob SHAs match the immutable upstream source revision, and the corresponding solution headers were inspected. The residual nested imports are the diagonal-difference/open-extension chain, valuation-ring partial-map specialization, finite-index irreducible-component subgroup, associated-prime/smooth-curve existence, standard-smooth regular-local localization and five proper-flat fibre-bijectivity helpers. This is source-level mapping only; it does not close these recursive proofs or replay upstream Lean.

## S5 overlap, regular-local, and proper-flat fibre dependencies

Section 6.82 records fourteen theorem-wrapper/solution pairs (28 exact pins) for the nested relative-group-law extension, valuation-ring rational-map, irreducible-component, associated-prime, smooth proper curve, standard-smooth regular-local and proper-flat fibre-bijectivity branches. All wrapper/solution SHAs match the immutable source revision. The direct custom imports of the solution headers were extracted; the next recursive frontier is retained in the audit status rather than being represented as closed.

## S5 curve-model, associated-prime and standard-smooth regular-local layer

Section 6.83 adds eighteen theorem-wrapper/solution pairs and four supporting definitions (40 exact source files). It connects curve-model nonemptiness and proper/smooth affine-cover gluing, relative group-law component equality, associated-prime radical membership, its separable polynomial support, standard-smooth presentations, polynomial/etale local regularity and the smooth-field regular-stalk definitions. The direct custom import headers for these additions were traversed; the next recursion is the regular-local quotient/regular-sequence ascent, finite-type/hypersurface-model and proper-flat subalgebra-stage support. This is source-level dependency accounting, not a complete Lean replay.

## S5 regular-local ascent, separability and subalgebra-stage foundations

Section 6.84 adds three regular-local support definitions, three separability/TensorProduct theorem-wrapper/solution pairs, and the SubalgebraStages definition plus its limit-cone wrapper/solution (12 exact files). Their direct custom-import chains are closed inside the slice: regular-sequence ascent uses the quotient/non-zero-divisor definition, nilradical primeness uses the TensorProduct field criterion, polynomial irreducibility uses nilradical primeness, and the limit-cone pair uses the SubalgebraStages definition. The wrapper/solution and definition blob SHA values match the pinned upstream revision. This closes the immediate import interfaces only; the broader proper-flat finite-presentation, affine-open, gluing, faithfully-flat and adic-completion dependencies remain open.

## S5 proper-flat subalgebra, flat-localization and Proj-space dependency layer

Section 6.85 adds seven proper-flat bridge theorem/solution pairs and thirteen helper pairs plus the direct-limit and ProjSpace definitions (42 exact files). Their custom-import graph closes with the §6.84 SubalgebraStages limit-cone interface: finite-presentation pullback, compact-open and pullback gluing, closed-immersion/tensor-surjectivity, flat localization, proper factorization and Proj ratio construction. All exact blob SHA values match the immutable upstream source. This closes the direct imports of the selected proper-flat chain, not the complete external proof replay or every Mathlib foundation.

## S5 generic-point, scheme-theoretic image and DVR fraction-field layer (§6.86)

Section 6.86 adds ten theorem-wrapper/solution pairs (20 exact pins). The layer covers generic-point stalk maps, scheme-theoretic images and vanishing ideals, stalk residue/specialization, dense-range open immersions, dense affine opens in dimension one, formally smooth DVR/fraction-field criteria, integrality after flat generic base change and proper-flat global-sections criteria. The selected wrappers retain their explicit reducedness, Noetherian, integrally closed, locally finite type, DVR and proper/flat hypotheses. Their direct custom imports expose six helper theorem/proof pairs and the OrderedAffineCoverCech definition.

## S5 Cech and proper global-sections support (§6.87)

Section 6.87 adds six theorem-wrapper/solution pairs (12 pins) and OrderedAffineCoverCech (one pin). The slice covers integrally closed sections, DVR/fraction-field flatness, local open immersions, proper global-sections finiteness, flat global-sections pushout and Cech finiteness of the unit module. The next direct dependency is CechFinite_of_isProper and its four integral/pushforward/preimage helper pairs plus OModulePresheafConstructions.


## S5 Cech finite-proper induction and O-module presheaf support (§6.88)

Section 6.88 adds the proper Cech-finiteness theorem-wrapper/solution pair, four helper theorem-wrapper/solution pairs and two OModule-presheaf definitions (12 exact pins). The root contract assumes a Noetherian base, proper morphism, coherent and quasicoherent presheaf, and an ordered affine cover. Its solution uses Noetherian induction on closed supports, the closed-immersion pushforward equivalence, the proper-integral unit-presheaf result and preimage support transfer. The two definitions provide the constructions and morphism/cochain interfaces required by those proofs; OModulePresheafHom reuses the §6.87 OrderedAffineCoverCech definition.

The four helper solution headers expose 23 next project-specific imports (8 ideal-filtration/devissage, 1 cochain equivalence, 14 Leray/Chow/projective-cover/spectral-sequence). These are unpinned and remain the next recursion boundary. All twelve exact upstream blob SHAs match the immutable external source commit. S5 remains PARTIALLY_SOURCE_AUDITED; no external Lean replay is implied.


## S5 ideal-power quotient, Chow/Leray and spectral-sequence layer (§6.89)

Section 6.89 adds 20 theorem-wrapper/solution pairs and three supporting definitions (43 exact pins) for ideal-power quotient devissage, coherence/quasicoherence/support, affine short-exact-sequence Cech finiteness, cochain-equivalence transport, Chow/projective-Chow data, projective closed-immersion Cech finiteness, Leray relative cohomology and bounded double-complex spectral-sequence support. This closes the 23 direct imports exposed by the §6.88 helper solutions. The new solution headers expose 21 further imports; one ProjSpace definition is already pinned and twenty additional files remain to be audited. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 Leray, ordered affine-cover and projective Cech foundations (§6.90)

Section 6.90 adds three definitions and seventeen theorem-wrapper/solution pairs (37 pins), closing the 21 imports recorded after §6.89. It supplies the bounded double complex, Leray bicomplex, ordered affine covers of opens, affine-SES cohomology exactness, Cech differential square-zero, ideal-power annihilation, proper-integral basic-open generic freeness, cokernel coherence/quasicoherence, integral vanishing-ideal subschemes, Proj base-change and Cech finite-generation interfaces. The checked solution headers expose nine more theorem wrappers whose paired solution trees remain open. S5 remains PARTIALLY_SOURCE_AUDITED; no upstream Lean replay is claimed.


## S5 projective-Cech twist and graded-module closure (§6.91)

Section 6.91 adds two ProjSpaceCech definitions and eleven theorem-wrapper/solution pairs (24 exact pins). This corrects and closes the recursively inspected imports from §6.90: two ordered-cover augmentation exactness theorems, the graded-module differential square-zero, presentation kernel/cohomology finite generation, finite-product cohomology equivalences, twist/graded-free comparison and twist cohomology finiteness. The eleven solution headers reveal no further unpinned custom module imports after including the two previously missing definitions. This closes the inspected Cech/Leray/Proj subgraph only; S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 Hecke divisor-map inertia-degree support (§6.92)

Section 6.92 adds the `inertiaDegAlong_eq_one_laurentBaseChange` theorem/solution pair (2 exact pins). Under an algebraically closed coefficient field and an integral Laurent-base-change map, it reduces inertia-degree one to the degree-one target-place result via the multiplicative degree relation. This was the only unpinned custom import in the inspected `heckeDivBar_single_pt` proof header; the helper's other custom imports were already pinned. The selected Hecke map-domain and prime-level-input proof headers have no other missing custom-import pin at this pass. Full theorem-content review, literature comparison and upstream Lean replay remain distinct gates; S5 stays PARTIALLY_SOURCE_AUDITED.


## S5 Hecke and Abel–Jacobi proof-body review (§§6.93–6.94)

Section 6.93 reviews the Hecke divisor-map identity and the prime-level input package at proof-body level: a pointwise Hecke divisor formula lifts to finitely supported divisors, an equivariant primitive gives the Abel–Jacobi period relation, and degree zero removes the base-point correction. The `HeckeInputsAlong` theorem explicitly combines alpha/beta integrality, finite-along, beta ramification–inertia, alpha norm formula, characteristic-zero separability and a principal-divisor instance.

Section 6.94 reviews the Abel–Jacobi converse: residue separation yields a meromorphic function with a multiplier; the cusp-form exponential correction kills the multiplier; realization in the Laurent-base-change field converts its meromorphic-order data to divisor valuations; the point-identification theorem handles places in the dictionary image and the realization criterion gives zero order outside it. The five selected solution headers have no unpinned direct custom import in the current registry. These are source-level inspections, not compilation or external kernel replay. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 constant-field principality descent (§6.95)

Section 6.95 adds a span criterion for elements of an upper function field that are integral at all places not lifted from the lower field, plus a divisor-principality descent theorem (two theorem/solution pairs, 4 exact pins). The span proof uses a basis over `K(x)`, a base-changed basis over `K'(x')`, trace-dual coordinates and valuation regularity. The parent proof lifts each lower place uniquely, bounds the target divisor by a principal divisor using a Gauss valuation inequality, and concludes from an effective degree-zero divisor. The helper's other direct custom imports are already pinned; their recursive proof bodies remain the next boundary. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 constant-field genus comparison (§6.96)

Section 6.96 adds the two genus comparison inequalities (two theorem/solution pairs, four exact pins) under algebraically closed constants, finite-type function-field generators, compatible scalar towers and curve assumptions. The first direction transports a divisor with zero index of speciality and preserves its degree and Riemann–Roch dimension; the reverse direction transports a Stichtenoth genus divisor and applies the nonnegative index bound. The two solution headers expose six further theorem imports, listed in `docs/NEXT_SESSION.md`; their recursive dependencies remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 constant-field genus comparison and Stichtenoth divisor support (§6.97)

Section 6.97 adds seven theorem/solution pairs (14 exact pins), proving the two genus inequalities and recording their Place, divisor, Riemann–Roch, finite-residue and Stichtenoth support. This closes the six direct imports from the §6.96 genus-comparison solutions plus the transitive single-place genus-reached helper. The seven solutions expose six further wrappers for constant-field linear independence, separable valuation lifting, finite-dimensional adjunction, constant-field span, L-space mapDomain inclusion and index-zero single-place construction. Those are the next recursive boundary. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 constant-field Riemann–Roch support (§6.98)

Section 6.98 adds seven theorem/solution pairs (14 exact pins) for constant-field linear independence, separable valuation-subring lifting, separable transcendental generation, trace-span, L-space mapDomain inclusion, zero-index single-place construction and omega-space finite-dimensionality. This closes the six imports exposed by §6.97 and adds the omega-space finite-dimensionality support. The L-space inclusion proof reveals one next Riemann–Roch membership theorem, whose solution then imports a valuation-sum inequality helper; these form the next recursive import boundary. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 Riemann–Roch coefficient recovery and valuation-sum support (§6.99)

Section 6.99 adds two theorem/solution pairs (4 exact pins) beneath the §6.98 L-space mapDomain theorem. They establish the coefficient-wise lower L-space membership criterion and the valuation-order/nonvanishing estimate it consumes. Their other direct custom theorem imports are already pinned. Combined with §§6.97–6.98, the selected constant-field genus/Riemann–Roch dependency slice has no remaining unpinned direct custom theorem imports at the inspected header boundary; broader S5 dependencies and the external Lean replay remain open.


## S5 period-lattice quotient and torsion-cardinality dependencies (§6.100)

Fifteen theorem/solution pairs (30 exact pins) plus `PoleDivisorPackage` (one definition pin) now cover the selected direct-import slice from the JZero torsion-cardinality theorem through the Hecke-equivariant JZero/Pic0/period-lattice quotient maps, the real-spanning integral period-lattice basis, the generic quotient-torsion cardinality result, finite constant-field divisor torsion descent and eight direct Place/Riemann–Roch/constant-field helpers. Their observed direct custom imports resolve to the new set or existing registry entries. The source scan found no `sorry`, `admit` or local `axiom` declarations in the selected proof files. This remains a source-level audit; finite scheme-kernel/flatness and special-fibre geometry, Frobenius/abq descendants and the external Lean replay remain open.


## S5 Henselian finite-part idempotent decomposition (§6.101)

The Henselian-local finite/open-closed decomposition used by the finite-part Hopf algebra required one further theorem/solution pair: an idempotent whose quotient is finite for a finite-type quasi-finite algebra. The pair (254 source lines) is now pinned. Its unique idempotent-lift theorem dependency and that theorem's étale-lifting input were already pinned. Related Hopf algebra and scheme-kernel interfaces were source-inspected and their direct custom imports were already registered. This closes the selected direct custom-import edge; deeper Henselian/smooth lifting and special-fibre finite-flat geometry remain open.


## S5 regular-local depth and patching-system type dependency (§6.102)

The direct definition import required by `IsRegularLocalRing.depth_self_eq_ringKrullDim` is now pinned: `Definitions.Def_Patching_SystemTypes` defines `Module.depth` and the local adic-topology/patching-system predicates. Its theorem wrapper and 2,707-line solution were already pinned. The selected associated-prime, normal-localization and DVR proof pairs were source-inspected and their observed direct custom imports were already pinned. This resolves the missing project-local definition edge, not the still-open radical-colon, determinant-trick, wider DVR or Mathlib-transitive proof obligations.


## S5 associated-prime DVR radical-colon and determinant support (§6.103)

The radical-to-exact colon conversion is a local lemma in the already-pinned associated-prime/DVR proof solution, derived from Noetherianity by choosing the least power of the maximal ideal contained in the colon ideal. The determinant-trick/integrality step is Mathlib `isIntegral_of_smul_mem_submodule` from `Mathlib/RingTheory/IntegralClosure/Algebra/Basic.lean`; the principal-maximal-ideal-to-DVR criterion is `IsDiscreteValuationRing.TFAE` from `Mathlib/RingTheory/DiscreteValuationRing/TFAE.lean`. Both Mathlib files are pinned at the external FLT Mathlib revision. The selected DVR localization solution imports the already-pinned associated-prime DVR theorem wrapper; no additional direct custom theorem import was found. Broader DVR and Mathlib transitive closure remain open.


## S5 polynomial Henselian regular-local criterion (§6.104)

Section 6.104 adds six theorem/solution pairs (12 exact pins) for the selected polynomial regular-local criterion over a Henselian DVR and five direct helpers. Their source contracts retain formal smoothness, formal unramifiedness, essential finite type and residue-field compatibility. The three additional direct support wrappers—smooth-point Hensel lifting, regular-local domain and complete orthogonal idempotents—were already pinned. No unpinned direct custom theorem or definition import remains in the selected solution headers. Broader standard-smooth/Henselian lifting and Mathlib transitive dependencies remain open; no external Lean replay is claimed.


## S5 Neron chart-overlap, inertia and smooth-stalk source dependencies (§6.105)

Section 6.105 adds six complete theorem/solution pairs plus the missing solution body for one already-pinned wrapper (thirteen exact pins) beneath the existing Neron-glue chain. This covers the inertia-fixed DVR subring and valuation/inertia equivalences, the maximal ideal and inertia subgroup in a finite Galois ring of integers, prime-localized domain/normality of smooth and etale algebras, and section lifting from a local Spec-stalk. The selected proof headers have no unpinned direct custom theorem or definition imports. This closes the selected direct import frontier only; deeper Mathlib scheme-gluing/pullback and relative-group-law correction/overlap proof graphs remain open.


## S5 affine Hartogs and rational-map extension source closure (§6.106)

The selected Hartogs root and rational-map specialization theorem/solution pairs were verified against the exact external FLT source commit and registry SHA. The Hartogs solution is 423 lines and contains the affine height-one denominator argument, localization proof of integral closure, construction of integral affine opens, uniqueness on nonempty dense overlaps and `Scheme.Cover.glueMorphisms` assembly. Its only direct custom theorem import is the already-pinned height-one fraction-field criterion; that solution in turn imports the already-pinned associated-prime height-one theorem. The rational-map solution imports only the Hartogs wrapper. No new source pins were required, and no unpinned direct custom theorem/definition import remains in these selected files. Deeper Mathlib transitive foundations and external full Lean replay remain open.


## S5 generic-graph image, birational DVR-stalk and fromSpecStalk chart extension (§6.107)

Ten theorem/solution pairs and one supporting definition (21 exact source pins) now cover the selected direct-import path from the scheme-theoretic image and generic-point stalk isomorphism through birational DVR-stalk, local index-one extension, fromSpecStalk spreading and chart-neighbourhood extension. Their observed custom imports resolve to these entries or previously pinned generic-fibre, smooth-stalk, irreducible-component and Neron endomorphism-extension sources. The topology constructible-image helper is proved by self-contained Boolean-sublattice induction. This closes the selected direct source-import boundary only; the broader relative-group-law correction and open-overlap chart proof graph, fppf and deeper Mathlib scheme-theoretic transitive foundations remain open.


## S5 relative-group-law closed range/image/closed immersion support (§6.108)

Four theorem/solution pairs (8 exact pins) now cover closed range of a relative-group-law homomorphism, a closed-immersion criterion for mono maps with reduced source, the induced relative group law on the scheme-theoretic image of a flat quasi-compact map, and the nonempty flat open-preimage helper. Their selected direct custom theorem imports resolve to this set or prior pins. The generic-flatness helper's only custom import is the already-pinned `Module.Flat.exists_ne_zero_flat_localization_tensorProduct`. No unpinned direct theorem/definition imports or unsafe declaration tokens were found. The broader correction/cocycle and open-overlap chart-gluing proof remains open.


## S5 Cohen–Macaulay and regular-local depth/height source closure (§6.109)

Five theorem/solution pairs (10 exact pins) now close the direct custom import chain beneath the Cohen–Macaulay quotient-height theorem and diagonal-difference extension. The pairs cover local dimension drop by a parameter, depth bounds at associated primes, depth decrement for regular elements, quotient-module depth invariance, and prime-ideal height decrement. The Cohen–Macaulay solution's imports are covered by these four helpers plus the already-pinned Cohen–Macaulay definition; the Ideal helper imports the newly pinned local dimension theorem; Module depth solutions import only the already-pinned Patching_SystemTypes definition. All source files were checked at the exact external snapshot, and no `sorry`, `admit` or local `axiom` token was found. Fppf kernel-pair descent remains open.


## S5 fppf action, kernel-pair quotient and saturated-slice source closure (§6.110)

Thirty-eight theorem/solution pairs and one supporting definition (77 exact pins) now cover the selected fppf quotient of the closed-subgroup action. The graph runs from the action-shear equivalence relation and étale finite-locally-free slice relations through saturated local quotient opens, affine quotient construction, and scheme-level gluing of local fppf quotients. The global quotient theorem constructs a flat, locally-finitely-presented, quasi-compact, surjective map whose self-pullback is the action kernel pair, together with the coequalizer property.

The recursively inspected support includes flatness under affine/faithfully-flat composition, locally Noetherian and finite-presentation transfer, affine neighbourhoods for finite maps, finite-locally-free equalizer/pushout rings, étale/formally-unramified stalk criteria, locally-quasi-finite finite restrictions, Kähler-differential bases, stalk maximal-ideal comparisons and the relative-group-law germ correction. The `RelativeGroupLawAction` definition is now pinned with this graph. The selected solution headers have no unpinned direct custom theorem/definition imports. This closes this selected action/kernel-pair quotient source path only; general fppf sheaf descent for other actions and deeper Mathlib transitive foundations remain open.


## S5 small-fppf site and commutative relative-group-law sheaf path (§6.111)

Five source pins now close the selected small-fppf sheaf interface: site/topology definition; representable-Yoneda sheaf theorem and solution; and commutative relative-group-law section-sheaf theorem and solution. The latter identifies local sections with scheme morphisms over each fppf object, preserving multiplication, restrictions and integer multiples. Its solution uses only the previously pinned RelativeGroupLawKernel definition and the newly pinned representable-sheaf theorem; the representable-sheaf solution uses the site definition. General fppf sheaf descent for other sheaves/actions and Amitsur/cocycle descent remain open.


## S5 fppf Amitsur-triviality section-existence source chain (§6.112)

Seventeen exact source pins now close the selected `exists_section_of_fppfAmitsurTrivial` direct import chain: the root theorem/solution; the finite-cover refinement, finite-product fppf sheaf bijectivity, singleton product-Spec precoverage, faithfully-flat Amitsur equalizer/unique-section and Spec ℤ unit-section helper theorem/solution pairs; and the FppfKummerProp17, FppfAmitsurTrivial, DescentCofaces, FppfCohomologyLES and FppfGmRepresentable definitions. The root result assumes a short-exact sequence of fppf abelian sheaves ending in the constant ℤ sheaf and Amitsur triviality on all faithfully-flat finite-presentation ℤ-algebras; under that hypothesis it constructs a splitting section. The selected direct custom theorem/definition imports are closed. This does not prove the Amitsur-triviality hypothesis in general or close other faithfully-flat cocycle/module/Picard descent consumers.


## S5 faithfully-flat DescentCofaces cocycle/coboundary support (§6.113)

Twenty exact source pins (ten theorem/solution pairs) now close the selected `Algebra.DescentCofaces.exists_finite_flat_unramified_nonempty_ringHom_iff_isCoboundary` direct-import chain. The proof uses four PrimeSpectrum fibre/idempotent and convolution helpers, two faithfully-flat equalizer/base-change helpers, and three support pairs for descent-datum base change, formally-unramified integer points and the NumberField rank-one criterion. The `Def_Algebra_DescentCofaces` source was already pinned and is reused. All selected direct custom imports resolve to this source set or the existing definition pin; no unsafe declaration tokens were observed in the ten solution bodies. The larger geometric faithfully-flat module/line-bundle/Picard descent consumers and full external Lean replay remain open.


## S5 geometric faithfully-flat descent tensor support (§6.114)

Six exact source pins now cover three direct theorem dependencies of the geometric faithfully-flat cocycle-descent solution: the graded tensor equalizer, the tensor descent-datum comparison identity from pure tensors, and the graded-algebra tensor-product lift under componentwise base-change. The equalizer solution uses the §6.113 equalizer-locus base-change theorem, while the other two selected solutions are direct-import self-contained. This does not close the geometric root solution, which still has twelve other theorem imports and three custom definitions unpinned; section-ring/Proj, invertible-module/Picard descent and external replay remain open.


## S5 geometric faithfully-flat descent graded-subalgebra and Proj support (§6.115)

Four exact source pins now cover two further direct theorem dependencies of the geometric faithfully-flat cocycle-descent solution: graded-subalgebra/base-change reconstruction from tensor-equalizer bijectivity, and the irrelevant homogeneous-ideal image inclusion from positive-degree span generation. Both selected solutions are direct-import self-contained. Ten theorem imports and three custom definitions remain outside the pinned geometric root frontier; section-ring/Proj, invertible-module/RelativePicard descent and external replay are still open.


## S5 geometric descent Proj pullback support (§6.116)

Four exact source pins close one direct Proj pullback dependency of the geometric faithfully-flat cocycle-descent solution and its homogeneous-localization pushout support. The Proj proof depends only on the pinned `HomogeneousLocalization.Away.isPushout_map_of_isBaseChange` pair; the latter solution has no further direct custom theorem imports. Nine other root theorem imports and three custom definitions remain unpinned.


## S5 module ProjPresentation base-change support (§6.117)

Five exact pins add the ProjPresentation definition, the module ProjPresentation base-change theorem/solution and the section-action pullback helper theorem/solution. The definition and base-change proof's ProjSpace dependencies are closed by earlier pins; the helper solution is direct-import self-contained. Eight theorem imports and two custom definitions remain in the geometric faithfully-flat root proof.


## S5 GradedOAlgebra canonical-map Proj composition support (§6.118)

Six theorem/solution pairs and four definition blobs (16 total pins) close the selected `IsCanonicalToProj_comp_map_eq_comp` dependency graph: four intermediate Proj map/preimage/composition helpers, the Proj basic-open product identity, and the module V2/section-ring/ToProj definition chain. All lower module/sheaf dependencies are already pinned; the selected direct custom imports are closed. Seven other direct theorem imports of the geometric faithfully-flat root remain open.


## S5 section-ring pullback and invertible-module support (§6.119)

Forty-two new pins (20 theorem/solution pairs and two definitions) close both `includeLeft/includeRight` section-ring pullback branches and their tensor-power, section-linear-equivalence, affine-open, locally-trivial quasi-coherent O-module and invertible-module monoidal support. The previously pinned pullback frame-on and local-triviality localization theorem/solution pairs are reused, along with the existing Cech/module/Proj/RelativePicard/ExteriorPower/ModulesDet definitions. Five direct theorem imports remain in the geometric faithfully-flat root proof.


## S5 section-ring construction and FrameOn/tensor-section support (§6.120)

Sixteen exact pins close the direct section-ring construction dependency and its FrameOn/tensor-section graph: eight theorem/solution pairs for invertible-module monoidality, tensor-power/section FrameOn, tensor-power addition, right-unitor, associator and sheafify multiplication. The graph reuses lower module/sheaf definitions and the already pinned tensorHom/inverse-image monoidal support. Four direct theorem imports remain in the geometric faithful-flat root.


## S5 canonical-to-Proj construction and isomorphism support (§6.121)

Thirty new pins (fifteen theorem/solution pairs) close the canonical-to-Proj construction and isomorphism imports, together with their frame-generation, scalar-power, basic-open, local restriction, universally-closed and dense-range support. The lower GradedOAlgebra/Proj definitions and earlier §6.118/§6.119/§6.120 helpers are reused. Two direct theorem imports remain in the geometric faithful-flat root proof.


## S5 invertible-module cocycle pullback support (§6.122)

Thirty exact pins (fifteen theorem/solution pairs) close invertible-module cocycle pullback and its affine faithful-flat descent, generic stack, open-cover, tilde pullback, cocycle equalizer and rank-one projective support. Existing Neron/RelativePicard/TildePullback/DescentCofaces definitions and rank-one/section helpers are reused. One direct theorem import remains in the geometric faithful-flat root: section-ring cocycle symmetry.
