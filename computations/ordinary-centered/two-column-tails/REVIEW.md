# Review record for Two-column tails

Internal review of 21 December 2026. The argument and its dependencies are research drafts. Independent review and formal verification remain pending. The sign and moment tests are finite calculations.

## Overlap with earlier work

* [Shifted, (1) to (4)](../super-characters/Shifted.md) gives the full binary weight polynomial. That result allows every gap, proves nonnegative cumulative sums, and gives a sufficient condition for each separate difference. In [Theorem 2](Tails.md#2-the-first-positive-difference) the non-strict cutoff $L$ is precisely the previous sufficient bound in different variables. The use of one summand to give the strict interval $I$ is an additional argument.
* [Full height through width four](../root-contraction/Width-four.md) already includes the non-strict comparison in [the first column draft, Theorem 5](../column-fraction/Column.md#12-consecutive-degrees-at-full-height), since at most three boxes outside the first column force $\lambda_3\le4$. That newer theorem also identifies the strict rows. It is **Theorem 1** of the first column draft that is used here, for $m$ proportional to $a$ and $n=o(a)$.
* [Dense](../binary-asymptotics/Dense.md) treats the region near full height at fixed gap and fixed number of missing rows. Its bounded product estimate need not be uniform in these parameters. The proof in Sections 4 to 9 uses the ratios of the exact summands, including the effect of the varying centers in (18).
* The other inputs in [Section 3](Tails.md#3-reduction-to-two-long-columns) are the [hook identity](../binary-asymptotics/Hooks.md), the strict part of [Connected](../binary-asymptotics/Connected.md), the bounded-temperature estimates in [Proportional](../binary-asymptotics/Proportional.md), and [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) at $b>3a$. We use the exact summands from [Two-columns, (2) and (3)](../binary-asymptotics/Two-columns.md) and the [rectangle estimates](../binary-asymptotics/Growing-tails.md#5-bounds-for-the-gaussian-polynomial). The full relative-gap theorem and the sign assertion in Dense are unnecessary. We checked the hypotheses of the earlier results here. We have not re-proved all their inputs.

## A sign correction

The initial version of [Two-columns, Section 2.3](../binary-asymptotics/Two-columns.md#23-near-equal-top-rows) missed a minus sign in (9) and in the normalized factor just below. For a symmetric Laurent polynomial with weight $s$ and its neighbor $s+2$, set $u=(s+1)/2$, $z=e^{\xi/2}$. The multiplier for the difference and its reflection, averaged, is
$$
  \frac{z^{-s}-z^{-s-2}+z^s-z^{s+2}}2
        =-2\sinh(u\xi)\sinh(\xi/2).
$$
The old displayed integral therefore had the opposite sign. On the imaginary axis the corrected expression is $2\sin(u\theta)\sin(\theta/2)$, giving the positive leading term already stated there. [Height, Section 3](../binary-asymptotics/Height.md#3-near-equal-top-rows) and [Dense, Section 5](../binary-asymptotics/Dense.md#5-the-center-and-the-discarded-index) invoke this integral and use that positive term. Their estimates in absolute value are unaffected. We corrected both signs in the source and refreshed the 17 linked checksum manifests. Equation (24) of this draft derives the multiplier directly. [The regression check](moments.py) compares its constant term to the original adjacent coefficient subtraction, including the middle weight.

## Checks on the proof

1. In (6) the extra variable $v$ can lower the exponent for $k>3$. The quadratic lower bound preserves uniqueness of the initial coefficient. The two orientations have different initial indices. In (10) it is $k=n,j=h=0$ when $n\ge2$. Both formulas give difference one.
2. Cartan multiplication in Section 2 takes place in a domain. Only occurrence of each indicated highest weight is used. The shifts of the other terms in (5) can lower a first difference if the interval is extended too far. Intersecting with $K\le L$ is necessary for this argument.
3. In (9), if $d=1,2$ or $\alpha=1,2$ the floor terms in $P$ can vanish. The $x$ term always survives. The bound on $K$ implies $M^2\gtrsim a(y+\alpha)$ when $M<a$. For $M=a$ we need only $y=o(a)$ and $\alpha=O(a)$.
4. For the $l$ ratio in (14), $[k]/[k-2]$ alone increases with $l$. Pair its denominator with $[k-2-h]$ to get the monotone product. The loss in (11) must be exponential in $a$ to absorb dimensions with logarithm $o(a)$ even when $M=o(a)$. There are order $a$ outward steps to $k=2$.
5. The ratio in $j$ is used only in the interior $l$ interval. At its last value $j_0$ the two widths in $l,h$ are $\sqrt M,\sqrt y$. The mixed error is $O(\sqrt{y/M})$ there. The two-sided local estimate gives the matching normalization in (17) without a logarithmic loss.
6. Individual terms in (10) need not have nonnegative Taylor coefficients. We use positivity at a real radius, exact log derivatives and the uniform bound (20). The variance contributed by changes in the means is nonzero at the center. Dropping it would lose $\beta^2/(4(1+\beta))$ in the variance divided by $a^3$.
7. For the unit-circle estimate the polynomial itself controls the small radial displacement. The off-center integral uses a strictly positive tilt, and the nearly central integral uses $a^{-6}$. Both stay inside all possible poles of the summands. Formula (25) remains valid at $s=0$ because the normalized sine expression is continuous at zero.
8. The first finite examples in [the table](README.md#which-rows-are-strict) use two expansions derived from the same character. [The involution and cycle comparisons](small.py) supply separate checks in small degrees. The [variance table](center.txt) uses exact rational arithmetic followed by truncation for display. It illustrates the limits without supplying a threshold.
