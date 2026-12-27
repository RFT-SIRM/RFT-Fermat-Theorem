module

public import Mathlib.NumberTheory.FLT.Basic

@[expose] public section

namespace RFTFermat

/-- The canonical Fermat Last Theorem statement supplied by Mathlib. -/
abbrev Target : Prop := _root_.FermatLastTheorem

/-- Explicit positive-natural formulation used in this research project. -/
def PositiveNatStatement : Prop :=
  ∀ n : ℕ, 3 ≤ n →
    ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → a ^ n + b ^ n ≠ c ^ n

/--
The positive-natural and nonzero-natural formulations of FLT are equivalent.
This theorem checks statement conventions only; it is not a proof of FLT.
-/
theorem positiveNat_iff_target :
    PositiveNatStatement ↔ Target := by
  constructor
  · intro h n hn a b c ha hb hc
    exact h n hn a b c
      (Nat.pos_of_ne_zero ha)
      (Nat.pos_of_ne_zero hb)
      (Nat.pos_of_ne_zero hc)
  · intro h n hn a b c ha hb hc
    exact h n hn a b c
      (Nat.ne_of_gt ha)
      (Nat.ne_of_gt hb)
      (Nat.ne_of_gt hc)

end RFTFermat
