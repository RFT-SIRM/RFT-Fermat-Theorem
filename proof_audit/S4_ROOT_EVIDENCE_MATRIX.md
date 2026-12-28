# S4 root evidence matrix — semistable modularity

**External source:** anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2  
**External Mathlib:** leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d  
**Snapshot:** 28 December 2026

## Scope and evidence boundary

This matrix records the exact S4 contracts and the composition used by the pinned root proof. It is a static review of the named declarations and selected proof bodies at the immutable upstream revision. It is not a rebuild of the external Lean project, a complete transitive audit of the deformation/Hecke/patching infrastructure, or a proof that the restricted formal theorems are equivalent to Wiles's general theorems.

**S4 remains PARTIALLY_SOURCE_AUDITED.** The root route and its two branches are now explicit. The direct deformation-ring/Hecke/patching support wrappers identified below are not all represented in this repository's source-pin registry, and the exact hypothesis-by-hypothesis comparison with Wiles and Taylor–Wiles remains open.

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

## 6. Direct support inputs still outside this project's pin registry

The following exact theorem wrappers were fetched from the immutable upstream snapshot and their wrapper blob SHAs checked. They are direct content-bearing support for the selected S4 proof chain, but they are **not currently entries in this project's data/source-pins.json**. Their solution bodies and deeper dependencies have not been added to the project audit. They are therefore recorded as an explicit open boundary, not silently treated as source-pinned or fully audited.

| Direct support theorem | Upstream wrapper blob SHA | Role in the S4 construction |
|---|---|---|
| FLT.No2BridgeWiring.weightOneNewformExists_levelAtThree_not_cube_dvd | 45a4edb2d3c2cf5ae08e153be5de8c0a6256ba92 | Supplies the level-3 weight-one eigensystem, integral basis/lattice realization, mod-3 trace congruence, q³-free support and conditional inertia package. |
| FLT.AbstractIntegralStructure.exists_weight_two_eigenform_congruent_of_isLatticeRealized | 122befe0ba0e03ee32c449616ee798df8f4416d8 | Converts the integral Hecke eigensystem/lattice into the normalized weight-two eigenform and maximal ideal used for residual modularity. |
| WeierstrassCurve.exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_inertia_moves_torsion_of_eq_three_capped_of_not_cube_dvd | 05b25a5878aca1582969e675f454312967185918 | Builds the finite extension, bad-prime set, Hecke–Galois datum and patching datum for the p = 3 local condition. |
| WeierstrassCurve.exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_not_sq_dvd_capped_of_not_cube_dvd | 11d545f6b4a297a23e1849266f9ed46fc6f9f7f4 | Corresponding finite-extension/Hecke–Galois/patching construction for the p² ∤ M₀ route. |
| WeierstrassCurve.nonempty_deformationRingData_ordinaryCondition_of_isSemistableModel | deb07e59fec99fd5aa6aacc801108c6d407cc370 | Produces ordinary deformation data in the good-at-p / nondivisible-trace case. |
| WeierstrassCurve.nonempty_deformationRingData_flatCondition_of_isSemistableModel | ce77239eddcc58ce75b69748f39abba74cb6047a | Produces flat deformation data in the good-at-p / divisible-trace case. |
| GaloisRep.DeformationRingData.exists_surjective_algHom_of_heckeGaloisRepDatum | 44ff7aadab1dc3590d99455ffe211c8072f0cf7f | Supplies the surjective local map from the deformation ring to the Hecke algebra and identifies the associated Galois deformations. |
| WeierstrassCurve.isModularModelOfLevel_of_patchingDatum | b52039f2b391e688a91dd39d8a23c39ed2378572 | Converts the deformation/Hecke identification and patching datum into a normalized weight-two eigenform at the constructed level. |
| WeierstrassCurve.isModularModelOfLevel_conductorLevel_of_not_cube_dvd_of_modRepIsIrreducible_of_not_sq_dvd | 7fc80b9d100d6f66bd0565d2e559a3444630f669 | Removes auxiliary prime factors and passes from the constructed level to the conductor level. |
| WeierstrassCurve.isModularModelOfExactConductorLevel_of_level_conductorLevel | 95c8cdbbb32c2df23b2f3d80b30ba970021221f9 | Converts the conductor-level modular model to the exact squarefree-discriminant-support target. |

The switch route also uses threeFiveAuxiliaryCurveExists and apOfModel_congr_of_torsionGaloisCongruent; both wrappers are already represented in the current source registry. The 15-isogeny classification used by modThreeOrFiveIrreducible is already pinned as well.

**No new source pins are added by this matrix.** The list above is the smallest presently identified direct proof-support boundary to consider for any later content audit; do not recursively traverse their imports unless a specific mathematical hinge requires it.

## 7. Primary-literature comparison

The bibliography and stable source links are in [PRIMARY_SOURCES.md](../references/PRIMARY_SOURCES.md).

- **Wiles, Theorem 0.2, pp. 447–448:** a modularity-lifting theorem for an irreducible residual representation, with additional absolute-irreducibility over a specified quadratic field and a local condition at ramified primes congruent to −1 modulo p. The formal S4 lifts instead expose the p = 3 inertia-fixed-torsion condition conditional on 9 dividing the residual level, or the p² ∤ M₀ condition for p ∈ {3,5}, together with q³-free level support. These hypotheses must be compared clause by clause before claiming equivalence.
- **Wiles, Theorem 0.4, p. 448:** every semistable elliptic curve over ℚ is modular. This is the global mathematical target of the S4 route. The local predicate IsModular is a specific trace/eigenform formulation; this matrix does not prove its equivalence to every classical definition of modularity.
- **Wiles, Theorem 5.1, p. 541:** the weight-one modularity input underlying the Langlands–Tunnell step. The formal route specializes this to the level-3, character-χ₋₃ eigensystem and the stated residual trace/local data; exact hypothesis matching remains open.
- **Taylor–Wiles (1995), pp. 553–572:** the paper establishes complete-intersection properties for the Hecke algebras needed in Wiles's argument. The formal lift uses DeformationRingData, HeckeGaloisRepDatum, PatchingDatum and a surjective deformation-ring-to-Hecke-algebra map. This is a structural R=T/patching correspondence, not a completed theorem-by-theorem equivalence audit.

No claim is made that the S4 wrappers are identical to Wiles Theorem 0.2 or that every local condition in the source has already been matched to a page in Wiles/Taylor–Wiles.

## 8. S4 closeout boundary

The root contracts, two-case composition, exact conductor-level output, S4-to-S5 conversion, and three distinct 3–5 switch interfaces are now mapped. The following remain open:

1. Audit the listed direct theorem support bodies for the weight-one-to-weight-two conversion and deformation/Hecke/patching chain, expanding deeper inputs only where they carry necessary mathematical content.
2. Compare each restricted local and level hypothesis with the exact Wiles/Taylor–Wiles statements and record any non-equivalence or additional formal assumption.
3. Do not mark S4 complete solely because the root route is mapped or because additional wrapper pins exist.

**S4 remains PARTIALLY_SOURCE_AUDITED.** This matrix closes the root-contract and switch-interface map, not the deformation/patching dependency audit, literature comparison, or external Lean 4.33.1 replay.
