# Bounded audit finish criteria

## Purpose

This document defines a finite closeout deliverable for the current source-audit work. It does not redefine S3, S4 or S5 as complete, and it does not claim an independent proof of Fermat's Last Theorem.

The deliverable is a **bounded source-audit snapshot**: the central six-stage proof spine is documented at theorem-contract level, the material assumptions are compared with the literature, and all deeper unaudited dependencies are classified explicitly.

## Scope of the closeout

The proof-spine review is limited to the mathematical transitions that connect:

1. residual irreducibility of the Frey representation (S3);
2. semistable modularity in the restricted setting used by the argument (S4);
3. level lowering to level two (S5);
4. the vanishing of the level-two weight-two cusp-form space (S6).

S1 and S2 remain the already-audited foundation. The S3 root theorem contracts are recorded in [S3_ROOT_EVIDENCE_MATRIX.md](../proof_audit/S3_ROOT_EVIDENCE_MATRIX.md); S3 remains partial pending its lower dependencies and literature comparison. The exact declarations are listed in [DECLARATION_MAP.md](../proof_audit/DECLARATION_MAP.md) and the detailed contracts are in [STAGE_01_03_AUDIT.md](../proof_audit/STAGE_01_03_AUDIT.md) and [STAGE_04_06_AUDIT.md](../proof_audit/STAGE_04_06_AUDIT.md).

## Dependency expansion rule

Do not recursively pin every import. Expand an imported result only when at least one of these conditions holds:

- its mathematical statement supplies a nontrivial hypothesis or conclusion used directly in the S3/S4/S5 proof transition;
- the root proof relies on a property not evident from the imported theorem's type;
- an exact source/type discrepancy exists between the formal statement and the cited mathematical result;
- a placeholder, local axiom or unsupported assumption is suspected in the proof-critical source.

Routine algebraic infrastructure, standard library lemmas and unrelated transitive Mathlib imports remain within the explicitly stated external-source trust boundary. Record that boundary; do not imply it was audited.

## Required evidence matrix

For each proof-critical root transition, record:

| Field | Required content |
|---|---|
| Transition | The precise implication on the six-stage proof spine. |
| Declaration | Exact namespace/name and pinned source path. |
| Statement | Full theorem contract, including quantifiers and hypotheses. |
| Output | Exact conclusion consumed by the next stage. |
| Critical inputs | Only imported results that carry material mathematical content for this transition. |
| Source evidence | Pinned blob, inspected proof body and relevant dependency references. |
| Literature comparison | Primary source, theorem/page, hypotheses and any difference. |
| Boundary | Remaining assumptions or imports not independently inspected. |

## Acceptance and stopping rules

The bounded snapshot is ready only when:

1. the S3/S4/S5 root transitions and S5/S6 interface are represented in the evidence matrix;
2. every material hypothesis is either compared with a primary source or explicitly marked unresolved;
3. the 47-module §6.144 frontier and other uninspected branches are classified as proof-critical or deferred, with reasons;
4. no stage status is promoted without satisfying its original audit gate;
5. README, roadmap, current status, claims, open problems, handoff and machine registry agree;
6. the repository integrity workflow passes on the exact final commit.

Once these conditions pass, close the bounded snapshot and report the remaining full-audit, reconstruction and external-replay work as separate open scope. Do not reopen the snapshot by default to chase every transitive import.

## Separate workstreams

The following are not silently included in this bounded deliverable:

- complete transitive source closure for all upstream FLT modules;
- a complete human-readable classical proof;
- a local rebuild or independent replay of the external Lean 4.33.1 development;
- a new independent proof of FLT.

These require their own explicit scope and acceptance gates.


## Bounded snapshot record — 28 December 2026

The consolidated result is [proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md](../proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md). It records the central S3–S6 root contracts, the five S3 Mazur-step inputs, the direct S4 support crosswalk and Wiles/Taylor–Wiles boundary, the S5/S6 contradiction-producing interface, the Ribet 5.3 contract mismatch, and the named proof-critical versus deferred dependencies.

The snapshot does not promote S3, S4 or S5. The §6.144 frontier remains deferred. The snapshot commit `f028a10fd3b8b29ad8129d57dd58e7538923b506` passed Project integrity CI on its exact SHA in [run 52361660967](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52361660967). The bounded R1-B report gate is satisfied; deeper stage dependencies, the complete classical reconstruction and external replay remain separate workstreams.
