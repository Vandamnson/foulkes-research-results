# Row lengths and products in ordinary Foulkes multiplicities

[Paper](output/pdf/Rows.pdf) · [Proof in text](Rows.md) · [Internal review](REVIEW.md)

This research draft proposes two restrictions on counterexamples to the ordinary characteristic-zero comparison. It builds on earlier research drafts. Independent review and formal verification are pending. The full conjecture remains open in this work.

## What would a counterexample look like?

Take $1\le a<b$, $\lambda\vdash ab$, $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. A counterexample has $S>T$, so its height is at most $a$. Pad by zeros through position $b$.

The [previous shape bound](../limiting-shape/Shape.md) says the rows from position three onward would differ from some common length by a total of $o(ab)$ boxes. [Corollary 3](Rows.md#1-two-comparisons) proposes the following stronger bounds along any sequence of counterexamples with $b\to\infty$, using integers $0\le c\le2a$.

$$
             \lambda_2\lambda_3\le b^2 a^{1+o(1)},\qquad
             \sum_{i=3}^b|\lambda_i-c|\le b a^{1/2+o(1)}.
$$

The normalized total deviation would therefore be at most $a^{-1/2+o(1)}$. If $\lambda_2\ge\delta ab$ for fixed $\delta>0$, this improves to $a^{-1+o(1)}$. Each exponent permits arbitrarily small fixed positive slack for sufficiently large parameters. The number of boxes at issue may still be unbounded.

## The two estimates

Assume $a<b<a^2$, $\ell(\lambda)\le a$ and fix $\epsilon>0$. For sufficiently large $b$ the draft proposes the following.

* For an index $P$ depending only on $\epsilon$, the single condition $\lambda_P\ge b a^\epsilon$ implies $T\ge b^{b-a}S$ and $T>0$. An [adaptive choice of row differences](Rows.md#4-choosing-how-many-differences-to-follow) removes the exponential threshold of the previous argument. No positive limiting share is required for the first row.
* For each fixed $r\ge3$, if $\lambda_1/b\ge a^{1/2+\epsilon}$ and $\prod_{i=2}^r(\lambda_i/b)\ge a^{1+\epsilon}$, then $T\ge S$. The proof uses [different scales for the contours and lower weights](Rows.md#8-a-separate-scale-for-the-lower-rows) and [an allocation of columns](Rows.md#10-reserving-the-lower-rows-at-large-gaps) that keeps the short rows in a single block.

The onsets and $P$ are implicit. See [Section 12](Rows.md#12-what-is-left) for the resulting restrictions on the exponents of the row lengths.

## Reproduction

Run in this directory with Python 3.10 or later and assertions enabled. The checks use the standard library and the [earlier branching routines](../limiting-shape/branch.py). The optional final command uses pdfLaTeX and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in omission selection paths scales blocks
do
  python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

| Check | Recorded results |
|---|---|
| [Omitting one index](omission.py) | [42,428 ordinary steps in 7,592 conditional laws and 480 endpoint corrections](omission.txt) |
| [Choosing the number of pairs](selection.py) | [1,050 lists with 206 interior maxima and 953 nontrivial clippings](selection.txt) |
| [Changing measure and orientation](paths.py) | [704 labels and 3,912 balanced endpoints](paths.txt) |
| [Lower scales and degree differences](scales.py) | [3,503 shape changes, 1,392 letter deletions and 462 scale inequalities](scales.txt) |
| [Block allocation](blocks.py) | [116 blocks in three regimes at four balancing heights](blocks.txt) |

These checks test the indicated finite steps. Establishing the uniform bounds requires the mathematical arguments in the paper and its [dependencies](REVIEW.md#dependencies).
