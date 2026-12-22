# Internal review of the missing-row criterion

[Paper](Window.md) · [Reproduction and dependencies](README.md#reproduction)

This review and the calculations were made within the same project. Independent review of this proof and the earlier inputs is still needed.

## Exactness and its limits

The [earlier common-root proof](../common-roots/Mixed.md) assumes enough copies of the longest tail entry for the outer Koszul resolution to remain exact after shear invariants. This paper retains the alternating sum of the terms. It uses the shift estimate of Sections 3 through 5 of that proof for the individual terms, before the last passage to a quotient. The shift argument counts the unused ordinary sites in the term with $s-j$ such sites. That count still works for $s>a$ with the revised budget through $b$. The proof uses the Grassmannian resolution and the shuffle formula from [Many](../common-roots/Many.md), including the stated representation-theoretic inputs there. They have not been independently certified here.

In [Lemma 3](Window.md#2-outer-koszul-terms), the exterior variables are shear trivial. In the bottom row of the spectral sequence positive outer homology can only be killed from above. A last index that moves by one can occur together with an initial displacement by two. The separate case based on the first selected binary index is needed when the width is two. If the last index stays fixed, the second binary part of the obstruction is at most $q$ before the exterior shift. We used the weaker upper bound $jc$ for the shift.

## The two complexes

The [common-root expansion](Window.md#4-two-expansions-with-common-coefficients) applies the free Euler identity to each module separately. The bound $c_s\le a-rk$ leaves room for both twists for every $i\le k$. The first incidence factor in [Section 5](Window.md#5-locating-the-virtual-terms) has no higher cohomology. On the other factor the largest twist in the exterior sequence can equal $-i$ at $u=0$, $l=i=k$. It is acyclic there. The calculation requires concentration in degree $i$, allowing zero groups. Flatness over the first factor ensures that tensoring the incidence resolution by an individual sheaf preserves exactness.

The outer differential commutes with the incidence calculation. The cochain degree of the latter is $i-l$, always nonnegative. Taking that differential first leaves only the degree-zero row and hence no positive total cohomology. In the other order total negative degrees are subquotients of the possible negative outer degrees after tensoring with $F_l$. This justifies bounding them before taking any final alternating sum. The estimate includes the full exterior-weight correction $l(s-l+1)$ in (9). Replacing it by $ls$ would lose the arithmetic cancellation in (11). Ties in the arithmetic bound show why the statement keeps a strict inequality on $B$.

At odd gap [Lemma 5](Window.md#6-from-binary-weights-to-multiplicities) proves nonnegative weights. Among the 780 differences tested, 145 have a negative highest weight multiplicity. The distance restriction removes the reflection term in (13). At even gap the symplectic argument applies to the whole character. When $a<s\le b$ there is only a target term, handled directly by the negative cohomology bound.

The [asymptotic reduction](Window.md#1-a-finite-criterion) also assumes the [short third row](../moving-center/Center.md#1-statement) and [distributed shear](../distributed-shear/Comparison.md#1-the-result) estimates and the [mixed formula](../mixed-center/Mixed.md). These are separate earlier drafts.

## Exact records

The [incidence test](incidence.txt) covers 3,972 nonzero coefficients of the intermediate characters, including 18 negative coefficients. Every negative coefficient was outside the necessary window. Both lines of (8) and the two sums in (4) were checked as whole binary characters on six profiles. The mixed and Grassmannian site calculations share a branching routine. A separate [check at reference width zero](endpoints.txt) gave the two claimed multiplicities and the four terms $29,40,10,0$ of the negative example. It also verified 286,083 arithmetic inequalities, including 8,276 ties, and 175,950 combinations of shuffles and row counts. The small finite tests check intermediate identities without extrapolating their signs.
