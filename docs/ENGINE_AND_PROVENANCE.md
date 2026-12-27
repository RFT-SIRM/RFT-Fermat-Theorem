# Engine and provenance boundary

## What executes the proof

The FLT proof route is a theorem-proving and number-theory development in Lean and Mathlib. The external formalization is pinned separately from the local Lean project; its full source tree is not imported into the local build.

## Local verification layer

The initial local Lean layer:
- imports Mathlib's precise FLT statement;
- defines the positive-natural version used in this project;
- proves the elementary equivalence between positive and nonzero natural-number formulations;
- prints the axiom dependencies of that bridge.

This layer does not contain a proof of FLT.

## RFT-SIRM software relationship

ARITHION, SIRM-Core, SIRM-Security and SIRM-Studio are separate RFT-SIRM projects. None is a mathematical dependency of the published FLT proof route.

- ARITHION's exact rational arithmetic is not the principal engine for the modularity and Galois-representation argument.
- SIRM-Core and SIRM-Security do not establish the number-theoretic lemmas used in the proof.
- SIRM-Studio is an integration workspace, not a proof kernel for FLT.

No integration is added merely to make the project appear more connected. A software dependency will be introduced only if a concrete, tested task requires it and the dependency improves reproducibility or verification.

## Provenance

External formalization, Mathlib, the Imperial College FLT project, primary papers and this repository have separate authorship and licensing. See NOTICE and references/PINNED_SOURCES.md.
