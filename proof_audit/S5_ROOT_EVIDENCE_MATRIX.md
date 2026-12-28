# S5 root evidence matrix — conductor level to level two

**Snapshot:** 28 December 2026  
**External Lean source:** [anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2](https://github.com/anthropics/fermats-last-theorem/tree/6e837e75355538c7f80bab5b956861e86c4eacc2)  
**External Mathlib:** db584cd6d46c92f209a44c0f1c829460d327499d  
**Primary comparison:** K. A. Ribet, “On modular representations of Gal(Q̄/Q) arising from modular forms,” Inventiones Mathematicae 100 (1990), 431–476; Theorems 1.1, 5.3 and 6.1. [DOI](https://doi.org/10.1007/BF01231195) · [Author PDF](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf).

## 1. Scope and evidence boundary

This matrix records the exact public contracts and selected proof-body transitions on the S5 → S6 part of the pinned FLT development. It is a source-level audit at the named root and direct proof-support boundary. It is **not** a local Lean 4.33.1 replay, a closure of every imported theorem, or a complete independent proof.

The route starts with the Frey package P and its residual representation at exponent P.p:

1. obtain a modular representation at a conductor level;
2. remove prime divisors other than 2 and P.p;
3. remove P.p using the separate AtPNewLowering input;
4. use squarefreeness to leave a level dividing 2;
5. contradict the exact weight-two cusp-form vanishing result at levels 1 and 2.

S5 remains **PARTIALLY_SOURCE_AUDITED**. The 47-module §6.144 frontier remains deferred and is not the next batch.

## 2. Exact data contracts

### 2.1 Conductor-level predicate

FreyPackage.IsConductorLevel P N is a structure with exactly these fields:

- pos: 0 < N;
- squarefree: Squarefree N;
- support: for every prime q dividing N, (q : ℤ) divides P.a * P.b * P.c.

This is more than squarefreeness: its support clause ties every prime in the level to a bad prime of the normalized Frey package. The proof uses it to show that a prime good for the selected integral model cannot divide the conductor level. The squarefree field gives q² ∤ N for every prime q dividing N, used in both lowering steps.

Source: Definitions/Def_FreyPackage_IsConductorLevel.lean, blob 06604803cff4e4d099641459c1dfb40c0ae8f470.

### 2.2 Modular representation at level N

FreyPackage.ModularRepOfLevel P N means that there exist:

- a weight-two cusp form f on Γ₀(N), normalized and an eigenform;
- an integral Weierstrass model W of the Frey curve;
- a maximal ideal 𝔪 of the integral closure of ℤ in ℂ, containing P.p;

such that for every prime ℓ which is good for W, does not divide N, and is different from P.p, the Fourier coefficient of f is congruent to the Frobenius trace of W modulo 𝔪.

This is the formal trace-congruence package consumed by the level-lowering chain. It must **not** be strengthened to an isomorphism of Galois representations.

Source: Definitions/Def_FLTPrelim_ModularRep.lean, blob a5d3ac59296b51d65e1834af835084c94557aab2.

## 3. Conductor-level input supplied by S4

FreyPackage.modularRepOfConductorLevel (P : FreyPackage) has output:

    ∃ N : ℕ, P.IsConductorLevel N ∧ P.ModularRepOfLevel N

Its proof assembles the exact-conductor modularity result from the semistable Frey model and the restricted S4 residual-modularity/modularity-lifting routes. It supplies the input required by the rest of S5; it does not remove any prime from N.

| Source | Blob SHA |
|---|---|
| Theorems/Thm_FreyPackage_modularRepOfConductorLevel.lean | 2902b2532b3d1e60b5bff50d8de4b928b425e987 |
| P2M/Sol/S_FreyPackage_modularRepOfConductorLevel.lean | 4bb9b0ba45106d3195d208cc4706fb3f2a44a26f |

## 4. Removing a prime q different from 2 and P.p

The public theorem FreyPackage.level_lowering_odd_prime_of_conductorLevel takes a conductor-level package, a prime q with q ≠ 2 and q ≠ P.p dividing N, residual irreducibility, modular representation at N and unramifiedness at q. It concludes an M with M|N, q∤M and a modular representation at M.

### 4.1 Why the Frey residual representation is unramified at q

The helper FreyPackage.freyGaloisRep_isUnramifiedAt splits according to whether q divides abc.

- If q does not divide abc, the integral Frey model has good reduction at q, and the good-reduction criterion gives unramifiedness.
- If q divides abc, q ≠ 2 lets the proof show q divides the integral discriminant; the Frey c₄ identity gives q∤c₄; the multiplicative-reduction criterion then applies. The exact valuation identity used is:

    v_q(Δ_Frey_integral) = 2 * P.p * v_q(P.a * P.b * P.c)

so the residual exponent P.p divides the discriminant valuation, yielding unramifiedness of the residual representation at q.

### 4.2 The residual-modularity division theorem has two q mod P.p branches

The odd-prime solution converts P.ModularRepOfLevel N to residual modularity for the integral Frey model and calls WeierstrassCurve.isResiduallyModularOfLevel_div_of_isUnramifiedAt_sqf. Its contract assumes q prime, q ≠ P.p, q|N, q²∤N, N squarefree, unramifiedness at q and residual modularity at N; it concludes residual modularity at N/q.

**Important internal split.** The proof does not apply one uniform argument:

- **q ≡ 1 (mod P.p):** it calls the CastEqOneDescent.roadA route through isResiduallyModularOfLevel_div_of_cast_eq_one_of_isUnramifiedAt_sqf.
- **q ≠ 1 (mod P.p):** it calls the separate R1ResModDivSqf route, which constructs a Mazur realization family and uses the lower-level toric/Hecke torsion dichotomy.

The wrappers and immediate proof bodies for these branches are now pinned. Their deeper proof arguments are **not** declared complete. The q ≡ 1 branch contains a substantial 1126-line solution and remains a proof-critical literature-comparison target.

| Source | Blob SHA |
|---|---|
| Theorems/Thm_FreyPackage_level_lowering_odd_prime_of_conductorLevel.lean | 082b4706760d898157647a449a02b75b7d09a54f |
| P2M/Sol/S_FreyPackage_level_lowering_odd_prime_of_conductorLevel.lean | 27e1e73b5bf4a5a069d7b02a13bcc59f41ef948d |
| Theorems/Thm_FreyPackage_freyGaloisRep_isUnramifiedAt.lean | 33da1e8296dce284733bbbf9f8cce3fa4d027061 |
| P2M/Sol/S_FreyPackage_freyGaloisRep_isUnramifiedAt.lean | 4db5218f902ba98cfb2863276bc39e0160503090 |
| Theorems/Thm_WeierstrassCurve_isResiduallyModularOfLevel_div_of_isUnramifiedAt_sqf.lean | 45129dc000f19257d721afe7fb9ff2ed783da78c |
| P2M/Sol/S_WeierstrassCurve_isResiduallyModularOfLevel_div_of_isUnramifiedAt_sqf.lean | 3b3495afa280c4b2f875855c085d30b3af8ff5ee |
| Theorems/Thm_WeierstrassCurve_isResiduallyModularOfLevel_div_of_cast_eq_one_of_isUnramifiedAt_sqf.lean | c97c038dcd8da2b4bc01a1961bd27603712ac637 |
| P2M/Sol/S_WeierstrassCurve_isResiduallyModularOfLevel_div_of_cast_eq_one_of_isUnramifiedAt_sqf.lean | f82fc4beff0448732350590dd89368da8c45e059 |

## 5. Removing the residual prime P.p

FreyPackage.level_lowering_at_p_of_conductorLevel takes hcond, P.p|N, residual irreducibility and P.ModularRepOfLevel N. It concludes an M with M|N, P.p∤M and a modular representation at M.

The proof first descends the normalized eigenform to a genuine newform at a divisor M₀|N, preserving good-prime coefficients outside N. If P.p does not divide M₀, that level already works. Otherwise squarefreeness of N gives P.p²∤M₀. The newform bad-prime coefficient theorem then gives qCoeff f P.p squared equals 1, exactly the local CuspForm.IsNewAt P.p condition. Writing N₀=M₀/P.p gives P.p∤N₀ and p-new representation data at level N₀*P.p.

### 5.1 Exact local condition

WeierstrassCurve.IsPeuRamifieeAt W p ℓ is defined by p dividing padicValRat ℓ W.Δ. The p-step consumes it at W=P.freyCurve and p=ℓ=P.p. The Frey proof transports the integral-model discriminant valuation to this condition:

    v_{P.p}(Δ_Frey_integral) = 2 * P.p * v_{P.p}(P.a * P.b * P.c)

Thus P.p divides the valuation. The assumption P.p≥5 is used in the odd-prime Frey multiplicative-reduction and peu-ramifiée arguments.

### 5.2 The AtPNewLowering bridge

The exact predicate is:

    P.AtPNewLowering :=
      ∀ N₀, 0 < N₀ → ¬ P.p ∣ N₀ →
        GaloisRepIsIrreducible ... →
        P.freyCurve.IsPeuRamifieeAt P.p P.p →
        P.ModularRepOfLevelNewAt (N₀ * P.p) P.p →
        P.ModularRepOfLevel N₀

The wrapper theorem FreyPackage.atPNewLowering supplies this predicate. Its proof body passes p-new eigenform data and the peu-ramifiée condition to FreyPackage.atPNewLoweringAtUniform, then identifies the resulting integral model with the fixed integral Frey model.

The existing S5 dependency map records the deeper realization: the local finite-flat model of E[P.p], Tate/Kummer Hopf-algebra construction, passage to the Néron model of the modular Jacobian, toric/finite special-fibre decomposition, and lower-level Hecke-torsion detector. Those deeper constructions remain source-audit boundaries.

### 5.3 Newform coefficient source contracts

- CuspForm.IsNewform includes a normalized eigenform and excludes a normalized eigenform with identical good-prime coefficients at any proper divisor level.
- CuspForm.IsNewAt q is the local condition qCoeff f q squared equals 1.
- CuspForm.NewformBadPrimeCoeff N says that for a newform and prime q|N, q²∤N implies qCoeff(f,q)²=1, while q²|N implies qCoeff(f,q)=0.

The second implication is not used in the squarefree conductor-level p-step; the first is. The proof converts that coefficient identity into the ModularRepOfLevelNewAt input required by AtPNewLowering.

| Source | Blob SHA |
|---|---|
| Theorems/Thm_FreyPackage_level_lowering_at_p_of_conductorLevel.lean | 80e5c6a6efe77c725110a0eb6e303d53107fa241 |
| P2M/Sol/S_FreyPackage_level_lowering_at_p_of_conductorLevel.lean | fa782521b86875598f9f707dbc43f85de34001f0 |
| Theorems/Thm_FreyPackage_atPNewLowering.lean | 077d19eada8d9a516ee71ad4dcdb2195d7c44755 |
| P2M/Sol/S_FreyPackage_atPNewLowering.lean | ae0e307910574297051ea122ac220136df1964dd |
| Theorems/Thm_FreyPackage_atPNewLoweringAtUniform.lean | 47ee8ffb109c8017cd2421e33df145838d780c74 |
| P2M/Sol/S_FreyPackage_atPNewLoweringAtUniform.lean | e9313210fb9ecc891bb90a0aac2f720d53d9fad3 |
| Theorems/Thm_CuspForm_newformBadPrimeCoeff.lean | 8eb4467e7a013ba2d83e50fd8989718872d39608 |
| P2M/Sol/S_CuspForm_newformBadPrimeCoeff.lean | cb2521499b743fe2b3226d15f5c9fa86ce331003 |

## 6. Strong-induction reduction from conductor level to a divisor of 2

The proof of FreyPackage.level_lowering_to_two_of_conductorLevel uses strong induction on positive conductor-level integer N.

1. If some prime q|N has q≠2 and q≠P.p, apply the odd-prime theorem. Its output M|N with q∤M is strictly smaller than N, so the induction hypothesis applies.
2. Otherwise, if P.p|N, apply the residual-prime theorem. Its output M|N with P.p∤M is strictly smaller than N, so induction applies.
3. If neither case applies, every prime divisor of N is 2. Squarefreeness and positivity imply N|2.

The final helper returns M with 0<M, M|2 and a modular representation at level M. Thus M is either 1 or 2, and the proof handles both.

## 7. The S5/S6 boundary — what the root theorem actually proves

The public theorem FreyPackage.level_lowering_to_two (P : FreyPackage) takes modularity of the Frey curve and residual irreducibility and advertises:

    ∃ f : CuspForm (CongruenceSubgroup.Gamma0 2) 2, f ≠ 0

Its proof obtains conductor-level data and delegates to level_lowering_to_two_of_conductorLevel.

**The actual proof body does not construct a nonzero form on Γ₀(2).** After strong induction it obtains a normalized eigenform at a level M|2, then applies ModularForm.S2_Gamma0_eq_zero_of_dvd_two. That helper splits M=1 or M=2 and applies the corresponding vanishing theorem. The normalized eigenform is nonzero, so the proof derives a contradiction. The advertised existential output is discharged from that contradiction by Lean's absurd/false-elimination path.

This is not labelled a defect: it is a contradiction-producing theorem packaged with an existential conclusion. Descriptions of the proof must say the output is obtained by contradiction, not by constructing a cusp form.

### 7.1 Exact level-two vanishing proof

ModularForm.S2_Gamma0_2_eq_zero proves every weight-two cusp form on Γ₀(2) is zero. Its proof:

1. identifies the index of Γ₀(2) in Γ(1) as 3 (the nonzero vectors of F₂² give the three cosets);
2. takes the modular-form norm from Γ₀(2) to Γ(1), changing weight 2 to weight 6;
3. applies the level-one cusp-form rank-zero theorem for weight below 12;
4. uses that the norm vanishes only when the original form vanishes.

The level-one zero result is also used when the induction leaves M=1.

| Source | Blob SHA |
|---|---|
| Theorems/Thm_FreyPackage_level_lowering_to_two_of_conductorLevel.lean | 6c374ba72de5002dcdf0f8aa697e946bb3d29f59 |
| P2M/Sol/S_FreyPackage_level_lowering_to_two_of_conductorLevel.lean | 4de6d343e14cd4f7c12cd5a6d221010b9bca150a |
| Theorems/Thm_FreyPackage_level_lowering_to_two.lean | c4612f847f4ed77c205d994a41d81ab189b97cb5 |
| P2M/Sol/S_FreyPackage_level_lowering_to_two.lean | 2122a495a2dae849dc3d6e53d5d7e54bd1aaadf8 |
| Theorems/Thm_ModularForm_S2_Gamma0_2_eq_zero.lean | 308964318e901e3f9395f40e4b9b389b4a0320c7 |
| P2M/Sol/S_ModularForm_S2_Gamma0_2_eq_zero.lean | 883075bd8ea836b04dd889fb018b17d7d2b0c9b1 |

## 8. Primary-literature comparison

Ribet's paper states the relevant level-lowering conditions in two forms:

- **Theorem 1.1 (printed p. 432):** if the residual representation is finite at a prime q with q∥N, it lowers from N to N/q when q is not 1 modulo the residual characteristic ℓ, or when N is prime to ℓ.
- **Theorem 6.1 (printed p. 469, Mazur):** assumes irreducibility, odd residual characteristic ℓ, finiteness at q and q not congruent to 1 modulo ℓ; it concludes modularity at level N/q. “Finite at q” is defined by a finite-flat ℓ-vector-space scheme over ℤ_q realizing the local representation.

### 8.1 The formal residual-prime step

In the Frey application the lowered prime and residual characteristic coincide: q=ℓ=P.p. Since P.p≥5, ℓ is odd, and q=0 in ZMod(P.p), hence q is not 1 modulo ℓ. The local condition is not an unramifiedness assertion.

The formal definition is exact:
`WeierstrassCurve.IsPeuRamifieeAt W p ℓ := (p : ℤ) ∣ padicValRat ℓ W.Δ`.
In the p-step, ℓ=p=P.p. The Frey-specific theorem `FreyCurve.isPeuRamifieeAt_odd_of_integralForm` obtains it from divisibility of the p-adic valuation of the integral Frey discriminant. The p-step also supplies the semistable-model condition, nonzero discriminant, residual irreducibility and p≥5.

The finite-flat object is now visible at the root-contract level, not merely in the dependency-map label. `WeierstrassCurve.exists_finiteFlat_prolongation_torsion_of_semistable_of_isPeuRamifieeAt` constructs a commutative Hopf algebra H over `GaloisRep.ratLocalizedAt p`, finite and flat over that base, cocommutative, whose algebra-valued points over the algebraic closure are identified with the geometric p-torsion of W, compatibly with addition and Galois action. The base `ratLocalizedAt p` is defined as the subring of ℚ whose denominators are coprime to p, i.e. ℤ_(p). Base change along ℤ_(p) → ℤ_p preserves the finite-flat Hopf structure and gives the corresponding finite-flat local group scheme over ℤ_p. This is the formal finite-at-p datum; it is not inferred from unramifiedness.

The level-descent theorem then assumes p|M and p²∤M and concludes residual modularity at M/p. In the Frey p-step, p∤M₀ gives p²∤(M₀p), so the theorem applies to the p-new representation at level M₀p. Its proof obtains lower-level Hecke torsion on JZero(M₀) from the finite-flat/rank-two Hecke-torsion theorem and converts the resulting eigenvector into residual modularity at M₀.

**Comparison result:** the formal p-step supplies the correct kind of finite-flat p-torsion model required for Ribet's finite-at-p hypothesis in Theorem 6.1, while the paper's q=ℓ=p congruence condition is automatic. The declaration itself is over ℤ_(p), not literally over ℤ_p; the comparison uses the standard finite-flat base-change to ℤ_p. The deeper Tate/Kummer and Néron/Raynaud proof graph beneath the JZero torsion transfer remains only partially audited.

### 8.2 The formal odd-prime q≠P.p step

For q≠P.p, unramifiedness is the local finite condition at q in the usual residue-characteristic-distinct setting. When q is not 1 modulo P.p, Ribet's Theorem 6.1 supplies the directly corresponding lowering criterion. When q is 1 modulo P.p, that theorem's congruence condition does not apply; the formal source uses its separate CastEqOneDescent/toric-Hecke route. The two-new torsion helper's contract difference from Ribet Theorem 5.3 is recorded in §10.1; do not advertise it as an equivalent statement. The broader comparison with every hypothesis of Ribet Theorem 1.1 remains bounded by the explicit local conditions and branches recorded above.

## 9. Remaining acceptance boundary

This matrix records the root theorem contracts and the directly inspected proof mechanisms. It does **not** close the complete transitive S5 support graph. The status at the root level is:

- The q ≡ 1 auxiliary-prime detour and q' removal are mapped; q' removal has a contract-level Ribet 6.1 comparison. The two-new torsion helper is not equivalent to Ribet 5.3 as currently encoded.
- The residual-characteristic p-step constructs a finite-flat E[p] Hopf model over ℤ_(p) and transfers lower-level Hecke torsion through the finite-flat/rank-two theorem.
- The abq hS1 bridge, including the both-degeneracy-zero case, is traced to the Néron-data field `fin_heckeTorsion_detectsLowerLevel` in §10.4.
- The q' auxiliary-prime selector and the p-step non-Eisenstein good-prime selector are implemented through the FrobeniusDensity chain; §10.5 records their exact use. The `Φ_eisenstein` property is supplied by the constructed Néron data. Prime selection is not an absent root branch.
- Still partial below the root mechanisms: lower relative-Picard/DR-model/Čech/Igusa/Néron/Raynaud construction; component-group and finite-part foundations; and supersingular-node/toric-rank support. The FLT-side degree-one analytic wrappers are present and reduce to the pinned Mathlib trust boundary in §10.6. The Frobenius² fixed-point, finite kernel-coset representative, scheme-kernel/section-bound and factorial-annihilator root mechanisms are source-traced in §10.7; their deeper dependencies are not claimed transitively audited.
- The lower support of the q ≡ 1 and q ≠ 1 division proof bodies (including toric/Hecke/CastEqOneDescent) remains bounded but not transitively closed. S3/S4 material-dependency and primary-literature gates are also open.
- The external Lean 4.33.1 replay and an independent local FLT proof are separate workstreams and are not claimed.

The 47 theorem modules and one definition exposed by §6.144 remain a deferred inventory, not a mandatory continuation batch. Reopen a lower dependency only when the finite proof-spine matrix identifies it as necessary for a named inference or a concrete hypothesis mismatch.

**Status: S5 remains PARTIALLY_SOURCE_AUDITED.** Direct root routes and prime-selection mechanisms are recorded; the deeper source graph is not transitively closed.

## 10. Detailed q ≡ 1 (mod p) auxiliary-prime proof route

The 1126-line proof body for `CastEqOneDescent.roadA` does not apply the usual q-lowering theorem directly at the original q. It introduces an auxiliary prime q' and uses a two-step change of level.

1. **Choose q'.** The theorem `exists_prime_isGoodPrimeFor_dvd_apOfModel_dvd_add_one` supplies a prime q' outside the prime factors of N*q*p and outside {2,3}, good for the integral Frey model, with p dividing both the Frobenius coefficient a_{q'}(W) and q'+1. Since p is odd, q' is not congruent to 1 modulo p.
2. **Raise at q'.** The existing residual eigenform at level N*q satisfies the level-raising congruence at q': its q'-coefficient squared is congruent to (q'+1) squared modulo the maximal ideal. The theorem `exists_newAt_congruentEigenform_of_levelRaisingCongruence` produces a normalized eigenform g at level N*q*q', new at q', preserving the required good-prime coefficient congruences.
3. **Separate the q-new and q-old cases.**
   - If g is also new at the original q, `exists_hasLowerLevelTorsion_jZero_of_twoNewEigenformCongruence_sqf_five` supplies a finite support S and `HasLowerLevelTorsion S 𝔪 (JZero (N*q'))`. Its inputs include the two new-at-q/q' conditions, q congruent to 1 modulo p, q' not congruent to 1 modulo p, squarefreeness of N, unramifiedness at q, irreducibility and the residual coefficient congruences.
   - If g is old at q, the proof extracts a normalized lower-level eigenform at N*q' and obtains the required residual modularity there from its Hecke eigensystem support. It does not use the two-new torsion lemma in this branch.
4. **Transfer the lower-level support.** In the q-new case, `supportTransfer_jZero` transfers the `HasLowerLevelTorsion` witness from JZero(N*q') to the corresponding residual-modularity support condition at level N*q'. This removes the original q from the level. The q-old case has already produced residual modularity at N*q'.
5. **Remove the auxiliary q'.** `isResiduallyModularOfLevel_div_of_mazurFamilies` is then applied to q' at level N*q'. It is applicable because q' is not congruent to 1 modulo p. Its explicit inputs include a two-dimensional residual Galois module embedded into the torsion of JZero(N*q'), Hecke compatibility, local inertia/Frobenius determinant conditions, and guarded toric-dichotomy data. It returns residual modularity at N.

Thus the formal q ≡ 1 branch is a two-prime detour: first remove q through lower-level torsion/support transfer, then remove q' through the non-1-mod-p MazurFamilies route. This is the proof-body mechanism, not a direct invocation of Ribet's Theorem 6.1 at q.

### Primary-source comparison boundary

Ribet's Theorem 1.1 permits lowering when q is not congruent to 1 modulo the residual characteristic, or when the starting level is prime to that characteristic. When p divides the base level N, the latter alternative is unavailable for the original q-congruent-to-1 branch. The formal proof therefore uses the auxiliary q' construction above.

### 10.1 Ribet Theorem 5.3: the two-new torsion lemma is not a restatement

Ribet's Theorem 5.3 (printed p. 469) concerns a maximal Hecke ideal m of odd residue characteristic ℓ with ℓ dividing the level exactly once, an irreducible residual representation, and the hypothesis that this representation is not modular at the lowered level N/ℓ. Its conclusion is that the m-torsion `J₀(N)[m]` has dimension two over the residue Hecke field.

The formal helper `exists_hasLowerLevelTorsion_jZero_of_twoNewEigenformCongruence_sqf_five` has a different contract. It assumes an irreducible residual representation of W modulo p; a squarefree auxiliary base level N; distinct primes q and q' outside N; q ≡ 1 (mod p), q' not congruent to 1 (mod p), q' ≥ 5 and good for W; unramifiedness at the original q; and a normalized weight-two eigenform at level N*q*q' that is new at both q and q'. It also fixes a finite residue field, a coefficient map and an eigenideal containing p, with the required good-prime coefficient congruences. Its output is a finite exceptional set S supported on N*q*q' and `HasLowerLevelTorsion S m (JZero (N*q'))`.

`HasLowerLevelTorsion` is not the dimension-two conclusion of Ribet 5.3: by definition it gives a nonzero element y of the lower-level Jacobian annihilated by m (in the encoded natural-cast and Hecke-difference sense) away from S. In the proof, nontrivial m-torsion for the two-new eigenform is obtained through `CerednikDrinfeld.mTorsionNeBot_of_isTwoNewEigenformIdeal`; the remaining argument uses the residual-representation decomposition, inertia/toric bounds and a cardinality contradiction. The formal helper does not assume Ribet's explicit “not modular at N/ℓ” hypothesis and does not conclude `dim_{T/m} J₀(N)[m] = 2`. Its q and q' are auxiliary primes in the q ≡ 1 detour, not the residual prime p in the separate AtPNewLowering step.

**Comparison result:** this is a contract mismatch, not an unfinished equivalence proof. The formal helper is a specialised internal lemma for the auxiliary q ≡ 1 detour; its output type and hypotheses are not Ribet Theorem 5.3. The S5 route does not assert that this helper is a Lean restatement of Theorem 5.3. Reopen the comparison only if a named root-transition inference actually requires Ribet's dimension-two statement or a direct bridge to it.

### 10.2 Ribet Theorem 6.1: the auxiliary q' lowering contract

Ribet's Theorem 6.1 (printed p. 469) assumes an irreducible residual representation of odd characteristic ℓ, finite at the prime being removed, and that this prime is not congruent to 1 modulo ℓ; it concludes modularity at the level with that prime removed. Ribet defines “finite at q'” using a finite-flat ℓ-vector-space group scheme over ℤ_q'. In the residue-characteristic-distinct case ℓ ≠ q', this local condition is equivalent to unramifiedness.

The formal `isResiduallyModularOfLevel_div_of_mazurFamilies` wrapper is instantiated in `CastEqOneDescent.roadA` with its prime variable equal to the auxiliary q', its source level equal to N*q', and its target level equal to N. Its explicit arithmetic hypotheses are q'|N*q', q'^2∤N*q', q'≠p and q' not congruent to 1 modulo p. The latter is obtained from p|(q'+1), while q'≠p follows from the prime-selection step. The q'-unramified condition is separately derived from the good-prime property and q'≠p.

The wrapper makes the geometric content of Mazur's principle explicit rather than hiding it in a symbol. Its `hreal` package supplies a maximal non-Eisenstein Hecke ideal m containing p, the good-prime trace congruences, and a two-dimensional HeckeAlg/m-module V with an injective Galois-equivariant map into `JZero (N*q')`; the image is m-torsion and the map is Hecke-compatible. At q', inertia acts trivially on V and the determinant of Frobenius is q' in HeckeAlg/m. In the actual route, `hrealD2_of` constructs this package from W's residual irreducibility, finite-level Galois action and unramifiedness at q'.

Its `htoric` package is also constructed in the route, not left as an unexplained theorem-name match. `htoric_of_inputs` obtains the toric/Frobenius bundle from `exists_toricDichotomyData_jZero`, using the Hecke inputs, commuting Hecke operators, degeneracy-pushforward data and integral structure. The definition `IsToricDichotomyQGuarded` says that an inertia-fixed m-torsion point, for a non-Eisenstein maximal ideal where q' is a unit, either lies in the toric submodule or yields `HasLowerLevelTorsion` on `JZero N`. The proof of `mazurPrinciple_of_ne_one_of_toricDichotomy` splits on these two cases: if every vector maps into the toric part, scalar Frobenius contradicts the rank-two/determinant conditions; otherwise the guarded dichotomy supplies lower-level torsion. `supportTransfer_jZero` then converts that torsion witness into the repository's `IsResiduallyModularOfLevel p N` conclusion.

**Comparison result:** the auxiliary q'-removal has a substantive contract-level correspondence with Ribet 6.1: odd residual characteristic p, irreducibility of W's residual representation, q' ≠ p, finite-at-q' represented by unramifiedness/inertia-triviality, q' not congruent to 1 modulo p, and descent of the level. The Lean proof additionally exposes the rank-two module, Hecke compatibility, Frobenius determinant, toric dichotomy and support-transfer mechanisms as explicit data. This is a proof-level implementation of the relevant Mazur argument, not a claim that the formal wrapper is literally identical to Ribet's theorem statement; the identification of its constructed V with the paper's `ρ_m` should remain explicit in any final comparison.

The q ≡ 1 branch is mapped through its auxiliary-prime construction and the q'-removal's Ribet 6.1 obligations. The residual-characteristic p-step is also mapped through the explicit finite-flat Hopf prolongation and lower-level Hecke-torsion transfer. The two-new helper is not treated as a Ribet 5.3 equivalent. The remaining S5 work is to classify the abq-fibre/reduction-surjectivity and Chebotarev/Eisenstein branches as proof-critical or deferred, and to inspect deeper Néron/Raynaud support only if the root-transition matrix identifies a material inference. No transitive import closure is implied.

### 10.3 The residual-characteristic p-step: finite-flat prolongation

The local predicate `IsPeuRamifieeAt` is defined by divisibility of the p-adic discriminant valuation; it is not a claim of unramifiedness. The Frey lemma `isPeuRamifieeAt_odd_of_integralForm` derives this input from the integral Frey discriminant. The predicate `FreyPackage.MazurPrincipleAtPStep` states the p-step abstractly: for M>0 with p∤M, residual irreducibility and modularity at Mp imply modularity at M.

The public level-descent theorem `WeierstrassCurve.isResiduallyModularOfLevel_div_of_isPeuRamifieeAt_of_five_le` has the exact hypotheses p prime, p≠2, 5≤p, semistability at p, residual irreducibility, `IsPeuRamifieeAt W p p`, 0<M, p|M, p²∤M, and residual modularity at level M. Its output is residual modularity at M/p. The Frey solution writes M=M₀p; p∤M₀ yields p²∤M, and the theorem removes p.

The local finite-flat input is constructive. `exists_finiteFlat_prolongation_torsion_of_semistable_of_isPeuRamifieeAt` returns a commutative finite flat cocommutative Hopf algebra over `GaloisRep.ratLocalizedAt p`, with its algebra-valued points Galois-equivariantly and additively identified with E[p]. In the source, `ratLocalizedAt p` is the subring `{x : ℚ | x.den.Coprime p}`, namely ℤ_(p). Its finite-flat Hopf model can be base-changed to ℤ_p; the declaration itself should be quoted with its actual ℤ_(p) base. The lower-torsion theorem feeds this model, together with a two-dimensional Hecke module and its inertia/determinant data, into the finite-flat rank-two Hecke-torsion result, producing `HasLowerLevelTorsion` on JZero(M₀). The p-step proof then recovers residual modularity from the lower-level Hecke eigenvector.

**Comparison boundary:** this constructs the finite-flat local p-torsion datum relevant to Ribet Theorem 6.1, rather than using the q≠p unramified criterion. The formal source-level route is inspected through the JZero lower-torsion output; deeper Tate/Kummer and Néron/Raynaud inputs underneath that output are not claimed as a complete transitive audit.

| Direct p-step source | Upstream blob SHA |
|---|---|
| `Definitions/Def_WeierstrassCurve_PeuRamifiee.lean` | `f34f7580a3a22aa09cdc3a5ef869bb48ba7c44e4` |
| `Definitions/Def_GaloisRep_Flat.lean` | `a72d8d467c48eedb603d4147e8cd8142817ee8cd` |
| `Definitions/Def_FreyPackage_MazurPrincipleAtPStep.lean` | `16e84fdff4b7a5bf58fb2a37d10f4c29820d945a` |
| `Theorems/Thm_FreyCurve_isPeuRamifieeAt_odd_of_integralForm.lean` | `4d299958be071bc62a9757a1bf57a8200558b8c5` |
| `P2M/Sol/S_FreyPackage_mazurPrincipleAtPStep.lean` | `f55474b5c945e20b78b2eae123f7bd52b0f30d0e` |
| `Theorems/Thm_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_of_semistable_of_isPeuRamifieeAt.lean` | `6f98e1835d0a4acdc047f952ac46292d5e601b7d` |
| `P2M/Sol/S_WeierstrassCurve_exists_finiteFlat_prolongation_torsion_of_semistable_of_isPeuRamifieeAt.lean` | `fa4521e36c21ab065b9eb7758d0e61271a8dec88` |
| `Theorems/Thm_WeierstrassCurve_isResiduallyModularOfLevel_div_of_isPeuRamifieeAt_of_five_le.lean` | `0549f60a55fb291a9a0c807bf2a4b9c474b8cbc0` |
| `P2M/Sol/S_WeierstrassCurve_isResiduallyModularOfLevel_div_of_isPeuRamifieeAt_of_five_le.lean` | `17d83a76178b2dcc79cb17e43522725b4e1c1e8d` |
| `Theorems/Thm_ModularCurve_hasLowerLevelTorsion_jZero_of_isPeuRamifieeAt_of_five_le.lean` | `630fd9e6b1d355eae17ab30c6469e4a54b34488e` |
| `P2M/Sol/S_ModularCurve_hasLowerLevelTorsion_jZero_of_isPeuRamifieeAt_of_five_le.lean` | `80aae5c809f3fb81c16578a7ef7ebbf08d8e8d8b` |

These blob values were fetched at the immutable external source revision shown at the top of this matrix. This is a static source comparison, not an external Lean 4.33.1 replay.

### 10.4 The abq-fibre split supplies the Néron lower-torsion field

The characteristic-p descent in §10.3 reaches its critical lower-level Hecke-torsion conclusion through the root theorem `hasLowerLevelTorsion_jZero_of_isPeuRamifieeAt_of_five_le`. Its proof first invokes the finite-flat/rank-two theorem `hasLowerLevelTorsion_of_finiteFlat_rankTwo_heckeTorsion`. That theorem constructs `JZeroNeronAtPDataCore`, places the rank-two Hecke module inside the finite part using the Raynaud field, removes the toric alternative by the inertia/Frobenius determinant argument, and then calls the data field `fin_heckeTorsion_detectsLowerLevel` on a finite, Hecke-torsion point outside the toric subgroup.

The origin of that field is now traced. The `JZeroNeronAtPDataOrdV22` constructor takes as input `hS1`: every finite p-torsion point annihilated by a maximal Hecke ideal containing p and lying outside the toric points must yield `HasLowerLevelTorsion` on `JZero N₀`. The Néron-extension constructor assigns this exact hypothesis to the structure field `fin_heckeTorsion_detectsLowerLevel` (its `supp1` obligation). The rank-two theorem later consumes that field. This is the concrete constructor-to-root path; it is not merely an import-graph inference.

The proof of `hS1` splits as follows.

1. **A nonzero degeneracy pushforward.** The existing direct helper gives lower-level Hecke torsion from a finite p-torsion Hecke eigenpoint when either member of `degeneracyPushforwardPair` is nonzero.
2. **Both degeneracy pushforwards vanish.** For a point outside the toric subgroup, the proof shows that at least one of the two specialised abq-fibre maps is nonzero. If both were zero, the point would lie in `trivLocus`. The equality `trivLocus = toricPts` follows from a cardinality sandwich: the zero-abq locus is finite with cardinality at most `p ^ toricRank`, while the toric subgroup has cardinality at least that same bound. This contradicts the assumed non-toric point.
3. **A nonzero abq-fibre image.** The nonzero specialised fibre map is represented by an additive homomorphism from the finite-points subgroup to `JZero N₀ × JZero N₀`. The chosen point has nonzero image. Hecke compatibility and the reduction identity for good-prime Hecke operators are then used with finiteness of `JZero N₀[p]` to extract a nonzero lower-level point annihilated by the maximal ideal. That point is the required `HasLowerLevelTorsion` witness.

The abq package itself is part of the Néron-data contract: its kernel is exactly the toric subgroup, its range is the full relevant torsion subgroup of the lower-level product, and it is compatible with change of torsion order, Hecke operators and the decomposition-group action. The zero-abq cardinality estimate is proved using the torus open immersion in the special fibre, the relative-group-law pullback isomorphism, the split-torus section bound and an injective map into the resulting finite kernel points.

**Comparison boundary:** the proof-critical bridge from the finite-flat p-step through `hS1` to the lower-level Hecke-torsion witness is now traced at the theorem/solution level, including both degeneracy cases. The classification is therefore not “abq unknown”: this branch is proof-critical and its root transition is mapped. The broader construction of the Néron extension, the DR model, the two-chart Čech/Igusa inputs and deeper Néron/Raynaud support are not thereby declared fully audited. Reopen those only when a named field or transition in the six-stage crosswalk requires them. S5 remains `PARTIALLY_SOURCE_AUDITED`.

| Inspected external source | Upstream blob SHA |
|---|---|
| `Definitions/Def_ModularCurve_JZeroNeronAtPDataCore.lean` | `a3b5f025d97261fa88c86e8e0788d115ff2176a3` |
| `Theorems/Thm_ModularCurve_hasLowerLevelTorsion_of_finiteFlat_rankTwo_heckeTorsion.lean` | `1ed38b2127098d6647e432cc4b4ed0f64114e3bc` |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_ptsSp_symm_fibreMap_abqFibre_ne_zero_of_mem_finPts_of_not_mem_toricPts.lean` | `f25b6a8a90e21e2ba378ac411e43fb0fafb2e03d` |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_ptsSp_symm_fibreMap_abqFibre_ne_zero_of_mem_finPts_of_not_mem_toricPts.lean` | `f0f85478902b74002a6831b204b627af0f2d43e6` |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_finite_and_natCard_le_pow_toricRank_of_ptsSp_symm_fibreMap_abqFibre_eq_zero.lean` | `6a360564cdffed38aecf195bbfd7c06e212f60f0` |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_finite_and_natCard_le_pow_toricRank_of_ptsSp_symm_fibreMap_abqFibre_eq_zero.lean` | `89c1d6609df6fb900c8d25c67d1e3cb9cd1755db` |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_hasLowerLevelTorsion_of_ptsSp_symm_fibreMap_abqFibre_ne_zero.lean` | `d1cdc8fcac92ef99075518a3fa69d54de03e5d97` |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_hasLowerLevelTorsion_of_ptsSp_symm_fibreMap_abqFibre_ne_zero.lean` | `35ed6ddeaddc0cc05f768ad10589b974661ec602` |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_jZeroNeronAtPDataOrdV22_of_children_of_neronExtension.lean` | `221bd92ba62c91b123580e872d51cccd7b6a561d` |

These are immutable blob identifiers at external source revision `6e837e75355538c7f80bab5b956861e86c4eacc2`. This is static source inspection, not an external Lean replay.

### 10.5 FrobeniusDensity supplies the q' and p-step good-prime selectors

The two prime selectors used on the S5 root route are implemented, not open theorem-name placeholders.

**Density statement.** `FrobeniusDensity.Statement L` states that for every `σ : L ≃ₐ[ℚ] L` and every finite excluded set S, there is a rational prime ℓ outside S such that every prime of `𝓞 L` above ℓ with finite residue field realises a conjugate of a power `σ^k` (with k coprime to the order of σ) as arithmetic Frobenius. The source derives this statement from `FrobeniusDensity.DegOneAsymptotic`: the solution of `FrobeniusDensity.statement` invokes `statement_of_degOneAsymptotic`, whose solution supplies the summability and logarithmic asymptotic using `summable_degOne_term` and `degOneSum_add_log_isBigO`.

**Auxiliary q' selector.** `WeierstrassCurve.exists_prime_isGoodPrimeFor_dvd_apOfModel_dvd_add_one` constructs the finite-level residual Galois representation and its open kernel, applies the Frobenius-density selector to complex conjugation, and uses trace(complex conjugation)=0 and determinant(complex conjugation)=−1. Frobenius trace/determinant compatibility then yields a good prime q' outside the excluded level, p and discriminant factors (and outside {2,3}) with `p | a_q'(W)` and `p | q'+1`. This is the q' required for the q ≡ 1 detour.

**p-step non-Eisenstein selector.** `WeierstrassCurve.exists_isGoodPrimeFor_not_dvd_apOfModel_sub_of_galoisRepIsIrreducible` argues by contradiction: if every good prime outside M had `a_ℓ(W) ≡ ℓ+1 (mod p)`, the open-kernel/Frobenius-density selector would produce an element whose trace and determinant force a nonzero fixed vector. Applying this across the residual Galois group gives a stable line, contradicting irreducibility. It returns a good ℓ outside M with `p ∤ (a_ℓ(W)−(ℓ+1))`.

**Use on the component group.** The constructed Néron data include `Φ_eisenstein`, which says the relevant Hecke operators `T_ℓ−(ℓ+1)` annihilate the component group Φ. The selected ℓ makes this operator nonzero modulo the maximal Hecke ideal, so Φ has no corresponding maximal-ideal torsion. Combined with the Raynaud finite-part inclusion and the toric/inertia exclusion, this feeds the `fin_heckeTorsion_detectsLowerLevel` step. Thus the good-prime/Eisenstein mechanism is implemented in the proof spine; the lower construction and analytic foundations still require bounded audit.

**Remaining lower-source boundary.** The two FLT-side analytic wrappers are present and their proof bodies have been inspected; they are not missing source obligations. The external trust boundary sits below them in the pinned Mathlib revision: the Dirichlet class-number formula, geometry-of-numbers asymptotics for ideal counts, and the general Abelian theorem for L-series. The exact proof chain is detailed in §10.6. The Néron `Φ_eisenstein`, specialization, Raynaud and finite-part fields are outputs of a constructed data package, whose relative-Picard/DR/Čech/Igusa/Néron support graph remains partial.

| Inspected external source | Upstream blob SHA |
|---|---|
| `Definitions/Def_TaylorWiles_Primes.lean` | `450dd6e896c8cb43c23b4bd93b04f4e77204deba` |
| `Definitions/Def_FrobeniusDensity_DegOneAsymptotic.lean` | `a43b42173f51ab8fc573798c7a43f3684395c900` |
| `P2M/Sol/S_FrobeniusDensity_degOneAsymptotic.lean` | `ed9529c6ca54e3f5b2fa5daa8ed1a9d14d2b2c3e` |
| `P2M/Sol/S_FrobeniusDensity_statement.lean` | `544b5cbac650d2433aaba8eda1f5d1e14123582b` |
| `P2M/Sol/S_FrobeniusDensity_frobeniusPowerDense_of_le_ker.lean` | `3bd603b02e1e54f64b2fe8e96eb5a6a7908e0a77` |
| `P2M/Sol/S_Subgroup_exists_prime_isFrobeniusAt_conj_pow_mem_of_isOpen.lean` | `59315ced5ac728e4656a3ebf50b6b4cf91c1633b` |
| `P2M/Sol/S_WeierstrassCurve_exists_prime_isGoodPrimeFor_dvd_apOfModel_dvd_add_one.lean` | `9f7757afb750a7fa2d3ca4c8775ef6233387fc9e` |
| `P2M/Sol/S_WeierstrassCurve_exists_isGoodPrimeFor_not_dvd_apOfModel_sub_of_galoisRepIsIrreducible.lean` | `bd6731ecd53093beb25bab5b956861e86c4eacc2` |


### 10.6 Degree-one Frobenius density: FLT proof bodies and pinned Mathlib trust boundary

**The FLT-side statements are implemented.** `FrobeniusDensity.DegOneAsymptotic L` is a conjunction, for every subgroup `H ≤ Gal(L/ℚ)` and finite excluded set `S₀`, of (i) summability of the degree-one prime-counting Dirichlet series for every `s > 1`, and (ii) boundedness of that series plus `log(s−1)` as `s → 1⁺`. The proof of `FrobeniusDensity.degOneAsymptotic` supplies these two components from `summable_degOne_term` and `degOneSum_add_log_isBigO` applied to the fixed field `Lᴴ`.

**Summability route.** `summable_degOne_term` proves `degOneSum_ne_top` and converts the nonnegative `ℝ≥0∞` series to an `ℝ` summable series. `idealSum` is reindexed by ideal norm into the series with coefficients `idealCount(K,n)` and terms `n^(−s)`. The ideal-norm series is finite for `s > 1` via the L-series summability argument from the linear growth bound on partial ideal counts. This is a source proof, not an axiom or an absent FLT dependency.

**Logarithmic asymptotic route.** `degOneSum_add_log_isBigO` starts from the full prime-ideal sum and uses the exact decomposition `primeSum = degOneSum + cutSum + tailSum`: the finite `cutSum` accounts for excluded primes and `tailSum` for prime ideals of residue degree at least two. The full `primeSum + log(s−1)` is bounded by comparing `primeSum` with `log(idealSum)` using the Euler-factor inequalities and bounding `log(idealSum)+log(s−1)` from the finite nonzero limit of `(s−1)·idealSum(s)`. The latter is obtained by reindexing the ideal sum as the Dedekind zeta L-series.

**Pinned Mathlib trust boundary.** The external FLT `lake-manifest.json` pins Mathlib to `db584cd6d46c92f209a44c0f1c829460d327499d`. At that exact revision:

- `NumberField.tendsto_sub_one_mul_dedekindZeta_nhdsGT` is documented in Mathlib as the **Dirichlet class-number formula**. Its proof uses the generic `LSeries_tendsto_sub_mul_nhds_one_of_tendsto_sum_div_and_nonneg` together with `Ideal.tendsto_norm_le_div_atTop₀` and the ideal-counting identity. The Mathlib docstring cites D. Marcus, *Number Fields*, Chapter 7.
- `Ideal.tendsto_norm_le_div_atTop₀` sums the per-class asymptotics for ideals with bounded norm. Each class asymptotic is reduced to a lattice-point count for the ideal lattice under the Minkowski embedding, with the fundamental cone, covolume, regulator, discriminant and torsion factors.
- `ZLattice.covolume.tendsto_card_le_div'` supplies the relevant geometry-of-numbers lattice-counting limit; `LSeries_tendsto_sub_mul_nhds_one_of_tendsto_sum_div_and_nonneg` supplies the general Abelian passage from linear partial-sum asymptotics to the L-series residue.

**Boundary.** The FLT proof bodies for both degree-one analytic inputs are source-traced; this does not independently replay Mathlib or re-prove the geometry-of-numbers and analytic-number-theory library theorems. For this audit, those results are an explicit, commit-pinned Mathlib trust boundary. S5 remains `PARTIALLY_SOURCE_AUDITED` because its geometric Néron/DR/Čech/Igusa/Raynaud/component-group and finite-point support remains partial.

| Source at its pinned revision | Blob SHA | Role in the chain |
|---|---|---|
| FLT `Theorems/Thm_FrobeniusDensity_summable_degOne_term.lean` | `20a2416157fe0e40f4b80378bf55e7f0578397df` | Summability wrapper |
| FLT `P2M/Sol/S_FrobeniusDensity_summable_degOne_term.lean` | `76b55e6372d32c8f51873c5ec47c8aba8d859bcd` | Summability proof |
| FLT `Theorems/Thm_FrobeniusDensity_degOneSum_add_log_isBigO.lean` | `c35f346ba923755d7eb3f33e773de8de926d30bb` | Logarithmic asymptotic wrapper |
| FLT `P2M/Sol/S_FrobeniusDensity_degOneSum_add_log_isBigO.lean` | `dc1d172fc51b3a77391e82d2f963c0a77053edc3` | Prime-sum decomposition and asymptotic proof |
| FLT `P2M/Sol/S_FrobeniusDensity_tendsto_sub_one_mul_idealSum_test.lean` | `697e2e9b6ca7d868609e7740b05c28890c9b7adc` | Reindexes ideal sum to Dedekind zeta and transfers its pole residue |
| Mathlib `Mathlib/NumberTheory/NumberField/DedekindZeta.lean` | `21e3ce4065fab4d988590783bff7c43a0b8cc968` | Dirichlet class-number formula |
| Mathlib `Mathlib/NumberTheory/NumberField/Ideal/Asymptotics.lean` | `ae19ab8ba5f47e77df8f2aeaf31d248960f13bc8` | Ideal-count asymptotic by norm and ideal class |
| Mathlib `Mathlib/NumberTheory/LSeries/SumCoeff.lean` | `7a380fec0c884850fe133966d253cf9f1b89a369` | Abelian theorem for L-series |
| Mathlib `Mathlib/Algebra/Module/ZLattice/Covolume.lean` | `dcdd7b8ea7fba5b14a100d8c77d7110b1e3cc65e` | Geometry-of-numbers lattice-counting limit |


### 10.7 Frobenius² fixed points, kernel cosets and the finite-to-toric scalar

**Finite fixed points are implemented.** The theorem `JZeroNeronObjectAtP.finite_fixedPoints_frobSp_comp_self` rewrites the special-fibre Frobenius operator using `frobSp_eq_frobeniusPushforwardModL`, then applies `ModularCurve.finite_fixedPoints_frobeniusPushforwardModL_comp_self`. The latter constructs the modular function field over `ZMod p`, embeds it into the algebraically closed residue-field version, identifies Frobenius on constants, and applies the generic function-field/Pic0 theorem `AlgebraicCurve.Pic0.exists_monic_natCard_fixedPoints_iterate_eq_resultant_of_pushforwardAlong_frobenius`. That theorem supplies a polynomial of degree `2g`, fixed-point finiteness and the resultant/characteristic-polynomial count. The finite-field constant-field and curve hypotheses are built in the proof; this is a source trace, not a claim that the external FLT project was independently rebuilt here.

**Finite kernel-coset representatives.** In `exists_finset_kernel_coset_representatives`, the set `K` consists of special-fibre points whose two degeneracy pushforwards are both zero. The map `a` sends such a point to the second abq-fibre coordinate, transported through `ptsSp.symm`. `ribet_coords'` places `a '' K` inside the finite fixed-point set of `frobSp ∘ frobSp`; a finite set of representatives is then chosen. If two points have the same second coordinate, `ribet_coords'` also identifies their first coordinate, and `exists_torus_mul_of_abqFibre_eq` shows that they differ by multiplication by a torus point. Thus the common degeneracy kernel is covered by finitely many torus cosets.

**Special-fibre scheme-kernel bound.** `isFinite_schemeKerStr_kerPairLaw_special_and_finrank_le` embeds the torus into the special-fibre common-kernel group scheme. The finite coset decomposition makes that map an open immersion; the proof also proves it is a closed immersion. The generic torus rank is `O.toricRank`, and its `m`-torsion has coordinate-algebra dimension `m^toricRank`. The generic algebraic-geometric lemma therefore gives a finite scheme kernel and a special-fibre global-section rank bound `S.card * m^toricRank`.

**Lift from special fibre and kill the finite quotient.** `finite_and_card_le_of_kernel_coset_representatives` injects the characteristic-zero extending torsion points into sections of the relative kernel. Its Henselian-local-ring argument splits the locally quasi-finite scheme into a finite part and an open part, factors sections through the generic fibre, and uses the pullback square plus the special-fibre rank bound to bound their number by `S.card * m^toricRank`. Finally, `exists_nsmul_mem_toricPts_of_mem_finPts` applies the finite-subgroup factorial lemma to the quotient of the common degeneracy kernel by the toric subgroup; `pow_toricRank_le_card_toricPts` supplies the lower bound for the toric `m`-torsion. The factorial multiple therefore lands in the toric subgroup.

**Classification.** These root-level finite-fixed-point, coset-representative, scheme-kernel/section-count and factorial-annihilator proof bodies are present and source-traced. Do not list them as missing S5 branches. The remaining material geometric boundary is lower: construction and comparison of the relative-Picard/DR/Čech/Igusa/Néron/Raynaud package and its component-group/finite-part fields, together with the supersingular-node and toric-rank inputs. A fully transitive lower-support audit has not been claimed.

| Pinned FLT source | Blob SHA | Role |
|---|---|---|
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_finite_fixedPoints_frobSp_comp_self.lean` | `facde2d179a06e515db218d3e94ae05b686fbdbb` | Néron Frobenius² fixed-point contract |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_finite_fixedPoints_frobSp_comp_self.lean` | `db5a69d50ae485120f528d65b7e66e6389d54e33` | Reduction to modular-function-field Frobenius |
| `Theorems/Thm_ModularCurve_finite_fixedPoints_frobeniusPushforwardModL_comp_self.lean` | `58c9e8f3eb8c5b602f35c278cd0d3948cb530379` | Modular-function-field fixed-point contract |
| `P2M/Sol/S_ModularCurve_finite_fixedPoints_frobeniusPushforwardModL_comp_self.lean` | `69230148e0e4c2e80974ba7d21800178d7740779` | Finite-field embedding and Pic0/resultant argument |
| `Theorems/Thm_AlgebraicCurve_Pic0_exists_monic_natCard_fixedPoints_iterate_eq_resultant_of_pushforwardAlong_frobenius.lean` | `616bfdeee1eb2a6bb43ef7de5f4de36f84e570c5` | General function-field/Pic0 fixed-point contract |
| `P2M/Sol/S_AlgebraicCurve_Pic0_exists_monic_natCard_fixedPoints_iterate_eq_resultant_of_pushforwardAlong_frobenius.lean` | `99c8ec3c71f64ad1ca8ec60cfe28d11026001b44` | Characteristic polynomial, resultant and fixed-point proof body |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_nsmul_mem_toricPts_of_mem_finPts.lean` | `bb71723d560d3a8f6f04cf0b350d8850eec91c51` | Kernel cosets, torus quotient and factorial scalar |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_finite_and_card_le_of_kernel_coset_representatives.lean` | `6ddab6d8d0743f6dfd1f400ba2f66c928d9da2a7` | Néron kernel finite/cardinality contract |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_finite_and_card_le_of_kernel_coset_representatives.lean` | `772b63cbeeb924e743c5ce2aeb3dce95fb2d24cb` | Scheme-kernel and Henselian section count |
| `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_isFinite_schemeKerStr_kerPairLaw_special_and_finrank_le.lean` | `d77b21e57fd1f5a10d131b3d1beb3472f3243581` | Special-fibre kernel finite/rank contract |
| `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_isFinite_schemeKerStr_kerPairLaw_special_and_finrank_le.lean` | `100b7520bb7dbed659ba277bd269b8a4d86afb5e` | Torus open-and-closed immersion and rank bound |
| `Theorems/Thm_AlgebraicGeometry_isFinite_schemeKerStr_and_finrank_le_of_isOpenImmersion_torus.lean` | `fd0e1d89cccbdfcc3edb085ce37d697f19974b58` | General torus/kernel scheme lemma |
| `P2M/Sol/S_AlgebraicGeometry_isFinite_schemeKerStr_and_finrank_le_of_isOpenImmersion_torus.lean` | `c0591c35a94b4555732a8d40f8aff522fec1f820` | Laurent/additive-monoid algebra kernel calculation |
| `Theorems/Thm_AlgebraicGeometry_finite_and_natCard_sections_le_of_finrank_specialFibre_le.lean` | `c1cd6a0da83a3aac584e631f26ead07bf9352f31` | Henselian section-count contract |
| `P2M/Sol/S_AlgebraicGeometry_finite_and_natCard_sections_le_of_finrank_specialFibre_le.lean` | `aa91ea06f94d4c090186bc89b68b6d29b5e6a8a7` | Generic-to-special fibre injection and cardinality bound |


### Direct source set

The ten direct files for this route are SHA-pinned in [PINNED_SOURCES.md §118](../references/PINNED_SOURCES.md). Their text scans found no `sorry`, `admit`, `axiom` or `unsafe` token. This is static source evidence only; the external Lean project was not rebuilt.
