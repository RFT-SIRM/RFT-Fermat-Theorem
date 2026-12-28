# Research session plan

Each session must produce one bounded evidence deliverable. The aim is to close the central proof-spine audit without turning every imported library lemma into another recursive project.

| Stage | Focus | Current status | Next acceptance output |
|---|---|---|---|
| S0 | Research foundation and local target | COMPLETE | Reopen only if target or toolchain pins change. |
| S1 | Target and exponent reduction | SOURCE_AUDITED | Preserve exact statement and divisor-exponent reduction. |
| S2 | Frey package | SOURCE_AUDITED | Preserve normalization, integral model and semistability boundary. |
| S3 | Residual irreducibility | PARTIALLY_SOURCE_AUDITED | Root-contract matrix recorded in `proof_audit/S3_ROOT_EVIDENCE_MATRIX.md`; lower dependencies and primary-source comparison remain open. |
| S4 | Semistable modularity | PARTIALLY_SOURCE_AUDITED | Root matrix recorded; direct deformation/Hecke/patching support and primary-source comparison remain open. |
| S5 | Level lowering | PARTIALLY_SOURCE_AUDITED | q ≡ 1 route, q'-removal ↔ Ribet 6.1, finite-flat E[p] Hopf model, and both abq-fibre cases through `fin_heckeTorsion_detectsLowerLevel` are recorded. The two-new helper is not a Ribet 5.3 restatement. Next: Chebotarev/Eisenstein classification; deeper DR-model/Néron/Čech/Igusa support only where root-critical. |
| S6 | Level-two contradiction | SOURCE_AUDITED | Confirm exact S5 output type matches the level-two vanishing theorem. |
| R1-B | Bounded source-audit snapshot | IN PROGRESS | S5 q', q ≡ 1, characteristic-p finite-flat and abq-fibre-to-lower-torsion contracts recorded; the 5.3 mismatch is bounded, not an equivalence task. Classify Chebotarev/Eisenstein and deeper Néron/DR-model support, finish S3/S4 primary-source/material-support gates, reconcile documents/registers, then pass integrity CI on the exact final SHA. |
| R2 | Classical reconstruction | NOT_STARTED | Complete written proof with every hypothesis and citation. |
| R3 | Local Lean verification | STATEMENT BRIDGE COMPLETE | Do not describe it as a local FLT proof. |
| R4 | Independent replay/release readiness | NOT_STARTED | Separate provisioned external replay and clean-checkout release review. |

## Working rules

1. Read current files and live repository state before acting.
2. Open exact pinned source declarations and proof bodies before describing them.
3. Do not pin imports recursively by default. Expand only proof-critical dependencies.
4. Preserve the exact status vocabulary and evidence boundaries.
5. Inspect the complete diff and run checks on the exact resulting commit.
