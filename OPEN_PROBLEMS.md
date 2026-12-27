# Open obligations

The theorem is established in the literature. The open items below concern this repository's source audit, classical reconstruction and local verification record.

## S3 — residual irreducibility

1. Continue below the four inputs to the specialised Mazur/Eisenstein theorem: finite-generation/torsion, cuspidal-class disjointness, door-v2 specialization, and the Vélu valuation lemmas.
2. Close the imported valuation/critical-centre chain beneath the Frey inertia and decomposition-branch-swap proofs at 2.
3. Cross-check the regular-prime proof and cyclotomic PID arguments for 7, 11 and 13, and the separate exponent-5 descent.
4. Compare the exact residual-irreducibility statement and all prime-range/local hypotheses with primary literature.

The current source-level map and its limits are recorded in [S3 dependency map](proof_audit/S3_MAZUR_EISENSTEIN_DEPENDENCY_MAP.md). S3 remains partially source-audited.

## S4 — semistable modularity

1. Trace the imported dependency graph beneath both restricted p=3 and p∈{3,5} modularity-lifting proofs.
2. Inspect the deformation-ring, Hecke/Galois representation, patching and Taylor–Wiles inputs consumed by those proofs.
3. Compare the exact formal modularity and residual-modularity hypotheses with the corresponding primary-paper statements.
4. Preserve the distinction between the abstract ThreeFiveSwitchCurve predicate and the public auxiliary-curve theorem.

## S5 — level lowering

1. Close the transitive Néron glue and model-property construction beneath the named wrappers, including the relative-Jacobian generic/special-fibre comparison.
2. Close the idempotent-lifting, quotient-Hopf, Hopf-character uniqueness and relative-group-law Henselian-section subgraphs used to obtain ExtN from the finite-flat model.
3. Complete the finite-part/component-group and Hecke-endomorphism extension graph, preserving the distinction between finPts and the toric subgroup.
4. Complete the abq-fibre, reduction-surjectivity and degeneracy-map proof graph in the both-pushforwards-zero case.
5. Finish the prime-selection/Chebotarev and Eisenstein-component support chain; compare every local hypothesis line-by-line with Ribet Theorem 6.1 and the Néron-model lemmas.
6. Trace all S3/S4 assumptions into the final theorem without strengthening trace congruence to representation isomorphism.

The inspected source route and the exact ExtN/finPts boundary are recorded in [S5 p-step dependency map](proof_audit/S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md). S5 remains partially source-audited.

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
