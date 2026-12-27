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
9. The q-expansion/Hecke/PhiGen and field-generation slices are source-pinned (map 6.22). Sections 6.25–6.34 cover dual-number/Ribet-matrix, Frobenius norm-pushforward, Poincare ideal-sheaf, Igusa/generic-fibre, and JZero period-map/Hecke-stable lattice foundations. Section 6.35 pins complex-place dictionary construction. Section 6.36 closes the selected direct graph for `ComplexPlaceDictionary_exists_pt_eq_of_mem` (nine theorem/proof pairs plus two definitions; 20 pins). Section 6.37 pins the principal-divisor-to-period-lattice Abel–Jacobi direction and immediate helpers (13 pairs plus `AbelFibreSum`; 27 pins). Section 6.38 adds the recursive Abel-fibre, residue, period, local-j, q-expansion, Gamma0 and PeriodPair support (14 pairs plus two definitions; 30 pins). Section 6.39 adds three theorem/proof pairs (six pins), closing the direct dbar/residue and periodic interval-integral imports for that necessity direction. Section 6.40 pins the converse theorem `isPrincipal_of_abelJacobi_mem_periodLattice` and nine immediate proof dependencies (10 theorem/proof pairs; 20 pins): meromorphic-order reconstruction, the slash-invariant residue form, the meromorphic multiplier construction, cusp-form exponential correction, modular-form quotient realization, Laurent realization and off-dictionary order vanishing/cusp-slot decomposition. The next direct custom imports under this converse slice remain open: `isCurveOver_laurentBaseChange_modularFunctionFieldFull`, `exists_slashInvariant_residue_ne_zero_of_pt_ne`, `sum_residue_eq_zero_of_slashInvariant`, `exists_meromorphic_logDeriv_eq_of_int_residue`, `exists_isParabolicHom_apply_eq_period`, `eq_zero_of_forall_re_period_eq_zero`, `finrank_parabolicHoms_le_two_mul_finrank_cuspForm`, `multiplier_eq_one_of_norm_eq_one_of_abelJacobi_mem_periodLattice`, `Place_sum_ramificationIndex_mul_inertiaDeg_le_finrank`, `Place_inertiaDeg_pos`, `isCusp_iff_ord_neg` and `order_qExpand`. Their proof bodies and any further descendants still require source-level traversal. The Hecke map-domain divisor relation, prime-level Hecke integrality/finiteness/norm, constant-field divisor/place/genus/Riemann–Roch, Frobenius/decomposition, the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay remain open.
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
