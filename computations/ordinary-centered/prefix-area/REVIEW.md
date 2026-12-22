# Internal review of the prefix argument

Review on 21 December 2026 within the authoring investigation. The [paper](Prefix.md) and the earlier manuscripts it uses are research drafts awaiting independent mathematical review. The checks below are finite and there is no proof-assistant verification.

## Additional model review

Two separate Claude Opus 5.6 sessions read the finite proof and the asymptotic proof of Theorem 2 with relevant excerpts of the earlier arguments. The finite review prompted the direct first-order calculation and an explicit proof of the centered restriction step. The asymptotic review identified two arguments that required more detail.

* The cost of the depths and the increase in the initial exponent must fit the **same** budget $rj_2$. The column estimate after (21) now proves this jointly. It also supplies the detail needed for the starting-exponent step after [equation (16) of the area draft](../nearly-linear/Margin.md#5-the-cost-of-the-shifts).
* A relative estimate restricted to $B\ge a^2/(\log a)^4$ cannot by itself identify the very first positive difference. The end of Section 7 now works simultaneously through $q^{B_0}$.

The prefix length in the reviewed version was $128D$. With the row count $k\le32r$ already in that version, equation (5) only needs $k+2D\le34D$. The revised statements use this directly. The model reviews concerned the earlier text. Independent certification of these revisions and of the two reductions used in Theorem 1 remains outstanding.

## Asymptotic proof

1. [Theorem 1](Prefix.md#1-main-result) uses the [quadratic second row argument](../quadratic-second/Second.md#1-result-and-outline) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) to reach the range of Theorem 2. The latter also uses the [formal identities](../linear-area/Area.md#3-removing-the-exterior-factors) and the [insertion and coefficient arguments](../nearly-linear/Margin.md#4-adding-a-single-box). The earlier result with a height restriction is needed only to describe remaining cases in Section 10. The example in that section is eventually outside the previous height condition.
2. In (5) multiply the indicated characters first. The intermediate diagram is inside the output. A horizontal strip adds at most one box to each column. The omitted boxes thus come from the singleton columns below height $2D$. This also proves the sharper version of (5). Neither signed exterior column has to be charged as a list of rows.
3. In (8) the cap parameters are independent until after truncation. The denominator of the moment containing $x$ could otherwise be singular at $x=q^a$. The estimate (11) first removes $E>2B$ through degree $D$. On the true endpoints the ordinary scalar alphabets give the separate starting bound $E-v$ for exterior degree $v$ in $Y$. Thus discarding high initial grades is justified on both sides.
4. The derivative loses one cap degree. Each successive shift of size $h'$ uses at least $h'$ such degrees. Cancellation of the projected column is applied to the auxiliary factors at fixed degree before absolute bounds. Equations (14)–(16) apply (5) again, counting all boxes of the individual rows. The high-degree terms restored after (16) start above the desired coefficient. The restoration uses only orders through $D-1$.
5. In the strip bound (19), fix the remaining individual factors and the retained mark first. At the intermediate list the count of generators of size at least two is then fixed. The cost in (20) can be paid before the single-box sums. An artificial mark leaves the original $W$ in this bound. The coefficient radii depend on the output list and are chosen after the assignments.
6. The margin in (16) allows the extra $\lfloor a^{1/4}\rfloor$ factors in the large-row argument. The logarithmic derivative estimates and integral estimates use $p=O(a)$ and the margin $\Delta$ separately. In particular one cannot substitute a negative $a-p$ for this margin. The inversion in Section 7 supplies no numerical value at which the asymptotic comparison begins.

## Finite proof

[Theorem 3](Prefix.md#8-an-exact-finite-interval) extends the [earlier finite formula](../linear-area/Area.md#9-a-finite-interval) for $p\le a/4$, $B<2a+1-2p$. It uses the algebraic identities at cap degree one and the elementary centered restriction for $B\le a$. It does not use the asymptotic estimates or require the earlier asymptotic conclusions.

* In (27) cancellation of the cap parameters occurs before specialization. A zero letter in the numerator makes the endpoint zero even when other exponents are negative. Pairing the terms involving the chosen zero with those omitting it gives the exact discrepancy of the truncation.
* Through the two corrections only two moment letters in the source matter. At $j=a+2$ the best pair avoiding the zero has shifts $a+1,a-1$. At the second correction equality forces the singleton shape $(w,w)$ with remaining generators all pairs in a symmetric power. The resulting term has positive sign in the difference. This explains the indicator $I$ in (26).
* At the lowest grade of the twice-shifted symmetric series the full top row of width $w$ is used, leaving an even partition. One further step permits the scalar increment, one fewer singleton, a shallower pair or one triple. The skew rule counts these possibilities. In the positivity proof the marked row degrees are distinguished inside the symmetric power, and the last two contributions have distinct ordinary generators. The exceptional use of an ordinary singleton when $d=1$ and $K=1$ has no other demand on that term.

## Reproduction scope

The [column test](prefix.txt) uses 110,051 nested diagrams with outer size at most 17. Four choices of $D$ give 440,204 inequalities, 102,540 with area beyond the prefix, including 7,667 equalities in the stronger bound. The combined depth and energy test exhausts 106,470 choices of initial height through 12 and subsets of depths through order 12, including 234 cases of equality. The final parameter check uses $a=2^{200}$ with a compressed shape. It checks the hypotheses and degree capacity alone.

The [order test](orders.txt) covers 90,820 oriented lists, including 28,429 vanishing products and 19,937 containing negative exponents. It uses $4\le a\le12$, $b=a+1$ and occupied degree at most $\min(16,2a-1)$. The two exterior degrees may be set to zero for the inequalities since one weakens them and the other shifts both sides equally. Thirteen choices attain the exceptional bound before testing transverse multiplicities.

The [direct checks](finite.txt) use tail size through 10 and height through five over twelve pairs of degrees. There are 18,468 coefficients below $T$ including 411 with $p\ge a$, and 991 at $T$ of which 249 require subtraction of one. The [next-coefficient checks](neighbor.txt) include 486 cases through tail size 10 and height four, with three nonzero tie terms. Together they include all four discrepancies in the [earlier extrapolation](../nearly-linear/REVIEW.md#numerical-and-algebraic-checks). All 19,945 differences agree exactly and are nonnegative. These tests are limited by degree, width and height. They cannot verify the general identities by enumeration.

The reference sum uses [power-sum expansion](../linear-area/support.py). The direct comparison uses [monomial weight extraction](../generator-count/crossing.py) with [Gaussian polynomials](../binary-asymptotics/coefficients.py), [operators](../binary-asymptotics/operators.py), [partition routines](../common-roots/cluster.py) and [character routines](../common-roots/full.py). These neighboring sources are required for reproduction.
