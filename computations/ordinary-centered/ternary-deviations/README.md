# Three unrestricted rows followed by a block of even rows

[Proof draft](Deviation.md) · [Ratio](Deviation.md#1-a-ratio-with-growing-partitions-on-both-sides-of-a-rectangle) · [Count transition](Deviation.md#9-when-the-number-of-sites-constrains-the-main-product) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is left blank for review. There is no claim of priority or formal verification. The argument and its project inputs await independent mathematical review.

## Comparison

For $b>a$ pad the partition $\lambda$ of $ab$ to $b$ rows, taking $\ell(\lambda)\le a$ since the source otherwise vanishes. For an even integer $r\ge2$ put
$$
                   D=\sum_{i=4}^b|\lambda_i-r|.
$$
The proposal is that for some absolute $\epsilon>0$ and all sufficiently large $a$, the ordinary characteristic-zero Foulkes inequality holds whenever
$$
                   D\le\epsilon a/(\log a)^{2/3}.
$$
[Corollary 2](Deviation.md#1-a-ratio-with-growing-partitions-on-both-sides-of-a-rectangle) allows a larger deviation depending on the product of rows two and three. Both $r$ and $b-a$ may grow, and $r(b-a)$ of the deviation is already spent on padding. The first three rows are unrestricted. There is no effective onset.

The [earlier repeated-row theorem](../critical-count/Comparison.md) allowed arbitrary sizes for a fixed number of exceptions at a fixed gap. This draft measures the total size of deviations below row three. The [example](Deviation.md#8-a-family-at-the-two-column-boundary) has a growing gap and a growing number of rows on each side of the common length. It approaches the previous two-column allowance from above. This does not settle the full boundary or the unrestricted conjecture.

## Reproduction

Use Python 3.10 or later with assertions enabled. The scripts use the standard library and the sibling [ordinary trace calculation](../common-roots/full.py) and [partition utilities](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in exact blocks ratio finite count
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [Exact](exact.py) compares the separated character against ordinary plethysm computed without a determinant shift. The [1,780 comparisons](exact.txt) include 434 with both exceptional alphabets and 1,026 involving missing rows.
* [Blocks](blocks.py) uses exact rational arithmetic to compare the labelled expansion with symmetric monomial enumeration. [All 81 values](blocks.txt) agree.
* [Ratio](ratio.py) computes exact multiplicities with inactive caps and [prints](ratio.txt) the ratio normalized by Theorem 1. [Finite](finite.py) keeps the caps on the family with third row $a$. The [uncapped answers](finite.txt) differ at each of the seven indices.
* [Count](count.py) gives five further exact examples with $W/a$ on both sides of one and nine numerical checks of the scalar tangent and integral bounds. The [output](count.txt) includes examples where either of the two widths is smaller. The scalar parameters are diagnostic inputs.

The finite calculations test identities, examples and normalizations. They cannot verify uniform asymptotics.
