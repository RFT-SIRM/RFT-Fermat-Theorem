# Statement comparison

## Forms under comparison

| Form | Domain | Exponent condition | Conclusion |
|---|---|---|---|
| Classical positive form | a, b, c ∈ ℕ | n > 2 | No positive solution to a^n + b^n = c^n. |
| External top-level Lean form | a, b, c ∈ ℕ | 3 ≤ n | a^n + b^n ≠ c^n, assuming all three are positive. |
| Mathlib form | a, b, c ∈ ℕ | n ≥ 3 | No solution with all three entries nonzero. |
| Integer form | x, y, z ∈ ℤ | n > 2 | Every solution has x = 0, y = 0 or z = 0. |

## Natural-number positivity versus nonzero

For natural numbers, x ≠ 0 is equivalent to 0 < x. The local Lean theorem in RFTFermat/Target.lean proves the positive-natural statement equivalent to the imported Mathlib target.

## Integer versus natural numbers

Mathlib's FLT development includes a fixed-exponent equivalence between the natural-number and integer forms. The external MIT verification page explicitly records the bridge from the Mathlib form to the integer challenge statement.

When this repository uses the integer form, it must cite the actual equivalence lemma and state its exponent assumptions. It must not infer the equivalence merely from a visual similarity of the equations.

## Exponent convention

The conditions n > 2 and 3 ≤ n are equivalent for natural-number exponents. Prime-exponent reduction is a proof technique, not part of the final theorem statement.

## Scope boundary

The statement bridge is elementary and local. It is not the deep FLT proof. No part of this comparison formalizes the Frey curve, modularity, Galois representations or level lowering.
