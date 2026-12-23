# Review of the simultaneous incidence calculation

Internal review, 23 December 2026. Independent review and formal verification are pending.

## The geometric argument

1. The [section model](Incidence.md#2-a-vanishing-theorem-for-higher-orders-of-divisibility) is used only in degrees $c\ge a$. Both line twists are nonnegative. Dividing by the exterior Vandermonde costs $j-1$ per free variable. This accounts for the $+1$ in $c+1-j-K$. With $j=0$ the free projective space is a point and its indicated twist is harmless.
2. [The new equations](Incidence.md#3-eliminating-the-free-factor) impose divisibility in the whole binary form variable, then pull back by flat multiplication. This order retains the scheme structure when copies of the repeated root go to both factors. The binary annihilator of $X^mU_j$ has dimension $m$ and is $X^{j+1}U_{m-1}$, giving $-z(j+1)$ in Koszul position $-z$. The relation for the line bundle on $W$ follows from pullback of the degree-one bundle on the product form. The resulting degrees include the twist from eliminating $W$.
3. The middle projective space produces no positive cohomology. If its dimension is zero, its weight is zero. For the right projective space the condition for top cohomology is $z\ge m+2-K$. Even allowing cohomological degree one on the line, a positive total degree then requires $i\ge z$. At $K=2$ only $z=m$ can need this test.
4. In [the weight calculation](Incidence.md#4-weight-exclusion), the $i$ factor is $i(2u+i-2K+3+2y)$. An initial derivation overstated the loss by $i^2$. The direct expansion in the check detected the error. Formula (8) uses the smaller loss throughout. The lower estimate at $e\le-2$ relies on $p+d\le mq$ since $2d-2P=-2(p+d)$. Both the negative line case and $e=-1$ are treated separately.
5. For the [ordinary lower bound](Incidence.md#5-two-interacting-corrections-with-no-extra-cost) it is enough to exclude positive even degrees for the kernel in P (7). The contribution of its degree-one group to the lower bound for degree zero has positive sign. The earlier derivation of the connecting map and the associated graded concentration for the two separate corrections remain dependencies. There is no assumption of maximal rank for the connecting map.

## Evidence and scope

* The [Euler check](equations.txt) covers 708 instances at $m=5,7,9$, $j=0,1,2,4$ and $K=1,2,3,4$. Some free parameters here fall outside the hypotheses on a partition, testing the bundle formulas separately. Agreement of Euler characteristics alone cannot justify the vanishing. At $m=19,j=2,i=2,K=2$ the simultaneous resolution has no terms above total degree one after ambient cohomology.
* The [weight check](weights.txt) compares (8) with the direct upper weight of (6) and includes 171,048 calculations with first-line degree at most $-2$. The test ranges include $L=7$ through $33$, $m=L,L+2$, $q=3$ and the largest permitted $q$, all $K=2,\ldots,q+1$, and extreme divisor indices.
* The [two-site count](Counting.md) uses the first-row Weyl rule and a separate exterior calculation. Its small examples are checked by enumerating symmetric powers of monomials. Only the large example uses the geometric lower bound for comparison. The two actual multiplicities there are computed directly by the two-site formula.
* The new conclusion removes a cutoff within the two-correction argument. The prior uniform hypothesis (1) and the restriction on the list remain. Extending the geometric vanishing to $K>2$ does not identify the maps between three or more corrections.
