# Classical reconstruction status

**Status: outline only. No complete reconstruction is claimed.**

The objective is to produce a readable proof record that can be compared line by line with the pinned formal development and with the primary literature.

## Reconstruction sequence

### C1 — Exponent reduction

Prove that a hypothetical solution at any exponent n > 2 yields a counterexample in one of the required cases: exponent three, exponent four, or an odd prime exponent at least five. State the divisibility argument and the treatment of powers of two explicitly.

### C2 — Primitive normalization

Starting from a nontrivial Fermat solution, remove the common gcd and apply the sign and parity normalizations used by the Frey construction. Prove that each transformation preserves the required equation and nonzero conditions.

### C3 — Frey curve

Define the integral Weierstrass model. Derive its invariants, discriminant and conductor data from the normalized Fermat solution. Verify:
- the discriminant is nonzero;
- the model is integral under the congruence and parity assumptions;
- the curve is semistable at every prime;
- the local reduction conditions used later are satisfied.

No discriminant or conductor formula is promoted in this repository until its normalization is checked against the source.

### C4 — Residual irreducibility

State the exact representation on E[p], the field of definition and the meaning of irreducibility. Separate the large-prime Eisenstein argument from the settled small-exponent cases and the special local congruence branch.

### C5 — Modularity

State the precise modularity conclusion required for the chosen integral semistable model. Reconstruct the residual modularity input, the modularity-lifting hypotheses, and the 3–5 switch. Distinguish the restricted statements actually needed from broader named theorems.

### C6 — Level lowering

Reconstruct the passage from the Frey representation to the representation at level two. Give separate accounts of:
- primes away from the residual characteristic;
- the residual prime itself;
- the finite-flat local condition;
- the trace congruence and its exact scope.

### C7 — Final contradiction

Verify that the required nonzero weight-two cusp form would lie in S₂(Γ₀(2)), then prove or cite the exact vanishing result under the same conventions.

## Acceptance requirements

A stage is complete only when:
1. its proposition is written with exact hypotheses;
2. the proof is complete, not just a theorem-name reference;
3. the dependency chain is cited to a primary source or pinned Lean declaration;
4. the formal statement and prose statement are compared;
5. any remaining assumptions are listed explicitly.

The present document is a work plan. It is not a human proof of FLT.
