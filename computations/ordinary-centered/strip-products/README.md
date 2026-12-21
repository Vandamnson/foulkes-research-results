# Products of row lengths at growing height

[Paper](output/pdf/Strips.pdf) · [Proof in text](Strips.md) · [Internal review](REVIEW.md) · [Exact example](Strips.md#9-a-finite-check-by-changing-one-column)

This is a research draft on ordinary Foulkes in characteristic zero. Independent mathematical review of the argument and its dependencies is pending. No formal verification is claimed. The unrestricted comparison remains open here.

## What the product bound would imply

Let $1\le a<b$, $\lambda\vdash ab$ and $p_j=\sum_{i>j}\lambda_i$. A counterexample is a partition with $S=[s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a]=T$.

The [main statements](Strips.md#1-statements) would give, in any sequence of counterexamples with $a\to\infty$ and $\ell(\lambda)=o(a)$,

$$
           p_j=o(a^{1+1/j})\quad\text{for every fixed }j\ge1,
                       \qquad b=o(a^{3/2}).
$$

For instance, fix **any** $c>0$. When $a$ is sufficiently large and $b\ge c a^{3/2}$ a counterexample must then have height at least $\epsilon_c a$ for some $\epsilon_c>0$. The [previous degree argument](../cycle-sums/Degrees.md#1-a-bound-with-no-condition-on-the-partition) rules out all heights at a sufficiently large constant. Neither argument provides numerical constants.

The proof combines [the absolute product bound](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds), [linear deviations](../thin-classes/Thin.md#1-the-comparison) and a new comparison of increments. The latter is Theorem 3, which can be read separately starting in [Section 2](Strips.md#2-a-centered-increment-with-an-unrestricted-count-of-sites). Its main earlier input is the [marked permutation estimate](../cycle-sums/Cycles.md#3-a-sum-of-permutations-with-no-marked-fixed-points). Compared with the [previous strip method](../singleton-count/Strip.md), it allows a lower diagram of size $O(N)$ at height $o(N)$ under (3).

## A finite conclusion that does not require the asymptotics

For $a=36$, every $b>36$ and $\lambda=(36b-468,216,216,6^6)$, [the calculation in Section 9](Strips.md#9-a-finite-check-by-changing-one-column) gives

$$
                            T-S>4\cdot10^{66}.
$$

The first row can grow freely because (5) uses the centered spaces on 36 and 37 sites for the same lower diagram. The two scripts agree on the [exact lower bound](firstcolumn.txt). For the analogous shapes at $a=16,25$ this lower bound is negative and the calculation is inconclusive.

## Reproduction

Keep the sibling directories. The scripts need Python 3.10 or later with assertions enabled, the standard library, the earlier [symmetric function routines](../sum-bound/characters.py) and [increment routines](../singleton-count/increments.py). The optional PDF build requires pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in filtration prices cost rectangles firstcolumn boundary slopes
do
  python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

| Calculation | Recorded check |
|---|---|
| [Centered decomposition](filtration.py) | [4,389 identities, 81,715 nonnegative summands above the cutoff](filtration.txt) |
| [Cap cost](prices.py) and [second evaluation](cost.py) | [983 lower shapes and 2,494 comparisons against the lower bound](prices.txt), with [matching output](cost.txt) |
| [Row summation](rectangles.py) | [Exact gain and cost for seven sizes from 12 through 36](rectangles.txt) |
| [First column](firstcolumn.py) | [The same integer differences at 16, 25 and 36](firstcolumn.txt) |
| [Count boundary](boundary.py) | [64 numerical comparisons and 12,432 exact strip inequalities](boundary.txt) |
| [Limiting equations](slopes.py) | [12 count solutions and 120 tests of the omitted powers](slopes.txt) |

Floating point diagnostics may differ slightly by platform. The first-column check reads the recorded row calculation for its final comparison. The checks of finite examples and identities cannot establish asymptotic estimates.
