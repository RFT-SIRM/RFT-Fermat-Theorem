# Research session plan

Each session must produce one bounded evidence deliverable. The aim is to close the central proof-spine audit without turning every imported library lemma into another recursive project.

| Stage | Focus | Current status | Next acceptance output |
|---|---|---|---|
| S0 | Research foundation and local target | COMPLETE | Reopen only if target or toolchain pins change. |
| S1 | Target and exponent reduction | SOURCE_AUDITED | Preserve exact statement and divisor-exponent reduction. |
| S2 | Frey package | SOURCE_AUDITED | Preserve normalization, integral model and semistability boundary. |
| S3 | Residual irreducibility | PARTIALLY_SOURCE_AUDITED | Direct Mazur/Eisenstein and p=2 support crosswalk is recorded in S3 matrix §8 / PINNED_SOURCES §122. Remaining: Néron/Fppf/Kummer constructors and growth bounds, characteristic-ℓ fibre-model/Raynaud specialization, local inertia-field/NodeChord support and literature comparison. |
| S4 | Semistable modularity | PARTIALLY_SOURCE_AUDITED | Direct weight-one/weight-two, residual Hecke–Galois, ordinary/flat, deformation/patching/R→T and conductor proof bodies are pinned in S4 matrix §6 / PINNED_SOURCES §121. Remaining gate: exact Wiles 0.2 / Taylor–Wiles local-hypothesis comparison; no theorem equivalence is claimed. |
| S5 | Level lowering | PARTIALLY_SOURCE_AUDITED | q ≡ 1/q' routes, Ribet 6.1 comparison, finite-flat p-step, abq bridge and both FrobeniusDensity selectors are mapped. Degree-one analytic wrappers, Frobenius² fixed-point finiteness, finite kernel-coset representatives, scheme-kernel/section bound and factorial scalar step are source-traced. Remaining work is lower Néron/DR/Čech/Igusa/Picard/Raynaud/component-group and supersingular-node/toric-rank support, plus exact classical comparisons. |
| S6 | Level-two contradiction | SOURCE_AUDITED | Confirm exact S5 output type matches the level-two vanishing theorem. |
| R1-B | Bounded source-audit snapshot | RECORDED — exact-SHA CI passed | Consolidated in proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md. Snapshot commit f028a10fd3b8b29ad8129d57dd58e7538923b506 passed run 52361660967 on its exact SHA. Keep S3/S4/S5 partial; lower dependencies and exact literature clauses remain separate open work. Keep §6.144 deferred. |
| R2 | Classical reconstruction | NOT_STARTED | Complete written proof with every hypothesis and citation. |
| R3 | Local Lean verification | STATEMENT BRIDGE COMPLETE | Do not describe it as a local FLT proof. |
| R4 | Independent replay/release readiness | NOT_STARTED | Separate provisioned external replay and clean-checkout release review. |

## Working rules

1. Read current files and live repository state before acting.
2. Open exact pinned source declarations and proof bodies before describing them.
3. Do not pin imports recursively by default. Expand only proof-critical dependencies.
4. Preserve the exact status vocabulary and evidence boundaries.
5. Inspect the complete diff and run checks on the exact resulting commit.
