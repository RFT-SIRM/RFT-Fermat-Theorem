# External declaration map

**Source:** anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2  
**Navigation source:** upstream PROOF-PATH.md  
**Status:** S1/S2/S6 SOURCE_AUDITED; S3/S4/S5 PARTIALLY_SOURCE_AUDITED. Exact declaration interfaces and selected proof bodies for S4–S6 are recorded in [STAGE_04_06_AUDIT.md](STAGE_04_06_AUDIT.md); S1–S3 evidence is in [STAGE_01_03_AUDIT.md](STAGE_01_03_AUDIT.md).

This index records pinned upstream declaration names and the current source-audit depth. The S3 root theorem contracts and exact case composition are set out in [S3_ROOT_EVIDENCE_MATRIX.md](S3_ROOT_EVIDENCE_MATRIX.md). A name in this file is not an audit of its full type. The S4 root theorem contracts, two lifting branches and 3–5 switch output are set out in [S4_ROOT_EVIDENCE_MATRIX.md](S4_ROOT_EVIDENCE_MATRIX.md). The S5 conductor-to-level-two theorem contracts, p-new/finite-flat input and S5/S6 interface are set out in [S5_ROOT_EVIDENCE_MATRIX.md](S5_ROOT_EVIDENCE_MATRIX.md). Completed and partial source checks are distinguished in [STAGE_01_03_AUDIT.md](STAGE_01_03_AUDIT.md).

## Final theorem and target bridge

| Declaration | Role | Audit status |
|---|---|---|
| fermat_last_theorem | Positive-natural FLT statement for every n ≥ 3 | Main target identified; type recorded in EXTERNAL_FORMALIZATION.md |
| FLT.fermatLastTheorem | Mathlib's canonical target used by the final check | Exact imported target identified |
| FinalCheck.lean | Checks the theorem's axiom boundary and derives Mathlib's target | Source pinned; local replay not performed |

## Stage 1 — Exponent reduction

The source path names:

- FermatLastTheorem.of_odd_primes
- fermatLastTheoremThree
- FreyPackage.fermatLastTheoremFor_of_five_le
- FreyPackage.of_counterexample
- FreyPackage.no_frey_package

The reduction also uses established exponent-four and exponent-three cases. Inspect the exact divisibility reduction and prove that the prime-exponent route covers all n ≥ 3.

## Stage 2 — Frey-package construction

The source path names:

- FreyPackage.of_counterexample
- FreyPackage.no_frey_package
- the FreyPackage definition in Definitions/Def_FLTPrelim_FreyPackage.lean

Required audit:
- exact integer equation and nonzero conditions;
- primitive normalization and gcd condition;
- congruence and parity conditions;
- integral Weierstrass equation;
- nonzero discriminant and local semistability hypotheses.

## Stage 3 — Residual irreducibility

The source path names:

- FreyPackage.Mazur_Frey
- FreyPackage.Mazur_Frey_of_a_mod_eight
- FreyPackage.frey_reducible_hasCofixedLine
- FreyPackage.frey_no_cofixed_large
- FreyPackage.frey_no_cofixed_eleven
- FreyPackage.frey_no_cofixed_small

Audit the representation on E[p], the definition of irreducibility, the separate prime ranges, and the local argument for the specified congruence class modulo eight. The formalized results are tailored to the Frey setting; do not describe them as unrestricted statements of Mazur's theorems.

## Stage 4 — Modularity

The source path names:

- WeierstrassCurve.modularity_of_semistableModel
- WeierstrassCurve.modThreeOrFiveIrreducible
- WeierstrassCurve.isResiduallyModular_three_and_noInertiaFixedTorsion_and_not_cube_dvd_of_isSemistableModel
- WeierstrassCurve.modularityLiftingAtConductor_threeFive_of_level_of_inertia_moves_torsion_of_eq_three_of_not_cube_dvd
- WeierstrassCurve.modularityLiftingAtConductor_threeFive_of_level_of_not_sq_dvd_of_not_cube_dvd
- WeierstrassCurve.threeFiveSwitchCurve
- WeierstrassCurve.isResiduallyModularOfLevel_of_switch

Audit the exact meaning of modularity, level conditions, residual representation hypotheses, and the 3–5 switch. Record the restricted strength of each formalized statement.

## Stage 5 — Level lowering

The source path names:

- FreyPackage.modularRepOfConductorLevel
- FreyPackage.level_lowering_to_two
- FreyPackage.level_lowering_to_two_of_conductorLevel
- FreyPackage.level_lowering_odd_prime_of_conductorLevel
- FreyPackage.level_lowering_at_p_of_conductorLevel
- FreyCurve.isPeuRamifieeAt_odd_of_integralForm

Audit the trace-congruence meaning of “arises from”, the conductor support, the odd-prime step, the residual-prime step, and the finite-flat / peu-ramifiée condition.

## Stage 6 — Level-two cusp-form contradiction

The source path names:

- ModularForm.S2_Gamma0_2_eq_zero
- ModularForm.S2_Gamma0_one_eq_zero

The key contradiction is that the level-lowering stage produces a nonzero weight-two cusp form on Γ₀(2), while the corresponding cusp-form space is zero.

## Audit record format

For every declaration, record:

1. exact source path and line anchor at the pinned commit;
2. complete elaborated statement and all hypotheses;
3. immediate dependencies and imported theorem declarations;
4. relation to the corresponding primary-paper statement;
5. whether the result is proved in the external tree, imported from Mathlib, or derived locally;
6. any gap between the informal proof-path description and the formal type.

Do not mark a stage complete until its declaration-level audit is complete.


## Exact source layout and top-level reduction

The pinned upstream `PROOF-PATH.md` states the source convention explicitly: a theorem `X.y` is declared in `Theorems/Thm_X_y.lean` and proved in `P2M/Sol/S_X_y.lean`; the imports in the proof file identify the theorem statements it cites. At the pinned revision, the documented top-level route is:

1. `fermat_last_theorem` is obtained from `FLT.fermatLastTheorem : FermatLastTheorem`.
2. Mathlib's `FermatLastTheorem.of_odd_primes` handles the exponent-four branch and reduces the remaining cases to exponent three and odd prime exponents at least five.
3. `fermatLastTheoremThree` handles exponent three.
4. `FreyPackage.fermatLastTheoremFor_of_five_le` handles the prime-exponent range p ≥ 5.
5. That result uses exactly `FreyPackage.of_counterexample` and `FreyPackage.no_frey_package`.
6. `FreyPackage.no_frey_package` assembles the four later stages: residual irreducibility, modularity, level lowering and the level-two cusp-form contradiction.

The regular-prime source is not just incidental bibliography. The upstream metadata and NOTICE state that `P2M/Sol/S_flt_regular.lean` ports the regular-prime result and is used for p = 7, 11, 13. The corresponding source repository and immutable snapshot are recorded in PINNED_SOURCES.md.

## Current declaration-level audit coverage

- **S1 — target and exponent reduction:** exact target types, Mathlib exponent-divisor split, exponent 3/4 branches and p >= 5 hand-off are source-audited.
- **S2 — Frey package:** package fields, constructor normalization, two Weierstrass models, discriminant, c4 and semistability criterion are source-audited.
- **S3 — residual irreducibility:** exact representation predicate, cofixed-line reduction, mod-8 branch and small-prime exceptions are inspected; the p >= 17 proof is only partially inspected.
- **S4:** exact trace-based modularity/residual-modularity predicates, both restricted lifting contracts and the public 3–5 switch composition are recorded in [S4_ROOT_EVIDENCE_MATRIX.md](S4_ROOT_EVIDENCE_MATRIX.md); direct deformation/Hecke/patching support and primary-paper comparison remain open.
- **S5:** conductor-level representation, odd-prime and residual-prime lowering interfaces are source-inspected; the AtPNewLowering/newform dependency chain, other S5 branches and Ribet comparison remain open.
- **S6:** the level-two vanishing proof, index-three calculation and weight-six norm argument are source-audited at declaration/proof level.

The external formalization has not been rebuilt by this repository. The declaration map records static source inspection and does not promote that evidence to local kernel verification.


## S4–S6 source inspection update — 27 December 2026

The exact modularity predicates, restricted lifting interfaces, residual modularity conditions, 3–5 switch route, conductor-level representation, separate odd-prime and residual-characteristic level-removal steps, and level-two vanishing proof have been opened and cross-referenced. The audit remains partial for S4 and S5 because proof-critical imported dependencies and primary-literature comparisons are incomplete. The detailed record is [STAGE_04_06_AUDIT.md](STAGE_04_06_AUDIT.md).

- S4: partial; transitive patching/deformation dependencies and primary-paper comparison remain open.
- S5: partial; AtPNewLowering and newform bad-prime coefficient dependencies plus Ribet comparison remain open.
- S6: source-audited; index-3 coset computation, norm weight 2 to 6, level-one rank-zero theorem and zero-norm implication inspected.

These are source-inspection statuses, not a local rebuild.
