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

The inspected solution's core consumes five distinct theorem-level inputs:

| Input | Mathematical role |
|---|---|
| EisensteinQuotientInvariantsFiniteAt | Finiteness of the rational/Galois-invariant part of the Eisenstein quotient of J0(p). |
| CuspidalClassSurvives | Nonvanishing of the cuspidal divisor class in the Eisenstein quotient. |
| MazurQuotientSpecialization | Prime-dependent specialization maps and the injectivity/killing properties used in the Eisenstein-quotient argument. |
| TateCuspCriterion | Converts local j-invariant and Vêlu-quotient valuations into cusp / non-identity-component alternatives. |
| ModuliPoint / moduliPointExists_jQuotVelu_of_mult_two | Supplies a degree-one place fixed by arithmetic Galois with the required positive orders of the two j-differences. |

Hecke-operator commutativity and degree-one cusp-place identities support these five contracts; they are not additional members of the five-input interface. The proof obtains powers of 2 and 3 that annihilate the image of one divisor class in the Eisenstein quotient. Their coprimality forces that class to vanish. The auxiliary ell then forces the image of the cuspidal class to vanish, contradicting CuspidalClassSurvives.

The five input wrappers and their deeper implementation graphs are not fully audited. In particular, the finite-generation/torsion foundation, cuspidal-class disjointness, door-v2 specialization construction, and Vêlu valuation arguments remain open below this bounded root contract.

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

## 8. Direct content-bearing support crosswalk

The selected contracts, proof bodies and definitions below were fetched at the immutable external revision recorded at the top of this matrix. They close the direct source crosswalk beneath the specialised Mazur/Eisenstein input and the critical-centre p=2 argument. Twenty-one theorem/solution pairs and five definitions are pinned in `data/source-pins.json` and `references/PINNED_SOURCES.md` §122. The degree-one ModuliPoint pair was already pinned and is included in this matrix for completeness.

| Proof-spine group | Theorem contract | Wrapper SHA | Solution source | Solution SHA | Role |
|---|---|---|---|---|---|
| `eisensteinQuotientInvariantsFiniteAt...of_fg_of_isTorsion` | `Theorems/Thm_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar_of_fg_of_isTorsion.lean` | `2db2c94a33da372d748d9d447332761553075216` | `P2M/Sol/S_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar_of_fg_of_isTorsion.lean` | 64ad79223d5aacd99cb6eafa4abfea60ad08a399 |
| `cuspidalClassSurvives...of_inputs` | `Theorems/Thm_ModularCurve_cuspidalClassSurvives_heckeModuleBar_of_inputs.lean` | `9601de53c08ce803933bb3cea57ec742baa8c502` | `P2M/Sol/S_ModularCurve_cuspidalClassSurvives_heckeModuleBar_of_inputs.lean` | 63c3b4a6ba141e13561fb9e71ae33251d4222d19 |
| `eisensteinIdeal_smul_cuspidalClass` | `Theorems/Thm_ModularCurve_eisensteinIdeal_smul_cuspidalClass_heckeModuleBar.lean` | `34f4e25e2e7b3516bb26b6a54ffce72d407fd1ea` | `P2M/Sol/S_ModularCurve_eisensteinIdeal_smul_cuspidalClass_heckeModuleBar.lean` | f9298012564dd0c1f2b6b6bd181358e20fa205bc |
| `eisensteinKernelSubmodule_disjoint_eisensteinTorsion` | `Theorems/Thm_ModularCurve_eisensteinKernelSubmodule_disjoint_eisensteinTorsion_heckeModuleBar.lean` | `322627667c6b5a034178f524aea5e27070babe30` | `P2M/Sol/S_ModularCurve_eisensteinKernelSubmodule_disjoint_eisensteinTorsion_heckeModuleBar.lean` | 86b71e3b426f307d50e7824fc2f18a8dc541e5c9 |
| `mazurQuotientSpecialization...doorV2` | `Theorems/Thm_ModularCurve_mazurQuotientSpecialization_heckeModuleBar_of_doorV2.lean` | `8ac0876bdb2f4948c258d4b978f7f3efd65cf5e7` | `P2M/Sol/S_ModularCurve_mazurQuotientSpecialization_heckeModuleBar_of_doorV2.lean` | 20170f2d0de50a6b528b2aa4db3fdef2c3fd2a34 |
| `exists_jZeroGoodReductionSpecialization_doorPredicates` | `Theorems/Thm_ModularCurve_exists_jZeroGoodReductionSpecialization_doorPredicates.lean` | `df7ff12c66cfed943d6a7a354acc3c0a444b5b74` | `P2M/Sol/S_ModularCurve_exists_jZeroGoodReductionSpecialization_doorPredicates.lean` | 27e11aae2b96f7c0ba93e25cdf4fc5be862b7992 |
| `exists_jKummerRow_admissibleChain...v5` | `Theorems/Thm_ModularCurve_exists_jKummerRow_admissibleChain_bounded_heckeModuleBar_v5.lean` | `49c5ee36b51a3f220878622b87894f84e0b7d913` | `P2M/Sol/S_ModularCurve_exists_jKummerRow_admissibleChain_bounded_heckeModuleBar_v5.lean` | c195b82774152561e7b02f9fa77f19db1b8f289b |
| `eisensteinQuotientRational_isTorsion` | `Theorems/Thm_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar.lean` | `d1397b4a786ab8b8183f8d7d6e7513b8194d4958` | `P2M/Sol/S_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar.lean` | 0c0b32a71499702136da3547615671d819912198 |
| `eisensteinQuotientRational_isTorsion...of_perPrimeFinite` | `Theorems/Thm_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar_of_perPrimeFinite.lean` | `60ead3cc368f484f6620cfcaed5d81f7f8637fb0` | `P2M/Sol/S_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar_of_perPrimeFinite.lean` | 454492f9a51b6481ab98e8d3ce842e6656760fdf |
| `heckeDivBar_cuspidalDivisor` | `Theorems/Thm_ModularCurve_heckeDivBar_cuspidalDivisor_of_prime.lean` | `28c7449a6c1d483406bab16512d6f979b74b5d69` | `P2M/Sol/S_ModularCurve_heckeDivBar_cuspidalDivisor_of_prime.lean` | d1780e42d832598b2c70051d9248edd1d34d0c6b |
| `heckeDivBar_cuspidalDivisor_self` | `Theorems/Thm_ModularCurve_heckeDivBar_cuspidalDivisor_self_of_prime.lean` | `cb3373b4e90b1ecb9319b2b70b5eb6deb1c9043c` | `P2M/Sol/S_ModularCurve_heckeDivBar_cuspidalDivisor_self_of_prime.lean` | 4075f691e7f8cdd246c563bc92c28baf957ddab2 |
| `heckePic0Bar_cuspidalClass` | `Theorems/Thm_ModularCurve_heckePic0Bar_cuspidalClass.lean` | `02f20507603a1d3655173781c09fa0cc605980a6` | `P2M/Sol/S_ModularCurve_heckePic0Bar_cuspidalClass.lean` | 4b2a46fe2f546473f3eb3746e11532f89b3d0f88 |
| `heckePic0Bar_cuspidalClass_self` | `Theorems/Thm_ModularCurve_heckePic0Bar_cuspidalClass_self.lean` | `399c07644d39ee42d6d64f50026a01421c874705` | `P2M/Sol/S_ModularCurve_heckePic0Bar_cuspidalClass_self.lean` | 11b346e690a434cd078a09f018ce7f94ebbe7dbd |
| `velu-discriminant` | `Theorems/Thm_WeierstrassCurve_veluQuotient_oddOrderSummingSet_discriminant_prod_veluU_pow.lean` | `d3a11369d406cc8dd079c62cb68ef15f8ebc53e4` | `P2M/Sol/S_WeierstrassCurve_veluQuotient_oddOrderSummingSet_discriminant_prod_veluU_pow.lean` | 0c42a9282f1033d6d64cc213bb1f7c7c52b17d1e |
| `velu-product-valuation` | `Theorems/Thm_WeierstrassCurve_valuation_prod_veluU_oddOrderSummingSet_of_multiplicative.lean` | `1172edb13853373e316d635746fb06321b1872d4` | `P2M/Sol/S_WeierstrassCurve_valuation_prod_veluU_oddOrderSummingSet_of_multiplicative.lean` | ab3a0dd4ff56f94ffde05be3e8aa3101d9c6929d |
| `velu-c4-valuation` | `Theorems/Thm_WeierstrassCurve_valuation_veluQuotient_oddOrderSummingSet_c4_of_multiplicative.lean` | `ea773524e0a277cc460da87cb4b9e59932f86057` | `P2M/Sol/S_WeierstrassCurve_valuation_veluQuotient_oddOrderSummingSet_c4_of_multiplicative.lean` | 3cc425db800fb824f7030fb6592f50b7f6b8dde8 |
| `criticalCentre` | `Theorems/Thm_WeierstrassCurve_exists_criticalCentre_of_multiplicativeReduction.lean` | `72a10fb796ab0b6100d5d0d7e307722fcc00012d` | `P2M/Sol/S_WeierstrassCurve_exists_criticalCentre_of_multiplicativeReduction.lean` | e3a454fddddd39651f2791c4a538ec90c9e926d4 |
| `valuation-pow-torsion` | `Theorems/Thm_WeierstrassCurve_valuation_pow_eq_of_torsion_of_not_inZeroComponentAt.lean` | `2abcea2bade6b27952678df48b5fe02d9b888cab` | `P2M/Sol/S_WeierstrassCurve_valuation_pow_eq_of_torsion_of_not_inZeroComponentAt.lean` | 94e0bb0c302237deddfc439eca64e6321c1f553c |
| `discriminant-critical-centre` | `Theorems/Thm_WeierstrassCurve_valuation_discriminant_eq_of_criticalCentre.lean` | `4258bbee3a3bf608dc124fb3105a45116f2f78d0` | `P2M/Sol/S_WeierstrassCurve_valuation_discriminant_eq_of_criticalCentre.lean` | 44b470a7f315fed83d13d4896c70308bb1754d63 |
| `branch-ne-addition` | `Theorems/Thm_WeierstrassCurve_inZeroComponentAt_add_of_level_eq_of_branch_ne.lean` | `9fd9e11ec7f60c7347b5fe9acf78e6f7013e8b18` | `P2M/Sol/S_WeierstrassCurve_inZeroComponentAt_add_of_level_eq_of_branch_ne.lean` | 3d072d79d3734a624a6571e2af048f28b902b5d6 |

Five supporting definitions:

| Definition | Blob SHA | Role |
|---|---|---|
| `Definitions/Def_ModularCurve_JZeroGoodReductionV2.lean` | `1e38caad7bad75b851724e5f6d8bf91688ed26fa` | Specialization datum: Pic⁰ map, inertia/Frobenius compatibility and torsion behavior. |
| `Definitions/Def_ModularCurve_StepThreeDoorPredicates.lean` | `d334d837c36c1223b055d934fe38c79ee9f2817c` | Predicates for torsion bijectivity, Pic⁰ torsion, Raynaud and cusp rule. |
| `Definitions/Def_MazurAdmissible_GaloisModule.lean` | `f97a1aafbc240bb60d21be894f8e175983ef95ce` | Open Galois action and admissible trivial/cyclotomic filtration with q-sized factors. |
| `Definitions/Def_ModularCurve_JZeroNeronPrimaryTorsionSheaf.lean` | `3b44af7bb798e21de036d4460c89e4a07688d13a` | Néron/Fppf q-primary torsion sheaf, Hopf models, Kummer rows and H⁰/H¹ pins. |
| `Definitions/Def_ModularCurve_FppfKummerInterface.lean` | `56ec2f71e1fd1b44008a5dac5551755e42d46d86` | Kummer row interface linking torsion groups and Fppf cohomology. |

### 8.1 Finite Eisenstein invariants

`eisensteinQuotientInvariantsFiniteAt_heckeModuleBar` reduces finiteness to the rational Galois-invariant subgroup. The `...of_fg_of_isTorsion` proof uses finite generation of the closure and pointwise torsion. For a finitely generated torsion abelian group it takes the product of the orders of a finite generating set, obtains a common annihilator N, views the group as a finite `ZMod N`-module and concludes finiteness.

The rational-torsion input is constructed through `KummerPackageV5`. For each relevant prime q dividing `(p−1)/gcd(12,p−1)`, the package produces an open Galois action on q-primary Eisenstein torsion, an admissible filtration with q-sized successive quotients and trivial/cyclotomic steps, and bounds on Fppf H¹ plus filtration-growth and H⁰. The odd-q construction uses `JZeroNeronPrimaryTorsionSheaf`; q=2 has a separate route. The rational-torsion theorem combines these packages with primary stabilization, a q-power quotient/H¹ bound, locally-torsion detection and a nonzero Hecke scalar from the Eisenstein ideal.

The Néron/Fppf structure records finite-flat Hopf algebras, generic and special-fibre point functors, Kummer rows, a short exact sheaf sequence and cardinality pins for H⁰, H¹ and Eisenstein/toric primary parts. The constructors below this structure—`hasJZeroNeronPrimaryTorsionSheaf_of_dvd`, `jZeroNeronTorsionSheaf_device_v5`, `jZeroNeronTorsionSheaf_growth_v5`, `jZeroNeronTorsionSheaf_h0_bounded_v5` and `exists_openAction_admissibleChain_eisensteinPrimaryTorsionBar`—remain a named material boundary.

### 8.2 Cuspidal class survival

The survival proof assembles three results: the cuspidal class is nonzero; the Eisenstein ideal annihilates it; and the Eisenstein-kernel submodule is disjoint from relevant torsion. The annihilation proof computes the Hecke action on the cuspidal divisor: for ℓ≠p the action is multiplication by `1+ℓ`, while the p-self action is identity. Separate `heckePic0Bar` results transfer these divisor identities to the Pic⁰ cuspidal class.

### 8.3 Specialization and the Vélu/Tate cusp bridge

`JZeroGoodReductionSpecialization` contains a surjective Pic⁰ specialization map, Hecke compatibility, inertia invariance, Frobenius compatibility, prime-to-ℓ torsion-kernel injectivity and a special-fibre relation. The door-v2 package consumes `TorsBijFor`, `FTorsionFor`, `RaynaudFor` and `CuspRuleFor`, constructs the quotient map from the Eisenstein quotient to special-fibre Pic⁰, and translates Raynaud and cusp rules into kernel-image statements.

The door-predicate constructor builds the characteristic-ℓ fibre model from modular-polynomial data: Kronecker congruence, symmetry and separability, cusp chart/integral-closure data, reduction inputs and preservation of principal divisors. From this fibre model it obtains Pic⁰ specialization, prime-to-ℓ torsion bijectivity, finite Pic⁰ torsion, Raynaud data and the cusp specialization rule. Lower `CharPModel.FibreModel` constructors and their Raynaud/PlaceSpecialization support remain open.

The degree-one place selector `moduliPointExists_jQuotVelu_of_mult_two` uses the fixed torsion point and modular-polynomial root-multiplicity-one argument to produce a Galois-fixed degree-one place with positive orders of the required j-differences. The Tate cusp criterion uses the Vélu discriminant identity `Δ(V)·(∏U)^4=Δ(W)^p`, the two valuation branches for `∏U`, and unit valuation of the Vélu quotient c₄. It concludes `ν(jQuot)=ν(jInt)^p` or `ν(jQuot)^p=ν(jInt)` according as the point lies in the identity component or not.

### 8.4 Local p=2 valuation and branch interface

The critical-centre constructor produces node coordinates fixed by inertia, with `ν(b₂+12x₀)=1` and node-equation valuation below one. The discriminant identity identifies `ν(Δ)` with the node-equation valuation. The torsion valuation theorem derives a power relation between torsion-point distance from the centre and `ν(Δ)`. The branch-ne addition theorem supplies the local chord criterion.

Together with the already-pinned Frey-specific wrappers, the inertia argument uses `X^p−2^m` with `p∤m` to produce an inertia element moving a radical; the decomposition argument uses `a≡3 (mod 8)` and a Frobenius/decomposition element for the branch-swap relation. The lower field-automorphism lift and `NodeChord` slope/residue group-law dependencies remain open.

**S3 remains PARTIALLY_SOURCE_AUDITED.** This crosswalk closes selected direct theorem-to-proof interfaces, not lower Néron/Fppf and characteristic-ℓ fibre-model constructors, local p=2 field/NodeChord support or classical hypothesis comparison. No external Lean 4.33.1 rebuild is claimed.