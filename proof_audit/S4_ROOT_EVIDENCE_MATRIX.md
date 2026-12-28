# S4 root evidence matrix — semistable modularity

**External source:** anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2  
**External Mathlib:** leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d  
**Snapshot:** 28 December 2026

## Scope and evidence boundary

This matrix records the exact S4 contracts and the composition used by the pinned root proof. It is a static review of the named declarations and selected proof bodies at the immutable upstream revision. It is not a rebuild of the external Lean project, a complete transitive audit of the deformation/Hecke/patching infrastructure, or a proof that the restricted formal theorems are equivalent to Wiles's general theorems.

**S4 remains PARTIALLY_SOURCE_AUDITED.** The root route and its two branches are explicit. The bounded direct proof-body crosswalk is complete: 16 theorem/solution pairs and three supporting definitions are registered and their contents inspected (see §6 and [PINNED_SOURCES §121](../references/PINNED_SOURCES.md)). The remaining work is the exact Wiles/Taylor–Wiles hypothesis comparison and any deeper transitive dependency shown to be material; no complete dependency closure or theorem equivalence is claimed.

## 1. Formal predicates: what the source actually calls modularity

The definitions are in the pinned files [Def_FLTPrelim_Modularity.lean](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/Definitions/Def_FLTPrelim_Modularity.lean) (blob 9f2ad60d351dbc01aba577f418e2642524c7b997) and [Def_FLTPrelim_ModularRep.lean](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/Definitions/Def_FLTPrelim_ModularRep.lean) (blob a5d3ac59296b51d65e1834af835084c94557aab2).

| Predicate | Exact formal content | Consequence for the audit |
|---|---|---|
| **IsSemistableModel W** | For every prime q, if q divides the integral discriminant Δ(W), then q does not divide c₄(W). | This is the model predicate passed into the S4 roots. |
| **IsGoodPrimeFor W q** | q does not divide Δ(W). | Good-prime hypotheses below are stated using this definition. |
| **IsModularModelOfLevel W N** | There exists a normalized weight-two cusp eigenform on Γ₀(N), whose q-th coefficient equals W.apOfModel(q) for every prime q that is good for W and does not divide N. | The source's modularity predicate is a Frobenius-trace comparison at good primes outside the level. |
| **IsModular E** | There exists an integral Weierstrass model W of E with W.IsModularModel. | It is the root theorem's output. |
| **IsResiduallyModularOfLevel W p M** | There exists a normalized weight-two eigenform on Γ₀(M) and a maximal ideal m of the integral closure of ℤ in ℂ containing p; at every good prime q outside M with q ≠ p, the form coefficient and W.apOfModel(q) agree modulo m. | This is residual coefficient congruence, not an isomorphism of residual Galois representations by definition. |
| **Mlc1IsModularModelOfExactConductorLevel W** | There exists N > 0, N squarefree, with q dividing N iff q divides Δ(W) for every prime q, and W has a modular model of level N. | This is the precise conductor-level target produced by both restricted lifts. |

The source does **not** define IsModular as equality of L-functions or as an explicit modular parametrization. Nor does IsResiduallyModularOfLevel by itself assert an isomorphism of Galois representations. Those stronger descriptions must not be substituted for these definitions.

The related pinned definition files are Def_WeierstrassCurve_ModularityProps.lean (blob cb72e8272e284c08a75bec74c2967e905773d9b5) and Def_WeierstrassCurve_Mlc1RowStatement.lean (blob b4e590512c8d2f8d6008ce1be126288a80782edc).

## 2. Root declarations and their exact contracts

All root wrappers and their matching root solutions in this table are already present in data/source-pins.json at the immutable upstream revision.

| Declaration | Exact theorem contract | Wrapper blob | Solution blob |
|---|---|---|---|
| **WeierstrassCurve.modularity_of_semistableModel** | W integral over ℤ, Δ(W) ≠ 0 and W.IsSemistableModel imply (W mapped from ℤ to ℚ).IsModular. | cf9263491f5a4c437773e6261b74c0e5fea58390 | 10050373d3d09a3e30124be553113772d70d799f |
| **WeierstrassCurve.modThreeOrFiveIrreducible** | Under Δ(W) ≠ 0 and semistability, the mod-3 or mod-5 representation on the p-torsion is irreducible. | 164e803da65c88f5205a26df194af3e2437783aa | efa75f1580e605fd4911423fdb5420a2375492ef |
| **WeierstrassCurve.isResiduallyModular_three_and_noInertiaFixedTorsion_and_not_cube_dvd_of_isSemistableModel** | Under Δ(W) ≠ 0, semistability and mod-3 irreducibility, there is M > 0 with residual modularity at level M, q³ ∤ M for every prime q ≠ 3, and, conditionally on 9 dividing M, no nonzero 3-torsion point fixed by the inertia subgroup at any valuation over 3. | 744bd32a2ceb13ef38a9ee75c670a3d608105225 | 11b61893921a0c8c9bdbb3700c51efa394efa209 |
| **WeierstrassCurve.modularityLiftingAtConductor_threeFive_of_level_of_inertia_moves_torsion_of_eq_three_of_not_cube_dvd** | p = 3; Δ(W) ≠ 0; semistability; mod-p irreducibility; residual modularity at M₀; if p² divides M₀, every p-torsion point fixed by inertia at every valuation over p is zero; q³ ∤ M₀ for every prime q ≠ p. Output: Mlc1IsModularModelOfExactConductorLevel W. | 4c4ffc60af6cb6d6d64ff091efac38e41b96e587 | 45452012c1e7c0f98639bedf39abf85eeb0c8b04 |
| **WeierstrassCurve.modularityLiftingAtConductor_threeFive_of_level_of_not_sq_dvd_of_not_cube_dvd** | p = 3 or p = 5; Δ(W) ≠ 0; semistability; mod-p irreducibility; residual modularity at M₀; p² ∤ M₀; q³ ∤ M₀ for every prime q ≠ p. Output: Mlc1IsModularModelOfExactConductorLevel W. | 6906f56e25808e6652aa7d78fe78d5d10aaa71cc | 4b4a2776329c5050b9dce78bf9ae8dfdd6a98a90 |
| **WeierstrassCurve.threeFiveSwitchCurve** | Given Δ(W) ≠ 0, semistability and mod-5 irreducibility, there is W′ with Δ(W′) ≠ 0, semistability, mod-3 irreducibility, and 5-divisibility of apOfModel(W′,q) − apOfModel(W,q) at every common good prime q ≠ 5. | f8c33240bfdc94e742a44b1fb55fbd5ffc66711a | d2c79ef1b12d8647a65bead10b813d84ce7c90d0 |

The wrapper paths follow the declaration names in Theorems/; matching solution paths follow P2M/Sol/S_.... Their exact upstream blob identities are in the source registry.

## 3. The two restricted lifting inputs are not interchangeable

The p = 3 theorem accepts a residual level divisible by 9, provided the conditional inertia-fixed-torsion assertion is supplied. Its separate cube-free condition applies only to primes q ≠ 3.

The p ∈ {3,5} theorem instead assumes p² does **not** divide the residual level. It does not accept the conditional inertia package as a substitute for that divisibility hypothesis.

Both theorems return the same exact squarefree conductor-level target, but their input contracts are genuinely different:

| Route | Residual-level condition at p | Condition away from p | Output |
|---|---|---|---|
| p = 3 restricted lift | If 9 divides M₀, every 3-torsion point fixed by local inertia at every place over 3 is zero. | q³ ∤ M₀ for every prime q ≠ 3. | Exact squarefree conductor-level model. |
| p ∈ {3,5} restricted lift | p² ∤ M₀. | q³ ∤ M₀ for every prime q ≠ p. | Exact squarefree conductor-level model. |

This distinction is used in the root proof: the mod-3 branch calls the first theorem; after the 3–5 switch, the mod-5 branch obtains a squarefree level from the p = 3 lift on W′, transfers residual mod-5 modularity to W, and calls the second theorem with p = 5.

## 4. What the root proof actually does

The source proof is [S_WeierstrassCurve_modularity_of_semistableModel.lean](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/P2M/Sol/S_WeierstrassCurve_modularity_of_semistableModel.lean) (212 lines; pinned blob 10050373d3d09a3e30124be553113772d70d799f). It splits on W.ModRepIsIrreducible(3).

### Branch A — mod-3 irreducible

1. Apply the residual-modularity theorem at p = 3.
2. Obtain M₃, positive, residual modularity, the q³-free condition away from 3, and the conditional inertia-fixed-torsion condition when 9 divides M₃.
3. Apply the p = 3 restricted lifting theorem.
4. Convert the exact conductor-level result into IsModular.

The residual-modularity proof first invokes FLT.No2BridgeWiring.weightOneNewformExists_levelAtThree_not_cube_dvd, which supplies a weight-one eigensystem/lattice package with the level and local conditions. FLT.AbstractIntegralStructure.exists_weight_two_eigenform_congruent_of_isLatticeRealized turns that package into the normalized weight-two form and maximal ideal used in IsResiduallyModularOfLevel.

### Branch B — mod-3 reducible, hence mod-5 irreducible

1. From modThreeOrFiveIrreducible, infer mod-5 irreducibility.
2. Apply the **public** threeFiveSwitchCurve theorem to obtain W′, its semistability and mod-3 irreducibility, and the mod-5 trace congruence at common good primes q ≠ 5.
3. Apply the p = 3 branch to W′, obtaining a modular model at an exact squarefree conductor level N.
4. Use isResiduallyModularOfLevel_of_switch to transfer that model's mod-5 residual coefficient congruence to W at the same level N.
5. Since N is squarefree, infer 25 ∤ N; squarefreeness also implies q³ ∤ N for every prime q ≠ 5.
6. Apply the p ∈ {3,5} restricted lifting theorem with p = 5, then convert the exact conductor-level result into IsModular.

This is the 3–5 switch used in the published Wiles route: the auxiliary curve supplies mod-3 irreducibility while its 5-torsion equivalence transfers the relevant mod-5 trace information. The formal result here is stated in the source's trace and residual-modularity predicates, not as an unqualified isomorphism of the full Galois representations.

### Link from S4 into the S5 input

The external FreyPackage.modularRepOfConductorLevel₁₆' construction consumes the exact conductor-level model produced by this S4 route. It extracts the normalized eigenform and then chooses a maximal ideal containing the exponent prime in the integral closure, yielding the FreyPackage.ModularRepOfLevel bundle used by level lowering. Thus the S4 output is converted into the precise residual trace-congruence input for S5.

## 5. Three distinct 3–5 switch interfaces

These names are similar but their types are not interchangeable.

| Name | Where defined | What it contains |
|---|---|---|
| Abstract WeierstrassCurve.ThreeFiveSwitchCurve | Definitions/Def_WeierstrassCurve_ModularityProps.lean | A proposition whose auxiliary W′ carries mod-3 irreducibility, ModRepHasUnipotent(3), an additional local-at-3 disjunction, and the mod-5 trace congruence. |
| Public WeierstrassCurve.threeFiveSwitchCurve theorem | Theorems/Thm_WeierstrassCurve_threeFiveSwitchCurve.lean | From Δ, semistability and mod-5 irreducibility, returns W′ with Δ′, semistability, mod-3 irreducibility and the common-good-prime trace congruence. Its conclusion does **not** contain the abstract predicate's unipotence or extra local-at-3 fields. |
| WeierstrassCurve.ThreeFiveSwitchCurveAtThreeConditioned | Definitions/Def_WeierstrassCurve_ThreeFiveSwitchConditioned.lean | A separate conditioned proposition with its own local-at-3 implication; it is not the public theorem's name or output type. |

The two checked proof consumers on the main S4/S5 route — S_WeierstrassCurve_modularity_of_semistableModel and S_FreyPackage_modularRepOfConductorLevel — call the public threeFiveSwitchCurve theorem. A fixed-revision code search for ThreeFiveSwitchCurve finds its abstract definition and the public theorem's consumers; a separate search for ThreeFiveSwitchCurveAtThreeConditioned finds only that definition and its generated documentation. The checked root composition does not construct an abstract ThreeFiveSwitchCurve witness. This closes the specific naming/type ambiguity for the audited route; it does not certify unrelated transitive code.

## 6. Direct proof-support crosswalk — content inspected and pinned

The 16 theorem/solution pairs below are the direct content-bearing route from the p=3 weight-one eigensystem through the weight-two Hecke datum, ordinary/flat deformation, patching, and exact conductor output. Their wrapper and solution blob SHAs were fetched at immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2` and added to `data/source-pins.json.

Text scans of the 32 theorem/proof files found no `sorry`, `admit`, `axiom` declaration or `unsafe` token. This is selected static source evidence, not an external Lean 4.33.1 rebuild or transitive closure of all imports.

| Theorem contract | Wrapper blob SHA | Solution source | Solution blob SHA | Proof-spine role |
|---|---|---|---|---|
| `Theorems/Thm_FLT_No2BridgeWiring_weightOneNewformExists_levelAtThree_not_cube_dvd.lean` | `45a4edb2d3c2cf5ae08e153be5de8c0a6256ba92` | `P2M/Sol/S_FLT_No2BridgeWiring_weightOneNewformExists_levelAtThree_not_cube_dvd.lean` | `eba88fdc95d240c88f2a297ec571bb09f2853a35` | χ₋₃ weight-one eigensystem, integral lattice, good-prime trace congruence and conditional inertia package. |
| `Theorems/Thm_FLT_AbstractIntegralStructure_exists_weight_two_eigenform_congruent_of_isLatticeRealized.lean` | `122befe0ba0e03ee32c449616ee798df8f4416d8` | `P2M/Sol/S_FLT_AbstractIntegralStructure_exists_weight_two_eigenform_congruent_of_isLatticeRealized.lean` | `e9a2553778fa0e5972a5ee4e315264ea571951f2` | Converts integral weight-one Hecke lattice into normalized weight-two newform and maximal ideal above 3. |
| `Theorems/Thm_WeierstrassCurve_exists_heckeGaloisRepDatum_of_isResiduallyModularOfLevel_capped.lean` | `7612ad9d43ac304212b63b1e7c3cecaccef862e5` | `P2M/Sol/S_WeierstrassCurve_exists_heckeGaloisRepDatum_of_isResiduallyModularOfLevel_capped.lean` | `be00efb9b05a43c125740c713f29aa4176fe9d60` | Builds bad-prime set, capped level, Hecke character and Hecke–Galois datum; W3Glue builds Frey residual representation and Frobenius characteristic polynomials. |
| `Theorems/Thm_CuspForm_exists_galoisRep_of_point.lean` | `ed0943eaf4c1f491fbd5f7f6e92c89c14c01d076` | `P2M/Sol/S_CuspForm_exists_galoisRep_of_point.lean` | `875c3e5b98af6211ef1b3f89854ae619be60bb60` | Constructs finite DVR coefficient extension and two-dimensional adic Galois representation, unramified outside N and p. |
| `Theorems/Thm_CuspForm_exists_heckeGaloisRepDatum_pi_eq_and_isUnramifiedAt_of_exists_galoisRep_of_point.lean` | `26109fa50b03405cd685fbd35ea1af9d8edff490` | `P2M/Sol/S_CuspForm_exists_heckeGaloisRepDatum_pi_eq_and_isUnramifiedAt_of_exists_galoisRep_of_point.lean` | `d15e2a857db2c5341db766977ee8f396e18402a6` | Promotes adic representation and Hecke map to HeckeGaloisRepDatum, retaining map and unramified-away-from-N property. |
| `Theorems/Thm_CuspForm_HeckeGaloisRepDatum_residual_isEquiv_baseChangeAlong_residualGaloisRepOf.lean` | `026368351a6dbc1aeb0b11841f3070a922846b2c` | `P2M/Sol/S_CuspForm_HeckeGaloisRepDatum_residual_isEquiv_baseChangeAlong_residualGaloisRepOf.lean` | `876297e79256732ca20475e5c887ca80b78feafa` | Identifies Hecke-datum residual representation with Frey p-torsion by absolute irreducibility, Frobenius polynomials and density. |
| `Theorems/Thm_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_ordinaryCondition.lean` | `ce476ec47dcfa8fa4a3312a0eb1d9cd7d0b35ae5` | `P2M/Sol/S_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_ordinaryCondition.lean` | `d6cd383acdb5431be7fab8db109da9041e34b35d` | Derives ordinary p-local condition, cyclotomic determinant and unramifiedness outside S from semistable Frey representation. |
| `Theorems/Thm_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_flatCondition_of_ne_two.lean` | `137a7074444c6ab04c0222779b44538f8b5a8263` | `P2M/Sol/S_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_flatCondition_of_ne_two.lean` | `752feb6225bd2242c85bf9143a19f9bd8448fed6` | Derives finite-flat p-local Hopf condition, cyclotomic determinant and unramifiedness outside S for good p with p|a_p. |
| `Theorems/Thm_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_inertia_moves_torsion_of_eq_three_capped_of_not_cube_dvd.lean` | `05b25a5878aca1582969e675f454312967185918` | `P2M/Sol/S_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_inertia_moves_torsion_of_eq_three_capped_of_not_cube_dvd.lean` | `d44b4a6d3d4dd433d892b3ab0d66f001a0d268f0` | p=3 patching with conditional inertia-fixed-torsion exclusion when 9 divides starting level; outputs Hecke–Galois and Taylor–Wiles patching data. |
| `Theorems/Thm_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_not_sq_dvd_capped_of_not_cube_dvd.lean` | `11d545f6b4a297a23e1849266f9ed46fc6f9f7f4` | `P2M/Sol/S_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_not_sq_dvd_capped_of_not_cube_dvd.lean` | `38e3b293456308ee261125a5cde4c9bd7425fc16` | p∈{3,5}, p²∤M₀ patch path; constructs finite coefficient extension, Hecke datum and patching data. |
| `Theorems/Thm_WeierstrassCurve_nonempty_deformationRingData_ordinaryCondition_of_isSemistableModel.lean` | `deb07e59fec99fd5aa6aacc801108c6d407cc370` | `P2M/Sol/S_WeierstrassCurve_nonempty_deformationRingData_ordinaryCondition_of_isSemistableModel.lean` | `94e4a4329a77696d9c5972522f0c20584c06bbf0` | Constructs universal ordinary deformation-ring datum. |
| `Theorems/Thm_WeierstrassCurve_nonempty_deformationRingData_flatCondition_of_isSemistableModel.lean` | `ce77239eddcc58ce75b69748f39abba74cb6047a` | `P2M/Sol/S_WeierstrassCurve_nonempty_deformationRingData_flatCondition_of_isSemistableModel.lean` | `459626e722c4be652ee8cee69215aeae4f127d93` | Constructs universal finite-flat deformation-ring datum. |
| `Theorems/Thm_GaloisRep_DeformationRingData_exists_surjective_algHom_of_heckeGaloisRepDatum.lean` | `44ff7aadab1dc3590d99455ffe211c8072f0cf7f` | `P2M/Sol/S_GaloisRep_DeformationRingData_exists_surjective_algHom_of_heckeGaloisRepDatum.lean` | `55a1cf73bf3ecc9a4d9fbbdc9e9041a785169ac4` | Universal deformation property and Hecke datum give local deformation-ring-to-Hecke-algebra map. |
| `Theorems/Thm_WeierstrassCurve_isModularModelOfLevel_of_patchingDatum.lean` | `b52039f2b391e688a91dd39d8a23c39ed2378572` | `P2M/Sol/S_WeierstrassCurve_isModularModelOfLevel_of_patchingDatum.lean` | `8ed7bc6c8911cb52bda73cc11496fbc5158c6828` | Patched module proves R→T bijective; Frobenius matching constructs normalized weight-two form. |
| `Theorems/Thm_WeierstrassCurve_isModularModelOfLevel_conductorLevel_of_not_cube_dvd_of_modRepIsIrreducible_of_not_sq_dvd.lean` | `7fc80b9d100d6f66bd0565d2e559a3444630f669` | `P2M/Sol/S_WeierstrassCurve_isModularModelOfLevel_conductorLevel_of_not_cube_dvd_of_modRepIsIrreducible_of_not_sq_dvd.lean` | `4e34038171064df8cbc87a816196d5917ed49b47` | Removes auxiliary level factors under local support and exponent conditions. |
| `Theorems/Thm_WeierstrassCurve_isModularModelOfExactConductorLevel_of_level_conductorLevel.lean` | `95c8cdbbb32c2df23b2f3d80b30ba970021221f9` | `P2M/Sol/S_WeierstrassCurve_isModularModelOfExactConductorLevel_of_level_conductorLevel.lean` | `a629924b126f355f88527560130477734c948005` | Exact squarefree discriminant-support conductor target. |

Three supporting definitions are also pinned:

| Definition source | Blob SHA | Role |
|---|---|---|
| `Definitions/Def_GaloisRep_DeformationRingData.lean` | `96516e01f35e9b2ebff11ec480480054826003c3` | S4 complete local universal deformation ring and mapping property. |
| `Definitions/Def_CuspForm_HeckeGaloisRepDatum.lean` | `4c2fe87db4cf09766c1f480ca1421af15a28a4a3` | S4 Hecke map, residual compatibility, adic Galois representation and Frobenius polynomials. |
| `Definitions/Def_Algebra_PatchingDatum.lean` | `9556a753af871ed626420f3c3ce63a2a8920cb56` | S4 Taylor–Wiles power-series level system and finite module presentations. |

`Definitions/Def_GaloisRep_LocalConditions.lean` and `Definitions/Def_GaloisRep_Flat.lean` were already pinned in the shared local-condition group; their registry roles now identify the S4 use as well.

### 6.1 Direct S4 proof spine

1. **Weight one.** The level-three wrapper invokes the explicit Langlands–Tunnell lift, then constructs the character-`χ₋₃` weight-one eigensystem, integral lattice/basis, good-prime trace congruences modulo 3, and conditional inertia-fixed-torsion conclusion when the starting level is divisible by 9.
2. **Weight two.** The integral Hecke lattice and occurrence argument produce a normalized weight-two newform and a maximal ideal containing 3, with good-prime coefficients congruent to the weight-one eigensystem.
3. **Frey residual and Hecke bridge.** The capped-level constructor chooses S to contain p and every prime dividing the discriminant, and N with M₀∣N, q²∣N and q³∤N for q∈S, q≠p; it separates p-ordinary and p-flat exponents. `W3Glue.exists_curveBridgeResidual` constructs the Frey residual representation from p-torsion, obtains global absolute irreducibility from irreducibility plus oddness for p≠2, and matches Frobenius characteristic polynomials by trace `a_ℓ` and determinant ℓ. The adic representation is promoted to Hecke–Galois datum and its residual representation identified with Frey p-torsion by Frobenius density and characteristic-polynomial comparison.
4. **The p-local alternatives.** The ordinary branch proves cyclotomic determinant, a decomposition-stable rank-one direct summand with inertia trivial on its quotient, and unramifiedness outside S. The flat branch proves cyclotomic determinant and the finite-flat Hopf-algebra condition for finite quotients of the representation, again with unramifiedness outside S. The p=3 lift uses the extra inertia-fixed-torsion exclusion when 9 divides the starting level; the p∈{3,5} route instead assumes p²∤M₀.
5. **Deformation and patching.** The ordinary/flat constructors provide universal local deformation-ring data. A finite coefficient extension and Hecke datum give the local deformation-ring-to-Hecke-algebra map. The Taylor–Wiles patching datum contains a power-series level tower and finite module presentations; the patched-module proof establishes the R→T bijection and matches Frobenius polynomials to obtain a normalized weight-two form.
6. **Conductor output.** The conductor-level reduction removes auxiliary level factors under the recorded local support/exponent conditions. The final wrapper identifies the squarefree prime support with that of the discriminant and supplies the exact conductor-level modular model.

Routine imports below these named transitions remain outside this bounded crosswalk unless they contribute a material field, hypothesis or conclusion used by a root inference.

## 7. Primary-literature comparison

The bibliography and stable source links are in [PRIMARY_SOURCES.md](../references/PRIMARY_SOURCES.md): [Wiles (1995)](https://annals.math.princeton.edu/1995/141-3/p01) and [Taylor–Wiles (1995)](https://annals.math.princeton.edu/1995/141-3/p02).

- **Wiles, Theorem 5.1, p. 541 (weight one).** The formal p=3 branch constructs the specific character-`χ₋₃` weight-one eigensystem by an explicit Langlands–Tunnell lift, with its integral lattice and mod-3 Frobenius trace data. This is a specialized implementation, not a generic restatement for every odd solvable two-dimensional representation.
- **Wiles, Theorem 0.4, p. 448 (global target).** Every semistable elliptic curve over ℚ is modular. This is the classical target of S4; the formal output is the trace-based `IsModularModelOfExactConductorLevel` predicate. No unrestricted identification with every classical definition is claimed here.
- **Wiles, Theorem 0.2, pp. 447–448 (lifting hypotheses).** Wiles's statement includes absolute irreducibility after restriction to a specified quadratic field and, for ramified q ≡ −1 (mod p), a local alternative on the decomposition/inertia representation. The formal deformation types require absolute irreducibility of the residual representation over its residue field; `W3Glue` obtains this globally from Frey irreducibility and oddness. Global absolute irreducibility is not the same statement as absolute irreducibility after restriction to the quadratic-field subgroup. The explicit `ordinaryCondition`/`flatCondition` types state the p-local condition and unramifiedness outside S; the separate `minimalOrdinaryCondition`/`minimalFlatCondition` add unipotent inertia at S\{p}, not textually Wiles's ramified-prime alternative. The current root contracts do not establish a clause-by-clause equivalence with Theorem 0.2.
- **Taylor–Wiles (1995), pp. 553–572.** The formal `PatchingDatum` is a finite-level power-series/module-presentation structure, and the patched-module proof derives the R→T bijection used for modularity. This is a structural Taylor–Wiles comparison. The root wrappers do not identify every local deformation hypothesis and auxiliary-prime condition with the paper's hypotheses; no theorem-level equivalence is claimed.

**Classification:** direct S4 proof bodies and their material interfaces are now source-pinned and inspected. Exact Wiles/Taylor–Wiles local-hypothesis equivalence remains unresolved at the points above. No general modularity-lifting theorem equivalence is claimed.

## 8. S4 closeout boundary

The direct content-bearing S4 proof chain is source-pinned: weight-one/weight-two bridge, Frey residual-to-Hecke Galois comparison, ordinary/flat p-local conditions, both restricted finite-extension/patching routes, R→T modularity and conductor-level output. The 16 wrapper/solution pairs and three supporting definitions are listed in §6 and `references/PINNED_SOURCES.md` §121.

The remaining S4 gate is narrow: compare the exact formal local hypotheses and residual absolute-irreducibility requirement with Wiles Theorem 0.2 and Taylor–Wiles 1995. Do not conflate global residual absolute irreducibility with absolute irreducibility after restriction to Wiles's quadratic field, or the formal unipotent-inertia condition with Wiles's ramified-prime alternative.

Do not expand routine imports or mark S4 complete solely because proof bodies are pinned. The selected proof-body scan is static; no external Lean 4.33.1 replay is claimed.

**S4 remains PARTIALLY_SOURCE_AUDITED.**
