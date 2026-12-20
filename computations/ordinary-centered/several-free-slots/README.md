# Several missing rows in the Foulkes comparison

[Nine-page paper](output/pdf/Several.pdf) · [Readable proof](Several.md) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. The unrestricted ordinary conjecture remains open.

## A sufficient condition

Let $b=a+g$, $g\ge1$, and choose any positive integer $L$ with $a\ge36L$ and $Lg\le a$. For a partition $\lambda$ of $ab$ with at most $a$ rows put
$$
       C=L(L+1),\qquad t=g+2C,\qquad A=a-Lg-(L+2)C.
$$
Suppose $\lambda_{a-L}\ge t$. The [theorem](Several.md#1-the-result) proposes the ordinary multiplicity comparison in characteristic zero if, for some $1\le k\le a-L$ with $kC\le A$,
$$
     \sum_{i=2}^{k+1}(\lambda_i-t)_+
                         < k(A+1)-C\binom{k+1}{2}.
$$
The full test allows other column counts and some shorter bottom rows. It gives injectivity on the entire type for the map that transfers one letter from each original slot into each new slot and then averages.

For fixed $L$ and $g/a\to\alpha$ with $0<\alpha<1/L$, taking $k=\lfloor A/C\rfloor$ gives a threshold asymptotic to
$$
                      a^2\,\frac{(1-L\alpha)^2}{2L(L+1)}.
$$
This also suffices as a bound on the total area below row one after removing $t$ columns. The coefficient decreases with $L$.

## How the proof works

1. [Select at most L movable slots](Several.md#3-selecting-the-movable-positions) using the first columns of the diagram.
2. [Invert multiplication by a product](Several.md#4-a-section-of-restriction-to-products) through degree $m$ when $m$ slots can move. Only $m$ factors contribute denominators, however many new arguments there are.
3. [Recover the divided equations](Several.md#5-recovering-the-divided-equations) using a second independent direction. This is the justification for removing a common product inside the pairing.
4. [Count exchanges](Several.md#6-counting-exchanges-among-the-movable-slots) in the smaller average. A common extraction of $m(m+1)$ letters from each ordinary slot suffices. Only the $m$ movable slots require $g$ additional letters.
5. [Complete the comparison](Several.md#7-completing-the-comparison) by bounding the first few rows in the kernel of a partially filled receiver.

The [previous one-slot proof](../one-free-slot/Independent.md) has sharper constants when $L=1$. The new argument permits several slots to exchange roles at once.

## Examples with growing multiplicity

The [family in Section 8](Several.md#8-a-family-with-growing-multiplicity) takes $g=a/(2L)$ and has exactly $a-L$ rows. Both indices $L,J\ge2$ are free. The source has at least $\lfloor J/2\rfloor+1$ independent copies.

| $L$ | $J$ | $(a,b)$ | Height | Residual area | Strict upper bound | Source copies at least |
|---:|---:|---|---:|---:|---:|---:|
| 2 | 8 | $(240,300)$ | 238 | 720 | 736 | 5 |
| 3 | 12 | $(696,812)$ | 693 | 3,312 | 3,336 | 7 |
| 5 | 20 | $(2820,3102)$ | 2,815 | 23,400 | 23,440 | 11 |

The source lower bound comes from explicit independent highest vectors. The checks do not enumerate the full multiplicities of these large examples.

## Reproduction

Keep the sibling directories in place. From this directory, run the following in Bash or Zsh using Python 3.10 or later with assertions enabled. The six scripts use the Python standard library and the shared [exact rank code](../alternating-recovery/operators.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in splitting exchange blocks partial transpose family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The [review](REVIEW.md) records the scope of each test. To build another PDF run `python3 -B reading_copy.py` with pdfLaTeX, the packages in the [shared header](../sparse-increments/reading_copy.py) and ReportLab installed. The PDF checksum describes the distributed copy. Byte-for-byte agreement may depend on the TeX installation.
