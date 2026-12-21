# Internal review of the near-linear bound

21 December 2026. This is a self-review. There is no independent referee report or Lean verification for the proposed theorem. Earlier manuscripts on which the theorem depends have their own review records.

## What changed in the degree comparison

The [earlier degree note](../cycle-sums/Degrees.md#1-a-bound-with-no-condition-on-the-partition) and [sublinear height estimate](../strip-products/Strips.md#1-statements) did not use the redistribution lower bound on the area of a failure. At large degree ratios the previously allowed pair of rows both of order $a^{3/2}$ already has too little total area below the first row. This changes which hypotheses need to be analyzed. The older estimates retain their individual deductions. Their restrictions on potential failures at that scale are superseded by the present argument if all the inputs hold.

For an independent review of (1) the shortest list of earlier inputs is as follows.

* [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) bounds $b$ by $a+p$ in a failure, strictly.
* [Redistribution, (1)](../redistribution/Comparison.md#1-the-proposed-bound) is used on $\lambda_2+p$, with the factor $10^{14}$ after squaring. Review its [profile counting and reverse multiplicities](../redistribution/REVIEW.md) and dependencies in particular.
* [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at index three is used only at $b\ge2a$, when the common length is zero. [Equation (20)](../absolute-rows/Absolute.md#8-rectangles-and-the-area-of-the-first-columns) also enters. Check the [review](../absolute-rows/REVIEW.md) for the large-ratio dependencies. A bound measured in terms of $b$ alone would not justify these substitutions.

[Section 6](Groups.md#6-an-alternative-treatment-of-the-second-row) rederives the binary argument from [Equal coordinates, Section 10](../thin-classes/Thin.md#10-arbitrarily-large-ratios). This avoids its main theorem. The first proof instead uses that theorem with fixed positive $\delta$ on any subsequence with $\lambda_2/a^2$ bounded below. No previous estimate is applied with a growing row index. The interpolation inequality and the source multiset estimate are reproved here.

## A separate deduction as a check

There is a weaker near-linear bound without the new interpolation. In a failure sequence with $b/a\to\infty$ we have (3). Use [Equal coordinates, Theorem 2](../thin-classes/Thin.md#1-the-comparison) at $r=2$ with $\eta=1/2$. Let $\beta$ be the tail after row two padded to rank $2a-2$, and let $Z$ be its scale in that theorem. Since at least half the entries vanish, the centered square sum is at least half the uncentered one. In particular $\|\beta\|_2=O(aZ)$. For any fixed $\epsilon>0$ take $2/(2+\epsilon)<\theta<1$. The bound $\min(1,\lambda_2/a^2)Z^\theta=O(1)$ gives $Z=O(H^{2/\theta})=o(H^{2+\epsilon})$. By (2) the entries below $\lceil aH\rceil$ total $O(aH^2)$ and only $O(H)$ other entries remain. Cauchy-Schwarz therefore gives

$$
         p=O(aH^2+a\sqrt H Z)=o(aH^{5/2+\epsilon}).
$$

Peng's criterion gives the same little-oh bound on $b$. The full (1) uses the slot construction. The main proof and the alternative in Section 6 do not use this separate deduction.

## Interpolation audit

1. In [Section 3](Groups.md#3-determining-the-color-of-each-slot), saturation of the sum of the color capacities holds at each prefix of layers. It forces even the smaller classes to occupy exactly those layers in which they occur in the reference arrangement. Edges between successive layers then force the positions of one color to stay in a single class.
2. Adjacent groups can receive many edges from the classes being ordered. Spreading the incoming ends cyclically over the next group keeps the load linear in $k$. All added edges for filling go between different sets. The size of a class identifies its set, and the distinct constant terms of the second coordinates give order zero on every surviving assignment. This handles ties of the first two rows without using any height-one columns. An earlier version requiring spare height-one columns would have failed in the tied case.
3. In [Section 4](Groups.md#4-separating-the-slots-of-one-color) the ceiling defining $M$ uses $L+3$, since the largest main class can receive an extra slot. Each digit has its own set of singleton columns. At height $q+2$ all the required rows are already present. The cofactor on each set uses at least two columns, so the first two rows are independent there. Repetition of a minor is permitted. Doubling the tests makes their count even, and choosing heights of one parity gives even total height.
4. For one fixed product of taller minors, use all the orderings of the colors in the two-row tests. The filling can depend on both choices. The two-row matrix stays invertible after filling because the order of each of its entries on the surviving block is unchanged. Thus one first takes a linear combination in the two-row matrix alone and then multiplies by the common taller product. Values of that taller product on the other color assignments never need to be divided out. This is a span argument over an extension field. The nonzero determinant it produces is a minor of a polynomial matrix.
5. All the tall factors use real columns of the diagram, selected at distinct indices. The upper bound on their heights comes from (2). The choice of $\kappa$ precedes choosing how large $a$ must be to have enough tall factors. Strict divergence in (4) pays for every fixed constant in the number of factors.

## Multiplicity audit

* In [Section 5](Groups.md#5-comparing-the-two-dimensions), the source bound retains a factor $D_a(\rho)$ with all lower letters. The residual target has rank $n-r\ge a$ on those letters. This permits cancellation even for $\ell(\lambda)=a$. For each long row, $O(r+\sqrt a)$ factors of logarithmic size are omitted in (13). Their cost is $o(n)$ per row. The $O(nr)$ error is absorbed using $\log U/r\to\infty$, including when $r$ grows slowly.
* The lower bound loses a factor of $n!$ from averaging and another factor of at most $(e(a+1))^n$ from the weight count. It needs both leading rows in the Weyl product. Omitting either term would leave an uncontrolled logarithmic loss.
* In the binary alternative the even site count $2t$ is at most $b<a^2$. The retained rank is $4a+o(a)$ even if the rows tie. The cosine in (15) follows after conditioning on the count. In the leading monomial argument only $a+1$ generators occur in the binary factor. Losing a binomial coefficient for their possible complementary exponents costs $O(a)$ in the log. This retains the factor needed when $\lambda_2/a^2$ is unbounded.

## Reproduction checks

* [Layers](layers.py) enumerates profiles through nine slots with at least one repeat. It checks every color word of the indicated multiplicities. Both edge families have counterexamples to the reduced test when the other family is dropped.
* [Matrices](matrices.py) uses an eleven-slot instance with class sizes $(1,1,2),(3),(4)$ in its three sets. It evaluates actual minors after filling to degree 80 at every slot. The $576$ by $576$ block has full rank modulo $1{,}000{,}003$, hence also over the rationals. Slot permutations carry this construction to each of the 69,300 unlabeled partitions of these sizes. The total rank in the transcript uses this symmetry and the vanishing across partitions. Only one such block is eliminated numerically. The other 81 matrices test the taller factors separately with two digit sets. These small allocations illustrate the construction, outside the asymptotic choice of parameters.
* [Budget](budget.py) checks counts without expanding the large layouts. At $a=10^{100}$ it verifies both the $a$ slots needed for positivity and the $4a$ slots for the retained lower bound in [Section 7](Groups.md#7-a-finite-example-at-full-height). The bound on the ratio comes from integer inequalities and interpolation. The script does not enumerate these enormous plethysms.
* [Dimensions](dimensions.py) checks the factor in the source estimate by direct enumeration of ordered representatives of multisets. The Weyl inequalities include 404 ties of the two leading rows. These tests concern the stated factors, with no assumption that all the test labels are in the asymptotic regime.
* The four earlier replays in the [reproduction instructions](README.md#reproduction) cover the [redistribution choices](../redistribution/redistribution.py) and [centered counts](../redistribution/characters_check.py), [multiset estimate](../absolute-rows/coefficients.py), and [binary calculation](../thin-classes/binary.py). These are selected checks of dependencies. They cannot certify the asymptotic estimates or supply numerical constants for (1).
