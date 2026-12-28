# S3 root evidence matrix — residual irreducibility

**External source:** anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2  
**External Mathlib:** leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d  
**Snapshot:** 28 December 2026

## Scope and evidence boundary

This matrix records the theorem contracts and mathematical composition of the S3 root argument. It is a static audit of selected exact source files at the immutable upstream revision. It is not a local Lean 4.33.1 rebuild, an exhaustive transitive import audit, or a complete comparison with every classical source.

The S3 status remains **PARTIALLY_SOURCE_AUDITED**. The root route below is now explicit; deeper dependencies beneath the specialised Mazur/Eisenstein inputs and the p = 2 valuation/critical-centre argument remain open.

## 1. Exact meaning of the target predicate

The source acts on the p-torsion module of the Frey elliptic curve over the algebraic closure of Q.

In Definitions/Def_FLTPrelim_GaloisRep.lean, GaloisRepIsIrreducible is defined as the conjunction of:

1. the p-torsion module is nontrivial; and
2. every Galois-stable ZMod p-submodule is either zero or the whole module.

The companion definition HasGaloisStableCofixedLine in Definitions/Def_FLTPrelim_CofixedLine.lean is the existence of a Galois-stable, nonzero, proper submodule N such that every Galois element acts trivially on the quotient by N, expressed by sigma • x - x in N for every sigma and x. Since the p-torsion module has cardinality p squared, a nonzero proper submodule has cardinality p. The term “cofixed line” therefore refers to this one-dimensional submodule in the two-dimensional p-torsion module.

The file-level definitions are the authoritative conventions; this summary does not replace their Lean types.

## 2. Root theorem and exact case split

| Declaration | Exact source file | Contract / role |
|---|---|---|
| FreyPackage.Mazur_Frey | Theorems/Thm_FreyPackage_Mazur_Frey.lean | For a Frey package P, proves GaloisRepIsIrreducible (K := AlgebraicClosure Q) Q P.freyCurve P.p. |
| frey_reducible_hasCofixedLine | Theorems/Thm_FreyPackage_frey_reducible_hasCofixedLine.lean | Converts failure of the irreducibility predicate into a Galois-stable cofixed line. |
| frey_no_cofixed_large | Theorems/Thm_FreyPackage_frey_no_cofixed_large.lean | For 17 ≤ P.p, rules out a Galois-stable cofixed line. |
| Mazur_Frey_of_a_mod_eight | Theorems/Thm_FreyPackage_Mazur_Frey_of_a_mod_eight.lean | Under (P.a : ZMod 8) = 3, proves the irreducibility predicate by excluding a cofixed line. |
| frey_no_cofixed_of_a_mod_eight | Theorems/Thm_FreyPackage_frey_no_cofixed_of_a_mod_eight.lean | Under the same congruence, rules out a cofixed line using the local argument at 2. |
| frey_no_cofixed_small | Theorems/Thm_FreyPackage_frey_no_cofixed_small.lean | Excludes a cofixed line when p is 5, 7 or 13, by contradiction with the corresponding already-proved FLT theorem. |
| frey_no_cofixed_eleven | Theorems/Thm_FreyPackage_frey_no_cofixed_eleven.lean | Excludes a cofixed line when p = 11, by contradiction with the already-proved exponent-11 FLT theorem. |

The proof of FreyPackage.Mazur_Frey first splits on (P.a : ZMod 8) = 3.

- In the congruence branch it calls Mazur_Frey_of_a_mod_eight.
- In the other branch it assumes reducibility, applies frey_reducible_hasCofixedLine, and uses the finite exponent trichotomy
  (p = 5 or p = 7 or p = 13) or p = 11 or 17 ≤ p.
  These cases are discharged by frey_no_cofixed_small, frey_no_cofixed_eleven, and frey_no_cofixed_large, respectively.

The trichotomy follows from primality and the Frey-package bound p ≥ 5. It is a finite split in the source, not an appeal to an unrestricted version of Mazur's theorem.

## 3. The reducibility-to-cofixed-line bridge

The exact declaration FreyPackage.frey_reducible_hasCofixedLine takes the negation of GaloisRepIsIrreducible and concludes HasGaloisStableCofixedLine.

Its inspected proof:

1. uses the elliptic-curve discriminant and the algebraically closed torsion-cardinality theorem to establish that the p-torsion module is nontrivial and has cardinality p squared;
2. unfolds the definition of irreducibility and extracts a nonzero proper stable submodule N;
3. applies frey_stable_submodule_fixed_or_cofixed;
4. rules out the fixed-action branch by frey_torsion_fixed_eq_zero, using N not equal to zero;
5. returns the cofixed branch.

This is a Frey-specific representation argument. It does not assert that every reducible representation in an arbitrary setting has the same form without the stated module and Galois-action hypotheses.

## 4. The p ≥ 17 branch and the specialised Mazur/Eisenstein step

The large-prime wrapper frey_no_cofixed_large has the exact contract:

(P : FreyPackage) → 17 ≤ P.p → ¬ HasGaloisStableCofixedLine (K := AlgebraicClosure Q) Q P.freyCurve P.p.

The inspected 1,451-line solution begins by assuming a cofixed submodule N of E[p]. Using the p-torsion cardinality p squared, it regards N as an additive subgroup NA of cardinality p and chooses a p-torsion point outside NA. It then derives the local information at 2 and 3 from the Frey discriminant and c4 divisibility predicates. At the auxiliary prime 3, the proof uses the finite-field point-count upper bound #E(F3) ≤ 10, obtained by an injection into the ten elements of Option (F3 × F3). It does not use that bound as a newly claimed Hasse estimate.

A separate finite-prime/filtration argument supplies an auxiliary prime ell distinct from p, with ell dividing the discriminant but not c4. The proof then invokes the specialised theorem WeierstrassCurve.mazurStepThree_not_inZeroComponentAt to show that the selected Galois-fixed p-torsion point is not in the identity component at a valuation above ell. This is one proof-critical input in the large-prime contradiction; it is not the entire large-prime proof by itself.

### Exact specialised theorem contract

The wrapper Theorems/Thm_WeierstrassCurve_mazurStepThree_not_inZeroComponentAt.lean assumes:

- p is prime and p is outside {2, 3, 5, 7, 13};
- W is an integral Weierstrass curve with nonzero discriminant;
- Q is a point on W over the algebraic closure of Q, fixed by every Q-automorphism, of additive order exactly p;
- 2 and 3 both divide Delta(W), neither divides c4(W), and Q avoids the identity component at every valuation over either prime;
- ell is prime, ell ≠ p, ell divides Delta(W), and ell does not divide c4(W);
- A is a valuation subring lying over ell.

It concludes that Q is not in the identity component at A.

### Internal mathematical inputs of the specialised argument

The inspected solution's core takes four substantive inputs:

| Input | Mathematical role |
|---|---|
| EisensteinQuotientInvariantsFiniteAt | Finiteness of the rational/Galois-invariant part of the Eisenstein quotient of J0(p). |
| CuspidalClassSurvives | Nonvanishing of the cuspidal divisor class in the Eisenstein quotient. |
| MazurQuotientSpecialization | Prime-dependent specialization maps and the injectivity/killing properties used in the Eisenstein-quotient argument. |
| TateCuspCriterion | Converts local j-invariant and Vêlu-quotient valuations into cusp / non-identity-component alternatives. |

It also uses Hecke-operator commutativity, degree-one cusp-place identities, and a degree-one place fixed by arithmetic Galois with the required positive orders of the two j-differences. The proof obtains powers of 2 and 3 that annihilate the image of one divisor class in the Eisenstein quotient. Their coprimality forces that class to vanish. The auxiliary ell then forces the image of the cuspidal class to vanish, contradicting CuspidalClassSurvives.

The four input wrappers and their deeper implementation graphs are not fully audited. In particular, the finite-generation/torsion foundation, cuspidal-class disjointness, door-v2 specialization construction, and Vêlu valuation arguments remain open below this bounded root contract.

## 5. The separate local branch at 2

When (P.a : ZMod 8) = 3, the proof does not go through the p ≥ 17 Mazur/Eisenstein dispatcher. It uses a local argument at 2.

The source constructs M, the subgroup of p-torsion points in the identity component at a valuation A over 2. Multiplicative reduction follows from 2 dividing Delta and 2 not dividing c4. The proof establishes:

1. M is proper, by producing a p-torsion point outside the identity component;
2. inertia acts trivially on the quotient by M, using the local inertia/identity-component compatibility theorem;
3. inertia acts nontrivially on some p-torsion point;
4. a decomposition-group element swaps the two relevant component branches in the sense that for every point x outside M, sigma • x + x is in M.

The inertia nontriviality theorem frey_exists_inertia_not_fixed_at_two uses the valuation identity for torsion points and a Kummer polynomial X^p - 2^m; the formal proof obtains p not dividing m and then constructs an inertia element that does not fix the Kummer radical. The branch-swap theorem frey_exists_decomposition_branch_swap_of_a_mod_eight uses a Frobenius element in the decomposition group, the critical-centre equations, and residue calculations. Under a congruent to 3 mod 8, the relevant integral Weierstrass coefficient a2 is shown to be odd.

The generic theorem Submodule.not_exists_cofixed_line_of_inertia_and_branch_swap combines these facts on a module V over ZMod p with Nat.card V = p squared. If a hypothetical cofixed N equals M, the branch-swap and cofixed relations imply 2y is in M for y outside M, impossible because 2 is invertible for odd p. If N differs from M, two nonzero proper submodules of this two-dimensional p-torsion space have cardinality p and trivial intersection; the nonzero inertia difference lies in that intersection, a contradiction.

The contracts and proof bodies of the two Frey-specific wrappers and the generic submodule lemma were inspected. The lower valuation/critical-centre dependencies used by the inertia and branch-swap proofs remain outside this matrix.

## 6. Exceptional exponents

The exceptional cases are not discharged by the same argument:

- p = 5 uses the separate descent in the quadratic integer ring Z[(1 + sqrt(5))/2].
- p = 7, 11, 13 use the regular-prime development, with explicit cyclotomic PID/class-number-one certificates in the corresponding exponent wrappers.

The cofixed-line exclusion for these exponents is then by contradiction with the already-proved corresponding FLT theorems. The source-level exceptional-prime proof bodies are recorded in S3_MAZUR_EISENSTEIN_DEPENDENCY_MAP.md. The direct relationship of every restricted formal hypothesis to Ribenboim's exposition and the published regular-prime formalization still requires a full hypothesis-by-hypothesis comparison.

## 7. Primary-source comparison and remaining boundary

Barry Mazur's “Modular curves and the Eisenstein ideal,” Publications Mathématiques de l'IHÉS 47 (1977), 33–186, DOI 10.1007/BF02684339, is the primary structural comparator for the J0(p), Eisenstein-ideal, quotient and cuspidal-class part of the specialised input. The formal theorem here is a Frey-specific statement with additional point-order, Galois-fixedness, valuation and local component hypotheses. This matrix does not identify the formal contract with a specific theorem of Mazur or claim that the two statements are equivalent. A page-by-page and hypothesis-by-hypothesis comparison remains open.

The exceptional-prime architecture is compared structurally with Best et al. (2025) for regular primes and Ribenboim (1979) for the quintic descent; see PRIMARY_SOURCES.md. A full theorem-level comparison remains open.

### Explicit S3 closeout obligations

1. Audit only the deeper inputs beneath the four specialised Mazur/Eisenstein inputs when their mathematical role is needed to validate a specific implication.
2. Review the lower valuation and critical-centre dependencies beneath the p = 2 inertia and branch-swap proofs.
3. Complete the hypothesis-by-hypothesis comparison for p = 5 and p = 7, 11, 13 against the cited classical sources.
4. Complete the primary-source comparison of the full residual-irreducibility statement, its prime ranges and its local hypotheses.

**S3 remains PARTIALLY_SOURCE_AUDITED.** This matrix closes the root-contract map, not the full S3 dependency graph or the literature-comparison gate.
