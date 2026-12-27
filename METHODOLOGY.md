# RFT-SIRM methodology for FLT research

## 1. Principle

The method is not to restate an established theorem and call the restatement a proof. It is a controlled chain from an exact target, through precisely defined mathematical objects and implications, to reproducible evidence.

## 2. Research pipeline

### M1 — Freeze the target

Fix the exponent range, domains, quantifiers, positivity/nonzero conventions and trivial cases in FLT_STATEMENT.md.

A change of domain or hypothesis creates a separate statement. It must not be described as the original theorem without a proved equivalence.

### M2 — Pin the proof sources

Record immutable revisions of the external Lean formalization, Mathlib, the Imperial College FLT project and primary papers. Never infer source contents from file names alone.

### M3 — Reconstruct the proof dependency graph

For each major step, record:
- exact Lean declaration and source file;
- its fully stated hypotheses;
- the declarations it imports or depends on;
- the classical theorem or construction it represents;
- the precise strength established in the source;
- any discrepancy between the informal label and the formal proposition.

### M4 — Rebuild the classical argument

Write the argument independently in mathematical prose, but do not claim independent proof status merely because the prose is rewritten. Every reduction, normalization, curve invariant, local condition and modularity hypothesis must be exposed.

### M5 — Formalize local bridges

The local Lean project starts with the exact target and elementary formulation bridges. Further formal work is accepted only when it is separately authored, precisely stated and genuinely adds a checked result. The external proof tree is not copied into this repository.

### M6 — Verify with the appropriate tool

- Lean kernel build for local formal declarations;
- axiom audit for local theorems;
- exact source and dependency pins for external declarations;
- reproducible Python checks for registries and finite data;
- external high-resource checks only on a machine that meets upstream requirements.

### M7 — Maintain the evidence ledger

Every result, open hypothesis, failed route and negative finding is recorded in CLAIMS_AND_EVIDENCE.md or OPEN_PROBLEMS.md. A status change requires new evidence and a source revision.

## 3. What counts as a proof bridge

A bridge must be a proved implication, equivalence, isomorphism or exact construction with all hypotheses checked. A shared name, familiar theorem label, matching example or numerical observation is not a bridge.

Examples include:
- equivalence of positive and nonzero natural-number formulations;
- reduction from arbitrary exponents to exponent four, exponent three and odd-prime cases;
- passage from a primitive Fermat counterexample to a Frey elliptic curve;
- exact link between residual modularity and level lowering in the stated setting.

## 4. Evidence categories

External formalization, local Lean checking, written reconstruction, exact finite computation and numerical exploration are different evidence types. Their statuses are not interchangeable.

## 5. Prohibited shortcuts

- Claiming a new proof because the theorem has been restated in a local file.
- Claiming a local CI run validates the external 60,000-module proof.
- Replacing a missing hypothesis with a textbook theorem name.
- Treating a formal theorem name as proof of its informal interpretation.
- Describing a restricted modularity or level-lowering result as the unrestricted theorem.
- Copying external Lean source without checking attribution and license.
- Treating ARITHION, SIRM-Core, SIRM-Security or SIRM-Studio as mathematical inputs to the FLT proof when the proof route does not use them.

## 6. Promotion rule

A reconstructed step may be marked complete only when its exact proposition, proof, dependency chain and source correspondence have been inspected. A full classical reconstruction requires every step, including exponent reduction and the final contradiction, to be complete.
