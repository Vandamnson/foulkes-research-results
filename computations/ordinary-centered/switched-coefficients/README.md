# What survives averaging in the Foulkes comparison

[Paper](output/pdf/Switched.pdf) · [Readable source](Switched.md) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026. For $b=a+g$ in characteristic zero, we study the ordinary comparison of $S^a(S^b V)$ with $S^b(S^a V)$. The unrestricted conjecture remains open.

The main idea is to label the $g$ new arguments temporarily. When the labels are forgotten, at most $g$ original arguments can change places with them. [Proposition 2](Switched.md#2-changing-the-receiving-arguments) identifies the span of the resulting coefficients. [Theorem 3](Switched.md#3-retaining-columns-before-averaging) proves that certain columns of the input diagram must occur together in a coefficient before averaging. If the exchanged terms cannot carry these columns, the map stays injective after averaging.

## How to use the result

* For $\ell(\lambda)=a$ and $1\le g<a$, try $\lambda_a\ge2$, $\lambda_{a-1}\ge g+1$ and $\sum_{i=2}^a(\lambda_i-g-1)_+<\binom{a-g+1}{2}$. The [full test](Switched.md#1-two-tests-on-the-diagram) allows other column counts and shorter sums. At $(a,b)=(17,24)$ the partition $(246,48,8^{14},2)$ gives $40<55$ with at least three source copies.
* [Two families](Switched.md#5-two-families-with-last-part-two) have last part two, unbounded gap and unbounded source multiplicity. In the second, the fraction of boxes outside the top row tends to one.
* At every height, [Theorem 6](Switched.md#6-intersecting-with-the-kernel-at-the-square) bounds a possible obstruction by relations on a subspace of the canonical square kernel. It leaves the vanishing of those relations or their exclusion from the transfer image to be proved.
* At order five and gap one, [Proposition 7](Switched.md#7-an-exact-calculation-at-the-singular-square) identifies two surviving square types and proves injectivity of multiplication on all 113 Pieri summands. Canonical injectivity for this pair was already established by [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(a)](https://arxiv.org/pdf/1509.03944#page=3).

The earlier [matching argument](../alternating-recovery/Matchings.md) also covers some diagrams with last part one. That range is useful alongside the new tests.

**Adjacent pairs.** For $b=a+1$ the [6 December proof guide](../../ordinary-1015/bottom-comparison.txt) already proposes the comparison for every $\lambda_a\ge2$, with no area restriction. Some supporting drafts named in that guide are outside this archive. That argument still awaits independent review. The contribution here includes families with growing gap and the description of the exchanged coefficients.

## Reproduction

Keep the sibling directories in this repository. From this directory run the following commands in Bash or Zsh with Python 3.10 or later and assertions enabled. The five checks use the Python standard library.

```sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in exchange prefix square branches audit
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

The [review](REVIEW.md) describes the shared code and the scope of each test. For a new PDF run `python3 -B reading_copy.py` with pdfLaTeX, the TeX packages in the [shared header](../sparse-increments/reading_copy.py) and ReportLab installed. The PDF checksum refers to the distributed copy. Other TeX installations can produce different bytes.
