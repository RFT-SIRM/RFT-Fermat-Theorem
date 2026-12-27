# Fermat's Last Theorem — exact target

## 1. Classical statement

For every natural-number exponent n greater than two, there are no positive integers a, b, c such that a^n + b^n = c^n.

The theorem concerns all exponents greater than two. It is not restricted to prime exponents in its final statement.

## 2. Positive-natural formulation

The local Lean-facing formulation is:

For every natural number n with 3 ≤ n, and every positive natural numbers a, b, c, one has a^n + b^n ≠ c^n.

This is the form stated by the pinned external declaration fermat_last_theorem, with the hypothesis 3 ≤ n.

## 3. Mathlib formulation

The local project imports Mathlib.NumberTheory.FLT.Basic. Mathlib defines:

- FermatLastTheoremWith R n: no nonzero triple in a semiring R solves the equation at exponent n;
- FermatLastTheoremFor n: the natural-number instance for a fixed exponent;
- FermatLastTheorem: the assertion ∀ n ≥ 3, FermatLastTheoremFor n.

For natural numbers, nonzero and positive are equivalent. The Lean file RFTFermat/Target.lean checks this formulation bridge locally.

Mathlib also provides a fixed-exponent equivalence between the natural-number and integer formulations. The project records that fact as an imported library result; it does not silently replace the domain without citing the lemma.

## 4. Integer formulation

For n > 2, if integers x, y, z satisfy x^n + y^n = z^n, then at least one of x, y, z is zero. Unlike the positive-natural form, this formulation allows negative integers and explicitly identifies trivial zero solutions.

The external verification record checks this integer statement, the positive-natural statement and Mathlib's own statement as equivalent target forms.

## 5. Exponent reduction is part of the proof

A proof for prime exponents alone is not yet the full theorem. The reduction from arbitrary n > 2 to the exponent-four case, exponent three, and odd prime exponents at least five is a separate mathematical step. The exact reduction used by the pinned formalization is mapped in proof_audit/PROOF_SPINE.md.

## 6. Conventions

- Exponent: natural number n, with n ≥ 3 (equivalently n > 2).
- Base domain in the main local target: ℕ.
- Positivity in the classical statement: a, b, c > 0.
- Equivalent Lean condition: a, b, c ≠ 0 in ℕ.
- Integer form: arbitrary x, y, z ∈ ℤ, with trivial zero cases permitted.
- No prime-exponent assumption is included in the final statement.

Any future variant over another ring, number field, polynomial ring or exponent range must be recorded as a separate proposition with its own hypotheses.
