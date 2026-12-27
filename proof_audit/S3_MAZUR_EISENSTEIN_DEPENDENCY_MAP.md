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

### Remaining exceptional-prime boundary

The theorem interfaces and main proof entry points have been checked. The arithmetic details inside all three cyclotomic PID proofs, the full regular-prime proof, and the full exponent-5 descent still require a dedicated cross-check against the classical arguments before this branch can be marked complete.

## 4. S3 status

S3 remains PARTIALLY_SOURCE_AUDITED. This pass clarifies the modular-curve/Eisenstein mechanism, the local inertia/branch-swap contradiction, and the way the small exponents are discharged. It does not close every transitive custom dependency or complete the primary-literature comparison.
