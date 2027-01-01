# Internal review of the three-cofactor proof

This is a research draft, reviewed within the project with separate Codex derivations and supplementary calculations. Independent mathematical review and formal verification remain pending.

## Limits of the statement

The adjacent comparison has $b=n+1$. The new map $B$ acts after removing the first column at last part one. Restoring that column uses the quotient by $jJ$, so an injection to $E$ alone would not suffice. The gradient calculation in [the main proof](Proof.md#2-removing-the-full-column) puts the whole image in the orthogonal complement of $jJ$.

The proof uses the hypothesis $q=\mu_{n-1}\ge3$ to take three successive maximal-minor derivatives. In odd order it is also used before the first critical-height argument. The proof does not give this conclusion for $q=2$. The last-part-at-least-two branch uses the earlier [four-slot theorem](../four-slot-transfer/Four.md#1-statements).

## Points checked

* At odd order, the vanishing at height $D$ in [the square argument](MarkedSquare.md) must be the labelled version because the remaining donors are alternating. The full-height rectangle is excluded even at $q\ge n$ by the second pair of equal derivatives.
* The [triangle differential](Triangle.md) is used initially without assuming any cube vanishes. Its first equation involving $W$ retains the term $-D_{u,Z}C$. The [cubic argument](Cubic.md) checks both the sign and the factor $n$ from the adjugate. The norm estimate also treats $V=0$. Only after the cubic argument can one use the homogeneous version of the triangle equations.
* In [the repeated case](Double.md), the restriction $E_{pa}E_{ha} K=0$ is essential. A restriction with $E_{pa}^2$ in its place would allow the type $(2,1,-3)$, whose compressed scalar is $-2$. The equal-degree calculation is included to establish the single power required.
* For [three distinct omissions](SquarefreeThree.md), swapping the free position gives equal expressions on the same initial polynomial. Projection to the five-slot types is made before cancelling the strict transfers. The final signed-minor identity is averaged over the three choices of the distinguished occupied slot. The individual operators need not act by scalars on the invariant lines.
* The earlier [critical-height argument](../critical-height/Height.md), [full-height descent](../critical-factor/Descent.md), [three-slot model](../critical-factor/Pair.md) and [alternating quotient](../alternating-recovery/Recovery.md) enter with the indicated heights and symmetries. The present checks do not independently validate all earlier drafts.

## Reproducibility

See the [check guide](README.md). The small-rank tests use the rational basis formulas of [Molev, Theorem 2.3](https://arxiv.org/pdf/math/0211289#page=11) reduced modulo $1{,}000{,}003$. The checks supplement a proof that treats arbitrary $n$. They are not used to infer a rank at larger orders.
