# Bounded source-audit snapshot

**Snapshot date:** 28 December 2026  
**Repository:** `RFT-SIRM/RFT-Fermat-Theorem`  
**External Lean source:** `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`  
**External Mathlib source:** `db584cd6d46c92f209a44c0f1c829460d327499d`

## 1. Result and scope

This document closes the **bounded evidence-report scope** of R1-B. It records the root contracts on the central S3 → S4 → S5 → S6 spine, the material inputs inspected beneath those contracts, the literature comparisons that can be made at the present evidence level, and the exact boundaries that remain unresolved or deferred.

It does **not** complete the S3, S4 or S5 proof-support graphs. Their stage statuses remain `PARTIALLY_SOURCE_AUDITED`. S1, S2 and S6 remain `SOURCE_AUDITED`. No independent RFT-SIRM proof of Fermat's Last Theorem is claimed, and the external Lean 4.33.1 project has not been replayed by this repository.

The source registry at this snapshot contains **3,786 external FLT source pins**, **3,418 unique S5 source paths**, and **115 Mathlib file pins**. These are provenance counts, not measures of proof completion. The immediately preceding main-branch baseline was `e16bcb142822e61b1b783c4b013aded583c3ffb6`; its [Project integrity run 52359014132](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52359014132) passed all three jobs. The commit containing this snapshot must itself be checked by its own exact-SHA workflow run; the preceding run is not substituted for that final gate.

## 2. Root-transition matrix

| Stage | Exact root transition | Material output consumed by the next stage | Bounded result |
|---|---|---|---|
| S3 | `FreyPackage.Mazur_Frey` | `GaloisRepIsIrreducible` for the Frey curve at exponent prime `P.p`. | Root proof and its finite case split are formalized and source-pinned; five material inputs beneath the specialized large-prime step are separately listed below. |
| S4 | Restricted semistable modularity route and public 3–5 switch | Exact-conductor modular model, represented by the source's `IsConductorLevel` package and trace-based modularity predicates. | Direct proof-body crosswalk is pinned. Wiles/Taylor–Wiles clause comparison remains unresolved; no theorem equivalence is claimed. |
| S5 | `FreyPackage.level_lowering_to_two_of_conductorLevel`, then `FreyPackage.level_lowering_to_two` | A modular representation at a positive level dividing 2; the public theorem advertises a nonzero weight-two cusp form on `Gamma0(2)`. | Root induction and both prime-removal routes are source-mapped. The advertised existential is discharged by contradiction, not by constructing the form. |
| S6 | `ModularForm.S2_Gamma0_2_eq_zero` | Every weight-two cusp form on `Gamma0(2)` is zero. | The exact level/weight contradiction and its index-three, weight-six norm proof are source-audited. |

### 2.1 S3 — residual irreducibility and the five-input Mazur step

The root declaration is `FreyPackage.Mazur_Frey` in `Theorems/Thm_FreyPackage_Mazur_Frey.lean` (blob `6616e476a9bf5209d709c3c35e87b209b1d25f2a`). Its conclusion is the irreducibility predicate for the residual Galois representation of the Frey curve at `P.p`.

The proof has a finite, explicit split:

1. If `(P.a : ZMod 8) = 3`, use the separate local argument at 2.
2. Otherwise, assume reducibility and obtain a Galois-stable cofixed line.
3. Use the prime/exponent trichotomy: `p = 5, 7, 13`; `p = 11`; or `17 ≤ p`. The first cases reduce to the separately formalized small-exponent results; the large-prime case uses `frey_no_cofixed_large`.

In the `p ≥ 17` branch, the proof selects a torsion point outside a hypothetical cofixed subgroup, derives the local information at 2 and 3, and chooses an auxiliary prime `ℓ ≠ p` dividing the discriminant but not `c₄`. It then invokes the specialized theorem `WeierstrassCurve.mazurStepThree_not_inZeroComponentAt` (blob `e2907ace6e782134912a095b84f4d5f9ba9ec1fd`). That theorem assumes: prime `p ∉ {2,3,5,7,13}`; an integral curve with nonzero discriminant; a Galois-fixed point of exact additive order `p`; multiplicative-reduction predicates and non-identity-component hypotheses at 2 and 3; and a prime `ℓ ≠ p` dividing `Δ` but not `c₄`, together with a valuation above `ℓ`. It concludes that the point is not in the identity component at that valuation. This is one proof-critical input in the large-prime contradiction, not the whole large-prime argument.

The specialized proof consumes **five distinct theorem-level inputs**:

| Input contract | Pinned theorem wrapper | Mathematical role |
|---|---|---|
| Finiteness of the rational/Galois-invariant Eisenstein-quotient part | `Theorems/Thm_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar_of_fg_of_isTorsion.lean` — `2db2c94a33da372d748d9d447332761553075216` | Converts the stated finite-generation and torsion premises, together with Hecke commutativity, into the exact result `EisensteinQuotientInvariantsFiniteAt`. Those premises have their own lower support boundary. |
| Survival of the cuspidal class in the Eisenstein quotient | `Theorems/Thm_ModularCurve_cuspidalClassSurvives_heckeModuleBar_of_inputs.lean` — `9601de53c08ce803933bb3cea57ec742baa8c502` | Packages the Hecke annihilation, kernel-disjointness and nonzero-class conditions into the exact result `CuspidalClassSurvives`. |
| Prime-dependent Mazur quotient specialization | `Theorems/Thm_ModularCurve_mazurQuotientSpecialization_heckeModuleBar_of_doorV2.lean` — `8ac0876bdb2f4948c258d4b978f7f3efd65cf5e7` | Produces the exact `MazurQuotientSpecialization` result, supplying specialization data together with the `TorsBijFor`, `FTorsionFor`, `RaynaudFor` and `CuspRuleFor` predicates required by the quotient argument. |
| Tate/Vélu cusp criterion | `Theorems/Thm_ModularCurve_tateCuspCriterion_jQuotVelu.lean` — `9f6a2d7ebcb65b6e4ad594d224fe9d347c29edbb` | Produces the exact `TateCuspCriterion` result, turning local valuation data for the Vélu quotient's `c₄³/Δ` invariant into the cusp/non-identity-component alternative. |
| Degree-one moduli point for the original and Vélu quotient (j)-invariants | `Theorems/Thm_ModularCurve_moduliPointExists_jQuotVelu_of_mult_two.lean` — `fb10d2f9caca49fd2e816757bf92393ebc70f701` | Supplies an arithmetic-Galois-fixed degree-one place with the required positive orders of the two (j)-differences. This is a separate input, not merely a supporting Hecke/place identity. |

Hecke-operator commutativity and degree-one cusp-place identities support these five contracts; they are not additional members of the five-input interface. The proof obtains powers of 2 and 3 that annihilate the image of one divisor class in the Eisenstein quotient. Their coprimality forces that class to vanish. The auxiliary `ℓ` then forces the image of the cuspidal class to vanish, contradicting `CuspidalClassSurvives`.

The separate `a ≡ 3 (mod 8)` branch is not routed through the large-prime Mazur dispatcher. It uses the local inertia and decomposition-group branch-swap argument at 2, including the critical-centre, valuation and chord-addition layer recorded in the S3 matrix. The exceptional exponents 5, 7, 11 and 13 are also handled by their separate descent/regular-prime developments, not by asserting the unrestricted large-prime theorem.

**S3 literature boundary.** Mazur's “Modular curves and the Eisenstein ideal,” *Publ. Math. IHÉS* 47 (1977), 33–186, DOI [10.1007/BF02684339](https://doi.org/10.1007/BF02684339), is the structural comparator for the `J₀(p)`, Eisenstein quotient and cuspidal-class argument. The formal specialized theorem has additional Frey-specific point-order, Galois-fixedness, valuation and local component hypotheses. A page-by-page, hypothesis-by-hypothesis equivalence with a particular theorem of Mazur is **not established**. The separate quintic and regular-prime branches still require exact comparison with Ribenboim and the cited regular-prime formalization. S3 therefore remains partial.

**S3 unresolved proof-critical support.** The lower Néron/Fppf/Kummer constructors and H⁰/H¹ growth; characteristic-(ℓ) fibre-model, Raynaud and `PlaceSpecialization` constructors; and the p=2 inertia-field/NodeChord slope and residue support remain open beneath the mapped contracts. The exact classical hypothesis comparison also remains open. The direct support crosswalk is recorded in [S3 matrix §8](S3_ROOT_EVIDENCE_MATRIX.md) and [PINNED_SOURCES §122](../references/PINNED_SOURCES.md).

### 2.2 S4 — restricted semistable modularity

The S4 root matrix records the exact modularity predicates, the mod-3/mod-5 branch split, both restricted lifting routes, the public 3–5 switch and the conductor-level output. The direct proof-body crosswalk comprises **16 theorem/solution pairs and three supporting definitions**, pinned in [S4 matrix §6](S4_ROOT_EVIDENCE_MATRIX.md) and [PINNED_SOURCES §121](../references/PINNED_SOURCES.md). Its direct route is weight one → weight two → residual Hecke–Galois datum → ordinary/flat local conditions → deformation rings and patching/R→T → conductor output.

This closes the direct content-audit gate, not every transitive imported dependency and not the literature-equivalence gate.

**S4 literature boundary.** Wiles 0.2 (1995, pp. 447–448) requires absolute irreducibility after restriction to a specified quadratic field and includes a ramified-prime alternative at (q \equiv -1 \pmod p). The formal route uses global residual absolute irreducibility and explicit ordinary/flat p-local predicates; the formal minimal variants add unipotent inertia at (S\setminus\{p\}), which is not textually the same condition as Wiles's alternative. Taylor–Wiles (1995, pp. 553–572) is a structural comparison for the patching/R→T route, not a completed clause-by-clause equivalence. These differences are explicit and unresolved where equivalence has not been shown. S4 remains partial.

### 2.3 S5 — lowering the conductor to a divisor of 2

The root theorem `FreyPackage.level_lowering_to_two_of_conductorLevel` uses strong induction on the positive conductor level `N`:

1. Remove a prime (q\mid N) with (q\ne 2) and (q\ne p) via the odd-prime lowering route.
2. If (p\mid N), remove (p) via the separate residual-characteristic p-step.
3. Otherwise all prime divisors of (N) are 2; squarefreeness and positivity give (N\mid 2).

The result is a modular representation at a positive level (M\mid 2), hence (M=1) or (M=2).

The public theorem `FreyPackage.level_lowering_to_two` (wrapper blob `c4612f847f4ed77c205d994a41d81ab189b97cb5`) takes modularity of the Frey curve and residual irreducibility and advertises
`∃ f : CuspForm (CongruenceSubgroup.Gamma0 2) 2, f ≠ 0`.

**Important interface fact:** its proof does not construct a nonzero form on `Gamma0(2)`. It obtains a normalized eigenform at (M\mid 2), applies the level-one or level-two vanishing result, derives a contradiction, and discharges the advertised existential by false elimination. This is a contradiction-producing theorem with an existential conclusion, not a defect and not a constructive form-existence argument.

### 2.4 S5/S6 interface — exact final contradiction

`ModularForm.S2_Gamma0_2_eq_zero` (wrapper blob `308964318e901e3f9395f40e4b9b389b4a0320c7`) proves that every weight-two cusp form on `Gamma0(2)` is zero. Its inspected proof identifies the index of `Gamma0(2)` in (SL_2(\mathbb Z)) as 3, applies the norm to level one (weight (2\mapsto 6)), uses the level-one rank-zero result below weight 12, and uses norm-zero detection to conclude the original form is zero. The level-one zero theorem handles the (M=1) case.

Thus the exact S5 advertised output has the same level and weight as the S6 vanishing theorem. The proof chain is: normalized eigenform at level 1 or 2 → vanishing → contradiction. The output is not evidence that a nonzero level-two cusp form exists.

**S5 literature boundary.** Ribet's 1990 Theorem 6.1 (printed p. 469) is the contract-level comparator for the q′-lowering route and the separate finite-at-p route. In the p-step, the formal proof constructs a finite-flat E[p] Hopf model over `ℤ_(p)`, which is compared with the finite-flat local datum after base change to `ℤ_p`. The q′ step uses unramifiedness in the residue-characteristic-distinct case and the theorem's non-congruence condition. This is a bounded contract comparison, not a claim that every auxiliary hypothesis of Ribet 1.1/6.1 has been independently reconstructed.

The q ≡ 1 (mod p) route is a separate auxiliary-prime/CastEqOneDescent route. Its two-new helper is **not** a restatement of Ribet Theorem 5.3: the formal `HasLowerLevelTorsion` output is a nonzero lower-level Jacobian torsion witness, not the paper's dimension-two (J_0(N)[\mathfrak m]) conclusion, and the formal input does not encode Ribet's non-modularity-at-the-lowered-level hypothesis. This is a contract mismatch and must remain explicit.

**S5 unresolved proof-critical support.** The lower relative-Picard/DR/Čech/Igusa/Néron/Raynaud and component-group/finite-part construction, together with supersingular-node/toric-rank foundations and material primary-source comparison, remains partially audited. The FLT-side degree-one analytic wrappers and the Frobenius²/finiteness/coset/scheme-kernel/factorial root mechanisms are already source-traced; their pinned Mathlib trust boundary and remaining lower geometry are recorded in S5 matrix §§10.6–10.7. Do not list implemented root mechanisms as missing.

## 3. Deferred and bounded dependencies

### Proof-critical and still open

- S3: named lower Néron/Fppf/Kummer and H⁰/H¹ growth constructors; characteristic-(ℓ) fibre-model/Raynaud/`PlaceSpecialization`; p=2 inertia-field/NodeChord support; and exact Mazur/Ribenboim/regular-prime hypothesis comparisons.
- S4: exact Wiles 0.2/Taylor–Wiles local-hypothesis comparison, especially quadratic-restriction absolute irreducibility and the ramified-prime condition. Do not reopen the already-audited direct proof bodies.
- S5: lower DR/relative-Picard/Čech/Igusa/Néron/Raynaud/component-group and finite-part support; supersingular-node/toric-rank foundations; and any material Ribet comparison not resolved at the stated contract level.

### Explicitly deferred frontier

The §6.144 inventory records 27 theorem/solution pairs and one definition, whose combined imports leave **47 theorem modules and one supporting definition** unresolved. The definition is `Definitions/Def_Deformations_ContinuousSMulDiscrete.lean`. The machine register marks this frontier `DEFERRED_NOT_DEFAULT_NEXT_TASK`.

The 47-module import frontier is not automatically proof-critical for the named root transitions in this snapshot. It is a candidate inventory, not a proof that every member is irrelevant. Reopen an individual item only when a named inference requires its mathematical content or a concrete source/literature discrepancy points to it. Do not pin the 47 modules as a batch.

### Separate workstreams

- R2: complete human-readable classical reconstruction — not started.
- R4: clean-checkout release review and independent external Lean 4.33.1 replay — not started.
- Local Lean 4.37.1 checks verify the repository's statement bridge only; they are not a replay of the external FLT development.

## 4. Status invariant

| Item | Recorded status |
|---|---|
| S1, S2, S6 | `SOURCE_AUDITED` |
| S3, S4, S5 | `PARTIALLY_SOURCE_AUDITED` |
| Bounded R1-B evidence snapshot | Recorded; exact-SHA Project integrity CI is the final acceptance gate |
| Complete classical reconstruction | Not started |
| Independent external Lean replay | Not started |
| Independent RFT-SIRM proof of FLT | Not established |

The evidence in this snapshot is static source inspection at the immutable external revision named above. It is not a local external build, proof certificate, complete transitive audit, or new theorem proof.
