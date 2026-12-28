# S3 dependency map: Mazur/Eisenstein and exceptional-prime branches

**Snapshot:** 27 December 2026  
**Pinned external source:** anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2

## Scope and audit boundary

This document records a source-level pass over the custom Lean modules beneath residual irreducibility. It follows theorem wrappers, proof modules, imported declarations and the main proof composition. It does not claim that every transitive dependency, every Mathlib implementation detail or the external project build has been replayed.

## 1. Large-prime branch: specialized Mazur/Eisenstein input

The public wrapper WeierstrassCurve.mazurStepThree_not_inZeroComponentAt imports the dedicated proof module P2M/Sol/S_WeierstrassCurve_mazurStepThree_not_inZeroComponentAt.lean. That proof module has its explicit inputs in Definitions/Def_ModularCurve_MazurStepThreeInputs.lean and imports four substantive results:

| Input to the core | Formal role | Inspected proof route |
|---|---|---|
| EisensteinQuotientInvariantsFiniteAt | Finiteness of the rational/Galois-invariant part of the Eisenstein quotient of J0(p). | Reduced to finite-generation and torsion statements for the Hecke module and quotient. |
| CuspidalClassSurvives | The cuspidal divisor class remains nonzero after quotienting by the Eisenstein kernel. | Combines class survival, Eisenstein-ideal action on the cuspidal class, disjointness from Eisenstein torsion, and nonvanishing of the cuspidal class. |
| MazurQuotientSpecialization | Supplies the specialization map and the injectivity/killing properties used at a prime of good reduction. | Uses the door-v2 specialization theorem, divisibility of J0(p), and existence of a good-reduction specialization satisfying the required predicates. |
| TateCuspCriterion | Converts local valuations of the j-invariant and the Vélu quotient into cusp/non-identity-component alternatives. | Uses the Vélu quotient discriminant identity, valuations of the product of Vélu U-terms, and separate toric and non-toric valuation arguments. |

The specialised proof also uses commutativity of the Hecke operators on the bar-level module; existence of the modular point attached to the Vélu j-quotient; degree-one formulas for the two cusp places; and arithmetic Galois actions on those cusp places.

### Composition of the specialised argument

The internal core takes the four inputs above together with:
- a Galois-fixed point of exact order p on the elliptic curve;
- a degree-one place fixed by arithmetic Galois, with positive orders for the two relevant j-differences;
- the local hypotheses at 2 and 3;
- a further bad prime ell, with ell distinct from 2 and p, dividing the discriminant but not c4.

For each relevant prime q, the proof obtains a valuation place over q, invokes quotient specialization and the Tate cusp criterion, and derives a power of q annihilating the image of a divisor class in the Eisenstein quotient. The cases q=2 and q=3 give coprime annihilating powers, forcing the first divisor-class image to vanish. The general ell-case then forces the image of the cuspidal class to vanish. This contradicts CuspidalClassSurvives.

This describes the exact algebraic role of the specialised theorem inside the large-prime proof. It is not a standalone assertion that every point avoids every identity component: the local and modular-curve hypotheses are part of its interface.

### Remaining transitive boundary

The custom dependency graph is mapped through the four input wrappers and their immediate proof modules. The next pass must continue beneath the imported finite-generation/torsion lemmas, cuspidal-class disjointness lemmas, door-v2 specialization construction, and the Vélu valuation theorems. Their full imported proof graphs and the relevant Néron/component-group infrastructure are not yet closed.

## 2. The local branch at 2: inertia and branch swap

The Frey-specific theorem FreyPackage.frey_exists_inertia_not_fixed_at_two assumes a valuation place over 2 and proves that some element of its inertia subgroup moves a point of the p-torsion.

The proof route is explicit:
1. The Frey discriminant is divisible by 2, while c4 is not, so multiplicative reduction gives a critical centre and a torsion point outside the identity component.
2. The valuation identity for torsion points gives a power relation involving the 2-adic valuation of the discriminant.
3. The proof forms X^p - 2^m and its splitting field. Under the non-divisibility condition on m, it obtains a nontrivial inertia element acting on the associated Kummer radical.
4. If inertia fixed all p-torsion, the normalised Kummer radical would also be fixed, contradicting the preceding inertia conclusion.

The separate theorem FreyPackage.frey_exists_decomposition_branch_swap_of_a_mod_eight uses a congruent to 3 modulo 8, a Frobenius element in the decomposition subgroup at 2, critical-centre equations and residue-field calculations to produce the branch-swap property.

These two Frey-specific inputs feed the generic theorem Submodule.not_exists_cofixed_line_of_inertia_and_branch_swap. Its linear-algebra argument uses a vector space V of cardinality p^2, odd p, and a proper submodule M:
- if a hypothetical cofixed line equals M, branch-swap places 2y in M, while 2 is invertible in ZMod p;
- if it differs from M, the two nonzero proper submodules have trivial intersection; the inertia difference lies in that intersection, contradicting the existence of an inertia element that moves a point.

The generic lemma and both Frey-specific wrappers/proofs have been inspected. The complete imported valuation/critical-centre dependency graph beneath the two Frey-specific proofs remains open.

## 3. Exceptional primes

The cofixed-line dispatcher uses already established FLT theorems to remove several small exponents:
- p=5, 7, 13 are handled together by FreyPackage.frey_no_cofixed_small;
- p=11 is handled separately by FreyPackage.frey_no_cofixed_eleven.

The source structure distinguishes the proofs of those FLT cases:
- exponent 5 is proved in a separate development built around the quadratic integer ring Z[(1+sqrt(5))/2];
- exponents 7, 11 and 13 use the regular-prime theorem. Its formal hypothesis is coprimality of the exponent with the class-group cardinality of the corresponding cyclotomic integer ring. Separate pinned proofs establish the required principal-ideal-ring property for the 7th, 11th and 13th cyclotomic integer rings.

Therefore, the regular-prime argument applies to the imported FLT statements for 7, 11 and 13, not to the direct body of frey_no_cofixed_small. The local 2-adic proof above uses a distinct Kummer-polynomial argument X^p-2^m.


### 3.1 Source-body audit of the exponent-5 and regular-prime routes

The four dispatcher inputs are not interchangeable. The pinned source bodies establish two different routes.

#### Exponent 5: a separate quadratic-field descent

The public wrapper Thm_fermatLastTheoremFive delegates to the dedicated proof module P2M/Sol/S_fermatLastTheoremFive.lean. The proof builds a concrete pair-coordinate commutative ring Zphi representing the arithmetic of Z[φ], with φ² = φ + 1, √5 = 2φ − 1, conjugation, and the multiplicative norm N(a+bφ) = a²+ab−b². It proves the norm identities, nonvanishing criterion, the relevant prime/divisibility facts, and the unit classification generated by powers of φ; the imaginary coordinate of φ^n is identified with the Fibonacci number F_n.

The Diophantine proof then separates the unit-residue case from the case in which 5 divides one coordinate:

- If 5 divides none of x, y, z, case_one maps the hypothetical equation to ZMod 25. The finite statement that three units cannot satisfy the fifth-power equation is discharged by decide.
- If 5 divides z, shape_extraction and key_lemma_int turn the norm equation into the pair of identities
  a = c(c⁴+50c²d²+125d⁴) and
  b = 5d(c⁴+10c²d²+5d⁴).
  These data form Desc1.
- If 5 divides x or y, a sign/permutation normalization gives the other parity pattern. shape_extraction_odd and key_lemma_half yield the corresponding identities with factors 16; the data form Desc2.

Both descent structures contain a positive integer parameter d. Their step lemmas construct a new admissible structure with strictly smaller d; desc1_false and desc2_false rule out such structures by induction on d.toNat. The final flt_five_int first extracts a pairwise-coprime triple and normalizes parity, then closes with these three cases. This is a source-body check of the actual descent, not merely an inspection of the theorem wrapper.

The coefficient forms in key_lemma_int and key_lemma_half agree with the two norm-equation extraction forms in Paulo Ribenboim's exposition of Dirichlet's quintic argument in Q(√5) (see the Quintic Equation section in the literature record). This is a structural comparison; a line-by-line reconstruction of every intermediate identity against the classical exposition remains open.

#### Exponents 7, 11 and 13: regular primes via explicit cyclotomic PID proofs

The regular-prime predicate in the source is exactly coprimality of p with the cardinality of the class group of the integer ring of Q(ζₚ). The main theorem flt_regular takes that predicate and p ≠ 2. Its proof separates:

- Case I, where p does not divide xyz: factorization in the p-th cyclotomic integer ring, pairwise-coprime ideals, principality of an ideal whose p-th power is principal, and Kummer's unit-congruence lemma;
- Case II, where p divides one variable: the second-case reduction uses the Kummer lemma and the unramified cyclic degree-p/class-group obstruction.

The regular-prime proof is a single 4,243-line module. This pass inspected its regularity definition, class-group p-torsion lemma, Case-I cyclotomic ideal factorization and principalization, Kummer lemma, Case-II entry and final dispatcher. Its custom proof dependencies are Mathlib plus P2M.Util; the pinned Mathlib revision is recorded separately. This is a targeted proof-body pass, not an exhaustive audit of every helper line.

The three exponent wrappers then discharge the regularity hypothesis by proving class number one. Their source proofs use the Minkowski ideal-class bound and explicit residue/inertia-degree arguments:

| Exponent | Minkowski bound used | Principal-prime certificates and remaining small-prime argument |
|---|---:|---|
| 7 | floor 4 | The only rational primes that can contribute ideals of norm at most 4 are 2 and 3; their inertia degrees in the 7th cyclotomic field are 3 and 6, so their prime-ideal norms exceed the bound. The PID criterion then applies. |
| 11 | floor 58 | The prime above 11 is generated by ζ−1. A prime above 23 is exhibited by the residue map ζ↦4 in ZMod 23, with generator α=ζ³+ζ+1 and explicit identities αβ=23 and αγ=ζ−4. Galois conjugacy handles the other primes above 23; the remaining rational primes up to the bound are excluded by their inertia degrees. |
| 13 | less than 307 | The proof gives a residue-field certificate over F₍₂₇₎ for the prime above 3, then explicit principal-ideal certificates for primes above 13, 53, 79, 131 and 157. Four finite interval dispatches cover the remaining rational primes up to 306 by inertia-degree bounds. |

Each exponent wrapper calls flt_regular and converts its corresponding PID result to class number one with classNumber_eq_one_iff. Thus the code does not assume the regular-prime condition for 7, 11 or 13: it proves the stronger class-number-one statement needed by that condition.

One distinction matters for p=5: the main regular-prime module also contains a separate isRegularPrime_five lemma, but the exceptional-prime dispatcher uses the dedicated Zphi descent above. The existence of both routes is not a claim that the p=5 direct proof is part of the p=7/11/13 PID chain.

#### Published proof-architecture cross-check

Best, Birkbeck, Brasca, Rodriguez Boidi, Van de Velde and Yang's 2025 paper, A complete formalization of Fermat's Last Theorem for regular primes in Lean, describes a complete regular-prime formalization including Kummer's lemma, proved through Hilbert's Theorems 90–94 rather than class field theory. The pinned regular-prime source has the matching Kummer/Hilbert architecture and class-group obstruction. Ribenboim's 13 Lectures on Fermat's Last Theorem gives the classical quadratic-field/quintic descent comparison for exponent 5. The exact bibliographic records and stable links are in references/PRIMARY_SOURCES.md.

This comparison supports the architecture of the inspected code. It does not by itself establish that every formal hypothesis in the larger residual-irreducibility theorem is identical to a hypothesis in the literature; that remains a separate S3 obligation.

### Remaining exceptional-prime boundary

The exact wrapper/proof bodies for p=5 and p=7,11,13 have now been opened and their main arithmetic transitions mapped. The Minkowski bounds, exceptional principal-prime certificates, Kummer route and two exponent-5 descents are recorded above. The remaining obligation is a complete hypothesis-by-hypothesis comparison with the published arguments, together with the still-open p≥17 and p=2 dependency graphs; S3 is not complete.

## 4. S3 status

S3 remains PARTIALLY_SOURCE_AUDITED. This pass clarifies the modular-curve/Eisenstein mechanism, the local inertia/branch-swap contradiction, and the way the small exponents are discharged. It does not close every transitive custom dependency or complete the primary-literature comparison.


## Root-contract crosswalk

The exact S3 root declarations, their theorem contracts, the p ≥ 17 branch, and the local p = 2 inertia/branch-swap composition are consolidated in [S3_ROOT_EVIDENCE_MATRIX.md](S3_ROOT_EVIDENCE_MATRIX.md). This does not close the remaining transitive dependencies described above.

## 5. Direct source crosswalk — bounded update

The selected direct theorem and solution bodies are pinned in [PINNED_SOURCES.md §122](../references/PINNED_SOURCES.md). This closes the direct interfaces, not the lower constructors instantiating their material hypotheses.

| Direct support | Verified role | Remaining lower boundary |
|---|---|---|
| `eisensteinQuotientInvariantsFiniteAt...of_fg_of_isTorsion` | Finite generation plus pointwise torsion yields a finite invariant subgroup via a common annihilator and finite `ZMod N` module. | Finite-generation and torsion constructors below the rational Eisenstein quotient. |
| `eisensteinQuotientRational_isTorsion...` + `exists_jKummerRow_admissibleChain...v5` | Constructs q-primary Kummer rows, admissible trivial/cyclotomic filtrations and H⁰/H¹ growth bounds; combines per-prime stabilization and a Hecke scalar. | Néron/Fppf sheaf existence, device/growth/H⁰ constructors, q=2 package and per-prime localization/Hecke support. |
| `cuspidalClassSurvives...of_inputs` | Combines nonzero cuspidal class, Eisenstein annihilation and kernel/torsion disjointness. | Classical hypothesis comparison for Eisenstein quotient/cuspidal class. |
| `heckeDivBar...` and `heckePic0Bar...` | Compute distinct-prime action `(1+ℓ)` and p-self action `1`, then transfer to Pic⁰. | No additional root-level gap is recorded for these selected action identities. |
| `mazurQuotientSpecialization...doorV2` + `exists_jZeroGoodReductionSpecialization...` | Build and consume specialization map, torsion bijectivity, finite Pic⁰ torsion, Raynaud and cusp-rule predicates. | Lower characteristic-ℓ fibre-model constructors and Raynaud/PlaceSpecialization implementations. |
| `tateCuspCriterion_jQuotVelu` and Vélu valuation inputs | Exact discriminant/product formula, c₄ unit valuation and toric/non-toric product-valuation alternatives yield cusp criterion. | Retain exact pinned Vélu boundary; no independent replay of full algebra development is claimed. |
| p=2 critical-centre, discriminant, torsion-power and branch-ne addition results | Record node valuation, discriminant equality, torsion-point power relation and chord branch criterion. | Lower Kummer inertia-field automorphism lift and NodeChord slope/residue group-law support. |

### S3 bounded residual boundary

1. Finish only Néron/Fppf/Kummer constructor family (`hasJZeroNeronPrimaryTorsionSheaf_of_dvd`, device, growth, H⁰-bound and open-action/admissible-chain constructors), q=2 package and per-prime localization/Hecke scalar inputs.
2. Finish characteristic-ℓ fibre-model/Raynaud/PlaceSpecialization support used to instantiate the four specialization predicates.
3. Finish local p=2 field-automorphism lift and exact NodeChord slope/residue dependencies.
4. Complete primary-source hypothesis comparison for Mazur's Eisenstein quotient, Ribenboim's quintic descent and the published regular-prime proof architecture.

Do not recursively pin routine imports. Reopen a source only where it supplies one of these named material fields or resolves a specific classical hypothesis comparison.