# A growing interval of row lengths

[Theorem and proof](Interval.md#1-result) · [Real radii](Radii.md) · [Ties](Interval.md#6-alternating-integrals) · [Examples](Interval.md#8-comparison-of-the-criteria) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. Byline left blank for review. The argument and earlier project results on which it relies await independent mathematical review. No formal verification or priority claim is intended.

## Proposed comparison

In characteristic zero let $\lambda\vdash ab$ with zeros appended. For every fixed $k\ge3$ the draft proposes a constant $\delta_k>0$ such that for all sufficiently large $a$, uniformly over $b\ge a$,
$$
    \boxed{\quad \lambda_{k+1}\le\delta_k\log a\quad\Longrightarrow\quad
                   [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].\quad}
$$
The first $k$ rows are unrestricted. The height can be as large as $a$. In particular, the proposed comparison holds along every sequence with $\lambda_{k+1}=o(\log a)$. The value of $\delta_k$ and the threshold in $a$ are unknown.

[Theorem 1](Interval.md#1-result) allows a total excess of $a^{9/10}$ boxes above the displayed bound below row $k$. For $b-a\le a^{9/10}$, the lower lengths through row $a$ may instead lie in a moving interval $[r,r+\lfloor\delta_k\log a\rfloor]$ with the same total distance allowance on the two sides. A smaller width can be exchanged for more exceptional boxes as specified in the theorem.

The [previous interval draft](../leading-interval/Interval.md#1-statement) allows any **fixed** width. It has a larger error allowance and permits a moving interval at every gap. For instance, take $b=a+1$ and give half the rows below the first $k$ length $\lfloor\log a/\sqrt{\log\log a}\rfloor$ and the others zero. Then the total distance from every fixed-width interval divided by $a$ tends to infinity. [Section 8](Interval.md#8-comparison-of-the-criteria) gives complete partitions, including a version with an extra long row. The unrestricted ordinary conjecture remains open.

## How the proof handles the width

* [Selecting the columns](Interval.md#22-separating-small-counts) uses a total over cutoffs to control all discarded rows and columns. The leading rows and the column counts are selected at each comparison step.
* [The real stationary equations](Radii.md#21-a-positive-maximum) include one possible exterior subset whose weight exceeds one. A bound on distinct monomials from the [earlier odd-width theorem](../leading-interval/Interval.md#5-a-separate-criterion-at-an-odd-width) controls the size of this weight.
* [The small diagrams](Interval.md#41-the-two-small-diagrams) can perturb the critical point. Using the count coordinate attached to a maximizing subset reduces the derivatives on axes with small counts. The directional curvature in [Section 4.2](Interval.md#42-the-remaining-sites) then suffices.
* [The cap estimate](Interval.md#53-relative-cap-bounds-for-a-list) sums the row lengths of all the ground partitions before charging for the change of degree. The ranks of individual characters may grow exponentially in the number of columns.
* [The two alternants](Interval.md#6-alternating-integrals) can have many small differences. The proof estimates a quotient on nested rectangles, then applies the maximum modulus principle. This permits simultaneous ties among both leading lengths and column heights.

## Reproduction

Use Python 3.10 or later, standard library only, with assertions enabled. Run from this directory in the full repository. The expansion test uses [leading.py](../leading-interval/leading.py), [interval.py](../ternary-interval/interval.py), [columns.py](../ternary-pairs/columns.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py) and [cluster.py](../common-roots/cluster.py). Keep these sibling directories in place.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in separation expansion poles prices progressions gradients blocks telescoping alternants
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

| Check | Finite evidence |
| --- | --- |
| [Selection](separation.py) | [1,152 configurations and 11,148 distance identities](separation.txt) using compressed lower lists and geometric cutoffs of ratio two. |
| [Column expansion](expansion.py) | [209 evaluations of 103 distinct ordinary coefficients](expansion.txt) using three to five columns against cycle traces. Omitting a leading root changed 39 results. |
| [Cancellation](poles.py) | [800 direct product comparisons and 840 pole coefficients](poles.txt) through ten columns, with 672 changes under deliberately incorrect parity. |
| [Prices](prices.py) | [96 rational examples](prices.txt) testing the exterior price defect, the positive part cutoff and the signed distance count. |
| [Phase directions](progressions.py) | [180 integral bases and 870 opposite-side weight sums](progressions.txt) with up to twelve columns. |
| [Gradients](gradients.py) | [396 column and 324 scalar derivatives](gradients.txt) of the singleton sums, including their bounds with the changed count coordinate. |
| [Block estimates](blocks.py) | [55 deletion sums and 192 pairs of normalized root bounds](blocks.txt). The test includes counterexamples to a discarded intermediate bound. |
| [Cap change](telescoping.py) | [48 summed ratios and 2,600 individual row charges](telescoping.txt) using Jacobi–Trudi. Includes ranks up to 252 with short indexing partitions. |
| [Alternants](alternants.py) | [359 exact determinant evaluations and 460,824 rectangle separations](alternants.txt), with determinant ranks up to 24 and contour ranks up to 256. |

The checks include repeated inputs and overlapping samples. Assertions use exact arithmetic. Decimal ratios in the prices output are for display. The determinants use a finite binomial model. The computations do not establish the uniform asymptotic estimates.
