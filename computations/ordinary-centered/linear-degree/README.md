# A linear degree bound for ordinary Foulkes multiplicities

[Thirteen-page manuscript](output/pdf/Linear.pdf) · [Statement and proof](Linear.md) · [Review notes](REVIEW.md) · [Finite inequality](Linear.md#10-a-finite-inequality)

Research draft of 21 December 2026, developed with OpenAI Codex. Byline left blank for review. The proof and earlier inputs await independent mathematical review. No priority claim or Lean verification is intended.

## Proposed result

[Theorem 1](Linear.md#1-the-assertions) proposes a single absolute $C$ such that in characteristic zero

$$
 b\ge Ca\quad\Longrightarrow\quad
       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
                  \qquad\text{for every }\lambda\vdash ab .
$$

If correct, this would rule out any sequence of failures with $b/a\to\infty$, however slowly. The earlier [logarithmic bound](../scalar-windows/README.md) still allowed such a sequence. **The proof does not give a numerical value of $C$.** Extending the assertion from sufficiently large $a$ to all $a$ uses [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) to absorb the finitely many smaller degrees. Neither the comparison at $b=2a$ nor the unrestricted conjecture is settled here.

More precisely, take $b\ge(1+\eta)a$ with $\eta>0$ fixed. In a possible failure, write $m=\lambda_2$ and $p=\sum_{i\ge3}\lambda_i$. The proposed restrictions at sufficiently large $a$ are

$$
             m\ge c_\eta a^2,\qquad b-a<p\le C_\eta a .
$$

Thus for fixed positive relative gap the remaining problem has two rows of quadratic size and a lower partition of linear size. Its height can still grow. The approach to the diagonal is a separate open range. All the assertions concern ordinary multiplicities.

## The proof

1. [Merging linear sites](Linear.md#3-concentration-and-redistribution) bounds the number of vector factors when few sites have vector degree at least two. Assigning distinct pairs of exponents then gives an exponential saving at every height.
2. [Two coefficient inequalities](Linear.md#4-lower-and-upper-growth-of-scalar-coefficients) compare grades by the distance from the initial power. [One capped grade](Linear.md#5-imposing-the-cap-at-one-scalar-grade) and [joint recovery at different marker sums](Linear.md#6-a-bound-independent-of-the-degrees) give a bound with a constant independent of $a$. The 28 in (15) is internal to the proof and gives no numerical value for $C$.
3. Under failure, a [preliminary upper bound](Linear.md#7-a-preliminary-bound-on-growth-with-the-number-of-sites) limits growth over the available sites. A [lower bound](Linear.md#8-a-lower-bound-over-any-short-interval) forces a doubling on [successively shorter intervals](Linear.md#9-successively-shorter-intervals). Summability of their lengths leads to a contradiction.

The [finite inequality](Linear.md#10-a-finite-inequality) can be used separately. For example $\lambda=(11b-34,22,11,1)$ at $a=11$ gives a target minus source of at least 43,972 for $b\ge20$ by (23). The full centered estimate gives at least 34,896 for every $b\ge12$. At $b=20$ the exact difference is 414,921.

## Reproduction

Run from this directory in the full repository with Python 3.10 or later and assertions enabled. Keep the sibling directories. The tests need only the standard library. The optional PDF build uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for entry in merge single derivatives markers interval \
             ../scalar-windows/redistribute ../scalar-windows/overlap \
             ../scalar-windows/cancellations ../scalar-windows/gaps ../scalar-windows/shear \
             ../scalar-labels/characters ../scalar-labels/labels ../scalar-labels/ordinary \
             ../absolute-rows/coefficients ../redistribution/redistribution \
             ../redistribution/centered_pair ../strip-products/filtration \
             ../degree-histograms/compare ../thin-classes/branching ../thin-classes/binary
do
    python3 -B "$entry.py" | diff -u "$entry.txt" -
done
python3 -B reading_copy.py
~~~

| Calculation | Recorded checks |
|---|---|
| [Merging](merge.py) | [1,044 comparisons of ordered products and 400 layouts](merge.txt) |
| [Single grade](single.py) | [3,240 cap steps, 53,424 derivative bounds and 158,417 shifts](single.txt) |
| [Derivative orders](derivatives.py) | [87 systems with 412 input dimensions](derivatives.txt) |
| [Different marker sums](markers.py) | [72 joint systems, 188 recovered blocks and 160 required zeros](markers.txt) |
| [Intervals](interval.py) | [1,432 bounds, including 634 nonzero corrections, and the example](interval.txt) |

These are tests of finite operations. The asymptotic conclusions depend on the proof, including the earlier estimates described in the [review](REVIEW.md).
