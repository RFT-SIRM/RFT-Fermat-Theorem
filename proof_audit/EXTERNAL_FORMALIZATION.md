# Audit record: external Lean formalization

## Pinned source

| Field | Value |
|---|---|
| Repository | https://github.com/anthropics/fermats-last-theorem |
| Commit | 6e837e75355538c7f80bab5b956861e86c4eacc2 |
| Commit date | 24 September 2026 |
| Lean | leanprover/lean4:v4.33.1 |
| Mathlib | db584cd6d46c92f209a44c0f1c829460d327499d |
| Main theorem file | Theorems/Thm_fermat_last_theorem.lean |
| Main declaration | fermat_last_theorem |
| Final check | FinalCheck.lean |
| Local replay status | NOT RUN |

## The theorem checked

The external top-level theorem is stated over positive natural numbers:

\`\`\`lean
theorem fermat_last_theorem
    (n : ℕ) (hn : 3 ≤ n) (a b c : ℕ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    a ^ n + b ^ n ≠ c ^ n
\`\`\`

The external final-check file audits its axioms and derives Mathlib's FermatLastTheorem from it. The MIT verification record additionally checks equivalent integer and positive-natural challenge statements against a Mathlib-only challenge file.

## Reported formal boundary

The external README reports that:
- the full project contains 60,475 modules and approximately 13.5 million lines;
- a from-scratch build completed on Lean 4.33.1 with Mathlib v4.33.0;
- the main theorem depends only on propext, Classical.choice and Quot.sound;
- the proof package contains no sorry, added axiom, native_decide, unsafe, extern, implemented_by or partial def;
- the default build target checks the axiom report.

These are reported properties of the pinned external artifact. This repository has not independently inspected every module or rerun the full build.

## Separate verification record

Andrew V. Sutherland's MIT page, updated 14 December 2026, reports:
- the same pinned upstream commit;
- successful checks of the integer, positive-natural and Mathlib formulations;
- statement comparison against a challenge importing only Mathlib;
- successful build and Lean-kernel replay;
- successful Comparator and independent checker runs, including nanoda and related tools;
- completion of all listed checks.

Source: https://math.mit.edu/~drew/flt/

The report verifies formal elaboration and statement correspondence. It does not replace a human mathematical explanation of every intermediate declaration.

## Resource requirements reported upstream

| Operation | Upstream report |
|---|---|
| From-scratch build | 60,475 modules; approximately 13,499,329 lines |
| Build disk | Approximately 67 GB under .lake, with substantial temporary C output |
| Build memory | Approximately 153 GB peak; some modules need up to 36 GB |
| Build elapsed time | 5 h 32 min at 96 jobs in the reported environment |
| Comparator sequence | Approximately 15 h and 230 GB peak memory |
| Additional export/checker tooling | Separate high-memory and multi-hour stages |

These figures are not measurements made by RFT-Fermat-Theorem. They explain why the external replay is not included in ordinary hosted CI.

## Required audit discipline

1. Keep the upstream repository read-only.
2. Inspect the exact pinned files before quoting theorem names or hypotheses.
3. Record any source-tree or manifest change as a new pin.
4. Do not claim this project's CI has rebuilt or independently checked the complete external project.
5. Do not copy the external source tree into this repository.

## Current conclusion

The existence of a complete machine-checked FLT proof is externally documented and externally checked. The local research task is to understand, audit and explain the proof route, not to rebrand the external formalization as a local result.


## Upstream provenance and review status

The pinned upstream `formalization.yaml` identifies the work as a complete Lean 4 proof authored by Anthropic and licensed under Apache-2.0. Its source metadata records derivation from:
- the Imperial College London FLT formalization;
- `leanprover-community/flt-regular`, which supplies the regular-prime theorem used for exponent cases 7, 11 and 13;
- Mathlib.

The upstream `NOTICE` and `ATTRIBUTION.md` describe these sources and their file-level attribution. They remain authoritative for the external work. This repository does not copy those external Lean files.

The upstream metadata labels its review status `self-assessed` and lists no reviewers. This is distinct from Andrew V. Sutherland's separate MIT verification record above. A successful formal build, an independent machine-checking record and a peer-review status are different forms of evidence and must not be conflated.
