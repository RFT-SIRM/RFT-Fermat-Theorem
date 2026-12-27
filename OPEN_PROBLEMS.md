# Open obligations

The theorem is established in the literature. The open items below concern this repository's source audit, classical reconstruction and local verification record.

## S3 — residual irreducibility

1. Continue below the four inputs to the specialised Mazur/Eisenstein theorem: finite-generation/torsion, cuspidal-class disjointness, door-v2 specialization, and the Vélu valuation lemmas.
2. Close the imported valuation/critical-centre chain beneath the Frey inertia and decomposition-branch-swap proofs at 2.
3. Complete the hypothesis-by-hypothesis literature comparison for the now-inspected exponent-5 Z[φ] descent and the p=7,11,13 regular-prime/Kummer/PID routes. The direct proof-body pass, Minkowski bounds and exceptional-prime certificates are recorded in the S3 map.
4. Compare the exact residual-irreducibility statement and all prime-range/local hypotheses with primary literature.

The current source-level map and its limits are recorded in [S3 dependency map](proof_audit/S3_MAZUR_EISENSTEIN_DEPENDENCY_MAP.md). S3 remains partially source-audited.

## S4 — semistable modularity

1. Trace the imported dependency graph beneath both restricted p=3 and p∈{3,5} modularity-lifting proofs.
2. Inspect the deformation-ring, Hecke/Galois representation, patching and Taylor–Wiles inputs consumed by those proofs.
3. Compare the exact formal modularity and residual-modularity hypotheses with the corresponding primary-paper statements.
4. Preserve the distinction between the abstract ThreeFiveSwitchCurve predicate and the public auxiliary-curve theorem.

## S5 — level lowering

1. Close deeper Mathlib PID/free-module, dual-basis, quotient-cardinality, determinant and Noetherian dependencies beneath the now-pinned character-lattice, Gram-map, component-group and Kirchhoff-count chain.
2. Close the remaining transitive overlap closed-immersion, relative-group-law correction and Neron chart-gluing proof trees beneath the now-pinned structural definitions, glue theorem and unique chart-index import.
3. Close the general standard-smooth presentation and the Henselian polynomial lifting theorem beneath the standard-etale smooth residue-map lift.
4. Close associated-prime existence, normality under localization, radical-colon to exact-colon, determinant trick and DVR localization foundations.
5. Close the affine Hartogs fraction-field criterion and the scheme-theoretic sheaf/affine-cover gluing infrastructure.
6. Close generic-graph scheme-theoretic image, birational DVR-stalk and fromSpecStalk spreading-out transitive imports.
7. Close regular-local/Cohen-Macaulay dimension and fppf kernel-pair descent below diagonal-difference extension.
8. The selected nested frame/norm/Cech/K0 dependency slice is source-pinned in map section 6.23: sheafification-adjunction and determinant frames; dual-frame evaluation; pullback-local-section and composition; finite norm-section multiplicativity and norm-module frame maps; locally trivial two-affine-cover base change and Cech H0/H1 kernel-cokernel comparison; Mumford finite/flat/projective K0, kernel/cokernel base change and flat-complex truncation. Section 6.24 separately records the selected supersingular-place/divisor, genus/cardinality and finite-flat norm-rank/DVR proof slice. These are direct theorem/proof source coverage, not full Mathlib transitive closure or an upstream Lean replay.
9. The q-expansion/Hecke/PhiGen and field-generation slices are source-pinned (map 6.22). Sections 6.25–6.34 cover dual-number/Ribet-matrix, Frobenius norm-pushforward, Poincare ideal-sheaf, Igusa/generic-fibre and JZero period-map/Hecke-stable lattice foundations. Sections 6.35–6.39 cover the complex-place dictionary and the Abel–Jacobi necessity direction with its selected recursive analytic support. Section 6.40 pins the Abel–Jacobi converse theorem and nine immediate proof dependencies (10 theorem/proof pairs; 20 pins). Section 6.41 adds 12 direct custom theorem dependencies (12 theorem/proof pairs; 24 pins). Section 6.42 adds 13 theorem/proof pairs and two definitions (28 pins): canonical-divisor existence, differential generation, algebraic-curve/Riemann–Roch foundations, realization derivative/growth identities, parabolic-hom/cusp-form dimension comparisons, multiplier/Petersson-period correction, a canonical-divisor uniformizer and a Gamma0 fundamental set. The §6.42 proof bodies expose 17 further theorem imports and four definitions that remain open: AlgebraicCurve.exists_separating_transcendental_of_perfectField; AlgebraicCurve.isCurveOver_ratFunc; AlgebraicCurve.functionFieldRiemannRoch_of_isAlgClosed_of_isCurveOver; ModularCurve.Period_six_mul_finrank_parabolicHoms_add_le_index; ModularCurve.natCard_fixedPoints_S_cosets_Gamma0_eq_nuTwo; ModularCurve.natCard_fixedPoints_ST_cosets_Gamma0_eq_nuThree; ModularCurve.CuspSpace_card_cuspSpace_eq_cuspCount; ModularCurve.exists_cuspForm_coeffMap_diffQExpBar_eq_qExpansion_of_mem_regularDifferentialsBar; ModularCurve.diffQExpBar_injective_of_neZero; AlgebraicCurve.finite_and_finrank_regularDifferentials_eq_genus; CongruenceSubgroup.one_mem_strictPeriods_Gamma0; ModularCurve.exists_cuspForm_petersson_eq; ModularCurve.ComplexPlaceDictionary_multiplier_eq_exp_of_abelJacobi_add_petersson_eq_zero; ModularCurve.integral_petersson_gammaFundamentalSet_eq_sum_conj_period_mul_edgeIntegral; ModularCurve.sum_period_mul_edgeIntegral_eq_zero; ModularCurve.exists_mem_periodLattice_eq_sum_intCast_mul_edgeIntegral_of_isParabolicHom; ModularCurve.exists_isParabolicHom_sum_intCast_mul_edgeIntegral_eq_period. Supporting definitions: AlgebraicCurve.CanonicalDivisor; AlgebraicCurve.RiemannRochRows; ModularCurve.CuspSpace; ModularCurve.HeckeDifferential. The Hecke map-domain divisor relation, prime-level Hecke integrality/finiteness/norm, constant-field divisor/place/genus/Riemann–Roch, Frobenius/decomposition, the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay remain open.
10. Finish the prime-selection/Chebotarev and Eisenstein-component support chain; compare local hypotheses line-by-line with Ribet Theorem 6.1 and the Neron-model lemmas.
11. Trace S3/S4 assumptions into the final theorem without strengthening trace congruence to representation isomorphism.

The detailed source route and remaining boundary are recorded in [S5 p-step dependency map](proof_audit/S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md). S5 remains partially source-audited.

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
