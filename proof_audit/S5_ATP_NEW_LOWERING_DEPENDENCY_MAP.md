# S5 dependency map: residual-characteristic level lowering

**Snapshot:** 27 December 2026  
**External source:** anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2  
**Primary comparison:** Kenneth A. Ribet, “On modular representations of Gal(\bar Q/Q) arising from modular forms,” Inventiones Mathematicae 100 (1990), 431–476, Theorem 6.1 (printed p. 469).

## Scope and evidence boundary

This map follows the source-level proof chain beneath FreyPackage.AtPNewLowering, including construction of a finite-flat model of E[p], the Néron model of J0(Np), the toric/finite decomposition and descent to nonzero Hecke torsion in J0(N). It records the declarations and proof modules inspected at the pinned source revision. It is not a local rebuild of the external Lean project, and it does not claim that every transitive dependency of the Néron and modular-curve infrastructure has been audited.

S5 remains **PARTIALLY_SOURCE_AUDITED**.

## 1. Conductor level, newform descent and the exact p-new input

The formal conductor-level predicate FreyPackage.IsConductorLevel P N contains exactly:
- 0<N;
- squarefreeness of N;
- every prime divisor q of N divides abc.

The strong-induction lemma CuspForm.exists_isNewform_descent starts from a normalized eigenform at level N and descends to a divisor M|N carrying a genuine CuspForm.IsNewform, preserving Fourier coefficients at primes outside N. The conductor support condition is then used to show that a prime good for the chosen integral Frey model cannot divide N, so the trace-congruence package descends with the form.

The definitions must be kept distinct:
- CuspForm.IsNewform is the global newform condition: no normalized eigenform with the same good-prime coefficients occurs at a proper divisor level.
- CuspForm.IsNewAt q is a separate local predicate, defined in this development by a_q(f)^2=1.
- CuspForm.NewformBadPrimeCoeff supplies, for a genuine newform and q|N, a_q(f)^2=1 when q^2 does not divide N, and a_q(f)=0 when q^2 divides N.

The two coefficient cases have separate proofs. For q^2 not dividing N, the Atkin-Lehner operator and its involution identity give the coefficient-square relation. For q^2|N, the U_q-lowering construction would produce a normalized eigenform at level N/q with the same good-prime coefficients if a_q(f) were nonzero, contradicting global newness. In the squarefree conductor-level application, the relevant case is q=p|N with p^2 not dividing N, hence a_p(f)^2=1.

This is how the outer theorem constructs ModularRepOfLevelNewAt (N0*p) p. The coefficient predicate is not silently identified with global newness: the proof first obtains a global newform and then invokes the bad-prime coefficient theorem to obtain the exact local IsNewAt condition.

## 2. The finite-flat local model of E[p]

The formal local predicate is explicit:
IsPeuRamifieeAt(W,p,l) iff p divides v_l(Delta(W)).
For the p-step it is used at l=p.

The Frey integral model has multiplicative reduction at p: p divides Delta and p does not divide c4. The pinned proof derives
v_p(Delta_Frey_int)=2*p*v_p(a*b*c),
so p divides v_p(Delta_Frey_int). The hypothesis p>=5 supplies the odd-prime branch and excludes the exceptional p=2 twist case.

The finite-flat construction then has the following source path:
1. exists_tateParameter_of_prime_dvd_discr constructs a Tate parameter qT in Q_p for the multiplicative curve, with 0<||qT||_p<1, a c4/discriminant compatibility identity and ||qT||_p=p^(-v_p(Delta)).
2. The peu-ramifiée valuation condition gives p divides v_p(qT).
3. The Tate-curve torsion parametrization gives a Galois-equivariant description of its p-torsion through roots of unity and a p-th root of qT.
4. The p>=5 Kummer/Hopf-algebra construction produces a commutative, cocommutative Hopf algebra over Z_p, finite and flat as a module, whose algebra-valued points are equivariantly additively equivalent to Tate-curve p-torsion.
5. A sign-twist equivalence transports this finite-flat model to the integral Frey curve.
6. The Hopf algebra is transported from Z_p to the localization ratLocalizedAt p by the pinned base-change theorem.

The resulting interface is the formal version of “finite at p” used by Ribet: a finite-flat group-scheme model realizing the local E[p] representation. The project encodes the realization by an equivariant equivalence on algebra-valued points, together with the Hopf-algebra structure; it is not merely a valuation assertion.

## 3. Néron and modular-curve passage at p

The geometric construction concerns J0(N0*p) at p, with p not dividing N0. Its main objects are:
- JZeroNeronObjectAtP: the chosen level model and Néron extension of the Jacobian across the valuation place over p;
- toricPts m: the subgroup arising from the toric part of the special fibre;
- finPts m: the finite part of the special fibre;
- JZeroNeronAtPData: compatible toric, finite and finite-part torsion subgroups, together with a finite component module Phi and specialization map.

The JZeroNeronAtPDataCore interface records the key properties used by the proof:
- the specialization map spec is Hecke-equivariant and has kernel equal to the finite subgroup;
- Phi is finite and annihilated by the Eisenstein operators T_l-(l+1) outside the level;
- the Raynaud finite-flat input places points arising from the finite-flat E[p] model in the finite part;
- inertia acts on the toric subgroup by the cyclotomic character;
- a finite Hecke-torsion point outside the toric subgroup detects nonzero Hecke torsion at the lower level.

The refined JZeroNeronAtPDataOrdV22 construction obtains the toric/finite data from the Néron object, degeneracy maps, supersingular-node counts and Frobenius/Hecke compatibility. The proof of exists_jZeroNeronAtPDataOrdV22_pNew assembles the Néron object and a data package with the required toric and finite subgroups. Its immediate proof imports include the degeneracy-pushforward kernel theorem, the finite-to-toric multiple bound, the toric/finite decomposition theorem and the torsion-cardinality formula from supersingular places.

The finite-flat rank-two theorem then performs the core passage:
1. It embeds E[p] as a two-dimensional F_p-space into J0(N0*p)[p], compatibly with Galois action.
2. Raynaud's input places the embedded subgroup in the finite part.
3. The Eisenstein action on Phi, together with an auxiliary good prime l not dividing N0*p for which T_l-(l+1) is not in m, kills the image of the embedded subgroup in Phi. Thus the embedded points lie in the finite subgroup.
4. The determinant of inertia on E[p] is cyclotomic. Since inertia contains an element whose cyclotomic value is not 1, the two-dimensional representation cannot be contained entirely in the toric subgroup.
5. A finite, non-toric, m-torsion point is obtained.

The proof of the final geometric detector splits into two cases. If at least one of the two degeneracy pushforwards J0(N0*p) -> J0(N0) is nonzero on the point, its image is already a nonzero lower-level Hecke-torsion point, because the degeneracy maps commute with T_l outside p. If both pushforwards vanish, the proof uses the abelian quotient/fibre map and specialization to construct a nonzero lower-level class instead. In both cases it yields HasLowerLevelTorsion in J0(N0).

## 4. Return to residual modularity and Ribet's theorem

The lower-level point y!=0 is annihilated by the Eisenstein maximal ideal in the exact Hecke-module sense formalized by HasLowerLevelTorsion. The final theorem isResiduallyModularOfLevel_of_heckeEigenvector_jZero turns this into a normalized weight-two eigenform and congruence of good-prime Fourier coefficients with Frobenius traces at level N0.

The formal output remains a trace-congruence residual modularity package. It is not promoted to an isomorphism of the Frey Galois representation with the eigenform's representation.

For Ribet's Theorem 6.1, the characteristic of the residual representation is l=p. In the Frey application p>=5, so the residue characteristic is odd; the theorem's condition p not congruent to 1 modulo l is automatic because p is congruent to 0 modulo p. The remaining substantive local condition is “finite at p,” supplied here by the Hopf-algebra construction above. The irreducibility hypothesis is the same residual irreducibility required by the formal p-step. Thus the source path matches the relevant Ribet characteristic-p level-lowering route without weakening its finite-flat local requirement.

## 5. Remaining transitive boundary

The following are mapped through their named theorem interfaces and immediate proof modules, but their full imported proof graphs are not yet closed:
- the deeper Néron-extension, component-group, specialization and relative-Jacobian infrastructure;
- the complete finite-flat Hopf-algebra descent and all transitive Tate-curve/Kummer construction dependencies;
- the detailed abq-fibre, reduction-surjectivity and degeneracy-map arguments in the case where both degeneracy pushforwards vanish;
- the complete prime-selection/Chebotarev and Eisenstein-component support chain;
- a line-by-line verification that every imported local hypothesis matches the exact form used in Ribet's original theorem and its Néron-model lemmas.

S5 therefore remains **PARTIALLY_SOURCE_AUDITED**. This map records a substantial dependency trace; it does not certify the complete proof graph or an upstream build replay.


## 6. Néron extension and the meaning of the finite subgroup

### 6.1 The base is the valuation ring of the inertia-fixed field

For a valuation subring A contained in the algebraic closure above p, the construction sets
\[
K_{\mathrm{inv}}=\overline{\mathbb Q}^{\,I_A},\qquad
R_{\mathrm{inv}}=A\cap K_{\mathrm{inv}}.
\]
In the source these are invField A and shRing A. The latter is the comap of the valuation ring along K_inv into the algebraic closure. Its spectrum is the base of the Néron extension. Separate pinned theorems establish that this ring is a DVR and Henselian local; its residue field has the properties required by the good-reduction and Henselian-section arguments.

### 6.2 What the formal Néron property says

The repository's NeronModelPropertyBundle is not just a marker. It packages:
- smoothness and separatedness of the model over R_inv;
- locally finite type and quasi-compactness;
- the NeronUniqueExtension property: for every smooth test scheme over R_inv, restriction to the generic fibre is bijective on morphisms over the base.

The NeronExtension structure adds the relative group law, an open immersion of the original Jacobian model into the full model, compatibility of this immersion with multiplication, and a component-group map specN. The component map is surjective and additive; its kernel is characterized by the sections coming from the original Jacobian model via the open immersion. The exists_neronGlue proof constructs this package, and the Henselian generic-fibre criterion is used to establish the Néron mapping property on the constructed model.

### 6.3 Exact meanings of ExtN and finPts

For a generic point x in J0(N0*p), ExtN F x means that the point map ptsN F x factors through the base-change map from a section over the valuation ring R_inv. Equivalently, there is a morphism over the fixed-field valuation ring whose pullback to the algebraic-closure valuation ring recovers the given generic point.

The finite subgroup is defined as the additive subgroup generated by torsion points satisfying this extension property. Its membership theorem proves the exact equivalence:
\[
x\in\mathrm{finPts}_F(m)
\iff
x\in J_0(N_0p)[m]\ \text{and}\ \mathrm{ExtN}(F,x).
\]
Thus finite-part membership is not inferred from finite order alone.

### 6.4 Two separate routes to ExtN

**Route A — inertia-invariant points.** If inertia fixes the generic point, the corresponding scheme morphism is invariant under the inertia action on Spec of the algebraic closure. The fixed-field descent theorem factors it through Spec K_inv. The Néron mapping property then extends it over R_inv, yielding ExtN. This route uses Galois descent and Néron uniqueness; it does not use the finite-flat Hopf model.

**Route B — points coming from a finite-flat Hopf model.** The proof constructs a finite flat scheme over R_inv whose geometric points correspond to the selected subgroup of J0(N0*p)[p]. The construction is explicit:
1. Finite flatness of the Hopf algebra is preserved in the base change to the inertia-fixed valuation ring.
2. Because the base is Henselian local and the algebra is finite, complete orthogonal idempotents split the algebra into local quotient components. The counit singles out the identity component, and the Hopf structure descends to the relevant quotient.
3. Prime-power rank and irreducibility lemmas establish uniqueness of the required bialgebra-character factorization maps on the local components.
4. The relative group law supplies a cocycle identity for local component maps. Smoothness and Henselianity then produce local sections correcting the cocycle to a group-law-compatible morphism into the Néron model.
5. The morphisms on the idempotent components are glued to a single map from the finite scheme into the Néron model. The proof verifies that the scheme morphism is finite and flat and that its geometric points are exactly those described by the Hopf algebra.
6. After base change to the original valuation ring, the map is finite, hence universally closed. The valuative lifting criterion gives a section over the valuation ring through which each chosen generic point factors. This is ExtN.

Combining Route B with the exact finPts membership theorem gives the formal implication from the finite-flat E[p] model to the finite subgroup of the special fibre. This is the actual intermediate proof path used by the p-step, not an appeal to finite order alone.

### 6.5 Remaining boundary under this map

This pass closes the named interfaces and immediate proof mechanisms for fixed-field descent, Néron extension, finite Hopf-model gluing and the ExtN/finPts criterion. The complete transitive graphs below the idempotent-lifting and Hopf-character lemmas, the relative-group-law section machinery, the construction of exists_neronGlue, and all generic-fibre/special-fibre comparison infrastructure are not yet closed. The abq-fibre/degeneracy case split and the Chebotarev/Eisenstein support chain also remain open. S5 therefore remains **PARTIALLY_SOURCE_AUDITED**.
