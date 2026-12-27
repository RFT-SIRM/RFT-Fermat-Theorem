# S4–S6 declaration and proof-file snapshot

**External repository:** `anthropics/fermats-last-theorem`  
**Immutable revision:** `6e837e75355538c7f80bab5b956861e86c4eacc2`

## Status boundary

This snapshot records the existence, blob identifiers, import lines and selected declaration headers of the external files. It does not review their complete proof bodies, imported theorem types or mathematical validity. It must not be treated as a completed S4–S6 audit. The source map and acceptance gates remain authoritative.

### S4 — FreyPackage.frey_isModular

**File:** `Theorems/Thm_FreyPackage_frey_isModular.lean`  
**Blob SHA:** `1f6a04d17046ed1770b6c667b490423ac08962f9`  
**Registry pin:** `1f6a04d17046ed1770b6c667b490423ac08962f9`  
**Pin match:** yes  
**Lines:** 132

**Direct imports**

- 1: import Mathlib
- 2: import Definitions.Def_FLTPrelim_FreyPackage
- 3: import Definitions.Def_FLTPrelim_GaloisRep
- 4: import Definitions.Def_FLTPrelim_Modularity
- 5: import Definitions.Def_FLTPrelim_ModularRep
- 6: import Definitions.Def_FLTPrelim_Ramification
- 7: import Definitions.Def_FLTPrelim_CofixedLine
- 8: import P2M.Util
- 9: import P2M.Sol.S_FreyPackage_frey_isModular

**Declaration headers (first matching declarations)**

Line 131:
```lean
theorem FreyPackage.frey_isModular (P : FreyPackage) : P.freyCurve.IsModular := by p2m_exact_reverting @_root_.P2MW.S_FreyPackage_frey_isModular.solution

```

---

### S4 — FreyPackage.frey_isModular

**File:** `P2M/Sol/S_FreyPackage_frey_isModular.lean`  
**Blob SHA:** `8a17cf24346037e3901d7bc0ec75f0694e8fe944`  
**Registry pin:** `8a17cf24346037e3901d7bc0ec75f0694e8fe944`  
**Pin match:** yes  
**Lines:** 260

**Direct imports**

- 1: import Theorems.Thm_WeierstrassCurve_modularity_of_semistableModel
- 2: import P2M.Util

**Declaration headers (first matching declarations)**

Line 131:
```lean
theorem freyCurveInt_map (P : FreyPackage) :
    (freyCurveInt P).map (algebraMap ℤ ℚ) = freyCurve P := by
```

Line 162:
```lean
theorem freyCurve_Δ (P : FreyPackage) :
    P.freyCurve.Δ = (P.a * P.b * P.c) ^ (2 * P.p) / 2 ^ 8 := by
```

Line 172:
```lean
def c₄Int (P : FreyPackage) : ℤ :=
  (P.a ^ P.p) ^ 2 + P.a ^ P.p * P.b ^ P.p + (P.b ^ P.p) ^ 2

theorem freyCurve_c₄_eq_intCast (P : FreyPackage) : P.freyCurve.c₄ = (c₄Int P : ℚ) := by
```

Line 175:
```lean
theorem freyCurve_c₄_eq_intCast (P : FreyPackage) : P.freyCurve.c₄ = (c₄Int P : ℚ) := by
  simp only [WeierstrassCurve.c₄, WeierstrassCurve.b₂, WeierstrassCurve.b₄, freyCurve, c₄Int]
  push_cast
  field_simp
  ring

theorem c₄Int_eq_sub (P : FreyPackage) : c₄Int P = (P.c ^ P.p) ^ 2 - (P.a * P.b) ^ P.p := by
```

Line 181:
```lean
theorem c₄Int_eq_sub (P : FreyPackage) : c₄Int P = (P.c ^ P.p) ^ 2 - (P.a * P.b) ^ P.p := by
  rw [c₄Int, ← P.hFLT, mul_pow]
  ring

theorem not_dvd_c₄Int (P : FreyPackage) {q : ℤ} (hq : Prime q)
    (hqbad : q ∣ P.a * P.b * P.c) : ¬q ∣ c₄Int P := by
```

Line 185:
```lean
theorem not_dvd_c₄Int (P : FreyPackage) {q : ℤ} (hq : Prime q)
    (hqbad : q ∣ P.a * P.b * P.c) : ¬q ∣ c₄Int P := by
```

---

### S4 — WeierstrassCurve.modularity_of_semistableModel

**File:** `Theorems/Thm_WeierstrassCurve_modularity_of_semistableModel.lean`  
**Blob SHA:** `cf9263491f5a4c437773e6261b74c0e5fea58390`  
**Registry pin:** `cf9263491f5a4c437773e6261b74c0e5fea58390`  
**Pin match:** yes  
**Lines:** 132

**Direct imports**

- 1: import Mathlib
- 2: import Definitions.Def_FLTPrelim_FreyPackage
- 3: import Definitions.Def_FLTPrelim_GaloisRep
- 4: import Definitions.Def_FLTPrelim_Modularity
- 5: import Definitions.Def_FLTPrelim_ModularRep
- 6: import Definitions.Def_FLTPrelim_Ramification
- 7: import Definitions.Def_FLTPrelim_CofixedLine
- 8: import P2M.Util
- 9: import P2M.Sol.S_WeierstrassCurve_modularity_of_semistableModel

**Declaration headers (first matching declarations)**

Line 131:
```lean
theorem WeierstrassCurve.modularity_of_semistableModel (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0) (hW : W.IsSemistableModel) : (W.map (Int.castRingHom ℚ)).IsModular := by p2m_exact_reverting @_root_.P2MW.S_WeierstrassCurve_modularity_of_semistableModel.solution

```

---

### S4 — WeierstrassCurve.modularity_of_semistableModel

**File:** `P2M/Sol/S_WeierstrassCurve_modularity_of_semistableModel.lean`  
**Blob SHA:** `10050373d3d09a3e30124be553113772d70d799f`  
**Registry pin:** `10050373d3d09a3e30124be553113772d70d799f`  
**Pin match:** yes  
**Lines:** 213

**Direct imports**

- 1: import Theorems.Thm_WeierstrassCurve_isResiduallyModular_three_and_noInertiaFixedTorsion_and_not_cube_dvd_of_isSemistableModel
- 2: import Theorems.Thm_WeierstrassCurve_modularityLiftingAtConductor_threeFive_of_level_of_inertia_moves_torsion_of_eq_three_of_not_cube_dvd
- 3: import Theorems.Thm_WeierstrassCurve_modularityLiftingAtConductor_threeFive_of_level_of_not_sq_dvd_of_not_cube_dvd
- 4: import Theorems.Thm_WeierstrassCurve_modThreeOrFiveIrreducible
- 5: import Theorems.Thm_WeierstrassCurve_threeFiveSwitchCurve
- 6: import Theorems.Thm_WeierstrassCurve_isResiduallyModularOfLevel_of_switch
- 7: import Theorems.Thm_WeierstrassCurve_IsModularModelOfExactConductorLevel_isModularModelOfConductorLevel
- 8: import Theorems.Thm_WeierstrassCurve_isModular_map_of_isModularModel
- 9: import P2M.Util

**Declaration headers (first matching declarations)**

Line 142:
```lean
theorem liftingAtConductor_three_of_level_hns (p : ℕ) (hp : p = 3)
    (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0) (hW : W.IsSemistableModel) (hirr : W.ModRepIsIrreducible p)
    (M₀ : ℕ) [NeZero M₀] (hres₀ : W.IsResiduallyModularOfLevel p M₀)
    (hns : p ^ 2 ∣ M₀ →
      ∀ A : ValuationSubring (AlgebraicClosure ℚ), A.LiesOverPrime p →
        ∀ x : Submodule.torsionBy ℤ ((W.map (Int.castRingHom ℚ))⁄(AlgebraicClosure ℚ)).Point p,
          (∀ σ ∈ A.inertiaSubgroupIn ℚ, σ • x = x) → x = 0)
    (hM₀3 : ∀ q : ℕ, q.Prime → q ≠ p → ¬ q ^ 3 ∣ M₀) :
    Mlc1IsModularModelOfExactConductorLevel W :=
  modularityLiftingAtConductor_threeFive_of_level_of_inertia_moves_torsion_of_eq_three_of_not_cube_dvd p hp W hΔ hW hirr M₀ hres₀ hns hM₀3

theorem liftingAtConductor_threeFive_of_level_not_sq_dvd (p : ℕ) (hp : p = 3 ∨ p = 5)
    (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0) (hW : W.IsSemistableModel) (hirr : W.ModRepIsIrreducible p)
    (M₀ : ℕ) [NeZero M₀] (hres₀ : W.IsResiduallyModularOfLevel p M₀) (hM₀ : ¬ p ^ 2 ∣ M₀)
    (hM₀3 : ∀ q : ℕ, q.Prime → q ≠ p → ¬ q ^ 3 ∣ M₀) :
    Mlc1IsModularModelOfExactConductorLevel W :=
  modularityLiftingAtConductor_threeFive_of_level_of_not_sq_dvd_of_not_cube_dvd p hp W hΔ hW hirr M₀ hres₀ hM₀ hM₀3

theorem isModular_map_of_mlc1 {W : WeierstrassCurve ℤ} (h : Mlc1IsModularModelOfExactConductorLevel W) :
    (W.map (Int.castRingHom ℚ)).IsModular :=
  isModular_map_of_isModularModel
    (IsModularModelOfExactConductorLevel.isModularModelOfConductorLevel h).isModularModel

theorem modularity_of_semistableModel' (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0)
    (hW : W.IsSemistableModel) : (W.map (Int.castRingHom ℚ)).IsModular := by
```

Line 153:
```lean
theorem liftingAtConductor_threeFive_of_level_not_sq_dvd (p : ℕ) (hp : p = 3 ∨ p = 5)
    (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0) (hW : W.IsSemistableModel) (hirr : W.ModRepIsIrreducible p)
    (M₀ : ℕ) [NeZero M₀] (hres₀ : W.IsResiduallyModularOfLevel p M₀) (hM₀ : ¬ p ^ 2 ∣ M₀)
    (hM₀3 : ∀ q : ℕ, q.Prime → q ≠ p → ¬ q ^ 3 ∣ M₀) :
    Mlc1IsModularModelOfExactConductorLevel W :=
  modularityLiftingAtConductor_threeFive_of_level_of_not_sq_dvd_of_not_cube_dvd p hp W hΔ hW hirr M₀ hres₀ hM₀ hM₀3

theorem isModular_map_of_mlc1 {W : WeierstrassCurve ℤ} (h : Mlc1IsModularModelOfExactConductorLevel W) :
    (W.map (Int.castRingHom ℚ)).IsModular :=
  isModular_map_of_isModularModel
    (IsModularModelOfExactConductorLevel.isModularModelOfConductorLevel h).isModularModel

theorem modularity_of_semistableModel' (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0)
    (hW : W.IsSemistableModel) : (W.map (Int.castRingHom ℚ)).IsModular := by
```

Line 160:
```lean
theorem isModular_map_of_mlc1 {W : WeierstrassCurve ℤ} (h : Mlc1IsModularModelOfExactConductorLevel W) :
    (W.map (Int.castRingHom ℚ)).IsModular :=
  isModular_map_of_isModularModel
    (IsModularModelOfExactConductorLevel.isModularModelOfConductorLevel h).isModularModel

theorem modularity_of_semistableModel' (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0)
    (hW : W.IsSemistableModel) : (W.map (Int.castRingHom ℚ)).IsModular := by
```

Line 165:
```lean
theorem modularity_of_semistableModel' (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0)
    (hW : W.IsSemistableModel) : (W.map (Int.castRingHom ℚ)).IsModular := by
```

Line 208:
```lean
theorem solution (W : WeierstrassCurve ℤ) (hΔ : W.Δ ≠ 0) (hW : W.IsSemistableModel) :
    (W.map (Int.castRingHom ℚ)).IsModular :=
  WeierstrassCurve.modularity_of_semistableModel' W hΔ hW

end

```

---

### S5 — FreyPackage.level_lowering_to_two

**File:** `Theorems/Thm_FreyPackage_level_lowering_to_two.lean`  
**Blob SHA:** `c4612f847f4ed77c205d994a41d81ab189b97cb5`  
**Registry pin:** `c4612f847f4ed77c205d994a41d81ab189b97cb5`  
**Pin match:** yes  
**Lines:** 132

**Direct imports**

- 1: import Mathlib
- 2: import Definitions.Def_FLTPrelim_FreyPackage
- 3: import Definitions.Def_FLTPrelim_GaloisRep
- 4: import Definitions.Def_FLTPrelim_Modularity
- 5: import Definitions.Def_FLTPrelim_ModularRep
- 6: import Definitions.Def_FLTPrelim_Ramification
- 7: import Definitions.Def_FLTPrelim_CofixedLine
- 8: import P2M.Util
- 9: import P2M.Sol.S_FreyPackage_level_lowering_to_two

**Declaration headers (first matching declarations)**

Line 131:
```lean
theorem FreyPackage.level_lowering_to_two (P : FreyPackage) (hmod : P.freyCurve.IsModular) (hirr : GaloisRepIsIrreducible (K := AlgebraicClosure ℚ) ℚ P.freyCurve P.p) : ∃ f : CuspForm (CongruenceSubgroup.Gamma0 2) 2, f ≠ 0 := by p2m_exact_reverting @_root_.P2MW.S_FreyPackage_level_lowering_to_two.solution

```

---

### S5 — FreyPackage.level_lowering_to_two

**File:** `P2M/Sol/S_FreyPackage_level_lowering_to_two.lean`  
**Blob SHA:** `2122a495a2dae849dc3d6e53d5d7e54bd1aaadf8`  
**Registry pin:** `2122a495a2dae849dc3d6e53d5d7e54bd1aaadf8`  
**Pin match:** yes  
**Lines:** 135

**Direct imports**

- 1: import Theorems.Thm_FreyPackage_modularRepOfConductorLevel
- 2: import Theorems.Thm_FreyPackage_level_lowering_to_two_of_conductorLevel
- 3: import P2M.Util

**Declaration headers (first matching declarations)**

Line 130:
```lean
theorem solution (P : FreyPackage) (hmod : P.freyCurve.IsModular)
    (hirr : GaloisRepIsIrreducible (K := AlgebraicClosure ℚ) ℚ P.freyCurve P.p) :
    ∃ f : CuspForm (CongruenceSubgroup.Gamma0 2) 2, f ≠ 0 := by
```

---

### S6 — ModularForm.S2_Gamma0_2_eq_zero

**File:** `Theorems/Thm_ModularForm_S2_Gamma0_2_eq_zero.lean`  
**Blob SHA:** `308964318e901e3f9395f40e4b9b389b4a0320c7`  
**Registry pin:** `308964318e901e3f9395f40e4b9b389b4a0320c7`  
**Pin match:** yes  
**Lines:** 14

**Direct imports**

- 1: import Mathlib
- 2: import Definitions.Def_FLTPrelim_FreyPackage
- 3: import Definitions.Def_FLTPrelim_GaloisRep
- 4: import Definitions.Def_FLTPrelim_Modularity
- 5: import Definitions.Def_FLTPrelim_ModularRep
- 6: import Definitions.Def_FLTPrelim_Ramification
- 7: import Definitions.Def_FLTPrelim_CofixedLine
- 8: import P2M.Util
- 9: import P2M.Sol.S_ModularForm_S2_Gamma0_2_eq_zero

**Declaration headers (first matching declarations)**

Line 13:
```lean
theorem ModularForm.S2_Gamma0_2_eq_zero (f : CuspForm (CongruenceSubgroup.Gamma0 2) 2) : f = 0 := by p2m_exact_reverting @_root_.P2MW.S_ModularForm_S2_Gamma0_2_eq_zero.solution

```

---

### S6 — ModularForm.S2_Gamma0_2_eq_zero

**File:** `P2M/Sol/S_ModularForm_S2_Gamma0_2_eq_zero.lean`  
**Blob SHA:** `883075bd8ea836b04dd889fb018b17d7d2b0c9b1`  
**Registry pin:** `883075bd8ea836b04dd889fb018b17d7d2b0c9b1`  
**Pin match:** yes  
**Lines:** 216

**Direct imports**

- 1: import Mathlib.NumberTheory.ModularForms.NormTrace
- 2: import Mathlib.NumberTheory.ModularForms.DimensionFormulas.LevelOne
- 3: import Mathlib.NumberTheory.ModularForms.CongruenceSubgroups
- 4: import Mathlib.NumberTheory.ModularForms.ArithmeticSubgroups
- 5: import Mathlib.GroupTheory.Index
- 6: import Mathlib.Data.ZMod.Basic
- 7: import Mathlib.Tactic.FinCases
- 8: import P2M.Util

**Declaration headers (first matching declarations)**

Line 55:
```lean
lemma CuspForm.coe_norm_eq_coe_modularFormNorm [ℋ.HasDetPlusMinusOne] [CuspFormClass F 𝒢 k] :
    (CuspForm.norm ℋ f : ℍ → ℂ) = (ModularForm.norm ℋ f : ℍ → ℂ) := rfl

p2m_reactivate "P2MW.S_ModularForm_S2_Gamma0_2_eq_zero.CuspForm"
namespace CuspForm
p2m_open_scoped "CuspForm" in

private lemma _root_.CuspForm.norm_eq_zero_iff [ℋ.HasDetPlusMinusOne] [CuspFormClass F 𝒢 k] :
    CuspForm.norm ℋ f = 0 ↔ (f : ℍ → ℂ) = 0 := by
```

Line 77:
```lean
lemma coe_Gamma_one_eq_SL : (↑Γ(1) : Subgroup (GL (Fin 2) ℝ)) = 𝒮ℒ := by
  rw [CongruenceSubgroup.Gamma_one_top]
  ext x
  simp [Subgroup.mem_map, MonoidHom.mem_range]

lemma cuspForm_eq_zero_of_subgroup_eq {Γ₁ Γ₂ : Subgroup (GL (Fin 2) ℝ)} (h : Γ₂ = Γ₁)
    {k : ℤ} (H : ∀ g : CuspForm Γ₂ k, g = 0) (f : CuspForm Γ₁ k) : f = 0 := by
```

Line 82:
```lean
lemma cuspForm_eq_zero_of_subgroup_eq {Γ₁ Γ₂ : Subgroup (GL (Fin 2) ℝ)} (h : Γ₂ = Γ₁)
    {k : ℤ} (H : ∀ g : CuspForm Γ₂ k, g = 0) (f : CuspForm Γ₁ k) : f = 0 := by
```

Line 86:
```lean
theorem S6_levelOne_eq_zero (f : CuspForm Γ(1) 6) : f = 0 :=
  cuspForm_eq_zero_of_subgroup_eq coe_Gamma_one_eq_SL.symm
    (fun g => rank_zero_iff_forall_zero.mp
      (CuspForm.rank_eq_zero_of_weight_lt_twelve (by norm_num)) g) f

theorem S6_levelOne_eq_zero' {k : ℤ} (hk : k = 6) (f : CuspForm Γ(1) k) : f = 0 := by
```

Line 91:
```lean
theorem S6_levelOne_eq_zero' {k : ℤ} (hk : k = 6) (f : CuspForm Γ(1) k) : f = 0 := by
  subst hk; exact S6_levelOne_eq_zero f

private def firstColMod2 (g : SL(2, ℤ)) : ZMod 2 × ZMod 2 :=
  ((g.1 0 0 : ZMod 2), (g.1 1 0 : ZMod 2))

private lemma det_eq_one_mod2 (g : SL(2, ℤ)) :
    (g.1 0 0 : ZMod 2) * g.1 1 1 - g.1 0 1 * g.1 1 0 = 1 := by
```

Line 170:
```lean
theorem Gamma0_two_index_eq_three : (CongruenceSubgroup.Gamma0 2).index = 3 := by
  rw [Subgroup.index,
    Nat.card_congr (Equiv.ofBijective _ ⟨cosetToProj_injective, cosetToProj_surjective⟩),
    Nat.card_eq_fintype_card]
  decide

private lemma card_quotient_eq_three :
    Nat.card ((↑(CongruenceSubgroup.Gamma 1) : Subgroup (GL (Fin 2) ℝ)) ⧸
      (↑(CongruenceSubgroup.Gamma0 2) : Subgroup (GL (Fin 2) ℝ)).subgroupOf
        (↑(CongruenceSubgroup.Gamma 1))) = 3 := by
```

## Files not fetched

- All selected files were fetched.

## Remaining audit obligations

1. Read the complete declaration and proof body, not only the header and imports.
2. Follow every project-local theorem dependency to its declaration and proof file.
3. For imported Mathlib or external-project lemmas, record the exact version boundary.
4. Preserve all level, residual representation, inertia, semistability and finite-flat hypotheses.
5. Mark each stage SOURCE_AUDITED only after the complete local dependency chain and the matching classical result have been checked.
