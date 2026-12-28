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

For a generic point x in J0(N0*p), ExtN F x means that the point map ptsN F x factors through barPt A: there is an A-valued point s of the Neron model over shPt A such that ptsN F x is the pullback of s along Spec(Qbar) to Spec(A). Thus ExtN is extension across the original valuation ring A above p. The Neron model itself is defined over shRing A, the valuation ring of the inertia-fixed field; the two rings play different roles.

The finite subgroup is defined as the additive subgroup generated by torsion points satisfying this extension property. Its membership theorem proves the exact equivalence:
\[
x\in\mathrm{finPts}_F(m)
\iff
x\in J_0(N_0p)[m]\ \text{and}\ \mathrm{ExtN}(F,x).
\]
Thus finite-part membership is not inferred from finite order alone.

### 6.4 Two separate routes to ExtN

**Route A — inertia-invariant points.** If inertia fixes the generic point, the corresponding scheme morphism is invariant under the inertia action on Spec of the algebraic closure. The fixed-field descent theorem factors it through Spec K_inv, producing a point over the generic fibre of shRing A. The Neron mapping property extends that point to a section over shRing A. Base change of this section along shPt A gives an A-valued point, which is exactly the factorization required by ExtN. This route uses Galois descent and Neron uniqueness; it does not use the finite-flat Hopf model.

**Route B — points coming from a finite-flat Hopf model.** The proof constructs a finite flat scheme over R_inv whose geometric points correspond to the selected subgroup of J0(N0*p)[p]. The construction is explicit:
1. Finite flatness gives a finite-flat scheme over the Neron base shRing A, the valuation ring of the inertia-fixed field.
2. Because the base is Henselian local and the algebra is finite, complete orthogonal idempotents split the algebra into local quotient components. The counit singles out the identity component, and the Hopf structure descends to the relevant quotient.
3. Prime-power rank and irreducibility lemmas establish uniqueness of the required bialgebra-character factorization maps on the local components.
4. The relative group law supplies a cocycle identity for local component maps. Smoothness and Henselianity then produce local sections correcting the cocycle to a group-law-compatible morphism into the Néron model.
5. The morphisms on the idempotent components are glued to a single map from the finite scheme into the Néron model. The proof verifies that the scheme morphism is finite and flat and that its geometric points are exactly those described by the Hopf algebra.
6. Pull back the finite scheme along shPt A to obtain a finite morphism over Spec A. This morphism is universally closed. Apply the valuative lifting criterion to the Qbar-point over Spec(A) to obtain an A-section; composing that section with the finite-scheme map into the Neron model gives the factorization through barPt A required by ExtN.

Combining Route B with the exact finPts membership theorem gives the formal implication from the finite-flat E[p] model to the finite subgroup of the special fibre. This is the actual intermediate proof path used by the p-step, not an appeal to finite order alone.

### 6.5 Remaining boundary under this map

This pass closes the named interfaces and immediate proof mechanisms for fixed-field descent, Néron extension, finite Hopf-model gluing and the ExtN/finPts criterion. The complete transitive graphs below the idempotent-lifting and Hopf-character lemmas, the relative-group-law section machinery, the construction of exists_neronGlue, and all generic-fibre/special-fibre comparison infrastructure are not yet closed. The abq-fibre/degeneracy case split and the Chebotarev/Eisenstein support chain also remain open. S5 therefore remains **PARTIALLY_SOURCE_AUDITED**.


## 6.6 Direct Hopf-kernel, Henselian splitting and base-change proof graph

### 6.6.1 The finite torsion scheme is a genuine kernel object

The relative group law supplies the multiplication-by-n morphism and the unit section. The kernel scheme is the pullback of multiplication-by-n along the unit. In the pinned proof, a point of this pullback over a test scheme T is shown equivalent to a point of the original Jacobian model killed by n. The forward map composes with the kernel inclusion; the reverse map is the universal pullback lift. The proof verifies that the two constructions are inverse using the pullback identities and the monomorphism of the kernel projection. Commutativity of the original group law then restricts the group operations to the kernel, producing a relative group law on the kernel scheme.

This matters for the finite-part argument: the scheme is not introduced only as a set of torsion points. Its functor of points is identified with the torsion subset, and the restricted group law is part of the formal object.

### 6.6.2 Affine global sections carry the group-object structure

For an affine morphism, the proof transfers the relative group-law structure to a group object in the opposite category of commutative algebras. It then uses the monoidal structure and the global-sections equivalence to obtain the Hopf-algebra structure on the coordinate algebra. The group-object equality theorem and the relative-group-law/group-object definition are separate source nodes; both are pinned. The proof module's imports are now closed at the custom-source level for this part of the route.

### 6.6.3 Quotienting by the kernel preserves the Hopf structure

The quotient-Hopf theorem takes an ideal I and explicit stability conditions: comultiplication sends I to zero after the two quotient maps, counit vanishes on I, and the antipode preserves I. It constructs the quotient comultiplication, counit and antipode by the ideal-quotient lifting universal property. The proof then verifies the two counit laws, coassociativity and antipode identities after precomposition with the quotient map; quotient extensionality reduces these checks to the original Hopf algebra. The resulting bialgebra morphism is surjective and has exactly I as its kernel. The Hopf-kernel/coaction definition and the wrapper/proof pair are now pinned.

The surjective Hopf-map branch additionally pins the canonical map, the left-integral identity and the Hopf-Galois theorem. The latter proof explicitly imports those two results and the Hopf-kernel definition. The finite tensor-product localness lemma is separately pinned for the Henselian component argument.

### 6.6.4 Henselian splitting of the finite part

The locally quasi-finite, locally finite-type morphism over a Henselian local ring is treated affine-locally. For an affine open U, the proof forms the induced finite-type and quasi-finite algebra of sections. The Henselian idempotent theorem supplies an idempotent e separating the finite local component. Localization away from e becomes finite over the base; its image gives a finite open piece. Quasi-compactness supplies a finite affine cover, and the proof glues these pieces into a finite disjoint open cover, with the complementary image avoiding the closed point. The companion pullback theorem is then used in the finite-part construction.

The unique lifting theorem for a universally closed map whose image avoids the closed point is also pinned as a separate wrapper/proof pair. This is an actual valuative/lifting input in the finite-part path, not an inference from finiteness alone.

### 6.6.5 Characteristic-zero etaleness and p-adic base change

The p-adic base-change proof starts from the flat Galois-representation data and constructs the relevant algebra-map equivalences using liftEquiv. It transports convolution multiplication through the equivalence, obtains finite-module etale algebras over the characteristic-zero field, and reconstructs compatibility of comultiplication by testing equivariant algebra maps over an algebraic closure. The etale extensionality/evaluation wrappers and their solution modules are pinned, together with the finite-type characteristic-zero Hopf reducedness and etaleness results.

The reducedness route is traced through the Hopf-kernel counit map, the corresponding prime-localized domain criterion, the equivalence identifying the arbitrary kernel with the counit kernel, and the finite basis-lifting/nonvanishing lemmas beneath the localization argument. The flat/residual/adic/local-condition definitions on which this branch depends are also pinned.

### 6.6.6 Exact pin scope and remaining boundary

This pass adds 58 file-level pins in the external FLT source: eight definitions and 25 theorem-wrapper/solution pairs. They close the immediate custom import graph for the scheme-kernel, affine Hopf algebra, Henselian finite open decomposition, quotient-Hopf, Hopf-Galois and characteristic-zero etale/base-change modules inspected in this pass.

This is not a claim that the full finite-flat-to-ExtN proof graph is closed. The Hopf-order basis and integral-model construction, prime-power Hopf-character uniqueness and its convolution/base-change subgraph, the full Tate/Kummer finite-flat prolongation, and the finite-flat-to-valuative-ExtN bridge still require recursive source inspection. Mathlib imports and the wider commutative-algebra foundations are not recursively audited here. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.7 Hopf orders and prime-power character uniqueness

### 6.7.1 Integral Hopf orders inside the fraction-field Hopf algebra

The Hopf-order data is built for a domain R, its fraction field K and a Hopf algebra A over K. A subalgebra S over R is compared with A through two explicit maps: the tensor-square map from S tensor S into A tensor A, and the scalar-extension map from K tensor S to A. The proof infrastructure records their behaviour on pure tensors, their ranges, and the compatibility needed to transfer comultiplication and the unit/counit maps.

The finite Hopf-order theorem combines four concrete properties: S is a finite R-module, its scalar extension spans A, comultiplication sends S into the tensor-square range, the counit lands in the image of R, and the antipode preserves S. Separate wrappers/proofs establish finiteness and spanning, counit closure, antipode closure and comultiplication closure; the final theorem assembles them into the integral Hopf order consumed by the uniqueness argument.

### 6.7.2 Convolution powers descend to the integral order

The source then compares convolution powers of the identity on the integral order with those on A. The tensor-square and scalar-extension comparison maps are used to prove equality on pure tensors and extend by linearity. If the convolution power of the identity is one after extending scalars to K, injectivity of base change gives the same identity on S. A separate equivalence characterizes the condition that every convolution-valued algebra map has that power as the identity-map power.

These steps are pinned through the Hopf-order construction, five closure theorem/proof pairs, the convolution-power transfer theorem, the all-maps convolution criterion and the base-change equality theorem.

### 6.7.3 Prime-power uniqueness of Hopf characters

The prime-power uniqueness proof factors through characteristic zero. It uses the equivalence between convolution compatibility and the underlying algebra-map equation, etaleness of the relevant finite-type reduced algebras over a perfect field, extensionality of maps out of etale algebras, and uniqueness of equivariant maps after evaluation on algebraic-closure-valued points. The cocommutative convolution/rank lemma supplies the separate rank-one input.

The base-change uniqueness theorem combines the integral Hopf order with the convolution-power identity and injectivity of base change. This is the formal bridge used by the prime-power Hopf-character theorem; it is not replaced by cardinality counting alone.

### 6.7.4 Hopf-kernel bijectivity and the remaining vector-space descent

The Hopf-kernel Hopf structure and the theorems reducing bijectivity to a bijection on the Hopf kernel are now pinned. Their proof modules make the remaining boundary explicit: one imports finite-projectivity of the Hopf kernel under a surjective Hopf map, and the simpler base-change criterion imports the finite-dimensional vector-space devissage structure together with faithfully flat base-change lemmas. Those definitions and theorem nodes remain open and are listed for the next pass; they are not silently treated as standard consequences.

### 6.7.5 Remaining boundary

This pass pins the Hopf-order and prime-power uniqueness interfaces plus their direct theorem/proof pairs. It does not close the finite-projective Hopf-kernel theorem, the FVectStructure/HasFVectDevissage and faithfully-flat base-change chain, the complete Tate/Kummer finite-flat prolongation, or the finite-flat-to-ExtN valuative lift. The deeper Mathlib algebra and the abq-fibre/degeneracy and Chebotarev/Eisenstein branches also remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.8 Faithfully-flat FVect devissage and point-action construction

### 6.8.1 The devissage datum has explicit local representation hypotheses

The formal predicate `FVectStructure F R H` is not just a group action: it is an action of a field F on a bialgebra H by bialgebra endomorphisms, with multiplication compatibility and the additive law expressed in the convolution monoid. This supplies an additive character into the convolution monoid. The inductive predicate `HasFVectDevissage R K p A` has two constructors. The base case is a rank-one Hopf algebra. The step case is a surjective cocommutative Hopf map to a smaller Hopf algebra; its Hopf kernel has rank p^r, a finite field F of cardinality p^r acts through an FVect structure, the residue-field character agrees with the specified multiplicative character, and p^r-1 is a unit in R. The quotient then has the devissage property recursively.

This records the exact modular data consumed by the base-change theorem; it is stronger and more structured than a bare finite-dimensionality hypothesis.

### 6.8.2 From the convolution exponent to a finite Galois p-extension

The Galois-side construction begins with a DVR R, a prime p not equal to 2, and a finite flat cocommutative Hopf algebra whose convolution maps have exponent p^n. A faithfully-flat extension R₂ is built with a complete DVR structure and a finite etale Galois extension of fraction fields. Its Galois group is a p-group with a specified commutator bound into inertia. The direct proof route passes through the completion of the height-one integer ring, residue maps for finite etale extensions, decomposition subgroups in integral closures, and the valuation-subgroup p-group/commutator lemmas.

The formal statement therefore supplies the field and residue data needed by the FVect step; it does not merely assume that a suitable p-extension exists without construction.

### 6.8.3 Point evaluation constructs the FVect layers

The representation-theoretic step takes the p-group with commutator bound and produces a one-dimensional submodule/quotient. A centralizer lemma identifies the commuting endomorphism field and the unique-map-on-a-generator principle. On the Hopf side, algebraic-closure-valued points and the point-vanishing ideal are used to construct the quotient Hopf algebra. The theorem wrappers establish stability of that ideal under comultiplication, counit and antipode, then quotient it to a Hopf algebra. A Hopf-kernel value map and convolution relation identify the resulting point action. The equivariant bialgebra-map theorem and lifted-map extensionality provide the FVectStructure, while the bijective-evaluation theorem identifies the Hopf-kernel points required by the inductive step.

This records the actual path from a finite field action on geometric points to the algebraic FVect structure, including the kernel quotient and tensor-evaluation separation lemmas.

### 6.8.4 Faithfully-flat base change and bijectivity descent

The FVect theorem produces a faithfully-flat extension of DVRs with a fraction field K₂ and a finite-field devissage datum for the scalar-extended Hopf algebra. The next theorem uses the devissage to prove bijectivity after base change. A separate faithfully-flat descent theorem returns bijectivity to the original map. A linear-map comparison lemma aligns the fraction-field base change with the additional DVR extension.

The finite-projective Hopf-kernel theorem is also pinned: it derives finite projectivity from a surjective Hopf map, a left integral, and canonical-map surjectivity. These are direct inputs to the Hopf-kernel surjectivity argument, not generic consequences of finite dimensionality.

### 6.8.5 Direct source closure and remaining boundary

This pass pins the immediate definitions and theorem/proof pairs beneath the FVect predicate, the faithful-flat/Galois extension, the p-group commutator condition, the representation subquotient, the point-character Hopf quotient, and the point-action FVect construction. It also pins the Henselian/adic and integral-closure wrappers used in the finite-etale Galois path.

The Raynaud Hopf-order comparison theorem is pinned at its outer interface, but the deeper greatest/least Hopf-order, Cartier-dual/predual, FVect profile/generator, and map/comap equality proof graph remains a separate open layer. The broader finite-flat Tate/Kummer prolongation and the valuative bridge from the finite-flat model to ExtN also remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.


## 6.9 Greatest and least Hopf orders, Cartier duality and FVect profiles

### 6.9.1 The greatest integral Hopf order

The greatest-order construction first bounds every finite Hopf order by the integral closure of the coefficient ring in the finite etale generic-fibre algebra. It then takes the supremum of a family of candidate orders. Finiteness is obtained from the finite integral-closure bound; closure under comultiplication, antipode and counit is proved separately for the generated supremum. The Noetherian greatest-element theorem then supplies a greatest Hopf order. The required finite-etale integral-closure and inclusion lemmas are pinned with their theorem wrappers and proof modules.

### 6.9.2 The least order via Cartier dual and predual

The least-order proof is not obtained by reversing an arbitrary inclusion. It constructs dual and predual Hopf orders using Cartier duality and the pairing between the Hopf algebra and its dual. A membership criterion states that an element belongs to the candidate order when every dual element pairs into the coefficient-ring range. This produces the least order after applying the already-constructed greatest-order result to the dual side. The Cartier-dual definition, dual-order and predual-order theorem/proof pairs, and the dual-evaluation membership criterion are now pinned.

### 6.9.3 FVect normal form and valuation profile

The FVect comparison theorem uses a normal-form generating family when the rank agrees with the cardinality of the finite field. A compatible profile records the cyclic-power data; the cyclic-power-relations presentation supplies its algebraic relations. Under the stated ramification bound, Raynaud's valuation-profile theorem forces the profile to vanish. The FVect action then restricts to the relevant Hopf order, and the Hopf-order rank theorem aligns the integral ranks.

The generator normal form, profile existence, cyclic-power presentation, Raynaud valuation-profile vanishing, action restriction and rank theorem are recorded as separate theorem/proof pairs, because each is an actual import consumed by the FVect Hopf-order comparison.

### 6.9.4 Map/comap comparison and equality of orders

The final comparison uses two directions of map equality under order inclusion, a theorem that mapping preserves Hopf-order structure, and the corresponding comap statement for the Hopf kernel. The least/greatest order results produce the comparison candidates; the dual pairing criterion gives the reverse containment. The FVect-specific theorem uses the action-compatible generator/profile normal form to identify the two orders. The Raynaud comparison proof then combines the Hopf-kernel comap, FVect order equality, map preservation and the equality criterion for Hopf orders.

All direct custom theorem imports in this greatest/least, dual/predual, FVect-profile and map/comap subgraph are now pinned. The underlying algebraic and Noetherian facts brought in through the broad Mathlib imports are not recursively audited here.

### 6.9.5 Remaining S5 boundary

The direct custom Hopf-order comparison chain is source-pinned through greatest/least orders, Cartier dual/predual, FVect profiles, Raynaud's valuation-profile result, and map/comap equality. The next independent acceptance gate is the Tate/Kummer construction of the finite-flat torsion model and its valuative passage to ExtN. The abq-fibre/reduction-surjectivity/degeneracy branch, the Chebotarev/Eisenstein support chain and the line-by-line Ribet Theorem 6.1 comparison also remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.10 Tate/Kummer finite-flat prolongation of p-torsion

### 6.10.1 The Kummer Hopf carrier over Z_p

For a unit u in Z_p and each j in Z/p, the carrier is the product of the root algebras defined by X^p - u^j. Each factor is a finite free Z_p-module. The distinguished root satisfies z_j^p = u^j; the counit evaluates the zero-index factor at 1. The comultiplication is defined componentwise using the carry factor u^{-floor((a+b)/p)} and the tensor-product root z_a ⊗ z_b. The proof set establishes coassociativity, multiplicativity, counit and antipode, then proves that evaluation at a compatible p-th root gives the full set of convolution characters.

The resulting Hopf algebra is finite, flat and cocommutative. When the norm of u is one and compatible primitive-root and p-th-root data are fixed, its convolution character group is identified with (Z/p × Z/p), with multiplication in the convolution monoid corresponding to addition in the parameter group. The solution also tracks the action of algebraic-closure automorphisms on the two coordinates.

### 6.10.2 Tate-curve p-torsion: the valuation-divisibility condition

The Tate-curve theorem assumes q ≠ 0, ‖q‖ < 1 in Q_p, and p divides the p-adic valuation of q. Under these hypotheses it constructs a finite-flat cocommutative Hopf algebra over Z_p together with an equivalence from its convolution characters to the p-torsion subgroup of the Tate curve over the algebraic closure of Q_p. The equivalence is additive and compatible with the Galois action.

The proof is split into p ≥ 5 and p < 5. For p ≥ 5, the route uses the primitive-root parametrization of Tate torsion and the Kummer Hopf carrier. For p < 5, the proof dispatches the two possible prime cases p=2 and p=3, using the completed algebraic-closure isometry, the Kummer Hopf construction and the corresponding elliptic-curve point/torsion lemmas. The top-level theorem is the case split; it does not conceal one uniform argument for all primes.

The Tate torsion parametrization dependencies are separately mapped: decomposition into root-of-unity and q directions, additivity, the cyclic second-coordinate identity, the q-power addition identity, Galois action, and bijectivity under base change to the algebraic closure.

### 6.10.3 Transfer to a peu-ramifiée Weierstrass model

The Weierstrass transfer theorem assumes a nonzero discriminant, p dividing the discriminant, p not dividing c4, a compatible p-adic valuation condition, and a Tate parameter q with the specified norm and c4 relation. It transports the Tate finite-flat p-torsion object through the sign-twisted additive equivalence to the p-torsion of the Weierstrass curve over the algebraic closure of Q_p.

The sign-twist subgraph is explicit. It constructs the linear equivalence over Z_p for odd p, proves the sign-twisted comultiplication and antipode identities, obtains the corresponding convolution equivalence and Galois compatibility, and then transfers the point/torsion equivalence through the variable change. The supporting variable-change and twist-parameter norm lemmas are source-pinned alongside the main theorem/proof pairs.

A second theorem transports the p-adic finite-flat Hopf algebra to the rational localization. It uses the previously pinned rational torsion Hopf algebra equivalence and the Hopf-order/base-change finite-flat theorem. This is the interface from the p-adic construction to the global arithmetic model.

### 6.10.4 Direct source closure and remaining boundary

This pass pins the Kummer carrier definitions, its Hopf structure and convolution-character classification; the p≥5 and p<5 Tate branches including p=2 and p=3; the Tate torsion parametrization and Galois/base-change lemmas; and the Weierstrass peu-ramifiée/sign-twist/rational-localization transfer.

The source closure here concerns the inspected direct custom theorem/proof imports. It does not assert that every underlying Mathlib analytic estimate, division-polynomial theorem or full Tate-curve library dependency has been recursively audited. The next independent S5 boundary is the Neron-extension ExtN argument: construction of the finite ptsN Hopf quotient, factorization through the valuative model, Galois stability and the finPts closure/assembly chain. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.11 NeronExtension ExtN, fixed-field descent and finite-point closure

### 6.11.1 The ExtN predicate and the finite-point subgroup

For a Neron extension F over the fixed-field valuation ring, `ptsN x` is the point obtained by base-changing the generic point `O.pts x` and composing with the prescribed open immersion into the Neron model. The predicate `ExtN F x` means that this point factors through the special valuation point `shPt A): there exists a section over `shPt A` whose restriction to the geometric generic point recovers `ptsN x`. The subgroup `finPts F m` is the additive closure of those m-torsion points satisfying this factorization property.

This separates the geometric extension property from its group closure: first prove ExtN for generators, then use the subgroup closure and the explicit `mem_finPts_iff` criterion.

### 6.11.2 The finite Hopf quotient and the finite morphism

The existing finite-model theorem constructs an auxiliary scheme X and a finite morphism over the place valuation ring, together with a morphism into the Neron extension whose geometric points include the subgroup V described by the finite-flat Hopf characters. Its direct proof imports are now source-pinned: complete orthogonal idempotents over the Henselian quotient, the counit condition, the Hopf quotient by the corresponding ideal, the Neron ptsN multiplication/specMap identity, the relative-group-law cocycle and inverse-multiplication lemmas, and the finite-point descent through inertia invariants.

The proof is deliberately stated with explicit inertia hypotheses: the inertia displacement of torsion points is required to land in the toric subgroup for p-coprime levels and in the finite subgroup for positive levels. These conditions are not suppressed by the Hopf-algebra construction.

### 6.11.3 From the finite model to an ExtN section

For a point obtained from V, the proof pulls the finite morphism back along `shPt A`. The pullback remains finite, hence universally closed. The geometric point gives a map from the spectrum of the algebraic closure of Q into this pullback, and its ring map factors through the valuation ring A. The universally-closed valuation-ring section theorem then produces a section over the place, which is composed with the Neron morphisms to witness ExtN.

The separate criterion `ExtN ↔ closure-intersection nonempty` expresses the same condition topologically. The forward direction uses specialization of the closed point along the section. The reverse direction uses that the fixed-field valuation ring is a Henselian DVR and applies the section-existence result for a point whose image specializes to the closed point. The closure-range section theorem and its Henselian idempotent/fixed-field prerequisites are already pinned.

### 6.11.4 Fixed-field descent and Galois stability

If x is inertia-invariant, the proof identifies the Galois action on the geometric point `ptsN x` with the action on the generic point under the map `shGenLift`. It then descends that point along the fixed field of the inertia subgroup, using the Neron-model property bundle to extend the resulting section. This gives a section over `shPt A` and therefore the required ExtN factorization.

The generic-fibre restriction of the open immersion is separately proved to be an isomorphism. Its proof uses the Neron open immersion, the fixed-field DVR, and surjectivity of the open-immersion map on algebraically closed generic-fibre points. That generic-fibre isomorphism is then the key input in the decomposition-group Galois-stability theorem: a twist of the generic-fibre section is transported across the isomorphism and descended to a morphism of Neron models.

The source pins in this pass cover the ExtN theorem wrapper, inertia-invariant ptsN descent, generic-fibre isomorphism and its geometric-point lemma, and the Galois-stability wrapper/proof pair.

### 6.11.5 FinPts assembly and precise remaining boundary

The existing `mem_finPts_iff` characterization identifies membership with torsion plus ExtN. The Hopf-specific inclusion theorem places the finite-flat Hopf-character subgroup inside `finPts` once ExtN is established for its elements. The separate `finPts_le_finPts` theorem transports the original place-level finite subgroup into the Neron-extension finite subgroup via the `ExtendsToPlace` witness. The direct theorem/proof imports for these inclusions are pinned; their solution modules were already present in the registry.

This pass closes the direct custom-source interfaces for the finite ptsN Hopf quotient, valuation-ring factorization, inertia fixed-field descent, ExtN Galois stability, and the finPts membership/assembly lemmas. It does not claim that all broad Mathlib scheme-theoretic foundations or the entire abq-fibre/reduction-surjectivity/degeneracy arguments are recursively audited. Those, together with Chebotarev/Eisenstein support and the full line-by-line Ribet Theorem 6.1 comparison, remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.12 The algebraic abq family on prime-to-p finite points

### 6.12.1 Construction from the two reduced point-class coordinates

For each positive level m with m coprime to p, the proof constructs an additive homomorphism
`abq m hm : O.finPts m → JZero N₀ × JZero N₀`.
A finite-point element supplies, through `mem_finPts_iff`, its torsion property and its extension section over the place. The two maps `clsHom` are defined by reducing that section to the special fibre and projecting to the two abq-fibre coordinates. Surjectivity of reduction on prime-to-p torsion is then used to lift each reduced class to a point of `JZero N₀`; the difference between the original reduced point and the chosen lift is killed by the reduction-injectivity lemma under the torsion hypothesis.

The proof packages the two lifts as a product homomorphism. Uniqueness of the place section for a fixed generic point gives compatibility when m divides m′, so the maps form a compatible family rather than unrelated level-by-level choices. The reduction formula for both coordinates is retained as an explicit hypothesis for the subsequent kernel, range and equivariance theorems.

The Neron data extension records toric and abelian ranks, the cardinalities of the toric and finite subgroups, and the Hecke lower-level torsion-detection property. The missing direct foundations for this data and its repartition interface are pinned in this pass, alongside the Hecke-input and toric-monodromy definitions used by the construction.

### 6.12.2 The kernel is exactly the toric subgroup

The forward direction starts with abq equal to zero. The two reduction formulae then imply that the two special-fibre coordinates vanish. Using the Henselian/residue-field description of the toric fibre and the character evaluation criterion, the point is shown to lie in the toric subgroup.

For the reverse direction, toric points are generated by the toric point characters. The proof uses the toric point description, its inclusion in finPts, the character evaluation formula and uniqueness of reduction lifts to show that each generator maps to zero; additivity extends this to the whole toric subgroup.

Thus the kernel statement is established as an equality of subgroups, not inferred only from cardinalities.

### 6.12.3 The image is the full m-torsion subgroup

The range theorem uses the kernel equality and cardinality calculations. The source proves
- `Nat.card (O.finPts m) = m^(toricRank + 4 * genus)`;
- `Nat.card (O.toricPts m) = m^toricRank`;
- the m-torsion cardinality of `JZero N₀ × JZero N₀` is `m^(4 * genus)`.

The genus exponent is normalized through the period-lattice rank and the function-field/genus comparison. Since the homomorphism has the toric subgroup as kernel and source/range groups are finite, the cardinality identity forces the image to be the complete m-torsion subgroup. This is the separate range theorem consumed by the final family constructor.

### 6.12.4 Decomposition-group and Hecke equivariance

For decomposition-group equivariance, the valuation ring and its fixed-field residue map are twisted by the chosen Galois element. The proof transports the extension section through this twist, compares the two reduced abq coordinates, and uses reduction injectivity on prime-to-p torsion to conclude equality before and after the group action.

For Hecke equivariance, the proof compares the reduction of the Hecke action on the source Jacobian with the corresponding Hecke action on each target coordinate. The central identity involves the pair of degeneracy pushforwards and the Frobenius specialization map. It is then reduced to the two coordinate equations and a finite-fixed-point/Frobenius argument. Consequently the final family constructor supplies:
- kernel equal to toricPts;
- image equal to the full m-torsion subgroup;
- compatibility for divisible prime-to-p levels;
- decomposition-group equivariance;
- Hecke-generator equivariance when the generator is prime to the level.

### 6.12.5 Exact pin scope and remaining imports

This pass pins four missing supporting definitions and the six theorem/proof pairs that construct and package the algebraic abq family. The inspected solution modules still import a substantial support tree for reduction surjectivity, torsion lifting, Henselian residue arguments, exact cardinalities, period-lattice/genus identities, Hecke operators, Frobenius fixed points and degeneracy pushforwards. Those helper theorem imports are not represented as complete merely because their consumer modules are pinned.

The geometric construction of the torus/abq special fibre, its kernel-pair and pullback-scheme-kernel identifications, and the proof that the special-fibre degeneracy map is flat and surjective are a separate acceptance gate. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.13 Direct reduction, torsion-cardinality and Hecke/Frobenius support for abq

### 6.13.1 Finite-point membership and reduction on prime-to-p levels

The abq construction consumes `mem_finPts_iff` to turn a point of the finite subgroup into its torsion and Neron-extension data. The geometric-point extensionality lemma supplies uniqueness of the reduced coordinate maps once their values agree on algebraically closed points. The reduction layer is separated into three statements: the good-place reduction inputs, surjectivity of reduction on prime-to-l torsion, and injectivity of reduction for a torsion point whose reduction vanishes. The underlying definitions for the mod-l reduction map, Frobenius trace, constant reduction, curve-over-field structure and regular prolongation are now pinned with the theorem/proof wrappers that consume them.

The toric reverse inclusion is supported by the positive-level toric-point description and the inclusion of toricPts into finPts. The finite-order monoid-algebra valuation lemma controls the character values. The residue-field characteristic and Henselian local-ring lemmas supply the local residue hypotheses. The relative-group-law torsion/reduction criterion handles the final point identity.

### 6.13.2 Exact cardinalities and the period-lattice/genus exponent

The range theorem's cardinality argument uses an exact count for finPts and an exact count for toricPts. The target cardinality comes from the torsion of the product of two JZero groups, computed by the period-lattice rank. The rank is then identified with twice the function-field genus.

The source layer is now pinned through:
- the finPts and toricPts cardinality wrappers/proofs;
- the torsion cardinality theorem from the period lattice;
- the period-lattice rank/genus identity;
- the complex/full modular-function-field comparison;
- the full/algebraic-closure function-field genus comparison.

The remaining theorem imports inside these proof modules include the finite scheme-kernel section count, special-fibre finiteness and flatness, period-lattice Hecke stability/basis, the genus formula and divisor/regular-prolongation lemmas. These remain the next recursive subgraph.

### 6.13.3 Decomposition-group, Hecke and Frobenius support

The group-action argument uses stability of finPts and toricPts under the decomposition-group action. The Hecke argument uses the two degeneracy pushforwards, the prime-level Hecke input construction, and commutation of Hecke generators with the Galois action. The finite-fixed-point argument is separated into:
1. choosing a Frobenius element at the place;
2. identifying the Frobenius specialization composite on JZero;
3. proving that its fixed-point set is finite;
4. converting finiteness of the fixed-point kernel into an integer annihilator.

The corresponding definitions for the arithmetic Galois action, period lattice, Hecke input set, toric descent, Frobenius mod-l action and place reduction are pinned. The theorem/proof wrappers directly consumed by the abq equivariance modules are also pinned. The deeper q-expansion, degeneracy-divisor and Frobenius fixed-point imports inside those proofs are deliberately left as an explicit next layer.

### 6.13.4 Direct closure boundary

This pass adds the 26 directly used theorem/proof pairs for finite-point membership, geometric-point extensionality, reduction surjectivity/injectivity, toric inclusion, residue/Henselian control, cardinality/genus comparison, group-action stability, Hecke decomposition and Frobenius fixed points. It also pins 30 supporting definitions directly imported by these helper modules.

This closes the immediate named theorem interfaces used by the algebraic abq family; it does not recursively close every theorem imported by these 26 solutions. The next layer consists of finite scheme-kernel section counts and flatness, period-lattice basis/Hecke stability, constant-reduction/good-place existence, q-expansion coefficient bounds, genus/divisor formulae, Hecke degeneracy divisor identities and Frobenius specialization lemmas. The separate geometric abqFibre/torus special-fibre/kernel-pair/flat-surjective-degeneracy construction remains open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.14 Geometric abq fibre, special-fibre torus and degeneracy map

### 6.14.1 Relative Picard and the torus in the special fibre

The geometric construction starts with the level-model package over the degeneration base and the relative Picard functor of the two glued smooth curves. The relative sub-Picard object is represented by an algebraic space, and the restriction-pair morphism identifies the torus as its closed subgroup kernel. A separate flat-surjectivity theorem for the restriction pair supplies the quotient geometry. The construction also records the supersingular node places and the rigidified relative Picard/base-change equivalences needed to compare the two fibres.

This is a geometric input to the abq family, not just a restatement of the algebraic kernel theorem: it supplies the actual torus fibre and the representing object in the special fibre.

### 6.14.2 The abq fibre and degeneracy morphism

The level-model theorem constructs the torus fibre, the two abq fibre maps and their pullback diagram. From the two maps it forms the degeneracy morphism on the pullback. The proof establishes that the pullback degeneracy morphism is flat and surjective. It does this using the reducedness of the pullback of the kernel, smoothness and geometric integrality of the Igusa fibre, finiteness of the supersingular place set, and the smooth-locus/connected-component properties of the level-model package.

The degeneracy map is tied to the arithmetic Hecke description: the special-fibre map is identified with the sum of the first degeneracy component and Frobenius pushforward on the norm module. Separate theorems classify the Frobenius homomorphism through norm-module base change and identify the Frobenius norm map with the pushforward-mod-l construction.

### 6.14.3 Pullback compatibility and scheme-kernel identifications

The fibre-map theorem shows that the abq morphism over the component base is the prescribed pullback of the relative Picard restriction map. It uses base-change compatibility of the second projection, the relative Picard restriction homomorphism and the corresponding level-model base-change identity.

The kernel-pair theorem identifies the abq fibre with the torus kernel pair; the next theorem identifies the pullback scheme kernel with the torus itself. These identifications are proved through geometric-point extensionality under flatness and the already-defined relative group-law kernel pair. They provide the geometric counterpart of the algebraic statement that the kernel of abq on finite points is toricPts.

The JHNeron branch has its own parallel kernel-pair and pullback-kernel results. Its additional descent theorem reduces the abq fibre over the residue field using Galois-twist uniqueness, reducedness after smoothness over the field, and separated/flat scheme-map extensionality. The two Neron variants are therefore recorded separately.

### 6.14.4 Direct pin scope and remaining helper imports

This pass pins 27 definitions for the level-model, relative Picard, torus, divisor, rigidification, semistable specialization, gluing, prolongation and kernel-pair structures, together with eight theorem/proof pairs for Picard representability, torus fibre/degen­eracy, pullback compatibility and JZero/JHNeron kernel/descent.

The theorem solutions still import a further set of Picard restriction/closed-immersion/flat-surjectivity theorems, supersingular-place existence/finiteness, Igusa smoothness/geometric integrality, reducedness and finite-flat norm-module lemmas, base-change identities and Frobenius-pushforward compatibility. Those recursive helper imports remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## 6.15 Recursive Picard, Igusa, norm-module and Frobenius helper interfaces

The geometric abq-fibre construction now has its immediate theorem/proof dependencies pinned for the reduced pullback kernel, Igusa smoothness and geometric integrality, supersingular-place finiteness, smooth-locus membership, glued specialization, finite-flat norm map, Frobenius norm-module classification, Frobenius pushforward comparison, degeneracy decomposition and Picard base-change restriction.

The reduced-kernel route is supported by the Picard representability/pullback interfaces and the dual-number/etale criteria. The Igusa route separates residue smoothness into its finite-chart and infinite-chart cases, then proves geometric integrality by the characteristic-zero and characteristic-p pullback cases. The level-model map uses Picard base-change composition and a norm-module classification; the Frobenius comparison identifies the norm homomorphism with Frobenius pushforward, after which the degeneracy morphism is expressed as the sum of its dictionary-defined Frobenius components.

The descent variant for the JH-Neron model uses uniqueness of pullback maps under Galois twists, reducedness of smooth schemes over a field, and equality of maps from special-point data under flatness/reducedness/separatedness. The definition of the modular unit used by the smooth-locus and connected-component argument is also pinned.

This pass adds 33 source pins: 16 theorem-wrapper/solution pairs and one supporting definition. The solution modules expose the next recursive boundary: Picard representability and transform identities, norm-module invertibility/tensor/pullback lemmas, Igusa chart properness/finite type and characteristic-specific integrality, supersingular divisor finiteness, finite-flat norm-map rank and local DVR statements, the dual-number/Ribet-matrix reducedness chain, and the Frobenius/decomposition identities. Those dependencies are not treated as proved by merely pinning their consumers. S5 remains PARTIALLY_SOURCE_AUDITED.

## 6.16 Recursive Picard transforms, norm-module identities and curve-change/Frobenius support

This pass follows selected proof imports beneath the geometric abq-fibre and Frobenius/degeneracy modules. It is a source-body audit of the Picard and norm-module chain, not a claim that the entire S5 graph is closed.

### 6.16.1 Representability and transform maps

The represented relative Picard construction supplies the transform map by applying the rigidified-line-bundle transform to the representing object. The solution for `RelPicard.RepresentsRelSubPic.existsUnique_hom_of_transform` constructs the induced morphism and proves uniqueness from the classification property. The companion `comp_mul_eq_mul_comp_of_transform` proof identifies the map after composing with the represented group multiplication; it is not inferred from the theorem name alone.

### 6.16.2 Invertibility of the norm module

The norm-module line-bundle argument factors through finite-flat pushforward. The inspected proof modules establish local freeness of the pushforward from local triviality over the finite preimage, pass to an invertible determinant, and use the local trivialization criterion for invertible modules. The dual/tensor and evaluation-to-unit lemmas provide the inverse and evaluation data needed by the rigidified Picard construction.

The finite-flat rank-one path is separate: the two-affine-cover section argument reduces the module to a finite projective module, uses the local rank-one condition, and identifies its base-change rank. These are actual supporting proof bodies for the norm-module wrappers, not additional assertions about arbitrary finite morphisms.

### 6.16.3 Pullback, unit and tensor identities

The pullback compatibility proof compares the determinant of the pushed-forward module with the pushforward after base change. Its solution uses the determinant-pullback isomorphism, invertibility of duals, local freeness of finite-flat pushforward and the affine base-change isomorphism under the stated local-triviality hypothesis.

The unit and tensor identities are proved separately. The unit proof combines local freeness/determinant data with the evaluation isomorphism. The tensor proof reduces to local frames and the internal-Hom evaluation map, then passes through the sheafified tensor/exterior-power construction. Thus the unit and tensor formulas are not treated as definitional simplifications.

### 6.16.4 Curve change and relative Picard group law

The curve-change argument uses the explicit base-change pullback square and the fibrewise algebraic-equivalence-to-zero condition for an invertible norm module. The rank compatibility of pullback maps supplies the finite-flat comparison needed by this step. The relative Picard restriction proof constructs the base-change naturality square on rigidified line bundles; the relative group-law base-change theorem then identifies the group law by uniqueness of the represented structure.

The pointwise multiplication and classified-rigidification modules express the norm of a point divisor through the corresponding rigidified line bundle and use the norm-module unit/tensor/dual identities. The valuation-place evaluation algebra is one of the support definitions consumed by the Frobenius-place route.

### 6.16.5 Norm homomorphism and Frobenius boundary

The inspected `baseChange_normHom_eq_restrict_mul_frob_restrict_points` solution combines norm-module pullback, invertibility and rigidification with the characteristic-`p` Igusa-integrality input and the closed-immersion/reducedness map criterion. It is the bridge from the level-model norm homomorphism to the restriction–Frobenius–restriction expression used by the degeneracy decomposition. The exact Frobenius pushforward comparison remains a distinct theorem edge; this pass does not claim its whole transitive dependency graph complete.

This pass adds **37 file-level pins** at the immutable upstream revision: three supporting definitions and 17 theorem-wrapper/solution pairs. The new paths are recorded in the S5 machine-readable `source_paths` and the pinned-source index. Together with the earlier frame-kit/Cech pass, these pins make the Picard/norm-module route substantially more explicit, but they do not close every import beneath its solutions.

### Remaining imports beneath this pass

Still open are the deeper sheafification-adjunction, frame-dual/frame-norm and norm-product identities; pullback-local-section and affine-cover H0/base-change criteria; and the Mumford finite/flat K0 and kernel/cokernel base-change lemmas. The separate S5 branches still needing proof-body work include Igusa chart properness/finite type and chart gluing, characteristic-specific integrality, supersingular-divisor finiteness, finite-flat norm-map rank and local DVR criteria, dual-number/Ribet-matrix reducedness, and the deeper Frobenius/decomposition imports. The both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case and Chebotarev/Eisenstein/Ribet comparison also remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## 6.17 Sheaf/module frame kits, norm-module tensors and two-chart Cech support

This pass pins the direct source interfaces used by the norm-module frame-kit construction and its two-chart Cech support. The 50 theorem-wrapper/solution pairs cover Picard/norm-module base change; pullback, tensor, dual and determinant rules for invertible modules; internal-Hom evaluation and frame existence; locally-free rank and basis; basic-open localisation; finite/projective sections on locally trivial covers; tilde-Gamma and base-change comparison; the Mumford two-chart projective kernel; and the presheaf monoidal/sheaf properties used by these constructions.

The 19 definitions pin the data layer beneath these proofs: internal-Hom and pullback monoidal structures; module tensor powers (including the V2 structure), sections and ihom sections; determinant/exterior-power carriers; locally-free rank; pullback-local sections; base-change homomorphisms; tilde and pushforward/restriction modules; two-chart Cech sections and complexes; Mumford truncation; and the V2 sheaf monoidal structure. Existing pins for the ordinary SheafOfModules.Monoidal, TwoAffineOpenCover, ModulesNormModule, and related Picard/Neron carriers are reused rather than duplicated.

The frame-kit proof path now has explicit wrappers for the local frame condition, tensor-section evaluation, determinant pullback, exterior-power identities, locally-free pushforward and the rank-one stalk criterion. The Cech path has explicit wrappers for the Mumford two-chart projective kernel and the presheaf/tilde-Gamma localisation criteria. The presheaf path includes the internal-Hom sheaf property and the monoidal inverse-image comparison.

### Remaining nested imports

The solution modules still import a further theorem layer that is not included in this pass. The norm-module frame-kit path still needs the sheafification-adjunction/frame-dual/frame-norm identities, pullback-local-section compatibility and the norm-product identity. The affine-module base-change path still needs the two-affine-cover flat-section and H0 comparison lemmas, locally-trivial section base change, tilde-pullback top-unit compatibility, and the pullback criteria for base-change homomorphisms. The Mumford Cech path still needs the finite-K0, flat-K0 and kernel/cokernel base-change wrappers. These are explicit next tasks, not assumed consequences of the pinned consumer modules. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.18 Igusa properness, two-chart finite type and residue-field regularity

This pass follows the proof bodies underlying the Igusa-to-level-model morphism and the two affine chart algebras at the immutable upstream revision. The result is a source audit of the selected theorem/proof modules and their immediate chart-local support, not a claim that every transitive import has been audited or replayed.

### 6.18.1 Properness is the valuative criterion on the two charts

The proof of `isProper_igusaTo` is not just a declaration wrapper. Its existence argument separates the closed point of a valuation spectrum according to whether it lies in the finite chart image or the infinite chart image. In each branch it lifts through the corresponding open immersion. When the generic point is represented through the two charts, the maps are glued using the overlap relation between the finite coordinate `jChartFin` and the inverse coordinate `jInvChartInf`; the product relation forces the two chart lifts to agree on the generic point. A separate uniqueness proof handles the four possible combinations of finite-chart and infinite-chart membership at the closed point, using the impossibility of a cross-chart lift when the relevant range conditions conflict. The final theorem applies `IsProper.of_valuativeCriterion` to the existence and uniqueness pair.

The theorem has finite-type typeclass hypotheses for both `chartAlgFin` and `chartAlgInf`; the next subsection supplies those finite-type instances rather than treating them as implicit consequences of properness.

### 6.18.2 Finite type of both chart algebras

The proof sets the base to the localized coefficient ring `ratLocalizedAt ℓ` and the ambient field to the full modular function field. It proves `jFull` transcendental from the already established `jq` transcendence by mapping a hypothetical polynomial relation into Laurent series. The inverse coordinate generates the same intermediate field as `jFull`, so the same finite-dimensionality input applies to both charts.

For a transcendental generator `s`, the proof identifies the polynomial subalgebra generated over the localized coefficient ring with a polynomial ring by injectivity of evaluation. That subalgebra is finitely generated; the chart algebra is an integral closure in a finite-dimensional separable field extension, hence finite as a module over the polynomial subalgebra. The composition gives finite type for the finite and inverse charts. The inspected body explicitly uses the fraction-ring and PID structure of the localized coefficient ring and the finite-dimensionality of the modular function field over the `jFull` intermediate field.

### 6.18.3 Regular local rings on the finite and infinite charts

The two chart proofs are parallel, not one theorem reused by a definitional rewrite. Each chooses a valuation subring of an algebraic closure of `ℚ` lying over `ℓ`, identifies the residue characteristic and algebraic closedness, and constructs the residue-field map from the residue field of that valuation ring into the target algebraically closed field. The chart-ring equivalence then identifies the tensor product of the residue field with the finite chart algebra (respectively inverse chart algebra) with the corresponding curve-model chart ring.

The chart-ring side supplies a domain and an integrally closed ring. The localization-at-maximal-ideal dimension calculation gives Krull dimension one; the one-dimensional integrally-closed local criterion then yields a regular local ring. Finally, cancellation of the residue-field base change and the algebraically-closed residue-field localization theorem transfer regularity to the requested localizations over the original target field.

### 6.18.4 Relative smoothness and the integrality branches

The finite and infinite chart residue theorems establish `SmoothOfRelativeDimension 1` on the respective chart opens from the chart-local regularity result and finite type. The combined proof uses the two-chart cover to obtain relative smoothness on the full Igusa scheme.

The source layer also includes the characteristic-zero integrality route and the geometrically-connected pullback route, together with the separate `not_dvd` characteristic-`p` domain-tensor branch. The characteristic-zero solution combines smoothness, geometric connectedness, non-emptiness and finite type; the characteristic-`p` non-divisibility branch uses the tensor-product domain criterion for the two chart algebras. These are pinned interfaces and inspected proof bodies; their own transitive supporting theorems are not all closed by this pass.

This pass adds **46 file-level pins**, comprising 23 theorem-wrapper/solution pairs: the finite/infinite chart regular-locality results, the two residue-chart smoothness results, their combined two-chart smoothness theorem, characteristic-zero integrality and geometric-connectedness branches, the `j` transcendence and function-field finite-dimensionality inputs, valuation/residue-field lemmas, chart-local Krull-dimension lemmas, residue-field chart-ring equivalence, and the algebraic-geometric regular-local criterion. The source pins all refer to the same immutable upstream revision.

### Remaining transitive imports below this layer

Still open are the chart-algebra integral-closedness proofs and the `Subalgebra` tensor/Krull-dimension criterion; the localization/PID and irreducibility support below those arguments; the valuation-subring root-lifting and integral-multiple lemmas; the smooth-stalk/regular-local and cotangent-space criteria; the connected Cech overlap and chart-membership algebra lemmas; the chart-ring algebra-equivalence, cusp-chart and modular-function-field residue comparison; and the characteristic-specific smooth descent/integrality chain. Supersingular-place divisor finiteness, finite-flat norm-map rank/DVR, dual-number/Ribet-matrix reducedness and deeper Frobenius/decomposition imports remain separate open branches. The both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case and Chebotarev/Eisenstein/Ribet comparison also remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## 6.19 Chart normality and dimension-one fibre criteria

This pass closes the directly imported custom theorem layer beneath the two Igusa chart-local regularity proofs. It is a source-body audit at the same immutable upstream revision; it does not claim to re-prove Mathlib's general commutative-algebra foundations.

### 6.19.1 Integral closedness of the two chart algebras

The finite- and inverse-chart proofs share one argument, with the chart generator set specialized separately. Let `R` be the polynomial subalgebra `Algebra.adjoin ℤℓ S` and let `A` be the corresponding chart algebra inside the full modular-function field `F`. The proof first establishes `R ≤ A`, then regards `A` as an `R)-algebra. The chart definition gives integrality of every element of `A` over `R`; the scalar tower transfers that integrality to the chosen embedding in `F`. The subtype embedding `A → F` is injective, hence the scalar action is faithful. If an element of `F` is integral over `A`, transitivity of integrality makes it integral over `R), and the defining integral-closure property of the chart algebra places it back in `A`. Thus `A` is integrally closed in `F), and the fraction-field criterion turns this into `IsIntegrallyClosed A`.

The finite and inverse charts use the same proof body but distinct generator sets; both theorem/solution pairs are now pinned. The argument does not assume the chart algebra itself is a polynomial ring.

### 6.19.2 The one-dimensional fibre calculation

The imported `Subalgebra.ringKrullDim_localization_tensor_eq_one_of_irreducible` theorem reduces the problem to a polynomial subalgebra `R ≃ₐ[Λ] Λ[X]) contained in the chart algebra `A), with `A) integral and finite over `Λ[X]). Modulo an irreducible element `p` of the one-dimensional PID base, the coefficient quotient is a field and the polynomial quotient identifies with `k[X]). The tensor/base-change equivalence rewrites the target fibre as a finite algebra over that polynomial ring.

The proof of the dimension statement makes the fibre module torsion-free over the polynomial ring: if a nonzero polynomial kills a class, it lifts through the coefficient quotient, and the normal-domain divisibility lemma forces the representative into the ideal generated by `p`. Since the fibre module is finite and torsion-free over the PID `k[X]), it is free, hence flat. The polynomial ring is a PID but not a field. The flat finite-algebra dimension lemma then gives height exactly one for every maximal ideal, and the localization identity converts that height into Krull dimension one.

### 6.19.3 Why the divisibility lemma uses associated primes

The normal-domain divisibility proof is not a cancellation shortcut. Assuming the class of `a` is nonzero modulo the principal ideal generated by the image of `p), Noetherianity supplies an associated prime of the quotient annihilating that class. In the integrally closed domain, that associated prime has height one (via the discrete-valuation-ring localization criterion). Its contraction to the base has the same height under the integral extension. Since it contains `p`, and `(p)` is prime of height one, the contraction must equal `(p)`. The annihilator-colon identity then forces `a` into the principal ideal, contradicting the assumption. This supplies exactly the torsion-free step used above.

### 6.19.4 Direct custom dependency closure and boundary

This pass adds **22 file-level pins**, eleven theorem-wrapper/solution pairs: normality of the finite and inverse chart algebras; the faithful fraction-field criterion; the Subalgebra dimension reduction; the integrally-closed dimension-one fibre theorem; quotient/base-change equivalence; flat finite algebra over a non-field PID; the principal-ideal divisibility lemma; height preservation under integral extension; and the regular-local/DVR criteria used by the chart-local proof. The associated-prime height and associated-prime DVR-localization theorem pairs were already pinned in earlier S5 passes and are reused rather than duplicated.

The inspected custom import chain now closes at these pinned theorem/solution sources. General Mathlib foundations are outside this repository's file-pin graph. Remaining geometric obligations are the connected Cech overlap and chart-membership algebra, residue chart-ring equivalence/cusp-chart comparison, characteristic-specific geometric integrality and smooth descent, supersingular-place divisor finiteness, finite-flat norm-map rank/DVR, dual-number/Ribet-matrix reducedness and deeper Frobenius/decomposition. The both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case and Chebotarev/Eisenstein/Ribet comparison remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## 6.20 Connected Cech lifting and residue-chart algebra equivalence

This pass follows the proof bodies at the immutable upstream revision for the connectedness route and the two residue-field chart-ring equivalences. The theorem/proof pairs at these interfaces are now pinned, together with their immediate Cech, finite-quotient, coefficient-constant and nonempty-section helpers. Several transitive imports beneath the chart-model construction remain explicitly open.

### 6.20.1 Two-chart Cech lifting

The generic `TwoChartCech.Cover` lemma works with the two chart rings (A_0,A_1), their overlap (A_{01}), and the Cech difference map. It first lifts an idempotent modulo ((p)) to an element whose idempotent defect is divisible by (p^m), using that the kernel of the quotient map modulo (p^m) is nilpotent. If two such approximate idempotents agree modulo (p), their difference is nilpotent in the quotient and the idempotent-separation lemma upgrades their difference to ((p^m)). The Cech difference is then represented by a class in (H^1). The hypothesis that (p^{n+1}x=0) implies (p^n x=0) supplies a correction on the two charts; after adding (p) times that correction, the restrictions agree exactly while preserving the original congruences.

The Igusa connectedness proof applies this mechanism to the finite and inverse chart cover. Its source body separates the residue-characteristic and characteristic-zero cases: the positive-characteristic branch passes through the coefficient/Witt-vector construction and uses the Cech (H^1)-torsion stability; the characteristic-zero branch first obtains connectedness over a coefficient field and then descends along the relevant surjective field map. The Cech source is therefore a substantive idempotent-gluing argument, not merely an invocation of a generic connectedness theorem.

### 6.20.2 Finite quotient of the middle chart

The `moduleFinite_chartAlgMid_quotient_range_inclFin_sup_range_inclInf` proof starts from finite type of the finite chart algebra over the localized coefficient ring. It obtains a finite generating set, replaces it by a finite set of elements integral over the polynomial subalgebra generated by (j), and uses finite generation of the resulting integral algebra. The middle chart is a localization of each chart after inverting its distinguished coordinate. For each finite generator, a power of the inverse-chart coordinate moves it into the inverse chart; finitely many such powers generate a finite set (G). A localization calculation then shows every middle-chart element lies in the sum of the two chart ranges and the span of (G), so the quotient by the sum of the ranges is finitely generated.

### 6.20.3 Elements common to both charts are constants

The `exists_eq_algebraMap_of_mem_chartAlgFin_of_mem_chartAlgInf` proof places an element belonging to both charts inside every valuation subring of the full modular-function field that contains the localized coefficient ring. A valuation subring contains either (j) or (j^{-1}), so membership in the finite or inverse chart gives the required integrality in each case. Intersecting all such valuation subrings identifies the element as integral over the localized coefficient ring. Its Laurent-series image is therefore algebraic over (mathbb Q); the pinned Laurent-series lemma proves that an algebraic Laurent series over a field is constant. The constant coefficient is integral over the localized coefficient ring, and integral closedness of that DVR in its fraction field puts the constant back in (mathbb Z_ell). This is the algebraic overlap identity used by the Cech connectedness proof.

### 6.20.4 Residue-field chart-ring equivalence

The chart-ring equivalence proof constructs separate finite-chart and inverse-chart maps. The finite-chart map is assembled from the algebraically closed residue-field tensor map, an integral cusp fibre-model chart, the coefficient-span bound for the chart ring, and the comparison between the full and residue-field modular function fields. The inverse-chart map repeats the construction with (j^{-1}), using the corresponding inverse-coordinate span and the inverse image of the cusp parameter. The two assembled maps are shown to be injective and onto the relevant chart rings, yielding the required algebra equivalences. The proof uses the cusp-chart and chart-span statements as genuine inputs; it does not identify the residue-field tensor with the chart ring by definitional reduction.

The nonempty scheme-map lemma supplies the base section by taking the cusp algebra homomorphism into the inverse chart and composing with its open immersion; the algebra-map compatibility proves that the resulting scheme morphism lies over the identity on the base. This gives the nonemptiness input used by the connectedness and characteristic-zero integrality route.

This pass adds **22 file-level pins**, eleven theorem-wrapper/solution pairs: the Igusa connectedness theorem, its two-chart Cech idempotent-lifting lemma, the common-chart algebraMap identity, finite generation of the middle-chart quotient, the nonempty scheme section and its cusp-algebra homomorphism, the Laurent-series algebraic-constant lemma, and the four chart-ring-equivalence support interfaces (injective tensor map, cusp fibre-model chart, residue-field function-field comparison, and chart-span bound).

### Remaining transitive imports below these interfaces

Still open are the theorem layer beneath the algebraically-closed tensor injectivity proof (separable tensor fields, valuation-comap DVR, directed-union integral closure and characteristic-specific chart tensor normality); the cusp fibre-model chart construction (integral lifts of (j,j^{-1}), modular-polynomial data/degree and minimal-polynomial bounds, coefficient integrality and Laurent base change); and the residue-field coefficient-reduction identity. The Cech route also retains its upstream (H^1)-torsion-stability and chart-overlap support. These are the next concrete proof-body targets. Supersingular-place divisor finiteness, finite-flat norm-map rank/DVR, dual-number/Ribet-matrix reducedness, deeper Frobenius/decomposition, the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case and Chebotarev/Eisenstein/Ribet comparison remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## 6.21 Special-fibre separability and reduced tensor products

This pass follows the proof bodies that establish reducedness of both finite and inverse Igusa chart tensor products, including the modular-polynomial data and separability inputs. It pins the direct theorem/solution interfaces and the selected modular-polynomial relation helpers at the immutable upstream revision. The remaining coefficient-expansion and function-field internals are recorded as open dependencies.

### 6.21.1 From modular-polynomial data to a separable relation

The `ModularPolynomialData.separable_map_ratFunc_of_not_dvd` route first proves separability after mapping the coset two-variable polynomial into the rational-function field. The characteristic-zero input is tied to the polynomial whose roots are the primitive-coset transforms; its degree/cardinality comparison uses the Dedekind-(psi) count of primitive coset representatives. The separate root-characterization theorem identifies the modular-polynomial specialization with that coset polynomial, and the complex q-expansion argument supplies a primitive root among the conjugates. The result is then transported to the localized rational-function coefficient ring.

The `natCast_ne_zero` specialization is the residue-characteristic step: the condition that (ell) does not divide the level makes the relevant natural-number coefficient nonzero in the residue field. This is the point where characteristic-(ell) separability is obtained; it is not inferred merely from a name-level claim that separability is preserved under arbitrary reduction.

### 6.21.2 Building the polynomial relation and clearing denominators

The nonempty modular-polynomial-data theorem is supported by the finite-dimensionality of the extension generated by (j_{q^N}), injectivity of evaluation at the chosen transcendental generator, and a monic polynomial relation. The proof constructs the polynomial data from that finite-dimensional relation and the primitive-coset indexing.

The `exists_mul_mem_adjoin_jFull_jqN` helper uses the function-field-generation and full-field equality interfaces to clear denominators: a nonzero multiplier puts the relevant modular-function-field element inside the algebra generated by (j_{mathrm{Full}}) and (j_{q^N}). This is the denominator-clearing input used by the finite/inverse chart reducedness proofs. The large `finrank_adjoin_jqN_eq_dedekindPsi` and `functionFieldGeneration` source bodies are now pinned, but their internal modular-polynomial, minimal-polynomial and q-expansion dependencies are not claimed complete.

### 6.21.3 Reducedness of the special fibre

For each chart separately, the proof chooses a DVR over the coefficient localization and an integral element (alpha) whose minimal polynomial divides the modular-polynomial relation. The squarefree-map lemma transports squarefreeness of the modular polynomial to the image of the minimal polynomial. The DVR adjoin-root theorem identifies the quotient of (O[alpha]) by the uniformizer with a polynomial quotient over the residue field and obtains reducedness from the squarefree polynomial.

The chart algebra is embedded into this adjoin-root algebra by the denominator-clearing multiplier and the injective quotient comparison. The generic normality lemma uses the reduced special fibre and the fact that inverting the uniformizer recovers the fraction field: reducedness of the fibre gives integral closedness in the localization, which is then transferred to the chart tensor product. The finite and inverse charts have parallel but distinct proof bodies and both are pinned.

### 6.21.4 The source boundary

This pass records **31 theorem-wrapper/solution pairs and two supporting definitions**. It includes the two chart reducedness results; the Subalgebra separability and generic reduced-fibre tensor criteria; squarefree minimal-polynomial and DVR adjoin-root criteria; quotient injectivity and localization transfer; modular-polynomial separability and nonempty-data construction; denominator clearing; the finite-rank/evaluation/function-field interfaces; and the six coset-root/separability/q-expansion inputs with their five immediate q-expansion/irreducibility helpers.

Still open beneath these pinned interfaces are the deeper q-expansion coefficient uniqueness and Hecke-operator lemmas, PhiGen coefficient/irreducibility/evaluation modules, internal imports of the long finite-rank and function-field-generation proofs, and further modular-polynomial minimal-polynomial/coefficient-integrality and residue-field base-change results. General Mathlib tensor/DVR infrastructure is outside this repository's custom source-pin graph. Supersingular-place divisor finiteness, finite-flat norm-map rank/DVR, dual-number/Ribet-matrix reducedness, deeper Frobenius/decomposition, the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case and Chebotarev/Eisenstein/Ribet comparison remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## 6.22 q-expansion, Hecke, PhiGen descent and modular-function-field generation

This pass follows the proof bodies from the analytic q-expansion of the modular generators through the Hecke-coset polynomial, cyclotomic coefficient descent, splitting/irreducibility, relative-rank formulas and the squarefree function-field generation step. The sources are pinned at the immutable upstream revision; the claims below are about inspected Lean proof bodies and their direct custom imports, not a local rebuild of the external project.

### 6.22.1 Analytic q-expansion and Hecke coefficient identities

The discriminant q-expansion is derived from the convergent infinite product: the proof establishes multipliability of the factors, identifies finite truncation coefficients, and passes to the locally uniform limit. The companion coefficient identity maps this product to the Dedekind-eta-unit expression. The Eisenstein-series proof supplies the E4 q-expansion. Together they establish the q-expansion of the numerator E4 cubed divided by the discriminant, which is the j-generator used by the later algebraic arguments.

The `HasSum` chain is not treated as a single black box. It separates power-series multiplication, Laurent-series convolution, the diagonal Hecke transform, the Hecke matrix transform and the `jNum`/`j` expansions. The two Hecke transforms express the relevant q-expansions after slash action as root-of-unity twists. The coefficient-uniqueness theorem then uses slash invariance to force all nonconstant nonnegative coefficients of the residual holomorphic series to vanish.

### 6.22.2 From slash-invariant q-series to the polynomial ring Q[j]

The proof first bounds the pole order of a Laurent series by choosing a finite truncation of its negative powers. It subtracts a polynomial in `j` whose q-expansion cancels that principal part, using the holomorphic-at-infinity subtraction theorem. The residual q-series is slash-invariant because j is modular invariant. The coefficient-vanishing lemma removes every positive coefficient, leaving only a constant. Hence the original Laurent series belongs to the algebra generated by j. This is the algebraic bridge used by the PhiGen coefficient construction.

The supporting `E4^3 / Delta` slash-invariance proof is an explicit modular transformation calculation for the Eisenstein series and discriminant; it is the invariance input in the subtraction argument.

### 6.22.3 Cyclotomic PhiGen descent and integral coefficients

For a prime level, the Hecke-coset polynomial has one factor from the diagonal Hecke matrix and one factor for each ordinary Hecke matrix. The proof attaches a `RealL` q-series representation to each conjugate factor. The q-expansion/Hecke identities identify the coefficient of the product with the corresponding analytic coefficient at the transformed upper-half-plane points.

The cyclotomic roots are represented by explicit twisted q-series. A Galois automorphism permutes the primitive roots of unity, so it permutes the conjugate factors. Each coefficient is therefore fixed by the Galois group; the fixed-field lemma descends it to the rational coefficient field. The q-expansion support condition then contracts the descended series through the q-expansion map. Pole-order bounds, leading-coefficient and vanishing-tail lemmas identify the finite polynomial coefficient range. Integral-closure and rational-root arguments give integer coefficients, and `evalAtJ` injectivity identifies the resulting polynomial relation uniquely.

### 6.22.4 Splitting, transitive q-twist action and irreducibility

The `TS` series encode the conjugates as q-expansions with explicit exponent and root-of-unity data. The prime-level splitting proof identifies the polynomial image with the product over all conjugate roots. The distinctness lemma proves that the root multiset has no repetitions for a primitive root. The slot-splitting theorem transports this root identity to the required q-expansion slots.

The generic transitive-ring-automorphism lemma states the irreducibility criterion: a monic polynomial that splits, has a distinct root orbit cyclically permuted by an automorphism fixing the base field, and has one root outside the base-field image is irreducible. The prime-degree `jqN` proof instantiates this with the cyclotomic q-twist; its roots have cardinality p+1. The successor p-power proof constructs a cyclic orbit of length p and obtains the corresponding minimal-polynomial degree. Both conclusions use the explicit root product and nonmembership hypotheses, not a degree assertion inferred from the declaration name.

### 6.22.5 Modular-polynomial uniqueness and squarefree function-field generation

The modular-polynomial-data uniqueness proof identifies the transpose polynomial with the minimal polynomial using `evalAtJ` injectivity, the degree formula and Dedekind-psi. The prime-power layer then combines the prime-degree and successor-degree results to calculate each relative rank. For squarefree levels, the proof decomposes the full modular function field as an adjunction over the prime-factor generators, computes each relative rank, and uses multiplicativity of Dedekind-psi together with its prime and prime-power formulas. The full field-generation equivalence and the function-field-to-adjoin identity are recorded as separate theorem/proof pairs.

The two polynomial range lemmas used by the induction are also pinned: one descends an element when two polynomial equations share a uniquely characterized common root; the other descends a constant value from sufficiently many distinct roots. These are explicit coefficient-field descent steps in the full-field and prime-nonmembership proofs.

This pass adds **128 source pins**: 63 new theorem-wrapper/solution pairs plus the two supporting definitions for PhiGen and the Hecke operators. Two theorem/proof pairs (`exists_phiIrreducible_evalSymm` and `functionFieldGeneration_iff_full_eq`) were already present in the registry and are reused without duplicate entries. Together with sections 6.20–6.21, this closes the selected direct custom theorem-import layer for q-expansion/Hecke, PhiGen descent and irreducibility, `jqN` relative degrees, modular-polynomial uniqueness, and squarefree function-field generation.

### Remaining S5 boundary

The pin graph is not the full transitive Mathlib graph, and the external project has not been replayed locally here. The still-open S5 branches are the third-level sheafification/frame/norm-product, affine-cover H0/base-change and finite/flat K0 dependencies; supersingular-place divisor finiteness; finite-flat norm-map rank and local DVR criteria; dual-number/Ribet-matrix reducedness; deeper Frobenius/decomposition; and the geometric abq-fibre/reduction-surjectivity/degeneracy case when both pushforwards vanish. The prime-selection/Chebotarev, Eisenstein-component and Ribet-theorem comparison also remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## 6.23 Sheafification, frame-dual/norm, norm multiplicativity and Mumford Cech base change

This pass follows the third-level frame-kit and two-chart Cech/K0 dependencies at the immutable upstream revision. It records the selected theorem wrappers, proof modules and their immediate custom theorem imports; it does not claim a local replay of the external Lean project or closure of every transitive Mathlib dependency.

### 6.23.1 Sheafification and determinant frames

The frame construction is made explicit at the sheafification boundary. The sheafification-adjunction theorem shows that a local frame of a module induces the corresponding frame on the determinant/exterior-power sheaf. The companion exterior-power map identity identifies the image of the multi-section under the exterior-power map with the determinant scalar times the unit section. The dual-frame equality is then proved through the internal-Hom evaluation map: a candidate dual section is uniquely determined by its evaluation on the frame, and the local frame equivalence supplies the required inverse. These are separate proof steps rather than definitional rewrites.

### 6.23.2 Pullback-local-section compatibility

The pullback-local-section solution expands the construction for an open immersion through the restriction adjunction unit and the restriction/pullback isomorphism. The composition theorem compares the two iterated pullback sections with the section for the composite morphism by conjugating the pullback-pushforward adjunction units. The frame-preservation theorem then transports the frame criterion through restriction and the pullback monoidal unit. The unit comparison itself is proved from the presheaf pullback monoidal structure, the sheafified tensor map and the internal-Hom/tensor-section evaluation identities. Thus the frame statement is valid for the stated open/locally trivial context and is not used as a general claim for arbitrary pullbacks.

### 6.23.3 Norm-section multiplication and norm-module frames

The finite norm-section theorem constructs the norm map locally from the function-field norm at the generic point. It proves the generic-point map under the finite/surjective or flat hypotheses, compares germs with the field norm on affine opens, and glues the local norm sections using the pushout/pullback square. The germ-level norm is multiplicative, and the final uniqueness argument identifies the glued section with the required norm. The proof uses integral closedness of the target affine section rings; it is not asserting norm multiplicativity for arbitrary non-finite morphisms.

The norm-module frame theorem constructs wedge sections from a local basis of the pushforward, passes through the determinant/exterior-power frame and its dual, and compares the restriction of the resulting norm-module section on the two affine charts. The displayed map identity reduces to the multiplicativity/scalar formula for the norm and the dual-frame evaluation. The companion “for all maps” version packages the local equality over the chosen cover. These are the direct bridge from the frame kit to the rigidified norm-module tensor construction.

### 6.23.4 Two-affine-cover H0/H1 base change

For a locally trivial module on the two-affine cover, the proof first obtains base-change linear equivalences for sections on the two opens and on their overlap. It then builds the product map on the three section modules and proves compatibility with the Cech difference map. The Cech H0 module is identified with the kernel of that difference map and H1 with its cokernel. Flatness of the field extension preserves the relevant exactness; the finite-rank theorem for kernels gives equality of H0 dimensions, while faithful flatness gives the equivalence of the H1-subquotient being subsingleton. The Cech-specific theorem is therefore a concrete kernel/cokernel argument.

### 6.23.5 Mumford finite/flat K0 and truncation

The Mumford truncation package represents K0 as the kernel of the auxiliary map dK on a product module. The finite-K0 proof identifies the kernel with the original differential kernel and controls the quotient by the range through the image of dK; finite generation follows from the finite kernel and finite cokernel assumptions. The flat-K0 proof realizes K0 as the kernel of a surjective map from a product of flat modules, using the equational criterion for flatness. Combining finite generation, flatness and finite presentation yields projectivity of K0.

The separate base-change proofs establish bijectivity of the kernel and cokernel comparison maps using tensor-product exactness and flatness. The finite-kernel base-change theorem then transfers finiteness through the kernel comparison over a Noetherian target. Finally, the flat-complex Mumford truncation theorem reduces a bounded-below flat complex with finite cohomology to a three-step presentation: it truncates the complex, constructs a finite-flat K0 module, and tracks the kernel/quotient comparison maps after arbitrary base change. This is the structural K0 input, not merely a lemma about a single Cech differential.

This pass adds **33 new theorem-wrapper/solution pairs (66 new file pins)**. It includes the directly consumed norm/frame, pullback, affine-section base-change, Cech H0/H1, Mumford finite/flat/projective K0, kernel/cokernel base-change and flat-complex truncation modules, together with their immediate norm/tilde/monoidal theorem helpers. Previously pinned pullback-localization, presheaf-monoidal, frame-cover and isIso-from-TildeGamma/localization criteria are reused without duplicate entries.

### Remaining S5 boundary

The selected direct custom theorem layer for this frame/norm/Cech/K0 slice is now source-pinned. The wider graph is still not a full transitive Mathlib replay. Remaining major S5 gates are supersingular-place divisor finiteness; finite-flat norm-map rank and local DVR criteria; dual-number/Ribet-matrix reducedness; deeper Frobenius/decomposition; the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case; and Chebotarev/Eisenstein/Ribet comparison. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## 6.24 Supersingular-place divisors, genus/cardinality and finite-flat norm rank

This pass traces the proof route from supersingular moduli values to finite place support, then connects the place count to the function-field genus and the rank of the finite-flat level-model norm map. It also records the local smooth-stalk DVR criteria used by the rank and crossing arguments. The source pins refer to the fixed upstream revision; this is source-level proof coverage, not a local replay of the complete external project.

### 6.24.1 Finiteness of the supersingular j-value set

The finite-j-set proof reduces the supersingular elliptic-curve condition to the relation j^(q^2) = j. The polynomial X^(q^2) - X is nonzero and has finitely many roots in a field, so the supersingular j-value set is finite. The required q-torsion identity is derived from the affine Weierstrass group law and the nonvanishing of the elliptic division polynomial.

### 6.24.2 Principal divisors in the modular function field over a perfect field

The principal-divisor theorem embeds the modular function field into a rational-function extension generated by the q-expansion parameter. It defines a derivation on that field and proves that the derivation of the generator is nonzero. Over a perfect field, the p-th-power criterion controls the inseparable part; the derivation criterion then proves separability of the finite extension. The theta/q-expansion multiplication and coefficient identities identify the modular generator, while integrality of jqN supplies the finite integral adjunction required by the principal-divisor criterion. This is the perfect-field route used for the finite supersingular-place support.

### 6.24.3 Finiteness and nonemptiness of supersingular places

The finite-place proof combines finite supersingular j-values with the principal-divisor property of the modular function field. The nonemptiness theorem uses the rational function field generated by jGeomGen, constructs its associated line place, and compares place orders under restriction. The ramification-index/inertia-degree sum and the relative function-field rank identify the total fibre contribution with Dedekind-psi. The place-degree-one and rational-place criteria over an algebraically closed field then give an actual supersingular place in the required fibre. The two conclusions are separate: finiteness controls all nodes of the level model, while nonemptiness ensures the special-fibre divisor count is represented by an actual place.

### 6.24.4 Supersingular count and the genus identity

The count theorem expresses the number of supersingular places through the supersingular j-set, the number of places above each j-value, and the special corrections at j = 0 and j = 1728. The corrections are computed by the nuTwo/nuThree prime-level terms. The Eichler-mass/supersingular-count formula is then combined with the genus formula for the modular function field. The resulting identity relates the genus of the level-Nq function field to twice the genus at level N plus the cardinality of the supersingular-place set. This is the arithmetic input used by the finite-point cardinality and abq-range argument.

### 6.24.5 Finite-flat norm map and rank-one fibre

The global finite-flat/rank theorem first proves local finite presentation and flatness of the level-model morphism from its two affine chart maps. Its rank is locally constant on the source. The chart restrictions are assembled using complementary opens; finite crossings are controlled by the node equivalence with the already-finite supersingular-place set. The special fibre-map theorem is a pullback of the original level morphism along the residue-field base change, so finiteness, flatness and local finite presentation transfer through the pullback square, and the fibre rank is inherited from the generic/chart rank calculation.

### 6.24.6 Local DVR criteria from smooth one-dimensional fibres

The level-model proof produces a smooth morphism of relative dimension one on the relevant fibre chart. At a closed point, standard-smooth localization identifies the stalk as a one-dimensional regular local domain; the smooth-domain/integral-closure criterion and the standard-smooth DVR localization theorem then supply the required discrete valuation ring. The complementary-open and finiteness arguments use these stalk properties only under the stated smoothness, relative-dimension and closed-point hypotheses.

This pass adds **63 new theorem-wrapper/solution pairs (126 file pins)** across the supersingular finite/nonempty, divisor/genus/count, chart-crossing, finite-flat rank and smooth-stalk DVR chain. One previously pinned theorem/proof pair is reused with its original blob SHAs. The direct theorem interfaces selected for this dependency slice are now represented in the registry; deeper Riemann–Roch/adelic genus inputs, principal-divisor infrastructure, the full rational-function-field place-valuation module, and general Mathlib smooth/DVR foundations remain a recursive open boundary.

### Remaining S5 boundary

The source-audited supersingular/genus and rank/DVR slice is not the whole level-lowering proof. Remaining major gates include the dual-number/Ribet-matrix reducedness chain; the deeper Frobenius/decomposition identities; the both-pushforwards-zero abq-fibre, reduction-surjectivity and degeneracy-map case; Chebotarev/Eisenstein prime selection and the hypothesis-by-hypothesis Ribet/Neron comparison; and a complete upstream Lean replay. S5 stays **PARTIALLY_SOURCE_AUDITED**.

## 6.25 Dual-number tangent criterion, Ribet-matrix kernel and reduced pullback

This pass follows the direct proof layer beneath the reducedness theorem for the abq pullback kernel. The preceding section 6.24 already pins the identity expressing the norm-hom fibre restrictions through the two abq components and the map named `ribetMatrix`. The present slice records the next proof steps rather than repeating that identity.

The relative-group-law theorem `dualNumber_eq_comp_of_ker_ribetMatrix` constructs the two products in the pullback group law, uses naturality under the dual-number reduction map, and cancels inverses to show that a dual-number point in the relevant fibre is determined by its reduction. This is the tangent-kernel criterion consumed by the reducedness argument.

The split-torus criterion `isReduced_pullback_lift_of_forall_iff_exists_torus` proves reducedness of the pullback under its stated hypotheses: surjectivity of the paired map, a closed immersion of the split torus into the source, and the equivalence between the paired kernel and that torus. Its solution uses the Jacobson closed-point argument and constructs mutually inverse morphisms between the pullback and the corresponding torus-fibre model.

The Picard support is also explicit. The Poincare pullback theorem reduces the pullback of the Poincare line bundle along the represented identity section to the unit line bundle. The rigidification helper then transfers this unit-pullback isomorphism to the required rigidified-module isomorphism. Both proof modules were inspected; their custom imports are definitions already pinned in the frame/norm audit, with no further custom theorem imports below the rigidification helper.

This pass adds **four theorem-wrapper/solution pairs (eight exact source pins)**. The direct custom proof edges of the reduced-pullback slice are now represented in the registry. This is not a complete audit of the larger Frobenius theorem: the separate `schemeHomOverComp_frob_eq_of_dualNumber` proof still has open Picard norm/trace, chart-separation and dimension inputs, while the Frobenius pushforward module has further open residue-point, Frobenius-at-place, rational-place and specialization dependencies. Those remain explicit next gates. S5 stays **PARTIALLY_SOURCE_AUDITED**.


## 6.26 Frobenius norm-pushforward, residue Frobenius and specialization dependency slice

The target proof is `ModularCurve.JZeroNeronObjectAtP.LevelModel.symm_fibreMap_frobeniusNormHom_eq_frobeniusPushforwardModL_symm`. Its 375-line solution identifies the symmetric fibre map induced by the norm homomorphism with Frobenius pushforward. The proof combines the norm-module/Picard group-law identities, specialization of the Neron point, reduction of the Galois action, the decomposition-group Frobenius at the chosen valuation, and the point/place comparison on the Igusa/DR model.

This pass resolves the **nine previously unpinned theorem imports used directly by that solution**: (1) the specialization-point/reduction identity; (2) Galois action on reduction as Frobenius pushforward; (3) existence of a residue-field Frobenius lift in a valuation ring over a prime; (4) the Pic0 generation statement for degree-zero divisor classes by rational-place differences; (5) rationality of places of the modular function field over algebraically closed constants; (6) relative-dimension-one smoothness of the Igusa fibre; (7) proper valuative extension of the Neron point; (8) the Poincare pullback/base-change isomorphism; and (9) compatibility of the DR fibre point with residue Frobenius.

The proof bodies of these nine modules expose **eleven unique immediate theorem imports**. Those pairs are also pinned: separatedness uniqueness for valuation-ring lifts; invertibility of the kernel of a section; pullback of powers of section-kernel inverse modules; descent of relative-dimension smoothness; the DR point/place equivalence under Frobenius twist; the combined Igusa proper/smooth/geometrically-integral package; divisibility of the JZero group; the transcendental finite-dimensional function-field generator; the Frobenius input package; the curve-over property of the algebraically closed modular function field; and the integral-multiple criterion for a valuation ring over a prime.

Four directly used supporting definitions were not yet in the registry and are now pinned: PlaceEvaluation, RatFuncPlaces, RelCartier, and IdealSheafModuleMaps. Altogether this pass adds **20 theorem-wrapper/solution pairs (40 files) and four supporting definitions (44 immutable source pins)** from upstream commit `6e837e75355538c7f80bab5b956861e86c4eacc2`.

The new pins close the selected two-hop custom-import layer from the Frobenius norm-pushforward proof through its immediate support proofs. They do **not** close the recursive imports below those support modules. The next residual proof trees are: the four ideal-sheaf comparison/pullback helpers beneath the Poincare-kernel argument; the smooth-fibre, flatness, integrality and generic-fibre curve-model branch beneath the Igusa package; the Hecke/period-lattice and constant-field divisor/place branch beneath JZero divisibility; the Laurent-base-change, principal-divisor and Kähler-differential branch beneath the function-field curve theorem; the q-expansion/transcendental-generator and finite-dimensionality branch; and the separability/curve-over input beneath the Frobenius package.

The separate both-pushforwards-zero abq-fibre, reduction-surjectivity and degeneracy-map case is still open, as are the remaining Riemann–Roch/adelic and Place/valuation foundations, Chebotarev/Eisenstein prime selection, the line-by-line Ribet Theorem 6.1/Neron-model hypothesis comparison, and full upstream Lean replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.27 Poincare pullback: invertible ideal-sheaf and module-comparison subtree

Section 6.26 records the Poincare pullback/base-change support used in the symmetric norm-to-Frobenius proof. Its recursive helper `Scheme.Hom.nonempty_pullback_ker_pow_invModule_iso_of_isIso` depends on ideal-sheaf comap under pullback, preservation of invertibility under powers, an inverse-module pullback isomorphism, and invertibility of the pullback-module comparison.

This pass adds the remaining **nine theorem-wrapper/solution pairs (18 exact source pins)** for that branch:

- `IdealSheafData.comap_mul`: the ideal-sheaf product commutes with pullback, proved locally using affine pushouts and the tensor-product kernel comparison.
- `IdealSheafData.IsInvertible.pow`: powers of an invertible ideal sheaf remain invertible by induction.
- `IdealSheafData.IsInvertible.nonempty_pullback_invModule_iso`: constructs the inverse-module comparison from invertible pullback modules, duality and tensor-unit rigidity.
- `IdealSheafData.IsInvertible.isIso_pullbackModuleComparison`: promotes the locally surjective comparison to an isomorphism once both modules are invertible.
- `IdealSheafData.pullbackModuleComparison_locallySurjective`: proves local surjectivity using the affine ideal-kernel calculation.
- `Modules.IsInvertible.isIso_of_locallySurjective`: local trivializations reduce the module morphism to an isomorphism.
- `IdealSheafData.IsInvertible.isInvertible_module`: a locally principal invertible ideal gives a locally free rank-one associated module.
- `MonoidalCategory.nonempty_iso_of_tensor_iso_tensorUnit`: the braided monoidal cancellation lemma used for the dual comparison.
- `IdealSheafData.range_moduleIota_app_and_injective`: identifies ideal sections with the kernel of the quotient map and proves injectivity of the module inclusion.

The imported support pairs `Modules.IsInvertible.dual`, `Modules.IsInvertible.pullback_dual`, `PresheafOfModules.isMonoidal_inverseImage_W_toPresheaf` and `PresheafOfModules.isSheaf_ihomObj` were already pinned. Their proof imports were inspected; their custom theorem imports are also in the pinned registry. The directly used definitions for the new proof modules were already present, so this pass adds no definition pins.

Accordingly, the direct custom theorem-import subtree beneath the Poincare ideal-sheaf pullback is now source-pinned through its terminal helper modules. This closes only this branch; it does not close the remaining Igusa geometry, JZero Hecke/period-lattice, function-field Laurent/Kähler or Frobenius-separability branches recorded in section 6.26. The both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case, Riemann–Roch/adelic and Place/valuation foundations, Chebotarev/Eisenstein/Ribet comparison, and full upstream Lean replay remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.28 Igusa morphism: smoothness, flatness and integrality

The aggregate theorem `ModularCurve.IgusaScheme.isProper_and_smooth_and_geometricallyIntegral` uses the local geometry of the Igusa morphism in three explicit places: `flat_igusaTo` supplies flatness before the generic-fibre argument; `isIntegral` supplies integrality of the Igusa scheme; and `smoothOfRelativeDimension_one_igusaTo_of_smooth_fiber` supplies the final relative-dimension-one smoothness step.

This pass pins four theorem-wrapper/solution pairs (eight exact upstream files):

1. `IgusaScheme.smoothOfRelativeDimension_one_igusaTo_of_smooth_fiber`, together with `AlgebraicGeometry.smoothOfRelativeDimension_of_irreducibleSpace`, its actual proof helper. The proof applies the smooth-fibre criterion and the relative-dimension calculation over an irreducible base.
2. `IgusaScheme.flat_igusaTo`. The solution constructs an affine open cover and proves torsion-freeness over the Dedekind base, using the already pinned principal-ideal-ring localization theorem.
3. `IgusaScheme.isIntegral`. Its solution establishes irreducibility through the overlapping chart images and reducedness of the scheme, then combines them into integrality.

The directly used definitions `Def_ModularCurve_IgusaScheme` and `Def_GaloisRep_Flat`, as well as `GaloisRep.isPrincipalIdealRing_ratLocalizedAt` and the relative-dimension descent support, were already pinned. No new definition pins were needed.

The aggregate solution imports `AlgebraicGeometry.Smooth.descendsAlong_surjective_inf_flat_inf_quasiCompact`, but no use-site for that theorem was found in the inspected solution body; it is not counted here as an active proof edge. The independent `exists_curveModel_genericFibre_iso_and_galoisCompat` call is used in the generic-fibre construction and remains open. Its q-expansion, coefficient-embedding, curve-over/transcendental finite-dimensionality and chart-algebra/Galois compatibility dependencies are the next explicit branch, not silently included in this pass.

This closes only the selected local smoothness/flatness/integrality slice, not the whole aggregate Igusa package or its generic-fibre branch. The other S5 obligations and the full upstream Lean replay remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.


## 6.29 Igusa generic fibre: chart-algebra equivalences and Galois-compatible model isomorphism

The aggregate theorem `ModularCurve.IgusaScheme.exists_curveModel_genericFibre_iso_and_galoisCompat` consumes a pair of chart-algebra equivalences before constructing the generic-fibre curve-model isomorphism. This section records those two direct theorem/proof pairs.

First, `exists_algEquiv_tensor_chartAlg_chartRing` constructs algebra equivalences for both charts: the finite chart `chartAlgFin` maps, after extension to the algebraic closure, to the curve-model chart ring localized at `jBar`; the infinite chart `chartAlgInf` maps to the chart ring localized at `jBar^{-1}`. In both cases the solution also proves that the equivalence sends the tensor of (1) with a chart element to its coefficient-embedding image in the modular function field. The proof module imports one custom theorem, `chartRing_le_span_coeffEmb_chartAlg`, which was already source-pinned before this pass. All six imported definition modules were already pinned.

Second, `exists_genericFibreIso_galoisCompat_of_algEquiv_chartAlg_chartRing` takes those two chart equivalences and coefficient identities, constructs the morphism from the generator-based curve model to the generic fibre of the Igusa morphism, proves it is an isomorphism, and establishes the arithmetic Galois compatibility of the point/place correspondence. Its proof module has no custom theorem imports; its six direct definition imports were already pinned.

This pass adds **two theorem-wrapper/solution pairs (four exact upstream pins)**. It closes this direct chart-algebra/Galois bridge beneath the generator-based generic-fibre theorem. It does **not** close the parent `exists_curveModel_genericFibre_iso_and_galoisCompat` input graph: its other direct inputs remain essential finite type, `coeffEmb_jq`, the curve-over/transcendental finite-dimensionality criterion and its helpers, and the generator-based generic-fibre reconstruction. Those proof bodies and their recursive imports remain the next gate. The jBar/jNBar adjunction, Laurent/Puiseux ramification and rational-function-field Place classification are also not silently included here.

S5 remains **PARTIALLY_SOURCE_AUDITED**; this is direct source inspection and pinning, not a local replay of the external proof.


## 6.30 Coefficient embedding and separating-transcendence inputs

The parent generic-fibre proof uses `ModularCurve.coeffEmb_jq` to identify the coefficient embedding of the rational q-series with `jqModC). This section pins its theorem wrapper and solution. The solution imports only the already pinned `Def_ModularCurve_JqCoeff` and `Def_ModularCurve_LaurentCoeff` definitions, with no custom theorem imports.

The curve-over criterion also requires a separating transcendental generator. The pair `AlgebraicCurve.IsCurveOver.exists_separating_transcendental` supplies an element (t) that is transcendental over the base, generates a finite-dimensional intermediate extension, and leaves a separable extension above it, under the stated perfect-field, essentially-finite-type and curve-over hypotheses. Its proof module uses only the already pinned `Def_AlgebraicCurve_IsCurveOver` and `Def_ModularCurve_CanonicalDivisor` definitions and has no custom theorem imports.

The generic-fibre argument also needs to transfer a known finite-dimensional simple adjunction to a different transcendental generator. The pair `AlgebraicCurve.finiteDimensional_adjoin_of_transcendental` states precisely this transfer: given (x) with `FiniteDimensional (adjoin K {x}) F`, every (t) transcendental over (K) also has `FiniteDimensional (adjoin K {t}) F`. Its proof uses Mathlib transcendence-basis and algebraic-closure infrastructure, with no custom theorem imports and no project definition imports.

This pass adds **three theorem-wrapper/solution pairs (six exact source pins)**. The direct definition dependencies were already pinned. The pairs cover coefficient identification and two field-theoretic inputs used by the generic-fibre construction; they do not close the entire curve-over criterion or the parent generic-fibre theorem. Still open are the criterion's `isCurveOver_of_transcendental` and its finite-residue-field, rational-function-field and Kähler-rank inputs; the `essFiniteType_modularFunctionFieldBar` theorem and jBar/jNBar adjunction; and the recursive Laurent/Puiseux/Place imports below that adjunction.

S5 remains **PARTIALLY_SOURCE_AUDITED**. No local replay of the full external Lean proof is claimed.


## 6.31 Curve-over criterion and rational-function-field Place/valuation subtree

The generic-fibre parent requires the equivalence between the curve-over condition and the existence of a transcendental element (t) such that the extension over (K(t)) is finite-dimensional. Section 6.30 already pins the separating-transcendental existence theorem. This pass now pins the criterion and its converse construction, together with the finite-residue-field and Kähler-rank inputs actually used by the proof.

The converse `isCurveOver_of_transcendental` builds the curve-over package from four ingredients: the previously pinned principal-divisor theorem for a separating extension, finiteness of residue-field extensions under finite dimensionality, the curve-over structure of the rational function field, and rank-one Kähler differentials for a transcendental extension. The rational-function-field curve package in turn depends on an explicit description of its places and divisors.

The 31 theorem-wrapper/solution pairs in this pass close the direct custom theorem graph for that selected package:

1. **Curve-over criterion and field structure:** `isCurveOver_iff_exists_transcendental_finiteDimensional`, `isCurveOver_of_transcendental`, `Place_finite_residueField_of_finiteDimensional`, `instIsCurveOverRatFunc`, and `kaehlerRankOne_of_transcendental`.
2. **Finite and infinite places of (K(t)):** classification of a place as a height-one polynomial place or the place at infinity; uniqueness and degree one of the exceptional place; its distinction from every finite place; and the supporting classification/degree criteria.
3. **Divisor degree and principal divisors:** finite support of nonzero orders, order formulas at finite places and at infinity, degree calculation for polynomial algebra maps, and degree zero for principal divisors.
4. **Valuation-ring bridge:** adic valuation subrings, rank-one discreteness and triviality on constants; equivalence of valuations from equal valuation subrings; maximal-ideal and valuation-subring membership criteria; and logarithmic formulas translating valuations into integer orders.

The two previously missing definitions are now pinned: `Def_AlgebraicCurve_RatFuncPlaceInfty` constructs the exceptional infinity place from the rational-function valuation, and `Def_AlgebraicCurve_RatFuncPlaceClassification` supplies the finite/infinite place classification over algebraically closed constants. The other direct definition imports (`DivisorClassGroup`, `DivisorPushPull`, `IsCurveOver`, `RatFuncPlaces`, `PlaceEvaluation` and `CanonicalDivisor`) were already pinned.

This pass adds **31 theorem-wrapper/solution pairs (62 exact source pins) plus two supporting definitions (64 pins total)**. Every custom theorem import in the selected solution bodies resolves either within these 31 pairs or to the previously pinned §6.30 separating-transcendence/principal-divisor inputs. Thus the selected curve-over and rational-function-field Place subtree is source-pinned through its direct custom theorem dependencies.

The parent generic-fibre theorem is not yet closed: `essFiniteType_modularFunctionFieldBar` and the jBar/jNBar adjunction remain open, including their modular-function-field equality, Laurent-base-change, Puiseux ramification, order-at-infinity and rational-function-field imports. The JZero Hecke/period-lattice and constant-field divisor/place branch, remaining Frobenius-separability, both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy, general Riemann–Roch/adelic and Place/valuation foundations, Chebotarev/Eisenstein/Ribet comparison, and full upstream Lean replay also remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.


## 6.32 Essential finite type: jBar/jNBar adjunction and Puiseux/Place support

The parent generic-fibre theorem requires `Algebra.EssFiniteType (AlgebraicClosure ℚ) (modularFunctionFieldBar N)`. The solution proves this by applying the finitely-generated-intermediate-field criterion to a two-element generating set, namely the coefficient images of (j) and its level-(N) transform (j_N). The equality of their generated intermediate field with the full modular function field is supplied by `adjoin_jBar_jNBar_eq_top`.

This pass pins the essential-finite-type theorem and its adjunction proof, together with the direct theorem dependencies actually called by that proof:

- `modularFunctionField_eq_full`: identifies the modular function field with the full q-expansion field. Its 13 other custom theorem imports were already pinned by the q-expansion/Hecke/PhiGen audit; the remaining `exists_phiIrreducible_of_finrank_eq` pair is included here, and its two own theorem imports were already pinned.
- `laurentBaseChange_adjoin`: commutation of scalar extension with the field generated by a set of q-series coefficients.
- `HahnSeries.mem_puiseuxRamSubfield_iff` and `HahnSeries.isAlgClosed_rat`: the Puiseux membership criterion and the Hahn-series algebraic-closure input.
- `Place.exists_ord_mul_eq_order_of_hasRamBound`, `Place.exists_algEquiv_smul_eq_of_restrict_eq`, and `Place.exists_restrict_eq`: the valuation/ramification and place-extension steps used to compare the cusp/infinity and finite places. The last proof's ramification/inertia sum input was already pinned.
- `RationalFunctionField.ord_placeInfty` and `ord_placeInfty_algebraMap`: the order/degree identities needed for the polynomial and infinity-place comparison. The second theorem depends on the first; its other place-classification input was pinned in §6.31.

The direct source dependencies are therefore closed: the jBar/jNBar proof's nine theorem imports are either pinned in §6.31 or in this pass; the full-field equality's additional irreducibility theorem is pinned here, with its own dependencies already present. The parent `essFiniteType_modularFunctionFieldBar` proof is now source-pinned through that complete selected custom-theorem chain.

Two supporting definitions were not previously in the registry and are now pinned: `Def_ModularCurve_QAdicPlace`, which constructs the q-adic valuation subrings and cusp/infinity places, and `Def_HahnSeries_RamificationBound`, which defines rational ramification scaling and the Puiseux subfield. The other direct definitions (`X0`, `LaurentCoeff`, `DivisorClassGroup`, `DivisorPushPull`, `BaseChangeGalois`, `RatFuncPlaces` and `RatFuncPlaceInfty`) were already pinned.

This pass adds **12 theorem-wrapper/solution pairs (24 exact source pins) and two supporting definitions (26 pins total)**. It closes the essential-finite-type/jBar-jNBar adjunction branch only. The separate `isCurveOver_modularFunctionFieldBar` theorem imported by the parent still has an open Laurent-base-change/principal-divisor and Kähler differential subtree. The parent generic-fibre proof must not yet be marked complete. JZero Hecke/period-lattice and constant-field divisor/place, Frobenius separability, both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy, Riemann–Roch/adelic and general Place/valuation foundations, Chebotarev/Eisenstein/Ribet comparison, and full upstream Lean replay remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**.


## 6.33 The curve-over branch: Laurent base change, principal divisors and Kähler rank

The remaining direct parent import `ModularCurve.isCurveOver_modularFunctionFieldBar` builds the curve-over package from the full modular-function-field extension. Its 163-line proof calls four substantive results: unconditional principal divisors after Laurent base change to the full field; the paired Laurent-base-change/adjoin theorem; nonvanishing of the Kähler differential of the transcendental generator; and the fact that this differential spans the full Kähler module.

This pass closes the custom theorem imports beneath those calls.

**Principal divisors after Laurent base change.** The unconditional theorem reduces to the principal-divisor result for the full modular function field and the already-pinned modular-polynomial-family package. The full-field principal-divisor proof uses the previously pinned transcendental q-series, modular-polynomial integrality, and `AlgebraicCurve.hasPrincipalDivisors_adjoin_of_transcendental`; it also uses the Laurent-base-change description of the full field, pinned here. The finite-adjoin principal-divisor helper in turn uses the §6.31 principal-divisor theorem for a transcendental extension and the already-pinned PlacesOverDVR definition.

**Laurent-base-change and Hecke tower.** The 572-line `laurentBaseChange_adjoin_pair` solution has seven custom theorem imports, and each has a use-site in the proof body: `coeffMap_qExpand` (coefficient transport); `PhiGen.splits_prime_at_slot` (two use-sites in the prime-splitting calculation); `laurentBaseChange_modularFunctionField` and `functionFieldGeneration_iff_full_eq` (the function-field generation step); `laurentBaseChange_mono` (the degeneracy inclusion at line 480); `isIntegral_jqNModC_mul` (integrality of the level-product generator); and `coeffEmb_jqN` (the coefficient embedding at line 458). The first, second and fourth listed q-expansion/generation inputs were already pinned by earlier audit stages; the Laurent-base-change, monotonicity, integrality and jqN-embedding pairs are added here.

The polynomial-integrality helper depends on `ModularPolynomialData_eval_jqNModC_mul_eq_zero`; that proof uses the already-pinned coefficient-map q-expansion and injectivity results. The full modular-function-field Laurent-base-change helper uses the already-pinned general Laurent-adjoin result and the jqN coefficient embedding added here. The `DegeneracyTower` definition is also pinned: it supplies the tower inclusion/substitution maps used by the long adjoin-pair proof and imports the already-pinned HeckeOperator definition.

**Kähler differential support.** The two Kähler solutions have only standard Mathlib/P2M utility imports, with no project-specific theorem or definition imports. They give the nonzero differential and the spanning statement required to establish rank one in the curve-over proof.

This pass adds **12 theorem-wrapper/solution pairs (24 exact source pins) and one supporting definition (25 pins total)**. All direct custom theorem imports in the selected branch resolve either within this pass or to earlier pinned modules. The parent generic-fibre theorem's direct custom theorem graph is now source-pinned through both `isCurveOver_modularFunctionFieldBar` and `essFiniteType_modularFunctionFieldBar`, including the chart/Galois bridge from §6.29. This is still source inspection and pinning—not full transitive Mathlib closure or a local replay of the external FLT formalization.

S5 remains **PARTIALLY_SOURCE_AUDITED**. Still open are the JZero Hecke/period-lattice and constant-field divisor/place branch; Frobenius separability and decomposition; the both-pushforwards-zero abq-fibre, reduction-surjectivity and degeneracy-map case; Riemann–Roch/adelic and general Place/valuation foundations; Chebotarev/Eisenstein and the line-by-line Ribet Theorem 6.1/Neron-model comparison; and full upstream Lean replay.


## 6.34 Period-map primitives, Hecke-stable lattice and cusp-form finite dimensionality

The JZero divisibility proof uses a Hecke-equivariant identification of the Pic0 group with a complex quotient by the period lattice. Before reaching the complex-place dictionary and Abel–Jacobi argument, its period-map layer requires three foundational results: an equivariant primitive for each weight-two cusp form; fullness of the additive closure of the period-map range; and Hecke stability of the period lattice.

The finite-dimensionality input for the period-range closure is now pinned as an explicit proof chain. Cusp forms on Gamma0 reduce to modular forms on an arithmetic subgroup. The latter are finite-dimensional because arithmeticity gives a positive strict period after conjugation, and a q-expansion with order above the dimension bound forces the form to vanish. That vanishing argument uses the upper-half-plane q-expansion product identity and the level-one dimension/vanishing criterion.

This pass adds **nine theorem-wrapper/solution pairs (18 exact source pins)**:

1. `exists_hasEquivariantPrimitive`: constructs a primitive of a weight-two cusp form with the required equivariance and cusp limits.
2. `addSubgroupClosure_range_periodAlong_eq_top`: proves that the additive closure of the period-map image is the full dual cusp-form space using continuity of path integrals and finite dimensionality.
3. `periodLatticeHeckeStable`: proves invariance of the period lattice under the Hecke action by comparing period functionals with the Hecke matrix families.
4. `CuspForm_finiteDimensional_Gamma0` and `ModularForm_finiteDimensional_of_isArithmetic`: supply the finite-dimensionality input used in the period-range proof.
5. `Subgroup_IsArithmetic_exists_nat_mem_strictPeriods_conj` and `ModularForm_eq_zero_of_lt_order_qExpansion_of_isArithmetic`: give the positive strict period and q-expansion vanishing criterion for arithmetic subgroups.
6. `UpperHalfPlane_qExpansion_prod` and `ModularForm_levelOne_eq_zero_of_lt_order_qExpansion`: supply the product identity and the level-one order bound.

Two definitions are also pinned (two exact definition pins): `Def_ModularCurve_PeriodMap` defines equivariant primitives and their period homomorphism; `Def_ModularCurve_PeriodMapBundled` packages cusp-form primitives and the canonical period map. The bundled definition imports the period-map definition just added. The existing `PeriodLattice` and `HeckeOperator` definitions were already pinned.

All custom theorem imports in the selected nine solution modules close inside this nine-pair set. The dependency chain is explicit: period-range closure uses the primitive and CuspForm finite-dimensionality; the latter uses modular-form finite-dimensionality; that proof uses the strict-period and order-vanishing lemmas; the vanishing lemma uses the q-expansion product and level-one vanishing pairs. The primitive and Hecke-stability modules themselves add no custom theorem imports.

This closes only the period-map/finite-dimensionality foundation. The parent Hecke-equivariant Pic0/complex-period-lattice theorem still has open complex-place dictionary, Abel–Jacobi/principal-divisor, Hecke divisor-action and place-existence dependencies. The prime-level `heckeInputsAlong_of_prime` theorem still has separate integrality/finiteness and norm/separability dependencies. The constant-field divisor/place branch still needs its genus/Riemann–Roch, constant-reduction and valuation support.

S5 remains **PARTIALLY_SOURCE_AUDITED**. No full upstream Lean replay is claimed.

## 6.35 Construction of the complex-place dictionary from Laurent q-expansions

The JZero Hecke-equivariant Pic0/period-lattice theorem needs a dictionary assigning to each point of the upper half-plane a place of the Laurent-base-changed modular function field. The dictionary records a positive ramification index, invariance under Gamma0, a characterization of its valuation subring by boundedness of the realization function near the point, and a meromorphic-order formula relating the realization to the place order.

This pass pins the construction theorem and its direct support. The main proof uses three ingredients: a modular-form quotient representation for each element of the Laurent-base-change field; the identification of the realization function with the quotient in that representation; and existence of a valuation place from the resulting order map.

The quotient representation has a short recursive q-expansion chain. The general Laurent-base-change representation reduces to the coefficient-embedded q-expansion of j. That theorem transports the level-one E4-cubed/discriminant representation to Gamma0 using the degeneracy map. The Gamma0 construction depends on the already pinned j q-expansion identity, the new modular-form degeneracy pair, and Laurent q-parameter coefficient uniqueness. The latter theorem was already pinned in the prior q-expansion audit; this pass adds its lower q-parameter coefficient uniqueness theorem. The place-from-order-map and realize-equals-quotient solutions have no additional custom theorem imports.

This pass adds **eight theorem-wrapper/solution pairs (16 exact file pins) and one supporting definition (17 pins total)**. The ComplexPlaceDictionary definition imports X0, LaurentCoeff and DivisorClassGroup, all already pinned. The direct custom theorem graph of the selected dictionary-construction theorem now closes within this pass or reuses the previously pinned Laurent q-parameter uniqueness and j q-expansion results.

This does **not** yet prove that every complex place corresponds to a unique upper-half-plane point. The separate `ComplexPlaceDictionary_exists_pt_eq_of_mem` proof remains open and includes transcendence/finite-dimensionality, chart-algebra integrality, bounded-realization integrality and point-place comparison. Abel–Jacobi/principal-divisor equivalence, the Hecke action on the divisor map, prime-level Hecke norm inputs, and the constant-field genus/Riemann–Roch branch also remain open.

S5 remains **PARTIALLY_SOURCE_AUDITED**. No full upstream Lean replay is claimed.


## 6.36 Complex-place point identification from bounded realization and integrality

The target declaration is `ModularCurve.ComplexPlaceDictionary.exists_pt_eq_of_mem`. It takes a place `P` on the Laurent-base-changed modular-function field and the condition that the coefficient-embedded q-expansion `j` lies in the valuation subring at `P`. It concludes that `P` equals the dictionary point associated with some `τ : ℍ`.

The proof uses the simple j-adjunction as its base field. The coefficient-embedded j parameter is transcendental, and the full modular-function field after Laurent base change is finite-dimensional over that adjunction. The finite-dimensionality proof reduces to the equality of the relative rank with Dedekind `ψ(N)`, transported across Laurent coefficient base change; positivity of `ψ(N)` supplies the finite-dimensionality witness. The two new base-change definitions are `GeometricBaseChange` and `RatAlgClosureGalois`; the q-adic and Laurent-coefficient definitions were already pinned.

The integrality step is separate from the rank argument. The proof first transports integrality from the ambient field to the intermediate field generated by the j-adjunction. For the bounded-realization criterion, an element of the Laurent-base-change field is represented as a quotient of modular forms; the realization identity identifies that quotient analytically. Local boundedness at all `τ` is then converted into an integral equation using a modular form multiplied by a suitable power of the discriminant. The level-one q-expansion polynomial representation supplies the required polynomial in `E4^3 / Delta`; the q-expansion identity identifying this generator with `j` was already pinned in Section 6.22.

The new source slice consists of nine theorem-wrapper/solution pairs: the point-place target; coefficient-embedded j transcendence; finite-dimensionality over the j-adjunction; integrality transport into an intermediate field; bounded-realization integrality; relative-rank transport under Laurent base change; the Dedekind-`ψ` relative-rank identity; modular-form q-expansion integrality after division by a discriminant power; and the level-one q-expansion polynomial representation. Two supporting definitions, `GeometricBaseChange` and `RatAlgClosureGalois`, are added. Together with the earlier `jqModC_eq_qExpansion_E4_cube_div_discriminant`, `realize_eq_div`, modular-form quotient representation and q-adic dictionary definitions, the selected direct custom theorem graph is source-pinned.

The exported transcendence theorem proof uses the `BridgeSol` route and the already pinned `transcendental_jqModC` / `coeffEmb_jq` inputs; adjacent `DivUSol` helper declarations in that source module are not invoked by the exported theorem's proof and are outside this theorem-specific slice. This qualification does not assert a replay of the full external module.

The next open branch is the Abel–Jacobi equivalence between principal divisors and period-lattice membership, followed by the Hecke map-domain divisor relation and `heckeInputsAlong_of_prime` prime-level integrality/finiteness/norm-separability. The constant-field divisor/place/genus/Riemann–Roch/valuation branch, Frobenius/decomposition, the both-pushforwards-zero abq-fibre/reduction-surjectivity/degeneracy case, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.37 Abel–Jacobi necessity: a principal divisor maps into the period lattice

The target is `ModularCurve.ComplexPlaceDictionary.abelJacobi_mem_periodLattice_of_isPrincipal`. Given a finitely supported integer divisor on `ℍ` whose pushforward under the complex-place dictionary is principal, the theorem proves that its Abel–Jacobi sum belongs to the period lattice.

The proof first extracts a nonzero function-field element `x` with the prescribed divisor. The Laurent-base-change representation theorem writes `x` as a quotient of modular forms with a q-expansion identity. The dictionary realization is therefore meromorphic and Gamma0-invariant. Its meromorphic order at a point is identified with the divisor coefficient multiplied by the ramification index. At places outside the dictionary image, the divisor coefficient vanishes: the q-parameter condition would otherwise identify that place with a dictionary point, contradicting the choice of place. This establishes the required order formula.

The period argument then invokes `abelJacobi_mem_periodLattice_of_meromorphicOrderAt_eq`. The latter changes the ramification-weighted order formula into the orbit-stabilizer formula by using `two_mul_ramification_eq_card_stabilizer` and `pt_eq_pt_iff`. The cusp-limit hypotheses are supplied separately by `exists_tendsto_realize_smul_of_forall_ord_eq_zero`; its proof uses the q-expansion quotient representation and the previously pinned realization identities.

This pass adds 13 theorem-wrapper/solution pairs (26 pins) and the supporting definition `AbelFibreSum` (one pin; 27 pins total). The pairs are:
- principal-divisor-to-period-lattice theorem and its meromorphic-order and nonzero-cusp-limit helpers;
- the orbit-stabilizer Abel-Jacobi period theorem, twice-ramification/stabilizer identity and dictionary-place orbit criterion;
- the local Abel-fibre sum, period-integral transformation and level-one diagonal-Hecke q-expansion formula;
- the stabilizer-divisibility bound and the local (E_4^3/\Delta) j-multiplicity formula;
- q-expansion quotient membership in Laurent base change and the modular-form orbit-separation theorem.

The immediate helper layer is now source-pinned through these 13 pairs. The selected solution files expose a further recursive layer which is not claimed closed here: the Abel-fibre local-constancy proof imports the finite-orbit/nonvanishing, residue/circle-integral, derivative and cusp-residue estimates; the period-integral transformation imports the primitive period-difference identity; the j-multiplicity calculation imports the modular transformation identity for (E_4^3/\Delta); q-expansion quotient membership imports the arithmetic polynomial, Gamma0 index and Gamma0 q-expansion quotient lemmas; and orbit separation imports the period-pair uniformization definition and lattice-equivalence theorem. These remaining paths are recorded in the next-action field of `data/audit-status.json` and `docs/NEXT_SESSION.md`.

This section covers only the principal-divisor-to-period-lattice direction. The converse direction, which reconstructs a meromorphic function from period-lattice membership and proves the divisor principal, remains open. The Hecke divisor-map relation and prime-level Hecke norm/finiteness inputs also remain open. S5 stays **PARTIALLY_SOURCE_AUDITED**; this is a static upstream source audit, not a local replay of the external Lean project.


## 6.38 Abel–Jacobi recursive analytic, q-expansion and uniformization support

Section 6.37 left the next direct recursive imports under the Abel–Jacobi necessity proof. This section pins those inputs through 14 theorem-wrapper/solution pairs and two definitions (30 source pins).

### 6.38.1 Abel-fibre orbit and residue support

The Abel-fibre local-period theorem uses finiteness of the orbit image of nonzero meromorphic orders, a simple-pole circle-integral residue formula, differentiation under the contour integral, stability of orbit representatives as the value varies, and the residue expansion for a cusp form divided by a meromorphic function difference. The latter is slash-invariant and reduces its weighted residue sum to the Gamma0 orbit-residue theorem. That orbit-residue theorem in turn reduces to the full-level result for SL(2,Z).

The level-one residue proof is a global dbar-integral argument. It uses three further custom theorem inputs which are not pinned in this section: Complex.integral_mul_dbar_eq_neg_pi_mul_finsum_residue, Complex.locallyIntegrableOn_of_simplePoles, and UpperHalfPlane.integral_mul_eq_zero_of_periodic_of_tendsto_atImInfty. These are the next explicit lower-level dependencies.

### 6.38.2 Period transformation and local j multiplicity

The period-integral transformation theorem is derived from the endpoint-difference formula for a primitive with an equivariance law, by evaluating the primitive along the segment from the base point to an arbitrary point.

The local j-multiplicity result uses the modular function E4^3/Delta, its SL2Z orbit separation, and the identity that equality of the Weierstrass g2,g3 invariants forces equality of PeriodPair lattices. The latter uses the PeriodPair uniformization definition and analytic continuation/identity principles for the Weierstrass p-function away from the two lattices.

### 6.38.3 Arithmetic q-expansion quotient and Gamma0 index

The q-expansion quotient membership criterion reduces to a polynomial relation over the intermediate field generated by the level-one E4^3/Delta q-expansion. The required polynomial relation is already pinned in Section 6.36. The Gamma0 index calculation identifies Gamma0 with the inverse image of a Borel subgroup over ZMod N; its cardinality is computed by the projective line of unimodular rows. The ProjectiveLine and Borel definitions and the cardinality theorem/solution are added here. The cardinality proof uses the prime-power and coprime multiplicativity formulas for Dedekind psi, which were already source-pinned in the earlier rank slice. Finally, the level-one E4-cubed/discriminant quotient is lifted to Gamma0 by the degeneracy map; the degeneracy theorem was pinned earlier.

### 6.38.4 Exact pin set and boundary

The 14 theorem/proof pairs are:
- finite_image_orbitRel_meromorphicOrderAt_sub_ne_zero;
- Complex.circleIntegral_eq_sum_residue_of_simplePole;
- Complex.hasDerivAt_circleIntegral_mul_deriv_div_sub;
- UpperHalfPlane.eventually_forall_exists_smul_mem_of_meromorphicOrderAt_pos;
- UpperHalfPlane.exists_residue_cuspForm_div_sub;
- UpperHalfPlane.sum_residue_div_card_stabilizer_eq_zero_of_slashInvariant;
- UpperHalfPlane.levelOne_sum_residue_div_card_stabilizer_eq_zero;
- ModularCurve.period_apply_eq_sub_of_hasEquivariantPrimitive;
- ModularCurve.exists_smul_eq_of_E4_cube_div_discriminant_eq;
- ModularForm.exists_polynomial_aeval_qExpansion_div_eq_zero_of_isArithmetic;
- ModularCurve.Gamma0_index;
- ModularCurve.card_projectiveLine_zmod;
- ModularForm.exists_gamma0_qExpansion_div_eq_E4_cube_div_discriminant;
- PeriodPair.lattice_eq_of_g2_eq_of_g3_eq.

The two supporting definitions are PeriodPair.Uniformization and ModularCurve.ProjectiveLine. All other direct custom theorem imports from these selected solution bodies were already pinned or are one of these new paths. The three unresolved level-one analytic imports above remain open, as does the Abel–Jacobi converse direction and the Hecke divisor map. This is a static upstream source audit, not a replay of the full external proof. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.39 Analytic closure of the level-one Abel–Jacobi residue argument

Section 6.38 identified three direct custom theorem inputs beneath the level-one residue theorem. This section adds their three theorem-wrapper/solution pairs (six source pins).

First, the Cauchy–Pompeiu dbar-residue identity uses:
- the holomorphic dbar integral vanishing theorem for a differentiable function and compactly supported test function;
- the simple-pole dbar integral identity, whose proof itself uses the preceding holomorphic vanishing theorem.

Second, the periodic integral over a horizontal unit interval is reduced to the interval-integral vanishing theorem. Its proof uses a holomorphic primitive/rectangle argument and the limit at the cusp. No further custom theorem import occurs in that solution body.

The locally-integrable simple-pole criterion is already source-pinned in §6.38. Its proof decomposes the local function into a simple-pole model and an analytic remainder; the model is integrable on a disk in the real two-dimensional complex plane, and the analytic remainder is locally bounded. It has no custom theorem imports.

Consequently, all direct custom theorem imports identified along the selected Abel–Jacobi necessity chain, including its Abel-fibre residue calculation and level-one dbar argument, now resolve to pinned source files. This closes only the selected source dependency graph for the necessity direction. It does not establish the converse implication from period-lattice membership to a principal divisor, nor the Hecke, prime-level norm, constant-field, Frobenius, abq-fibre/degeneracy, Chebotarev/Eisenstein/Ribet or full-replay obligations. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 6.40 Abel–Jacobi converse: period-lattice membership implies principality

The target is `ModularCurve.ComplexPlaceDictionary.isPrincipal_of_abelJacobi_mem_periodLattice`. It assumes the pushforward divisor has degree zero and the Abel–Jacobi sum lies in the period lattice, and concludes that the pushforward divisor is principal.

The proof is constructive. It first obtains a meromorphic function `F) on the upper half-plane with the required local order formula, Gamma0 invariance and a nonzero cusp limit. The meromorphic-order reconstruction theorem proceeds in three stages:
1. Build a weight-two slash-invariant form with prescribed residues from the degree-zero divisor. Its local residues are ramification index times the divisor coefficient.
2. Integrate the logarithmic derivative of that residue form to obtain a meromorphic function transforming under Gamma0 by a multiplier character, with the required local meromorphic orders and cusp behaviour.
3. Use the Abel–Jacobi period-lattice condition to construct a cusp form whose exponential period correction cancels the multiplier. An equivariant primitive then supplies the period transformation law, so the corrected function is Gamma0-invariant.

The target solution represents the resulting invariant meromorphic function as a quotient of modular forms. Its q-expansion quotient is embedded into the Laurent-base-change modular-function field and the realization identity identifies its analytic realization with the meromorphic function away from isolated zeros. The Laurent element is nonzero: otherwise its realization would vanish identically near a point, contradicting the finite prescribed meromorphic order. At a dictionary point, the realization-order identity and the constructed local order formula give the desired divisor coefficient. At a place outside the dictionary image, if the q-parameter belonged to the valuation subring, the already pinned Section 6.36 point-identification theorem would put that place in the dictionary. Hence the q-parameter is not integral there, and the already selected off-dictionary order theorem gives order zero. The divisor criterion then proves principality.

### 6.40.1 Exact new source slice

Ten theorem-wrapper/solution pairs (20 file pins) are added:
- `ComplexPlaceDictionary.isPrincipal_of_abelJacobi_mem_periodLattice`;
- `ComplexPlaceDictionary.exists_meromorphic_meromorphicOrderAt_eq_of_abelJacobi_mem_periodLattice`;
- `exists_realize_eventuallyEq_of_meromorphic`;
- `ord_eq_zero_of_jq_not_mem_of_realize_tendsto`;
- `ComplexPlaceDictionary.exists_slashInvariant_residue_eq_of_degree_eq_zero`;
- `exists_meromorphic_smul_eq_mul_of_slashInvariant_residue`;
- `ComplexPlaceDictionary.exists_cuspForm_mul_exp_period_eq_one_of_abelJacobi_mem_periodLattice`;
- `exists_modularForm_eventuallyEq_div_of_meromorphic`;
- `exists_modularForm_realize_eventuallyEq_div`;
- `exists_slot_of_isCusp`.

The already pinned `exists_pt_eq_of_mem`, `qExpansion_div_mem_laurentBaseChange`, `realize_eq_div`, primitive/period, modular-function-field and q-expansion inputs are reused.

### 6.40.2 Remaining direct dependencies

The selected solution bodies expose the following still-unpinned direct custom theorem/definition inputs:
- `isCurveOver_laurentBaseChange_modularFunctionFieldFull`;
- `exists_slashInvariant_residue_ne_zero_of_pt_ne`;
- `sum_residue_eq_zero_of_slashInvariant`;
- `exists_meromorphic_logDeriv_eq_of_int_residue`;
- `exists_isParabolicHom_apply_eq_period`;
- `eq_zero_of_forall_re_period_eq_zero`;
- `finrank_parabolicHoms_le_two_mul_finrank_cuspForm`;
- `multiplier_eq_one_of_norm_eq_one_of_abelJacobi_mem_periodLattice`;
- `Place_sum_ramificationIndex_mul_inertiaDeg_le_finrank`;
- `Place_inertiaDeg_pos`;
- `isCusp_iff_ord_neg`;
- `order_qExpand`.

The `finrank_parabolicHoms` and multiplier-normalization branches have further custom children, including genus/cusp-form dimension comparison and the Petersson-period norm correction. Those children are to be inspected after the direct theorem pairs are read. The place ramification bounds and q-expansion order inputs belong to the cusp-slot decomposition used by the off-dictionary order proof. These are open dependencies, not included as completed source pins in this section.

Section 6.40 therefore records the immediate converse proof layer only. The complete converse subtree, Hecke divisor action, prime-level norm/finiteness, constant-field, Frobenius, abq-fibre/degeneracy, Chebotarev/Eisenstein/Ribet comparison and full upstream Lean replay remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## 6.41 Immediate custom dependencies of the Abel–Jacobi converse

Section 6.40 exposed twelve direct custom theorem imports across its ten selected solution files. This section pins those twelve theorem-wrapper/solution pairs (24 source pins):
- the curve-over criterion for the Laurent-base-changed full modular-function field;
- the nonzero slash-invariant residue separating distinct complex-place dictionary points and the residue-sum-zero identity;
- the meromorphic function whose logarithmic derivative realizes prescribed integer residues;
- the parabolic-period homomorphism and the rigidity theorem that zero real periods force the cusp form to vanish;
- the dimension comparison between parabolic homomorphisms and weight-two cusp forms;
- multiplier triviality under the norm-one and Abel–Jacobi/Petersson period condition;
- the sum of ramification-index times inertia-degree bound and positivity of inertia degree;
- cusp-place characterization and q-expansion valuation order.

The selected solution bodies reuse the pinned Section 6.36–6.39 point-identification, q-expansion, residue, period-primitive and analytic inputs. Their direct custom imports below this layer are exactly thirteen theorem modules and two definitions:
- `AlgebraicCurve.hasCanonicalDivisor_of_isCurveOver`
- `AlgebraicCurve.dCoordGenerates_of_isCurveOver`
- `AlgebraicCurve.essFiniteType_of_transcendental_of_finiteDimensional`
- `AlgebraicCurve.functionFieldRiemannRoch_of_isAlgClosed_of_transcendental`
- `AlgebraicCurve.exists_ordDifferential_eq_neg_one_of_ne`
- `KaehlerDifferential.exists_unique_smul_D_of_transcendental`
- `ModularCurve.ComplexPlaceDictionary.exists_realize_mul_deriv_realize_eq_div_add`
- `ModularCurve.exists_isBigO_slash_realize_mul_deriv_realize_of_forall_ordDifferential_nonneg`
- `ModularCurve.finrank_parabolicHoms_le_two_mul_genusFormula`
- `CuspForm.genusFormula_le_finrank_gamma0_weight_two`
- `ModularCurve.exists_eq_const_of_norm_multiplier_eq_one`
- `ModularCurve.ComplexPlaceDictionary.exists_norm_multiplier_eq_one_and_abelJacobi_add_petersson_mem_periodLattice`
- `ModularCurve.petersson_mem_periodLattice_iff_re_period_int`

Supporting definitions:
- `ModularCurve.CanonicalDivisorUniformizer`
- `AutomorphicForm.Gamma0FundamentalSet`

These are not included in the 24 pins of this section. Their theorem wrappers and solution bodies must be inspected and pinned in the next pass before the Abel–Jacobi converse dependency graph can be called complete. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## 6.42 Abel–Jacobi converse: canonical-divisor, differential, realization and period-norm support

Section 6.41 left direct custom imports beneath the converse proof. Section 6.42 pins 13 theorem-wrapper/solution pairs and two supporting definitions (28 source pins).

The new theorem pairs cover:
- canonical-divisor existence and Kähler differential generation;
- essential finite type and function-field Riemann–Roch over an algebraically closed constant field;
- a distinguished meromorphic differential with prescribed order;
- realization of the modular-form quotient derivative and its growth bound;
- parabolic-hom dimension and weight-two cusp-form genus/dimension comparison;
- multiplier constancy, norm/Petersson-period correction and the Petersson real-period criterion.

The two definitions supply a place uniformizer with order one and its Kähler dCoord identity, and a finite-covolume Gamma0 fundamental set with compact truncations.

The direct custom imports below these 13 solution bodies are 17 theorem modules and four definitions:
- `AlgebraicCurve.exists_separating_transcendental_of_perfectField`
- `AlgebraicCurve.isCurveOver_ratFunc`
- `AlgebraicCurve.functionFieldRiemannRoch_of_isAlgClosed_of_isCurveOver`
- `ModularCurve.Period_six_mul_finrank_parabolicHoms_add_le_index`
- `ModularCurve.natCard_fixedPoints_S_cosets_Gamma0_eq_nuTwo`
- `ModularCurve.natCard_fixedPoints_ST_cosets_Gamma0_eq_nuThree`
- `ModularCurve.CuspSpace_card_cuspSpace_eq_cuspCount`
- `ModularCurve.exists_cuspForm_coeffMap_diffQExpBar_eq_qExpansion_of_mem_regularDifferentialsBar`
- `ModularCurve.diffQExpBar_injective_of_neZero`
- `AlgebraicCurve.finite_and_finrank_regularDifferentials_eq_genus`
- `CongruenceSubgroup.one_mem_strictPeriods_Gamma0`
- `ModularCurve.exists_cuspForm_petersson_eq`
- `ModularCurve.ComplexPlaceDictionary_multiplier_eq_exp_of_abelJacobi_add_petersson_eq_zero`
- `ModularCurve.integral_petersson_gammaFundamentalSet_eq_sum_conj_period_mul_edgeIntegral`
- `ModularCurve.sum_period_mul_edgeIntegral_eq_zero`
- `ModularCurve.exists_mem_periodLattice_eq_sum_intCast_mul_edgeIntegral_of_isParabolicHom`
- `ModularCurve.exists_isParabolicHom_sum_intCast_mul_edgeIntegral_eq_period`

Supporting definitions:
- `AlgebraicCurve.CanonicalDivisor`
- `AlgebraicCurve.RiemannRochRows`
- `ModularCurve.CuspSpace`
- `ModularCurve.HeckeDifferential`

These imports are listed in data/audit-status.json and remain open for the next pass. Section 6.42 closes only the selected direct layer; it does not close the entire Abel–Jacobi converse graph or S5. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## 6.43 Abel–Jacobi converse: Riemann–Roch, cusp-space and Petersson boundary support

Section 6.42 exposed the canonical-divisor/Riemann–Roch, regular-differential, cusp-space and Petersson-edge dependencies. This section pins 17 theorem-wrapper/solution pairs and six supporting definitions (40 source pins).

The 17 pairs cover:
- separating transcendence, the rational-function curve-over criterion and the Riemann–Roch specialization to that field;
- the period/parabolic-hom dimension-index bound and the two Gamma0 elliptic fixed-point counts;
- cusp-space cardinality, q-expansion realization from regular differentials and injectivity of the differential q-expansion map;
- the genus formula for regular differentials and the strict-period identity for the unit element;
- the Petersson cusp-form representative, multiplier exponential identity and the edge-integral/parabolic-hom period formulas.

The six definitions added here are:
- AlgebraicCurve.CanonicalDivisor;
- AlgebraicCurve.RiemannRochRows;
- ModularCurve.CuspSpace;
- ModularCurve.HeckeDifferential;
- AutomorphicForm.FundamentalDomainVolume;
- AutomorphicForm.SiegelSetCover.

The last two are direct dependencies of the previously pinned Gamma0FundamentalSet definition; its volume theory uses the fundamental-domain volume and Siegel-set cover.

The next source boundary extracted from the 17 solution files and the new definitions consists of 14 theorem imports and seven definitions. Those exact module names are stored in data/audit-status.json and docs/NEXT_SESSION.md. In particular, AutomorphicForm.HyperbolicMeasure is a child of the newly pinned FundamentalDomainVolume definition. The current section does not claim the recursive descendants closed. The Abel–Jacobi converse subtree and broader S5 remain partially source-audited.

## 6.44 Recursive dependencies of the Abel–Jacobi converse residue, q-expansion and Petersson layer

This pass adds 26 theorem-wrapper/solution pairs and nine supporting definitions (61 source pins). The theorem pairs complete the direct residue-theorem/Riemann–Roch bridge, cusp-space normal forms, j-bar local-order and divisor-integrality calculations, differential valuation identities, Dedekind-psi valuation sum, regular-differential membership, q-expansion analytic-order bounds and Gamma0 q-expansion realization, rational-place descent and the Petersson multiplier correction. The definitions provide local residues, algebraic differentials, q-expansion differential, place completion, the v2 local-residue instance, Weil/Kähler differentials, exact fundamental-domain volume, Gamma0 Hecke coefficient homomorphism and algebraic-curve correspondences.

All 61 file paths were resolved against the fixed upstream source tree at commit 6e837e75355538c7f80bab5b956861e86c4eacc2; theorem wrappers have unique matching solution files. Previously pinned paths were removed before insertion. Direct custom imports from the 26 new solution bodies and nine definition bodies yield a new frontier of 26 theorem modules and nine definitions. Their exact names are stored in data/audit-status.json. This section closes only the selected import layer, not the entire Abel–Jacobi converse graph or S5. S5 remains PARTIALLY_SOURCE_AUDITED.

## 6.45 Recursive valuation, q-expansion and Petersson descendants of the Abel–Jacobi converse

Section 6.44 exposed a further group of direct imports from its proof bodies and definitions. This section pins 39 theorem-wrapper/solution pairs and ten supporting definitions (88 source pins).

The new theorem pairs cover the residue-trace completion and rational-function residue theorem; rational-point and elliptic cyclic-subgroup orbit criteria; Weierstrass discriminant, c4/c6 and ramification bounds; local place valuation and differential-coefficient identities; j-bar valuation and Dedekind-psi sums; regular-differential membership and q-expansion coefficients; analytic-order and slash-norm bounds for coefficient-field adjunctions; Gamma0 level-one q-expansion realization; Hecke T2 on omega and rankin-Cohen q-expansion identities; rational-place/constant-field degree and divisor-evaluation criteria; and the period/Petersson chain correction for norm-one multipliers.

The ten new definitions provide inline Dedekind adic valuation, Tate residue currency, canonical local residue instance, EMD data, j-line places, regular differentials, the omega basis, the eigenform ideal, integral cusp-form structure and Eisenstein scattering data.

The 39 wrappers each have a unique solution file, and the 88 source SHAs were resolved from the upstream trees at commit 6e837e75355538c7f80bab5b956861e86c4eacc2. The newly pinned proofs and definitions must now be traversed recursively. This section does not close the Abel–Jacobi converse graph or S5. S5 remains PARTIALLY_SOURCE_AUDITED.

## 6.86 Generic-point stalk maps, scheme-theoretic image and DVR fraction-field criteria

Section 6.86 adds ten theorem-wrapper/solution pairs (20 exact source pins). The selected slice covers:
- generic-point stalk-map surjectivity and isomorphism from quotient representations by sections and reducedness;
- the kernel of a scheme morphism as the vanishing ideal of the closure of its generic image;
- point-specialization and residue-field criteria for prime ideals in stalks;
- open-immersion criteria from dense-range sections, locally quasi-finite morphisms and integrally closed local stalks;
- affine-open criteria for dense opens in Noetherian spectra of dimension at most one;
- local open-immersion neighbourhoods from formally smooth DVR stalk maps and fraction-field hypotheses;
- integrality of flat schemes and generic-fibre pullbacks;
- proper-flat global-sections bijectivity detected after fraction-field base change.

The wrapper statements retain their explicit hypotheses. In particular, the locally quasi-finite open-immersion criterion assumes separated, locally finite type and quasi-compact morphism, reduced source, locally Noetherian target with domain/integrally closed stalks, and a section over a dense open with dense image. The DVR criterion assumes a locally finite type morphism to a locally Noetherian scheme, a DVR source stalk, a nonzero prime uniformizer ideal in the target stalk, a fraction-field identification and formal smoothness. The proper-flat criterion assumes a Noetherian integrally closed domain and a proper flat morphism.

All 20 wrapper/solution mappings are unique and all blob SHAs match the fixed upstream source tree. Their solution bodies expose six helper theorem/proof pairs and one supporting definition. The helper set includes stalkwise integrally-closed sections, a local flat/DVR fraction-field map criterion, open immersion from an isomorphism on a stalk, proper global-sections finiteness, flat pushout of global sections, and the Cech finite-unit theorem for proper schemes. The Cech definition is OrderedAffineCoverCech; it reuses the already pinned TwoAffineOpenCover. These are the next source-audit items. This is source-import coverage only, not a replay of the external Lean build. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## 6.87 Cech and proper global-sections helpers for generic-image criteria

Section 6.86 exposed six theorem/proof pairs and one definition beneath its proper/fraction-field and open-immersion criteria (13 source pins).

The six theorem pairs provide:
- integrally closed affine sections from integrally closed stalks on an integral scheme;
- bijectivity of a flat local algebra map between fraction-ring models of a DVR;
- an open-immersion neighbourhood from an isomorphism on a stalk and local finite type;
- finite global sections for a proper scheme over a Noetherian ring;
- the global-sections pushout for a flat base change over a compact quasi-separated scheme;
- Cech finiteness of the unit O-module presheaf for a proper morphism.

The supporting definition OrderedAffineCoverCech records the finite ordered affine cover, its finite intersections, face maps and restriction data; it reuses the already pinned TwoAffineOpenCover definition.

The theorem statements retain their hypotheses. The DVR map lemma assumes a Noetherian local source, a DVR domain target, compatible fraction fields, a local flat algebra map, injectivity and a nonzero prime principal ideal. The Cech finite-unit theorem assumes a Noetherian base, a proper morphism to its affine spectrum and a finite ordered affine cover. The finite-global-sections theorem assumes properness over a Noetherian ring; the flat pushout theorem assumes the scheme is compact and quasi-separated and the base algebra is flat.

All 13 source paths and blob SHAs match the fixed upstream tree, and each theorem wrapper has one unique solution file. The six solution bodies and the Cech definition contain no sorry/admit or project-local axiom declarations. Their only next unpinned custom import is the theorem/proof pair CechFinite_of_isProper; that pair in turn exposes four induction/helper pairs and the OModulePresheafConstructions definition. These are the next source-audit items. S5 remains **PARTIALLY_SOURCE_AUDITED**.

## 7. Construction of the global Neron extension by component charts

### 7.1 The chart index is finite

The gluing index is the formal component group Phi = componentGroup(O.width). Its finiteness is proved from the graph-theoretic Kirchhoff count: the cardinality of the component group equals a positive Kirchhoff count when the graph has vertices. The empty-index edge case is handled separately by a subsingleton result. Thus Phi is finite, and the construction uses a genuinely finite open cover rather than an assumed finite indexing set.

### 7.2 Generic-fibre representatives and transition translations

The construction first forms the base-changed Jacobian model X over the valuation ring of the inertia-fixed field and its generic fibre G_K. The fixed-field descent theorem identifies generic-fibre points of X with inertia-invariant points of J0(N0p), compatibly with addition. A choice of representative y'_phi for every class phi in Phi is made with O.comp(y'_phi)=phi; their generic-fibre images give chart representatives y_phi.

For each pair (phi,psi), the difference of representatives has component class zero. The theorem comp_eq_zero_iff_exists_schemeHomOver_shGenLift_eq supplies a section c_{phi,psi} over the fixed-field valuation ring whose generic fibre is the correction term
\[
y_\phi+y_\psi-y_{\phi+\psi}.
\]
The generic transition from chart phi to chart psi is translation by y_phi-y_psi. The proof constructs an isomorphism t_{phi,psi} on the generic pullback and proves:
- t_{phi,phi} is the identity;
- t_{phi,psi} composed with t_{psi,chi} equals t_{phi,chi};
- the transition is compatible with the chosen chart maps to the base.

The scheme-gluing theorem then produces a scheme N and open immersions e_phi:X to N satisfying the transition pullback squares and covering N.

### 7.3 Separatedness is proved across different component charts

Separatedness is checked using the finite chart cover. For identical chart indices, the chart map is an open immersion. For phi not equal to psi, the difference point y_phi-y_psi has nonzero component class, so the earlier no-extension result rules out a section over the valuation ring extending that generic-fibre difference. The relative-group-law lemma converts this non-extension condition into a closed-immersion statement for the overlap map. The chartwise closed-immersion criterion then proves that the diagonal of N is closed, hence N to Spec(R_inv) is separated.

The proof also checks that distinct charts cannot meet at the closed point: an intersection point would lift through the pullback square to the generic fibre, contradicting the fact that the generic-fibre inclusion of a DVR is not the closed point. This is the exact geometric input used later to define the component map.

### 7.4 The relative group law is glued, not assumed

The source module exists_relativeGroupLaw_glued_charts_mul_eq constructs the multiplication morphism by gluing the chartwise products corrected by c_{phi,psi}. It then constructs the identity chart and inverse charts. Associativity, commutativity, the identity laws and inverse cancellation are verified on the generic fibre and transported to the full model using flatness and separatedness (generic-fibre restriction is injective for these test schemes).

The result is a commutative relative group law L_N on the glued model N, compatible with the original group law on the open chart e_0. Thus the global group structure is a proved output of the chart construction.

### 7.5 The component map is recovered from unique chart membership

After the chart cover is constructed, the auxiliary theorem exists_spec_glued_charts uses the local homomorphism from the fixed-field valuation ring into the original valuation ring and the fact that different charts do not meet the closed point. Every A-valued point of the glued model therefore belongs to a unique chart index phi. This defines
\[
\mathrm{specN}:N(A)\longrightarrow\Phi.
\]
The theorem proves:
- specN(s)=phi exactly when s factors through chart e_phi;
- specN is additive for the glued group law;
- specN is surjective.

For the chart-zero index, the factorization criterion identifies the kernel with the sections coming from the original Jacobian model. The outer exists_neronGlue theorem packages this as the exact kernel statement in NeronExtension.

### 7.6 Smoothness, finite type, quasi-compactness and the Neron mapping property

Smoothness and locally finite type are checked locally on the open chart cover, since each chart is the original smooth Jacobian model after base change. Quasi-compactness is obtained from the finite open cover indexed by the finite component group and the quasi-compactness of each chart.

The exists_neronGlue theorem also proves surjectivity of generic-fibre restriction for the identity test scheme: every generic-fibre point of the glued model is represented in one of the charts and hence comes from the original Jacobian model. This is a distinct property from the later Neron mapping property.

The Henselian criterion then supplies the full Neron model property. Its proof is structured as follows:
1. For a smooth quasi-compact test scheme, generic-fibre restriction is injective because the test scheme is flat and the target is separated; the proof uses scheme-theoretic dominance of the generic fibre.
2. Surjectivity is first established locally around each point using smoothness, the assumed generic-fibre surjectivity, Henselianity and algebraic closedness of the residue field.
3. A relative-group-law argument extends the diagonal difference of local lifts; the local lifts are thereby adjusted to agree and glue on open subsets.
4. Quasi-compactness turns the local extensions into an extension over the whole test scheme.
5. The Neron uniqueness predicate for arbitrary smooth test schemes is then obtained from the quasi-compact case.

This separation is important: exists_neronGlue constructs the global group model and proves generic-fibre surjectivity; the Henselian criterion proves the Neron mapping property. The two claims are not conflated.

### 7.7 Remaining transitive boundary

The previous pass mapped the chart-gluing, component-map, group-law and Neron-property mechanisms but did not pin every direct source import in the component-group/Kirchhoff arithmetic and the outer Neron-glue wrapper chain. This pass now pins the immediate custom definitions, theorem wrappers, solution modules and the shared Lean utility used by those wrappers. The remaining work is transitive rather than a missing direct custom import:
- deeper Mathlib PID/free-module, dual-basis, quotient-cardinality and determinant dependencies beneath the component-group order formula;
- deeper Mathlib scheme-gluing and pullback infrastructure and the relative-group-law correction/overlap closed-immersion arguments;
- smooth-neighbourhood extension, diagonal-difference extension and quasi-compact gluing under the Neron criterion;
- the full construction of the original Jacobian chart model and its Hecke/monodromy data.

The finite-flat Hopf, abq-fibre and Chebotarev/Eisenstein obligations also remain. S5 therefore remains **PARTIALLY_SOURCE_AUDITED**.


### 7.8 Component group, Gram map and the Kirchhoff determinant

The component group is defined algebraically from the character lattice. For a finite vertex type iota, the character lattice is the kernel of the degree-sum map from integer-valued functions on iota to the integers. The weighted pairing is the finite sum of e(x)D(x)D'(x), and the Gram map sends a character to the corresponding linear functional on the lattice. The component group is the quotient of the dual lattice by the range of this Gram map.

The injectivity proof uses the positivity hypothesis 0 < e(x) for every vertex. If the Gram map sends D to zero, evaluation at D gives sum_x e(x)D(x)^2 = 0. Each summand is nonnegative, so every coordinate vanishes. This is the exact input used by the component-group-order definition to transport a basis of the character lattice to a basis of the Gram-map range.

The cardinality/determinant theorem then applies the finite free-module quotient formula after a basis change. A second theorem switches to the difference basis indexed by an equivalence Option(kappa) ≃ iota. With one vertex x0 omitted, the marked Gram matrix has diagonal entries e(y)+e(x0) and off-diagonal entries e(x0). The diagonal-plus-constant determinant identity expands this determinant into the sum of products over all vertices except one. By definition this is the Kirchhoff count K_e = sum_x product_{y != x} e(y). Thus the source proof establishes that the component-group cardinality equals K_e, not merely an inequality or an abstract finiteness assertion.

The finite-component-group proof treats both cardinality cases separately. If the vertex type is empty, the component group is subsingleton. If it is nonempty, positivity of all weights makes the Kirchhoff count positive; equality of cardinalities then proves finiteness. The immediate custom source chain is now pinned from the character-lattice/component-group definitions through Gram-map injectivity, basis/quotient determinant, difference-basis matrix evaluation and the Kirchhoff-count theorem.

### 7.9 Direct Neron-glue and unique chart-index imports

The outer theorem wrapper for JZeroNeronObjectAtP.exists_neronGlue is now pinned alongside its solution module. The solution's immediate non-library definition imports are the Neron-extension data, the relative group-law structure, the endomorphism-extension infrastructure and the generic-fibre open-immersion/DVR interface; these definitions are now individually pinned.

The component-map construction needs a unique chart index for a point over the original valuation ring. Its proof is not inferred from the chart cover alone. The local-ring lifting theorem takes the image of the closed point of Spec(A'), chooses an open chart containing that point, and uses the specialization relation to show the image of the whole local spectrum remains in that open. The open-immersion lifting property gives a factorization through the chart. Uniqueness follows from the explicit hypothesis that two distinct charts cannot both contain the image of the closed point. This is the missing theorem-wrapper/solution pair imported by the spec_glued_charts proof; both are now pinned.

### 7.10 Exact pin scope and remaining boundary

This pass adds 22 exact source pins in the external FLT repository: the six component-group/relative-group-law/Neron definitions, the determinant/Kirchhoff and Gram-map theorem/proof modules, the Neron-glue wrapper, the unique chart-index wrapper/solution, and P2M/Util.lean. The utility file is pinned because it implements the Lean elaborator/tactic macros used by the wrappers, including p2m_exact_reverting; the tool implementation is source context and is not treated as an additional mathematical axiom.

The upstream lake-manifest.json at the pinned FLT commit points to Mathlib commit db584cd6d46c92f209a44c0f1c829460d327499d. The 15 explicit Mathlib imports used by this component-group and chart-gluing subgraph are now pinned under the separate mathlib-external-flt source entry. Mathlib files are not mixed into the FLT repository's S5.source_paths; their repository and commit are recorded separately.

The immediate custom import edges for this Section 7 subgraph are now recorded. This does not recursively audit Mathlib's own imports, the broad import Mathlib umbrella, all definitions below the Neron carrier, or every downstream algebraic-geometric and commutative-algebra dependency. The upstream formalization has not been rebuilt here. S5 remains PARTIALLY_SOURCE_AUDITED.


## 8. Henselian local extension and diagonal-difference descent

### 8.1 Local extension at a closed-fibre point

The local extension theorem is applied at a point eta of a smooth, quasi-compact test scheme T over a DVR R, with image the closed point of Spec R. Its specialization hypothesis says that eta is the only point of the closed fibre specializing to eta. The proof does not infer extension from smoothness alone.

It first proves that T is locally Noetherian, reduced and Noetherian, and that the stalk at eta is a DVR. It then chooses an affine, integral, compact open neighbourhood G of eta with the property that eta specializes to every point of the closed fibre lying in G. The irreducible-component argument removes the other components of the closed fibre from this neighbourhood.

The Henselian-local input is the density theorem for sections of a smooth scheme when the residue field is algebraically closed. It supplies a dense set of closed-fibre points that are images of sections Spec R to G. At each such section, the assumed surjectivity of generic-fibre restriction for the identity test scheme lifts the generic-fibre point to the target model. These lifts give pointwise extensions on a dense subset. The dense-extension theorem then gives an open neighbourhood on which the map extends. A final opens-range repackaging produces the required neighbourhood of eta in T.

### 8.2 From local extensions to an open extension

The local-to-open theorem treats the closed fibre as a Noetherian topological space with finitely many irreducible components. It chooses the generic point of each irreducible component and applies the local result there. It also includes the generic fibre, which is already covered by the original generic-fibre map. The union of these opens gives an open V that contains the generic fibre and meets every irreducible component of the closed fibre. The local extensions agree on overlaps because generic-fibre restriction is injective for flat test schemes when the target is separated. The morphisms therefore glue over V.

The later uniqueness theorem for arbitrary smooth test schemes uses an affine open cover. It first obtains extensions on every affine chart using the quasi-compact case. On chart intersections, flatness and separatedness force the extensions to agree because their generic fibres agree. The affine-chart morphisms then glue to a unique global extension.

### 8.3 Extending the diagonal difference

Given an extension v over an open V containing the generic fibre and meeting every irreducible component of the closed fibre, the relative-group-law theorem constructs the greatest open subset W of T×_R T on which the difference of two pulled-back copies of v extends. The required target section d on W is the diagonal-difference datum.

The proof that W contains the entire diagonal is dimension-theoretic. If a diagonal point q were outside W, it passes to the irreducible component of T×_R T containing q. Smoothness over a DVR gives domain and integrally closed stalks on that component. A rational map from that component to an affine neighbourhood of the identity has q outside its domain. The rational-map specialization theorem then produces a specialization z of q whose stalk has Krull dimension at most one. Regular-local and Cohen-Macaulay height/depth identities supply the dimension estimates needed in that step. The dimension-one stalk membership theorem forces z into V, and the choice of V meeting every closed-fibre component contradicts the assumed failure of extension. Hence the diagonal lies in W.

### 8.4 Descent from diagonal-difference data

Once W contains the diagonal, the global-extension theorem constructs an open Z inside T×_R T using W and the second projection to V. The first projection p:Z→T is a flat, locally finitely presented cover. The group law combines the diagonal-difference section d with v to define a candidate map on Z.

The proof checks equality of the two pullbacks of this candidate to Z×_T Z. It first verifies the equality on a dense open subset, then uses reducedness of the kernel pair and separatedness of the target to extend equality globally. Since schemes are sheaves for the fppf topology, the compatible morphism descends along p to a global map T→A. This is the global extension used in the Henselian Néron criterion.

### 8.5 Remaining boundary

This pass maps the central proof mechanisms for the local section-density argument, the finite irreducible-component open cover, the regular-local/Cohen-Macaulay dimension estimate, and the fppf descent step. It does not close all transitive imports below the smooth-stalk, Henselian-density, rational-map, regular-local and Cohen-Macaulay theorems; the original Jacobian chart model and the earlier finite-flat, abq-fibre and Chebotarev/Eisenstein branches also remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 9. Henselian lifting, graph-image extension and Hartogs continuation

### 9.1 The density input is reduced to closed points and Hensel lifting

For a locally finite-type scheme over an algebraically closed field, the set of closed points is dense because the scheme is Jacobson. Every closed point is the image of a rational point over the algebraically closed field. In the application, the closed fibre of a smooth scheme over the Henselian valuation ring is first treated as a smooth scheme over the algebraically closed residue field. A point of this closed fibre gives a residue-field section; the Henselian lifting theorem then lifts that section to a section over the valuation ring.

The ring-level Henselian lifting proof is explicit. For a standard-etale presentation over a multivariable polynomial algebra, lift the polynomial variables arbitrarily through the surjective residue map, then use the Hensel root-lifting theorem at a simple root: the defining polynomial vanishes modulo the maximal ideal and its derivative is a unit there. For a general smooth finitely presented algebra, localize at an element outside the prime kernel to obtain a standard-etale presentation; the chosen residue-field homomorphism extends to that localization because the inverted element maps to a unit. An etale algebra is reduced to the standard-etale case by the etale-local presentation theorem. The smooth algebra is treated by the standard smooth local presentation and a tensor-product etale algebra.

Thus the density of integral sections used in Section 8 is the combination of a Jacobson closed-point theorem and a concrete Henselian algebra-lifting argument; it is not an unrestricted assertion that every closed-fibre point automatically lifts without the smoothness and Henselian hypotheses.

### 9.2 Pointwise graph lifting and scheme-theoretic image

The pointwise-to-open extension theorem forms the graph of the generic-fibre morphism inside the pullback of source and target over the generic field. For each point of the dense set D, a valuation-ring point in the pullback supplies a map whose generic point lies in the range of this graph. Because the source is integral and the graph map is quasi-compact, its scheme-theoretic image is a closed integral subscheme. If the source of the pointwise map is reduced, kernel containment proves that the map factors through the scheme-theoretic image. A specialization/closure theorem then shows that the selected closed-fibre point lies in the image of the graph projection.

The resulting point in the graph image is the input for the local extension theorem. This separates two tasks: first prove that the graph image contains the special point; then extend the generic-fibre morphism near that point.

### 9.3 The graph-image extension is a birational local argument

The graph-image extension theorem uses:
1. The generic-fibre graph is an immersion and quasi-compact, so its scheme-theoretic image is integral.
2. The projection of that image to the integral source has the same generic point and induces an isomorphism on the generic-point stalk. This is the birational input.
3. At the selected special point, the source stalk is a DVR. The generic-point stalk isomorphism propagates to this DVR stalk: fraction-field comparison gives injectivity, while the DVR valuation argument gives surjectivity.
4. The inverse stalk map defines a morphism from the spectrum of the source stalk into the graph image. The fromSpecStalk spreading-out theorem extends that stalk morphism to an open neighbourhood.
5. The resulting local morphism projects to the identity on the source and therefore gives the desired extension of the original generic-fibre map over that open neighbourhood.

This is the local bridge used after pointwise image membership in Section 8. It is not a global extension theorem by itself.

### 9.4 The affine Hartogs theorem behind rational-map continuation

For an integral locally Noetherian scheme X with integrally closed stalks and an affine target Y, the repository proves:
if an open V contains every point x for which the stalk Krull dimension is at most one, then every morphism V→Y extends uniquely to X.

On an affine X, the proof reduces to the following ring statement. A section on V gives an element of the function field. For every height-one prime p, the corresponding point lies in V, so the element has a denominator representation with denominator outside p. In a Noetherian integrally closed domain, such a fraction belongs to the domain if it is regular at every height-one prime. The formal proof selects an associated prime of the principal denominator quotient; normality makes its localization a DVR, hence this associated prime has height one. The assumed local representation then contradicts the denominator being non-divisible. Thus the section extends over the affine whole.

For a general X, the proof constructs integral affine neighbourhoods using the domain property of the stalks, proves the affine result on each piece, and glues the unique extensions. Uniqueness on intersections follows from agreement on a nonempty dense open in an integral scheme.

### 9.5 The rational-map obstruction uses the contrapositive

The rational-map lemma starts from a point x outside the domain of a rational map on an integral, locally Noetherian scheme with integrally closed stalks. If every point outside the domain specializing to x had stalk dimension greater than one, the complement of the rational-map domain would avoid the entire codimension-one locus on a suitable open neighbourhood of x. The affine Hartogs theorem would then extend the rational map across that neighbourhood, contradicting x being outside its domain. The proof makes this reduction precise by choosing a minimal prime of the closed complement in an affine neighbourhood and removing the finitely many other minimal components. It therefore produces a specialization z outside the domain with stalk Krull dimension at most one.

This is the dimension-theoretic input used in Section 8 to prove that the diagonal lies in the open locus where the relative group-law difference extends.

### 9.6 Remaining transitive boundary

The mechanisms above are now mapped through their immediate theorem wrappers and proof files. The direct proof nodes for dense generic-point range, Henselian lifting from smoothness at the kernel, and the associated-prime local DVR criterion are now explicitly pinned as well. The remaining unclosed imports include:
- the deeper Mathlib standard-etale presentation and etale-local root-lifting foundations;
- the underlying normality, associated-prime and DVR-localization facts below the now-pinned local DVR criterion;
- the deeper Mathlib and `P2M.Util` infrastructure beneath scheme-theoretic image and fromSpecStalk spreading-out;
- the full local-to-global patching of affine-target morphisms and the underlying Noetherian/normal-scheme facts.

The component-group, Néron chart, finite-flat Hopf, abq-fibre/degeneracy and Chebotarev/Eisenstein branches remain as previously listed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


### 9.7 Direct imported proof nodes closed in this pass

Three direct import edges below Section 9 are now included in the source registry:

- The specialization-to-range proof imports `IrreducibleSpace.genericPoint_mem_range_of_denseRange`. Its proof uses Noetherian finiteness of irreducible components, quasi-sobriety and irreducibility of the target to force the target generic point into the range of a dense continuous map.
- The Henselian smooth-at lifting proof reduces a finite-presentation algebra map with prime kernel and smoothness at that kernel to a standard-etale localization of a multivariable polynomial algebra. It constructs a tensor-product etale algebra, invokes the already-pinned Henselian etale lift, and restricts the result back to the localized algebra.
- The normal-local DVR criterion assumes a Noetherian integrally closed local domain and that the maximal ideal is associated to the principal quotient by a nonzero element. Its proof turns the associated-prime condition into a radical-colon relation, replaces it by an exact colon relation, and proves the maximal ideal principal; the DVR characterization then applies.

For each edge, both the theorem wrapper and its `P2M/Sol` proof module are pinned by exact upstream blob SHA in `data/source-pins.json` and listed in the S5 machine-readable source paths. These are immediate import-level closures only; the deeper Mathlib algebraic and Noetherian infrastructure remains part of the open boundary.


## 10. Proof-level detail of the Henselian and normal-domain criteria

### 10.1 The smooth residue map is lifted through the local etale presentation

The smooth-at lifting theorem has the following formal input: R is Henselian local, S is a finitely presented R-algebra, φ:S→k is an R-algebra map to the residue field, and the prime kernel of φ is a point where S is smooth over R. Smoothness at that prime gives an element g outside the kernel such that S_g has a standard-etale presentation. Because φ(g) is nonzero in the residue field, it is a unit and φ extends to S_g.

The standard-etale proof first lifts the polynomial coordinates to R using surjectivity of R→k. The defining polynomial has a root modulo the maximal ideal, and its derivative at that root is a unit. The Henselian polynomial theorem produces an actual root with the same residue. The universal property of the standard-etale pair then gives the required algebra map to R. The map is restricted from S_g to S. The smooth-algebra theorem uses the standard smooth presentation as an etale algebra over a polynomial algebra; tensor product base change preserves etaleness, so the same residue-lifting theorem applies after the polynomial coordinates are lifted.

### 10.2 Associated primes of a principal quotient localize to DVRs

Let B be a Noetherian integrally closed domain, x≠0, and P an associated prime of B/(x). The associated-prime witness gives a class represented by y such that
\[
P=\sqrt{(x):y}.
\]
After localizing at P, B_P is still Noetherian, local and integrally closed, and its maximal ideal is the radical of the colon ideal generated by y. A Noetherian power argument strengthens this to an exact colon equality: choose the least k with m^k contained in (x):y, take s in m^(k−1) outside that colon, and replace y by sy. The result is
\[
m=(x):(sy).
\]

The local DVR theorem then uses the exact colon identity. For every m' in the maximal ideal there is b(m') with m'·(sy)=x·b(m'). There are two cases:
- If some b(m') is outside the maximal ideal, it is a unit. The relation expresses x as sy times a new element n in the maximal ideal; cancellation by sy then shows every element of m is divisible by n. Thus m=(n), and the Noetherian local non-field criterion gives a DVR.
- Otherwise every b(m') lies in m. In the fraction field K of B, let z=(sy)/x and let N=m·B⊂K. The relation shows zN⊆N. The module N is finitely generated and nonzero, so the determinant trick makes z integral over B. Integral closedness gives z∈B, which implies sy∈(x), contradicting the colon identity because 1∉m.

Consequently B_P is a DVR. Its dimension is one, and the localization dimension formula identifies this with height(P)=1. This is the precise chain behind the associated-prime height-one theorem used in the Hartogs criterion.

### 10.3 The fraction-field criterion is a denominator-ideal argument

For x=a/b in the fraction field of a Noetherian integrally closed domain B, assume that at every height-one prime P there is a representation x=r/s with s∉P. If b does not divide a, the class of a in B/(b) is nonzero. Noetherianity supplies an associated prime P of B/(b) containing the annihilator obstruction. The preceding argument gives height(P)=1. The local representation at P gives s·a=b·r, so s annihilates the class of a modulo b. But s∉P, contradicting that the annihilator is contained in P. Therefore b divides a and x belongs to B.

### 10.4 The scheme-level extension is a sheaf-local application

For an integral affine open X₀, the stalks of the structure sheaf are localizations of Γ(X₀,O). If all stalks are integrally closed, the global section ring is integrally closed by localization at maximal ideals. The open V contains every point whose stalk dimension is at most one, so the associated height-one primes lie in V. A section over V is consequently regular at all height-one primes and extends uniquely to Γ(X₀,O) by the preceding fraction-field criterion.

A morphism V→Y with Y affine is a ring homomorphism into Γ(V,O); extending the induced map on global sections gives the unique morphism X₀→Y. On a general locally Noetherian source, integral affine neighbourhoods cover the source and the local extensions glue uniquely because they agree on the dense generic point of each integral overlap.

This is the exact codimension-one algebra used to extend the diagonal-difference rational map across the diagonal in Section 8. The theorem is not a claim that arbitrary rational maps to arbitrary non-affine targets extend across arbitrary closed subsets.

### 10.5 Remaining boundary beneath these criteria

The local proof mechanisms are now recorded down to their direct commutative-algebra steps. Remaining imports include the general standard smooth presentation theorem, the Henselian polynomial lifting theorem itself, associated-prime existence in Noetherian modules, the determinant trick library theorem, integral-closedness under localization, and the sheaf/affine-cover gluing machinery. The broader component-group, Néron chart, finite-flat Hopf, abq-fibre/degeneracy and Chebotarev/Eisenstein obligations remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 11. Cech finite-proper induction support (§6.88)

### 11.1 Root theorem and proof decomposition

The source theorem `OModulePresheaf.cechFinite_of_isProper` has the explicit contract: `[CommRing R]`, `[IsNoetherianRing R]`, a proper map `π : V ⟶ Spec R`, a coherent and quasicoherent `OModulePresheaf π`, and an ordered affine cover `K`; the conclusion is `F.CechFinite K`. The proof is not a one-line properness shortcut. It invokes Noetherian induction over closed supports and reduces each nonempty step to an integral closed subscheme. Closed-immersion pushforward identifies Cech finiteness with that on the preimage cover, while the integral case is discharged for the unit presheaf using a strict-support induction hypothesis.

### 11.2 Four helper interfaces

- `cechFinite_of_forall_integral`: converts an induction hypothesis on smaller closed supports plus the integral closed-subscheme case into Cech finiteness for all coherent, quasicoherent modules supported on any closed subset.
- `cechFinite_pushforward_iff`: for a closed immersion, identifies Cech finiteness of the pushforward with Cech finiteness on the preimage ordered affine cover; its solution uses the explicit cochain equivalence.
- `cechFinite_unit_of_isIntegral_of_ih`: for a proper integral scheme over a Noetherian base, proves Cech finiteness of the unit presheaf from a strict-support induction hypothesis. Its solution delegates to the Leray/projective-Cech construction.
- `cechFinite_preimage_of_ih`: transports the induction hypothesis to the vanishing-ideal closed subscheme and its preimage cover; strict containment of the support is part of the contract.

### 11.3 Supporting definitions and remaining custom imports

`OModulePresheafConstructions` defines products, powers, zero, restrictions, kernels, images, cokernels, short exact sequence data, pushforward and pushforward-unit constructions. `OModulePresheafHom` defines the morphism, affine-morphism, exact-sequence and cochain-map layer. The latter imports `OrderedAffineCoverCech`, already pinned in §6.87; this two-definition path therefore closes without adding another copy of the cover definition.

The root solution's direct project imports are covered by this section's four helper pairs and `OModulePresheafConstructions`. Recursing into their solution headers reveals 23 unpinned project imports: (i) eight ideal-filtration, devissage, ideal-power quotient, coherence/quasicoherence/support and affine-SES imports; (ii) one cochain-equivalence theorem; (iii) fourteen Leray double-complex, projective-cover, Chow data, spectral-sequence and Cech-SES imports. These are the next source-audit boundary; they are not part of §6.88 and may reveal further dependencies.

All twelve files in §6.88 have exact blob pins checked against `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. Source-text scanning found no `sorry`, `admit` or local `axiom` tokens in the checked wrapper, solution and definition files; no external Lean build or kernel replay was performed. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 12. Ideal-power quotient, Chow/Leray and spectral-sequence support (§6.89)

### 12.1 Ideal filtration and Cech devissage

The ideal-filtration definition constructs the annihilator condition, the ideal sections on opens, restriction maps, ideal powers and the successive quotient presheaves. The theorem layer records preservation of coherence, quasicoherence and closed support under these quotients. The Cech-finiteness reduction requires Cech finiteness at every ideal-power quotient stage; the Noetherian/local hypotheses and support conditions remain explicit. The integral pushforward helper then combines the unit-presheaf case with an induction hypothesis for smaller supports and uses affine short exact sequences to transfer Cech finiteness.

### 12.2 Affine exact sequences and cochain transport

The left- and middle-term affine short-exact-sequence lemmas require separatedness and a Noetherian base, with Cech finiteness of the other two terms as hypotheses. The cochain-equivalence theorem requires degreewise linear equivalences commuting with the Cech differentials; it transports the Cech-finiteness predicate and does not manufacture finiteness without that chain-map compatibility.

### 12.3 Chow and projective Leray construction

The source slice pins existence of Chow data for a proper integral scheme and passage to projective Chow data, a standard ordered affine cover of projective space, and the unit-presheaf Cech-finiteness theorem for a closed immersion into projective space. The Leray layer supplies total-complex and E2-page cohomology equivalences, plus coherence, quasicoherence and support bounds for the relative cohomology presheaf under the stated proper/separated/Noetherian assumptions. A short exact sequence built from the Chow/Leray presheaf then feeds the affine exact-sequence Cech lemmas.

### 12.4 Spectral-sequence finite-generation input and next frontier

The double-complex layer pins boundedness and the finite-generation theorem for the q=0 E2 row under finite-generation assumptions on the abutment and positive-q E2 terms. These remain formal inputs with the hypotheses in their wrappers; the source map does not assert a global spectral-sequence convergence theorem beyond those contracts.

This section adds 43 exact pins: 20 theorem-wrapper/solution pairs and three definitions. Their direct imports expose 21 further custom modules; `Def_AlgebraicGeometry_ProjSpace` is already pinned, while the other twenty modules remain open. Their exact paths and blob SHAs are listed in `docs/NEXT_SESSION.md`. These are direct import headers only, not a transitive-closure claim. No Lean replay was performed; S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 13. Ordered affine-cover, Leray and projective Cech foundations (§6.90)

### 13.1 Bicomplex and restricted ordered covers

The new `DoubleComplex.Bounded` structure packages a first-quadrant double complex with horizontal and vertical differentials, each square-zero, commuting with one another and vanishing outside a finite bound. `OModulePresheafLerayBicomplex` builds the Leray bicomplex, the degree-indexed relative cohomology presheaf and the restriction-to-preimage ordered cover interface. `OrderedAffineCoverOf` is a finite linearly ordered affine cover of a specified open subset and supplies its Cech cochains, differentials and augmentation.

### 13.2 Cech and affine short exact sequence layer

The theorem layer establishes the Cech differential square-zero identity; existence of connecting homomorphisms with the expected kernel/range exactness relations for affine short exact sequences; and Cech finiteness of the right term from finiteness of the first two terms over a Noetherian base. It also proves the local affine-open exactness kernel/range criterion for the ordered-cover Cech complex. The hypotheses are retained in the wrappers, including separatedness, Noetherianity, properness, integrality and coherence where applicable.

### 13.3 Ideal-power, integral-support and Proj interfaces

The source slice includes a local nilpotence/annihilation bound for sufficiently high powers of the vanishing ideal acting on a coherent, quasicoherent presheaf supported on a closed subset, generic freeness on a basic open in the integral proper support case, coherent/quasicoherent cokernel lemmas, and the implication from irreducible closed support to an integral vanishing-ideal subscheme. The projective-space maps are shown to form a pullback square under base change, with the coordinate basic-open preimage formula.

### 13.4 Leray and projective Cech finite generation

The Leray theorem contracts cover vertical-differential compatibility with the bi-augmentation, exactness of horizontal rows, a degree-zero relative-presheaf identification, and affine-open objectwise equivalences with preimage Cech cohomology. The projective Cech graded-module theorem gives finite cohomology under a finitely generated graded-module hypothesis over a Noetherian ring. These are theorem-level interfaces with their explicit assumptions; this source audit does not extend them to an assumption-free finiteness claim.

The 17 paired solution files were inspected; no `sorry`, `admit` or local `axiom` tokens were found by source-text scan. Their source headers expose nine further theorem wrappers: two ordered-cover augmentation exactness lemmas and seven projective-Cech graded-module/cohomology results. The next audit must inspect those paired solution bodies and then recurse. The 37 source blob SHAs in this section were checked against the immutable source trees. No external Lean build was performed; S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 14. Projective Cech twist and graded-module closure (§6.91)

### 14.1 Definitions

`ProjSpaceCech.Twist` defines integer exponent vectors, negative-coordinate support, monomial sections, restrictions, Cech differentials and twist cohomology. `ProjSpaceCech.GradedModule` defines a graded module with commuting polynomial-variable actions, graded sections, monomial multiplication, the projective Cech complex, cohomology, morphisms and finite presentations. The graded-module definition imports the twist foundation; the twist definition itself imports Mathlib only.

### 14.2 Ordered-cover augmentation and graded-module finite generation

For an ordered affine cover of an open subscheme, the augmentation is injective and its image equals the kernel of the degree-zero Cech differential under the stated separatedness and affine-cover assumptions. For graded modules, the Cech differential squares to zero. A finite presentation reduces finite generation of cohomology to the finite free term and the next-degree cohomology of the presentation kernel; the kernel is finitely generated over the Noetherian polynomial ring. Product cohomology is equivalent to the product of cohomologies, yielding the finite-generation statement for finite products of graded-free modules.

### 14.3 Twist comparison and import closure

The twist Cech complex is linearly equivalent in cohomology to the corresponding graded-free module model. Its differential squares to zero and its cohomology is finite under the stated Noetherian assumptions. The eleven theorem wrappers and their paired solution bodies were recursively inspected. Their custom imports reduce to the eleven wrappers themselves, the two definitions above, and previously pinned OrderedAffineCoverOf, OModulePresheaf/utility and Cech modules. No further unpinned custom import was identified within these solution bodies. This closes the inspected Cech/Leray/Proj import branch, not the whole S5 audit; broader Hecke/norm/Frobenius, Hartogs/fppf, literature comparison and external Lean replay remain acceptance obligations.

All 24 source blob IDs were checked against the immutable upstream trees. The source-text scan found no `sorry`, `admit` or local `axiom` tokens in the checked wrappers, solutions and definitions. No external Lean build or kernel replay was performed; S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 15. Hecke divisor-action inertia degree (§6.92)

The theorem `ModularCurve.inertiaDegAlong_eq_one_laurentBaseChange` has the contract: for algebraically closed `L`, an integral algebra homomorphism `φ` between the Laurent-base-change modular-function fields, and a target place `W`, prove `W.inertiaDegAlong φ hφ = 1`. The solution uses the identity `W.restrict.deg * W.inertiaDeg = W.deg`; the imported algebraically-closed place theorem supplies `W.deg = 1`, so the natural-number factor is one. The wrapper's only custom definition import is `Def_ModularCurve_HeckeOperator`; its solution additionally imports the full modular-function-field equality, the Laurent-base-change field equality and the degree-one place theorem. All three were already pinned.

This exact pair closes the only missing custom module observed in the source header of `ComplexPlaceDictionary.heckeDivBar_single_pt`. A source-header audit of the selected Hecke map-domain and `heckeInputsAlong_of_prime` dependency files found the other direct custom imports already pinned. This is an import-coverage result, not a proof of the full Hecke divisor relation or prime-level norm claim. The degree/extension hypotheses remain explicit. S5 remains PARTIALLY_SOURCE_AUDITED.


## 16. Hecke divisor-map content and prime-level inputs (§6.93)

Let `c : ℍ →₀ ℤ` have degree zero after mapping through the complex-place dictionary. The map-domain theorem defines a lift homomorphism by assigning to a point `τ` the finite sum of its Hecke-matrix translates, with the diagonal translate present exactly when `ℓ ∤ N`. The pointwise `heckeDivBar_single_pt` theorem identifies the image of this lift under `Finsupp.mapDomain D.pt` with `heckeDivBar` of the mapped divisor, and the additive-homomorphism extensionality argument extends this to all finitely supported divisors.

The Abel–Jacobi relation is reduced to a primitive of a weight-two cusp form. `periodAlong_eq_sub` expresses the period integral as the primitive's endpoint difference. The derivative of the Hecke-translated primitive is the Hecke action on the cusp form. Subtracting the dual Hecke action leaves the value of the lifted primitive at the base point, and additive extension makes this correction proportional to the total coefficient sum of `c`. The dictionary-place degree-one identity equates this coefficient sum with the degree of the mapped divisor; degree zero therefore kills the correction. The target period-lattice statement follows because zero belongs to the lattice.

The prime-level `HeckeInputsAlong` package contains six mathematical inputs: alpha and beta degeneracy integrality; finite-along for alpha and beta; the fundamental ramification–inertia identity for beta; and the norm formula for alpha. The prime wrapper derives characteristic zero from the field's `ℚ`-algebra structure, constructs the unconditional principal-divisor instance at level `Nℓ`, then assembles the remaining inputs. Separability is obtained from integrality in characteristic zero. The exact roles are asymmetric: beta finite/separable support feeds the fundamental identity; alpha finite/separable support feeds the divisor norm formula.

## 17. Abel–Jacobi converse: principal divisor reconstruction (§6.94)

The converse theorem assumes the mapped divisor has degree zero and its Abel–Jacobi functional belongs to the period lattice. The meromorphic construction first proves a residue form with prescribed divisor data, then obtains a meromorphic function transforming by a character. The norm-one multiplier/Petersson stage gives the lattice correction needed to choose a cusp form; its equivariant primitive exponentiates to the inverse character. Multiplication by this exponential yields a `Γ₀(N)`-invariant meromorphic function, while the exponential factor has no zeros or poles and therefore preserves the prescribed meromorphic orders.

The principality proof next uses the modular-function realization theorem to place the invariant function in the Laurent-base-change field. Nonzeroness follows from the prescribed finite order at `I`. At places `D.pt τ`, the valuation of the realized function equals the divisor coefficient after cancellation of the positive ramification index. At a place outside the dictionary image, the `ord_eq_zero_of_jq_not_mem_of_realize_tendsto` criterion forces order zero; the `exists_pt_eq_of_mem` point-identification theorem rules out the only obstruction to applying that criterion. This constructs a nonzero field element with precisely the requested divisor.

The five source solution files in this converse route have all direct custom imports pinned. This section is a source-body inspection and theorem-contract record, not a Lean build or independent proof replay. The remaining source-audit frontier is constant-field divisor/place/genus/Riemann–Roch/valuation, Frobenius/decomposition, abq-fibre/reduction-surjectivity/degeneracy, Hartogs/fppf and the external Lean replay/literature comparison.


## 18. Constant-field span criterion and divisor-principality descent (§6.95)

The theorem `AlgebraicCurve.mem_span_range_algebraMap_of_constantFieldExtension` requires algebraically closed constant fields `K` and `K'`, characteristic zero for `K`, function fields `F/K` and `F'/K'` that are curves and finite over the rational subfields generated by respective transcendental elements `x` and `x'`, together with the scalar-tower and generation hypothesis that `F'` is generated over `K'` by the image of `F`. If an element `z ∈ F'` belongs to every valuation subring at a place not lying above a place of `F`, the theorem places `z` in the `K'`-linear span of the image of `F`.

The solution chooses a finite basis of `F` over `K(x)`, constructs its base-changed basis over `K'(x')`, and uses the trace-dual basis for `K(x)/F` to write `z` as a finite sum of trace coefficients multiplied by basis elements. The valuation hypothesis makes each trace coefficient integral at all places outside the lifted set. The imported place/trace regularity lemmas then put each coefficient in the lower-field span. This is a finite-dimensional trace argument; the base-change, algebraicity and curve hypotheses are used explicitly and are not dropped.

The parent theorem `Divisor.isPrincipal_of_constantFieldExtension` assumes a principal divisor `D'` upstairs whose coefficients agree with `D` at every lifted place and are zero at places outside the lifted image. The unique place-extension theorem gives an injective lift map. A generator `z` of `D'` is regular at every non-lifted place and therefore satisfies the span criterion. Its finite linear representation has coefficients linearly independent over `K`; the Gauss valuation estimate bounds the lower divisor `D` above by the principal divisor of one nonzero coordinate `u`. The degree formula over algebraically closed constants and the coefficient matching show `deg D = 0`. The difference `div(u) - D` is effective and has degree zero, hence vanishes; this proves principality of `D`.

The four imported theorem wrappers in the new helper solution are all previously pinned: unique place lifting across the constant-field extension, membership of an element in the constant-field image from zero valuations, existence of a place extending a valuation subring, and linear independence under constant-field extension. They are the next recursive proof-body frontier; pinning this span and descent pair does not close their transitive dependencies or the full constant-field/genus/Riemann–Roch branch.


## 19. Genus comparison under constant-field extension (§6.96)

The two theorems assume algebraically closed fields `K`, `K'`, compatible field/algebra scalar towers for `F/K` and `F'/K'`, finite function-field extensions over rational subfields generated by transcendental elements, curve structures on both extensions, and generation of `F'` over `K'` by the image of `F`. Together they prove `genusFF K F = genusFF K' F'`.

The `genusFF_le` proof first proves `ConstantsAreBase` for both fields. In an algebraically closed constant field, a nonzero element in `ell 0` has nonnegative order at every place. A principal divisor with degree zero and degree-one finite residue places then forces all orders to be zero, and the all-places-zero criterion implies the element lies in the constant field. The proof obtains the Riemann–Roch genus/index parameter `γ` on each side and identifies it with `genusFF` using the index formula at the zero divisor. It then transports a divisor `D` with zero index of speciality from the lower field to the extension. Unique place lifts give injectivity, all relevant residue degrees are one, and the `ell_mapDomain` theorem preserves the Riemann–Roch dimension; the Riemann–Roch inequality upstairs yields `genusFF K' F' ≤ genusFF K F`.

The opposite `le_genusFF` proof begins with a Stichtenoth genus divisor `D₀` downstairs whose index of speciality is zero. Its mapDomain image `D₀'` preserves degree and Riemann–Roch dimension. Applying the upper-field Riemann–Roch inequality at `D₀'` gives `genusFF K F ≤ genusFF K' F'`. The hypotheses and the transported-divisor input remain explicit in both directions.

The two solution headers expose six next theorem imports, not yet pinned: `Place.exists_comap_algebraMap_eq_of_constantFieldExtension_of_isAlgClosed`, `ell_mapDomain_eq_of_constantFieldExtension_of_isAlgClosed`, `exists_indexOfSpecialty_mapDomain_eq_zero_of_constantFieldExtension_of_isAlgClosed`, `indexOfSpecialty_eq_zero_of_genusReached`, `Place.deg_eq_one_of_isAlgClosed_of_finite`, and `finiteDimensional_lSpace`. Their exact external blob SHAs are in the continuation handoff. No external Lean replay was performed; S5 remains PARTIALLY_SOURCE_AUDITED.


## 20. Constant-field genus inequalities and Stichtenoth support (§6.97)

The two inequalities prove both sides of `genusFF K F = genusFF K' F'` under the §6.96 assumptions. Both curves have algebraically closed constant fields and finite-type function fields over rational subfields generated by transcendental elements; the scalar towers commute, and `F'` is generated over `K'` by the image of `F`.

The lower-to-upper inequality transports a divisor with zero index of speciality through the unique lifted places. Degree is preserved because both residue degrees are one over the algebraically closed constants. Riemann–Roch dimension is preserved by `ell_mapDomain_eq_of_constantFieldExtension_of_isAlgClosed`, whose proof compares the L-space with its image span in the upper L-space and uses the trace/linear-independence infrastructure.

The reverse inequality starts with a Stichtenoth genus divisor `D₀` whose genus is reached, derives `indexOfSpecialty D₀ = 0`, and constructs a multiple of a single place that still reaches the same genus. It transports that divisor, proves degree and `ell` invariance, then compares the Riemann–Roch inequalities through the nonnegative specialty index upstairs.

The seven theorem/solution pairs in §6.97 expose six further unpinned direct theorem imports: `linearIndependent_of_constantFieldExtension_of_isAlgClosed`, `Place.exists_toValuationSubring_eq_comap_ringHom_of_isSeparable`, `exists_finiteDimensional_isSeparable_adjoin_of_constantFieldExtension_of_isAlgClosed`, `mem_span_range_algebraMap_of_constantFieldExtension_of_isAlgClosed`, `lSpace_mapDomain_subset_span_image_lSpace_of_constantFieldExtension_of_isAlgClosed`, and `exists_indexOfSpecialty_nsmul_single_eq_zero_of_genusReached`. Their exact wrapper paths and SHA values are listed in `docs/NEXT_SESSION.md`. They are the next source-audit frontier, not a claim of transitive closure. S5 remains PARTIALLY_SOURCE_AUDITED.


## 21. Constant-field linear independence and Riemann–Roch L-space support (§6.98)

Section 6.98 pins the six missing theorem pairs from the §6.97 solution headers and the additional omega-space finite-dimensionality pair (seven pairs, fourteen pins).

- Constant-field linear independence lifts a K-linearly independent family from F to F' under algebraically closed constants and finite/transcendental generator hypotheses. Its proof uses a separating transcendental element and coefficient independence in the algebraic closure.
- Separable valuation-subring lifting pulls a target valuation subring back along `φ : F →+* F'` to a place of F, assuming the constant field maps into the target valuation ring and some element of F maps outside it.
- The finite-dimensional separable-adjunction theorem finds a transcendental generator for F' over K' whose generated intermediate-field extension is finite dimensional and separable.
- The constant-field trace-span theorem is the trace-dual criterion established in §6.95 and requires the place lifting and linear-independence inputs.
- The L-space mapDomain theorem proves that if a finite sum of mapped lower functions with linearly independent constant coefficients lies in the upper L-space of the transported divisor, then each lower coefficient belongs to the lower L-space.
- The zero-index single-place theorem turns a genus-reached divisor into a multiple of an arbitrary chosen place with zero index of speciality. Its solution uses finite-dimensionality of the omega space for genus-reached divisors; §6.98 pins that supporting theorem/solution pair.

The L-space proof imports one further theorem wrapper, `mem_riemannRochSpace_of_sum_basis_smul_algebraMap_mem_mapDomain` (wrapper SHA `567398ca76ddaa24015b4d00488e7f52c6698949`, solution SHA `ac99daeeb7e62801c8d22ded02ab7767adcbfb18`). That solution imports `Place.ord_sum_algebraMap_mul_le_ord_of_linearIndependent_of_constantFieldExtension` (wrapper SHA `1c34901fede569a948ef21c067e19de09ec9ded2`, solution SHA `222e350c6e8bd17974c36402a361b433370a8bc5`); the latter's other custom imports are already pinned. These two layers are the next source-audit frontier. S5 remains PARTIALLY_SOURCE_AUDITED.


## 22. Riemann–Roch coefficient recovery and valuation-sum support (§6.99)

Section 6.99 adds the two theorem/solution pairs exposed recursively by §6.98:

- `AlgebraicCurve.mem_riemannRochSpace_of_sum_basis_smul_algebraMap_mem_mapDomain` assumes a linearly independent family of upper constant-field coefficients and an algebraMap-weighted finite sum in the upper L-space of the lifted divisor. Its conclusion places each lower-field coefficient in the lower L-space. The proof uses the valuation-order estimate for the nonzero sum.
- `AlgebraicCurve.Place.ord_sum_algebraMap_mul_le_ord_of_linearIndependent_of_constantFieldExtension` establishes nonvanishing and bounds the lifted-place order of the algebraMap-weighted sum by the order of each contributing lower coefficient. Its other direct custom theorem imports are the already pinned place-order membership criteria.

These two pairs close the two direct custom theorem imports named in the §6.98 L-space proof. Together with §§6.97–6.98, the selected constant-field genus/Riemann–Roch solution headers now have no observed unpinned direct custom theorem imports. This does not close the deeper constant-field reduction, other S5 branches, Mathlib transitive dependencies, literature comparison or external Lean replay. S5 remains PARTIALLY_SOURCE_AUDITED.


## 23. Period-lattice quotient and torsion-cardinality dependency slice (§6.100)

The torsion-cardinality argument for `JZero(N)` is reduced to the quotient of the dual weight-two cusp-form space by the integral period lattice. The root theorem `natCard_torsion_jZero_eq_pow_finrank_periodLattice` uses an injective, Hecke-equivariant homomorphism with range containing all finite-order elements, an integral basis of the period lattice that is linearly independent over `ℝ` and spans the real vector space, Hecke-input data and Hecke stability of the period lattice. The selected missing source layer consists of these fifteen theorem/solution pairs:

1. `exists_injective_heckeEquivariant_addMonoidHom_jZero_quotient_periodLattice` — the JZero-to-dual-period-quotient map used by the torsion-cardinality wrapper.
2. `exists_injective_heckeEquivariant_addMonoidHom_jZero_pic0_complex` — the Hecke-compatible map from JZero into Pic0 over the complex Laurent base change.
3. `exists_injective_heckeEquivariant_addMonoidHom_pic0_complex_quotient_periodLattice` — the injective Pic0-to-period-quotient homomorphism.
4. `exists_heckeEquivariant_addEquiv_pic0_complex_quotient_periodLattice` — the stronger Hecke-equivariant Pic0/period-quotient equivalence used by the JZero comparison.
5. `exists_basis_periodLattice_linearIndependent_real_span_eq_top` — an integral basis whose image is real-linearly independent and spans the ambient real vector space.
6. `Submodule.natCard_torsionBy_quotient_eq_pow_finrank` — the exact `n ^ finrank` cardinality of torsion in a quotient by a finite free `ℤ`-submodule.
7. `Divisor.exists_torsion_descent_of_constantFieldExtension_of_finite` — descends an `n`-torsion divisor-principality relation across a finite constant-field extension, with correction at lifted and non-lifted places.
8. `Place.deg_eq_one_iff_surjective_algebraMap_residueField` — identifies degree-one places with surjectivity of the constant-to-residue-field map.
9. `ell_le_ell_sub_single_add_deg` — the one-place Riemann–Roch dimension inequality.
10. `RationalFunctionField.finiteDimensional_lSpace_zero_of_constantsAreBase` — finite dimensionality of the zero-divisor L-space under the constants-equal-base condition.
11. `lSpace_eq_bot_of_degree_neg` — vanishing of L-spaces for negative-degree divisors.
12. `Place.ord_smul_of_ne_zero` — invariance of place order under nonzero base-field scalar multiplication.
13. `Place.mk_mem_maximalIdeal_iff` — maximal-ideal membership in a place valuation ring in terms of zero/positive order.
14. `IsAlgClosed.exists_algEquiv_apply_eq_add_algebraMap_of_transcendental` — translates a transcendental element by a base-field scalar through an automorphism of the algebraic closure.
15. `SemilinearAut.exists_baseAut_eq_of_constantFieldExtension` — lifts the prescribed base automorphism to a semilinear automorphism of the function-field extension.

The rational-function-field finite-dimensionality solution also imports `Definitions.Def_AlgebraicCurve_PoleDivisorPackage`; §6.100 pins that 102-line structure, which packages the transcendence tower, pole divisor and linearly independent L-space family. Its two direct definition imports were already pinned.

The fifteen theorem/solution pairs comprise 6,552 lines. A source scan found no `sorry`, `admit` or local `axiom` declarations in the selected wrappers/solutions; the definition was source-inspected as well. All selected direct custom theorem and definition imports resolve to this section or earlier pins. The period-lattice, Hecke-input and Hecke-stability source interfaces already pinned before this pass were reused rather than duplicated.

This closes only the selected direct-import boundary for the period-lattice quotient/torsion-cardinality route. It does not independently compile the external project or establish the FLT theorem. The next recursive layer is finite scheme-kernel section counts, special-fibre finiteness/flatness, the reduction and supersingular-place descendants, and the remaining Frobenius/decomposition and geometric abq-fibre/degeneracy branches. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 24. Henselian finite-part idempotent decomposition (§6.101)

The finite-part Hopf-algebra construction depends on the Henselian-local split of a quasi-finite finite-type algebra into a finite open-and-closed summand and a complementary summand avoiding the closed point. The previously pinned wrapper/solution for `exists_isFinite_isOpenImmersion_disjoint_cover_of_locallyQuasiFinite_of_henselianLocalRing` imported one additional theorem pair not yet in the source registry: `HenselianLocalRing.exists_isIdempotentElem_moduleFinite_quotient_of_quasiFinite`.

Section 6.101 pins that wrapper and its 241-line solution. The solution constructs an idempotent with a finite quotient by lifting an idempotent through the unique-lift theorem modulo a finite quotient. That unique-lift pair is already pinned; its proof imports the already pinned étale algebra-hom lifting theorem. The immediate direct custom theorem-import boundary beneath the finite/open-closed decomposition is therefore source-pinned. The related closed-point uniqueness theorem, finite-part Hopf algebra, global-sections Hopf algebra and relative-group-law scheme-kernel/torsion-subset theorem were also inspected in this pass; their direct custom theorem/definition imports were already pinned and were not duplicated.

The new wrapper/solution pair comprises 254 lines and contains no `sorry`, `admit` or local `axiom` declarations. This is source-level import closure, not a local Lean compile or external Lean 4.33.1 replay. Deeper Henselian standard-smooth lifting, finite scheme-kernel section counts, special-fibre flatness and the remaining abq/Frobenius branches remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 25. Regular-local depth and patching-system type dependency (§6.102)

The selected regular-local theorem `IsRegularLocalRing.depth_self_eq_ringKrullDim` and its paired solution both import `Definitions.Def_Patching_SystemTypes`. Section 6.102 adds that 59-line definition pin. It defines the project-local `Module.depth` used by the theorem, the adic-topology and topologically-finitely-generated predicates, and the uniformly-bounded-rank/patching-system classes. Its direct imports are Mathlib-only.

The wrapper and 2,707-line solution were already pinned and their exact upstream blob SHAs match the registry. The associated-prime existence, normal-localization and selected DVR theorem/solution pairs were also source-inspected; their direct custom theorem imports are pinned. The selected direct-import edge is now represented, but this does not close radical-colon-to-exact-colon, determinant trick, wider DVR-localization foundations or the full transitive Mathlib proof graph. S5 remains PARTIALLY_SOURCE_AUDITED.


## 26. Radical-colon and determinant-trick closure for the associated-prime DVR criterion (§6.103)

The pinned solution for `IsIntegrallyClosed.isDiscreteValuationRing_of_maximalIdeal_mem_associatedPrimes` already contains `exists_maximalIdeal_eq_colon_of_eq_radical_colon`. It uses the Noetherian local power containment `maximalIdeal^n ≤ I.colon {y}`, chooses the least such exponent, and selects an element in the previous power but outside the colon; multiplying the original `y` by that element gives an exact colon generator. The radical-to-exact-colon issue was therefore a documentation/audit-status omission, not a missing FLT source file.

The exact-colon proof's second case is the determinant trick: multiplication by `z = y/x` preserves the nonzero finite submodule given by the image of the maximal ideal in the fraction field. The solution applies `isIntegral_of_smul_mem_submodule`, then integral closedness of the local domain. This Mathlib theorem is in `Mathlib/RingTheory/IntegralClosure/Algebra/Basic.lean`, blob `18d7ea9e81a6550d1fce6cf7d1981be31ad60e99` at the external project's exact Mathlib revision `db584cd6d46c92f209a44c0f1c829460d327499d`. The principal-maximal-ideal branch uses `IsDiscreteValuationRing.TFAE` from `Mathlib/RingTheory/DiscreteValuationRing/TFAE.lean`, blob `dc8da4b5591c2126eb7b18f4f9cfb7bd0a15ba64` at that same revision. Both source files are now included in the Mathlib source registry.

The selected 156-line local DVR solution and 90-line localization solution were read at the pinned FLT commit and their exact SHA values match the registry. The localization solution's only direct custom theorem import is the already-pinned associated-prime/DVR wrapper. This closes the selected direct source boundary; broader Mathlib/DVR localization transitive dependencies remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## 28. Polynomial Henselian regular-local criterion (§6.104)

The selected polynomial regular-local theorem assumes a Henselian DVR with a chosen maximal-ideal generator, a local domain target and an essentially-finite-type polynomial map that is formally smooth and formally unramified, with compatible residue data. It concludes regular-locality, Krull dimension at most two, a two-generator maximal ideal and primality of the uniformizer image.

The source chain pins the root theorem and five recursive helpers: unique Henselian section/kernel-span; regular-local quotient by a split image of a DVR uniformizer; regular-local domain and normality in dimension at most one; Henselianity of a finite local extension; and the regular-local quotient criterion for an element in the maximal ideal but outside its square and every minimal prime. Smooth-point Hensel lifting, regular-local domain, and complete orthogonal idempotents are three further direct support wrappers already pinned.

The six newly pinned solution headers have no unpinned direct custom theorem or definition imports. The twelve files comprise 1,259 lines and contain no sorry, admit or local axiom declaration. This is source-level direct-import closure, not a Lean build. General standard-smooth presentation, other Henselian polynomial consumers and the transitive Mathlib graph remain open.


## 29. Recursive Neron chart-overlap, inertia and smooth-stalk support (§6.105)

The selected Neron-glue path has been followed through relative-group-law chart multiplication, overlap closed immersion, unique chart-index lifting, generic-fibre restriction, closed-range sections, and the local extension from the closure of the generic graph. Section 6.105 adds six complete theorem/solution pairs plus the missing solution body for one previously pinned wrapper (thirteen exact pins).

The new source layer comprises the inertia-fixed DVR subring and both valuation/inertia equivalences; the maximal ideal and inertia subgroup in the ring of integers of a finite Galois subextension; domain/normality of smooth algebra localizations and etale localizations; and the section-lifting solution for the already-pinned local-hom section wrapper. The selected proof headers now have no unpinned direct custom theorem/definition imports along this route.

This closes the selected direct import frontier, not the full chart-gluing theorem graph. Deeper Mathlib scheme gluing/pullback and relative-group-law correction/overlap closed-immersion arguments remain open, as do the original Jacobian chart model, Hecke/monodromy construction, Hartogs/sheaf, fppf, generic-image/birational DVR, finite scheme-kernel/special-fibre, reduction/Frobenius/abq, literature and full external Lean replay.


## 30. Affine Hartogs extension, height-one fraction-field criterion and local-to-global gluing (§6.106)

The Hartogs theorem `AlgebraicGeometry.existsUnique_extension_to_affine_of_isIntegrallyClosed_stalk` assumes an integral locally Noetherian source whose stalks are integrally closed domains, an affine target, and an open subset containing every point with stalk Krull dimension at most one. It proves a unique extension from that open to the entire source.

Its 423-line solution is explicit. On an affine scheme it identifies stalks with localizations at prime ideals, proves integral closure of the section ring by checking localizations at maximal ideals, and applies the height-one fraction-field criterion to extend sections across the complement. It then constructs integral affine neighbourhoods for a general source, proves uniqueness on dense overlaps, checks compatibility of the affine pieces on their intersections, and assembles the global morphism through `Scheme.Cover.glueMorphisms`.

The only direct custom theorem imported by that solution is `IsIntegrallyClosed.exists_algebraMap_eq_of_forall_height_eq_one`; the solution of that criterion uses the pinned `IsIntegrallyClosed.height_eq_one_of_mem_associatedPrimes` theorem. The rational-map result `Scheme.RationalMap.exists_specializes_ringKrullDim_le_one_of_not_mem_domain` is a separate pinned wrapper/solution pair and imports only the Hartogs wrapper; it constructs a specialization outside the rational-map domain with stalk dimension at most one. All six theorem/solution files have exact registry SHA matches and no unpinned direct custom theorem or definition import. No new pins were needed.

This closes the selected affine Hartogs and local-to-global sheaf/cover source path at the direct-import boundary. Deeper Mathlib Noetherian, normality, associated-prime, height-one and scheme-theoretic foundations remain outside this source-level closure; full upstream Lean 4.33.1 replay is still a separate gate.


## 32. Generic-graph scheme-theoretic image, birational DVR-stalk and fromSpecStalk chart extension (§6.107)

The selected generic-graph/stalk path now has ten theorem/solution pairs and one supporting definition pinned (21 exact entries). The source chain covers: stalk-map isomorphism for the scheme-theoretic image; the generic-fibre open-immersion and image-range formula; the integral and general closed-range obstructions; local extension from an isomorphism on an image stalk; the index-one stalk-extension criterion; extension of a chart neighbourhood from index-one specializations; equality of scheme morphisms from `fromSpecStalk` generic-point data; and the constructible-image specialization lemma. The `WeakNeronModel` structure used by the chart proof is pinned as well.

The solutions' observed direct custom theorem/definition imports resolve to this newly pinned set or earlier entries, including the previously pinned generic-point stalk isomorphism, integral scheme image, smooth DVR stalk, irreducible-component and `fromSpecStalk` extension theorems. No unpinned direct custom theorem import remains at the inspected boundary. This does not close the wider relative-group-law correction/open-overlap chart proof graph, Jacobian chart construction, fppf descent, or the full Mathlib transitive closure.


## 34. Relative-group-law image, closed range and closed immersion (§6.108)

The selected relative-group-law proof layer now has exact pins for four theorem/solution pairs: (i) closedness of the range of a locally finite type quasi-compact group-law homomorphism over an algebraically closed field; (ii) the closed-immersion criterion for a monomorphism with reduced source; (iii) construction of the relative group law on the scheme-theoretic image of a flat quasi-compact homomorphism; and (iv) existence of a nonempty flat open preimage for a locally finite type quasi-compact morphism over a locally Noetherian reduced base. The closed-immersion proof consumes the correction isomorphism already pinned in the earlier Neron source slice, the closed-range theorem, the induced-image group law, and the nonempty flat-preimage helper. That helper consumes only the already-pinned flat localization theorem. Thus this selected direct custom import layer is closed. It does not prove the complete relative-group-law correction/cocycle or chart-overlap gluing graph, which remains open.


## 35. Cohen–Macaulay depth, local dimension and prime-height chain (§6.109)

The diagonal-difference extension proof imports the Cohen–Macaulay quotient-height theorem, regular-local depth equality, a regular-local dimension/height formula and stalk dimension controls. The selected Cohen–Macaulay theorem's proof previously had four unpinned direct custom imports; the Ideal-height helper opened one further local dimension-drop theorem. Section 6.109 pins those five missing theorem/solution pairs.

The resulting chain now contains exact sources for the depth-at-associated-prime bound, regular-element depth decrement, quotient-module depth invariance, prime-height decrement and local Krull-dimension decrement. The three Module proof bodies depend on the already-pinned Patching_SystemTypes definition; the Cohen–Macaulay proof consumes the already-pinned Patching_CohenMacaulayOfDim definition; the Ideal proof consumes the local dimension-drop pair added here. The selected direct import frontier is closed. The fppf kernel-pair quotient/action/descent graph beneath diagonal-difference extension remains the next open branch.


## 36. Fppf action, kernel-pair quotient and saturated-slice source graph (§6.110)

The fppf quotient route now has 38 theorem/solution pairs and one supporting definition pinned (77 exact entries). The main theorem constructs a quotient of a closed-subgroup action with a flat, locally-finite-presentation, quasi-compact and surjective map whose self-pullback is the action kernel pair, together with the coequalizer property. Its direct proof graph covers the action-shear equivalence relation, saturated quotient opens, finite-locally-free slice relations, affine and étale slices, local quotient construction and scheme-level gluing of local fppf quotients.

The recursively inspected helper graph also pins the finite-locally-free equalizer/pushout ring, flatness under faithfully flat pullback, locally Noetherian and finite-presentation transfer, locally quasi-finite finite restrictions, standard-smooth/formally-unramified étale criteria, Kähler-differential bases, stalk maximal-ideal comparisons and the group-law germ correction. No unpinned direct custom theorem/definition import remains in the selected source chain. This is a source-level import closure for the selected action quotient, not a claim that all fppf descent or the full Mathlib proof graph has been replayed.


## 37. Small-fppf representable and commutative relative-group-law section sheaf (§6.111)

The five new source entries cover the FppfSiteCohomology definition, the theorem/solution for the representable Yoneda presheaf on the small fppf site to be a sheaf, and the theorem/solution constructing the sheaf of sections of a commutative RelativeGroupLaw. The section equivalence is compatible with the relative group multiplication, restriction along fppf morphisms and multiplication by natural numbers.

The relative-group-law proof uses the already-pinned kernel definition and the newly pinned representable sheaf theorem; the latter's solution imports the site definition only. This closes this selected direct import path. It is restricted to the commutative case and does not close general fppf sheaf descent, arbitrary group actions or the separate Amitsur/cocycle module descent branches.


## 38. Fppf Amitsur-triviality and section descent (§6.112)

The selected Amitsur section-existence chain now has exact source pins for the root theorem/solution, five helper theorem/solution pairs and five supporting definitions (17 entries). It assumes a short-exact sequence of fppf abelian sheaves terminating in the constant ℤ sheaf, plus the explicit Amitsur-triviality condition over all faithfully-flat finite-presentation ℤ-algebras. Under those hypotheses the proof produces a global splitting section.

The helper chain covers finite fppf-cover refinement, finite-product sheaf bijectivity, singleton product-Spec precoverage, unique section descent from the two Amitsur cofaces, and the Spec Z unit-section extension. The supporting definitions cover tensor cofaces, Amitsur triviality, Fppf Kummer Prop. 17, fppf cohomology LES and Gm representability. The selected direct custom imports are closed. This does not establish Amitsur triviality in general or close the separate cocycle/module/Picard descent branch.


## 39. Faithfully-flat DescentCofaces cocycle/coboundary source chain (§6.113)

The selected algebraic descent theorem `Algebra.DescentCofaces.exists_finite_flat_unramified_nonempty_ringHom_iff_isCoboundary` now has ten exact theorem/solution pairs pinned (20 source blobs), reusing the previously pinned `Def_Algebra_DescentCofaces` definition.

Its root hypotheses are p ≠ 0, faithful flatness of A over ℤ, and an additive coface-cocycle identity for a locally constant ZMod p-valued function on `PrimeSpectrum (R₂ ℤ A)`. Its output constructs a finite, flat, formally unramified ℤ-algebra B and an algebra equivalence after base change; the existence of a ring map B → ℤ is equivalent to the cocycle being a coboundary on `PrimeSpectrum A`.

The source graph contains four PrimeSpectrum pairs: locally constant fibre ↔ complete orthogonal idempotent correspondences, additive coface maps to the idempotent convolution identity, and the subtraction criterion. Two Module.FaithfullyFlat pairs construct the equalizer submodule as a base change and reconstruct the complete orthogonal idempotents. Their remaining support pairs are the descent-datum equalizer-locus base-change theorem, the formally-unramified integer-point criterion and the NumberField rank-one theorem. The selected solution files have exact SHA matches at the pinned external commit; their direct custom imports resolve to this set or the already pinned DescentCofaces definition. No `sorry`, `admit` or local `axiom` token was found in the ten solution bodies.

This closes only the selected algebraic coface/coboundary direct-import boundary. The larger geometric faithfully-flat descent consumer, module/line-bundle/Picard descent, general fppf sheaf descent, relative-group-law open-overlap/cocycle gluing, deeper Mathlib transitive foundations and external Lean 4.33.1 replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## 40. Geometric faithfully-flat descent tensor and graded-algebra support (§6.114)

Three theorem/solution pairs (six exact source pins) are direct imports of the solution for `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`. The pairs establish: (i) a graded tensor-product equalizer under a faithfully-flat cocycle equivalence; (ii) the tensor-product descent-datum comparison/linearity and equalizer criteria from pure-tensor formulas; and (iii) bijectivity of the graded-algebra tensor-product lift from componentwise base-change. The first solution imports only the `Module.FaithfullyFlat.isBaseChange_eqLocus_of_descentDatum` theorem already pinned in §6.113; the latter two solutions have no extra direct custom theorem/definition imports. All six blobs match the pinned external snapshot and no unsafe declaration tokens were observed in the three solution bodies.

This does not close the geometric root theorem: its solution still imports twelve other theorem wrappers and three custom definitions not yet pinned. The section-ring/Proj construction, invertible-module descent, RelativePicard dependency and full external Lean 4.33.1 replay remain open. S5 remains PARTIALLY_SOURCE_AUDITED.


## 41. Geometric faithfully-flat descent graded-subalgebra and Proj support (§6.115)

Two theorem/solution pairs (four exact source pins) are direct imports of the geometric faithfully-flat cocycle-descent solution. `Subalgebra.exists_gradedAlgebra_isBaseChange_of_bijective_of_decompose_mem` constructs the descended graded subalgebra and componentwise base-change data from the tensor-equalizer bijectivity and homogeneous decomposition closure. `HomogeneousIdeal.irrelevant_le_map_of_forall_le_span_image` establishes the target irrelevant-ideal inclusion from positive-degree span generation. Both solution bodies contain no direct custom theorem/definition imports and no `sorry`, `admit` or local `axiom` declarations. The root geometric descent solution still has ten unpinned theorem imports and three custom definitions; the section-ring/Proj/invertible-module/RelativePicard graph and upstream Lean replay remain open.


## 42. Geometric descent Proj pullback and homogeneous-localization support (§6.116)

Two theorem/solution pairs (four exact source pins) close the selected direct Proj-map pullback chain under the geometric faithfully-flat cocycle-descent theorem. `GradedOAlgebra.isPullback_projMap_of_isBaseChange` establishes the Proj square as a pullback from componentwise graded base-change and irrelevant-ideal inclusion. Its solution imports only `HomogeneousLocalization.Away.isPushout_map_of_isBaseChange`, whose solution has no additional direct custom theorem/definition imports. All four source blobs match the pinned external snapshot and no unsafe declaration tokens were found in the inspected solutions.

This closes only the selected Proj pullback chain. The geometric root solution still has nine other direct theorem imports and three unpinned custom definitions; the section-ring/Proj construction, invertible-module/RelativePicard descent and external Lean 4.33.1 replay remain open.


## 43. Module ProjPresentation base-change and section-action support (§6.117)

The `Scheme.Modules.ProjPresentation.exists_baseChange_of_isPullback` theorem/solution and its supporting source chain are pinned in five exact blobs. The `Def_AlgebraicGeometry_ModulesProjPresentation` definition imports only the already pinned `Def_AlgebraicGeometry_ProjSpace`. The ProjPresentation solution reuses the already pinned `ProjSpace.isPullback_map` and `ProjSpace.map_preimage_basicOpen_X` theorem/solution pairs, plus the newly pinned `Scheme.Modules.bijective_smul_unit_app_of_bijective_smul` pair. The helper solution has no additional direct custom theorem/definition imports. This closes one direct root theorem import and its definition/helper support; eight other direct theorem imports and two custom definitions remain in the geometric root solution.


## 44. GradedOAlgebra canonical-map Proj composition graph (§6.118)

Section 6.118 adds 16 exact source pins for the direct geometric-root dependency `AlgebraicGeometry.GradedOAlgebra.IsCanonicalToProj_comp_map_eq_comp`. The closed graph consists of its theorem/solution pair; four intermediate theorem/solution pairs for basic-open preimage equality, commutative-square composition, composition with Proj.map and basic-open preimage under the composed map; the `Proj.basicOpen_mul_eq_basicOpen_awayToSection` pair; and four definitions `ModulesSectionsTensorV2`, `ModulesPullbackMonoidalV2`, `GradedOAlgebraSectionRing` and `GradedOAlgebraToProj`. The two module V2 definitions import only lower module/sheaf definitions already pinned. The commutative-square proof reuses the §6.117 scalar-action pullback lemma. The selected solution bodies contain no `sorry`, `admit` or local `axiom` declarations.

This closes one direct theorem import of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`; seven other direct theorem imports remain. All four custom definitions used by the geometric root solution are now pinned, but its remaining section-ring/Proj and invertible-module/RelativePicard proof dependencies and external Lean 4.33.1 replay remain open.


## 45. Section-ring pullback and invertible-module reconstruction for includeLeft/includeRight (§6.119)

The two direct root theorem imports `GradedOAlgebra.IsSectionRing.exists_algHom_bijective_lift_of_isPullback_includeLeft` and `...`includeRight` now have their selected direct source-import graph pinned. Each uses the shared `exists_algHom_apply_eq_pullback_of_isPullback` and `isBaseChange_of_apply_eq_pullback_of_flat` pairs. The shared section-ring value/pullback helper uses three tensor-power/pullback application pairs; the flat base-change helper uses invertible-module tensor-section linear equivalence, compatible local-map equality, affine-open preimage and separated-intersection support, and section-linear-equivalence base change. That theorem closes through affine-preimage/pushout and locally-trivial O-module quasi-coherence. The latter uses the already pinned basic-open localization theorem/solution pair. Two new definitions, OModulePresheafOfModules and KaehlerModule, close the locally-trivial O-module and affine-preimage branches; their custom definition imports are already pinned. The monoidal tensor/tensor-power invertible-module chain reuses the pre-pinned inverse-image monoidal and sheaf foundation. The additional `Scheme.Modules.exists_isFrameOn_of_pullback_iso_unit` pair is also reused from the existing registry.

The graph has 46 paths: 42 newly pinned (20 theorem/solution pairs and two definitions) plus two pre-existing theorem/solution pairs. A custom-import scan of all 20 new solution bodies resolves every direct custom import to these new paths or the earlier registry. All new blobs match the exact external snapshot; no `sorry`, `admit` or local `axiom` token was found in the new solution bodies. This closes two direct imports of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`; five other direct theorem imports remain and the root theorem/solution itself has not yet been pinned or externally replayed.


## 46. Section-ring construction and tensor-section monoidal support (§6.120)

Section 6.120 adds eight exact theorem/solution pairs for the direct root dependency `AlgebraicGeometry.GradedOAlgebra.exists_isSectionRing` and its monoidal tensor-section support. The helper pairs establish: invertible-module FrameOn monoidality; FrameOn preservation for tensor powers; FrameOn on tensor sections; compatibility of tensor-power addition with tensor-section pullback; right-unitor and associator on tensor sections; and sheafify multiplication on tensor sections. The associator proof uses the sheafify helper and the §6.119 tensorHom pair. Remaining custom imports are lower module/sheaf/monoidal definitions and previously pinned inverse-image monoidal support. All eight source pairs match the exact pinned upstream blobs; no `sorry`, `admit` or local `axiom` token was found in the selected solution bodies.

This closes one direct theorem import of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`. Four direct theorem imports remain: canonical-to-Proj construction, canonical-to-Proj isomorphism, invertible-module cocycle pullback, and section-ring cocycle symmetry. The root wrapper/solution and external Lean 4.33.1 replay remain open.


## 47. Canonical-to-Proj construction and isomorphism support (§6.121)

Section 6.121 adds fifteen theorem/solution pairs (30 exact source pins) closing the root imports `GradedOAlgebra.IsSectionRing.exists_isCanonicalToProj` and `GradedOAlgebra.IsCanonicalToProj.isIso`. The construction branch uses the closed-immersion-by-sections/frame-generation criterion, a section-ring scalar-power identity, a frame scalar-unit criterion, the global-sections map on Proj basic opens, Proj hom ext and the FrameOn-iSup monoidal helper. The isomorphism branch uses the canonical-map basic-open preimage identity, a section scalar-power map identity, two vanishing-power criteria, local restriction isomorphism, universal closedness and dense range. Transitive imports resolve to the pinned Proj/GradedOAlgebra definitions and earlier support: §6.118 Proj basic-open multiplication, §6.120 FrameOn tensor-sections and §6.119 compatible module-map equality. All fifteen source pairs match the exact upstream snapshot and the inspected solution bodies contain no `sorry`, `admit` or local `axiom` token.

This closes two direct theorem imports of `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle`. Two remain: invertible-module cocycle pullback and section-ring cocycle symmetry. The root wrapper/solution itself and external Lean 4.33.1 replay remain open.


## 48. Invertible-module cocycle pullback and faithfully-flat descent support (§6.122)

Section 6.122 adds fifteen theorem/solution pairs (30 exact pins) for `Scheme.Modules.IsInvertible.exists_isInvertible_pullback_iso_of_cocycle_of_isPullback`. The graph contains: `IsInvertible.exists_iso_toDescentData_of_isAffineHom_of_flat_of_surjective`; the CommRingCat tensor-product pushout; descent-data object equality from a cocycle over a pullback; the generic pseudofunctor stack descent object isomorphism; the affine invertible-module descent-data isomorphism; `isStackFor_openCover`; invertible-module descent-data map bijectivity; tilde pullback/Spec-isomorphism compatibility; the faithful-flat cocycle equalizer submodule; projective rank-one tilde invertibility; open-cover map bijectivity and essential surjectivity; flat-surjective unit map bijectivity; and the faithfully-flat tensor-product invertibility criterion. The latter supporting helpers resolve to previously pinned NeronModelPropertyBundleCarrier, RelativePicardFunctor, ModulesTildePullback, DescentCofaces, rank-one/finite-section and isIso-from-tildeGamma sources. All 15 pairs match exact upstream blob SHAs; no `sorry`, `admit` or local `axiom` token was found in the solution bodies.

This closes one direct theorem import of the geometric root. Only `GradedOAlgebra.IsSectionRing.cocycle_trans_symm_of_cocycle` remains among its direct theorem imports. The root wrapper/solution and external Lean 4.33.1 replay remain open.


## 49. Section-ring cocycle symmetry and tensor-product comparison support (§6.123)

Section 6.123 pins fourteen theorem/solution pairs and three supporting definitions (31 exact source blobs) for the remaining direct section-ring cocycle-symmetry import of the geometric faithfully-flat descent consumer. The source chain includes the tensor-product comparison identity; the graded section-ring tensor-product lift; equality and composition criteria for graded algebra maps from section-evaluation pullback identities; pullback-module cocycle composition; and tensor-power, tensor-unit and unit-section coherence. The three definitions are the V2 ideal-sheaf module and section-zero scheme layers; their direct definition imports resolve to previously pinned module, sheaf, RelativePicard and relative Cartier-divisor foundations.

All 31 blobs match the immutable external snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. The selected theorem wrappers and solution bodies were checked for direct custom imports; the required V2 module/sheaf, ProjPresentation, RelativePicard and lower tensor/pullback helpers resolve to this section or existing source pins. Source scans found no `sorry`, `admit` or local `axiom` declarations in the selected files. This closes the selected section-ring cocycle comparison source-import graph only; it does not constitute a Lean build or external replay.


## 50. Geometric faithfully-flat descent root wrapper and proof (§6.124)

Section 6.124 pins the theorem wrapper and solution for `AlgebraicGeometry.exists_descent_of_faithfullyFlat_of_cocycle` (two exact source blobs). The root solution's direct custom imports cover the graded section-ring construction, tensor equalizer, canonical-to-Proj construction/isomorphism, Proj pullback, invertible-module cocycle pullback, module ProjPresentation base change, graded tensor/base-change lifts, both section-ring pullback lifts, tensor descent-datum comparison and the §6.123 section-ring cocycle-symmetry theorem. All direct custom theorem and definition imports of the selected root wrapper/solution resolve in the immutable source registry. The root proof contains no `sorry`, `admit` or local `axiom` token.

This closes the selected root's direct source-import boundary only. General fppf descent, full relative-group-law open-overlap/cocycle gluing, deeper Mathlib foundations, special-fibre, Frobenius/abq, literature comparison and external Lean 4.33.1 replay remain separate S5 obligations. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 51. Néron chart transitions and relative-group-law gluing body audit (§6.125)

The Néron-object source construction is reviewed at exact upstream snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`:

- `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_neronGlue.lean` — `2fa721bbfb8413f8b57b11b041e5a8b4d2553435`.
- `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_neronGlue.lean` — `0579263062e7b558bffc71176d50e94362623596`.
- `Theorems/Thm_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_glued_charts_mul_eq.lean` — `0ff92d5b3a97a800e24dc08c50a15fe9b8b30c64`.
- `P2M/Sol/S_GoodReductionJacobian_RelativeGroupLaw_exists_relativeGroupLaw_glued_charts_mul_eq.lean` — `04ea7891f77f709cab10709ad754cf437872e753`.

All 19 unique custom imports of the Néron-glue wrapper/solution resolve to exact pinned modules. No new source pin was necessary. Text scans of the four selected wrapper/solution files found no `sorry`, `admit`, `axiom` or `unsafe` token.

The proof selects normalized representatives of the component group and a group-compatible generic-fibre identification with inertia invariants; defines the correction defect `v(φ,ψ)=y′(φ)+y′(ψ)−y′(φ+ψ)`; lifts its zero-component class to an integral correction section; and proves the generic-fibre correction formula and unit normalization. It defines the generic-fibre transition element `d(φ,ψ)=y(φ)y(ψ)⁻¹`, constructs transition isomorphisms and proves identity/composition. Only then does it invoke the scheme cocycle-gluing theorem. It derives the pairwise chart-overlap condition, proves separatedness by the non-extension criterion for distinct component indices, and calls the separate relative-group-law gluing theorem. That lemma glues chart multiplication and inverse maps; it proves overlap compatibility on the generic fibre and lifts it using generic-fibre restriction injectivity; group axioms are reduced to chart zero and the original group law. The component-group map is then recovered by the chart uniqueness argument over the local target.

This section closes the content review of these selected source bodies, not their theorem hypotheses or every transitive dependency. The model-specific Jacobian and inertia inputs, lower Mathlib foundations, other fppf/Frobenius/abq obligations, literature comparison and external Lean 4.33.1 replay remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 52. Inertia-invariant generic-fibre points and fixed-field factorization (§6.126)

The selected source declarations are pinned at upstream commit `6e837e75355538c7f80bab5b956861e86c4eacc2`:

- `Theorems/Thm_ModularCurve_JZeroNeronObjectAtP_exists_inertiaInvariants_to_schemeHomOver_specGenericFibreInclusion_bijective.lean` — `3fc7c6352a4a6f0b6b85b870409bce3d4008eb70`.
- `P2M/Sol/S_ModularCurve_JZeroNeronObjectAtP_exists_inertiaInvariants_to_schemeHomOver_specGenericFibreInclusion_bijective.lean` — `4957d041a1aafc9640f6c1f59423b4cc3b3060f4`.
- `Theorems/Thm_AlgebraicGeometry_Scheme_exists_specMap_fixedField_comp_eq_of_forall_comp_eq.lean` — `955d9b37d8e31e88b31b061ead5c20df49ff100c`.
- `P2M/Sol/S_AlgebraicGeometry_Scheme_exists_specMap_fixedField_comp_eq_of_forall_comp_eq.lean` — `60153f1779a571bc142c4d90c1a2e7c3228a52e4`.
- `Definitions/Def_ModularCurve_JZeroNeronObjectAtP.lean` — `de9d11d096be26ee2ff83743efb9cc457422e4ea`.
- `Definitions/Def_ModularCurve_JZeroNeronObjectAtP_NeronExtension.lean` — `1d2993b3ba759e708a0eb0b069341de5fee6afbf`.

Every SHA matches the current pin registry. The proof uses the supplied `pts` equivalence, its Galois equivariance and its additive compatibility; it does not derive those fields from a lower construction. The fixed-field helper takes an inertia-invariant map `Spec L → X`, lifts it to an affine open around its image point, observes that the induced map on global sections has image in the fixed field, and factors the map through `Spec(L^H)`. The Néron-specific proof then checks the relative-group-law homomorphism, injectivity through the point equivalence, and surjectivity by descending arbitrary fixed-field points back to inertia-fixed Jacobian points.

The selected proof bodies are source-audited, not externally replayed. The next connected source frontier is the DVR theorem for the valuation ring obtained by restricting to the inertia fixed field; the full input model, lower Mathlib dependencies and remaining S5 acceptance gates remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 53. DVR of the inertia-fixed valuation subring (§6.127)

The selected proof chain is pinned at the immutable upstream FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. Its fourteen custom source files (the two DVR theorem/solution pairs, the finite-Galois integer-ring/inertia theorem pair, two valuation/inertia theorem pairs, and four supporting definitions) match the existing exact blob-SHA registry entries. The main 867-line proof uses the finite-dimensional Galois bridge to a maximal ideal of the integer ring, identifies the restricted inertia group with the local inertia group, passes to its fixed field, proves the induced prime is not contained in its square by a ramification-index-one argument, and iterates a Dedekind-domain valuation-step relation. A Bezout decomposition of integer factors into powers of `ℓ` and factors coprime to `ℓ` completes the valuation bound. This shows every nonunit in the inertia-fixed subring is divisible by `ℓ`; it then proves `ℓ` irreducible and every nonzero element associated to a power of `ℓ`, which yields the DVR criterion. Finally, the top-level 84-line solution constructs a ring equivalence between that subring and the valuation-ring comap to the infinite inertia fixed field.

The exact Mathlib source pin snapshot is `leanprover-community/mathlib4 @ db584cd6d46c92f209a44c0f1c829460d327499d`. Seven critical file pins were added:

| Mathlib path | Blob SHA | Role |
|---|---|---|
| `Mathlib/RingTheory/DiscreteValuationRing/Basic.lean` | `70c655827665ef8489b94d7c4eca1fd74ca54f79` | DVR criterion and irreducible-generator factorization used in the fixed-field subring proof |
| `Mathlib/FieldTheory/Galois/Infinite.lean` | `c8a3b0151ec9807401efaa05ad6746996585988c` | Infinite-Galois fixed-field and fixing-subgroup correspondence for the closed inertia subgroup |
| `Mathlib/FieldTheory/Galois/Basic.lean` | `2e094fd9f18736f2428d2146cc3b9ed17b2e42b5` | Algebraic Galois automorphism and fixed-field infrastructure over Q |
| `Mathlib/FieldTheory/IsAlgClosed/AlgebraicClosure.lean` | `b307f21014be3f0d63af3973f5ebcb5c1ce41bcc` | Algebraic-closure instances and Galois structure over the rational field |
| `Mathlib/RingTheory/Valuation/RamificationGroup.lean` | `526324963c84efb3d60a279fb7e868d0aa351178` | Valuation decomposition/inertia groups and ramification-group structures |
| `Mathlib/RingTheory/LocalRing/ResidueField/Basic.lean` | `f0629b389ce617a1fd9766ccd8c2655d493d842a` | Residue-field action and kernel criterion for inertia |
| `Mathlib/RingTheory/Valuation/ValuationSubring.lean` | `b65b444cac3bbd25df81094b3b330a1709d3f009` | Valuation-subring membership, units, maximal ideal and valuation inequalities |

The broader direct-import list includes general Mathlib infrastructure and is intentionally not fully expanded into this file-level pin graph; its version is anchored by the fixed Mathlib commit. All fourteen selected custom source files match the FLT pin registry and their text scans contain no `sorry`, `admit`, `axiom` or `unsafe` token. This is not a local external Lean 4.33.1 replay. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 54. Frobenius/dual-number Picard kernel dependency boundary (§6.128)

Section 6.128 pins the four missing direct theorem/solution dependencies of `ModularCurve.DRModelPackageLevel.schemeHomOverComp_frob_eq_of_dualNumber`, namely the Picard norm-module dual-number criterion, closed-point injectivity under the Frobenius/place map, the two-affine cover of the special fibre and the smooth-relative-dimension/Krull-dimension bound. It also pins seven theorem/solution pairs and four definitions imported directly by the Picard norm-module criterion. All 26 blobs match the immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2` and have no `sorry`, `admit`, `axiom` or `unsafe` token.

The special-fibre injectivity uses the Frobenius action on the place associated to a closed point and the bijection from closed points to places. The affine cover is a pullback of the two Igusa chart opens. The dimension theorem is proved by standard-smooth local charts and the Kähler-differential dimension estimate. The Picard norm-module criterion uses a finite-flat pushforward basis on a basic-open refinement, frame data on the two-chart cover, basis transport through the dual-number thickening, a trace-zero theorem when the rank equals the characteristic, and the two-chart transition formula to conclude the norm module is trivial.

The following eleven direct theorem imports of the seven support solution bodies remain open and must be audited as theorem/solution pairs before recursive closure: `Module.exists_forall_notMem_and_linearIndependent_and_smul_mem_span_of_finrank_baseChange_eq`; `Scheme.Modules.exists_baseChange_sections_linearEquiv_pushforward_tensorUnit_of_affineOpen_le`; `Scheme.Modules.forall_exists_basis_map_eq_of_forall_isAffineOpen`; `Scheme.TwoAffineOpenCover.exists_stage_baseChangeIsos_structureSheaf`; `Scheme.Modules.IsFrameOn.exists_isUnit_map_eq_mul_of_iso_tensorUnit`; `Scheme.TwoAffineOpenCover.exists_isFrameOn_pullback_stage_of_map_eq_smul`; `RelPicard.Scheme.Modules.IsInvertible.nonempty_iso_unit_of_dualNumber_of_reduction`; `RelPicard.existsUnique_eq_appLE_add_eps_mul_appLE_of_isAffineOpen`; `Algebra.norm_one_add_eps_tmul`; `Scheme.Modules.IsFrameOn.of_iSup`; `Scheme.Modules.IsFrameOn.exists_isUnit_smul_eq`. The remaining hypotheses and the external Lean 4.33.1 replay are separate gates. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 55. Picard norm-module dual-number support graph closed to source pins (§6.129)

Section 6.129 adds sixteen theorem/solution pairs (32 exact source blobs) at the immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. This resolves all eleven direct theorem imports previously listed after §6.128, four additional theorem pairs exposed by their proof bodies, and the final projective module square-zero base-change pair. The selected custom dependency graph comprises the finite-module basis refinement, pushforward-section base change, affine-open basis transport, stage/structure-sheaf base change, frame-unit and pullback-stage lemmas, invertible-module descent over a square-zero ideal, affine-open stage-map uniqueness, trace/norm perturbation identity and projective module quotient equivalence. Direct custom theorem/definition imports of these wrappers and proof files resolve to the registry; no source text contains `sorry`, `admit`, `axiom` or `unsafe` tokens.

The outer `schemeHomOverComp_frob_eq_of_dualNumber` theorem still depends on its stated assumptions, including the norm-module compatibility input. Section 6.129 closes the custom theorem/definition source-import graph of the selected Picard helper only. External Lean 4.33.1 replay, general transitive Mathlib validation, other S5 branches and classical theorem comparison remain open. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 56. Frobenius norm homomorphism and special-fibre Frobenius pushforward (§6.130)

The selected wrapper/solution pair is pinned at exact upstream snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`: wrapper SHA `46061d046bec7dafea4acd7bffb50d6af22f94c7`, solution SHA `93681f27af8bad7e51861041e800b58936f52dbc`. All 36 direct custom imports of the 375-line solution resolve to existing FLT pins; the proof contains no `sorry`, `admit`, `axiom` or `unsafe` token. No new pins were required.

The proof derives the reduction package and arithmetic Frobenius, establishes additive compatibility of the relative Picard and norm maps using the supplied Poincaré/norm data, and reduces the equality to point-divisor generators of `Pic⁰` via closure induction. For a point divisor it extends the generic-fibre point by properness, uses the Frobenius-place relation to identify the reduction with the Frobenius pushforward, and transports the equality through the Abel–Jacobi/Poincaré identification. Identity, inverse and sum are then discharged by the group-homomorphism properties.

This proves the stated equality under the theorem's explicit Poincaré, finite-flat rank-`p`, norm-compatibility and Jacobian-specialization hypotheses. The theorem does not derive those assumptions. The separate joint-zero abq-fibre case and external Lean 4.33.1 replay remain open; S5 is still **PARTIALLY_SOURCE_AUDITED**.


## 57. Joint-zero abq-fibre, toric cardinality and lower-level torsion (§6.131)

Section 6.131 pins sixteen theorem/solution pairs (32 source blobs) at upstream FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. This includes the joint-zero finite-cardinality upper bound, toric subgroup cardinality lower bound, nonzero-abq-fibre lower-level torsion theorem, alternate Hecke-torsion theorem, and twelve immediate support pairs for finite kernel, split-torus cardinality, degeneracy composition, reduction/Frobenius action and torsion surjectivity. Every selected wrapper/solution SHA matches the upstream tree and the pin list.

The joint-zero proof defines the common zero locus for the pair of degeneracy pushforwards, proves it is a subgroup containing the toric point subgroup, and bounds its cardinality by `p ^ toricRank` using the finite scheme-kernel and split-torus section estimates. The independent character argument gives the lower bound for the toric subgroup. The two cardinal estimates force equality, so a finite point outside the toric subgroup must have nonzero image under at least one degeneracy pushforward; the fibre-map identity then gives a nonzero abq-fibre. The proof's torsion consequence uses Frobenius/reduction, finite fixed points and the reduction-surjectivity/torsion lemmas. A separate Hecke route handles a nonzero degeneracy pair under the stated non-divisibility condition.

The direct custom theorem/definition imports of the selected root and support pairs now resolve to exact registry entries. Fourteen lower theorem dependencies remain open below those helpers: `ValuationSubring.krullDimLE_one_of_isAlgebraic_rat`; `AlgebraicGeometry.isFinite_of_finite_setOf_exists_section_of_isAlgClosed`; `GoodReductionJacobian.RelativeGroupLaw.exists_isPullback_schemeKer_kerPairLaw_baseChange`; `ModularCurve.JZeroNeronObjectAtP.isFinite_schemeKerStr_kerPairLaw_special_and_finrank_le`; `AlgebraicGeometry.isOpenImmersion_of_isClosedImmersion_of_isReduced_of_finite_index`; `AlgebraicGeometry.finite_and_natCard_sections_le_of_finrank_specialFibre_le`; `AlgebraicGeometry.SchemeHomOver_eq_of_isSeparated_of_valuationRing_of_fst_eq`; `ModularCurve.smulCommClass_JZero_of_heckeOperatorsCommuteBar`; `ModularCurve.exists_abelianSchemePropertyBundle_model_jZero`; `GoodReductionJacobian.RelativeGroupLaw.exists_hopfAlgebra_torsion_of_isFinite_of_flat_schemeNsmul`; `ModularCurve.isFinite_and_flat_schemeNsmul_pow_of_jZeroC_points`; `ValuationRing.exists_algHom_lift_residue_of_finite_flat`; `ModularCurve.JZero_exists_abelJacobiCard`; and `GaloisRep.isDiscreteValuationRing_ratLocalizedAt`. The source boundary is closed only through the selected layer; no claim is made that all lower dependencies or the external Lean replay are complete. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 59. Néron-kernel counting and Frobenius torsion foundation layer (§6.132)

Section 6.132 pins fourteen theorem/solution pairs (28 exact blobs) at `anthropics/fermats-last-theorem @ 6e837e75355538c7f80bab5b956861e86c4eacc2`. The selected layer comprises the algebraic-extension Krull-dimension bound, finite geometric-section criterion, scheme-kernel pullback base change, special-fibre scheme-kernel finite/rank theorem, finite-index open immersion, finite section-count bounds, separated-target uniqueness over a valuation ring, Hecke action commutation, the J-zero abelian-scheme bundle, Hopf-algebra torsion construction, finite-flat scheme multiplication, residue-algebra lifting, Abel-Jacobi torsion cardinality and the localized DVR.

The selected wrapper/solution blob SHAs match the immutable source tree. Their direct theorem imports expose a further 25-file-name frontier, not yet pinned: `ValuationSubring.ringKrullDim_le_toENat_trdeg_rat_add_one`; `AlgebraicGeometry.isFinite_schemeKerStr_and_finrank_le_of_isOpenImmersion_torus`; `AlgebraicGeometry.finite_and_natCard_le_finrank_tensorProduct_sections_of_isFinite`; `AlgebraicGeometry.finrank_sections_eq_finrank_tensorProduct_of_isPullback_residue_of_isFinite`; `AlgebraicGeometry.exists_relJacobian_of_smoothOfRelativeDimension_one_of_finiteMapData`; `ModularCurve.exists_smoothProperModel_jZero_relCurve_finiteMapData_ratCurveModel`; `ModularCurve.isCurveOver_modularFunctionFieldFullC`; `ModularCurve.IsPlaceReductionModL_coordinate_clauses`; `ModularCurve.transcendental_jqNModC`; `ModularCurve.ord_cuspInftyBar`; `ModularCurve.hasPrincipalDivisors_modularFunctionFieldBar_unconditional`; `GoodReductionJacobian.RelativeGroupLaw.exists_grpObj_schemeKer_eq`; `AlgebraicGeometry.exists_hopfAlgebra_flat_of_grpObj_over_spec`; `AlgebraicGeometry.locallyQuasiFinite_of_forall_locallyQuasiFinite_schemeFibreEndo`; `GoodReductionJacobian.RelativeGroupLaw.fibre_schemeNsmul_eq_schemeFibreEndo`; `GoodReductionJacobian.RelativeGroupLaw.fibre_mul_comm`; `GoodReductionJacobian.RelativeGroupLaw.locallyQuasiFinite_schemeNsmul_of_isUnit`; `GoodReductionJacobian.RelativeGroupLaw.locallyQuasiFinite_schemeNsmul_of_finite_torsionSubset`; `GoodReductionJacobian.RelativeGroupLaw.flat_schemeNsmul_of_isFinite`; `AlgebraicCurve.Pic0_finite_torsion_pow_char`; `GaloisRep.irreducible_natCast_ratLocalizedAt`; `ModularCurve.isSeparable_jqNModC_of_good`; `ModularCurve.essFiniteType_modularFunctionFieldFullC`; `ModularCurve.heckeAlg_smul_comm_of_forall_gen`; `ModularCurve.heckePic0Bar_smul`. S5 remains **PARTIALLY_SOURCE_AUDITED**; external Lean 4.33.1 replay remains **NOT_RUN**.


## 60. Compact valuation/counting/rank graph closed to direct helper pins (§6.133)

Section 6.133 adds seven theorem/solution pairs (14 exact source blobs). The compact layer comprises the valuation-subring comap Krull-dimension inequality, finite rank of the split-torus scheme kernel, finite section-count bound by tensor rank, and equality of section rank under residue-field pullback. The direct helpers are the comap/transcendence-degree dimension inequality, algebra-hom cardinality bound by tensor rank, and global-sections pullback/tensor-product equivalence. All selected blobs match the fixed FLT source snapshot and the selected files contain no `sorry`, `admit`, `axiom` or `unsafe` token.

This closes only the compact dimension/counting/rank subgraph. Twenty-one theorem imports remain below the model construction, finite-flat multiplication, modular-function-field, period-lattice/Abel-Jacobi and Hecke-action packages; see the machine status for the exact list. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 61. J-zero abelian-scheme model source boundary (§6.134)

Section 6.134 adds three theorem/solution pairs (six source blobs) at the immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`: relative Jacobian existence from smooth relative-dimension-one finite-map data, the smooth proper model of the J-zero modular curve, and the curve-over property for the full modular function field. These are the immediate theorem dependencies of the J-zero abelian-scheme property bundle. All six SHAs match the immutable source tree.

The first proof exposes seven missing theorem dependencies around relative-Picard representability, finite-etale chart sections, base-change, affine opens, finite-etale descent, reducedness and the relative Picard group law. The second proof exposes eight missing Igusa/chart/fibre-model declarations. The exact fifteen names are recorded in `data/audit-status.json`. This source boundary does not establish the model transitively. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 62. Relative Picard, finite-etale chart sections and Abel-Jacobi group law (§6.135)

Section 6.135 adds seven theorem/solution pairs (14 source blobs) at the fixed FLT snapshot. They close the direct theorem imports of the relative Jacobian existence proof: relative Picard Zariski sheaf and open-chart representability, properness/geometric connectedness, smoothness, finite-etale chart sections, representability descent, etale reducedness, and the Abel-Jacobi relative group law. The selected source blobs match the upstream tree and contain no `sorry`, `admit`, `axiom` or `unsafe` token.

The proof bodies expose the next unpinned imports: sheaf/representability and affine-limit criteria, Riemann-Roch/finite-etale chart sections, Cartier-divisor graph and universality/invertibility lemmas, Poincare pullback compatibility and point/ Picard equivalences. Exact module names are in `data/audit-status.json`. This closes one source layer, not the full relative Jacobian or abelian-scheme model. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 64. Relative Picard direct-support sources pinned (§6.136)

Section 6.136 adds 37 theorem/solution pairs (74 blobs) at the fixed FLT snapshot. They close the direct custom theorem imports of the seven §6.135 support proofs for relative Picard representability, affine-limit finite presentation, Cech/section base-change, Cartier-divisor support and twist modules, finite-etale descent, Riemann-Roch charts, and Abel-Jacobi/Poincare compatibility. Every wrapper/solution SHA matches its upstream blob; source scans found no `sorry`, `admit`, `axiom` or `unsafe` token in the 37 solution files.

A union scan against the full package and current registry leaves 103 lower custom imports: 15 definitions and 88 theorem modules. The current source boundary is not a transitive proof closure. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 65. Definition support for the relative Picard source graph (§6.137)

Section 6.137 adds 15 definitions directly imported by the §6.136 support package, plus the SymmetricPower definition and the inverse-module invertibility theorem/solution pair. The additions resolve the definition-level AffineLimit, Cartier-divisor, Picard, coherent-base-change, descent and smooth-proper curve support. All blobs match the immutable source snapshot; the selected definitions and theorem solution contain no placeholder or axiom markers.

The direct import requirements of the added definition files are now present in the source registry. This does not close the 87 remaining theorem modules in the §6.136 lower frontier and does not constitute full S5 source closure. External Lean 4.33.1 replay remains NOT_RUN.


## 66. Curve-model and divisor-class support layer (§6.138)

Section 6.138 adds nine theorem/solution pairs (18 blobs) at the fixed FLT snapshot. They cover the curve-model genus identity, H0 section-rank/ideal-kernel tensor identity, divisor-class map construction, function-field polynomial map, stalk and closed-point range, affine-open refinements, and principal-divisor sums. All wrapper/solution SHAs match; proof scans found no placeholder or axiom tokens.

Twenty lower theorem modules remain beneath these sources and are tracked in the S5 machine audit. This is not full transitive closure. S5 remains **PARTIALLY_SOURCE_AUDITED**.


## 67. Curve-model valuation and Cech support layer (§6.139)

Section 6.139 pins nineteen theorem/solution pairs and two definitions (40 blobs) at the immutable FLT snapshot. The sources cover genus/function-field, divisor-class and curve-over compatibility, Cech H0/H1 ranks, invertible-module tensor identities, place/valuation behavior, affine-open refinements and principal-divisor sums. SHA checks matched upstream; selected source scans found no placeholders or axiom markers.

Seventeen lower theorem imports remain unresolved beneath this support layer; see the current S5 machine next_action. This source boundary does not imply transitive closure or a Lean 4.33.1 replay.

## 68. Recursive curve-model, Cech and invertible-module support (§6.140)

Section 6.140 adds 25 theorem/solution pairs (50 exact source pins) at the immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. The package contains the seventeen direct imports below §6.139 and eight recursively exposed support pairs for separability, places, Cech/Riemann–Roch, valuation and invertible-module identities. Every wrapper/solution SHA matches the exact upstream source tree; selected source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.

The combined registry-aware import scan leaves eight lower theorem modules open: `AlgebraicCurve_mem_adeleSpace_iff_mem_repartitions`, `AlgebraicCurve_mem_repartitionsOf_iff_coe_mem_adeleBdd`, `AlgebraicCurve_exists_forall_adicValuation_sub_le_of_riemannGenusReachedAt`, `AlgebraicGeometry_Scheme_Modules_IsInvertible_isIso_ev_app_and_isIso_curry_braiding_ev`, `AlgebraicGeometry_Scheme_Modules_ofUnitSection_sectionDual_app`, `AlgebraicGeometry_Scheme_IdealSheafData_exists_comap_eq_of_openCover`, `AlgebraicGeometry_Scheme_IdealSheafData_ideal_comap_of_le`, `AlgebraicCurve_Place_exists_forall_adicValuation_sub_eq`. This closes the selected source-import layers only; it does not establish transitive S5 closure or a local Lean 4.33.1 replay.

## 69. Adelic, Cech and invertible-module import closure (§6.141)

Section 6.141 pins thirteen theorem/solution pairs (26 exact source blobs) at the immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. The package contains the eight theorem imports identified below §6.140 plus five recursively exposed support pairs for the adelic space/repartition equivalences, genus-reached Riemann–Roch, tensor-inverse identities, and Place valuation estimates. All wrapper and solution blob SHAs match the upstream tree; selected source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.

The combined registry-aware custom-import union of these thirteen solution bodies resolves to existing pins or files in this package. This closes the selected curve-model/adelic/Cech/valuation/invertible-module source-import branch at its direct-import boundary only; it does not close S5 or constitute a local Lean 4.33.1 replay.

## 70. J-zero Igusa and characteristic-p model source imports (§6.142)

Section 6.142 pins eight theorem/solution pairs and the JacJ1_ChartAlgebra definition (17 exact paths) at the immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. They are direct imports beneath the already-pinned J-zero model roots. The selected theorem sources contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.

The combined source-import scan exposes 25 direct unpinned paths (22 theorem modules and three definitions). The generic-fibre rat-place helper exposes two additional unpinned PlaceOfPoint theorem pairs. No transitive closure of the J-zero/Igusa model construction is claimed.

## 71. J-zero Igusa model and characteristic-p import layer (§6.143)

Section 6.143 pins 24 theorem/solution pairs and three definitions (51 exact source blobs) at immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. The selected files cover the direct generic-fibre, chart-algebra, cusp-chart, coefficient-reduction, integral-coefficient, finite-map and PlaceOfPoint dependencies of the J-zero Igusa model roots. Every SHA matches the pinned upstream tree, and source scans found no `sorry`, `admit`, `axiom` or `unsafe` tokens.

A follow-up source inspection of the 34 theorem/solution pairs leaves 27 genuinely unpinned theorem modules and one definition (`Definitions/Def_ValuationSubring_RatPlaceCenterHelpers.lean`). Six similarly named definition paths were false candidates caused by a path-prefix transcription error; the correct actual definition paths were already pinned. The exact 28-path frontier is recorded in `data/audit-status.json`. The J-zero/Igusa model branch is not transitively closed, and no external Lean 4.33.1 replay is claimed.

## 72. Regular-prolongation, modular-polynomial and two-chart support (§6.144)

Section 6.144 pins 27 theorem/solution pairs and one rational-place centre helper definition (55 exact source paths) at immutable FLT snapshot `6e837e75355538c7f80bab5b956861e86c4eacc2`. All source SHAs match the upstream blobs; selected proof sources contain no `sorry`, `admit`, `axiom` or `unsafe` tokens.

The registry-aware union of their complete import headers resolves to current pins or the §6.144 batch except for 47 theorem imports and one supporting definition. Their exact identifiers are recorded in `data/audit-status.json`. The source boundary is partial; no external Lean kernel replay is claimed.

## 73. Frobenius-density prime selectors are implemented; lower analytic boundary — 28 December 2026

The historical import-layer notes above are source-inventory snapshots, not evidence that a root mechanism is absent. A direct proof-body inspection at the immutable upstream revision `6e837e75355538c7f80bab5b956861e86c4eacc2` resolves the current Chebotarev/Eisenstein root-level question:

1. `FrobeniusDensity.Statement` supplies a prime outside every prescribed finite set for each automorphism, with a power conjugate to arithmetic Frobenius. `FrobeniusDensity.statement` is obtained from `FrobeniusDensity.DegOneAsymptotic`; its solution composes `summable_degOne_term` and `degOneSum_add_log_isBigO`.
2. The q' auxiliary-prime selector applies this result to complex conjugation. Trace zero and determinant −1, together with Frobenius trace/determinant compatibility, yield a good q' outside the finite excluded set with `p | a_q'` and `p | q'+1`.
3. The p-step good-prime witness uses residual irreducibility and the open kernel of the Galois representation. If every good prime outside M had the Eisenstein trace congruence, Frobenius density would force a nonzero fixed vector and then a stable line, contradicting irreducibility. It therefore produces ℓ with `p ∤ (a_ℓ−ℓ−1)`.
4. The constructed Néron data supply `Φ_eisenstein`; the chosen Hecke operator annihilates the component group but is nonzero modulo the maximal ideal. Combined with Raynaud's finite-part inclusion and the toric/inertia exclusion, this feeds the lower-Hecke-torsion detector.

**Classification:** the q' and p-step Frobenius/Chebotarev prime selectors and the Eisenstein component-group use are implemented root mechanisms. The FLT-side degree-one analytic proof bodies are present; their lower dependency is the pinned Mathlib trust boundary detailed in §10.6, not a missing FLT proof body. The Frobenius² fixed-point, finite kernel-coset representative, scheme-kernel/section-bound and factorial scalar mechanisms are source-traced in §75. The remaining geometric audit lies below the constructed Néron package: relative Picard, DR/Čech/Igusa, Raynaud, component-group/finite-part and supersingular-node/toric-rank support. Reopen only a named material dependency; do not expand the 47-module §6.144 frontier as a batch.

These findings do not promote S5: it remains **PARTIALLY_SOURCE_AUDITED** until the R1-B lower-support and primary-source gates are met.
## 74. Degree-one analytic route is source-traced; exact Mathlib trust boundary — 28 December 2026

A further inspection of the source bodies at FLT revision `6e837e75355538c7f80bab5b956861e86c4eacc2` shows that `summable_degOne_term` and `degOneSum_add_log_isBigO` are implemented, rather than missing FLT-side obligations. Their proof roles are:

1. `summable_degOne_term` reduces to finiteness of the ideal-norm Dirichlet series for `s > 1`, reindexing nonzero ideals by their norm and converting the nonnegative `ENNReal` series to an `ℝ` summable series.
2. `degOneSum_add_log_isBigO` splits the prime-ideal sum into the degree-one part, a finite excluded-prime cut, and the residue-degree-at-least-two tail. The full prime-ideal sum is compared with the logarithm of the ideal-norm sum by Euler-factor inequalities; the latter has the Dedekind-zeta residue limit.
3. The external Mathlib pin is fixed by the FLT `lake-manifest.json` to `db584cd6d46c92f209a44c0f1c829460d327499d`. At that revision, the Dedekind-zeta residue theorem is the Dirichlet class-number formula; its proof composes the ideal-count-by-norm asymptotic with the generic L-series Abelian theorem. The ideal-count asymptotic uses geometry-of-numbers lattice counting in each ideal class under the Minkowski embedding, with covolume and fundamental-cone calculations.

Thus the two named FLT analytic wrappers are source-traced, not open tasks. The Mathlib results are an explicit pinned external trust boundary, not an independent replay carried out by this repository. Exact FLT and Mathlib blob hashes are recorded in S5 root matrix §10.6 and `references/PINNED_SOURCES.md` §119. The remaining S5 lower-support audit is primarily geometric: relative-Picard/DR/Čech/Igusa/Néron/Raynaud, component-group/finite-part and supersingular-node/toric-rank foundations; preserve `PARTIALLY_SOURCE_AUDITED`.
## 75. Frobenius² fixed-point and finite-to-toric cardinality chain — 28 December 2026

The root-level geometry previously listed as an open Frobenius-square/cardinality branch is implemented. Its exact theorem/proof bodies and blob hashes are recorded in S5 root matrix §10.7. The chain is:

1. `JZeroNeronObjectAtP.finite_fixedPoints_frobSp_comp_self` reduces to the finite-field modular-function-field Frobenius pushforward theorem. Its proof applies the generic curve/Pic0 fixed-point/resultant theorem after constructing the constant-field embedding and checking the Frobenius action on the coefficient subfield.
2. The common kernel of the two degeneracy pushforwards maps, by `ribet_coords'`, into the finite fixed-point set of Frobenius squared. `exists_finset_kernel_coset_representatives` chooses representatives and proves that each fibre is a torus coset using equality of both abq-fibre coordinates.
3. The special-fibre common-kernel group scheme contains the torus as an open-and-closed subgroup; the finite coset decomposition yields the open-immersion criterion, and the general torus/kernel lemma bounds its finite scheme kernel by `|S|·m^toricRank`.
4. The Henselian section-count theorem transfers the special-fibre rank bound to a bound on the characteristic-zero extending points. The factorial finite-subgroup lemma, with the lower bound `m^toricRank` for toric torsion, then gives a scalar multiple in the toric subgroup.

**Correction to the audit boundary:** fixed-point finiteness, finite coset representatives, scheme-kernel/section cardinality and factorial annihilation are not open root mechanisms. The remaining geometric source work is below the constructed DR/relative-Picard/Néron/Raynaud package and its component-group/finite-part outputs, with supersingular-node/toric-rank foundations. Static source inspection only; no independent rebuild of the upstream FLT project is claimed.