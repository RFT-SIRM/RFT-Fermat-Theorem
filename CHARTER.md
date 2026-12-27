# Research charter

## Purpose

Establish an auditable research record for Fermat's Last Theorem (FLT), centred on the published Frey–Serre–Ribet–Wiles–Taylor–Wiles proof route and its public Lean 4 formalization.

This repository has three distinct tasks:

1. Inspect the external formalization at an immutable source revision.
2. Reconstruct the mathematical argument in a readable form, preserving every hypothesis and dependency.
3. Develop a small, separately authored local Lean verification layer for the theorem statement, formulation equivalences and auxiliary facts that can be checked reproducibly.

## Explicit claim boundary

The theorem is established in the mathematical literature. A complete machine-checked Lean formalization is also publicly available and has an external verification record.

This repository does not claim:
- a new proof of FLT;
- an independent formalization of the complete Wiles–Taylor–Wiles argument;
- that the external formalization was built or replayed locally;
- that a local statement-equivalence theorem proves FLT;
- that a result about an unrelated RFT-SIRM operator establishes an arithmetic claim.

## Source discipline

- Pin external code to immutable commit hashes.
- Prefer primary papers and exact source declarations over summaries.
- Treat external repositories as read-only research references.
- Do not copy external Lean source into this repository.
- Preserve third-party copyright, attribution and licensing boundaries.
- Distinguish a source-level map from a completed independent reconstruction.
- Record every discrepancy, unresolved hypothesis and negative result.

## Evidence discipline

Every mathematical claim must identify its domain, quantifiers, hypotheses, source, evidence type and remaining obligations. The permitted statuses are defined in CLAIMS_AND_EVIDENCE.md.

A green workflow certifies only the checks it runs. Local CI is not a replay of the full external FLT formalization.

## Research standards

The project follows the evidence-first discipline used across RFT-SIRM research:

- exact target before proof work;
- definitions before analogies;
- theorem-level implications before conclusions;
- finite computation kept separate from universal proof;
- imported results identified by exact revision and declaration;
- formal validity distinguished from human-readable understanding;
- no silent promotion of an open obligation.

## Authors and scope

Research author: **Evgeny Zaprudnov** · RFT-SIRM Research  
ORCID: https://orcid.org/0009-0007-8052-390X
