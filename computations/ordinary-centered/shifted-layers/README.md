# Shifted layers and ordinary Foulkes multiplicities

[Paper in PDF](output/pdf/Layers.pdf) · [Text and proofs](Layers.md) · [Internal review](REVIEW.md) · [Previous paper](../orbit-orders/Orders.md)

This byline-free research draft proposes a one-logarithm area bound for the ordinary characteristic-zero comparison. It builds on the preceding paper. The proof and that dependency still need independent review. The unrestricted conjecture remains open.

## What changes

For $\lambda\vdash ab$ with at most $a$ rows, let $k=b-a>0$ and let $N$ count the boxes in its first $b$ columns. Write $S,T$ for the coefficients of $s_\lambda$ in $h_a[h_b],h_b[h_a]$ respectively.

* The [new bound](Layers.md#1-the-area-bound) would give $T\ge S$ whenever $kN\ge C b^2\log b$ for an absolute constant. The previous area condition had $(\log b)^2$. The proof here gives no numerical cutoff.
* At fixed limiting ratio $b/a>1$, only $O(b\log b)$ boxes could lie in the first $b$ columns of a counterexample. Only $O(\log b)$ rows could extend beyond them.
* The [second criterion](Layers.md#10-comparing-the-multiplicities) uses the actual logarithmic gain in Weyl dimension. Rectangles exhibit a range where it succeeds beyond the new area test.
* The [target estimate](Layers.md#9-finding-the-groups-in-a-diagram) applies even at gap one under its height and area hypotheses. It gives positivity and a dimension bound. The ordinary inequality at general fixed gap remains open.

## Proof guide

The [interpolation problem](Layers.md#2-the-cost-of-interpolation) is to make every ordering of the slots uniquely cheapest for some product of minors, with common balanced degrees. [Shifted transversals](Layers.md#5-recovering-the-symbols) turn equality of digit sums into a sum of squares. [Matching costs](Layers.md#6-recovering-the-layers) then identify each layer. Different groups of slots can use different scales of heights. The [fillings](Layers.md#7-filling-the-tests) account for rows of earlier groups, and [small minors](Layers.md#8-relabeling-and-the-strict-minimum) both balance the degrees and force the class restrictions. [Selecting groups](Layers.md#9-finding-the-groups-in-a-diagram) by the logarithms of their heights allows the total dimension loss to stay on the scale $b\log b$.

## Reproduce the checks

From this directory use Python 3.10 or later, with assertions enabled. The five checks use the standard library. See [what was tested](REVIEW.md#reproducible-checks) for the role and limits of each calculation.

```sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in layers supports orbit scales dimension
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

To rebuild the PDF run `python3 -B reading_copy.py` with pdfLaTeX, the TeX packages used by the [shared header](../sparse-increments/reading_copy.py) and ReportLab available. Check the distributed hashes before rebuilding. PDF bytes may vary with the typesetting environment.
