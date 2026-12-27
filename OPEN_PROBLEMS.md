# Open obligations

The theorem is established in the literature. The open items below concern this repository's source audit, classical reconstruction and local verification record.

## S3 — residual irreducibility

1. Finish the complete p≥17 dependency graph beneath P2M/Sol/S_FreyPackage_frey_no_cofixed_large.lean.
2. Trace WeierstrassCurve.mazurStepThree_not_inZeroComponentAt through modular-curve, Jacobian, Eisenstein quotient, Néron-model and component-group dependencies.
3. Complete the stable-submodule fixed/cofixed dichotomy and local inertia argument at 2.
4. Verify the p=7, 11, 13 regular-prime/Kummer and cyclotomic PID prerequisites.

## S4 — semistable modularity

1. Trace the imported dependency graph beneath both restricted p=3 and p∈{3,5} modularity-lifting proofs.
2. Inspect the deformation-ring, Hecke/Galois representation, patching and Taylor–Wiles inputs consumed by those proofs.
3. Compare the exact formal modularity and residual-modularity hypotheses with the corresponding primary-paper statements.
4. Preserve the distinction between the abstract ThreeFiveSwitchCurve predicate and the public auxiliary-curve theorem.

## S5 — level lowering

1. Audit the complete AtPNewLowering proof and its finite-flat/newform dependencies.
2. Audit the complete newform bad-prime coefficient theorem and its imports.
3. Compare the odd-prime and residual-characteristic level-lowering hypotheses with Ribet's 1990 result.
4. Trace every S3/S4 assumption into the final theorem without strengthening trace congruence to representation isomorphism.

## S7–S8 — literature comparison and classical reconstruction

1. Write the general-exponent reduction with no omitted even or small-prime cases.
2. Derive and normalize the Frey package from a hypothetical primitive counterexample.
3. Verify the discriminant, conductor and semistability conditions used.
4. Reconstruct residual irreducibility for each prime range.
5. State precisely the restricted modularity theorem used and all local hypotheses.
6. Reconstruct level lowering, including the prime equal to the representation characteristic.
7. Derive the final contradiction from the exact level-two weight-two cusp-form vanishing result.

Acceptance requires every implication, hypothesis and literature reference to be explicit. A theorem name or informal summary is insufficient.

## Local formalization

1. Keep the local target bridge and its axiom output pinned.
2. Add further local lemmas only after the intended theorem has a precise statement and a source or original proof.
3. Keep the full FLT theorem marked NOT_ESTABLISHED locally unless a complete independently authored proof is actually checked here.

## Verification resources

The external full build, Comparator and independent-kernel runs are not part of the regular workflow. Reassess only if a suitably provisioned machine is available and the pinned upstream instructions still apply.


## S3 specialized Mazur/Eisenstein dependency

The direct theorem/proof pair for `WeierstrassCurve.mazurStepThree_not_inZeroComponentAt` is pinned in [data/source-pins.json](data/source-pins.json). Its inspected core uses the Eisenstein quotient, cuspidal class survival, quotient specialization and Tate cusp criterion. The transitive dependency graph underneath these inputs remains an acceptance obligation; S3 is not complete.
