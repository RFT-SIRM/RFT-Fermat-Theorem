# Source audit: FLT stages S1–S3

**Snapshot:** 27 December 2026  
**External proof source:** anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2  
**External Mathlib:** leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d

This is a static source audit of the exact pinned Lean files. It is not a local replay of the external development and not a complete independent classical proof.

## Status

| Stage | Audit status | Remaining boundary |
|---|---|---|
| S1 — target and exponent reduction | **Source-audited** | Exact target and reduction chain inspected. |
| S2 — Frey package | **Source-audited** | Normalization, models, Δ, c₄ and semistability criterion inspected; full conductor analysis remains open. |
| S3 — residual irreducibility | **Partially source-audited** | Exact predicate, cofixed-line reduction, mod-8 and small-prime branches inspected; full p ≥ 17 dependency graph remains open. |

## S1 — target and exponent reduction

The external theorem fermat_last_theorem in Theorems/Thm_fermat_last_theorem.lean states, for natural n with 3 ≤ n and positive natural a,b,c:

    a ^ n + b ^ n ≠ c ^ n

FinalCheck.lean derives Mathlib's FermatLastTheorem from this positive-natural form.

At the pinned Mathlib revision:
- FermatLastTheoremWith R n is the fixed-exponent statement over a semiring;
- FermatLastTheoremFor n is the natural-number specialization;
- FermatLastTheorem quantifies over every n ≥ 3;
- fermatLastTheoremFor_iff_int connects the natural and integer forms.

The key reduction theorem is FermatLastTheorem.of_odd_primes in Mathlib/NumberTheory/FLT/Four.lean. It applies:

    Nat.four_dvd_or_exists_odd_prime_and_dvd_of_two_lt h

Thus, for n > 2, either 4 divides n, or an odd prime p divides n. FermatLastTheoremWith.mono transfers the no-solution statement from that divisor exponent to n. The exponent-four branch is handled by fermatLastTheoremFour.

The external top-level proof then treats the odd prime p:
- p ≥ 5 is sent to FreyPackage.fermatLastTheoremFor_of_five_le;
- the remaining odd prime is p = 3, handled by Mathlib's fermatLastTheoremThree.

The logical reduction is therefore:

    n ≥ 3
      -> 4 | n, or an odd prime p | n
      -> exponent 4, or odd prime p
      -> exponent 3, or p ≥ 5
      -> Frey-package contradiction for p ≥ 5

The exponent-three and exponent-four results are separate Mathlib theorems, not hidden inside the Frey argument.

**S1 result:** source-audited.

## S2 — Frey package and integral model

Definitions/Def_FLTPrelim_FreyPackage.lean defines a package containing:
- nonzero integers a,b,c;
- prime p ≥ 5;
- a^p+b^p=c^p;
- gcd(a,b)=1;
- a ≡ 3 (mod 4);
- b ≡ 0 (mod 2).

The package also derives gcd(a,c)=gcd(b,c)=1.

FreyPackage.of_counterexample normalizes an arbitrary nonzero integer counterexample:
1. remove gcd(a,b), using the equation and prime exponent to cancel the common factor from c as well;
2. arrange b even, by retaining the pair, swapping a,b, or changing the signs/order to (a,-c,-b);
3. arrange a ≡ 3 (mod 4), using the parity and coprimality already obtained.

These are operative hypotheses: they provide integrality of the selected Weierstrass model and feed the local argument at 2.

The selected Weierstrass coefficients are:

    a₁ = 1
    a₂ = (b^p - 1 - a^p) / 4
    a₃ = 0
    a₄ = -a^p b^p / 16
    a₆ = 0

The source proves that the integral model maps to the rational model under ℤ → ℚ. Do not silently replace this model with a different short model without proving the change of variables and integrality.

The pinned discriminant identities are:

    Δ(E_P) = (abc)^(2p) / 2^8
    2^8 · Δ(E_P^int) = (abc)^(2p)

Hence the integral discriminant is nonzero, and a prime dividing it must divide abc.

The integral invariant is:

    c₄ = a^(2p) + a^p b^p + b^(2p)
       = c^(2p) - (ab)^p

Using the coprimality relations, the source proves that a prime q dividing abc does not divide c₄.

The exact formal semistability predicate is:

    ∀ q : ℕ, q.Prime → q ∣ Δ → ¬ q ∣ c₄

The Frey-model proof shows this directly: q | Δ implies q | abc, while q ∤ c₄. FreyPackage.frey_isModular then applies WeierstrassCurve.modularity_of_semistableModel to that integral model.

The project's IsModular predicate means agreement of the good-prime Frobenius traces with coefficients of a normalized weight-two eigenform. It must not be silently strengthened to unrestricted modular parametrization or L-function statements.

**S2 result:** source-audited through construction, invariants and semistability. The full conductor and modularity-lifting dependencies remain open.

## S3 — residual irreducibility: partial audit

GaloisRepIsIrreducible in Definitions/Def_FLTPrelim_GaloisRep.lean means the p-torsion module is nontrivial and every Galois-stable F_p-submodule is either zero or the whole module. This is irreducibility of E_P[p]; absolute irreducibility is separately derived where a lifting theorem requires it.

HasGaloisStableCofixedLine means a nonzero proper stable submodule N with σx−x ∈ N for every σ and x; equivalently, the quotient has trivial Galois action. The inspected frey_reducible_hasCofixedLine proof gets a nonzero proper stable submodule from reducibility, applies a fixed/cofixed dichotomy, and rules out the fixed branch using frey_torsion_fixed_eq_zero.

The Mazur_Frey dispatcher first checks a = 3 in ZMod 8:
- the special branch a ≡ 3 (mod 8) uses a local argument at 2, multiplicative reduction, inertia action and a branch-swap element;
- the general branch invokes the non-cofixed-line arguments for large or exceptional p.

The small prime cases are separate:
- p=5: the source describes a self-contained descent in ℤ[(1+√5)/2];
- p=7,11,13: the regular-prime/Kummer route, together with principal-ideal results for the associated cyclotomic integer rings.

The corresponding no-cofixed-line results are discharged by contradiction with the already-proved FermatLastTheoremFor p. These are not generic geometry arguments about E[p].

For p ≥ 17, FreyPackage.frey_no_cofixed_large is the substantial branch. Its proof file has 1,451 lines and uses results about torsion, valuations, inertia/Frobenius, Néron-model components, modular curves, their Jacobians and an Eisenstein-quotient argument. The inspected beginning constructs the hypothetical cofixed submodule and starts local analysis at 2 and 3; the inspected middle develops cyclotomic/Frobenius constraints; the inspected end gives an injection forcing p² ≤ p, contradiction. The upstream proof-path identifies a specialized global input, WeierstrassCurve.mazurStepThree_not_inZeroComponentAt.

**Important limitation:** the entire 1,451-line proof and its full imported dependency graph were not audited in this pass. S3 is therefore **partially audited**, not complete.

### S3 remaining obligations

1. Audit the full p ≥ 17 proof and all imported theorem wrappers.
2. Inspect WeierstrassCurve.mazurStepThree_not_inZeroComponentAt and its modular-curve/Néron-model dependencies.
3. Complete the fixed/cofixed dichotomy and local inertia argument at 2.
4. Check the exact Kummer and cyclotomic PID dependencies for p=7,11,13.
5. Compare the restricted formal statements with their primary-paper counterparts.

## Evidence boundary

“Source-audited” means that the exact pinned source files and declarations were opened and cross-referenced. It does not mean that the external project was rebuilt locally. The local RFT Lean project remains a statement bridge only. The external full build, Comparator sequence and independent-kernel replay have not been run by this repository.


## S3 focused dependency record — specialized Mazur/Eisenstein step

The p≥17 branch does not rely on a generic irreducibility slogan. In the inspected large-prime proof, a hypothetical Galois-stable cofixed line is transported to a subgroup NA of the p-torsion with cardinality p. The proof extracts a nonzero point outside NA, controls the determinant action through the cyclotomic character, and uses local information at 2 and 3 to exclude membership in the relevant identity components. For other bad primes it uses the local multiplicative-reduction dichotomy together with a finite-field point-count bound over F3; the auxiliary estimate in the proof is #E(F3) ≤ 10. The final finite-group comparison yields p² ≤ p, contradicting primality of p.

The critical specialized input is `WeierstrassCurve.mazurStepThree_not_inZeroComponentAt`. Its wrapper and proof file are now pinned separately in the source registry. The proof's core combines:
- finiteness of invariants in the Eisenstein quotient;
- survival of the cuspidal class in the Hecke-module quotient;
- specialization of the Mazur quotient;
- a Tate cusp criterion for the selected quotient point;
- degree-one places and Galois action on cusp classes.

This establishes the role of the theorem in the large-prime branch; it does not yet audit all imported Hecke, modular-curve, Jacobian and Néron-model dependencies. S3 remains `PARTIALLY_SOURCE_AUDITED`.

| Source file | Blob SHA | Audit role |
|---|---|---|
| `Theorems/Thm_WeierstrassCurve_mazurStepThree_not_inZeroComponentAt.lean` | `e2907ace6e782134912a095b84f4d5f9ba9ec1fd` | S3 specialized Mazur/Eisenstein theorem wrapper: exclusion from the identity component at the residual prime |
| `P2M/Sol/S_WeierstrassCurve_mazurStepThree_not_inZeroComponentAt.lean` | `487cb23e86902f431d7cebdd9211b5c40653f0a7` | S3 proof of the specialized Mazur/Eisenstein step via J0(p), cuspidal class, Eisenstein quotient and Tate cusp criterion |


## S3 second-pass dependency map

The dedicated [S3 dependency map](S3_MAZUR_EISENSTEIN_DEPENDENCY_MAP.md) records the inspected custom modules beneath the specialised Mazur/Eisenstein theorem, the inertia/branch-swap argument at 2, and the exceptional-prime dispatch. It distinguishes inspected theorem interfaces from the still-open transitive proof graphs; S3 remains partially source-audited.


## S3 third-pass audit — exponent 5 and regular-prime exceptions

The source-body pass now covers the exceptional-prime theorem wrappers and their solution modules at the pinned external revision:

- p=5: Thm_fermatLastTheoremFive / S_fermatLastTheoremFive. The proof implements a pair-coordinate model of Z[φ], its conjugation and norm, unit classification through powers of φ/Fibonacci coordinates, fifth-power extraction, a finite ZMod 25 case, and two separate infinite descents. The descent data Desc1 and Desc2 are each mapped to a new datum with smaller positive integer parameter d; induction on d.toNat rules out both.
- p=7,11,13: their solution modules each call flt_regular; each first proves that the corresponding cyclotomic integer ring is a PID, then converts class number one to the required coprimality with the class-group cardinality.
- The p=7,11,13 PID proofs use Minkowski bounds 4, 58 and less than 307 respectively. The p=11 proof supplies an explicit residue-map/generator certificate above 23; the p=13 proof supplies explicit principal-prime certificates above 3, 13, 53, 79, 131 and 157, with finite interval dispatches for the remaining candidates.
- The common regular-prime proof defines regularity by p-coprimality with the cyclotomic class-group cardinality and contains both Case I (p does not divide xyz) and Case II (p divides xyz), with Kummer's lemma as the critical unit-power input. The direct code architecture agrees with Best et al.'s published 2025 regular-prime formalization, which explicitly describes Kummer's lemma and its Hilbert 90–94 proof route.
- The p=5 coefficient-extraction identities agree structurally with the Dirichlet-style quintic descent in Ribenboim's exposition over Q(√5). The exact literature records are now included in references/PRIMARY_SOURCES.md.

The targeted proof bodies and all 16 wrapper/solution/PID source files listed in the S3 dependency map are already pinned in data/source-pins.json; no upstream source files were copied into this repository. This pass does not complete an independent line-by-line reconstruction or rebuild the external project.

S3 remains **PARTIALLY_SOURCE_AUDITED**. The large-prime p≥17 graph below the four specialised Mazur inputs, the transitive valuation/critical-centre graph at 2, and the complete hypothesis-by-hypothesis comparison with the primary literature remain open.

## S3 fourth pass — direct Mazur/Eisenstein and p=2 support crosswalk

The direct proof-body layer beneath the specialised large-prime step is now inspected and pinned: finite Eisenstein invariants from finite generation plus torsion; the Kummer–Néron/Fppf torsion mechanism and admissible q-primary filtration; cuspidal-class survival from Hecke divisor identities and Pic⁰ transfer; characteristic-ℓ fibre-model specialization and its torsion/Raynaud/cusp-rule fields; the degree-one modular-polynomial place selector; and the Vélu/Tate valuation criterion. Exact wrapper and solution SHAs are in [PINNED_SOURCES.md §122](../references/PINNED_SOURCES.md).

The p=2 direct layer is also mapped: critical-centre existence, discriminant/node valuation identity, torsion-point valuation-power theorem and branch-ne chord-addition criterion. Together with the already pinned Frey-specific inertia and branch-swap proofs, these identify the remaining field-automorphism lift and NodeChord slope/residue dependencies.

**Remaining S3 boundary:** lower Néron/Fppf/Kummer sheaf constructors and H⁰/H¹ growth; characteristic-ℓ fibre-model/Raynaud/PlaceSpecialization constructors; local inertia-field and NodeChord support; and exact classical hypothesis comparison. These are material open gates, not generic import-count targets. S3 remains `PARTIALLY_SOURCE_AUDITED`; no external Lean 4.33.1 rebuild is claimed.