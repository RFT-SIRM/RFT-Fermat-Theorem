# Research session plan

Each session must produce one bounded evidence deliverable. The aim is to close the central proof-spine audit without turning every imported library lemma into another recursive project.

| Stage | Focus | Current status | Next acceptance output |
|---|---|---|---|
| S0 | Research foundation and local target | COMPLETE | Reopen only if target or toolchain pins change. |
| S1 | Target and exponent reduction | SOURCE_AUDITED | Preserve exact statement and divisor-exponent reduction. |
| S2 | Frey package | SOURCE_AUDITED | Preserve normalization, integral model and semistability boundary. |
| S3 | Residual irreducibility | PARTIALLY_SOURCE_AUDITED | Root-contract matrix recorded in `proof_audit/S3_ROOT_EVIDENCE_MATRIX.md`; lower dependencies and primary-source comparison remain open. |
| S4 | Semistable modularity | PARTIALLY_SOURCE_AUDITED | Root matrix recorded; direct deformation/Hecke/patching support and primary-source comparison remain open. |
| S5 | Level lowering | PARTIALLY_SOURCE_AUDITED | q'-removal ↔ Ribet 6.1 contract comparison recorded; exact two-new/5.3 module-level bridge, residual-prime finite-flat/Néron p-step, and deferred-branch classification remain. |
| S6 | Level-two contradiction | SOURCE_AUDITED | Confirm exact S5 output type matches the level-two vanishing theorem. |
| R1-B | Bounded source-audit snapshot | IN PROGRESS | Root matrices and S5/S6 interface recorded; finish or explicitly mark unresolved the 5.3 and residual-prime comparisons, S3/S4 literature gates and deferred-branch classification, reconcile documents/registers, then pass integrity CI on the exact final SHA. |
| R2 | Classical reconstruction | NOT_STARTED | Complete written proof with every hypothesis and citation. |
| R3 | Local Lean verification | STATEMENT BRIDGE COMPLETE | Do not describe it as a local FLT proof. |
| R4 | Independent replay/release readiness | NOT_STARTED | Separate provisioned external replay and clean-checkout release review. |

## Working rules

1. Read current files and live repository state before acting.
2. Open exact pinned source declarations and proof bodies before describing them.
3. Do not pin imports recursively by default. Expand only proof-critical dependencies.
4. Preserve the exact status vocabulary and evidence boundaries.
5. Inspect the complete diff and run checks on the exact resulting commit.
