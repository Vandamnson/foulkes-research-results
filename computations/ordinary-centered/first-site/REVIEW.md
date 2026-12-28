# Internal review of the first site

Internal mathematical and computational review, 28 December 2026. Earlier analytic and algebraic results are used as research drafts. Independent review and formal verification are pending.

## Algebra and application

The Euler factors at degrees $-1$ and $-2$ must both be retained. The second one has the extra length $i+1$. Substituting them in the expansion produces the two coefficients in (4). The [examples](examples.txt) compare 225 instances against the original alternating pair and test the two decompositions of the hook expression.

For (5) the lower index of a reflection is $P-1$, with $P$ allowed to be one. The unpaired single has $v\ge t+2$. In the step range the upper index is at most $(D-3)/2$, and in a reflection $P=X+t\ge t+1$, so the bracket ranges suffice. The proof of (9) uses the relation between the coefficients at opposite ends. For $r$ odd one unit step can be needed before the steps of size two. The exceptional input $r=5,D=3,u=0$ fails that auxiliary requirement. The two permitted values of $k$ give the nonnegative lists [computed by direct multiplication](examples.txt).

In the section calculation the resolution length and each twist are used separately. A surviving positive cohomology group on a factor of dimension $d$ at position $p$ requires $d<p$ when the twist is at least $-p$. Here the first twist is positive throughout. Thus no extra generators occur. On the line the bound two comes from the difference of the two shifts across the nonlinear map in the original resolution. The [short exterior test](exterior.txt) examines the odd multipliers and the specified exclusions separately.

## Ranges and arithmetic

The first test is used for $N\ge503$ with $S\ge42$, and for $96\le N\le502$ with $S\ge21$. The latter uses running parameters $N'$ down to 95 and $S'$ down to 20 because $r$ is lowered by one. The second test covers the smaller parameters and the low range $7\le N\le95$. For $N\ge503$ the three lists of profiles include every location of the largest parameter, except for the direct Gaussian calculation and $D=3$. The separate reflection at $D=5$ needs an explicit calculation only for $Z$.

* For the modular arithmetic in [the finite sweep](finite.cpp), the final entries compared are nonnegative and strictly below the modulus by the multinomial bound. The reflected $F$ uses the stated earlier classification to guarantee this. For [the bounded sweep](bounded.cpp) the degree of a large intermediate product is immaterial to reduction modulo a power of two. Final comparisons use the bounds for their own entries with the extra sign bits. Both recurrences use a denominator with constant coefficient one.
* The [inventory](verify.py) counts the families and the lower-order coefficient comparisons by their parameter ranges. The full runs and the shorter replay are distinguished in [the reproduction instructions](README.md#reproduction). The check of small parameters has one exception in 445,778,132 step-two and 9,735,870 step-one comparisons combined, addressed above.
* For the infinite calculation, [the product model](profiles.py) was compared with 457 direct expansions. The polynomial calculation covers 6,969 inequalities with one unbounded part. The penalty at negative arguments uses the principal polynomial there, since the true coefficient vanishes. In the part of each interval where only a bounded argument is possible, the upper envelope needs a part one in the denominator unless the maximum index is zero. This is checked in the program and by the inventory.

## Analytic proof

On the unit circle only the entire polynomial enters the inversion and the application of the maximum modulus principle. On a tilted circle with positive real parameter, the individual summands have no poles. In particular the deformation for an individual rational function stays strictly to the right of the imaginary axis. Through the first $L$ coefficients, the two canceled parts one leave parts two and three, which is sufficient when the added bracket has length at least two.

The [scale estimates](scale.txt) and [outer bounds](outer.txt) treat the changed numerator and denominator list lengths separately. The use of two additional numerator ones changes both the outer logarithmic cost and the estimates for large tilts. The [central integrals](integral.txt) and [large tilt bounds](edge.txt) are computed with directed rounding. On the unit circle the comparison against the outer cost uses a common upper bound for the variance after integrating each summand on its own scale.

The statement in this draft does not assume signs at all weights of the remaining section terms. The consequences of the earlier exterior classification are reported with their exceptions in Theorem 1.
