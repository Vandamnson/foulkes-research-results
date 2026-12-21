# The area below two rows in ordinary Foulkes multiplicities

[Eleven-page paper](output/pdf/Margin.pdf) · [Proof in text](Margin.md) · [Internal review](REVIEW.md) · [Exact checks](support_check.txt)

Research draft of 21 December 2026. Independent review and formal verification are pending. The unrestricted conjecture remains open in this work.

## Proposed comparison

Fix any $\epsilon>0$. For all sufficiently large $a$, every $b\ge a$ and every partition $\lambda=(ab-B-p,B,\nu)$ of $ab$, [Theorem 1](Margin.md#1-a-bound-approaching-the-smaller-degree) proposes
$$
       p=|\nu|\le(1-\epsilon)a
            \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
A sequence of failures with $a\to\infty$ would therefore require $\liminf p/a\ge1$. No numerical threshold is obtained. The proof combines Theorem 2 with [a quadratic second row](../quadratic-second/Second.md#1-result-and-outline) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound).

For the more precise result, put $L=a/\sqrt B$. When $L\to\infty$, $L\le(\log a)^2$ and $a-p\ge\sqrt B\log^2 L$, [Theorem 2](Margin.md#1-a-bound-approaching-the-smaller-degree) gives a [relative formula and support test](Margin.md#8-the-formula-and-the-support-boundary). The proof takes the exact identities from [A linear area bound](../linear-area/Area.md#2-interpolation-with-fixed-columns). It counts the extra [levels](Margin.md#3-counting-levels-and-rows) by depth, inserts individual rows by [adding single boxes](Margin.md#4-adding-a-single-box), and [splits a large row](Margin.md#6-splitting-the-reserved-row) over unused indices. The [last section](Margin.md#9-a-family-with-positive-source) gives examples with $p/a\to1$ and a positive source.

At the endpoint $\lambda_1/(ab)\to1$ the [earlier upper bound on the area](../binary-minors/Minors.md#11-consequences-for-possible-failures) and this lower bound confine any unbounded sequence of failures to
$$
          a-\sqrt B\log^2(a/\sqrt B)<p<a^{9/5}(\log a)^5
$$
eventually. The other endpoint $\lambda_1/(ab)\to0$ is unresolved as well.

## Checks

Use Python 3.10 or later with assertions enabled. The checks use the standard library and neighboring files. In this directory run

~~~sh
python3 -B reproduce.py
~~~

This verifies [the file hashes](SHA256SUMS) and compares the four regenerated outputs byte for byte.

* [Weighted insertion](insertion.py) checks corner sums, sums over horizontal strips and paths of one to three individual insertions at exact rational radii. See [the counts](insertion.txt).
* [Reserved rows](split.py) checks distinct unused degree choices, dominance, deletion scales and the hook quotient. See [the results](split.txt).
* [Scalar coefficients](coefficients_check.py) compares the positive-radius estimate with dyadic coefficient calculations for individual products. The [ratios](coefficients_check.txt) are diagnostics.
* [Support](support_check.py) compares (3) with direct monomial Weyl extraction for 826 choices of degrees and tail. The [output](support_check.txt) records four discrepancies in the first value at small degrees if one extrapolates the asymptotic formula. All 128,495 legal comparisons in the sample satisfy the ordinary inequality.

The optional [reading copy](reading_copy.py) uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py). Rebuild it with

~~~sh
python3 -B reading_copy.py
shasum -a 256 -c SHA256SUMS
~~~
