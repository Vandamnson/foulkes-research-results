# Review of the short third row argument

Internal review on 21 December 2026. The argument depends on earlier research drafts. The following checks record how those drafts are used. Independent review of the mathematics is pending.

## Hypotheses

* The reduction to $g=o(a)$ uses [the fixed relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs). The implication from a failure to (2) uses [the linear deviation theorem](../thin-classes/Thin.md#1-the-comparison). In (2) the padding is through the larger site count. This ensures $cg=O(a)$.
* A bounded center uses [Column heights](../column-profile/Profile.md#1-statements). The proof here addresses centers tending to infinity with $c=o(a)$. Replacing the center by a frequently occurring width preserves the error scale and forces the strict separation of the two largest normalized change counts. This is needed both for the cube argument and for the sign of the mixed crossing product.
* The growth statement in [Section 8](Center.md#8-a-growth-rate-in-the-interior) assumes (2) directly. It does not require the shape to violate the conjecture.

## Interior argument

1. [The character formula](Center.md#3-the-joint-character) has the signs of the two transpositions after taking Adams powers. Each retained deficit increases the binary cap. At the pole $-1/x$ in a deficit letter the residual binary factor is $-x^{-l}$ on cycle length $l$, with the negative-degree cutoff at $M=-1$. This gives the exponent $-n$ before the extraction and crossing shifts. The analogous positive-letter calculation has exponent zero before the shifts.
2. [Lemma 2](Center.md#4-two-sets-of-labels) is an extension of the [cycle recurrence](../cycle-sums/Cycles.md#4-the-recurrence-at-a-distinguished-letter). It uses an independent factorial on each sign and a single distinguished label. In the large pattern estimate there are up to three class averages including the distinguished cycle. When closing a marked cycle the branching probability uses only the sign of that cycle. The derivative in the limiting function holds the marked powers fixed.
3. In the [inverse integrals](Center.md#5-coefficient-integrals-and-their-ends) the crossing between the two remainders is included in the exponent to keep the other strip estimates separate. If just one integration variable is outside, a naive estimate costing $\exp(O(m_++m_-))$ can be too large. Equation (17) first sums the blocks on the inside set exactly. The remaining injections on that set are closed patterns. The small constant in the marked bound is chosen after the gamma endpoints. This keeps the remaining cost in the exponent proportional to the outside size only. The same distinction matters in the Hessian bound (20).
4. [The relative calculation](Center.md#6-recovering-the-two-remainders) uses one angular singleton variable and one real gamma variable per remainder of positive limiting area. Each remainder of sublinear size is handled instead by the small extraction in [P, Section 5](../column-profile/Profile.md#5-recovering-the-parameters). When $cg=o(a)$ the determinant shift of the deficit diagram preserves every retained row difference. The change of the stationary value needs an $O(cg)$ error, and the saddle displacement contributes $O((cg)^2/a)$. When $cg/a$ has a positive limit the two centers of integration can differ by order one. Only the target needs a lower estimate in that case.

## Boundary argument

The [large width proof](Center.md#7-the-boundary-with-increasing-width) uses the actual number of holes on each side. The implication $H_a\ge0$ uses $S>0$. A target rectangle with a long run of consecutive factors always exists in the retained range. The source rectangle can be very shallow. In that case the determinant shift uses order $N$ boxes and absorbs the cost of bounding a source coefficient by its whole tilted mass. For $N<\sqrt a$ the [earlier odd common width result](../growing-odd/Comparison.md#1-statement) allows variable width and gap.

## Reproduced finite tests

* [Joint recurrence](pair.txt) uses individual permutations in two symmetric groups. It checks 249 identities, including 200 mixed attachments, on 100,116 group coefficients. The calculation clears the final denominator and constructs the two sides separately.
* [Inverse moments](moments.txt) compares 862 mixed coefficients against ordinary weight enumeration and Kostka inversion. Replacing the inverse moments by $m_r^{-j}$ changes 440 results on the positive side alone, 412 on the deficit side alone and 641 when both are replaced.
* [Width](width.txt) checks 3,858 ratios over the rationals by computing hook products independently. It also checks 1,274 coefficients with a deficit or both letters expanded on outer circles and 5,400 growing-width shifts. The 633 shallow profiles count parameter choices before the different list losses are tried.
* [Hook specialization](hook.txt) agrees with the full transposed alphabet on 262 overlaps, including 182 positive coefficients. Its integer packing uses a bound on the sum of absolute coefficients before decoding signed digits. The two examples at each of seven degree pairs give strict comparison. They do not estimate the constants in the asymptotic prediction.

The most important remaining analytic review points are the uniform choices for (15)–(17), the use of the relative Gaussian calculation with two real directions, and all inherited nonvanishing and Fourier estimates. The finite checks test specific identities. They do not establish uniform asymptotic bounds or give an onset for (1).
