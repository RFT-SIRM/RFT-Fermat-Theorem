# Open obligations

The theorem is established in the literature. The open items below concern this repository's source audit, classical reconstruction and local/independent verification. They do not imply that the classical theorem is open.

## S3 — residual irreducibility

- Inspect the theorem-critical content and hypotheses beneath the specialised Mazur/Eisenstein inputs; the machine register identifies four direct obligation groups.
- Review the p = 2 valuation, critical-centre, inertia and branch-swap argument at the exact pinned source revision.
- Compare the p = 5 descent and p = 7/11/13 regular-prime/PID statements with their primary literature.
- Preserve the distinction between the Frey-specific results and unrestricted formulations of named theorems.

Root theorem contracts: [S3 root evidence matrix](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md). Deeper proof dependencies and literature comparison remain open. Detailed evidence: [S1–S3 audit](proof_audit/STAGE_01_03_AUDIT.md) and [S3 dependency map](proof_audit/S3_MAZUR_EISENSTEIN_DEPENDENCY_MAP.md).

## S4 — semistable modularity

- Audit the direct weight-one-to-weight-two conversion and the deformation-ring, Hecke/Galois and patching support wrappers listed in the S4 matrix. Expand deeper imports only where they carry a necessary mathematical hinge.
- Compare the two restricted lifting contracts and the p = 3 residual-modularity hypotheses clause by clause with Wiles and Taylor–Wiles; record any unresolved difference.
- Keep S4 PARTIALLY_SOURCE_AUDITED until these content and literature gates pass.

Root theorem contracts and the 3–5 switch type distinctions are recorded in [S4 root evidence matrix](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md). Broader proof evidence: [S4–S6 audit](proof_audit/STAGE_04_06_AUDIT.md).

## S5 — level lowering

- Audit the exact `AtPNewLowering` theorem contract and the newform bad-prime coefficient path.
- Verify the mathematical transition from the conductor-level trace representation through odd-prime removal and the separate residual-prime step to levels 1 or 2; preserve the proof body's contradiction-based use of the S6 vanishing theorem.
- Compare the hypotheses with Ribet's level-lowering result and the Néron-model inputs actually used.
- Keep the remaining Hecke divisor/norm, constant-field, Frobenius/decomposition, abq-fibre, Hartogs, fppf, Néron chart-model and deeper Mathlib branches explicitly classified.
- The 47 theorem modules and one definition exposed by §6.144 are preserved as a deferred source frontier. Do not process them as a batch unless the theorem-to-evidence crosswalk shows that a specific item is proof-critical.

Detailed evidence: [S5 root evidence matrix](proof_audit/S5_ROOT_EVIDENCE_MATRIX.md), [S4–S6 audit](proof_audit/STAGE_04_06_AUDIT.md), [S5 dependency map](proof_audit/S5_ATP_NEW_LOWERING_DEPENDENCY_MAP.md), and [machine status](data/audit-status.json).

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
