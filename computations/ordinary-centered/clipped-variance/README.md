# Clipping long rows in ordinary Foulkes multiplicities

[Read the paper](output/pdf/Clipping.pdf) · [Text and proofs](Clipping.md) · [Internal review](REVIEW.md)

A byline-free research draft. The proposed comparison applies at every gap under one shape condition. Independent review is pending. The unrestricted characteristic-zero Foulkes conjecture remains open in this work.

## What the test measures

Let $1\le a<b$, $\lambda\vdash ab$ with at most $a$ parts, $H=\log b$. Include zero rows out to rank $b$. Replace every part above $bH^{40}$ by $bH^{40}$ for the test only, obtaining $\beta$. Write $\bar\beta$ for its mean.

The [main theorem](Clipping.md#1-a-test-at-every-gap) proposes that
$$
 \frac{\sum_i(\beta_i-\bar\beta)^2+\sum_{i<j}(\beta_i-\beta_j)}
      {b^2-1}\ \ge C H^{84}
$$
suffices for $[s_\lambda]h_b[h_a]\ge b^{b-a}[s_\lambda]h_a[h_b]$ and a positive target multiplicity at sufficiently large $b$. The proof does not give numerical values for $C$ or the onset.

In particular a large counterexample, even at $b=a+1$, would have at most $O(H^4)$ rows above the cutoff. After those rows are removed, the padded rows differ from one integer length by a sum of absolute differences of order at most $bH^{84}$. The removed rows can account for nearly all the boxes. At a fixed limiting ratio above one the [preceding area bound](../shifted-layers/Layers.md) gives a sharper restriction.

## What to check first

1. [Horizontal strips](Clipping.md#3-coupling-the-two-restrictions) couple ordinary restrictions of two different highest weights. The balanced contents are imposed only on the actual label.
2. [Halving](Clipping.md#4-a-halving-estimate-for-ordinary-restriction) and [transport](Clipping.md#5-transporting-a-clipped-diagram) keep the variation of a reference diagram under control, allowing a bounded number of new exceptional rows at each step. This suffices for [large supports](Clipping.md#6-many-moved-coordinates).
3. [The random corner](Clipping.md#7-a-corner-with-no-large-cluster) and [the smoothing argument](Clipping.md#8-returning-to-the-discrete-label) turn a separation of two groups into an exclusion of all large clusters, even with extreme parts.
4. A [spanning tree estimate](Clipping.md#9-integrating-a-character-by-trees) for the Weyl denominator controls the cost of projecting to equal degrees. The [last calculation](Clipping.md#10-few-moved-coordinates) includes transpositions.
5. [The examples](Clipping.md#11-examples-and-limits) have successively decreasing large parts followed by a growing block of equal long rows. They illustrate why looking below only a fixed number of initial rows can miss the variation.

## Reproduce the checks

Use Python 3.10 or later with assertions enabled. The matrix diagnostic uses NumPy, tested with NumPy 2.3.1. The other checks use the standard library. The [review record](REVIEW.md#computational-evidence) distinguishes the finite calculations from the asymptotic claims.

```sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in coupling transport corner trees traces shapes
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

To rebuild the PDF run `python3 -B reading_copy.py` with pdfLaTeX, ReportLab and the TeX packages used by the [shared header](../sparse-increments/reading_copy.py). Check the distributed hashes before rebuilding since the PDF may vary with the local typesetting environment.
