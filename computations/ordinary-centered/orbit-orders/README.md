# Orders of minors and ordinary Foulkes multiplicities

20 December 2026 · Research draft · Byline left blank for review

[Paper in PDF](output/pdf/Orders.pdf) · [Mathematical source](Orders.md) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

For a partition $\lambda$ of $ab$ with at most $a$ parts, $a<b$, put $k=b-a$. Among the first $b$ columns, let $N$ be the number of boxes and $W$ the number of columns taller than $b/2$. The [proposed theorem](Orders.md#1-two-bounds) gives the ordinary characteristic-zero comparison if
$$
                   kN\ge e^{280}b^2(\log b)^2
                \qquad\text{or}\qquad
                   kW\ge e^{280}b\log b.
$$

In either range the target multiplicity is at least the geometric mean of the dimensions of the Schur modules of shape $\lambda$ in $a$ and $b$ dimensions. The constants are deliberately large. The theorem gives no fixed-gap result, and the full conjecture remains open.

## How the proof works

* In [orbit interpolation](Orders.md#2-interpolating-the-order-of-the-slots), several symmetric averages together recover an ordered polynomial. Invertibility is checked over the field of rational functions.
* [Simultaneous queries](Orders.md#5-reading-many-digits-in-the-same-minor) use different powers of one variable to enforce the order of the selected slots. Each minor can read one digit in many blocks. The resulting test count is at most a constant times $(b/H)\log b$ at scale $H$ down to $H=10^5\log b$.
* The [cost of removing tall columns](Orders.md#8-the-cost-of-tall-columns) is bounded by comparing a sum of reciprocal factors in the Weyl formula with the dimension gain from adding variables. This gives the second sufficient condition.
* [Examples](Orders.md#9-consequences-and-scope) include two infinite families with positive source and a seven-slot interpolation calculation. The separate corollary for complete columns when $a>b/2$ uses the [earlier small-gap comparison](../disjoint-transfer/Surplus.md).

The proof includes the orbit and sampling arguments in full. It builds on the [previous interpolation draft](../slot-interpolation/main.tex). Independent mathematical review and formal verification are pending.

## Reproduce the checks

Use Python 3.10 or later with assertions enabled, running from this directory. The five checks need only the standard library. The [review guide](REVIEW.md) states what they cover.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in constants queries balance orbit dimension
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

To rebuild the PDF, run the following with ReportLab and pdfLaTeX. The builder uses the [shared preamble](../sparse-increments/reading_copy.py) and regenerates the figure from the signed determinant calculation. The hash refers to the included PDF.

~~~sh
python3 -B reading_copy.py
~~~
