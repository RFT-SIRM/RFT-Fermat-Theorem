# Primary mathematical sources

These sources establish the classical proof architecture and provide reference points for the reconstruction.

## Wiles and Taylor–Wiles

1. Andrew Wiles, “Modular elliptic curves and Fermat's Last Theorem,” Annals of Mathematics, Second Series, 141 (1995), no. 3, 443–551.  
   Stable record: https://www.jstor.org/stable/2118559

2. Richard Taylor and Andrew Wiles, “Ring-theoretic properties of certain Hecke algebras,” Annals of Mathematics, Second Series, 141 (1995), no. 3, 553–572.  
   Stable record: https://www.jstor.org/stable/2118560

### S4 page-level comparison references

- **Wiles, Theorem 0.2, pp. 447–448:** modularity lifting for an irreducible residual representation, under its stated residual modularity, quadratic-field absolute-irreducibility and ramified-prime local hypotheses. This is the principal general lifting comparator; the restricted p = 3 and p ∈ {3,5} Lean contracts must be checked against these hypotheses clause by clause.
- **Wiles, Theorem 0.4, p. 448:** every semistable elliptic curve over ℚ is modular. This is the classical global output corresponding to the S4 route, not an assertion that the Lean predicate is textually identical to every classical definition.
- **Wiles, Chapter 5, Theorem 5.1, p. 541:** the weight-one modularity result used in the Langlands–Tunnell portion of the route. The formal level-3 eigensystem and its local conditions are a specialized construction; exact hypothesis equivalence remains open.
- **Taylor–Wiles (1995), pp. 553–572:** establishes complete-intersection properties for the relevant Hecke algebras, the ring-theoretic ingredient in Wiles's patching argument. The formal S4 sources expose deformation-ring data, Hecke–Galois data, patching data and a surjective deformation-ring-to-Hecke-algebra map. This is a structural comparison, not a completed theorem-level equivalence.

The S4 contract-by-contract comparison is tracked in [S4_ROOT_EVIDENCE_MATRIX.md](../proof_audit/S4_ROOT_EVIDENCE_MATRIX.md); bibliographic identification alone does not discharge that obligation.

## Ribet

3. Kenneth A. Ribet, “On modular representations of Gal(Qbar/Q) arising from modular forms,” Inventiones Mathematicae 100 (1990), no. 2, 431–476.  
   DOI: https://doi.org/10.1007/BF01231195  
   The paper supplies the level-lowering input in the modular-representation route. The exact restricted form used by the formalization must be audited separately.

## Expository route

4. Henri Darmon, Fred Diamond and Richard Taylor, “Fermat's Last Theorem,” in Current Developments in Mathematics, 1995, International Press, 1–154.  
   This is identified in the external formalization metadata as a principal exposition for the route. Use the published paper for mathematical exposition and the pinned Lean declarations for the formal statement actually checked.

## Formalization and statement references

5. Mathlib, Mathlib/NumberTheory/FLT/Basic.lean, at the local pinned revision recorded in PINNED_SOURCES.md.  
   Repository: https://github.com/leanprover-community/mathlib4

6. Complete external Lean formalization: https://github.com/anthropics/fermats-last-theorem  
   Immutable revision: 6e837e75355538c7f80bab5b956861e86c4eacc2.

7. Independent verification record: Andrew V. Sutherland, MIT, 14 December 2026.  
   https://math.mit.edu/~drew/flt/

## Citation rule

When using a specific statement, theorem or formula, cite the exact page or declaration. A bibliography entry does not by itself establish that the corresponding theorem applies with the hypotheses needed in a particular step.


## Regular-prime formalization

8. Alex J. Best, Christopher Birkbeck, Riccardo Brasca, Eric Rodriguez Boidi, Ruben Van de Velde and Andrew Yang, “A complete formalization of Fermat's Last Theorem for regular primes in Lean,” *Annals of Formalized Mathematics* 1 (2025), 103–132.  
   DOI: https://doi.org/10.46298/afm.14586  
   Preprint: https://arxiv.org/abs/2410.01466  
   The paper describes a complete regular-prime FLT formalization, including Kummer's lemma proved using Hilbert's Theorems 90–94. It is a direct proof-architecture comparison for the pinned regular-prime source; the exact local source revision remains the immutable repository pin above.

## Classical quintic comparison

9. Paulo Ribenboim, *13 Lectures on Fermat's Last Theorem*, Springer-Verlag, 1979.  
   DOI: https://doi.org/10.1007/978-1-4684-9342-9  
   The exposition of the quintic equation describes Dirichlet's approach through the quadratic field Q(√5) and infinite descent; the regular-prime material gives the class-group criterion and Kummer's theorem. It is an expository comparison source, not a substitute for the pinned Lean proof.


## Mazur's Eisenstein-ideal source

10. Barry Mazur, “Modular curves and the Eisenstein ideal,” *Publications Mathématiques de l'IHÉS* 47 (1977), 33–186.  
   DOI: https://doi.org/10.1007/BF02684339  
   Official journal entry: https://pmihes.centre-mersenne.org/articles/10.1007/BF02684339/  
   This is the structural primary-source comparator for the modular curve J₀(p), Eisenstein ideal, quotient and cuspidal-class portion of the S3 specialised input. The formal theorem has additional Frey-specific point-order, Galois-fixedness, valuation and local component hypotheses. No exact theorem-level equivalence is claimed in the current audit.
