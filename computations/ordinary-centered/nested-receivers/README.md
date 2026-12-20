# A recursive transfer for Foulkes multiplicities

[Ten-page paper](output/pdf/Nested.pdf) · [Proof](Nested.md) · [Examples](Nested.md#7-families-beyond-the-previous-ratio-bound) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

## What the recursion buys

Fix **any** number $L\ge2$ of missing rows. For a partition of $ab$ put $g=b-a$, $C=L(L+1)$, $t=g+2C$ and assume $\lambda_{a-L}\ge t$. The [corollary](Nested.md#1-the-result) gives the ordinary multiplicity comparison eventually when $g/a\to\alpha$ with $0<\alpha<1$ and
$$
              \limsup\frac{\sum_{i=2}^a(\lambda_i-t)_+}{a^2}
                 <\min\left\{\frac{(1-\alpha)^2}{2},\frac{1}{2D}\right\}.
$$
The finite test permits other cuts and separate prefixes. Its map sends one letter from each original position to each new one and averages. The result concerns ordinary Foulkes multiplicities over characteristic zero.

| Missing rows | Previous upper endpoint for $b/a$ | New upper endpoint | New $D$ |
|---:|---:|---:|---:|
| 3 | $2$ | $2$ | 732 |
| 4 | $7/4$ | $2$ | 9,280 |
| 5 | $23/15$ | $2$ | 140,370 |
| 6 | $17/12$ | $2$ | 2,492,196 |

The endpoints refer to the limiting sufficient area criteria here and in [Splitting the receivers](../split-receivers/Split.md). The constants grow rapidly. The earlier bounds remain useful in some overlapping ranges.

## A family at fixed distance from twice the smaller degree

For every even $a\ge100000$ take $b=2a-128$ and
$$
          \lambda=\big(a^2-35a-2480,\ a+1952,\ (a-88)^{a-6}\big).
$$
The [last example](Nested.md#7-families-beyond-the-previous-ratio-bound) gives at least 256 independent copies in the source and the full multiplicity comparison. There are four missing rows. The residual area of 2,040 is strictly below the sufficient bound of 2,044. The multiplicity lower bound comes from explicit highest vectors.

Another family takes $L\ge4$, $J\ge2$, $K\ge1$ and $b/a=2-1/(2LK)$. It has at least $J+1$ source copies. Choosing $K=J$ lets the ratio approach two while the source multiplicity grows. For fixed $K,L$ the residual area grows quadratically in $a$.

## Proof structure

1. The [column argument](Nested.md#2-input-from-the-column-argument) reduces a possible kernel to a smaller average.
2. The [local lemma](Nested.md#3-the-local-assertion) permits every outside point to carry its own power of the distinguished linear form. It uses no restriction on the representation type.
3. [One derivative](Nested.md#4-starting-the-recursion) initializes the last-position calculation even with different outside weights.
4. [Returning positions](Nested.md#5-passing-to-a-smaller-group) produces another instance of the same local equations. Applying the argument recursively keeps the difference in marked exponents unchanged.
5. [Closing the induction](Nested.md#6-closing-the-induction) checks the degree inequalities and uses one final extraction whose order depends only on $L$.

## Reproduction

Keep the sibling directories in place. Run the following from this directory in Bash or Zsh with Python 3.10 or later and assertions enabled. The six checks use the standard library and shared code for [polynomial arithmetic](../several-free-slots/splitting.py) and [ordered transfers](../several-free-slots/blocks.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in budget weighted nested scaling family distance
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The [review](REVIEW.md) describes the scope of each calculation. Rebuild the PDF with `python3 -B reading_copy.py` using pdfLaTeX, the packages in the [shared header](../sparse-increments/reading_copy.py) and ReportLab. The PDF checksum identifies the distributed copy. It can change with the TeX installation.
