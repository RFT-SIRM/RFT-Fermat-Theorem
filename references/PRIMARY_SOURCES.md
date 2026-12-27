# Primary mathematical sources

These sources establish the classical proof architecture and provide reference points for the reconstruction.

## Wiles and Taylor–Wiles

1. Andrew Wiles, “Modular elliptic curves and Fermat's Last Theorem,” Annals of Mathematics, Second Series, 141 (1995), no. 3, 443–551.  
   Stable record: https://www.jstor.org/stable/2118559

2. Richard Taylor and Andrew Wiles, “Ring-theoretic properties of certain Hecke algebras,” Annals of Mathematics, Second Series, 141 (1995), no. 3, 553–572.  
   Stable record: https://www.jstor.org/stable/2118560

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


## Regular-prime auxiliary result

8. A. J. Best, C. Birkbeck, R. Brasca, E. Rodriguez Boidi, R. Van de Velde and A. Yang, “A complete formalization of Fermat's Last Theorem for regular primes in Lean,” arXiv:2410.01466.  
   https://arxiv.org/abs/2410.01466  
   This is relevant to the regular-prime cases cited by the pinned external FLT formalization. The local project does not import this source.
