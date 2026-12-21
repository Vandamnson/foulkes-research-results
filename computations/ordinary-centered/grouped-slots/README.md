# A near-linear degree bound for ordinary Foulkes multiplicities

[Paper](output/pdf/Groups.pdf) · [Text and proof](Groups.md) · [Review notes](REVIEW.md) · [Full-height example](Groups.md#7-a-finite-example-at-full-height)

Research draft of 21 December 2026. The paper and its dependencies await independent mathematical review. No formal verification or priority claim is made.

## What the bound would give

[Theorem 1](Groups.md#1-the-degree-bound) proposes that there are absolute constants $C,a_0$ such that over $\mathbb C$

$$
  a\ge a_0,\quad b\ge C a(\log a)^2
  \quad\Longrightarrow\quad
  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
                       \quad\text{for every }\lambda\vdash ab.
$$

In particular every fixed exponent $1+\epsilon$, $\epsilon>0$, would suffice for large $a$. This is the strongest asymptotic degree bound for all heights proposed in this collection to date. The [earlier degree note](../cycle-sums/Degrees.md) gave $C a^{3/2}$. The constants are ineffective. This result concerns ordinary multiplicities and leaves the canonical map and the unrestricted comparison open in the remaining ranges.

## Read the proof

* [Section 1](Groups.md#1-the-degree-bound) lists the inputs, including [Peng's binary reduction](https://hexagonmath.org/pdf/2612.01518v1#page=3) and the [redistribution bound](../redistribution/Comparison.md#1-the-proposed-bound). Combining the latter with the [absolute bounds](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) forces a long second row in a putative failure at large ratios.
* [Sections 2 through 4](Groups.md#2-interpolating-the-order-of-the-slots) give a construction independent of those earlier estimates. Two-row minors recover groups of slots. A separate determinant calculation recovers individual slots inside each group. All products have equal degree in every slot.
* [Section 5](Groups.md#5-comparing-the-two-dimensions) uses those products and a count of multisets. [Section 6](Groups.md#6-an-alternative-treatment-of-the-second-row) avoids the main theorem of [Equal coordinates](../thin-classes/Thin.md#1-the-comparison) by keeping binary multiplicities when the first two rows are both very large.
* [Section 7](Groups.md#7-a-finite-example-at-full-height) uses only the explicit interpolation and dimension counts. It gives two lower diagrams of height $a-1$ at $a=10^{100}$ with $T>10^{60a}S>0$ for every $b\ge4a$. This is a separate calculation with large slack in the inequalities. It supplies no onset for Theorem 1.

## Reproduction

Use Python 3.10 or later with assertions enabled. The four new scripts use only the standard library. Keep the sibling directories for the four earlier checks and the optional PDF build. The latter needs pdfLaTeX, the fonts and packages of the [shared header](../sparse-increments/reading_copy.py), and ReportLab.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for entry in layers matrices budget dimensions \
             ../redistribution/redistribution ../redistribution/characters_check \
             ../absolute-rows/coefficients ../thin-classes/binary
do
    python3 -B "$entry.py" | diff -u "$entry.txt" -
done
python3 -B reading_copy.py
~~~

| Test | Record |
|---|---|
| [Layer graph](layers.py) | [570,810 words and two negative controls](layers.txt) |
| [Products of actual minors](matrices.py) | [One full block of rank 576 and 81 tall-minor matrices of rank 24](matrices.txt) |
| [Integer degree budgets](budget.py) | [168 layouts plus the full-height examples](budget.txt) |
| [Multiset and Weyl bounds](dimensions.py) | [186 multiset bounds and 756 dimension inequalities](dimensions.txt) |

The tests check finite parts of the calculation. The asymptotic claims require the proofs, including the indicated earlier inputs.
