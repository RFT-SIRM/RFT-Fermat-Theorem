# Open obligations

The mathematical theorem is established in the literature. The open items below concern this repository's independent audit, reconstruction and local verification record.

## External source audit

1. Inspect the complete declaration dependency graph beneath fermat_last_theorem, not only the names listed in the proof-path summary.
2. Check the exact elaborated types of the Frey package, semistability, irreducibility, residual modularity, modularity lifting and level-lowering declarations.
3. Confirm the exact role of the 3–5 switch and the exceptional exponent cases.
4. Compare the restricted statements proved in the formalization with the corresponding statements and hypotheses in the primary papers.
5. Audit imported Mathlib declarations and the external source's axiom report at the pinned revision.

## Classical reconstruction

1. Write the general-exponent reduction with no omitted even or small-prime cases.
2. Derive the normalized Frey curve from a primitive counterexample.
3. Compute and verify the invariants and local reduction conditions used to establish semistability.
4. Reconstruct the required residual irreducibility argument for each prime range.
5. State precisely the modularity theorem used and the hypotheses satisfied by the Frey curve.
6. Reconstruct the level-lowering argument, including the prime dividing the representation characteristic.
7. Verify the final vanishing statement for weight-two cusp forms at level two.

## Local formalization

1. Build the local target bridge with the pinned Lean/Mathlib environment.
2. Record the axiom output from the actual local CI run.
3. Add further local lemmas only after the intended theorem has a precise statement and a source or original proof.
4. Keep the full FLT theorem marked NOT_ESTABLISHED locally unless a complete, independently authored proof is actually checked here.

## Verification resources

The full external build, Comparator and independent-kernel runs are not part of the regular workflow. Reassess only if a suitably provisioned machine is available and the pinned upstream instructions still apply.
