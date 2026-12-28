# Open obligations

The theorem is established in the literature. The open items below concern this repository's source audit, classical reconstruction and local/independent verification. They do not imply that the classical theorem is open.

The bounded R1-B evidence report is consolidated in [proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md](proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md). The list below records the remaining stage-level proof-critical and verification obligations; their presence does not invalidate the bounded report and does not promote S3, S4 or S5.

## S3 — residual irreducibility

- **Direct crosswalk complete:** finite Eisenstein invariants; Kummer–Néron/Fppf rational torsion and admissible q-primary chains; cuspidal Hecke divisor/Pic⁰ identities; characteristic-ℓ specialization interface and constructor; degree-one modular-polynomial place selector; Vélu/Tate cusp criterion; p=2 critical-centre, discriminant, torsion-power and chord-addition layer. Exact SHAs: [S3 matrix §8](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md) and [PINNED_SOURCES §122](references/PINNED_SOURCES.md).
- **Remaining Néron/Fppf/Kummer support:** `hasJZeroNeronPrimaryTorsionSheaf_of_dvd`, `jZeroNeronTorsionSheaf_device_v5`, `jZeroNeronTorsionSheaf_growth_v5`, `jZeroNeronTorsionSheaf_h0_bounded_v5`, `exists_openAction_admissibleChain_eisensteinPrimaryTorsionBar`, q=2 package and per-prime localization/Hecke-scalar constructors.
- **Remaining specialization support:** material `CharPModel.FibreModel` finite-flat model, principal-divisor preservation, torsion-bijectivity, Raynaud and `PlaceSpecialization` cusp-rule constructors beneath mapped `doorPredicates` interface.
- **Remaining p=2 support:** Kummer radical/inertia field-automorphism lift and `NodeChord` slope/residue group-law dependencies beneath mapped critical-centre and branch-addition theorems.
- **Literature gate:** finish hypothesis-level comparison with Mazur's Eisenstein-ideal argument, Ribenboim's quintic descent and published regular-prime formalization; this source crosswalk is not a completed classical reconstruction.
- Keep S3 `PARTIALLY_SOURCE_AUDITED`; do not expand routine imports or mark it complete merely because direct proof interfaces are pinned.

Evidence: [S3 root evidence matrix](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md) §8, [S3 dependency map](proof_audit/S3_MAZUR_EISENSTEIN_DEPENDENCY_MAP.md) §5 and [pinned source ledger](references/PINNED_SOURCES.md) §122.

## S4 — semistable modularity

- **Direct proof-body audit completed:** the 16 wrapper/solution pairs and three supporting structures are pinned in `data/source-pins.json` and [S4 matrix §6](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md). The traced route is weight one → weight two → residual/Hecke Galois datum → ordinary/flat deformation ring → patching/R→T → conductor level.
- **Remaining literature gate:** Wiles Theorem 0.2 requires absolute irreducibility after restriction to a specified quadratic field and a ramified-prime alternative at q ≡ −1 (mod p). The formal deformation types carry global residual absolute irreducibility and explicit ordinary/flat p-local conditions with unramifiedness outside S. Do not treat these as theorem-equivalent. The formal minimal variants add unipotent inertia at S\{p}; that predicate is not textually Wiles's ramified-prime alternative.
- Compare the p=3 inertia condition when 9|M₀, the p²∤M₀ route for p∈{3,5}, and local q conditions against exact Wiles/Taylor–Wiles pages. Keep unresolved clauses explicit; do not reopen the 16 source bodies or recursively audit routine imports.
- Keep S4 `PARTIALLY_SOURCE_AUDITED` until the primary-source comparison is complete or each remaining difference is classified as a genuine contract mismatch.

Evidence: [S4 root evidence matrix](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md) §§6–8 and [pinned-source ledger](references/PINNED_SOURCES.md) §121.

## S5 — level lowering

- **Root routes already mapped:** the q ≡ 1 auxiliary-prime detour; q' removal with a contract-level Ribet Theorem 6.1 comparison; and the separate residual-characteristic p-step using a finite-flat cocommutative Hopf model of E[p] over ℤ_(p). The formal two-new helper is not equivalent to Ribet Theorem 5.3 as stated: `HasLowerLevelTorsion` is not the paper's dimension-two `J₀(N)[m]` conclusion, and the formal input does not include the non-modularity-at-the-lowered-level hypothesis.
- **abq lower-torsion bridge already mapped:** the Néron-data constructor installs `fin_heckeTorsion_detectsLowerLevel`; its hS1 proof handles a nonzero degeneracy pushforward directly and the both-zero case by the `trivLocus = toricPts` cardinality argument, followed by the nonzero additive abq-fibre image. Do not list this as an unimplemented branch.
- **Prime selection already implemented:** the q' selector uses Frobenius density and complex conjugation to produce a good q' outside the excluded finite set with `p | a_q'` and `p | q'+1`. The p-step good-prime witness uses residual irreducibility and the open-kernel/Frobenius-density selector to obtain ℓ outside the level with `p ∤ (a_ℓ−(ℓ+1))`. The constructed Néron data provide `Φ_eisenstein` for the component-group step.
- **Degree-one analytic chain source-traced:** the FLT proof bodies for `summable_degOne_term` and `degOneSum_add_log_isBigO` are present. Their lower dependency is explicitly pinned Mathlib: the Dirichlet class-number formula for the Dedekind-zeta residue, the geometry-of-numbers asymptotic for ideal counts, and the generic Abelian theorem for L-series. Exact files and blob hashes: [S5 matrix §10.6](proof_audit/S5_ROOT_EVIDENCE_MATRIX.md) and [pinned-source ledger §119](references/PINNED_SOURCES.md).
- **Frobenius²/finiteness/cardinality chain is implemented:** `finite_fixedPoints_frobSp_comp_self` reduces to the generic finite-field function-field `Pic0` fixed-point/resultant theorem; `exists_finset_kernel_coset_representatives` maps the common kernel of the two degeneracy pushforwards into that finite fixed-point set via `ribet_coords'`, then uses the abq-fibre equality criterion to identify fibres up to torus multiplication. The scheme-theoretic kernel proof embeds the torus as an open-and-closed subgroup and bounds special-fibre kernel sections by `|S|·m^toricRank`; the Henselian section-count theorem transfers that bound to the characteristic-zero sections. Finally, the factorial scalar annihilates the finite quotient and sends a finite point into the toric subgroup. Exact source bodies and hashes: [S5 matrix §10.7](proof_audit/S5_ROOT_EVIDENCE_MATRIX.md). These are source-traced implemented mechanisms, not missing branches.
- **Remaining lower geometric audit:** relative-Picard/DR-model/Čech/Igusa/Néron construction; Raynaud finite-part and component-group fields; supersingular-node and toric-rank inputs. Reopen a lower declaration only when it supports a named root inference or resolves a specific classical-hypothesis comparison; do not treat the already-implemented fixed-point and cardinality chain as open work.
- Keep the two-level residual-modularity division routes' remaining toric/Hecke/CastEqOneDescent support explicitly bounded; do not treat their proof bodies as wholly unaudited merely because some lower dependencies remain.
- The 47 theorem modules and one definition exposed by §6.144 remain a deferred frontier, not an automatic import batch.

Detailed evidence: [S5 root evidence matrix](proof_audit/S5_ROOT_EVIDENCE_MATRIX.md), [S4–S6 audit](proof_audit/STAGE_04_06_AUDIT.md), [S5 dependency map](proof_audit/S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md), and [data/audit-status.json](data/audit-status.json).


## S7 — primary-literature comparison

Compare only the precise formal statements and hypotheses needed on the S3 → S4 → S5 → S6 proof spine. Record the source, theorem/page, formal assumptions, classical assumptions, and any difference. Do not treat a theorem name as a comparison.

## R2 — classical reconstruction

The complete human-readable reconstruction is **NOT STARTED**. It must derive:
1. exponent reduction and all small/even cases;
2. primitive normalization and the Frey package;
3. the required curve invariants and reduction conditions;
4. residual irreducibility in each prime range;
5. restricted modularity and its hypotheses;
6. both level-lowering steps and the final level-two contradiction.

See [proof_audit/CLASSICAL_RECONSTRUCTION.md](proof_audit/CLASSICAL_RECONSTRUCTION.md).

## Independent verification and release readiness

- The external Lean 4.33.1 build, Comparator and independent-kernel sequence have not been replayed by this repository.
- The local Lean project verifies only the statement bridge.
- A clean-checkout release review, including claims, citations, licensing and metadata, remains a separate gate.

## Working constraint

No import is to be pinned solely because it appears in an unresolved import list. Expand a dependency only when its exact theorem contract is needed for a named mathematical transition, or when a concrete discrepancy, placeholder or unsupported assumption is found. The stopping rule is [docs/FINISH_CRITERIA.md](docs/FINISH_CRITERIA.md).
