# Internal review of complementary pairs

22 December 2026. This review is part of the research draft. The new argument and its inputs still require independent mathematical review. There is no formal verification or explicit numerical onset.

## Scope

The [first theorem](Balance.md#1-from-odd-to-even-rectangles) concerns partitions described by two small boundary diagrams and a fixed number of unrestricted positions, with an additional width restriction. The prefix of nearly full columns may grow. A remaining possible failure is confined to a neighborhood of a positive even-width rectangle within this family. Widths outside the assumed range and tails of other shapes are unresolved. The [last step](Balance.md#8-returning-to-the-comparison) uses the threshold at $b$ to identify the controlling odd cut, while the necessary even-rectangle condition in Theorem 1 concerns height $a-2$. These are different tests.

The passage from Theorem 2 to Theorem 1 uses the same earlier estimates as [Two boundary diagrams](../two-boundaries/Boundaries.md#1-a-necessary-condition-for-a-failure), denoted D. The new proof uses [The odd rectangle transition](../odd-transition/Transition.md), denoted O, for the scalar estimates and all steps with at least three intermediate columns. The [strip estimate](../paired-alphabets/Paired.md#5-uniform-bounds-for-the-paired-sums) is used in the variance calculation.

## Points checked

1. At a single step the number of intermediate positions is determined using $n-2-h_i$, even though the even rectangle in (4) is measured at $a$. If no position remains and $l$ is positive even, $D_l(a)\le D_l(n)$ contradicts (4). The case $l=0$ with no position would give $p=O(M)$. With one position the odd cut on the appropriate side forces the empty exterior cost above the prescribed degree.

2. The [covariance proof](Balance.md#3-a-variance-bound-on-a-union-of-alphabets) uses horizontal and vertical strip chains in any order. All their constraints are stable under componentwise maxima and minima. The first and last counts have opposite signs as functions of the respective intermediate sizes. For the second moment one needs a factor proportional to the size of the diagram divided by $M$. The identity for the sum of the positive-size skew ratios supplies it. A bound of order one on each count by itself would lose control when the number of diagrams grows.

3. At positive limiting balance the exponent extracted in [equation (10)](Balance.md#4-the-derivative-for-two-intermediate-positions) is the full boundary letter degree $T_0$ plus $R$. Each site still contributes the extra $|I|-1$. Transposing the output when necessary places the two distinguished copies in ordinary parity. The second derivative bound concerns the whole logarithm after grouping. A separate estimate on each summand would miss the variance of the conditional means.

4. The minimum initial cost is taken over all refinements with positive coefficient. The nonregular conclusion of O (28) therefore persists. For a regular output a minimizing refinement supplies a lower bound at every parameter, and the comparison of standard tableau counts gives an upper bound at the test point within an exponential in $M$ of the same hook product. These bounds localize both parameters. They are not used as small relative errors in a coefficient estimate.

5. At zero limiting balance the uniform lower bound in D (15) is removed. The [additive remainder](Balance.md#6-when-the-derivative-loses-its-margin) retains the exponential savings in D before that lower bound is invoked. The explicit assignments (17) work on the labels satisfying (16). In particular both singleton rows have the required length in even prefix parity, whereas the pair and empty group have that length in odd prefix parity.

6. The proof of [equation (21)](Balance.md#7-attaining-the-bound-on-enough-labels) is on monomials. It sums over the grouped labels before returning to constituents. In even prefix parity a bad constituent contributes its highest weight and loses at most a polynomial in converting its multiplicity to its dimension. In odd parity the statistic is constant on the original homogeneous character. The passage to conditional labels uses adjunction only after these estimates.

7. The sum of individual infima used for the upper estimates on the original pairs is at most the grouped sum of infima in (18). The grouped sum controls the required lower bound. Thus the additive inverse errors, large signed degrees, atypical lists and changed cutoffs remain negligible. The positivity of the signed multiplier itself still depends on [D, Sections 7–8](../two-boundaries/Boundaries.md#7-returning-to-the-exact-multiplicities).

Independent review would be especially useful for the additive estimate in Lemma 5, the two different sums of infima in Sections 7–8 and the earlier signed estimates on which both orientations depend.

## Checks and limits

The [covariance record](covariance.txt) covers 3,600 pairs of distinct positions in alphabets of length five. It uses exact integer sums and includes both parities. The geometric check uses rational specializations. The [four-copy record](four.txt) compares the direct expansion with the power sum and Jacobi–Trudi calculation in both parities at two radii. All balance exponents are retained. The decimal moment examples are rounded from rational values.

The [weight record](weights.txt) tests 13,680 assignments and 3,276 highest monomial bounds in rank two. The [profile record](profiles.txt) compares 174 step differences on six profiles. Each individual multiplicity is extracted at two distinct widths. The two calculations share the same character recurrence. None of these finite checks verifies an asymptotic error bound.
