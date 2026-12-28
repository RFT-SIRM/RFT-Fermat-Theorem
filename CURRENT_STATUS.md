# Current status

**Snapshot: 28 December 2026**  
**Repository:** RFT-SIRM/RFT-Fermat-Theorem  
**Branch:** `main`

Fermat's Last Theorem is established in the literature. This repository audits the published proof and maintains a separate local statement-verification record; it does not claim a new proof.

## Last fully green main-branch checkpoint

The last all-green checkpoint before the q ≡ 1 auxiliary-prime route update is:

- Commit: `ee5fce6ae6a1cf489abbca8191446d43a153da78`
- Commit message: `Preserve the S3 source-audit claim anchor`
- GitHub Actions: [run 52328762936](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52328762936), completed successfully on that exact SHA.

All three jobs passed: the local Lean statement bridge and axiom audit, plus the Python 3.11 and 3.13 registry/source-pin/documentation/test jobs.

The subsequent q ≡ 1 route commit `f85e6ad22feb9e1d82c51b526cfb2d76c3ba4676` added ten exact source pins. Its registry validator and Lean job passed, but both Python jobs caught one stale wording assertion in `FLT-SOURCE-001.next_step`. The current correction restores the tested S3 root-matrix anchor without changing the test or promoting any audit status. The correction must be judged by the integrity run attached to its exact commit; a pass closes this CI regression only, not the remaining mathematical comparisons.

## Source inventory

| Registry | Count | Meaning |
|---|---:|---|
| External FLT source blobs | 3,706 | Exact source pins at the immutable upstream FLT snapshot. |
| Unique S5 source paths | 3,418 | S5 paths represented in the selected source registry. |
| Mathlib source blobs | 115 | Selected Mathlib files pinned at the immutable external Mathlib revision. |

Counts measure recorded source inventory, not proof completion.

## External and local toolchains

| Item | Pinned state |
|---|---|
| External FLT source | `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2` |
| External Lean | `leanprover/lean4:v4.33.1` |
| External Mathlib | `db584cd6d46c92f209a44c0f1c829460d327499d` |
| Local Lean | `leanprover/lean4:v4.37.1` |
| Local Mathlib | `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf` |
| Local target | `RFTFermat` statement bridge only |
| Local axiom report | `[propext]` for `RFTFermat.positiveNat_iff_target` |

The external build, Comparator and independent-kernel sequence have not been rerun by this repository.

## Six-stage audit state

| Stage | Status | Verified scope | Open boundary |
|---|---|---|---|
| S1 — target and exponent reduction | SOURCE_AUDITED | Exact statement, exponent 3/4 branches and prime-exponent hand-off. | Reopen only if source pins change. |
| S2 — Frey package | SOURCE_AUDITED | Normalization, integral model, discriminant, c₄ and semistability predicate. | Do not extend this to conductor or modularity-lifting claims. |
| S3 — residual irreducibility | PARTIALLY_SOURCE_AUDITED | Root-contract matrix records the Mazur_Frey case split, reducible-to-cofixed bridge, p ≥ 17 wrapper, specialised Mazur/Eisenstein contract, and local p = 2 inertia/branch-swap composition. | Still partial: deeper specialised Mazur/Eisenstein inputs, p = 2 valuation/critical-centre chain, and hypothesis-by-hypothesis literature comparison remain open. |
| S4 — modularity | PARTIALLY_SOURCE_AUDITED | Root matrix records the exact trace-based predicates, mod-3/mod-5 split, both restricted lifting contracts, public switch theorem and conductor-level output. | Direct weight-one/weight-two and deformation/Hecke/patching support bodies still need content audit; primary-paper comparison remains open. The abstract switch-predicate naming boundary is mapped. |
| S5 — level lowering | PARTIALLY_SOURCE_AUDITED | Conductor representation, odd-prime lowering, separate p-step and S5/S6 interface are recorded in [the S5 root matrix](proof_audit/S5_ROOT_EVIDENCE_MATRIX.md), alongside selected Hecke/Cech/Proj/Néron/Frobenius/J-zero source slices through §6.144. | Forty-one machine-recorded obligations remain. The q ≡ 1 route and auxiliary q'-removal are mapped; the q'-removal has a contract-level Ribet 6.1 comparison, but the two-new torsion helper is not identified with Ribet 5.3. The residual-prime finite-flat/Néron inputs, the abq-fibre branch and full proof-critical comparison remain open. |
| S6 — level-two contradiction | SOURCE_AUDITED | Exact weight-two vanishing result, index-three calculation and weight-six norm argument. | Preserve the exact output type at the S5/S6 interface. |

The S3 root matrix is [proof_audit/S3_ROOT_EVIDENCE_MATRIX.md](proof_audit/S3_ROOT_EVIDENCE_MATRIX.md); the S4 root matrix is [proof_audit/S4_ROOT_EVIDENCE_MATRIX.md](proof_audit/S4_ROOT_EVIDENCE_MATRIX.md). The six-stage status and obligations are maintained in [data/audit-status.json](data/audit-status.json). Source-audit detail is in [STAGE_01_03_AUDIT.md](proof_audit/STAGE_01_03_AUDIT.md) and [STAGE_04_06_AUDIT.md](proof_audit/STAGE_04_06_AUDIT.md).

## What the evidence does and does not establish

- `SOURCE_AUDITED` means pinned declarations and selected proof files were statically inspected. It is not a local Lean kernel build.
- `PARTIALLY_SOURCE_AUDITED` means material branches remain open; it must not be promoted by source-pin counts.
- The external formalization has not been rebuilt or replayed locally.
- The local Lean package checks statement equivalence only.
- No independent RFT-SIRM proof of FLT is claimed.
- The pinnings and source scans do not establish a complete transitive proof audit or a human-readable reconstruction.

## Next bounded action

Do **not** start another recursive import-pin batch. The q'-removal comparison with Ribet Theorem 6.1 is now recorded at contract level, including the rank-two Hecke module, inertia/Frobenius data, toric dichotomy and support transfer. The next bounded S5 tasks are to settle the exact module/level bridge (or record the non-equivalence) for the two-new torsion helper versus Ribet 5.3, complete the residual-prime finite-flat/Néron/Raynaud comparison, and classify the abq-fibre and other proof-critical/deferred branches under [docs/FINISH_CRITERIA.md](docs/FINISH_CRITERIA.md). S3 and S4 lower dependencies and their primary-source comparisons remain open.

The 47 theorem modules and one definition exposed by §6.144 are retained as a deferred inventory in [data/audit-status.json](data/audit-status.json). They are not the default next operation.

Historical section-by-section changes remain in [CHANGELOG.md](CHANGELOG.md); this file is the concise current snapshot.
