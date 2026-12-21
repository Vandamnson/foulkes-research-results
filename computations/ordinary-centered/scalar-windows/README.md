# A subpower of the logarithm in the ordinary Foulkes bound

[Thirteen-page manuscript](output/pdf/Windows.pdf) · [Proof and hypotheses](Windows.md) · [Internal review](REVIEW.md)

Research draft of 21 December 2026, developed with OpenAI Codex. The byline is blank. Independent mathematical review and formal verification are pending. No priority claim is made.

## Proposed bound

For every fixed $\epsilon>0$ and sufficiently large $a$, the proposed characteristic-zero comparison is

$$
       b\ge a(\log a)^\epsilon\quad\Longrightarrow\quad
       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
       \qquad\text{for all }\lambda\vdash ab.
$$

[Theorem 1](Windows.md#1-results-and-dependencies) gives a single threshold $a\exp(200\sqrt{Q\log Q})$ with $Q=\log\log a$. It has no height restriction. Its improvement over the [earlier single logarithm](../degree-histograms/README.md) is asymptotic. The onset is ineffective. At $b\ge(1+\eta)a$ with fixed $\eta>0$, the area after row two in a possible failure is at most $a\exp(150\sqrt{Q\log Q})$ eventually.

The general comparison remains open here, including the adjacent case. This is a result proposed for ordinary multiplicities. It does not supply an injective canonical Foulkes–Howe map.

## How the argument works

1. The [earlier product estimate](../scalar-labels/Labels.md#7-consequences-for-possible-failures) bounds how many very long lower rows can occur at once. [Complementary columns](Windows.md#3-lists-with-few-different-degrees) allow several such rows to be equal.
2. [Extra pure scalar sites](Windows.md#5-paying-for-the-cap-with-pure-sites) control the individual degree cap. In [Section 6](Windows.md#6-a-lift-and-a-short-interval) polarization imposes the shear equations. A separate factor on six sites bounds the overlap with the space already obtained at the square. A comparison near the first nonzero term of a series handles arbitrarily tall partitions.
3. [Two cancellations](Windows.md#7-two-cancellations) replace a sum of losses by one coefficient and a sum of increments by differences of two coefficients. [The largest scalar exponents](Windows.md#8-a-gap-between-the-two-largest-exponents) identify a subspace that contributes to each difference. The gain beats every fixed power of $\log a$.

## Reproduction

From this directory in the full repository, use Python 3.10 or later with assertions enabled. Keep the sibling directories. The checks use the standard library. The optional PDF rebuild uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for entry in columns caps redistribute shear overlap cancellations gaps \
             ../scalar-labels/characters ../scalar-labels/labels ../scalar-labels/ordinary \
             ../absolute-rows/coefficients ../redistribution/redistribution \
             ../redistribution/centered_pair ../strip-products/filtration \
             ../degree-histograms/compare ../thin-classes/branching ../thin-classes/binary
do
    python3 -B "$entry.py" | diff -u "$entry.txt" -
done
python3 -B reading_copy.py
~~~

| Check | Recorded result |
|---|---|
| [Complementary columns](columns.py) | [33,432 chains mapped and 10,000 labels decoded](columns.txt) |
| [Cap comparison](caps.py) | [170 tableau series, 3,240 steps and 108 endpoint tests](caps.txt) |
| [Redistribution](redistribute.py) | [600 reverse calculations after changing the scalar grades](redistribute.txt) |
| [Polynomial shear](shear.py) | [60 recovered polynomials, including 10 with two lower vector rows](shear.txt) |
| [Overlap](overlap.py) | [1,426 restrictions of products and 4,565 inner products](overlap.txt) |
| [Cancellations](cancellations.py) | [396 centered comparisons and 1,672 differences](cancellations.txt) |
| [Small gaps](gaps.py) | [2,835 coefficient bounds and 20,160 recovered records](gaps.txt) |

These calculations test components at finite parameters. The conclusions for all large degrees require the proofs and the dependencies listed in the [review](REVIEW.md).
