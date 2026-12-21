# Logarithmically many missing rows in the Foulkes comparison

[Nine-page paper](output/pdf/Adaptive.pdf) · [Proof](Adaptive.md) · [Infinite family](Adaptive.md#6-a-family-of-positive-multiplicities) · [Worked example](Adaptive.md#7-a-finite-calculation-with-four-missing-rows) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

## What changes

The [previous recursion](../nested-receivers/Nested.md) gives a positive quadratic residual area at every fixed limiting ratio strictly between one and two, for any **fixed** number $L\ge2$ of missing rows and subject to a column condition. Its degree requirement contains $(L+1)^{L-2}$. We choose the number and size of the steps for each smaller group by comparing how many tests must be freed with how much degree remains. The [new estimate](Adaptive.md#3-choosing-the-steps) bounds the extraction order by $8L\,5^L$ when the initial degree reserved for the steps is $g=b-a$.

At any fixed limiting ratio $1<b/a<2$ and fixed $0<\varepsilon<1$, the [area bound](Adaptive.md#1-an-area-bound) eventually gives the multiplicity comparison for
$$
     2\le L\le(1-\varepsilon)\log_5 a,\qquad
     \lambda_{a-L}\ge t=b-a+2L(L+1),\qquad
     \sum_{i=2}^a(\lambda_i-t)_+=o(a^{1+\varepsilon}/\log a).
$$
The [finite result](Adaptive.md#2-the-finite-comparison) allows other cuts and shorter prefixes. A version closer to twice the smaller degree only requires distance $2a-b\ge2(3L(L+1)+L)$ with a larger degree requirement and a smaller area bound.

The [explicit family](Adaptive.md#6-a-family-of-positive-multiplicities) has $a=32L^2 5^L$, $b/a=2-1/(2L)$, and at least $a/8+1$ independent copies in the source. From $L=8$ on it fails the previous finite criterion for every cut. Its diagrams have exactly $a-L$ rows.

## Extraction orders

At $H=g$ the table compares the old order, the new uniform upper bound and one explicit [rational choice of steps](schedule.py) in the new recurrence. The bound is designed for large $L$. The actual finite choices can do considerably better. Smaller orders increase the second threshold for the same admissible prefix.

| $L$ | Previous order | $8L\,5^L$ | Rational steps |
|---:|---:|---:|---:|
| 2 | 68 | 400 | 52 |
| 3 | 732 | 3,000 | 312 |
| 4 | 9,280 | 20,000 | 1,692 |
| 6 | 2,492,196 | 750,000 | 40,152 |
| 8 | 1,177,673,184 | 25,000,000 | 913,222 |
| 10 | 868,153,467,940 | 781,250,000 | 21,503,056 |

At $a=100000$, $b=187500$, $L=4$ the order $1692$ gives the comparison with a residual area of two million for [one partition](Adaptive.md#7-a-finite-calculation-with-four-missing-rows) with at least 20,001 source copies. The construction proves a lower bound on multiplicity. The full plethysm at that size has not been computed here.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use the standard library. Run from this directory in Bash or Zsh.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in schedule degrees entropy margins examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The [review](REVIEW.md) describes what the five checks exercise. The proof uses earlier transfer arguments, in particular the [initial identities](../nested-receivers/Nested.md#4-starting-the-recursion). For the reading copy, keep the sibling directories in place and run `python3 -B reading_copy.py` with pdfLaTeX, ReportLab and the packages listed in the [shared header](../sparse-increments/reading_copy.py). The PDF checksum identifies the distributed copy and may vary across TeX installations.
