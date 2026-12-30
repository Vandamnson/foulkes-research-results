# Internal review

26 December 2026. This is a self-review of [the comparison](Proof.md) and [the determinant lemma](Core.md). Neither the review nor the scripts constitute independent mathematical review or formal verification.

## Counting multiplicities

* The comparison uses the character with reference width $b$. Simultaneous site permutations act trivially at this even width. A factor of $\operatorname{Sym}^e H$ paired to the core character $\det^b$ selects the single label $(b^q,b-e)$ on the other factors by duality. Taking the highest spaces on the remaining rows counts multiplicities without including dimensions of coefficient modules.
* Each large profile is paid for by the splitting inequality, which can cost another copy of a small profile. The first version of the coefficient construction gave two copies. This suffices for the ordinary inequality but would lose the factor of two in the stronger conclusion. The revised construction gives four, so $S\le2\sum A_{\mathcal L}$ and $T\ge4\sum A_{\mathcal L}$ give $T\ge2S$ in the specified second branch.
* The argument for few short rows uses the proof of the earlier missing-column estimate before its final relaxation. The supply of low-degree columns now uses $g+4l+3d-2\le b$. In ordering the blocks the two distinguished columns must occur together before counting a prefix as containing a nonrich site outside that pair. The remaining demand then counts at most $g$ tall minors and at most $2g$ one-row factors. This change is needed at width $4g$ up to lower-order terms.

## Independence and symmetry

* Selecting three disjoint sublists leaves at least $d^2+6$ slots before removing full groups. Their character and ground costs add, since the unused elements of each selection can be returned to the remaining list. On a common functional with parameter $x$, the four products have orders $0,q(d-1),2q(d-1),3q(d-1)$. The [test](invariants.txt) includes the case where all selected slots have the same type.
* A common factor can vanish on that particular family of functionals. Independence is established before multiplication by the residual factor. The latter is nonzero on its own by the tag assignment and Fermat specialization. Multiplication then preserves independence in the full polynomial ring. Recovery uses arbitrary functionals on symmetric powers, since an evaluation using only repeated single covectors could lose factors.
* The congruence in the assignment is modulo $2dq$. Division by $q$ gives $R\equiv-N_0$ modulo $2d$, which makes the remaining ground count divisible by $2d$. The [assignment check](assignment.txt) also tests that every determinant receives exactly $d$ different slots and avoids repeated tag colors.

## Projection and recovery

* The normal derivative argument applies separately for each fixed mixed monomial. Only the pure sites are projected at this step. Their number is sufficient because mixed negative degree is at least twice their complementary site count. The pivot-letter estimate uses the cap before projection. No such cap is assumed afterwards. [Rank tests](restriction.txt) check scalar negative letters by modular elimination or a diagonal minor. A nonzero minor modulo the prime suffices for nonvanishing over the rationals.
* The separate $C$ reserve avoids any lower bound on ground count after the pure projection. A positive-order correction from this reserve contains an inserted $(1,1)$ bracket. A $B$ contraction there leaves a positive $Z$ degree with negative degree zero. Either mode vanishes under recovery. Positive dummy degree is discarded first. Among the remaining terms no pure singleton may be deleted, since projection can create it.
* The [exact tests](equations.txt) take three core letters and one letter of each other kind. They include one smaller determinant square per reserve and the six-site choice of the proof. In this one-letter specialization the dual basis is $Q^\alpha D_B/(\alpha!(n_B+qn_B/d)^{\overline{|\alpha|}})$ by the commutator formula. For several letters the argument uses the full dual basis as in [the earlier lift](../staged-lift/Proof.md#5-imposing-the-remaining-equations).

## Scope

The asymptotic assertion also uses the earlier large-gap and stabilization inputs indicated in the proof. The checks do not reprove those results. The finite inequality has deliberately large constants. The [examples](Proof.md#6-two-families-at-the-limiting-ratio) verify nonzero source by explicit polynomials. The general odd-width improvement and the unrestricted comparison remain open in this draft.

## Rank check correction, 30 December 2026

The modular elimination in [restriction.py](restriction.py) now uses a fixed total order on coordinates. Taking the first entry of a changing dictionary could select a new pivot while an earlier pivot still occurred in the vector. The original implementation did not guarantee a valid rank calculation. Rerunning with ordered pivots reproduced the saved output exactly. This correction affects the finite check only.
