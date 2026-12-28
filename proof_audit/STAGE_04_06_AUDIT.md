# S4–S6 source audit: modularity, level lowering, final contradiction

**External source:** anthropics/fermats-last-theorem  
**Immutable commit:** 6e837e75355538c7f80bab5b956861e86c4eacc2  
**External Mathlib commit:** db584cd6d46c92f209a44c0f1c829460d327499d  
**Initial declaration audit:** 27 December 2026  
**Latest S5 source update:** §6.144, 28 December 2026

## Status

| Stage | Status | Evidence and boundary |
|---|---|---|
| S4 — semistable modularity | PARTIALLY_SOURCE_AUDITED | Direct weight-one/weight-two, Hecke–Galois, ordinary/flat, deformation/patching/R→T and conductor proof-body crosswalk is pinned. The exact Wiles/Taylor–Wiles local-hypothesis comparison and deeper transitive dependencies remain open. |
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Conductor-level induction, q′ and residual-p lowering routes, finite-flat p-step, abq lower-torsion bridge, prime selectors and S5/S6 output interface are mapped. Lower geometric support and exact material Ribet comparisons remain open. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact level-two vanishing proof, index calculation, weight-6 norm argument, and Mathlib rank/zero-detection inputs inspected. |

These are static source-audit statuses. The external project has not been rebuilt or replayed by this repository. The local Lean package checks statement equivalence only.

## S4 — semistable modularity

WeierstrassCurve.IsSemistableModel W means that for every prime q, if q divides Delta(W), then q does not divide c4(W). This is the exact integral-model condition consumed by the formal modularity theorem.

The modularity predicate is trace-based:
- IsModularModelOfLevel W N supplies a normalized weight-two eigenform on Gamma0 N.
- At every prime q of good reduction outside N, its q-th Fourier coefficient equals the Frobenius trace W.apOfModel q.
- IsModular E means an integral Weierstrass model has such a modular level.

This predicate is not, by definition alone, a claim about an arbitrary modular parametrization, Galois representation isomorphism, or equality of L-functions.

Residual modularity is a congruence statement: a normalized eigenform and a maximal ideal of the integral closure of Z in C containing p are supplied; for good q outside the residual level and q different from p, the Fourier coefficient is congruent to the Frobenius trace modulo that ideal.

The exact conductor-level target supplies positive squarefree N, identifies its prime support exactly with the prime support of the discriminant, and supplies a modular model at N.

The inspected theorem interfaces are:
1. WeierstrassCurve.modularity_of_semistableModel: nonzero discriminant and the exact semistable-model predicate imply modularity of the rational curve from the integral model.
2. WeierstrassCurve.modThreeOrFiveIrreducible: under the same hypotheses, the mod-3 or mod-5 representation is irreducible.
3. The Frey-specific residual-modularity theorem at p=3 produces a positive residual-modular level M, ensures no q different from 3 has q^3 dividing M, and when 9 divides M supplies absence of nonzero inertia-fixed 3-torsion.
4. The restricted p=3 lifting theorem requires residual modularity, an inertia condition when p² divides the starting level, and cube-free support away from p.
5. The restricted p in {3,5} lifting theorem requires p² not dividing the starting level and q³ not dividing the level for every q different from p.

The lifting outputs the exact squarefree conductor-level modularity target. They are not unrestricted modularity-lifting statements.

### 3–5 switch

The inspected semistable modularity proof has two cases.

- If the mod-3 representation is irreducible, construct residual mod-3 data and apply the restricted p=3 lifting theorem.
- Otherwise mod-5 irreducibility follows. An auxiliary semistable curve W' with mod-3 irreducibility is constructed. Its 5-torsion is Galois-equivariantly linearly equivalent to that of W; a separate Frobenius-trace theorem converts this into congruence modulo 5 at primes good for both curves and distinct from 5.
- Obtain an exact-conductor modular model for W', transfer residual modularity to W at 5, prove 25 does not divide N and the required cube-free conditions, then apply restricted p=5 lifting.

The separate abstract predicate ThreeFiveSwitchCurve contains additional unipotence and local-at-3 data. It must not be conflated with the public threeFiveSwitchCurve theorem, whose inspected output is the auxiliary curve and mod-5 trace congruence.

### Why S4 remains partial

The direct S4 proof-body crosswalk is now complete and pinned: weight-one/weight-two conversion; capped Hecke datum and Frey residual bridge; adic Galois/Hecke datum and residual equivalence; ordinary/flat local-condition constructors; both restricted p=3 and p∈{3,5} finite-extension/patching routes; universal deformation rings; R→T and patched modularity; and conductor-level output. Exact wrapper/solution blob SHAs are in S4 matrix §6 and `references/PINNED_SOURCES.md` §121. This closes the direct content-audit gate, not the full transitive import graph or external Lean replay.

The remaining literature comparison is explicit: formal deformation types require global residual absolute irreducibility, while Wiles 0.2 states absolute irreducibility after restriction to a particular quadratic field; the formal ordinary/flat predicates do not textually state Wiles's ramified q≡−1 alternative. Taylor–Wiles is represented structurally by the power-series-level PatchingDatum and patched-module R→T proof, but exact local and auxiliary-prime hypothesis equivalence remains open. Keep S4 PARTIALLY_SOURCE_AUDITED.

## S5 — level lowering to level two

FreyPackage.IsConductorLevel P N contains positivity, squarefreeness, and the property that every prime divisor of N divides a*b*c.

FreyPackage.ModularRepOfLevel P N is not an assertion that two Galois representations are isomorphic. It supplies a normalized weight-two eigenform, an integral model, a maximal ideal containing p, and congruence of Fourier coefficients with Frobenius traces at good primes outside the level and different from p.

The public FreyPackage.level_lowering_to_two theorem takes trace-based modularity of the Frey curve and irreducibility of its residual representation at p. It concludes that a nonzero weight-two cusp form on Gamma0(2) exists.

For a prime q different from 2 and p, the odd-prime lowering theorem requires q to divide N, the squarefree conductor data, residual irreducibility, a modular representation at N, and residual unramifiedness at q. It outputs a divisor level M of N with q not dividing M.

The Frey-specific unramifiedness proof splits:
- q not dividing abc: good reduction, hence unramifiedness;
- q dividing abc: bad multiplicative reduction. For odd q the proof establishes:

    v_q(Delta_Frey_integral) = 2*p*v_q(a*b*c).

The factor 2^8 in the discriminant identity has zero q-valuation for odd q, so p divides the valuation. Together with q|Delta and q not dividing c4, this supplies the multiplicative-reduction criterion. Squarefreeness gives q² not dividing N, so replacing N by N/q removes q.

The residual-characteristic p step is separate. AtPNewLowering assumes positive N0 with p not dividing N0, irreducibility, local IsPeuRamifieeAt p p, and a newform at level N0*p new at p; it yields a modular representation at level N0. Squarefreeness gives p² not dividing N. The Frey peu-ramifiée input says p divides the p-adic valuation of the discriminant and is derived from the same valuation identity because the Frey exponent is odd and p≥5.

AtPNewLowering is a separate imported theorem package, not a consequence of squarefreeness alone. Its complete proof and the newform bad-prime coefficient dependency chain remain open.

The conductor-level reduction uses strong induction:
1. remove q different from 2 and p;
2. otherwise remove p;
3. if neither applies, every prime divisor is 2, and squarefreeness gives N|2;
4. the positive remaining levels are 1 or 2;
5. both weight-two cusp-form spaces vanish, contradicting the normalized eigenform.

The exact trace-congruence meaning is preserved; it is not promoted to a representation isomorphism.

### Why S5 remains partial

The induction, q′-removal and residual-characteristic p-step interfaces are mapped in the S5 root matrix. The p-step uses a finite-flat E[p] Hopf model and lower-level Hecke-torsion transfer; the q ≡ 1 detour has a distinct two-new torsion helper. The remaining boundary is the lower DR/relative-Picard/Čech/Igusa/Néron/Raynaud/component-group and supersingular-node/toric-rank support, together with exact material comparison against Ribet 1990. The two-new helper is not a restatement of Ribet Theorem 5.3.

## S6 — vanishing at level two

ModularForm.S2_Gamma0_2_eq_zero says every form in CuspForm (Gamma0 2) 2 is zero. The proof:

1. Proves the index of Gamma0(2) in SL(2,Z) is 3 by identifying its left cosets with the three nonzero first-column vectors in F2².
2. Applies the norm from Gamma0(2) to level one. The norm multiplies weight by the subgroup index, so weight 2 becomes weight 6.
3. Uses Mathlib CuspForm.rank_eq_zero_of_weight_lt_twelve: the level-one cusp-form space has rank zero below weight 12.
4. Uses the local CuspForm.norm_eq_zero_iff and Mathlib ModularForm.norm_eq_zero_iff to turn zero norm into the zero function, hence f=0.

The auxiliary level-one theorem S2_Gamma0_one_eq_zero follows from the same dimension result and is used when the level-reduction induction leaves level 1.

S5 supplies a nonzero form of exactly CuspForm (Gamma0 2) 2; S6 proves every form of that exact type is zero. Level and weight match.

S6 is source-audited at declaration/proof level for the final contradiction. This is not a local replay of the external project.

## Remaining work

- S3: finish only the named lower Néron/Fppf/Kummer, characteristic-ℓ fibre-model/Raynaud/PlaceSpecialization and p=2 inertia-field/NodeChord dependencies; complete the Mazur/Ribenboim/regular-prime hypothesis comparison.
- S4: complete the clause-level Wiles 0.2/Taylor–Wiles comparison. The direct 16-pair/three-definition proof-body crosswalk is already pinned; do not repeat it.
- S5: finish the named lower DR/relative-Picard/Čech/Igusa/Néron/Raynaud/component-group and supersingular-node/toric-rank support; preserve the explicit Ribet 5.3 contract mismatch.
- R2: write the self-contained classical reconstruction with every hypothesis and cited source page.
- R4: independently replay the pinned external Lean 4.33.1 project only as a separately provisioned verification task. Ordinary project CI does not perform this replay.


## S5 second-pass dependency audit

The detailed [S5 p-step dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) traces the characteristic-p path from conductor squarefreeness and genuine newform descent through the bad-prime coefficient identity, the finite-flat model of E[p], the J0(Np) Néron/toric/finite decomposition, and the lower-level Hecke-torsion output in J0(N).

The definitions of CuspForm.IsNewform and CuspForm.IsNewAt are recorded separately. The former is a global no-descent condition; the latter is the coefficient condition a_p(f)^2=1. The outer p-step first obtains a genuine newform and then uses NewformBadPrimeCoeff with squarefree conductor level to obtain the local coefficient condition.

The finite-flat input is built from the valuation predicate p|v_p(Delta), Tate uniformization, the p>=5 Kummer/Hopf-algebra construction, sign-twist transport and base change to ratLocalizedAt p. The geometric middle layer is traced through the Néron data, the finite component module, Raynaud's finite-part input, inertia/cyclotomic action and the two degeneracy pushforwards.

This is still a source-level dependency map, not a completed transitive audit. S5 remains PARTIALLY_SOURCE_AUDITED; the unclosed Néron, finite-flat and abq-fibre imports and the line-by-line Ribet comparison remain explicit acceptance obligations.


## S5 third-pass Néron/finite-part dependency audit

The [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md), Section 6, distinguishes the Neron base shRing A (the valuation ring of the inertia-fixed field) from A (the valuation ring above p). ExtN means extension of the generic point to an A-valued point over shPt A, not merely a section over shRing A. Inertia-invariant points first descend to the fixed field and are then extended by the Neron mapping property over shRing A before base change to A; points supplied by the finite-flat Hopf model use a finite morphism pulled back to A and the valuative criterion. The audit does not treat finite order by itself as enough for finite-part membership.

S5 remains PARTIALLY_SOURCE_AUDITED. The transitive idempotent, Hopf-character, relative-group-law, Néron-glue and generic/special-fibre comparison dependencies remain open, as do the abq-fibre/degeneracy and Chebotarev/Eisenstein branches.


## S5 fourth-pass Neron-glue and mapping-property audit

Section 7 of the S5 dependency map records the actual construction of the global Neron extension: finite component-group chart indexing, generic-fibre representatives, transition translations and cocycle, scheme gluing, separatedness across distinct charts, construction of the relative group law, recovery of the additive component map and the later Henselian Neron mapping-property criterion.

The audit distinguishes generic-fibre surjectivity supplied by exists_neronGlue from the full Neron mapping property supplied by the Henselian criterion. The latter uses generic-fibre injectivity, local smooth-neighbourhood extension, diagonal-difference correction and quasi-compact gluing. S5 remains PARTIALLY_SOURCE_AUDITED; the transitive imports beneath these named mechanisms remain explicit.


## S5 fifth-pass Henselian local-extension audit

Section 8 of the S5 dependency map traces the local extension argument through the DVR stalk at a unique closed-fibre specialization, an integral compact neighbourhood, density of Henselian sections, pointwise extension on a dense set and passage to an open neighbourhood. It then follows the local-to-open gluing, the regular-local/Cohen-Macaulay dimension argument for extending the diagonal difference, and fppf descent of the corrected morphism. The full transitive imports below these named algebraic-geometric lemmas remain open; S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 sixth-pass Henselian/Hartogs dependency audit

Section 9 of the [S5 dependency map](S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md) traces the algebraic foundations below the Henselian local-extension argument: closed-point density over an algebraically closed residue field; Henselian lifting through standard-etale presentations; factorization through a scheme-theoretic image; local graph-image extension from a generic-point stalk isomorphism to a DVR stalk; and affine Hartogs extension using normality and height-one primes. The rational-map obstruction is recorded as the contrapositive of this Hartogs extension mechanism. Deeper transitive imports remain open; S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 seventh-pass direct-import audit

Section 9.7 of the S5 dependency map closes three previously missing direct import edges: the generic-point-in-dense-range theorem used by the closure-to-range argument; the smooth-at Henselian algebra-lifting theorem used by the smooth section lift; and the associated-prime criterion that supplies the local DVR structure in the normal/Hartogs chain. Each edge is recorded as a theorem-wrapper/solution pair with exact blob pins. This does not close the underlying Mathlib standard-etale, Noetherian, normality or localization developments. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 eighth-pass proof-detail audit

Section 10 of the S5 dependency map now records the proof-level mechanisms behind the Henselian smooth-at lift and normal-domain height-one criterion: standard-etale localization and simple-root lifting; the radical-colon to exact-colon argument; the two-case local DVR proof, including the determinant trick; and the denominator-associated-prime contradiction establishing the fraction-field extension criterion. The source audit remains partial below the named standard-smooth, Henselian, associated-prime, determinant-trick and localization foundations.


## S5 ninth-pass component-group and Neron-glue import audit

Sections 7.8–7.10 of the S5 dependency map now trace the character-lattice quotient, positive weighted Gram-map injectivity, the finite quotient cardinality/determinant formula, the difference-basis marked Gram matrix, the diagonal-plus-constant determinant identity and the Kirchhoff count. It also pins the outer Neron-glue theorem wrapper, its directly imported structural definitions, the unique chart-index lifting theorem/proof pair and the shared Lean utility. Fifteen explicit Mathlib imports are pinned separately at the revision recorded by the upstream lake-manifest. These are direct-import closures; transitive Mathlib, overlap, Hopf, abq-fibre and literature-comparison obligations remain. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 tenth-pass Hopf-kernel and finite-part import audit

Section 6.6 of the S5 dependency map now follows the direct custom import graph for the relative n-torsion scheme, affine group-object/Hopf algebra identification, quotient-Hopf construction, Hopf-Galois criterion, Henselian finite disjoint-open decomposition, and characteristic-zero etale/base-change route. The proof bodies inspected include the pullback universal property for the kernel scheme, ideal-quotient lifts of comultiplication/counit/antipode, finite affine-cover gluing from Henselian idempotents, and algebraic-closure evaluation for etale-map compatibility. Eight definitions and 25 theorem/proof pairs are pinned. The full Hopf-order, character-uniqueness, Tate/Kummer and ExtN valuative graphs remain open; S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 eleventh-pass Hopf-order and prime-power uniqueness audit

Section 6.7 of the S5 dependency map now follows the integral Hopf-order construction over the fraction field, including finite spanning, counit, antipode and comultiplication closure; the transfer of convolution powers through base change; and the characteristic-zero etale/evaluation route for prime-power Hopf-character uniqueness. The Hopf-kernel bijectivity wrappers are also pinned. Their remaining FVect/faithfully-flat and finite-projective Hopf-kernel imports are explicitly open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twelfth-pass FVect and faithfully-flat devissage audit

Section 6.8 of the S5 dependency map now follows the FVectStructure/HasFVectDevissage predicates, the finite etale Galois p-extension and commutator condition, representation-theoretic one-dimensional quotients, point-character Hopf quotient, equivariant point-action FVect construction, faithfully-flat base change and bijectivity descent. The finite-projective Hopf-kernel theorem and the directly used adic/Henselian, integral-closure and valuation-subgroup wrappers are pinned. The deeper Hopf-order greatest/least and profile comparison, Tate/Kummer finite-flat prolongation and ExtN valuative bridge remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 thirteenth-pass Hopf-order comparison audit

Section 6.9 of the S5 dependency map traces the greatest integral Hopf order, Cartier-dual and predual construction of the least order, the dual-evaluation membership criterion, FVect generator/profile normal form, Raynaud valuation-profile vanishing, restriction of the FVect action, rank equality and map/comap comparison. The immediate theorem/proof import chain is pinned. Broad Mathlib algebra/Noetherian dependencies remain outside this direct custom-source closure. The remaining independent S5 gates are the Tate/Kummer finite-flat-to-ExtN bridge, abq-fibre/degeneracy, Chebotarev/Eisenstein and Ribet comparison.


## S5 fourteenth-pass Tate/Kummer finite-flat torsion audit

Section 6.10 of the S5 dependency map records the Kummer root-algebra carrier over Z_p, its finite-flat cocommutative Hopf structure and convolution-character classification; the Tate p-torsion finite-flat prolongation split into p≥5, p=2 and p=3; the additive/Galois Tate torsion parametrization; and the transfer to peu-ramifiée Weierstrass models through sign twist and rational localization. The direct theorem/proof imports inspected for this chain are pinned. Deeper analytic/Mathlib foundations are not claimed as recursively closed. The next open S5 gate is the NeronExtension ExtN finite-point/valuation/Galois closure.


## S5 fifteenth-pass NeronExtension ExtN audit

Section 6.11 of the S5 dependency map traces the ExtN factorization predicate, the finite ptsN Hopf quotient, the universally-closed valuation-ring section argument, inertia fixed-field descent, the generic-fibre isomorphism of the Neron open immersion, decomposition-group Galois stability, and finPts membership/assembly. Eleven previously absent direct theorem/proof pins are added. Broad Mathlib scheme-theoretic foundations and the subsequent abq-fibre/reduction-surjectivity/degeneracy, Chebotarev/Eisenstein and Ribet comparison branches remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 sixteenth-pass algebraic abq family audit

Section 6.12 of the S5 dependency map records the compatible abq homomorphisms from prime-to-p Neron finite points to the product of two JZero groups, the toric kernel criterion, the cardinality argument for the full torsion range, and decomposition-group and Hecke-generator equivariance. Sixteen source pins were added: four supporting definitions and six theorem/proof pairs. The proof modules' reduction, torsion-lifting, Henselian, cardinality/genus, Hecke/Frobenius and degeneracy helper imports remain a distinct open support tree; the geometric torus/abq special-fibre and flat-surjective degeneracy construction is also still open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 seventeenth-pass abq support dependency audit

Section 6.13 of the S5 dependency map records the direct support layer for the algebraic abq family: finPts membership, geometric-point extensionality, reduction surjectivity/injectivity, toric inclusions, Henselian/residue conditions, exact finPts/toricPts/torsion cardinalities, period-lattice/genus comparison, decomposition action, Hecke degeneracy and Frobenius finite-fixed-point arguments. Eighty-two source pins were added: 30 supporting definitions and 26 theorem/proof pairs. The theorem imports inside those solutions remain a separate recursive layer, as does the geometric abqFibre/torus special-fibre degeneracy construction. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 eighteenth-pass geometric abq fibre audit

Section 6.14 of the S5 dependency map traces the relative Picard representation of the glued special fibre, the torus as the restriction-pair kernel, the abq fibre and its flat-surjective degeneracy morphism, pullback compatibility, and scheme-kernel/kernel-pair identifications for both JZero and JHNeron. Forty-three source pins were added: 27 supporting definitions and eight theorem/proof pairs. Picard restriction/closed-immersion/flat-surjectivity, supersingular-place, Igusa, reducedness, finite-flat norm-module and Frobenius-pushforward helper imports remain a separate recursive layer. S5 remains PARTIALLY_SOURCE_AUDITED.

## S5 sixteenth-pass geometric abq helper audit

Section 6.15 pins the direct theorem/proof interfaces beneath the geometric abq-fibre construction: reduced pullback kernels, Igusa smoothness/geometric integrality, supersingular-place finiteness, Picard base-change composition, finite-flat norm-module classification, Frobenius norm-module comparison and degeneracy decomposition. Sixteen wrapper/proof pairs and the modular-unit definition were added. Deeper Picard transform, norm-module, Igusa chart, supersingular divisor, finite-flat rank/DVR, dual-number/Ribet-matrix and Frobenius/decomposition imports remain open. S5 remains PARTIALLY_SOURCE_AUDITED.

## S5 eighteenth-pass sheaf/module frame-kit and Cech source audit

Section 6.17 pins fifty direct theorem/proof pairs and nineteen supporting definitions beneath the norm-module frame-kit layer. The interfaces cover invertible-module tensor/dual/determinant rules, frame existence and evaluation, locally-free rank and basis, finite/projective sections, basic-open localisation, tilde-Gamma/base-change comparisons, Mumford two-chart Cech projectivity, and presheaf monoidal/sheaf properties. The recursive frame/sheafification, affine-cover base-change and Mumford finite/flat K0 imports remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 nineteenth-pass recursive Picard/norm-module audit

Section 6.16 of the S5 dependency map now follows the proof bodies beneath the Picard-transform and norm-module interfaces: representability and multiplicativity of transform maps; finite-flat pushforward, determinant and invertible norm modules; pullback, unit and tensor identities; curve-change and relative Picard group-law base change; and the norm-homomorphism bridge to restriction/Frobenius/restriction. Thirty-seven new source pins were added: three supporting definitions and 17 theorem-wrapper/solution pairs. The audit distinguishes these direct closures from the still-open sheafification/frame/norm-product, affine-cover H0/base-change, Mumford K0, Igusa chart, supersingular-divisor, finite-flat rank/DVR, dual-number/Ribet-matrix and deeper Frobenius dependencies. The both-pushforwards-zero abq-fibre case and Chebotarev/Eisenstein/Ribet comparison remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twentieth-pass Igusa chart properness and smoothness audit

Section 6.18 of the S5 dependency map records inspected proof bodies for the two-chart valuative criterion for `isProper_igusaTo`, finite type of both chart algebras, regularity of localizations on both chart tensor products over algebraically closed residue fields, the combined relative-smoothness theorem, and the characteristic-specific integrality/connectedness entry points. Forty-six file pins were added (23 theorem-wrapper/solution pairs), including the valuation/residue-field and chart-dimension support. The audit keeps the transitive chart integral-closedness, Subalgebra dimension, valuation root-lifting, smooth-stalk, connected Cech, chart-ring equivalence and characteristic-specific integrality imports open. Supersingular divisors, finite-flat norm rank/DVR, dual-number/Ribet-matrix and deeper Frobenius dependencies also remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twenty-first-pass Igusa chart normality and dimension audit

Section 6.19 of the S5 dependency map follows the chart normality proof bodies through integrality over the polynomial subalgebra and faithful fraction-field extension, then traces the dimension-one fibre argument through quotient/base change, finite flatness over k[X], normal-domain torsion-freeness, associated-prime height preservation and the one-dimensional PID localization criterion. Twenty-two file pins were added (eleven theorem-wrapper/solution pairs); previously pinned associated-prime/DVR-localization pairs are reused. This closes the direct custom theorem import layer for chart normality and Krull dimension; general Mathlib foundations remain outside the local pin graph. Connected Cech/chart equivalence, characteristic-specific integrality, supersingular places, finite-flat norm rank, dual-number/Ribet-matrix and deeper Frobenius dependencies remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twenty-second-pass connected-Cech and residue-chart equivalence audit

Section 6.20 of the S5 dependency map records the connectedness route through two-chart Cech idempotent lifting and H1 torsion stability, the finite-generation proof for the middle-chart quotient, the common-chart algebraMap identity via valuation-ring intersection and the Laurent-series algebraic-constant lemma, and the two residue-field chart-ring equivalences assembled from the cusp fibre-model chart and coefficient-span comparison. Twenty-two source pins were added (eleven theorem-wrapper/solution pairs). The transitive tensor-field/valuation-comap/characteristic-normality, cusp-chart/modular-polynomial, coefficient-reduction and Cech torsion-stability imports remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twenty-third-pass special-fibre separability and chart reducedness audit

Section 6.21 of the S5 dependency map records the direct proof chain for the finite and inverse Igusa chart tensor products: modular-polynomial separability under the non-divisibility condition, polynomial relation/root identification via primitive cosets and Dedekind-ψ cardinality, q-expansion/E4-discriminant root input, squarefree minimal-polynomial descent, DVR adjoin-root reducedness, injective quotient comparison, and reduced-special-fibre transfer to integral closedness of the generic tensor. Sixty-four candidate source paths (31 theorem/solution pairs plus two definitions) were checked against the pinned upstream tree; only paths absent from the prior registry were newly added. The internal q-expansion/Hecke, PhiGen and long function-field-generation imports remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twenty-fourth-pass q-expansion, Hecke and PhiGen field-generation audit

Section 6.22 of the S5 dependency map follows the proof bodies from the discriminant/Eisenstein q-expansions through `HasSum` multiplication and Hecke transforms, slash-invariant coefficient vanishing, descent of the cyclotomic Hecke-coset polynomial, integer-coefficient construction, prime-level splitting, q-twist transitivity/irreducibility, minimal-polynomial and relative-rank formulas, and squarefree function-field generation. The pass adds 128 source pins: 63 theorem-wrapper/solution pairs and the PhiGen/Hecke definitions. Two previously pinned theorem/proof pairs are reused. The selected custom import layer is now directly represented in the registry; transitive standard-library/Mathlib dependencies are not claimed locally replayed. Sheaf/frame/K0, supersingular-place, finite-flat norm-rank/DVR, dual-number/Ribet-matrix, Frobenius, both-pushforwards-zero abq-fibre, and Chebotarev/Eisenstein/Ribet comparison remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twenty-sixth-pass sheafification, norm-module and Mumford Cech/K0 audit

Section 6.23 of the S5 dependency map follows the proof bodies for sheafification/determinant frames, dual-frame evaluation, pullback-local-section compatibility, generic-point construction and multiplicativity of finite norm sections, norm-module frame identities, two-affine-cover H0/H1 base change, and the Mumford finite/flat/projective K0 and flat-complex truncation chain. This pass adds 33 theorem-wrapper/solution pairs (66 exact upstream file pins). The selected direct custom theorem import layer for this slice is represented in the registry and S5 source paths; previously pinned presheaf-monoidal and localization/frame-cover helpers are reused. It remains a source audit, not an upstream Lean replay. Supersingular-place, finite-flat norm-rank/DVR, dual-number/Ribet-matrix, Frobenius/decomposition, abq-fibre/degeneracy and Chebotarev/Eisenstein/Ribet comparisons remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twenty-seventh-pass supersingular divisors, genus/count and finite-flat norm-rank audit

Section 6.24 of the S5 dependency map records the proof bodies for the Frobenius polynomial bound on supersingular j-values, the perfect-field principal-divisor/separability route, finite and nonempty supersingular-place fibres through rational line places and ramification/inertia degree, the corrected supersingular count and genus identity, finite-flat norm-map rank from complementary chart restrictions and finite crossings, and the local DVR criterion from smooth one-dimensional stalks. This pass adds 63 theorem-wrapper/solution pairs (126 exact upstream pins), reusing one previously pinned pair with unchanged blob SHAs. It is direct source-level theorem coverage; the deeper Riemann–Roch/adelic, rational-function-field Place, principal-divisor and Mathlib smooth/DVR foundations remain open. Dual-number/Ribet-matrix, deeper Frobenius/decomposition, the both-pushforwards-zero abq-fibre/degeneracy case, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twenty-eighth-pass dual-number/Ribet-matrix reduced-pullback audit

Section 6.25 of the S5 dependency map follows the dual-number tangent criterion for the relative-group-law kernel of the Ribet-matrix map, the split-torus criterion proving reducedness of the paired pullback kernel, and the Picard support that trivializes the Poincare pullback and supplies the rigidification isomorphism. This pass adds four theorem-wrapper/solution pairs (eight exact upstream pins). The proof bodies and their immediate custom imports were inspected; the directly used definition imports were already pinned. The larger Frobenius/decomposition graph, the Picard norm/trace support for the dual-number Frobenius equality, the both-pushforwards-zero abq-fibre case, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 twenty-ninth-pass Frobenius norm-pushforward dependency audit

Section 6.26 of the S5 dependency map follows the symmetric Neron-fibre norm map to Frobenius pushforward. This pass adds 20 theorem-wrapper/solution pairs (40 exact upstream pins) and four supporting definitions (44 pins total). It covers the nine direct previously unpinned theorem imports of the target proof and the eleven unique immediate theorem imports used by those nine proof modules. The proof bodies were inspected, and the selected two-hop custom-import layer was reconciled against the upstream tree at the pinned commit. Recursive helper imports beneath the Picard ideal-sheaf, Igusa geometry, JZero divisibility, function-field curve, transcendental generator and Frobenius-input modules remain open, as do the both-pushforwards-zero abq-fibre/degeneracy case, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay. This remains source audit only; S5 stays PARTIALLY_SOURCE_AUDITED.


## S5 thirtieth-pass Poincare ideal-sheaf pullback audit

Section 6.27 of the S5 dependency map closes the nested custom theorem-import subtree beneath the Poincare pullback inverse-module argument. Nine theorem-wrapper/solution pairs (18 exact source pins) were added: ideal-sheaf comap multiplication, invertible powers, inverse-module pullback, pullback-module comparison and local surjectivity, invertible-module criteria, tensor-unit cancellation, and the ideal-module range/injectivity helper. Their proof bodies were inspected. The remaining imported duality/PresheafOfModules support pairs were already pinned and their direct theorem imports were checked. No new supporting definitions were needed. This closes only the Poincare ideal-sheaf custom theorem subtree; the Igusa geometry, JZero Hecke/period-lattice, function-field and Frobenius-separability branches, both-pushforwards-zero abq-fibre/degeneracy case, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay remain open. S5 stays PARTIALLY_SOURCE_AUDITED.


## S5 thirty-first-pass Igusa local-geometry audit

Section 6.28 of the S5 dependency map adds four theorem-wrapper/solution pairs (eight exact upstream pins): the relative-dimension criterion for a smooth morphism over an irreducible base; relative-dimension-one smoothness of the Igusa morphism from its smooth fibres; flatness of the Igusa morphism; and integrality of the Igusa scheme from its two-chart irreducibility and reducedness argument. The aggregate proof body uses flatness and integrality directly in the model construction and applies the smooth-fibre relative-dimension result at the final smoothness step. Their direct custom theorem imports resolve to this pass or already pinned support. A generic `Smooth.descendsAlong...` import is present in the aggregate module but had no use-site in the inspected solution body and is not classified as an active edge. The separate generic-fibre curve-model/Galois compatibility call remains open with its coefficient-embedding, essential-finite-type, transcendental finite-dimensionality and chart-algebra dependencies. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 thirty-second-pass Igusa generic-fibre chart-isomorphism audit

Section 6.29 pins two theorem-wrapper/solution pairs (four exact upstream files): the finite/infinite Igusa chart-algebra equivalences over the algebraic closure, including coefficient-embedding compatibility, and the generic-fibre curve-model isomorphism with arithmetic Galois compatibility. The first solution's only custom theorem import is the already pinned `chartRing_le_span_coeffEmb_chartAlg` criterion; the second solution has no custom theorem imports. All direct definition imports were already pinned. This closes the direct chart-algebra/Galois bridge used by the generator-based generic-fibre theorem, not the parent theorem's other essential-finite-type, coefficient-embedding, curve-over/transcendental finite-dimensionality or jBar/jNBar recursive inputs. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 thirty-third-pass Igusa coefficient and transcendence audit

Section 6.30 adds three theorem-wrapper/solution pairs (six exact upstream pins): the coefficient identity `coeffEmb_jq`; the finite-dimensionality transfer from one simple adjunction to any transcendental generator; and existence of a separating transcendental element for an essentially finite-type curve-over extension. Their proof bodies have no custom theorem imports. The coefficient and curve-over solutions use definitions already pinned; the finite-dimensionality transfer has no project definition imports. These are selected inputs to the generic-fibre construction, not closure of the whole curve-over criterion or the parent generic-fibre proof. The latter still needs the essential-finite-type/jBar-jNBar route and the curve-over transcendental/finite-residue/Kähler support. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 thirty-fourth-pass curve-over and rational-function-field Place audit

Section 6.31 adds 31 theorem-wrapper/solution pairs (62 exact upstream pins) and two supporting definitions (64 pins total). The slice covers the curve-over/transcendental finite-dimensionality criterion, its construction from a separating transcendental element, finite residue-field and Kähler-rank inputs, the curve-over structure of a rational-function field, finite/infinite place classification, principal-divisor degree, and the supporting adic-valuation/order/logarithm lemmas. The two new definitions provide the place at infinity and the finite/infinite place classification; the other direct definition imports were already pinned. The direct custom theorem imports of the selected solution bodies close within this slice or resolve to the already pinned §6.30 inputs. The parent generic-fibre theorem still has open essential-finite-type and jBar/jNBar/Laurent/Puiseux dependencies, along with JZero/Hecke, Frobenius, abq-fibre/degeneracy, Chebotarev/Eisenstein/Ribet and full upstream replay obligations. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 thirty-sixth-pass jBar/jNBar essential-finite-type audit

Section 6.32 adds 12 theorem-wrapper/solution pairs (24 exact source pins) and two supporting definitions (26 pins total). It pins `essFiniteType_modularFunctionFieldBar` through the jBar/jNBar adjunction `adjoin_jBar_jNBar_eq_top`, including its modular-function-field/full q-expansion identity, Laurent-base-change, Puiseux ramification membership, Hahn-series algebraic closure, place-extension and order-at-infinity dependencies. The single unpinned helper below `modularFunctionField_eq_full`, `exists_phiIrreducible_of_finrank_eq`, is included; its two theorem inputs were already pinned. The direct custom theorem imports of the adjunction proof are therefore covered by this pass or §6.31, while the other full-field proof inputs were already present in the earlier q-expansion/Hecke/PhiGen audit. The separate `isCurveOver_modularFunctionFieldBar` branch and its Laurent-base-change principal-divisor/Kähler dependencies remain open, so the parent generic-fibre proof is not complete. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 thirty-seventh-pass curve-over Laurent/Kähler dependency audit

Section 6.33 adds 12 theorem-wrapper/solution pairs (24 exact upstream pins) and one supporting definition (25 pins total). The slice closes `isCurveOver_modularFunctionFieldBar` through its unconditional Laurent-base-change principal-divisor input, the paired Laurent-base-change/adjoin proof, the Kähler differential nonzero/span results, and their recursive supports: finite integral adjunction of principal divisors; Laurent-base-change of the modular and full modular function fields; jqN coefficient embedding; modular-polynomial evaluation and integrality; and monotonicity. All seven custom theorem imports of the 572-line adjoin-pair solution were matched to actual use-sites. The Hecke `DegeneracyTower` definition, whose HeckeOperator dependency was already pinned, was also added. The two Kähler proof modules have no custom project theorem/definition imports. Together with §6.32, this closes the parent generic-fibre theorem's selected direct custom theorem graph through both curve-over and essential-finite-type branches. This remains source audit only; S5 stays PARTIALLY_SOURCE_AUDITED.


## S5 thirty-eighth-pass JZero period-map foundation audit

Section 6.34 adds nine theorem-wrapper/solution pairs (18 exact upstream pins) and two supporting definitions (20 pins total). The slice covers equivariant primitives of weight-two cusp forms, fullness of the additive period-map range, Hecke stability of the period lattice, finite-dimensionality of Gamma0 cusp forms and arithmetic modular forms, strict-period existence, the q-expansion order-vanishing criterion, the q-expansion product and level-one vanishing. The finite-dimensionality chain is closed through the two q-expansion helpers. The period-map definitions were added as a dependency pair: the bundled definition imports the underlying period-map homomorphism; PeriodLattice and HeckeOperator definitions were already pinned. This does not close the parent Hecke-equivariant Pic0/period-lattice theorem complex-place dictionary, Abel–Jacobi/principal-divisor or Hecke divisor-action inputs, nor heckeInputsAlong_of_prime or the constant-field genus/valuation branch. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 thirty-ninth-pass complex-place dictionary construction audit

Section 6.35 adds eight theorem-wrapper/solution pairs (16 exact upstream pins) and the ComplexPlaceDictionary definition (17 pins total). The construction assigns an upper-half-plane point a place on the Laurent-base-changed modular function field, with its positive ramification index, Gamma0 invariance, valuation-subring boundedness criterion and meromorphic-order formula. The direct inputs are the Laurent-base-change modular-form quotient representation, realization-equals-quotient, and place-from-order-map. The quotient theorem reduces to the coefficient-embedded j q-expansion, Gamma0 degeneracy and q-parameter uniqueness; the Laurent q-parameter uniqueness pair was already pinned, so it is reused without duplication. The new ComplexPlaceDictionary definition imports only X0, LaurentCoeff and DivisorClassGroup, all previously pinned. The selected direct custom theorem graph is closed. The separate point-place identification theorem and Abel–Jacobi/Hecke divisor-map branches remain open. S5 remains PARTIALLY_SOURCE_AUDITED.

## S5 fortieth-pass complex-place point-identification audit

Section 6.36 adds nine theorem-wrapper/solution pairs (18 exact upstream pins) and two supporting definitions (20 pins total). The target is `ModularCurve.ComplexPlaceDictionary.exists_pt_eq_of_mem`: if the coefficient-embedded q-expansion parameter `jX` belongs to the valuation subring of a place `P`, then `P` is represented by the dictionary point associated with some `τ : ℍ`.

The target solution has six direct theorem imports. Four previously unpinned pairs are added here: `transcendental_coeffEmb_jq`, `finiteDimensional_adjoin_coeffEmb_jq_full`, `isIntegral_adjoin_intermediateField_mk`, and `isIntegral_adjoin_coeffEmb_jq_of_forall_isBoundedUnder_realize`. The two other direct inputs, `jqModC_eq_qExpansion_E4_cube_div_discriminant` and `realize_eq_div`, were already pinned in Sections 6.22 and 6.35 respectively.

The recursive proof slice adds four further theorem-wrapper/solution pairs:
- `relfinrank_laurentBaseChange_modularFunctionFieldFull` and `relfinrank_full_eq_dedekindPsi`, used by the finite-dimensionality proof; `dedekindPsi_pos` and its supporting q-expansion/Hecke/PhiGen identities were already pinned.
- `ModularForm.isIntegral_adjoin_qExpansion_div_discriminant_pow_of_isArithmetic`, used by the bounded-realization integrality criterion.
- `ModularForm.exists_qExpansion_eq_aeval_mul_pow_levelOne`, used by that integrality theorem to express a level-one modular-form q-expansion as a polynomial in the `E4^3 / Delta` generator times a power of the discriminant.

The relative-rank transport adds two definitions: `GeometricBaseChange`, which realizes Laurent coefficient base change through the tensor product, and `RatAlgClosureGalois`, the algebraic-closure Galois instance required by that construction. The remaining direct custom theorem inputs of these selected proof bodies were already pinned in earlier slices.

The transcendence solution delegates to `BridgeSol.transcendental_coeffEmb_jq`, whose proof uses the previously pinned `transcendental_jqModC` and `coeffEmb_jq`. The same source module also contains separate `DivUSol` auxiliary declarations; the exported `solution` proof does not call that branch, so those sibling declarations are not counted as dependencies of this theorem-specific proof slice. This is not an audit or replay of every declaration in that module.

At the target level, the argument assumes no `τ : ℍ` represents `P`, uses the valuation condition and the complex-place dictionary's bounded-realization criterion, and obtains integrality of the separating element over the j-adjunction. Transporting integrality into the intermediate field forces that element into the integral-closure algebra, contradicting the fractional-ideal choice. Thus the selected direct custom theorem graph for point-place identification is now source-pinned. Abel–Jacobi/principal-divisor equivalence, the Hecke divisor-action relation, prime-level Hecke norm/finiteness, and the constant-field, Frobenius, abq-fibre and Chebotarev branches remain open. This is static source audit only; S5 remains **PARTIALLY_SOURCE_AUDITED**, and full upstream Lean replay remains **NOT_RUN**.

## S5 forty-first-pass Abel–Jacobi necessity audit

Section 6.37 adds 13 theorem-wrapper/solution pairs (26 exact upstream file pins) and the supporting `AbelFibreSum` definition (27 pins total). The principal-divisor-to-period-lattice theorem is followed through its two immediate proof helpers: the meromorphic-order criterion and the nonzero-cusp-limit theorem. The former reduces the divisor-order identity to orbit-stabilizer multiplicity using the twice-ramification identity and the point-place orbit criterion.

The selected supporting pairs also pin the helper inputs used inside those proof bodies: the Abel-fibre local period-lattice theorem, period-integral transformation, diagonal-Hecke q-expansion identity, stabilizer-divisibility bound, local (E_4^3/\Delta) j-multiplicity formula, q-expansion quotient membership and modular-form orbit separation. The directly imported earlier quotient, realization, period-map, primitive and q-expansion theorem pairs are reused.

The next recursive layer is intentionally not reported as closed. It includes the Abel-fibre local-constancy residue/circle-integral estimates, the primitive period-difference identity, the modular transformation identity for (E_4^3/\Delta), arithmetic polynomial/Gamma0-index/q-expansion quotient support, and the period-pair uniformization/lattice-equivalence input. The reverse implication from period-lattice membership to a principal divisor is also outside this slice. This remains a source-level pin audit, not an external Lean replay; S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 forty-second-pass Abel–Jacobi recursive support audit

Section 6.38 adds 14 theorem-wrapper/solution pairs (28 exact upstream file pins) and two supporting definitions (30 pins total). This pass closes the direct custom theorem imports of the selected helper proofs recorded in Section 6.37.

The Abel-fibre local-constancy branch is now pinned through the finite orbit-image result, simple-pole circle-integral residue formula, differentiation under the contour integral, nearby-fibre compactness/stability theorem and the residue expansion for a cusp form divided by a meromorphic function difference. The latter is slash-invariant and reduces its weighted residue sum to the Gamma0 orbit-residue theorem. That orbit-residue theorem in turn reduces to the full-level result for SL(2,Z).

The level-one residue proof is a global dbar-integral argument. It uses three further custom theorem inputs which are not pinned in this section: Complex.integral_mul_dbar_eq_neg_pi_mul_finsum_residue, Complex.locallyIntegrableOn_of_simplePoles, and UpperHalfPlane.integral_mul_eq_zero_of_periodic_of_tendsto_atImInfty. These are the next explicit lower-level dependencies.

The period branch adds the primitive endpoint-difference formula. The local j branch adds the SL2Z orbit-separation theorem and the PeriodPair lattice uniqueness theorem/definition. The q-expansion branch adds the arithmetic polynomial relation, Gamma0 index computation, projective-line cardinality over ZMod N, and the modular-form quotient realizing E4 cubed over the discriminant at Gamma0 level. The cardinality proof's Dedekind-psi prime-power and coprime-multiplicativity theorem pairs were already pinned in prior sections and are reused rather than duplicated.

The new layer therefore contains 14 theorem/proof pairs and two definitions: PeriodPair.Uniformization and ModularCurve.ProjectiveLine. All other direct custom theorem imports of the selected proof bodies resolve to the 30 new pins or previously pinned inputs. The remaining three analytic theorem imports below the level-one residue theorem are recorded as open, not silently treated as Mathlib or completed dependencies.

This section does not close the converse Abel–Jacobi implication from period-lattice membership to a principal divisor, nor the Hecke map-domain divisor relation, prime-level Hecke norm/finiteness, constant-field, Frobenius, abq-fibre/degeneracy, Chebotarev/Eisenstein/Ribet comparison or full upstream Lean replay. The audit remains source-level; S5 is **PARTIALLY_SOURCE_AUDITED**.

## S5 forty-third-pass analytic closure of the Abel–Jacobi necessity graph

Section 6.39 adds three theorem-wrapper/solution pairs (six exact upstream file pins). These close the three direct custom theorem imports remaining beneath the level-one residue theorem.

The Cauchy–Pompeiu dbar formula is reduced to the two pinned identities: the dbar integral vanishes for a holomorphic function against a compactly supported test function, and the dbar integral of a simple pole evaluates to minus pi times the test-function value. The second proof itself imports the first identity, so both theorem/proof pairs are included. The periodic upper-half-plane integral is reduced to the interval-integral vanishing theorem; its proof uses holomorphic rectangle deformation and the cusp-decay limit and has no further custom theorem imports.

The locally-integrable simple-pole criterion used by the dbar proof is a direct local argument: near each point the function is a simple-pole model plus an analytic remainder; the model is integrable on a disk in complex dimension one. Its theorem and solution were already pinned in Section 6.38 and introduce no further custom imports.

Thus the selected source graph from the Abel–Jacobi principal-divisor theorem through the Abel-fibre residue sum, level-one global dbar integral, simple-pole Cauchy formula and period-one interval integral has no remaining direct custom theorem import. This is a source-level closure of the selected necessity subtree only; it is not a Lean replay of the complete external project. The converse Abel–Jacobi direction and the remaining S5 gates remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## S5 forty-fourth-pass Abel–Jacobi converse audit

Section 6.40 adds ten theorem-wrapper/solution pairs (20 exact upstream source pins) for the converse Abel–Jacobi implication. The target theorem is `ComplexPlaceDictionary.isPrincipal_of_abelJacobi_mem_periodLattice`: under the degree-zero condition and the period-lattice condition, the pushforward divisor on the modular-function curve is principal.

The target proof first obtains a meromorphic function `F) with the specified ramification-weighted orders. Its construction has three major inputs: a weight-two slash-invariant residue system with the prescribed local residues; a meromorphic function whose Gamma0 transformation law has a multiplier character and whose local orders match those residues; and a cusp form whose exponential period correction kills that character under the Abel–Jacobi lattice condition. An equivariant primitive then converts the corrected function into a Gamma0-invariant meromorphic function.

The target solution next represents that function by a quotient of modular forms and embeds the quotient into the Laurent-base-change modular-function field. The realization identity transfers its meromorphic orders to the algebraic function-field element. At places in the complex-place dictionary, the ramification/order formula gives the prescribed divisor coefficient. At places outside the dictionary image, the q-parameter condition would force the place into the dictionary by the already pinned Section 6.36 point-identification theorem; the separate off-dictionary order theorem then gives order zero. The divisor criterion therefore proves principality.

The ten added pairs are:
- the target principality theorem;
- the meromorphic-function/order reconstruction theorem;
- meromorphic-to-Laurent realization and off-dictionary order vanishing;
- the slash-invariant residue system for a degree-zero divisor;
- construction of a meromorphic function with multiplier character;
- cusp-form exponential period correction;
- meromorphic function as a quotient of modular forms;
- quotient-to-Laurent realization;
- cusp-slot decomposition used in the off-dictionary order proof.

The next direct custom theorem imports below these solution bodies are recorded in `data/audit-status.json` and `docs/NEXT_SESSION.md`: Laurent-base-change curve-over; nonzero and zero residue-sum construction; logarithmic-derivative integration; parabolic-period existence and real-period rigidity; parabolic-hom finite-dimensionality; multiplier norm/Petersson correction; place ramification/inertia bounds; cusp-order characterization; and q-expansion order. The finite-dimensionality and multiplier children have further custom dependencies and must be traversed separately. Existing Section 6.36–6.39 pins are reused.

This pass closes neither the entire custom dependency graph of the converse direction nor the parent S5 theorem. It records the immediate proof layer only. The remaining S5 Hecke, prime-level norm, constant-field, Frobenius, abq-fibre/degeneracy, Chebotarev/Eisenstein/Ribet and full upstream Lean replay obligations remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## S5 forty-fifth-pass Abel–Jacobi converse direct-dependency audit

Section 6.41 adds 12 theorem-wrapper/solution pairs (24 exact upstream source pins). These are the 12 direct unpinned theorem imports found in the ten solution bodies indexed in Section 42: Laurent-base-change curve-over; nonzero and zero slash-invariant residue constructions; meromorphic logarithmic-derivative integration; parabolic-period existence; real-period rigidity; the parabolic-hom/cusp-form dimension comparison; multiplier triviality under the Abel–Jacobi/Petersson norm condition; place ramification/inertia bounds; cusp characterization; and q-expansion order.

The selected proof bodies were read individually. The next custom imports are exactly 13 theorem modules and two definitions, listed in the machine-readable next_action field of data/audit-status.json: canonical-divisor existence and differential generation; essential finite type and function-field Riemann–Roch; a distinguished order differential and Kähler generator; realization derivative/growth identities; parabolic-hom genus and cusp-form dimension bounds; multiplier constant/norm correction and Petersson real-period criterion; plus the canonical-divisor uniformizer and Gamma0 fundamental-set definitions. These are the next open source dependencies; their theorem/proof bodies have not yet been pinned in this section.

Section 6.41 closes only the immediate custom import layer below Section 6.40. Recursive descendants, the remaining S5 branches and full upstream Lean replay remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 forty-sixth-pass Abel–Jacobi converse recursive-support audit

Section 6.42 adds 13 theorem-wrapper/solution pairs (26 pins) and two supporting definitions (28 exact source pins). The new theorem pairs cover canonical-divisor existence, differential generation, essential finite type, function-field Riemann–Roch, prescribed differential orders, Kähler generator uniqueness, realization derivative/growth bounds, parabolic-hom genus and cusp-form dimension comparisons, multiplier constancy and norm/Petersson-period correction. The definitions provide a place uniformizer and the Gamma0 fundamental set used in the analytic period argument.

The 13 solution bodies were read and their direct custom imports were intersected with the current registry. This exposes 17 additional theorem modules and four definitions, listed in data/audit-status.json and docs/NEXT_SESSION.md: the separating-transcendence and rational-function-field curve-over steps; Riemann–Roch specialization; period and elliptic fixed-point counts; cusp-space cardinality and differential/q-expansion comparison; the Petersson correction and edge-integral identities; and the canonical-divisor, Riemann–Roch rows, cusp-space and Hecke-differential definitions. These are the next open nodes. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## Source-pin integrity repair following Section 6.42

Actions run 52120198096 on commit 62011a362ccf176c1ddccbad6351f1359cd685c5 passed the Lean target/statement bridge but failed both registry-validation jobs on an invalid upstream blob SHA. A full comparison of the 1,898 source registry entries under Theorems, P2M and Definitions against the pinned upstream tree identified three registry SHA mismatches: the modular-curve canonical-divisor definition, the prescribed-order differential theorem, and the PhiGen splitting theorem. The historical pinned-source index also contained one truncated 39-character SHA for the Weierstrass auxiliary-curve theorem. This maintenance pass corrects all four identifiers against upstream commit 6e837e75355538c7f80bab5b956861e86c4eacc2. No Lean theorem or proof source was changed. The corrected exact HEAD must pass its own Actions run before the next proof slice is published.

## S5 forty-ninth-pass Abel–Jacobi converse Riemann–Roch and Petersson support

Section 6.43 adds 17 theorem-wrapper/solution pairs (34 source pins) and six supporting definitions (40 pins total). The wrappers were read to verify their solution imports; their other direct imports are previously pinned support definitions. The solution bodies and supporting definitions were inspected for their direct custom theorem/definition dependencies.

The theorem pairs cover separating transcendence, rational-function curve-over and Riemann–Roch specialization; Gamma0 elliptic fixed-point and cusp-space counts; regular-differential q-expansion realization and injectivity; genus and strict-period identities; the Petersson cusp-form representative, multiplier exponential identity and edge-integral/parabolic-hom period formulas. The six definitions supply the canonical divisor, Riemann–Roch rows, cusp space, Hecke differential, Gamma0 fundamental-domain volume and Siegel-set cover.

The next recursive boundary is 14 theorem modules and seven definitions. It consists of the Frobenius-subfield/separability criteria; constants and finite-dimensional L-space foundations; the remaining function-field Riemann–Roch specialization; cusp-space classification and q-expansion integrality/realization; the Petersson multiplier identity; modular fundamental-domain boundary integration/side pairing and the Hecke coefficient-cocycle relation; plus canonical local residues, q-expansion differentials, regular differentials, exact Gamma0 volume, coefficient cohomology, differential push/pull and hyperbolic measure. HyperbolicMeasure is imported by the newly pinned FundamentalDomainVolume definition. These are left open for the next pass; the Abel–Jacobi converse and broader S5 remain partially source-audited.

## S5 fifty-first-pass Abel–Jacobi converse residue and q-expansion dependency audit

Section 6.44 adds 26 theorem-wrapper/solution pairs (52 file pins) and nine supporting definitions (61 pins total). All wrapper paths have one matching solution file, and all 61 blob SHAs were checked against the fixed upstream tree. The new theorem pairs cover the residue theorem/Riemann–Roch bridge, cusp-space normal forms, j-bar local orders, differential valuation/integrality, Dedekind-psi valuation sums, regular-differential membership, q-expansion analytic-order bounds, Gamma0 q-expansion realization, rational-place descent and Petersson multiplier correction. The supporting definitions provide local residues, algebraic differentials, q-expansion differential, place completion, a second local-residue instance, Weil/Kähler structure, exact fundamental-domain volume, Gamma0 Hecke coefficient homomorphism and algebraic-curve correspondences.

The import union across these 26 solution bodies and nine definitions exposes the next recursive layer: 26 theorem modules and nine definitions. Their exact names are in the machine-readable next_action field of data/audit-status.json. This is the next open source-audit boundary, not a claim that the converse subtree has been closed. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 fifty-second-pass Abel–Jacobi converse valuation and Petersson descendants

Section 6.45 adds 39 theorem-wrapper/solution pairs (78 pins) and ten supporting definitions (88 pins total). The theorem layer follows the residue-trace completion and rational-function residue theorem, elliptic orbit/cyclic-subgroup criteria, Weierstrass discriminant and c4/c6 ramification bounds, place valuation and differential-coefficient identities, j-bar local-order and Dedekind-psi sums, regular-differential predicates, coefficient-adjunction analytic bounds, Gamma0 q-expansion realization, Hecke T2/Rankin–Cohen identities, rational-place descent and Petersson period/multiplier correction.

The ten definitions provide the inline Dedekind adic valuation, Tate residue currency, canonical local-residue instance, EMD and j-line place structures, regular differentials, omega basis, eigenform ideal, integral cusp-form structure and Eisenstein scattering. All source paths and blob SHAs were resolved against the fixed upstream tree; all 39 theorem wrappers have unique matching solution files. The newly pinned proof bodies and definitions remain subject to recursive import traversal. This does not close the full Abel–Jacobi converse graph or S5. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 fifty-third-pass place-transcendence and separability dependencies (§6.46)

Section 6.46 adds three theorem-wrapper/solution pairs (six exact source pins) beneath the §6.45 place/differential imports. All six wrapper and solution blobs were fetched from the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`; each SHA matches the registry entry, and each wrapper imports its corresponding unique solution module.

1. **Algebraicity transfer to a transcendental generator.** Given fields (K \subseteq F), an element (x\in F) for which (F/K(x)) is algebraic, and a transcendental element (t\in F), the theorem proves that (F/K(t)) is algebraic. The solution uses a singleton transcendence basis and equality of transcendence degrees to transfer algebraicity.
2. **Nonzero place order implies transcendence.** For a place (v) on (F/K), if (v.ord(t)\ne0), then (t) is transcendental over (K). The proof shows an algebraic element belongs to the valuation subring together with its inverse, so every nonzero algebraic element is a unit and has order zero.
3. **Order-one place gives a separable simple extension.** Under a perfect base field (K), an algebraic extension (F/K(x)), and a place (v) with (v.ord(t)=1), the theorem concludes that (F/K(t)) is separable. The 456-line solution handles characteristic zero separately and, in positive prime characteristic, uses the Frobenius subfield, a (p)-digit basis argument, and the vanishing of Kähler differentials to establish formal unramifiedness and separability.

The direct custom imports of these six files are closed within the current pin set: the third solution depends on the first two wrappers, and the remaining custom imports are already pinned support definitions or `P2M.Util`. The full §6.45 recursive graph is not closed: other import branches remain in divisor evaluation/pushforward, place evaluation and differential orders, Tate trace, Hahn-series ramification, modular-polynomial/Vélu/degeneracy, and Petersson/q-expansion support. This is a source-level dependency audit only; no upstream Lean 4.33.1 build or kernel replay was run. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 fifty-fourth-pass place evaluation and divisor evaluation calculus (§6.47)

Section 6.47 adds eleven theorem-wrapper/solution pairs (22 exact source pins): five `Place.evalAt` identities and six `Divisor.evalFun` identities. All 22 new wrapper and solution blobs were fetched at the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`; their blob SHAs match, and each theorem wrapper imports its corresponding solution file. The congruence proof reuses the already-pinned `Place.mem_maximalIdeal_iff_adicValuation_lt_one` pair; that pair is not duplicated in this update.

The pinned definition `AlgebraicCurve.Place.evalAt` evaluates an element through the residue map of the place's valuation subring, followed by the chosen inverse of the base-field map into the residue field; outside the valuation subring it is defined as zero. The five new place lemmas establish: (i) equality of evaluations when two integral elements differ by zero or by an element of positive order, using the existing maximal-ideal/adically-small criterion; (ii) recovery of an element mapped from the base field; (iii) multiplicativity at a rational place for integral inputs; and (iv) inversion and integer-power rules for nonzero inputs of order zero. The rationality, integrality, nonzero and order hypotheses remain explicit in the theorem statements.

The pinned definition `Divisor.evalFun` is the finite-support product of `v.evalAt f ^ D v`. The six new laws establish additivity in the divisor argument when all supported evaluations are nonzero, multiplicativity in the function argument at rational supported places with both functions integral, nonvanishing of the product from nonzero local evaluations, compatibility with integer scalar multiples of a divisor, compatibility with integer powers of the function under rationality/order-zero hypotheses, and the quotient formula for a difference of two single-place divisors.

The direct custom-import boundary of these eleven new pairs is closed: their non-Mathlib imports are either already pinned supporting definitions/theorems (including the pre-existing maximal-ideal criterion) or other members of this slice. They cover all previously unpinned direct custom imports of the pinned `RationalFunctionField.deg_eq_one_of_isAlgClosed` proof file. This completes that theorem's immediate import inventory, not its complete transitive graph or proof replay. Its 1,264-line proof body and the remaining valuation/differential, Tate, Hahn-series, modular-polynomial/Vélu and Petersson branches still require their own audit. No upstream Lean 4.33.1 build or kernel replay was run. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 fifty-fifth-pass differential-order valuation identity (§6.48)

Section 6.48 adds one theorem-wrapper/solution pair (two exact source pins) for `AlgebraicCurve.Place.ordDiff_eq_ord_diffCoeff`. The wrapper and 179-line proof source were fetched from the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`, and both blob SHA values match the source registry additions. The theorem assumes a characteristic-zero base, a finite-dimensional extension over the simple intermediate field generated by (x), and a place (v) with an element (t) of order one; it identifies the valuation of a Kähler differential with the valuation of its `diffCoeff t` coefficient.

The solution writes a differential in the one-dimensional local differential basis at an order-one parameter, compares it with the alternate uniformizer, and uses the existing scaling and valuation-addition identities. All eight direct custom imports of the solution, including `Place.ord_add_eq_of_lt`, are already pinned in the registry. This closes this pair's direct custom-import boundary; it is not a replay of the upstream theorem or of its transitive graph. S5 remains **PARTIALLY_SOURCE_AUDITED**.



### S5 Tate commutator finite-dimensionality — §6.49

The `tateCommFinite` theorem is the finite-dimensionality input consumed by the Tate trace-compatibility and agreement statements. Its 1,258-line solution was inspected at the source level. It constructs the Tate projector and pole-window submodules, proves finite-dimensionality through the quotient by the integral part, reduces this to finite-dimensionality of powers of the completed-DVR maximal ideal quotient, and closes the cotangent quotient using the finite residue-field hypothesis. The wrapper and solution each import the relevant divisor, place, curve, canonical-divisor, residue and completion structures; all fifteen custom definition imports are already in the registry. The pair's upstream blob SHAs were verified. This does not amount to an external Lean replay or independent verification of all internal helper lemmas. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 Tate trace compatibility — §6.50

The `tateTraceCompat_of_isSeparable` theorem assumes an integral separable tower, canonical local residue structures on both fields, finite residue fields at the relevant places, and `tateCommFinite` for both fields. Its 4,419-line solution constructs completion-level integral-basis compatibility and then derives the Tate trace-compatibility block-sum statement. The solution's fifteen direct custom definition imports were already pinned, including the commutator-finiteness theorem pair added in §6.49. The theorem wrapper and proof blob SHAs were verified against the fixed upstream source revision. This is a source-level audit of the theorem and its immediate imports, not a kernel replay of its internal helper proofs. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 local Tate agreement — §6.51

The `tateAgreement` theorem assumes that the function-field extension is a curve over a perfect base, every place has finite residue, and the Tate commutator-finiteness statement holds. Its 4,817-line solution constructs a Cohen/Laurent completion section, derives a Tate kernel-data witness, and obtains the local Tate agreement statement from that data. Its fifteen direct custom definition imports were already pinned, including the §6.49 `tateCommFinite` pair. The wrapper and proof blob SHAs were checked against the fixed upstream source. This records source-level structure and direct imports only; it is not a Lean kernel replay of the large helper body. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 Tate residue differential chain rule — §6.52

The `tateChainRule` theorem assumes an integral field extension, canonical local residue structures for the base and upper fields, finite residue at places of the upper field, and the `tateCommFinite` hypothesis. Its 2,833-line solution applies the Tate residue derivation-factor identity to obtain the differential chain rule. All fourteen direct custom definition imports were already pinned. The wrapper and solution blob SHAs were checked against the fixed upstream source revision. The four immediate Tate theorem pairs in §§6.49–6.52 are now source-pinned; this does not close their internal helper proof trees or constitute an external Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 Hahn-series ramification-index invariance — §6.53

The `Place.ramificationIndex_eq_of_restrict_eq` theorem assumes a finite Galois extension and two places whose restrictions to the intermediate field agree. Its 45-line solution uses the place-extension automorphism theorem to obtain an automorphism over the intermediate field and then applies semilinear invariance of ramification index. The direct import boundary is not yet closed: `SemilinearAut.ramificationIndex_smul` is the remaining unpinned theorem dependency and is the next audit target. The pair's blob SHAs were verified against the immutable upstream revision. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 semilinear valuation transport — §6.54

The `SemilinearAut.ord_algebraMap_smul` theorem expresses how a place valuation changes under an upper semilinear automorphism intertwining a lower automorphism through the field embedding. The short solution uses the correspondence structure and the intertwining identity to rewrite the embedded element as an automorphism action, then applies the existing order-action lemma. The wrapper and proof blob SHAs were verified against the immutable upstream revision. This closes the direct custom-import boundary of `SemilinearAut.ramificationIndex_smul`, but the larger Hahn-series divisibility proof still has its own transitive and mathematical hypotheses to audit. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 semilinear ramification-index invariance — §6.55

The `SemilinearAut.ramificationIndex_smul` theorem proves that the ramification index of a place is invariant under a semilinear automorphism compatible with the field embedding. Its short solution unfolds the ramification-index condition and maps order witnesses forward and backward with the semilinear action; it relies on `SemilinearAut.ord_algebraMap_smul`, added in §6.54. The theorem wrapper and proof blob SHAs were verified against the immutable upstream revision. Together §§6.53–6.55 close the direct custom imports beneath the selected Hahn-series ramification-index/divisibility route. This is still source auditing, not external Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 Galois Hahn-series ramification divisibility — §6.56

The `Place.ord_dvd_of_hahnSeries_embedding_of_isGalois` theorem assumes a finite Galois extension of `RatFunc K`, an irreducible polynomial with a simple root in the coefficient field, an embedding into Hahn series whose image of the rational-function parameter has the specified linear expansion, and a uniform ramification bound on the image. Its 239-line solution builds an auxiliary Galois extension and extends the Hahn embedding, applies the general ramification-bound divisibility result, and transfers the conclusion through equality of restricted places and ramification-index invariance. All nine direct custom imports are now pinned, including the semilinear ramification-index chain. The pair's blob SHAs were verified against the immutable upstream revision. This remains source inspection, not Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 Hecke divisor-map relation — §6.57

The theorem `ComplexPlaceDictionary.exists_mapDomain_eq_heckeDivBar_abelJacobi_sub_mem_periodLattice` states that the Hecke divisor correspondence on the complex-place dictionary has a lift to a divisor on the upper half-plane whose Abel–Jacobi image agrees with the dual Hecke action modulo the period lattice. The 369-line proof defines the lift on point generators, proves its pushforward identity using `heckeDivBar_single_pt`, and derives the period relation from the Hecke-equivariant primitive. The single-place formula expands the Hecke divisor into the alpha and beta degeneracy branches; the alpha restriction identifies the pulled-back place, while the beta restriction identifies the transformed place and its ramification index. Four theorem-wrapper/solution pairs (eight pins) were added. Their direct custom imports are now source-pinned. This closes the selected Hecke divisor-map relation, not the prime-level Hecke input theorem or the broader S5 proof. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 prime-level Hecke inputs — §6.58

The theorem `heckeInputsAlong_of_prime` packages the inputs needed for a prime-level Hecke correspondence. Its 35-line solution obtains alpha/beta integrality from modular-polynomial data, finite-along properties for both degeneracy maps, the fundamental ramification–inertia identity for beta, the norm formula for alpha, and separability from characteristic zero. The six immediate input theorems and the assembly theorem were pinned as seven wrapper/solution pairs (fourteen pins). The direct custom import list of the assembly solution is now represented in the registry. The next recursive layer is not closed: four modular-polynomial-data support pairs, two place valuation lemmas, and the deeper ideal-norm/factorization foundations remain to be inspected. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 modular-polynomial and valuation support — §6.59

This pass pins the direct modular-polynomial-data support for both degeneracy maps, the polynomial evaluation identity used by beta finite-along, and the two place-order lemmas used by the arithmetic ramification/norm calculations. It also pins `CharLFrobeniusGeomLevel`, a 1,594-line definition module imported by the positive-order wrapper. That definition is not transitively closed: it imports the Frobenius endomorphism and Pic0 structures, the modular fibre polynomial, and the unconditional geometric Frobenius identity, which remain the next source targets. The deeper Mathlib ideal factorization and norm foundations remain outside this pin set. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 characteristic-p Frobenius and prime-level Hecke closure — §6.60

The four missing direct imports of `CharLFrobeniusGeomLevel` are now pinned: `FrobeniusEndo`, `FrobeniusEndoPic0`, `FibrePoly` and the unconditional geometric Frobenius identity. Their own direct dependencies (`KroneckerTransport` and the characteristic-p q-expansion power theorem) are included. Together with §§6.58–6.59, the selected prime-level Hecke input assembly now has its direct theorem/definition import graph represented in the registry: modular-polynomial alpha/beta integrality and finiteness, ramification–inertia, divisor norm and separability. The deeper Mathlib ideal factorization/norm proof foundations and full external Lean replay remain separate gates. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 constant-field and Kummer genus scaling — §6.61

The Kummer genus theorem relates the function-field genus of a splitting field of `X^q − C` to the base genus when q is prime, C is not a q-th power, and every place order of C is divisible by q. Its proof constructs a function-field curve package and applies a Riemann–Hurwitz calculation through canonical divisors and tame differential pullback. It also requires constants to equal the algebraically closed base, existence of a Stichtenoth genus, adelic Weil duality from Riemann–Roch, and equality of geometric and function-field genus. Fourteen theorem-wrapper/solution pairs (28 pins) now cover this selected immediate support layer, including the place ramification/inertia sum and norm formulas. The next transitive theorem imports remain open and are enumerated in the source-map next-action. This is source inspection, not a Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 constant-field genus-scaling: Riemann–Roch and adelic closure — §6.62

The remaining six custom theorem imports of the Kummer genus-scaling proof are now pinned. They supply the rational-function-field Stichtenoth genus, adelic index-of-specialty, negative-degree section vanishing, H1 dimension, canonical-divisor genus identity, and the local differential expansion in a place. Their direct custom imports are already present in the registry. This closes the selected theorem-specific source graph through two import levels, but does not certify the transitive Mathlib proof foundations or replay the upstream Lean project. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 characteristic-nonzero Kummer genus and separable norm support — §6.63

The characteristic-nonzero version of the Kummer genus-scaling theorem is now source-pinned with its separable ramification and norm prerequisites. The ramification-index proof uses a separable place norm formula, which in turn reduces to a relative ideal norm identity for a maximal prime. This supplies the alternate characteristic hypothesis needed by later arithmetic arguments. It does not close the separate finite-set ramification inequality or any Chebotarev/Eisenstein/Ribet comparison. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 Kummer splitting-field genus lower bound — §6.64

The Kummer genus lower-bound theorem controls the genus of a splitting field of `X^n − C` by the base genus plus a finite sum of gcd-weighted local ramification deficits. The proof isolates the finitely many ramified places and estimates each fibre using the ramification-index sum and the local fibre-center ideal index. Four direct support theorem pairs were added for the fibre degree sum, ramification-index identification, finite exceptional set, and rational-place inertia degree. The direct custom import boundary is now pinned. This is still source auditing; no external Lean replay has been performed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 Pic0 divisibility and abq Hecke-generator surjectivity — §6.65

The integer-multiplication surjectivity required by the abq Hecke-generator comparison is now pinned through the chain `JZero` → `Pic0` → divisibility of a difference of two place divisors. The 268-line place-divisibility proof still relies on constant-field descent/extension, valuation-subring place lifting, the complex Abel–Jacobi path-period theorem, and divisor divisibility descent. Those six helpers are the next audit targets. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 constant-field descent for Pic0 divisibility — §6.66

The Pic0 divisibility chain now includes its six immediate constant-field and Abel–Jacobi helpers. These prove existence of a suitable finite constant-field descent, lift/restrict places through that extension, construct a divisor with the required n-divisibility over the complex constants using the path-period lattice, and descend the divisor relation back to the original field. The direct custom imports of the place-divisibility theorem are pinned. Several transitive helpers remain open and are listed in the source-map next-action; S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 constant-field Abel–Jacobi and valuation support — §6.67

The place-divisor n-divisibility proof now has its immediate constant-field, complex Abel–Jacobi and valuation support modules pinned. The next layer is not closed: the complex charted-order proof depends on local parameters and connected charts; the path-period proofs depend on analytic differential and regular path-integral lemmas; constant-extension genus equality depends on genus upper/lower bounds; good reduction depends on regular-prolongation residue-surjectivity; and place descent depends on valuation-ring retraction/section and comap identities. These remain source-audit obligations. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 complex local-parameter and place-space chart support — §6.68

The charted-space meromorphic-order theorem's immediate helper graph is now pinned through five supporting theorem pairs. These provide a local parameter with the correct meromorphic order, uniqueness of the local chart up to evaluation, a finite chart cover, connectedness of the place space, and finite-set order interpolation. The local-parameter construction itself remains open at its power-series, Hahn/Laurent place, finite-dimensionality and transcendence inputs. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 local-parameter power-series and Laurent-series foundations — §6.69

The local-parameter construction now has its power-series growth estimate and degree-one Laurent-series realization pinned. Its other direct imports were already represented. This closes the selected complex charted-order dependency branch at the direct custom-import level; the analytic path-period and constant-reduction branches remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 Abel–Jacobi differential and path-period support — §6.70

The analytic Abel–Jacobi branch now includes the local differential, path-integral interpolation, chart evaluation, and path primitive theorem pairs. This closes six direct support imports. The remaining path-period and local residue identities are explicitly left open; no principal-divisor theorem is promoted to a completed proof until those dependencies and the upstream Lean replay are checked. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 canonical local residue and path-integral reciprocity — §6.71

The canonical local residue instance and the path-primitive, local-chart, Riemann–Roch dimension-bound and raw reciprocity theorem pairs are now pinned. The raw reciprocity proof's internal import graph is still open: it depends on the cell-dissection decomposition and the chain of period-lattice, residue and edge-integral identities. This is an important remaining source-audit block; no claim is made that the path-integral reciprocity theorem is fully audited or replayed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 cell-dissection topology and period-lattice support — §6.72

The cell-dissection structure and its graph/topology prerequisites are now source-pinned. This includes the fundamental cycle basis, chord-matrix skew symmetry, period-lattice real span, cell decomposition, tree-cotree and polygon-word data. Two direct imports under this layer remain open: the place differential readout/addition identity and paired-cell-family existence. The raw reciprocity proof still has further cell-boundary and residue/jump identities to audit. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 local differential Laurent expansion and paired cell family — §6.73

The local differential readout identity is now pinned, closing its direct import. The paired-cell-family theorem is pinned at the source level, but its large construction still depends on thirteen unpinned theorem modules covering place-fibre counts, analytic coordinates and radial cell geometry. This is not a completed topological proof or a Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### S5 paired-cell-family geometry and fibre counts — §6.74

The paired-cell-family proof's thirteen immediate geometry/fibre modules are now pinned. This covers the ramification/fibre counts and the local-to-global radial grid construction. Six additional direct imports remain: place negative-order existence, the finite ramification-index sum identity, exact radial-region refinement, the local power-coordinate covering model, sheet decomposition and star-convex trivialization. The raw path-integral reciprocity proof still has further boundary/jump/residue/cycle identities. S5 remains **PARTIALLY_SOURCE_AUDITED**.

### S5 paired-cell-family transitive geometry and fibre closure — §6.75

Section 6.75 adds 22 theorem-wrapper/solution pairs (44 exact source pins) beneath the paired-cell-family construction. The seven direct helpers left open after §6.74 are now present:

- place existence and valuation-order inputs: negative-order existence for transcendental elements, valuation-subring comap realization, algebra-map order scaling, and nonzero place/rational-function-field degree;
- finite-fibre and ramification inputs: positivity of inertia degree, nonzero degree after finite-dimensional adjunction, the fibre-cardinality/adjunction-degree equality, and the finite ramification-index excess sum;
- divisor and genus/Riemann–Roch inputs: nonzero divisor existence, principal divisors for a transcendental element, function-field Riemann–Roch, the rational-function-field canonical-divisor instance, genus-zero identities for rational function fields, canonical-divisor degree from Riemann–Roch, curve-over and function-field-genus invariance;
- analytic/topological inputs: exact radial-region refinement, the evaluation covering-map property, a local power coordinate, homeomorphic sheet decomposition, complex star-convex trivialization, and compatibility of place evaluation with algebra-map restriction.

The 15 additional recursive pairs close the helper imports exposed by the seven §6.74 direct dependencies. In particular, the negative-order proof now has its two place-construction/valuation-scaling helpers; the finite ramification sum has the principal-divisor, genus and canonical-divisor/Riemann–Roch layer; the covering-map proof has the fibre-cardinality theorem; and that theorem has the algebra-map/restriction evaluation identity. The remaining helper imports are either already pinned or occur within this §6.75 set. All 44 source blob SHAs were obtained from `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`; the new solution import headers contain no unpinned custom theorem or definition paths.

This closes the selected paired-cell-family dependency graph at the direct source-import-header level, including the 4,731-line paired-cell-family solution and its 22 newly pinned theorem/solution support nodes. It does not validate the proof bodies by an independent Lean replay or establish the raw path-integral reciprocity theorem. The next direct frontier is `exists_loops_pathIntegral_reciprocity_raw`: map its cell-boundary, edge-integral, jump, residue and cycle identities, then audit those helpers recursively. S5 remains **PARTIALLY_SOURCE_AUDITED**.

### S5 raw path-integral reciprocity boundary, jump, residue and cycle dependencies — §6.76

Section 6.76 adds thirteen theorem-wrapper/solution pairs (26 exact source pins) beneath `AlgebraicCurve.exists_loops_pathIntegral_reciprocity_raw`. The nine missing direct imports of the 2,389-line raw reciprocity solution are now represented, together with four recursively required pairs:

- **Residue and radial integration:** the radial loop integral equals (2\pi i) times the sum of local residues; the radial loop integral is also expressed as twice (i) times a radial set integral.
- **Boundary and edge orientation:** the oriented interval boundary integral equals the signed edge integral; finite sums and scalar multiples commute with path integration.
- **Cell jumps and cycle coordinates:** cell-edge integral minus a primitive equals the accumulated jump; loop path integrals are represented by cycle coefficients times edge integrals; dual-tree primitives have zero jump; Kirchhoff balance and the polygon-word edge formula follow from prescribed arc values.
- **Period/residue decomposition:** a cell path integral decomposes into period-lattice and residue contributions.
- **Analytic local support:** existence of a holomorphic primitive on a star-convex domain and construction of an open star-convex radial neighbourhood.

The raw reciprocity solution's imports now resolve against the existing registry or this §6.76 set. The residue-loop proof's additional radial set-integral theorem is included; the star-convex primitive and arc-value Kirchhoff helpers have no further custom theorem imports. All 26 blob SHAs match the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`.

This closes the direct custom-import-header graph of the raw reciprocity theorem and the selected 13 helper pairs, but it is not a Lean replay or a mathematical verification of the 2,389-line proof body. The next audit must read the precise theorem statements and proof arguments for the residue, jump, edge-orientation, cycle and period identities, then check the final combination of period-lattice and residue terms. S5 remains **PARTIALLY_SOURCE_AUDITED**.

### S5 exact principal-divisor import correction — §6.77

The §6.75 dependency inventory had one omitted path: the 437-line `finsum_ramificationIndexAlong_sub_one_eq` solution imports `AlgebraicCurve.hasPrincipalDivisors_of_transcendental`. The registry contained a different theorem, `hasPrincipalDivisors_of_transcendental_of_isSeparable`, which does not satisfy this import. Section 6.77 adds the exact wrapper/solution pair (two source pins). Its 800-line solution imports `PlacesOverDVR`, the three place valuation-subring/order lemmas, and the two RationalFunctionField finite-support/degree-zero divisor lemmas; each project-specific path is already pinned. Both blob SHAs match the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`.

This correction closes the remaining direct custom source import beneath the §6.75 paired-cell finite ramification-sum helper. It does not alter the open proof-body or external Lean replay gates. The next substantive review is the raw reciprocity identity chain: exact residue and edge-orientation hypotheses, jump/cycle sign conventions, and the period-plus-residue decomposition. S5 remains **PARTIALLY_SOURCE_AUDITED**.

### S5 raw reciprocity content, hypotheses and sign audit — §6.78

Section 6.78 records a source-level content audit of the 2,389-line `exists_loops_pathIntegral_reciprocity_raw` solution and the relevant residue, edge, jump, cycle, period-lattice and Riemann-pairing helpers. The inspected proof composition is internally sign-consistent at the source level:

1. **Local residue sign.** The cell-local identity applies the positively parameterized radial loop `φ ∈ [0, 2π]`. The integrand is `Ψ(w) * coeffIn(ζ, θ, w)`. At a pole (p=ζ(v)), the coefficient has a simple-pole term with residue (r=\mathrm{evalAt}_v(v.dCoordFn\cdot v.differentialCoeff\,θ)), while (Ψ) is holomorphic with derivative prescribed by the regular differential. The product residue is (rΨ(p)). The local formula therefore has the positive factor (+2πi\sum_v r_vΨ(ζ(v))).

2. **Edge orientation and jump.** `edgeInt(e)` is defined on the `true` side returned by `arcOf(e,true)). The boundary integral on the opposite `false` side is proved to be `-edgeInt(e)`. The jump is the true-side primitive value minus the false-side primitive value, (J_e=Ψ_{\mathrm{true}}-Ψ_{\mathrm{false}}). Summing cell boundaries therefore gives the positive global identity (2πi\sum_v r_vΨ(ζ(v))=\sum_e J_e\,edgeInt(e)). This orientation is tied to the source's chosen `side_bij` and is not an orientation-free statement.

3. **Flow/jump conversion.** The `FlowDecomp`, Kirchhoff and `JumpFormula` lemmas give
   [
   \sum_e I_θ(e)J_e(i)
   =-\sum_{j,l\notin T\cup T_s}
        per_j(I_θ)\,P_{jl}\,zv_l(i).
   ]
   The minus is explicit in `sum_mul_jump_eq`; it is not dropped in the raw reciprocity proof.

4. **Residue-to-Abel–Jacobi sign.** `recip_core` combines the positive local/global residue identity with the preceding negative flow/jump identity. In `recip_clause`, the matrix relation (P_{lj}=-P_{jl}) is used when transposing the double sum. That second sign change yields the final positive (+2πi) factor multiplying the Abel–Jacobi divisor term and an integral period correction. The correction coefficients are constructed from path primitives; the support condition (E(v)\ne0\Rightarrow v\in S) is used to identify the divisor sum with the finite sum over (S).

5. **Riemann pairing.** For a regular differential, the local residue contribution vanishes because its differential order is nonnegative. The same flow/jump identity then gives zero for the double period pairing. Expansion in the chosen basis transfers this to the skew cycle matrix used in the final statement.

6. **Unimodularity.** The internal lattice lemma uses two explicit inputs: the cycle vectors (z_l) span the real period-coordinate space, and their number equals its real dimension. Thus they are linearly independent. Since (J_j=-\sum_l P_{jl}z_l) and each (z_l) is an integer combination of the (J_j), an integer matrix (M) exists with (z=MJ). Substitution and linear independence give (I+MP=0); taking determinants yields (\det(M)\det(P)=\det(-I)=\pm1), hence (\det(P)) is a unit in (mathbb Z).

7. **Regularity away from the residue support.** The proof uses the exact local lemma: if (-1\le v.ordDifferential(θ)) and `evalAt v (v.dCoordFn * v.differentialCoeff θ)=0`, then (v.ordDifferential(θ)\ge0). It follows from (ord(dCoordFn)=1), integrality of the product and nonvanishing of evaluation at order zero. In `recip_clause`, the divisor evaluation hypothesis and support condition force the residue to be zero outside (S), so the differential is regular there.

**Explicit hypothesis boundary.** The raw theorem is conditional on the function-field hypothesis (F/\mathbb C(x)) finite for a transcendental (x), `IsCurveOver`, a canonical-divisor instance, a compact connected T2 complex manifold structure on the place space, its specified charted/manifold structure, and the global `hF` compatibility assumption: every nonzero (f\in F) must give a meromorphic chart-evaluation function at every place with meromorphic order equal to the algebraic place order. It also takes a finite basis of the regular-differential space, a base place (P₀), and a finite exceptional set (S). These are inputs to the theorem; this audit does not prove them for a new (F) or show that the final FLT application satisfies them.

A bounded source scan of the raw solution and the thirteen §6.76 helper solutions (14 solution files total) found no `sorry`, `admit`, local `axiom` declaration or `unsafe` declaration. This is only a textual scan of those files. It does not establish that all imported definitions are axiom-free, independently verify the mathematics, or compile/replay the external project.

**Conclusion of this pass:** no sign inconsistency was identified in the inspected composition of the local residue, oriented edge, jump, cycle, Riemann-pairing and Abel–Jacobi steps. This is a source-level proof-composition audit, not independent proof verification. The full external Lean 4.33.1 replay, the exact application of `hF), and the remaining classical/literature comparisons stay open. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 Mathlib PID, dual-basis, determinant and quotient-cardinality dependency audit (§6.79)

The external FLT source manifest pins Lean `leanprover/lean4:v4.33.1` and Mathlib `leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d`. The Mathlib source record now contains 106 exact file pins: the existing 21 core pins plus 85 direct-import and selected support modules for the component-group/Gram-map/quotient-cardinality chain. This is a separate inventory from the external FLT source pins and the S5 `source_paths` list.

### Proof path inspected

1. **Character lattice and Gram map.** `Def_ModularCurve_ComponentGroup` defines the character lattice as the kernel of the degree-sum map and the weighted symmetric pairing `widthPairing`; `gramMap` is its restriction to the character lattice. The `gramMap_injective` solution rewrites a kernel element as a zero weighted sum of squares. Since every weight is a positive natural number, each term is nonnegative and a zero sum forces every coordinate to vanish. No PID or Noetherian hypothesis is used in this injectivity argument.
2. **Range basis.** `Def_ModularCurve_ComponentGroupOrder` constructs `gramRangeBasisOf` by mapping a given lattice basis (c) through the injective Gram map to a basis of its range. The matrix of this map, expressed using (c) and the explicit dual basis (c.dualBasis), is the transpose of the Gram matrix; the source proof reduces each entry to `Basis.dualBasis_repr`.
3. **Freeness and finiteness of the dual.** The component-group cardinality solution does not rely on the generic `dual_free`/`dual_finite` instances requiring projectivity. It explicitly installs `Module.Free.of_basis c.dualBasis` and `Module.Finite.of_basis c.dualBasis`. The inspected `Dual.Basis` source defines `dualBasis` as the map of (c) through `toDualEquiv`, and proves its evaluation/repr identity; `FreeModule.Basic` and `FreeModule.Finite.Basic` supply the two explicit instances.
4. **Full-rank lattice quotient.** `natAbs_det_basis_change` in `FreeModule.Finite.CardQuotient` is the exact bridge used by the solution. Its proof chooses Smith-normal-form bases for (M) and a full-rank submodule (N), diagonalizes the inclusion, rewrites (M/N) as a product of `ZMod (natAbs smithCoefficient)`, and computes the finite cardinality as the product of those absolute values. The determinant of the diagonal inclusion is the same product. The basis-change theorem then yields ((det(b_N\text{ over }b)).natAbs = Nat.card(M/N)).
5. **PID and Noetherian route.** The pinned `FreeModule.PID` module provides the Smith-normal-form bases and the finite-type torsion-free basis theorem. Its direct support includes `Dimension.StrongRankCondition` and `FreeModule.Basic`. The strong-rank/invariant-basis-number route is sourced through `InvariantBasisNumber`, `Noetherian.Orzech`, `OrzechProperty` and `PrincipalIdealDomain`; the PID source derives the Noetherian-ring instance and the Bezout/principal-ideal infrastructure, with Euclidean-domain facts supplying the integer PID case. The supporting `Noetherian.Basic`, `Noetherian.Defs`, `Noetherian.UniqueFactorizationDomain`, ideal, Euclidean-domain and finiteness modules are included in the additional Mathlib file pins.
6. **Matrix representation and transpose.** The audited `Matrix.ToLin`, `Matrix.Basis`, `Determinant` and `Matrix.Dual` files connect a linear map to its basis matrix, identify dual-map matrices with transposes, and provide `Matrix.det_transpose`. Hence the basis-change determinant from the quotient theorem is exactly the absolute determinant of the Gram matrix used by the component-group theorem.
7. **Kirchhoff determinant.** The `natCard_componentGroup_eq_kirchhoffCount` solution passes through the difference basis. Its marked Gram matrix is of the form `diag(d) + c`. The project-local `det_diagonal_add_const_int` proof factors this matrix as `diag(d) * (1 + R)` with (R) rank one, applies `Matrix.det_one_add_mul_comm` over (mathbb Q), then uses injectivity of (mathbb Z\tomathbb Q) to return to integers. Expanding the resulting determinant gives the marked sum of products and therefore the Kirchhoff count.

### Boundary of this audit

The file-level pin set now contains the direct imports of the ten core Mathlib modules in the PID/dual/determinant/cardinality path, plus 85 supporting modules covering the Smith-normal-form, quotient, Noetherian/Orzech/PID and matrix/basis dependency layer. Their entire repository revision is additionally fixed by the upstream `lake-manifest.json`; this is not a claim that every transitive Mathlib file was separately file-pinned. The project theorem and solution sources cited above were read at the immutable FLT commit. No upstream Lean 4.33.1 build or kernel replay was run here, and this audit does not independently prove the formalized statements. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 component-group cardinality and Eisenstein numerator under the width-mass identity (§6.80)

Section 6.80 pins two theorem-wrapper/solution pairs (four exact source files) completing the immediate custom-import chain from the previously established componentGroup–Kirchhoff cardinality identity to the Eisenstein numerator.

The arithmetic input theorem `kirchhoffCount_eq_eisensteinNumerator_of_massFormula` assumes:
- a finite index type (\iota) and a width function (e: \iota\to\mathbb N);
- each width is (1), (2), or (3);
- the width-(2) fibre and width-(3) fibre are each subsingletons, so their cardinalities (a,b) are each at most one;
- the mass identity (\sum_x 1/e(x)=(p-1)/12).

The 74-line solution sets (n=\#\{x:e(x)=1\}), (a=\#\{x:e(x)=2\}), (b=\#\{x:e(x)=3\}). It obtains
[
\sum_x 1/e(x)=n+a/2+b/3,
\qquad p=12n+6a+4b+1,
]
and
[
\prod_x e(x)=2^a3^b.
]
The Kirchhoff count is then rewritten as the product of the widths times the reciprocal-width sum. Since (a,b\in\{0,1\}), the solution checks four cases and evaluates the corresponding gcd values in
[
\operatorname{eisensteinNumerator}(p)=(p-1)/\gcd(p-1,12).
]
The definition of `eisensteinNumerator` and the modular-unit series support are in the already-pinned `Def_ModularCurve_ModularUnit`.

The outer theorem `natCard_componentGroup_eq_eisensteinNumerator` assumes (p>1) in addition to the same width and mass hypotheses. Its 26-line solution proves the index type is nonempty from the mass identity and (p>1), then composes the previously pinned `natCard_componentGroup_eq_kirchhoffCount` theorem with the just-pinned arithmetic result.

All four wrapper/solution blob SHAs were re-fetched and matched against the immutable upstream revision. The new solution headers contain only already-pinned project modules: `Def_ModularCurve_ComponentGroupKirchhoff`, `Def_ModularCurve_ModularUnit`, and the existing `natCard_componentGroup_eq_kirchhoffCount` theorem; the latter's own custom import path was audited in earlier sections. Thus the direct source-import boundary is closed.

**Evidence boundary:** the mass identity and the restrictions on the width-(2) and width-(3) fibres are theorem hypotheses. This source slice does not derive those hypotheses, establish the full arithmetic application, compare it independently with Ribet/Eisenstein primary literature, or replay the upstream Lean 4.33.1 project. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 open-overlap and relative-group-law source layer (§6.81)

Section 6.81 adds eighteen theorem-wrapper/solution pairs (36 exact source files) in the local-to-global relative-group-law and abelian-scheme overlap chain. All wrapper and solution blob SHAs were read from the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`.

The pinned slice covers:
1. the local relative-group-law construction from laws defined after localizing away from each base point, with uniqueness of the local identity section as the gluing condition;
2. uniqueness of a relative group law from its identity section, by transporting multiplication through an identity-preserving scheme morphism and then recovering inverses from the group inverse law;
3. compatibility of relative group-law multiplication under composition with an abelian-scheme property bundle;
4. extension of a compatible morphism from an open immersion and factorization through a pullback projection under properness;
5. construction of the geometrically connected component as an open-and-closed subgroup scheme of finite index;
6. base change of the abelian-scheme property bundle to a field, the fibre-structure criterion, geometric integrality, geometric connectedness and its descent along surjections;
7. integrality of a locally Noetherian connected scheme from domain stalks, regularity of smooth stalks and the regular-local-domain theorem;
8. the proper/geometrically reduced/geometrically connected criterion for bijectivity on points, and the proper-flat fibrewise-bijectivity interface.

The imported solution sizes in this source slice range from 23 to 907 lines. All eighteen theorem wrappers import their matching solution modules. The direct project-specific import lists of the eighteen solutions were extracted; this section records those pairs and the next direct dependency frontier without claiming that the recursive graph is complete.

### Immediate recursive frontier

The following project-specific helper theorem pairs are still missing from the pinned registry and are imported by the new solutions:
- `RelativeGroupLaw_exists_opens_diagonal_difference_extension_of_forall_ringKrullDim_le_one`, `RelativeGroupLaw_exists_extension_of_diagonal_difference_extension_of_dense`, and `Scheme_PartialMap_mem_domain_toRationalMap_of_valuationRing_stalk`;
- `bijective_appTop_pullback_snd_of_bijective_appTop`;
- `RelativeGroupLaw_exists_isOpenImmersion_irreducibleSpace_range_eq_connectedComponent_finiteIndex` and `GeometricallyIrreducible_of_irreducibleSpace_of_isAlgClosed`;
- `Ideal_exists_isPrime_le_and_le_and_ringKrullDim_quotient_eq_one` and `exists_smoothProperCurve_opens_hom_comp_eq_of_ringKrullDim_eq_one`;
- `isRegularLocalRing_localization_atPrime_of_isStandardSmooth`;
- the five proper/flat fibre-bijectivity helpers: `bijective_appTop_of_isProper_of_flat_of_locallyOfFinitePresentation_of_isLocalRing`, `bijective_appTop_pullback_snd_of_bijective_appTop_fiberToSpecResidueField`, `bijective_appTop_of_forall_isMaximal`, `bijective_app_of_forall_isAffineOpen`, and `bijective_app_of_bijective_appTop_morphismRestrict`.

Some direct imports of these helpers were already present in earlier source layers (for example, smooth-stalk integrality and scheme-hom extension); the list above is the residual frontier identified by the current source headers. The overlap and gluing proofs still require their own recursive review, and no full upstream Lean 4.33.1 replay was run. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 overlap, regular-local, and proper-flat fibre dependency layer (§6.82)

Section 6.82 adds fourteen theorem-wrapper/solution pairs (28 exact source files) beneath the local-to-global relative group law and scheme-bijectivity layer. The newly pinned statements cover:
- diagonal-difference extension on a dense open and the subsequent relative-group-law extension;
- extension of a partial map at a valuation-ring stalk to its rational map;
- pullback projection bijectivity on global sections;
- finite-index irreducible-component subgroup construction and geometric irreducibility over an algebraically closed field;
- associated-prime existence with one-dimensional quotient and construction of a smooth proper curve from a one-dimensional ring;
- regularity of standard-smooth localizations;
- proper/flat/local-finite-presentation global-section bijectivity and the four supporting fibre/maximal/affine-open/restriction criteria.

All 28 blob SHA values match the immutable upstream revision. The direct custom imports of the fourteen solution headers were extracted. This is a source-level dependency pinning layer: it does not certify the recursive proofs, the underlying Mathlib algebraic-geometry results, or a full upstream Lean 4.33.1 replay.

The direct import frontier after this slice is recorded in `data/audit-status.json` and includes the greatest-open diagonal-difference lemma, irreducible-component openness from domain stalks, regular-local/Cohen–Macaulay dimension identities, rational-map specialization, reduced-scheme vanishing-ideal criteria, equality of group laws on components, prime ideals in radicals of principal ideals, curve-model and finite-dimensional-adjoin existence, standard-smooth algebra definitions/étale/localization lemmas, subalgebra-stage compactness and proper-flat pullback helpers. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 curve-model, associated-prime and standard-smooth regular-local dependencies (§6.83)

Section 6.83 adds eighteen theorem-wrapper/solution pairs (36 exact pins) and four supporting definitions. The theorem pairs cover the greatest-open diagonal-difference extension; nonemptiness and proper/smooth affine-cover construction of a curve model over a perfect field; finite-dimensionality of a finitely generated adjoin range; prime-in-radical membership and its separable/algebraically-independent polynomial support; equality of relative group laws on irreducible components; standard-smooth presentation over a field; regularity of polynomial and etale prime localizations; plus the previously traversed radical, ideal-height and polynomial specialization helpers. Four definition files supply regular stalks for smooth algebras, standard-smooth reductions of smooth field fibres, the (K_m)-floors polynomial regularity ascent, and flat-local regular-ring ascent.

All source blobs were fetched from the immutable upstream revision and the SHA values recorded here match. The new curve-model, relative-group-law and associated-prime solution headers were checked against the already-pinned definitions and the new pairs. The regular-local standard-smooth path is now connected at the theorem-header level; its remaining foundational imports are the regular-local quotient/regular-sequence ascent definitions.

The remaining recursive frontier is recorded in the stage status: regular-local quotient and regular-sequence ascent; the finite-type/algebraic-independence/hypersurface-model helpers beneath the monic irreducible polynomial theorem; the greatest-open and diagonal-difference gluing branch; and proper-flat subalgebra-stage, faithfully-flat pullback and Noetherian-local criteria. This update records source/import structure only, not complete proof verification or upstream Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 regular-local ascent, separability and subalgebra-stage foundations (§6.84)

Section 6.84 adds twelve exact source files at the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`:

1. **Regular-local quotient and sequence ascent (three definitions).** `RegularLocalRingQuotientNonZeroDivisorAscent` supplies the dimension/cotangent-space comparison and regularity ascent through a quotient by a non-zero-divisor in the maximal ideal. `RegularLocalRingQuotientRegular` supplies the one-element regular-quotient and dimension-drop identities. `RegularLocalRingRegularSequenceAscent` lifts weakly/regular sequences across quotient rings and recovers regularity of the ambient local ring. The latter definition imports the included non-zero-divisor ascent definition; the other two definitions import Mathlib only.
2. **Separability and tensor products (three theorem-wrapper/solution pairs).** `Algebra.TensorProduct.isField_of_isSeparable_of_forall_isSeparable_mem_range` proves the tensor product is a field when separable elements in the second extension lie in the base-algebra image; `nilradical_isPrime_of_isAlgebraic_of_forall_isSeparable_mem_range` derives primeness of the tensor-product nilradical for algebraic extensions; and `Polynomial.irreducible_map_map_algebraicClosure_of_separable_of_forall_isSeparable_mem_range` transports irreducibility under algebraic-closure specialization. The imports form a closed three-pair chain: the nilradical solution uses the field criterion, and the polynomial solution uses the nilradical criterion.
3. **Proper-flat subalgebra limit stage.** `Def_AlgebraicGeometry_SubalgebraStages` defines the inverse system of finitely generated subalgebra stages, its transition maps and the canonical pullback cone. The `SubalgebraStages.nonempty_isLimit_cone` wrapper/solution proves the corresponding nonempty limit-cone interface. Both theorem files import the included definition.

All twelve blob SHA values were re-fetched from the immutable upstream revision and match the recorded pins. All direct project-specific imports of these twelve files are accounted for within this section or in the pinned Mathlib/project environment. This is direct source-import closure, not independent verification of the 353-, 317-, 425-, 455- or 189-line source modules and not a full upstream Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 proper-flat subalgebra, flat-localization and Proj-space dependency layer (§6.85)

Section 6.85 adds 42 exact source files at the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`. The packet consists of seven theorem-wrapper/solution pairs imported by the proper-flat finite-stage construction and thirteen supporting theorem pairs plus two supporting definitions.

The seven primary interfaces are: affine pullback under local finite presentation; finite-stage pullback from a directed subalgebra cover; closed-immersion pullback; flatness of the tensor-product pullback; factorization of separated proper maps; factorization of integral proper maps; and openness of the locus where a localized module remains flat. Their recursive helper slice supplies:

- the direct-limit algebra interface and finite-presentation tensor equivalence;
- compact-open preimage control, pullback-isomorphism transport, pullback gluing and finite-generation under restriction of scalars;
- affine pullback and tensor-product surjectivity for closed immersions;
- hom-pullback and first-projection pullback transport for locally finitely presented stages;
- localization/tensor flatness, nonzero-localization flatness and the residue-tensor injectivity criterion;
- the Proj-space definition and its affine-local coordinate-ratio map theorem used in the integral proper factorization.

All 42 upstream blob SHA values were checked against the fixed source revision. The new solution import headers resolve inside this package, the §6.84 SubalgebraStages definition/limit-cone pair, and the previously pinned core source set. This closes the direct custom-import boundary of the selected seven-pair proper-flat chain. The finite-presentation/direct-limit, Proj-space and flatness source bodies have not been independently replayed; the underlying Mathlib properness, flatness and projective-spectrum foundations remain part of the final full upstream Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 fifty-third-pass generic-point, scheme-theoretic image and DVR fraction-field audit

Section 6.86 adds ten theorem-wrapper/solution pairs (20 source pins). The selected slice covers generic-point stalk-map surjectivity and isomorphism from quotient representations by sections, kernel/vanishing-ideal identification for the closure of a generic image, prime ideals and residue maps in stalk spectra, open-immersion criteria from dense-range sections and integrally closed stalks, affine-open criteria for dense opens in Noetherian dimension-one spectra, formally smooth DVR/fraction-field local open immersions, integrality of flat schemes and generic-fibre pullbacks, and proper-flat global-sections bijectivity.

The wrapper hypotheses remain explicit: locally quasi-finite/open-immersion criteria require separated, locally finite type and quasi-compact morphisms with reduced source and locally Noetherian/integrally closed stalk conditions; the DVR criterion requires a prime principal uniformizer ideal, a fraction-field identification and formal smoothness; the proper-flat fraction-field criterion assumes a Noetherian integrally closed domain and a proper flat morphism.

All twenty source files have unique theorem-wrapper/solution mappings and exact blob SHAs at the fixed upstream commit. The solution bodies contain no sorry/admit or project-local axiom declarations. Their direct imports expose six helper theorem/proof pairs and the OrderedAffineCoverCech definition. The pre-existing TwoAffineOpenCover definition is reused. These helper imports are the next audit slice; S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 fifty-fourth-pass Cech and proper global-sections support audit

Section 6.87 adds six theorem-wrapper/solution pairs (12 pins) and the OrderedAffineCoverCech definition (one further pin; 13 total). The six pairs provide integrally closed affine sections from stalkwise conditions, a flat local DVR/fraction-field bijectivity criterion, an open-immersion neighbourhood from an isomorphism on a stalk, proper global-sections finiteness over a Noetherian ring, flat global-sections pushout for compact quasi-separated schemes, and Cech finiteness of the unit O-module presheaf for a proper morphism.

The OrderedAffineCoverCech definition packages a finite ordered affine cover, its finite intersections, face maps and restriction data; it imports the already pinned TwoAffineOpenCover definition. The proper Cech theorem assumes a Noetherian base and a proper map to its affine spectrum. The finite-global-sections theorem uses properness over a Noetherian ring; the flat pushout theorem assumes compactness/quasi-separatedness of the scheme and flatness of the base algebra.

All thirteen paths were checked against the fixed upstream tree and each theorem wrapper has a unique solution file. The six solution bodies and the Cech definition contain no sorry/admit or project-local axiom declarations. Their only next custom theorem import is CechFinite_of_isProper; its solution exposes four theorem/proof pairs for integral, pushforward, unit-induction and preimage-induction finiteness, plus the OModulePresheafConstructions definition. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Cech finite-proper induction and O-module presheaf constructions (§6.88)

Section 6.88 adds twelve exact source pins at the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2`: the `cechFinite_of_isProper` theorem-wrapper/solution pair, four helper theorem-wrapper/solution pairs, and the `OModulePresheafConstructions` and `OModulePresheafHom` definitions. All twelve blob SHA values were checked against the upstream Git tree at that exact commit.

The root theorem assumes a Noetherian commutative base ring, a proper morphism to its affine spectrum, and a coherent, quasicoherent O-module presheaf. Its conclusion is Cech finiteness for the selected ordered affine cover. The solution makes the proof structure explicit:

- Noetherian induction on closed supports, with the induction step reduced to nonempty integral closed subschemes;
- transfer between a closed subscheme and the ambient scheme by the closed-immersion pushforward/Cech equivalence;
- reduction to the unit O-module presheaf on a proper integral scheme under a strict-support induction hypothesis;
- transfer of the induction hypothesis to the preimage affine cover of the vanishing-ideal subscheme.

The helper contracts retain their relevant hypotheses: properness and Noetherianity for the closed-support induction; a closed immersion for pushforward equivalence; integrality and properness for the unit-presheaf case; and strict support below the top closed subset for the preimage step. The Leray/projective-Cech solution is a separate input path, not an assumption-free replacement for properness or coherence.

`OModulePresheafConstructions` supplies products, finite powers, the zero object, restrictions, kernels, images, cokernels, exact-sequence structures, and pushforward constructions. `OModulePresheafHom` supplies the morphism/affine-morphism and short-exact-sequence interfaces plus induced cochain maps; it imports the already pinned `OrderedAffineCoverCech` definition from §6.87.

The direct custom imports of the root solution are covered by this section. The four helper solution headers reveal 23 further unpinned project imports: eight ideal-filtration/devissage/support-quotient imports, one cochain-equivalence import, and fourteen Leray/Chow/projective-cover/spectral-sequence imports. These form the next recursive audit slice; they are not included in the twelve §6.88 pins.

A textual scan of the ten theorem/proof files and two supporting definitions found no `sorry`, `admit` or local `axiom` tokens. This is a source-text observation only: it is not a Lean compilation or a replay of the pinned external project. The local CI validates the registry, project tests and local statement bridge only. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 ideal-power quotient, Chow/Leray and double-complex Cech layer (§6.89)

Section 6.89 adds 43 exact source pins at upstream commit `6e837e75355538c7f80bab5b956861e86c4eacc2`: twenty theorem-wrapper/solution pairs and three supporting definitions. This closes the 23 project-specific imports enumerated by the §6.88 helper solution headers.

The pinned contracts and supporting files cover five connected parts of the proper Cech-finiteness argument:

- the ideal-sheaf filtration layer, including annihilator conditions, ideal sections, ideal powers and quotient presheaves; coherence, quasicoherence and support are preserved on the quotient, and Cech finiteness follows when all ideal-power quotient stages are Cech finite;
- the integral closed-subscheme pushforward route, including the Noetherian support induction and Cech finiteness transported through affine short exact sequences;
- the affine short-exact-sequence criteria for left and middle terms, together with degreewise cochain-equivalence transport of Cech finiteness;
- proper-integral Chow data and projective Chow data, the standard projective-space affine cover, and the unit-presheaf Cech-finiteness result for a projective closed immersion;
- Leray double-complex total/E2 cohomology interfaces, coherence/quasicoherence/support of the relative cohomology presheaf, a Chow short exact sequence, and bounded spectral-sequence finite-generation input on the q=0 row.

A source-header pass over these twenty solution files and three definitions exposes 21 further project-specific imports. The ProjSpace definition is already pinned; the remaining twenty are the DoubleComplex, LerayBicomplex and OrderedAffineCoverOf definitions plus theorem interfaces for affine short exact sequences, ideal-power termination, Cech differentials, finite-module kernels, Proj pullbacks, Leray exactness and Chow-relative cohomology. The exact list and upstream blob SHAs are recorded in the continuation handoff. These new imports are not included in §6.89 and their recursive descendants remain open.

A source-text scan found no `sorry`, `admit` or local `axiom` tokens in the twenty solution files and three definitions. This is not Lean compilation or upstream kernel replay. The 43 blob SHAs were checked against the fixed upstream Git trees; S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Leray, ordered affine-cover and projective Cech foundations (§6.90)

Section 6.90 adds 37 exact pins at upstream commit `6e837e75355538c7f80bab5b956861e86c4eacc2`: three definitions and seventeen theorem-wrapper/solution pairs. The definitions establish (i) the bounded bicomplex structure with commuting horizontal/vertical differentials, (ii) the Leray double complex and relative-cohomology presheaf over ordered affine covers, and (iii) finite ordered affine covers of opens with their Cech cochain maps.

The theorem pairs close the direct custom imports exposed by §6.89: exactness and connecting homomorphisms for affine short exact sequences; the square-zero Cech differential; annihilation by a sufficiently high vanishing-ideal power; generic freeness on a basic open for the integral proper support case; coherent/quasicoherent cokernel properties; integrality of the vanishing-ideal subscheme; projective-space base-change pullback and coordinate basic-open preimage formulas; Leray row exactness, vertical/bi-augmentation compatibility, degree-zero relative-presheaf identification and affine-open cohomology equivalences; local Cech exactness on affine opens; Noetherian finite-generation from a kernel/range condition; and finite projective Cech cohomology for finitely generated graded modules.

The 17 solution bodies were inspected at the fixed external commit and source-scanned for `sorry`, `admit` and local `axiom` tokens; none were found. The three definitions and seventeen theorem wrappers were likewise source-inspected. This does not compile the external project or replay Lean kernel checking. The direct custom imports of §6.89 are now pinned. The new solution bodies expose nine further theorem wrappers in the ordered-cover augment exactness and projective Cech graded-module/cohomology branches; their proof bodies and downstream imports remain the next recursion boundary. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 projective-Cech twist and graded-module closure (§6.91)

Section 6.91 adds 24 exact upstream pins at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`: the `ProjSpaceCech.Twist` and `ProjSpaceCech.GradedModule` definitions plus eleven theorem-wrapper/solution pairs.

The two definitions provide the monomial twist, negative-support, sections and differential/cohomology layer, and the graded-module layer with polynomial-variable actions, graded sections, Cech cochains, cohomology, morphisms and presentations. The theorem pairs establish the ordered-affine-cover augmentation injectivity and degree-zero kernel/range identity; square-zero identities for the graded-module and twist Cech differentials; finite generation for presentation kernels and the resulting graded-module Cech cohomology; product/cohomology equivalences; comparison of the twist complex with its graded-free model; and finite cohomology for twists and finite products.

The earlier §6.90 handoff initially named nine downstream wrappers. Recursive inspection of `finite_cohomology_pi_FD` revealed two additional wrappers (`nonempty_HEquiv_pi` and `finite_cohomology_FD`), so the count is eleven. The source pin registry also showed that the two foundational ProjSpaceCech definitions were not yet pinned; both are included here. All eleven paired solution bodies were inspected. Their project-specific imports resolve to these eleven theorem wrappers, the two definitions added here, or earlier pinned definitions/utilities; no further unpinned custom import was found in this branch. A source-text scan found no `sorry`, `admit` or local `axiom` tokens in the checked files. This is not external Lean compilation or full kernel replay. S5 remains **PARTIALLY_SOURCE_AUDITED** because distinct arithmetic, descent, literature-comparison and full replay obligations remain open.

## S5 Hecke divisor-map inertia-degree support (§6.92)

Section 6.92 adds two exact source pins at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`: the theorem-wrapper/solution pair `ModularCurve.inertiaDegAlong_eq_one_laurentBaseChange`.

The wrapper assumes an algebraically closed coefficient field `L`, an integral algebra map between Laurent-base-change modular-function fields, and a place on the target field. It concludes that the relative inertia degree of that place along the map is one. The proof first uses the place-degree identity `deg(restrict) * inertiaDeg = deg(target place)`; the target place has degree one over the algebraically closed coefficient field, so the inertia factor must be one.

This pair is the only unpinned custom import found in the inspected solution header of `ComplexPlaceDictionary.heckeDivBar_single_pt`. The solution's remaining custom imports—`Def_ModularCurve_HeckeOperator`, the modular-function-field/full-field equality, Laurent-base-change equality, and the degree-one place theorem—were already pinned. The source-header pass covered the selected Hecke map-domain and prime-level-input proof modules; their other direct custom imports were already present in the registry. No `sorry`, `admit` or local `axiom` tokens were found in the new wrapper or solution.

This closes only the selected import boundary. It does not claim a full proof-body audit of the Hecke divisor-map relation, a literature comparison for the prime-level norm formula, or an external Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Hecke map-domain and prime-level input content review (§6.93)

The theorem `ComplexPlaceDictionary.exists_mapDomain_eq_heckeDivBar_abelJacobi_sub_mem_periodLattice` assumes a prime `ℓ`, the two degeneracy integrality hypotheses, a principal-divisor instance at level `Nℓ`, and a degree-zero divisor after mapping through the complex-place dictionary. It constructs the preimage divisor by applying a finite-support lift homomorphism: on a point `τ`, the lift is the sum of the Hecke-matrix translates and, when `ℓ ∤ N`, the diagonal translate. The single-point formula for `heckeDivBar` proves that mapDomain commutes with this lift.

For the Abel–Jacobi identity, the proof takes a primitive of each weight-two cusp form; its period integral is the difference of primitive values at the segment endpoints. The Hecke lift primitive has derivative equal to the Hecke action on the cusp form. Their difference therefore equals the constant term determined by the lift at the base point. The pointwise identity is extended additively to finitely supported divisors. Separately, every dictionary place has degree one, so the divisor degree after mapDomain equals the sum of the input coefficients. The zero-degree hypothesis forces that sum to vanish, making the Abel–Jacobi correction zero and hence an element of the period lattice.

The prime-level wrapper `heckeInputsAlong_of_prime` constructs `HeckeInputsAlong` from the explicit package: alpha and beta degeneracy integrality; finite-along for both degeneracy maps; the fundamental ramification–inertia identity for beta; the divisor norm formula for alpha; separability in characteristic zero; and an unconditional principal-divisor instance for the target Laurent-base-change modular-function field. The underlying `HeckeInputsAlong` definition uses alpha finiteness for its norm formula and beta finiteness/separability for the fundamental identity. The two norm/separability results are used with the `CharZero` instance obtained from the embedding of `ℚ` into `L`.

The selected map-domain and prime-level proof bodies were inspected at source level. Their observed direct custom imports are represented in the registry; this is not a complete Mathlib transitive closure or an upstream Lean 4.33.1 build. The single-point Hecke proof uses the §6.92 inertia-degree-one lemma to remove the inertia factor in the divisor correspondence. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 Abel–Jacobi converse and principality reconstruction (§6.94)

The target theorem `ComplexPlaceDictionary.isPrincipal_of_abelJacobi_mem_periodLattice` assumes a divisor of degree zero after mapping through the complex-place dictionary and an Abel–Jacobi sum in the period lattice. It concludes that the mapped divisor is principal.

The intermediate meromorphic theorem constructs a function `F` with four properties: meromorphicity at all points of the upper half-plane; invariance under `Γ₀(N)`; nonzero finite cusp limits after each `SL₂(ℤ)` translate; and meromorphic order equal to the dictionary ramification index times the mapped divisor coefficient. Its proof proceeds through a slash-invariant residue form, a meromorphic function with a multiplier character, and a cusp-form correction. The period-lattice condition and finite-dimensional cusp-form/Petersson argument produce a cusp form whose equivariant primitive has an exponential with the inverse multiplier, so multiplying by that exponential makes the meromorphic function invariant without changing its orders.

The final solution realizes this invariant function by an element of the Laurent-base-change modular-function field. It proves the element is nonzero by contradiction using its meromorphic order at `I`. At a dictionary place, the valuation order is recovered from the meromorphic-order formula and the positive ramification index. At a place outside the dictionary image, the realization/tends-to-zero criterion forces order zero; the `exists_pt_eq_of_mem` point-identification theorem rules out the only obstruction to applying that criterion. This constructs a nonzero field element with precisely the requested divisor.

The five reviewed converse solution files (`isPrincipal`, meromorphic-order realization, norm/multiplier correction, nonzero slash-invariant residue separation, and cusp-form exponential correction) have no missing direct custom imports in the current pin registry. A source-text scan found no `sorry`, `admit` or local `axiom` tokens in the reviewed wrapper/solution files. This is a source-body audit only; no external Lean compilation or independent kernel replay is claimed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 constant-field span criterion and principality descent (§6.95)

Section 6.95 adds four exact source pins: the theorem-wrapper/solution pairs `AlgebraicCurve.mem_span_range_algebraMap_of_constantFieldExtension` and `AlgebraicCurve.Divisor.isPrincipal_of_constantFieldExtension`.

The span criterion assumes fields `K`, `F`, `K'`, `F'` with the indicated scalar towers, algebraically closed `K` and `K'`, characteristic-zero `K`, curve structures over both constant fields, finite function-field extensions generated by transcendental elements, and `IntermediateField.adjoin K' (range (algebraMap F F')) = ⊤`. If `z : F'` belongs to every valuation subring at a place not lying over any place of `F`, then `z` belongs to the `K'`-linear span of the image of `F`. The proof chooses a finite basis of `F` over `K(x)`, establishes the corresponding basis over `K'(x')`, forms the trace-dual basis, and reconstructs `z` as a sum of trace coefficients times the base-changed basis. Trace regularity at all non-lifted places implies each coefficient lies in the lower-field span.

The parent theorem adds divisors `D` and `D'`: coefficients agree whenever a place of `F'` lies over a place of `F`, vanish at places outside the lifted image, and `D'` is principal. The proof uses unique place lifting, the span criterion on a principal generator, and the valuation inequality for a linear combination with linearly independent constant coefficients to obtain `D ≤ div(u)` for one nonzero `u ∈ F`. Since `D` and `div(u)` both have degree zero and their difference is effective, they are equal; hence `D` is principal.

The helper solution's remaining direct custom imports—place lifting, place membership in the constant-field image, existence of a place from a valuation subring and linear independence under constant-field extension—were already pinned. A source-text scan found no `sorry`, `admit` or local `axiom` tokens in the wrappers and solutions. This is not compilation of the external Lean project; deeper Place/valuation transitive imports and the wider constant-reduction/genus/Frobenius branches remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 genus invariance under algebraically closed constant-field extension (§6.96)

Section 6.96 adds four exact pins: the wrappers and solutions for `AlgebraicCurve.genusFF_le_of_constantFieldExtension_of_isAlgClosed` and `AlgebraicCurve.le_genusFF_of_constantFieldExtension_of_isAlgClosed`. Both theorems assume algebraically closed constant fields `K` and `K'`, function fields `F/K` and `F'/K'` with finite transcendental generators, compatible scalar towers, curve structures over the corresponding constants, and `IntermediateField.adjoin K' (range (algebraMap F F')) = ⊤`. The pair yields equality of the function-field genera.

Both solutions first identify the constants of each function field with its base constant field: a nonzero function in the zero-th Riemann–Roch space has nonnegative order at every place; the principal-divisor degree formula and degree-one residue places force every order to vanish; the all-places-zero criterion then identifies it as a base constant. They next obtain the Riemann–Roch genus/index package. For the `genusFF_le` direction, they transport a divisor with zero index of speciality from `F` to `F'`, prove place-lift injectivity and degree preservation, and use the constant-extension `ell` mapDomain identity to compare dimensions. For the reverse inequality, they choose a Stichtenoth genus divisor `D₀` downstairs with zero index, transport it, preserve its degree and `ell` dimension, and apply the nonnegative index-of-speciality bound upstairs. These are two directions of a genus comparison and do not by themselves close all constant-field or Frobenius obligations.

The two solution headers reveal six further unpinned theorem imports: place lifting across constant-field extensions; `ell`/mapDomain invariance; existence of a transported divisor with zero index of speciality; the genus-reached index-zero criterion; degree one of finite residue places over algebraically closed constants; and finite dimensionality of Riemann–Roch spaces. They are the next recursive source-audit frontier. Source-text scanning found no `sorry`, `admit` or local `axiom` tokens in these two wrapper/solution pairs. No external Lean compilation or replay is claimed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 genus comparison and divisor support under constant-field extension (§6.97)

Section 6.97 adds seven theorem-wrapper/solution pairs (14 exact pins). The first two prove the inequalities needed for `genusFF K F = genusFF K' F'` when the constant fields are algebraically closed, both function fields are finite over rational subfields generated by transcendental elements, both satisfy `IsCurveOver`, the scalar towers are compatible, and the upper field is generated over `K'` by the image of `F`.

The `genusFF_le` direction transports a divisor with zero index of speciality from the lower curve and preserves its degree and `ell` dimension under mapDomain. The reverse direction chooses a Stichtenoth genus divisor, derives a genus-reached single-place multiple, transports it, preserves degree and `ell`, then applies the nonnegative index-of-speciality bound upstairs. Supporting pairs supply the unique place lift and valuation compatibility, Riemann–Roch dimension invariance, the index-zero transported divisor, the genus-reached index-zero criterion, degree-one finite residue places, finite-dimensionality of general L-spaces, and the Stichtenoth single-place helper.

The seven newly pinned solution headers expose six further unpinned theorem wrappers: constant-field linear independence; separable valuation extension; finite-dimensional separable adjunction; the algebraically closed constant-field span criterion; L-space mapDomain span inclusion; and the index-zero multiple-of-single-place criterion. Exact wrapper paths and upstream blob SHAs are recorded in `docs/NEXT_SESSION.md`. Their paired solutions and recursive dependencies remain open. A source-text scan found no `sorry`, `admit` or local `axiom` tokens in the seven newly pinned wrapper/solution pairs. This is not a Lean build of the external project. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 constant-field linear independence, place lifting and Riemann–Roch support (§6.98)

Section 6.98 adds seven theorem-wrapper/solution pairs (14 exact pins) closing the six previously missing theorem imports in the genus comparison support, plus the omega-space finite-dimensionality theorem required by the zero-index single-place branch.

The linear-independence theorem preserves a K-linearly independent family in F after mapping it into F' over algebraically closed constants, under the finite function-field generator and generation hypotheses. The valuation-subring theorem constructs a place on F by pulling back a valuation subring on F' along a ring homomorphism, assuming the constant field maps into the valuation ring and some image of F does not. The separable-adjunction theorem chooses a transcendental generator of the upper function field for which the finite extension is separable. The span theorem uses the trace-dual basis criterion; the L-space inclusion theorem then shows that a sum of constant-field coefficients times mapped lower functions lying in the upper Riemann–Roch space forces every lower coefficient into the lower L-space. The single-place theorem uses genus reached to find a multiple of one place with zero index of speciality; omega-space finite-dimensionality supplies the finite-dimensionality input in that argument.

The newly pinned L-space proof exposes one further direct theorem import, `mem_riemannRochSpace_of_sum_basis_smul_algebraMap_mem_mapDomain`. Its solution in turn imports `Place.ord_sum_algebraMap_mul_le_ord_of_linearIndependent_of_constantFieldExtension`; the latter's remaining direct custom imports are already pinned. These are the next two source-review steps. Source scanning of the seven new wrapper/solution pairs found no `sorry`, `admit` or local `axiom` tokens. This is not an external Lean replay; S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Riemann–Roch coefficient recovery and valuation-sum support (§6.99)

Section 6.99 adds two theorem/solution pairs (4 exact pins) found by recursively inspecting the §6.98 L-space mapDomain proof. The coefficient-recovery theorem shows that if a finite algebraMap-weighted combination lies in the upper L-space and its constant coefficients are linearly independent, then each lower-field coefficient belongs to the lower L-space. Its proof uses the valuation-order/nonvanishing estimate for the weighted sum. That second helper proves the sum is nonzero and its order at a lifted place is bounded by the order of each supported coefficient; its other custom place-order imports were already pinned.

The two pairs were opened at the pinned upstream commit. The combined §§6.98–6.99 source scan covers the nine recursively selected wrapper/solution pairs (3,794 lines) and found no `sorry`, `admit` or local `axiom` declarations. The selected direct custom theorem imports now resolve to this set or earlier pins. This is source-level direct-import closure only, not an external Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**; deeper constant-field reduction, Frobenius/decomposition, abq, Hartogs/fppf, wider Mathlib, literature comparison and external replay remain open.


## S5 period-lattice quotient and torsion-cardinality dependencies (§6.100)

Section 6.100 pins fifteen theorem/solution pairs (30 exact source entries) plus the previously missing `PoleDivisorPackage` definition (one entry). The selected source path follows the torsion-cardinality theorem through the JZero-to-Pic0 comparison, the Pic0-to-dual-cusp-form quotient by the period lattice, the integral basis/spanning theorem for that lattice and the generic quotient-torsion count. The JZero/Pic0 map consumes finite constant-field divisor torsion descent and eight immediate Place/Riemann–Roch/constant-field helpers; their selected direct theorem imports resolve to this new set or prior pins.

The fifteen theorem/solution pairs comprise 6,552 source lines. A source scan found no `sorry`, `admit` or local `axiom` declarations; the 102-line PoleDivisorPackage definition was source-inspected as well. This is direct-import source auditing, not a Lean build or the external Lean 4.33.1 replay. The next frontier is finite scheme-kernel section counts and special-fibre finiteness/flatness, followed by reduction/supersingular-place and Frobenius/decomposition descendants. The separate geometric abq-fibre/degeneracy and remaining S5 gates remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Henselian finite-part idempotent decomposition (§6.101)

Section 6.101 adds one theorem/solution pair (two exact pins) used by the Henselian decomposition of a quasi-finite finite-type scheme into its finite open-and-closed part and a complementary open part avoiding the closed point. The 241-line solution constructs an idempotent whose quotient is finite by using the already pinned unique idempotent-lift theorem modulo a finite quotient. That helper's direct étale-lifting input is already pinned.

The related finite-part Hopf-algebra construction, its global-sections Hopf algebra, the relative-group-law scheme-kernel/torsion-subset representation, and the closed-point uniqueness result were source-inspected; their direct custom theorem/definition imports are already present in the registry. No redundant pairs were added. The new pair's 254 source lines contain no `sorry`, `admit` or local `axiom` declarations. This closes the selected direct-import boundary only, not the deeper Henselian/smooth lifting or full special-fibre finite-flat geometry. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 regular-local depth and patching-system type dependency (§6.102)

Section 6.102 adds one definition pin: `Definitions/Def_Patching_SystemTypes.lean` (59 lines). It is directly imported by the already-pinned theorem wrapper and solution for `IsRegularLocalRing.depth_self_eq_ringKrullDim`; the source definition supplies `Module.depth` together with adic-topology, topologically-finitely-generated and patching-system/rank-boundedness predicates. Its own direct imports are Mathlib modules only.

The associated-prime existence, normal-localization, depth-equals-Krull-dimension and selected DVR theorem/solution pairs were checked against the immutable upstream snapshot. Their exact wrapper/solution SHAs match the registry, and their observed direct custom theorem imports are pinned after this definition is added. The selected standard-smooth/Henselian pairs were likewise checked; no additional direct custom import was missing. The radical-colon-to-exact-colon argument, determinant trick, broader DVR/regular-local transitive dependencies and full upstream Lean 4.33.1 replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 radical-colon, determinant-trick and DVR criterion support (§6.103)

The associated-prime-to-DVR proof is already present in the pinned source pair `IsIntegrallyClosed.isDiscreteValuationRing_of_maximalIdeal_mem_associatedPrimes` (wrapper SHA `c419488707a6fbff44a7a9605c832d601bc64bd3`, solution SHA `40e32661590d0a06217a26f5cb4d7085b9343a4a`). Its solution contains the local lemma `exists_maximalIdeal_eq_colon_of_eq_radical_colon`: from `maximalIdeal = radical (I.colon {y})`, Noetherianity gives a power containment; taking the least exponent and an element in the preceding power but outside the colon constructs `y' = s*y` with `maximalIdeal = I.colon {y'}`. Thus the radical-to-exact-colon reduction was present in the already pinned solution and did not require a new FLT theorem wrapper.

The exact-colon-to-DVR proof has two substantive branches. If one coefficient witness escapes the maximal ideal, it is a unit and yields a principal maximal ideal. Otherwise the fraction-field quotient `y/x` preserves the nonzero finitely generated image of the maximal ideal; the solution applies Mathlib's `isIntegral_of_smul_mem_submodule` and then integral closedness to derive the contradiction. The principal-maximal-ideal case uses `IsDiscreteValuationRing.TFAE`.

Section 6.103 adds two Mathlib file pins at the external project's exact Mathlib revision `db584cd6d46c92f209a44c0f1c829460d327499d`: `Mathlib/RingTheory/IntegralClosure/Algebra/Basic.lean` (blob `18d7ea9e81a6550d1fce6cf7d1981be31ad60e99`), containing the invariant-finite-submodule integrality theorem, and `Mathlib/RingTheory/DiscreteValuationRing/TFAE.lean` (blob `dc8da4b5591c2126eb7b18f4f9cfb7bd0a15ba64`), containing the DVR equivalence used by the solution. The separate 90-line localization solution imports only the already-pinned associated-prime/DVR theorem as a direct custom theorem dependency. These source files and proof bodies were inspected; no external Lean replay is claimed. Broader DVR-localization and Mathlib transitive foundations remain open.


## S5 polynomial Henselian regular-local criterion and direct dependencies (§6.104)

Section 6.104 pins six theorem/solution pairs (twelve exact source entries) for the selected polynomial regular-local criterion over a Henselian DVR and its recursively exposed direct theorem imports.

The root theorem assumes a Henselian DVR A with a generator ϖ of its maximal ideal, a local domain S, a polynomial algebra map φ : A[X] →+* S that is formally smooth, formally unramified and essentially of finite type, and a residue map χ₀ : S →+* ResidueField A with prescribed kernel, agreement with the residue map on constants and χ₀(φ(X)) = 0. It concludes that S is regular local, has Krull dimension at most two, has maximal ideal generated by φ(C ϖ) and φ(X), and that φ(C ϖ) is prime.

The five support pairs are: (i) the unique Henselian section and kernel-span theorem for a polynomial coordinate; (ii) the regular-local quotient criterion under a split map from a DVR; (iii) the dimension-at-most-one regular-local domain and integral-closedness theorem; (iv) transfer of Henselianity to a finite local algebra; and (v) the regular-local quotient criterion for an element outside the square of the maximal ideal and every minimal prime. The solution headers import only these five new pairs plus three previously pinned wrappers: smooth-point Hensel lifting, regular-local domain, and complete orthogonal idempotents. No new unpinned direct custom theorem or definition import was found.

The twelve source files comprise 1,259 lines. A source scan found no sorry, admit or local axiom declarations in these wrappers and solutions. This closes the selected direct source-import boundary only. It does not establish the general standard-smooth presentation theorem, all Henselian polynomial-lifting cases, the transitive Mathlib graph, or an external Lean 4.33.1 replay. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 Neron chart-overlap, inertia and smooth-stalk dependencies (§6.105)

Section 6.105 adds six complete theorem/solution pairs plus one solution file for an already-pinned wrapper (thirteen exact source entries) beneath the already pinned Neron-glue, overlap closed-immersion and unique chart-index interfaces.

The new pairs cover: (i) construction of the DVR subring of the algebraic closure fixed by the inertia subgroup, with the equivalence between membership and invariance; (ii–iii) both directions between inertia action and valuation of residue differences; (iv) construction of the maximal ideal in the ring of integers of a finite Galois subextension, including the map of inertia subgroups; (v) domain and integral-closedness of prime localizations of smooth algebras over a UFD; and (vi) domain and integral-closedness of prime localizations of etale algebras over an integrally closed domain. The additional solution file completes the already-pinned section-lifting wrapper that lifts a compatible map from a local Spec-stalk.

The seven complete source entries have no sorry, admit or local axiom declarations, and the selected solution headers have no unpinned direct custom theorem or definition imports. The section-lifting solution imports only the already-pinned closed-range section criterion. This closes the selected direct custom-import boundary only. Deeper Mathlib scheme-gluing and pullback infrastructure, the full relative-group-law correction/overlap closed-immersion graph, and the original Jacobian chart model/Hecke-monodromy construction remain open. No external Lean 4.33.1 replay is claimed. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 affine Hartogs extension and rational-map codimension-one specialization (§6.106)

Section 6.106 closes the selected affine Hartogs/sheaf-local-extension source path without adding duplicate pins. The following exact source entries are already present in the external FLT registry at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`:

| External source file | Blob SHA | Role |
|---|---|---|
| `Theorems/Thm_AlgebraicGeometry_existsUnique_extension_to_affine_of_isIntegrallyClosed_stalk.lean` | `b253c79eda96b37638caad76891e3cf1f9bd60e3` | Hartogs extension theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_existsUnique_extension_to_affine_of_isIntegrallyClosed_stalk.lean` | `2ac51fa5c34ca853af8b25388f864821fa9e22b5` | 423-line Hartogs proof and affine/sheaf gluing implementation |
| `Theorems/Thm_AlgebraicGeometry_Scheme_RationalMap_exists_specializes_ringKrullDim_le_one_of_not_mem_domain.lean` | `f4ae625b11f65166a00755fc95d2d8753f1013d5` | Rational-map specialization theorem wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_RationalMap_exists_specializes_ringKrullDim_le_one_of_not_mem_domain.lean` | `1e640fdabcfd54f48294737290d88e25b2004b56` | 160-line rational-map specialization proof |
| `Theorems/Thm_IsIntegrallyClosed_exists_algebraMap_eq_of_forall_height_eq_one.lean` | `8b6d9cd0773b952038c7a7213fcf03f57311ad70` | Height-one fraction-field criterion wrapper |
| `P2M/Sol/S_IsIntegrallyClosed_exists_algebraMap_eq_of_forall_height_eq_one.lean` | `8a2687dd8a2e526bc9de622273a8e3c8e030ab21` | Denominator/associated-prime proof of the height-one criterion |

The Hartogs contract assumes an integral locally Noetherian source with integrally closed domain stalks, an affine target, and an open subset containing every point whose stalk has Krull dimension at most one. It proves a unique extension of a morphism from that open. The 423-line solution implements the affine-ring argument using height-one primes and integral closure, proves the relevant section ring integrally closed by localization, constructs integral affine neighbourhoods, and glues the unique local extensions. Compatibility on affine overlaps is established on a nonempty dense open and then by dominance; the global morphism is assembled with `Scheme.Cover.glueMorphisms`.

The rational-map theorem is the contrapositive application: for a point outside the domain of a rational map to an affine target, it constructs a specialization still outside the domain whose stalk has Krull dimension at most one. Its only direct custom theorem import is the Hartogs extension wrapper. The Hartogs solution's only direct custom theorem import is the already-pinned `IsIntegrallyClosed.exists_algebraMap_eq_of_forall_height_eq_one`; the solution for that criterion imports the already-pinned associated-prime height-one theorem. Thus the selected Hartogs/rational-map direct custom import graph is closed at the inspected boundary, with no new pins required. Source scans found no `sorry`, `admit` or local `axiom` declarations in the checked proof files.

This is source-level proof inspection, not an external Lean 4.33.1 replay and not a claim that all Mathlib Noetherian, normality, associated-prime or height-one foundations have been independently closed. Those deeper transitive foundations remain within the separate external replay/Mathlib acceptance gate. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 generic-graph image, birational DVR-stalk and fromSpecStalk chart extension (§6.107)

Section 6.107 adds ten theorem/solution pairs (twenty exact pins) and one definition pin for the selected generic-graph/stalk/chart-extension dependency path.

The theorem pairs cover: (i) the stalk-map isomorphism from the scheme-theoretic image into a pullback; (ii) a chart-neighbourhood extension theorem at a closed-fibre point caught by index-one points; (iii) equality of scheme morphisms from generic-point composites on a local Spec stalk; (iv) the index-one stalk extension criterion under smoothness and specialization; (v) the closed-range obstruction under integrality when no local extension exists; (vi) neighbourhood extension from an isomorphism on the stalk of an image inclusion; (vii) the generic-fibre open-immersion/range characterization; (viii) constructible-image closure under specialization; (ix) the general closed-range obstruction for two generic-fibre charts; and (x) the constructible specialization-membership lemma. The `WeakNeronModel` definition packages the model structure consumed by the chart and index-one proofs.

The recursively inspected direct import graph closes inside these ten pairs plus previously pinned `fromSpecStalk`, generic-point stalk-image, smooth-DVR-stalk, irreducible-component, open-immersion and Neron endomorphism-extension sources. The topology helper has a self-contained Boolean-sublattice induction solution. Across the ten solution files and one definition, no `sorry`, `admit` or local `axiom` declaration was found; the selected theorem/definition imports resolve to this section or earlier pins. This is source-level direct-import closure, not an external Lean 4.33.1 replay.

This closes the selected generic-graph/stalk/fromSpecStalk source boundary. The broader relative-group-law correction, open-overlap chart gluing, Jacobian chart model, regular-local/Cohen–Macaulay depth, fppf descent, and remaining Mathlib scheme-theoretic transitive foundations remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 relative-group-law closed range, image and closed immersion (§6.108)

Section 6.108 adds four theorem/solution pairs (eight exact pins) beneath the existing relative-group-law correction isomorphism and chart-gluing path.

The closed-range theorem assumes an algebraically closed field, locally finite type and quasi-compact source/target group schemes, and compatibility of the morphism with relative multiplication after arbitrary base change. It concludes the underlying range is closed. The closed-immersion theorem adds reducedness of the source and monicity of the compatible homomorphism. Its proof uses the closed-range theorem, constructs a relative group law on the scheme-theoretic image of a flat quasi-compact homomorphism, and invokes a nonempty open subset over which the preimage morphism is flat. The induced-image theorem assumes flatness of the source map and image inclusion and transports the multiplication law (and commutativity, when present) to the scheme-theoretic image. The flat-preimage theorem assumes a locally Noetherian reduced nonempty base and a locally finite type quasi-compact morphism; its generic-flatness proof reduces to the already-pinned `Module.Flat.exists_ne_zero_flat_localization_tensorProduct` theorem.

All four solution files have exact upstream SHA matches. Their direct theorem imports resolve to this section or existing pins; no additional unpinned custom theorem or definition import was found. Source scans found no `sorry`, `admit` or local `axiom` declaration. This closes only the selected group-image/closed-range/closed-immersion direct-import layer. The full relative-group-law correction/cocycle identities, overlap chart comparison and gluing theorem remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Cohen–Macaulay quotient-height and regular-local depth chain (§6.109)

Section 6.109 adds five theorem/solution pairs (ten exact source pins) beneath the diagonal-difference extension and its Cohen–Macaulay dimension argument.

The pairs establish: (i) the local Noetherian dimension identity `dim(R/(x)) + 1 = dim(R)` when `x` lies in the maximal ideal and avoids every minimal prime; (ii) the bound `depth_R(M) ≤ dim(R/p)` when `p` is an associated prime of a finite module; (iii) the one-step depth identity for quotienting a finite module by a regular element of the maximal ideal; (iv) invariance of module depth when a module over a local quotient is viewed as a module over the original local ring; and (v) the corresponding one-step prime-ideal height drop under quotient by an element outside all minimal primes below that prime.

The selected Cohen–Macaulay quotient-height solution imports the three Module depth pairs, the Ideal height pair, and the already-pinned `Patching_CohenMacaulayOfDim` definition. The Ideal height solution imports the newly pinned local dimension-drop theorem. The three Module depth solutions import only the already-pinned `Patching_SystemTypes` definition, with their remaining proof infrastructure supplied by Mathlib. Their direct custom theorem/definition imports are now represented in the pin registry and S5 source paths. The ten files comprise 5,558 source lines; source scans found no `sorry`, `admit` or local `axiom` declaration.

This closes the selected Cohen–Macaulay/depth/height direct-import boundary used by diagonal-difference extension. It does not close the fppf kernel-pair descent, saturated-open quotient/action proof graph, general Cohen–Macaulay transitive Mathlib foundations, or the external Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 fppf action quotient and kernel-pair source chain (§6.110)

Section 6.110 adds 38 theorem/solution pairs (76 exact pins) and the `RelativeGroupLawAction` definition (one pin) for the selected FPPF quotient of a closed-subgroup action.

The source chain covers: (i) saturated open quotient slices from the action-slice relation; (ii) the finite-locally-free étale slice relation and its affine quotient; (iii) the action-shear isomorphism and equivalence relation; (iv) existence of local saturated quotient opens around every point; (v) gluing those local quotients into a global scheme quotient; and (vi) the global map `q` whose kernel pair is the action pullback and which is a coequalizer. The recursively exposed helpers cover flatness under affine/faithfully-flat composition, descent of local Noetherianity and finite presentation, affine neighbourhoods for finite maps, finite-locally-free equalizer/pushout rings, étale/formally-unramified stalk maps, finite restrictions of locally quasi-finite maps, Kähler-differential bases for smooth stalks, maximal-ideal comparisons under pullback, and the relative-group-law germ correction.

All 38 theorem/solution pairs and the one definition have exact source blobs at the pinned external commit. The selected solution headers were recursively inspected; every direct custom theorem/definition import resolves inside this section or the pre-existing source registry. Across the deduplicated source set (77 files, approximately 12,777 lines), no `sorry`, `admit` or local `axiom` declaration was found. This closes the selected fppf action/kernel-pair quotient source graph at the direct-import boundary. It does not close general fppf sheaf descent for other actions, all Mathlib transitive foundations, or the external Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 small-fppf representable and commutative relative-group-law section sheaves (§6.111)

Section 6.111 adds the small-fppf site/cohomology definition and two theorem/solution pairs (five exact source pins).

The definition FppfSiteCohomology imports Mathlib's fpqc/étale/small-site, finite-presentation/flatness morphism properties and sheaf cohomology infrastructure; it defines the scheme fppf precoverage/topology and the small fppf topology on a base scheme. The theorem Scheme.isSheaf_smallFppfTopology_forget_op_comp_yoneda_obj proves the represented presheaf obtained from the forgetful functor on the small fppf site is a sheaf. The relative-group-law theorem, under the explicit commutativity hypothesis, constructs an abelian-group-valued sheaf on the small fppf site of Spec R; its sections over each fppf object are equivalent to SchemeHomOver sections of the relative group law, compatibly with multiplication, restriction maps and natural-number multiples.

The relative-group-law solution imports only the already-pinned kernel definition and the representable-Yoneda sheaf theorem/solution, in addition to the newly pinned site definition. The representable sheaf solution imports only the site definition. The selected direct custom theorem/definition imports are closed. This source slice does not prove sheaf descent for noncommutative relative group laws or arbitrary fppf sheaves, nor the broader Amitsur/cocycle and module descent branches. No external Lean replay is claimed. S5 remains PARTIALLY_SOURCE_AUDITED.


## S5 fppf Amitsur-triviality and section-existence chain (§6.112)

Section 6.112 adds five theorem/solution pairs (ten exact pins) and five support definitions (five pins) for the selected section-existence theorem from an Amitsur-trivial fppf sheaf sequence.

The root theorem assumes fppf abelian sheaves F and E, a short-exact complex F → E → constant ℤ, and a predicate requiring every Amitsur 1-cocycle over a faithfully-flat finite-presentation ℤ-algebra to be an Amitsur coboundary. It constructs a morphism from the constant ℤ sheaf that splits the second map. Its proof uses finite fppf-cover refinement by affine Spec maps, finite-product bijectivity for fppf sheaves, the product-Spec singleton precoverage lemma, unique descent along a faithfully-flat Amitsur equalizer, and a local unit-section extension lemma.

The supporting definitions are `FppfAmitsurTrivial`, `FppfKummerProp17`, `DescentCofaces`, `FppfCohomologyLES` and `FppfGmRepresentable`. The `FppfAmitsurTrivial` definition imports only the tensor coface definition; `FppfKummerProp17` imports only the fppf cohomology LES and Gm representability definitions; the Spec Z unit-section helper imports the Kummer definition; and the root theorem/solution's other direct imports are the five new helper pairs and the Amitsur/Kummer definitions. No further unpinned direct custom theorem/definition import remains in the selected source chain.

This closes the selected Amitsur-triviality section-existence source path only. It does not prove that the Amitsur-triviality hypothesis holds for an arbitrary fppf sheaf, nor does it close the general faithfully-flat module/line-bundle cocycle descent branch or other quotient actions. No external Lean 4.33.1 replay is claimed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 faithfully-flat DescentCofaces cocycle/coboundary source path (§6.113)

Section 6.113 adds ten theorem/solution pairs (20 exact upstream pins) beneath `Algebra.DescentCofaces.exists_finite_flat_unramified_nonempty_ringHom_iff_isCoboundary`. The root statement assumes p ≠ 0, faithful flatness of A over ℤ, and the explicit additive coface-cocycle identity for a locally constant ZMod p-valued function on `PrimeSpectrum (R₂ ℤ A)`. It produces a finite, flat, formally unramified ℤ-algebra B and relates the existence of a ring map B → ℤ to the cocycle being a coboundary on `PrimeSpectrum A`.

Four PrimeSpectrum pairs establish the locally-constant/idempotent fibre correspondences, the additive coface convolution identity and the subtraction criterion. Two Module.FaithfullyFlat pairs build the equalizer submodule and reconstruct its complete orthogonal idempotents. Their support graph includes the descent-datum equalizer-locus base-change theorem, the formally-unramified integer-point theorem and the NumberField rank-one criterion. The pre-existing `Def_Algebra_DescentCofaces` definition is reused. All selected wrappers and solutions have exact source-blob SHA matches; all ten solution bodies were inspected and no `sorry`, `admit` or local `axiom` declaration was found.

This is source-level import closure only. It does not close the larger geometric `exists_descent_of_faithfullyFlat_of_cocycle` consumer, the module/line-bundle/Picard descent branch, general fppf sheaf descent, relative-group-law open-overlap/cocycle gluing, deeper Mathlib transitive foundations or the external Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 geometric faithfully-flat descent tensor support (§6.114)

Section 6.114 pins three theorem/solution pairs (six exact blobs) directly imported by the solution of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`: the faithfully-flat graded tensor equalizer under a cocycle; the tensor descent-datum comparison identity obtained from pure tensors; and the graded-algebra tensor-product lift from componentwise base-change. The equalizer solution's only custom theorem import is the equalizer-locus base-change theorem pinned in §6.113; the other two selected solutions have no direct custom theorem/definition imports. All three solution bodies were inspected at the pinned upstream commit; no `sorry`, `admit` or local `axiom` declaration was found.

This is a partial dependency slice only. The geometric root solution still has twelve other direct theorem imports and three unpinned custom definitions. Its section-ring/Proj construction, invertible-module/Picard dependencies, deeper transitive imports and external Lean 4.33.1 replay remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 geometric faithfully-flat descent graded-subalgebra and irrelevant-ideal support (§6.115)

Section 6.115 pins two theorem/solution pairs (four exact blobs) directly imported by the solution of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`. The graded-subalgebra theorem reconstructs the grading and componentwise base-change from the tensor-equalizer bijection and homogeneous decomposition closure. The homogeneous-ideal theorem proves the target irrelevant ideal is contained in the image of the source irrelevant ideal under positive-degree span-generation hypotheses. Both solution files have no additional direct custom theorem/definition imports and no unsafe declaration tokens.

This does not close the geometric root solution: ten direct theorem imports and three custom definitions remain unpinned, including its section-ring/Proj and invertible-module/RelativePicard support. No external Lean 4.33.1 replay is claimed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 geometric descent Proj pullback and homogeneous-localization support (§6.116)

Section 6.116 pins two theorem/solution pairs (four exact blobs) for the Proj-map pullback square used by the geometric faithfully-flat cocycle-descent solution and its homogeneous-localization pushout helper. The Proj theorem assumes componentwise graded base-change and the irrelevant-ideal image inclusion; its proof's only custom theorem import is the homogeneous-localization pushout lemma. The homogeneous-localization proof is direct-import self-contained. All selected solutions were inspected at the pinned upstream commit; no `sorry`, `admit` or local `axiom` declaration was found.

The root geometric descent solution remains open with nine other direct theorem imports and three custom definitions; no external Lean 4.33.1 replay is claimed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 module ProjPresentation base-change support (§6.117)

Section 6.117 pins five exact source blobs: the ProjPresentation definition, its base-change theorem/solution, and the section-action pullback theorem/solution. The definition's only custom definition import is the already pinned ProjSpace definition. The ProjPresentation solution reuses the two already pinned ProjSpace map/pullback theorem pairs and the selected section-action helper. The helper proof has no direct custom theorem/definition imports; no unsafe declaration tokens were found in the inspected selected proof.

This closes one direct root theorem dependency only. Eight other direct theorem imports and two custom definitions remain in the geometric faithfully-flat root solution; its broader section-ring/Proj and invertible-module/RelativePicard graph and external Lean 4.33.1 replay remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 GradedOAlgebra canonical-map Proj composition support (§6.118)

Section 6.118 pins 16 exact source blobs closing the complete selected dependency graph for `AlgebraicGeometry.GradedOAlgebra.IsCanonicalToProj_comp_map_eq_comp`: four intermediate theorem/solution pairs, the `Proj.basicOpen_mul_eq_basicOpen_awayToSection` pair, and four GradedOAlgebra/module V2 definitions. The lower module/sheaf definitions imported by the V2 definitions were already pinned. The selected Proj composition solutions were inspected at the exact upstream snapshot and contain no `sorry`, `admit` or local `axiom` declarations.

This closes one direct import of the geometric faithfully-flat root theorem, not the root theorem itself. Seven other root theorem imports remain; all four custom definitions used by that root are now pinned. Its remaining section-ring/Proj and invertible-module/RelativePicard dependencies and external Lean 4.33.1 replay remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 section-ring pullback and invertible-module support (§6.119)

Section 6.119 pins 20 theorem/solution pairs and two definitions (42 new blobs) for the symmetric `includeLeft` and `includeRight` section-ring algebra-hom lifts used directly by the geometric faithfully-flat descent proof. Shared support closes section-ring evaluation/pullback, flat componentwise base-change, tensor-power pullback/section/unit/scalar bridges, invertible-module tensor-section equivalence, compatible-map equality, affine-open preimage/pushout, separated affine-open intersections, locally-trivial O-module quasi-coherence/localization, and monoidal invertible-module tensor/tensor-power. Two previously pinned helper pairs—pullback frame-on and locally-trivial basic-open localization—are reused, as are lower Cech/module/Proj/RelativePicard/ExteriorPower/ModulesDet dependencies. The custom imports of all new solution bodies were scanned and resolve to the new pins or pre-existing registry. The selected new proof bodies contain no `sorry`, `admit` or local `axiom` token.

This closes two direct theorem imports of the geometric root only. Five other direct theorem imports remain; the root wrapper/solution and external Lean 4.33.1 replay are not yet closed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 section-ring construction and FrameOn/tensor-section support (§6.120)

Section 6.120 pins eight theorem/solution pairs (16 exact source blobs) for the direct `GradedOAlgebra.exists_isSectionRing` dependency of the geometric faithfully-flat descent solution. The source graph covers invertible-module FrameOn monoidality, tensor-power and tensor-section FrameOn criteria, tensor-power addition, right-unitor and associator on tensor sections, and sheafify multiplication on sections. The associator proof reuses the sheafify helper and the existing tensorHom theorem/solution pair. Remaining lower module/sheaf definitions and inverse-image monoidal support were already pinned. All eight selected solution bodies were inspected and contain no `sorry`, `admit` or local `axiom` declaration.

Four direct theorem imports remain in the geometric root; the root wrapper/solution itself and external Lean 4.33.1 replay are not yet closed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 canonical-to-Proj construction and isomorphism support (§6.121)

Section 6.121 pins fifteen theorem/solution pairs (30 exact blobs) for the canonical-to-Proj construction and isomorphism branches. The selected support proves the section-ring closed-immersion/frame-generation bridge, scalar-power identities, frame/unit criteria, global-section Proj map behaviour, basic-open hom ext/preimage, local restriction isomorphism, universal closedness and dense range. The transitive source imports reuse the previously pinned GradedOAlgebra/Proj definitions, §6.118 basic-open multiplication, §6.120 FrameOn tensor-sections and §6.119 compatible module-map equality. All selected solution bodies were checked; no `sorry`, `admit` or local `axiom` token was found.

Two direct theorem imports remain in the geometric root: invertible-module cocycle pullback and section-ring cocycle symmetry. The root wrapper/solution and external Lean 4.33.1 replay are not yet closed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 invertible-module cocycle pullback support (§6.122)

Section 6.122 pins fifteen theorem/solution pairs (30 exact blobs) for invertible-module cocycle pullback under a pullback square. The supporting graph closes the affine faithfully-flat descent-data isomorphism, tensor-product pushout, cocycle descent-data object equality, generic pseudofunctor stack descent, open-cover stack and descent-data map criteria, tilde pullback/Spec compatibility, faithful-flat cocycle equalizer, projective rank-one tilde invertibility and the flat-surjective unit map. Already pinned Neron carrier, RelativePicard, TildePullback, DescentCofaces and rank-one/section helpers are reused. All selected proof bodies were inspected; no `sorry`, `admit` or local `axiom` declaration was found.

This closes one direct theorem import of the geometric root. Only section-ring cocycle symmetry remains among its direct theorem imports; the root wrapper/solution and external Lean replay are still open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 section-ring cocycle symmetry and tensor-product comparison support (§6.123)

Section 6.123 adds fourteen theorem/solution pairs and three supporting definitions (31 exact source pins) for the remaining direct theorem import `GradedOAlgebra.IsSectionRing.cocycle_trans_symm_of_cocycle` of the geometric faithfully-flat descent consumer. The audited chain includes the tensor-product cocycle comparison identity; the graded section-ring tensor-product lift; equality and composition criteria for graded algebra maps from section-evaluation pullback identities; pullback-module isomorphism cocycle composition; and the tensor-power, tensor-unit and unit-section coherence needed by those comparisons. The supporting definitions are the V2 ideal-sheaf module and section-zero scheme layers; their direct definition imports resolve to existing pins.

All 31 source blobs match the exact upstream snapshot. The selected theorem wrappers and proof bodies were inspected for direct custom imports; the imported V2 module/sheaf, ProjPresentation, RelativePicard and lower tensor/pullback helpers resolve to this section or existing registry entries. Source scans of the selected new files found no `sorry`, `admit` or local `axiom` declarations. This is source-import auditing, not a Lean build or independent kernel replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 geometric faithfully-flat descent root wrapper and proof (§6.124)

Section 6.124 adds the theorem wrapper and solution (two exact source pins) for `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`. The root solution directly imports the section-ring, Proj, tensor-equalizer, graded-base-change, module-ProjPresentation, invertible-module cocycle, descent-datum and section-ring pullback support audited in §§6.113–6.123. After adding this root pair, all direct custom theorem and definition imports in the selected root wrapper/solution resolve to exact entries in the immutable source registry. The root proof body contains no `sorry`, `admit` or local `axiom` token.

This closes the selected geometric root's direct source-import boundary; it does not establish the general fppf descent hypotheses, all transitive Mathlib foundations, the other open S5 branches, or the upstream Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Néron chart cocycle and relative-group-law gluing body audit (§6.125)

Section 6.125 reviews the already-pinned wrapper/proof pair for `ModularCurve.JZeroNeronObjectAtP.exists_neronGlue` and the already-pinned helper pair `GoodReductionJacobian.RelativeGroupLaw.exists_relativeGroupLaw_glued_charts_mul_eq` at the immutable upstream snapshot `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`.

| Source file | Exact upstream blob SHA | Review |
|---|---|---|
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_neronGlue.lean` | `2fa721bbfb8413f8b57b11b041e5a8b4d2553435` | Theorem wrapper and stated output contract |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_neronGlue.lean` | `0579263062e7b558bffc71176d50e94362623596` | 919-line construction and proof |
| `Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_glued_charts_mul_eq.lean` | `0ff92d5b3a97a800e24dc08c50a15fe9b8b30c64` | Relative-group-law gluing theorem wrapper |
| `P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_glued_charts_mul_eq.lean` | `04ea7891f77f709cab10709ad754cf437872e753` | 926-line chart-overlap, gluing and group-axiom proof |

The Néron-glue wrapper/solution pair imports 19 unique custom modules; every imported `Definitions.*`, `Theorems.*` and `P2M.Util` path is present in the immutable source registry at the exact source snapshot. The two group-law glue files and their direct custom imports are likewise already pinned. No new source pins were required. A source-text scan of both wrappers and both proof bodies found no `sorry`, `admit`, `axiom` or `unsafe` token. This is a source inspection, not a Lean build or external kernel replay.

The Néron-glue proof constructs the chart data rather than assuming the full transition cocycle. It chooses normalized representatives `y' φ` of component-group classes, obtains the generic-fibre points `y φ` through the inertia-invariant/generic-fibre bijection, and forms the correction defect `v φ ψ = y' φ + y' ψ - y' (φ + ψ)`. Its component is zero, so the prescribed lifting criterion supplies integral correction sections `c φ ψ`; the proof establishes the generic-fibre correction identity and `c 0 0 = 1`. It then defines the generic-fibre translation element `d φ ψ = y φ * (y ψ)⁻¹`, constructs the transition isomorphisms `t φ ψ`, and proves identity and composition laws for those transitions from the group law and the defect identity. The scheme-gluing theorem is applied only after these transition-cocycle equalities are proved.

The resulting chart cover is used to derive the pairwise chart-overlap condition. Separatedness is then proved via the diagonal/map-description criterion: for distinct indices, a hypothetical extension of the translation element to the integral model would force the component-group indices to coincide, contradicting their inequality. The proof next obtains the chartwise relative group law from the separate audited theorem: multiplication is glued over the pairwise chart cover after a generic-fibre overlap comparison; inverse maps are glued over the single-chart cover; associativity, commutativity, both unit laws and inverse cancellation are checked on the generic fibre in chart zero and extended using generic-fibre restriction injectivity for flat sources and separated target. Finally, the component-group map is characterized using the local-hom condition on the place map and the fact that distinct chart overlaps avoid the closed point.

**Evidence boundary.** This closes the source-body review of this selected Néron chart/transition/group-law construction. Its explicit hypotheses and imported inputs remain hypotheses of the theorem: the Jacobian package, the inertia-invariant identification, extension-to-place criteria, the generic-fibre translation isomorphisms and the exact upstream declarations on which they depend. This section does not independently prove those inputs, complete the other S5 branches, settle all transitive Mathlib foundations, compare the full theorem hypotheses with primary literature, or perform the external Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 inertia-invariant points and fixed-field factorization audit (§6.126)

Section 6.126 reviews the pinned theorem `ModularCurve.JZeroNeronObjectAtP.exists_inertiaInvariants_to_schemeHomOver_specGenericFibreInclusion_bijective` together with its fixed-field factorization helper. All reviewed source blobs match the immutable upstream snapshot `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`:

| Source file | Exact upstream blob SHA | Role |
|---|---|---|
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_inertiaInvariants_to_schemeHomOver_specGenericFibreInclusion_bijective.lean` | `3fc7c6352a4a6f0b6b85b870409bce3d4008eb70` | Bijection theorem wrapper |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_inertiaInvariants_to_schemeHomOver_specGenericFibreInclusion_bijective.lean` | `4957d041a1aafc9640f6c1f59423b4cc3b3060f4` | Inertia-invariant point construction |
| `Theorems/Thm_AlgebraicGeometry_Scheme_exists_specMap_fixedField_comp_eq_of_forall_comp_eq.lean` | `955d9b37d8e31e88b31b061ead5c20df49ff100c` | Fixed-field factorization wrapper |
| `P2M/Sol/S_AlgebraicGeometry_Scheme_exists_specMap_fixedField_comp_eq_of_forall_comp_eq.lean` | `60153f1779a571bc142c4d90c1a2e7c3228a52e4` | Fixed-field factorization proof |
| `Definitions/Def_ModularCurve_JZeroNeronObjectAtP.lean` | `de9d11d096be26ee2ff83743efb9cc457422e4ea` | Level/Jacobian object fields, including point equivariance and addition |
| `Definitions/Def_ModularCurve_JZeroNeronObjectAtP_NeronExtension.lean` | `1d2993b3ba759e708a0eb0b069341de5fee6afbf` | Fixed-field/place and Néron-extension interfaces |

The selected theorem wrapper/solution and helper wrapper/solution have no `sorry`, `admit`, `axiom` or `unsafe` token in their source text. Their custom imports resolve to the pinned source registry; no new pins were needed.

The fixed-field helper starts with a map from the spectrum of the larger field to a scheme that is invariant under the subgroup action. Since the spectrum of a field has a single point, the image lies in an affine open around that point. The map lifts to this open; its induced ring map on global sections has image in the subgroup fixed field because the original scheme map is invariant. Restricting the codomain to that fixed field gives the required factorization. This is a local affine argument for the stated fixed-field action, not a general quotient/descent theorem.

The Néron-specific bijection uses the explicit fields of `JZeroNeronObjectAtP`: `pts` is an equivalence from the Jacobian points to generic-fibre points, `pts_galois` expresses equivariance under the algebraic-closure action, and `pts_add` matches addition with the relative group law. For an inertia-fixed Jacobian point, the proof shows its generic-fibre point is fixed under the corresponding inertia action and factors through the fixed-field spectrum. It verifies the map lies over the generic fibre, preserves addition by `pts_add` and base-change naturality, and is injective by the point equivalence. Conversely, a point over the fixed field is pulled to the algebraic closure, converted back through `pts.symm`, and shown inertia-fixed using `pts_galois`; this gives surjectivity.

**Evidence boundary.** The proof uses the Jacobian point equivalence, its Galois-equivariance and group-compatibility as explicit fields of the supplied object; it does not derive the existence of that object or independently prove those fields. The fixed-field lemma proves factorization of a fixed scheme map in this setting, not the remaining Néron, DVR, Frobenius or general fppf obligations. All checks are source-level, not a Lean rebuild or external kernel replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 inertia-fixed valuation subring is a DVR (§6.127)

Section 6.127 follows the fixed-field/DVR construction used by the Néron chart proof. The selected FLT declarations all match upstream snapshot `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2` and existing exact source pins:

| Source file | Exact upstream blob SHA | Role |
|---|---|---|
| `Theorems/Thm_ValuationSubring_isDiscreteValuationRing_comap_fixedField_inertiaSubgroupIn.lean` | `283208af8188c41c5a7e48a97f0138209175d9ac` | Comap-to-fixed-field DVR theorem wrapper |
| `P2M/Sol/S_ValuationSubring_isDiscreteValuationRing_comap_fixedField_inertiaSubgroupIn.lean` | `de1ac6f88ff8d67294aa2e0dda3228cb653c9bc1` | Ring equivalence between the constructed fixed subring and the valuation-ring comap |
| `Theorems/Thm_ValuationSubring_exists_dvr_subring_mem_inertiaSubgroupIn_iff_forall_apply_eq.lean` | `a7d20145eebc30a7836c671a2f67289c7b2a1750` | Fixed-subring construction theorem wrapper |
| `P2M/Sol/S_ValuationSubring_exists_dvr_subring_mem_inertiaSubgroupIn_iff_forall_apply_eq.lean` | `445d272fe22f87084bf934fe9f102853cb5bf443` | 867-line fixed-subring and valuation-step proof |
| `Theorems/Thm_ValuationSubring_exists_ideal_ringOfIntegers_inertia_eq_map_restrictNormalHom.lean` | `9bddf65fc5e17a3b454c8847654b8c37f00a2f67` | Finite-Galois integer-ring / inertia comparison wrapper |
| `P2M/Sol/S_ValuationSubring_exists_ideal_ringOfIntegers_inertia_eq_map_restrictNormalHom.lean` | `2c5489294ab41fc3c2dacc6af2efbe5924e138d4` | 1,871-line local integer-ring, inertia and ramification proof |
| `Theorems/Thm_ValuationSubring_valuation_sub_lt_one_of_mem_inertiaSubgroupIn.lean` | `d9a66936c98b6b28098eb9c873a414447810b2fd` | Valuation-sub-one implication theorem wrapper |
| `P2M/Sol/S_ValuationSubring_valuation_sub_lt_one_of_mem_inertiaSubgroupIn.lean` | `9eff43f5685b910cb046208fd2437b7468d60808` | Residue-field kernel proof of inertia action |
| `Theorems/Thm_ValuationSubring_mem_inertiaSubgroupIn_of_valuation_sub_lt_one.lean` | `494924ea9f089e7807fcd49cb383c758ac0613aa` | Converse inertia membership theorem wrapper |
| `P2M/Sol/S_ValuationSubring_mem_inertiaSubgroupIn_of_valuation_sub_lt_one.lean` | `08254d5986e5dc765fbaece40a03750fc002b91a` | Converse valuation/inertia proof |
| `Definitions/Def_FLTPrelim_Ramification.lean` | `718a9af252c4f10631ff70d4152977f046dccd0b` | Definition of `LiesOverPrime` and inertia subgroup in the algebraic closure |
| `Definitions/Def_FieldTheory_RatAlgClosureGalois.lean` | `a6572b7209daf6e5bbd31ebade76baa83b157313` | Rational algebraic-closure Galois instance |
| `Definitions/Def_FLTPrelim_FreyPackage.lean` | `db1cdbbec434a118a917b33580fc8c81c4fff221` | Frey-curve package dependency used by the ramification definitions |
| `Definitions/Def_FLTPrelim_GaloisRep.lean` | `998083d1f0de2d0271a04e7e099cb0e3092d0b3e` | Galois representation setup imported by the ramification definitions |

The main proof defines `O = {x | x ∈ A ∧ ∀ σ ∈ I, σ(x)=x}`, where `A` is the chosen valuation subring and `I` its inertia subgroup. It then proves a key valuation bound: if a nonzero element is fixed by inertia and lies in the maximal ideal of `A`, its valuation is at most the valuation of the rational prime `ℓ`.

For that bound, the proof multiplies the element by a nonzero integer to make it integral, chooses a finite Galois subextension containing it, and uses the pinned integer-ring bridge to select a maximal ideal above `ℓ`. The bridge identifies the restricted inertia subgroup with the inertia group of that finite extension and provides the valuation/ideal correspondence. Passing to the fixed field of the finite inertia group, the proof shows the prime over `ℓ` is not in the square of the corresponding prime ideal: the ramification-index comparison forces that index to be one. In the Dedekind ring of integers, the non-square condition gives a step relation `s·a = ℓ·b` with `s` outside the prime ideal. Iterating this relation yields an exact power law for the valuation of the integral element. A separate Bezout argument shows that integer factors coprime to `ℓ` have valuation one; combining these facts gives the key valuation bound for the original element.

The bound implies every nonunit of `O` is divisible by `ℓ). The proof establishes that `ℓ` is irreducible, that every nonzero element of `O` is associated to a power of `ℓ), and then invokes the Mathlib discrete-valuation criterion based on irreducible power factorization. The 84-line top-level solution constructs a ring equivalence from `O` to the valuation-subring comap over the infinite inertia fixed field, transferring the DVR structure, irreducibility and characteristic zero.

Seven proof-critical Mathlib modules directly supporting the DVR, inertia, residue and fixed-field argument are now pinned at `leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d` in §99 of `PINNED_SOURCES.md`. The repository's general Mathlib transitive closure remains version-anchored by the commit and is intentionally not expanded into this file-level pin graph.

**Evidence boundary.** All fourteen selected FLT wrapper/solution/definition files match the source registry and their source-text scans found no `sorry`, `admit`, `axiom` or `unsafe` token. This establishes a source-level review of the selected valuation/DVR construction, not an external Lean build or kernel replay. It does not independently establish every valuation-theoretic Mathlib dependency, the model-specific Jacobian inputs, the remaining S5 branches or the final classical literature comparison. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Frobenius/dual-number Picard kernel dependencies (§6.128)

The selected outer theorem is `ModularCurve.DRModelPackageLevel.schemeHomOverComp_frob_eq_of_dualNumber`. Its four previously unpinned theorem/solution dependencies are now in the exact source registry: (1) the Picard/norm-module dual-number kernel criterion, (2) closed-point injectivity from equality after the Frobenius/place map, (3) existence of a two-affine-open cover of the special fibre, and (4) the topological Krull-dimension bound for a smooth relative-dimension-one scheme. The first helper is supported by seven theorem/solution pairs and four definitions also pinned in §6.128.

The closed-point injectivity proof transfers closedness through the isomorphism from the fibre-zero model to the modular curve, maps closed points to places using `comp1_pi_place`, cancels the arithmetic Frobenius action on those places, and recovers equality through the placeOfPoint bijection. The affine-cover proof identifies the special fibre as a pullback of the finite/infinite Igusa chart cover and proves both preimages affine using the affine-hom property of the pullback projection. The Krull-dimension proof reduces to standard smooth affine charts, uses the Kähler-differential rank bound for their coordinate rings, and transfers the resulting local bounds through the open embedding cover.

The Picard/norm-module helper refines a two-affine cover to basic opens carrying bases for the finite-flat pushforward, uses the closed-point injectivity and finite-closed-subset hypotheses to arrange local bases, transports bases across the dual-number thickening, proves trace zero when the rank equals the characteristic, and uses the trace of the transition element to trivialize the norm module. Its norm-compatibility and other structural hypotheses remain inputs of the outer theorem. The immediate theorem imports of its seven supporting proof bodies are not yet pinned: see §6.128 of the handoff and `data/audit-status.json` for the exact eleven-name list. No recursive closure is claimed.

All 26 new source files match the immutable upstream snapshot and their text scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens. S5 remains **PARTIALLY_SOURCE_AUDITED**; the external Lean 4.33.1 replay remains **NOT_RUN**.


## S5 Picard norm-module dual-number support graph (§6.129)

Section 6.129 pins sixteen further theorem/solution pairs (32 exact source blobs) beneath the §6.128 Picard norm-module dual-number criterion. It resolves the eleven imports directly used by the seven support proof bodies: finite-module local basis selection, base-change of pushforward sections, affine-open basis restriction, two-chart structure-sheaf base change, two-chart frame-unit criteria, pullback of frame sections through stage maps, dual-number triviality of invertible modules, affine-open stage-map uniqueness, the one-plus-epsilon tensor norm identity, and frame behavior on unions. The source review then follows four additional theorem dependencies: Picard base-change pullback, two-affine structure-sheaf base-change, square-zero invertible-module descent and affine-open stage algebra equivalence. The last helper uses the projective module equivalence after square-zero quotient.

All 32 selected wrappers/solutions match the immutable upstream source blob SHAs recorded in §101 of `PINNED_SOURCES.md`. Their direct custom theorem and definition imports resolve to previously pinned modules or the files added in §6.129; the one nested projective square-zero theorem has only `P2M.Util` as its custom import. Source scans found no `sorry`, `admit`, `axiom` or `unsafe` token in the selected files. This closes the selected Picard norm-module support graph to the exact custom source registry, not the general Mathlib transitive graph and not the external Lean 4.33.1 replay.

The outer Frobenius/dual-number theorem still carries its explicit geometric and norm-compatibility hypotheses; §6.129 does not prove them from weaker assumptions. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Frobenius norm homomorphism equals Frobenius pushforward on the special fibre (§6.130)

Section 6.130 reviews the already-pinned wrapper and 375-line solution for `ModularCurve.JZeroNeronObjectAtP.LevelModel.symm_fibreMap_frobeniusNormHom_eq_frobeniusPushforwardModL_symm` at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`:

| Source file | Exact upstream blob SHA | Role |
|---|---|---|
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_LevelModel_symm_fibreMap_frobeniusNormHom_eq_frobeniusPushforwardModL_symm.lean` | `46061d046bec7dafea4acd7bffb50d6af22f94c7` | Theorem wrapper and full conditional statement |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_LevelModel_symm_fibreMap_frobeniusNormHom_eq_frobeniusPushforwardModL_symm.lean` | `93681f27af8bad7e51861041e800b58936f52dbc` | 375-line source proof |

Both SHA values match their exact entries in the FLT source registry. The wrapper imports the required DR-model, relative Picard, norm-module, smooth proper curve, base-change, Néron-level and Frobenius definitions. The solution imports fifteen theorem modules, all of which are pinned, plus the corresponding definitions and `P2M.Util`; all 36 direct custom imports resolve to the immutable source registry. Neither selected file contains `sorry`, `admit`, `axiom` or `unsafe` tokens. No new pins were needed.

The proof first derives the reduction input package from the chosen valuation/Frobenius place and constructs the Frobenius automorphism. It obtains compatibility of the relative Picard group law with base change and uses the supplied norm/Poincaré compatibility to show that both the point equivalence and the norm/fibre map respect addition. It then reduces the desired equality on `Pic⁰` to divisor classes generated by point differences: the identity and inverse cases are handled directly, and closure under addition is propagated by the group-homomorphism identities.

For a point divisor, the proof extends the relevant generic-fibre point through the proper model, uses the Frobenius-place relation to identify its reduction with the Frobenius pushforward, and converts that identity through the pinned reduction-on-points theorem. The Abel–Jacobi/Poincaré identification then compares the norm map with the pushforward map. The unit section is fixed using the Frobenius lift and the point-reduction compatibility, completing the identity case and hence the closure induction.

**Evidence boundary.** This is a source-body audit of the conditional theorem as written. The theorem assumes, among other inputs, a Poincaré pullback isomorphism, a finite-flat locally-finitely-presented special-fibre morphism of the stated rank, and explicit compatibility of the given scheme map with the norm/Poincaré construction; it also assumes the specified Jacobian/point equivalence and its compatibility with the specialization map. The proof uses these data and does not derive them from weaker hypotheses. The audit does not discharge the separate abq-fibre zero branch, the remaining Frobenius/decomposition obligations, general S5 foundations, or the external Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 joint-zero abq-fibre and lower-level torsion source graph (§6.131)

Section 6.131 adds sixteen theorem/solution pairs (32 exact blobs) beneath the previously pinned joint-zero abq-fibre theorem. The first group is the finite upper-bound theorem for the simultaneous zero locus of the two degeneracy pushforwards and the lower cardinality bound for the toric subgroup. The second group contains the two lower-level torsion consequences: one from a nonzero abq-fibre, the other from a nonzero Hecke degeneracy-pushforward pair. The remaining eight support pairs are the local quasi-finiteness of the scheme-kernel, torus-kernel open immersion, finite closed-point section count, split-torus module finiteness, degeneracy-map composition, level-data reduction compatibility, Frobenius action on special-fibre points, geometric-point lifting under a surjective locally finite type map, additive map to abq-fibre points, nontrivial torsion under finite surjectivity, reduction surjectivity on torsion powers, and finite J-zero torsion. (The list consists of the sixteen selected theorem/solution pairs as indexed in §102.)

The joint-zero proof defines `trivLocus` as the simultaneous triviality locus of the two degeneracy pushforwards. It proves closure under zero, addition, negation and scalar multiplication, then shows toric points lie in this locus. The finite-scheme kernel and split-torus section bounds yield finiteness and the upper cardinality bound `p ^ toricRank`; a separate toric-character argument provides the matching lower bound. Equality of the finite sets then implies that a finite-torsion point outside the toric point subgroup cannot be in `trivLocus`, so at least one of its two abq-fibres is nonzero.

The nonzero-fibre torsion proof uses the commutation relation for the degeneracy maps, the level-data reduction identity, the Frobenius action, the additive map identifying finite points with abq-fibre points, finite fixed-point control, surjectivity of reduction on torsion powers and finite J-zero torsion. The alternative Hecke proof transfers a nonzero degeneracy pushforward pair through the non-divisibility condition on the Hecke operator. These are the exact stated dependencies of the source theorem; §6.131 does not derive every model/valuation input beneath them.

All 32 selected source blobs match the immutable upstream FLT snapshot and their text scans contain no `sorry`, `admit`, `axiom` or `unsafe` token. The selected root and immediate helper imports now resolve to exact pins. Fourteen lower theorem imports remain open below the support layer; see §102 and the machine audit. This is source-level dependency closure, not external Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 Néron-kernel counting and Frobenius-torsion foundations (§6.132)

Section 6.132 pins fourteen theorem/solution pairs (28 exact source blobs) forming the next support layer beneath §6.131. They cover the valuation Krull-dimension bound, finiteness from a finite set of geometric sections, pullback compatibility of the scheme-kernel pair, special-fibre kernel finiteness and rank, open immersion from a finite-index closed immersion, section-count bounds on finite fibres, uniqueness of maps into a separated target over a valuation ring, Hecke action commutation on J-zero points, the J-zero abelian-scheme property bundle, Hopf-algebra torsion structure, finite-flat scheme multiplication by a prime power, residue-field lifting through a finite flat algebra, Abel-Jacobi cardinality of J-zero torsion, and the DVR at a rational prime localization.

All selected blobs match the immutable upstream snapshot and source scans found no `sorry`, `admit`, `axiom` or `unsafe` token. These are not terminal leaves: twenty-five direct theorem imports remain unpinned beneath these support proofs. The exact list is in the machine audit and the §6.132 handoff. The next step is to close the compact valuation/counting/rank helpers and then separate the much larger model-construction, finite-flat multiplication and period-lattice branches. This section records source provenance only, not a full external Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 compact valuation/counting/rank dependency closure (§6.133)

Section 6.133 pins seven theorem/solution pairs (14 exact blobs) beneath the §6.132 Néron-kernel finite/rank and section-count proofs. The group includes the valuation-subring comap Krull-dimension inequality, finite scheme-kernel/rank estimate for the split torus open immersion, finite section-count bound through tensor-product rank, and equality of section rank after residue-field pullback. It also includes the three direct theorem helpers those proofs import: comap/transcendence-degree dimension, algebra-hom cardinality bounded by tensor rank, and the pullback-spectrum global-sections/tensor equivalence.

All seven wrappers and solution files match the immutable upstream snapshot. Their source scans show no `sorry`, `admit`, `axiom` or `unsafe` tokens. This closes the compact custom source-import graph through its direct helper layer. The remaining large imports are the J-zero abelian-scheme model, finite-flat scheme multiplication and fibre results, modular-function-field geometry, period-lattice/Abel-Jacobi cardinality and Hecke action commutation. These remain separate S5 source branches. External Lean 4.33.1 replay has not been run.


## S5 J-zero abelian-scheme model source boundary (§6.134)

Section 6.134 pins the three theorem/solution pairs directly imported by the J-zero abelian-scheme property bundle. The first constructs a relative Jacobian from smooth relative-dimension-one finite-map data; the second builds the smooth proper model for the J-zero modular curve through the Igusa chart/generic-fibre/fibre-model construction; the third supplies the curve-over property for the full modular function field. All six source blobs match the immutable upstream snapshot and the selected source scans contain no `sorry`, `admit`, `axiom` or `unsafe` token.

The first proof imports seven further relative-Picard representability, finite-etale chart-section, base-change, descent and relative-group-law helpers. The smooth proper model proof imports the Igusa chart algebra, generic-fibre place compatibility, characteristic-p fibre model, point-reduction compatibility and finite-map-data declarations. Fifteen theorem modules remain unpinned at this layer; see the machine audit. This closes only the immediate model boundary, not the underlying abelian-scheme construction. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 relative Picard and finite-etale dependency layer (§6.135)

Section 6.135 pins seven theorem/solution pairs (14 exact source blobs) that are direct theorem imports of the relative Jacobian construction: Zariski sheaf property and open charts for the relative Picard presheaf, properness/geometric connectedness and smoothness of the represented Picard, finite-etale chart sections, finite-etale descent of representability, etale reducedness, and the Abel-Jacobi relative group law. Their wrapper and solution blobs match the immutable upstream snapshot. Source scans found no `sorry`, `admit`, `axiom` or `unsafe` token.

The next layer exposes sheaf/representability criteria, affine-limit local finite presentation, Riemann-Roch chart-section estimates, finite-etale descent lemmas, Cartier-divisor universality/invertibility, and Poincare/Abel-Jacobi compatibility. The precise unpinned module list is maintained in the machine status; the model branch remains source-audited only through the current layer. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 relative Picard direct-support source closure (§6.136)

Section 6.136 pins 37 theorem/solution pairs (74 exact blobs) directly imported by the seven §6.135 relative-Picard/finite-etale support proofs. The layer spans relative Picard sheaf and chart criteria, affine-limit finite presentation, Cech and base-change sections, effective Cartier-divisor ideals and twist modules, finite-etale descent, Riemann-Roch, separatedness and Abel-Jacobi/Poincare compatibility. Every wrapper and solution SHA was re-fetched from the immutable upstream snapshot and matched. The selected 37 solution files contain no `sorry`, `admit`, `axiom` or `unsafe` token.

The union of custom imports, after excluding the full §6.136 package and current registry, contains 103 paths: 15 definitions and 88 theorem modules. This closes only the immediate source-import layer; transitive closure and external Lean 4.33.1 replay remain outstanding. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 definition support for relative Picard and Cartier divisors (§6.137)

Section 6.137 pins fifteen definitions imported by the §6.136 relative-Picard support proofs, together with the SymmetricPower definition and the theorem/solution pair establishing invertibility of the inverse ideal-sheaf module. The definitions cover AffineLimit and FGSubalgebra, local representability, coherent base change and descent action, relative effective Cartier divisors, Picard chart/Theta/Abel-Jacobi data, the relative sub-Picard presheaf and smooth-proper curve finite-map data. All source blobs match the immutable upstream snapshot. Direct import checks found that all required paths are present after this package; the selected definitions and theorem solution contain no `sorry`, `admit`, `axiom` or `unsafe` token.

This closes the definitions support branch only. The lower theorem modules imported by the §6.136 proof bodies remain to be pinned and audited. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 curve-model and divisor-class theorem layer (§6.138)

Section 6.138 pins nine theorem/solution pairs (18 exact blobs) covering the curve-model genus identity, H0/ideal-kernel rank identity, divisor-class map, rational-function-field map, range/stalk equality, closed-point range, affine-open refinements and principal-divisor sum construction. Every selected wrapper and solution SHA matches the immutable upstream tree. The proof files contain no `sorry`, `admit`, `axiom` or `unsafe` markers.

The selected solution imports still expose twenty unpinned theorem modules around genus/function-field compatibility, valuations/places, divisor class maps, invertible-module tensor identities, Cech sections and principal divisors. This is a source-import layer only; S5 remains **PARTIALLY_SOURCE_AUDITED**.


## S5 curve-model valuation and Cech support layer (§6.139)

Section 6.139 adds nineteen theorem/solution pairs and two definitions (40 exact blobs) to the curve-model/divisor-class graph. The group includes genus and function-field compatibility, curve-over conditions, constants and place maps, Cech section-rank estimates, invertible-module tensor/comap identities, stalk/valuation arguments, affine-open complements and principal-divisor sums. All selected source blobs match the immutable upstream snapshot and proof scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.

A registry-aware union scan leaves seventeen direct theorem imports open below this layer; these are explicit in the S5 machine audit. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## S5 recursive curve-model, Cech and invertible-module support (§6.140)

Section 6.140 pins 25 theorem/solution pairs (50 exact FLT source blobs): the seventeen direct imports beneath §6.139 and eight additional theorem pairs exposed by those solutions. The SHA values match the immutable upstream snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`; no `sorry`, `admit`, `axiom` or `unsafe` tokens were found in the selected files.

The current registry-aware import union leaves eight lower theorem modules open. Their exact identifiers are recorded in `data/audit-status.json`. This is static source auditing, not a local build or kernel replay of the external Lean 4.33.1 project. S5 remains PARTIALLY_SOURCE_AUDITED.

## S5 adelic, Cech and invertible-module import closure (§6.141)

Section 6.141 pins thirteen theorem/solution pairs (26 exact FLT source blobs): the eight open theorem imports identified after §6.140 and five recursively exposed supporting pairs. Every selected wrapper and solution SHA matches the immutable source snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`; source-text scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.

The combined custom-import union of all thirteen selected solution bodies resolves to the existing source registry or this package. This closes only the selected curve-model/adelic/Cech/Place/invertible-module source-import branch, not all S5 obligations. The broader model, Hecke, Frobenius/abq, prime-selection and primary-literature dependencies remain open, and external Lean 4.33.1 replay remains NOT_RUN. S5 stays PARTIALLY_SOURCE_AUDITED.

## S5 J-zero Igusa and characteristic-p model imports (§6.142)

Section 6.142 pins eight theorem/solution pairs and the JacJ1_ChartAlgebra definition (17 source blobs) at the immutable snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. All selected SHA values match the upstream source tree; theorem source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.

Their combined import union exposes 25 direct lower dependencies (22 theorem modules and three definitions); the generic-fibre rat-place helper exposes two additional unpinned PlaceOfPoint pairs. These are the next source frontier. This closes only the direct root import layer, not the full J-zero/Igusa model construction. S5 remains PARTIALLY_SOURCE_AUDITED and external Lean 4.33.1 replay remains NOT_RUN.

## S5 J-zero Igusa model dependency layer (§6.143)

Section 6.143 pins 24 theorem/solution pairs and three definitions (51 exact FLT source blobs) at snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. The selected source SHAs match the immutable upstream snapshot, and source scans found no placeholder or axiom tokens.

The complete import union of the 34 inspected theorem/solution pairs resolves to current pins or that batch except for 27 theorem modules and one definition. Six incorrectly prefixed definition-path candidates were excluded after checking their exact import names; the single missing definition is `Definitions/Def_ValuationSubring_RatPlaceCenterHelpers.lean`. This closes only this direct import layer, not the J-zero/Igusa construction; S5 remains PARTIALLY_SOURCE_AUDITED and external Lean 4.33.1 replay remains NOT_RUN.

## S5 regular-prolongation and modular-curve support (§6.144)

Section 6.144 pins 27 theorem/solution pairs and one definition (55 exact FLT blobs) at snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. Every selected SHA matches the upstream source snapshot and the source scans found no placeholder or axiom tokens.

The complete import union resolves to the live registry or this package except for 47 theorem modules and one definition. This is a source-import layer only: broader J-zero/Igusa, Hecke, Frobenius/abq and primary-literature obligations remain open. S5 remains PARTIALLY_SOURCE_AUDITED; external Lean 4.33.1 replay remains NOT_RUN.


## S4 root-contract matrix — 28 December 2026

The exact modularity predicates, residual mod-3 construction, both restricted lifting contracts, the two-case root composition and the public 3–5 switch interface are now consolidated in [S4_ROOT_EVIDENCE_MATRIX.md](S4_ROOT_EVIDENCE_MATRIX.md). That matrix also records the direct deformation/Hecke/patching support wrappers whose source bodies are not yet in the local pin registry, and the Wiles/Taylor–Wiles comparison boundary. S4 remains PARTIALLY_SOURCE_AUDITED; no external Lean 4.33.1 replay is claimed.


## S5 root contract and exact proof-path matrix — 28 December 2026

The conductor-level input, odd-prime q≠2,p reduction, separate residual-prime AtPNewLowering contract, strong-induction reduction to a divisor of two, and S5/S6 level-two contradiction interface are recorded in [S5_ROOT_EVIDENCE_MATRIX.md](S5_ROOT_EVIDENCE_MATRIX.md). The matrix identifies the q ≡ 1 (mod p) CastEqOneDescent split and preserves the distinction between a theorem's existential output and the actual contradiction proof body. S5 remains PARTIALLY_SOURCE_AUDITED; the q-branch/Ribet comparison and deeper finite-flat/Néron assumptions remain open.


## S5 q ≡ 1 auxiliary-prime support route — 28 December 2026

The q ≡ 1 (mod p) branch is now source-mapped through auxiliary-prime selection, level raising at q', a q-new/q-old split, lower-level JZero torsion/support transfer and final q' removal via MazurFamilies. Ten direct theorem/solution files are pinned in §118 of PINNED_SOURCES.md and described in [S5_ROOT_EVIDENCE_MATRIX.md](S5_ROOT_EVIDENCE_MATRIX.md). This records the formal proof mechanics only. The comparison of the two-new-eigenform torsion contract with Ribet Theorem 5.3 and the MazurFamilies/toric-dichotomy contract with Theorem 6.1 remains open. S5 stays PARTIALLY_SOURCE_AUDITED.
