# RFT-Fermat-Theorem — continuation handoff

Snapshot: 27 December 2026  
Repository: https://github.com/RFT-SIRM/RFT-Fermat-Theorem  
Working branch: main  
Pinned external source: anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2

## Start each session

1. Inspect live branch HEAD and latest Actions runs.
2. Read README.md, CURRENT_STATUS.md, ROADMAP.md and this handoff.
3. Open exact pinned external source files before making mathematical claims.
4. Work on one acceptance gate at a time.
5. Inspect the exact diff before each source update.

## Verified foundation

- Exact FLT statement and domain conventions are recorded.
- Complete external Lean formalization and its Mathlib dependency are pinned immutably.
- External independent verification is documented separately; its checker sequence has not been replayed here.
- Local Lean 4.37.1 / Mathlib v4.37.1 checks statement equivalence only.
- Local axiom audit for RFTFermat.positiveNat_iff_target reports [propext].
- Last confirmed green main baseline entering the current S5 field-input pass: `06108fb4683c7cb2e4e7577565e0729bf05a2874`; Actions run [52107885365](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52107885365) succeeded. The immediate parent commit `374cbe3fdd52b2b02d98ff39b1c51f5c3ace974f` had run [52108305103](https://github.com/RFT-SIRM/RFT-Fermat-Theorem/actions/runs/52108305103) in progress at the last check; recheck that exact run and every new HEAD before calling CI green.
- No independent RFT-SIRM proof of FLT is claimed.

## Current six-stage audit state

| Stage | Status | Immediate remaining work |
|---|---|---|
| S1 | SOURCE_AUDITED | Reopen only if pinned source changes. |
| S2 | SOURCE_AUDITED | Do not extend to conductor or lifting claims. |
| S3 | PARTIALLY_SOURCE_AUDITED | Continue below the four specialised Mazur inputs and the p=2 valuation/critical-centre graph. The p=5 and p=7,11,13 proof bodies and their main descent/PID certificates are mapped; finish the literature/hypothesis comparison. See the S3 dependency map. |
| S4 | PARTIALLY_SOURCE_AUDITED | Trace both restricted modularity-lifting proofs through deformation, Hecke/Galois and patching dependencies; compare primary hypotheses. |
| S5 | PARTIALLY_SOURCE_AUDITED | Selected slices 6.22–6.30 cover q-expansion/Hecke/PhiGen, sheaf/frame/norm/Cech/K0, supersingular/genus/norm-rank/DVR, dual-number/Ribet-matrix reduced pullback, Frobenius norm-pushforward, the Poincare ideal-sheaf subtree, Igusa local geometry, chart-algebra/Galois compatibility, coefficient embedding jq and selected transcendence inputs. Section 6.30 adds three theorem-wrapper/solution pairs (six pins). Remaining gates: parent generic-fibre theorem's essential-finite-type, jBar/jNBar adjunction and recursive Laurent/Puiseux/Place imports; curve-over criterion and its isCurveOver_of_transcendental, residue-field and Kähler support; JZero Hecke/period-lattice; Frobenius-separability; both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy; adelic/valuation foundations; Chebotarev/Eisenstein/Ribet comparison; full upstream Lean replay. |
| S6 | SOURCE_AUDITED | Keep the exact level-two weight-two type aligned with S5 output. |

Detailed records: [S1–S3 audit](../proof_audit/STAGE_01_03_AUDIT.md), [S3 call inventory](../proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md), [S4–S6 audit](../proof_audit/STAGE_04_06_AUDIT.md), [source pins](../references/PINNED_SOURCES.md).

## Next acceptance work

1. Continue the S3 dependency audit beneath the four specialised Mazur inputs and the p=2 inertia/branch-swap proofs; then finish the hypothesis-by-hypothesis literature comparison for the inspected p=5 and p=7,11,13 routes.
2. Compare the residual-irreducibility prime ranges and local hypotheses against primary literature.
3. Finish the transitive imports of both S4 modularity-lifting proofs and compare the restricted statements with primary sources.
4. Sections 6.22–6.28 record q-expansion/Hecke/PhiGen, sheaf/frame/norm/Cech/K0, supersingular/genus/norm-rank/DVR, dual-number/Ribet-matrix reduced pullback, the two-hop norm-to-Frobenius layer, its Poincare ideal-sheaf subtree and Igusa local geometry. Section 6.29 closes the direct chart-algebra/Galois bridge (two theorem-wrapper/solution pairs). Section 6.30 pins `coeffEmb_jq`, transfer of finite-dimensionality between simple transcendental adjunctions, and existence of a separating transcendental generator (three pairs). Next, trace the remaining parent inputs: essential finite type of the modular function field, the curve-over/transcendental finite-dimensionality criterion and its `isCurveOver_of_transcendental`/finite-residue/Kähler support, and the jBar/jNBar adjunction with its Laurent/Puiseux/Place imports. Then close JZero Hecke/period-lattice and constant-field divisor/place, remaining Frobenius-separability, the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case, Chebotarev/Eisenstein prime selection and Ribet/Neron hypothesis comparison. Full upstream Lean replay remains a separate acceptance gate.
5. Start full classical reconstruction after the dependency map is complete enough to state every assumption explicitly.

## Constraints

- Do not claim this repository has proved FLT.
- Do not describe the external project as locally rebuilt.
- Do not use standard CI runners for the external multi-hundred-gigabyte checker sequence.
- Do not copy external Lean source into this repository.
- Keep source inspection, external verification, local kernel verification and classical reconstruction as separate evidence categories.
- Continue on the working branch; do not merge or promote to main until the complete acceptance review is finished.
