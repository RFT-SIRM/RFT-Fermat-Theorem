# Proof spine: Frey–Serre–Ribet–Wiles–Taylor–Wiles

This map follows the pinned external PROOF-PATH.md. The exact Lean theorem declarations remain authoritative. The informal descriptions below are a navigation aid, not a substitute for inspecting the declarations.

## Stage 1 — Reduce to prime exponents at least five

The final theorem covers every exponent n ≥ 3. The external route reduces the statement to:
- exponent 4;
- exponent 3;
- odd prime exponents p ≥ 5.

The external proof path says the reduction uses Mathlib's exponent-divisibility reduction, the exponent-four case, the exponent-three theorem, and then a result for prime p ≥ 5. The local project must audit the exact Mathlib declarations and hypotheses rather than relying on this summary alone.

## Stage 2 — Build a normalized Frey package

Assume a nontrivial counterexample at a prime exponent p ≥ 5. The external source constructs a normalized package with a coprime pair and congruence/parity conditions, then attaches an integral Weierstrass model of a Frey curve.

The pinned proof path records the model:

\`y^2 + xy = x^3 + ((b^p - 1 - a^p)/4)x^2 - (a^p b^p/16)x\`.

It is an integral model of the familiar Frey curve associated with the factorization of the Fermat equation. The precise normalization, sign convention and integrality conditions must be read from the pinned definitions, not inferred from the displayed equation.

Source-level entry points named in the external path include:
- FreyPackage.of_counterexample;
- FreyPackage.no_frey_package;
- the definition in Def_FLTPrelim_FreyPackage.lean.

## Stage 3 — Establish residual irreducibility

The needed assertion concerns the mod-p Galois representation on the p-torsion of the Frey curve.

The external proof path treats:
- p ≥ 17 using an Eisenstein-ideal argument in the specific Frey setting;
- the small prime cases p = 5, 7, 11, 13 through the fact that those exponent cases are already settled by descent or regular-prime arguments;
- a separate local argument for one congruence class of the normalized coefficient a modulo eight.

The general theorems of Mazur are not simply imported as unrestricted black boxes. The formalization proves the statements needed for the Frey curves in the relevant ranges. This restricted scope must be preserved in the audit.

## Stage 4 — Establish modularity in the required semistable setting

The Frey curve is shown to be modular in the exact sense used by the formalization: the relevant good-prime coefficients agree with those of a normalized weight-two eigenform.

The path describes the following ingredients:
- one of the residual representations at 3 or 5 is irreducible;
- a required octahedral case of Langlands–Tunnell supplies residual modularity;
- modularity lifting is proved under the level conditions needed at p = 3 and p ∈ {3, 5};
- a 3–5 switch constructs a second semistable curve when the mod-3 route is unavailable.

The source does not claim every general form of Langlands–Tunnell or every general modularity-lifting theorem. The proved declarations have narrower hypotheses tailored to the Frey argument.

## Stage 5 — Lower the level to two

The modular residual representation attached to the Frey curve is lowered to a level supported only at the residual prime, then through the prime-specific local step to level two.

The path identifies:
- an odd-prime level-lowering step in the form needed for the conductor-supported representation;
- a separate step at the prime p, using the required finite-flat / peu-ramifiée condition;
- the final existence of a nonzero weight-two cusp form on Γ₀(2).

The exact meaning of “arises from” in the source is a congruence of traces in the stated residue setting; it should not be casually described as an isomorphism of Galois representations.

The pinned proof-path note also observes that one modularity hypothesis is formally unused after a lower-level representation construction re-establishes the needed residual modularity. This is an audit point, not by itself a mathematical flaw.

## Stage 6 — Contradict the existence of the level-two form

The external source proves that the weight-two cusp-form space at level two vanishes:

\`S₂(Γ₀(2)) = 0\`.

Stage 5 produces a nonzero element of this zero space. The contradiction rules out the assumed prime-exponent counterexample, and Stage 1 then gives the full theorem.

## Audit checklist

- [ ] Inspect the source declaration for each stage.
- [ ] Record exact hypotheses and imports.
- [ ] Identify which statements are local to the Frey curve and which are general.
- [ ] Check the exponent-four and exponent-three branches.
- [ ] Check the construction and normalization of the Frey curve.
- [ ] Check the exact definition of semistability used.
- [ ] Check the residual irreducibility ranges and their exceptions.
- [ ] Check the residual modularity and modularity-lifting hypotheses.
- [ ] Check level lowering at primes distinct from and equal to p.
- [ ] Check the final S₂(Γ₀(2)) = 0 declaration.

This checklist is not marked complete by the existence of the external source file names.


## Source-audit coverage

The S3 root contracts are recorded in [S3_ROOT_EVIDENCE_MATRIX.md](S3_ROOT_EVIDENCE_MATRIX.md), the S4 root contracts in [S4_ROOT_EVIDENCE_MATRIX.md](S4_ROOT_EVIDENCE_MATRIX.md), and the S5 conductor-to-level-two proof path in [S5_ROOT_EVIDENCE_MATRIX.md](S5_ROOT_EVIDENCE_MATRIX.md). The broader stage evidence remains in [STAGE_01_03_AUDIT.md](STAGE_01_03_AUDIT.md) and [STAGE_04_06_AUDIT.md](STAGE_04_06_AUDIT.md). S1, S2 and S6 are SOURCE_AUDITED; S3, S4 and S5 are PARTIALLY_SOURCE_AUDITED. Selected S4/S5 root interfaces and proof branches have been inspected, but deeper mathematical dependencies, primary-literature comparisons and the external Lean replay remain open. This is static source inspection, not a local rebuild.