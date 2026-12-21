# Four long rows in ordinary Foulkes multiplicities

[Read the paper](output/pdf/Four.pdf) · [Text and proofs](Four.md) · [Internal review](REVIEW.md)

For $1\le a<b$, $\lambda\vdash ab$, put $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ over $\mathbb C$. This byline-free research draft is awaiting independent review. It proposes the following asymptotic result.

**[Theorem 1](Four.md#1-the-comparison).** For every fixed $\delta>0$ and all sufficiently large $b$,
$$
                     \lambda_4\ge\delta ab\ \Longrightarrow\ T\ge S .
$$
If also $\ell(\lambda)\le a$ and $b/a$ is bounded, the proposed comparison gives $T\ge a^{3(b-a)/2}S>0$. In particular every sequence of counterexamples with $b\to\infty$ would have $\lambda_4/(ab)\to0$. The proof gives no numerical threshold. The unrestricted conjecture remains open here.

This is complementary to [clipping long rows](../clipped-variance/Clipping.md), which permits arbitrarily large exceptional parts, and to the [three-row comparison](../intermediate-rows/Comparison.md), which bounds the sum of squares below a fixed number of rows. The fourth-row criterion places no condition on the lower rows.

## Where the argument changes

* [One change of measure](Four.md#4-one-change-of-measure) handles a whole path of smaller ranks. [Failure at every trial](Four.md#5-missing-every-rank) forces too few letters in each of several disjoint intervals of a single tableau row.
* [The Weyl expansion](Four.md#6-separating-the-largest-exponents) assigns one radius to each cycle. [Integration](Four.md#7-integrating-the-cycles) retains a power of $d$ for every reduction in the number of cycles. [Proposition 2](Four.md#2-a-trace-estimate-with-a-cycle-count) applies to any fixed number $p\ge2$ of rows of positive share. For $p=4$ its decay beats the number of permutations even at adjacent ranks.
* [Adding one coordinate](Four.md#9-adding-a-coordinate) uses randomly chosen coordinates when the mean degree is nonintegral. [The large-gap argument](Four.md#10-a-block-retaining-the-short-rows) keeps all short rows in one block. The range $b\ge a^2$ uses [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

## Reproduction

Run from this directory with Python 3.10 or later and assertions enabled. The five checks use only the standard library. The typesetting script also uses the [shared header](../sparse-increments/reading_copy.py) and pdfLaTeX.

```sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in paths angles cycles enlarge blocks
do
  python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
```

| Check | Recorded result |
|---|---|
| [Paths and rectangles](paths.py) | [1,021 labels, 5,366 conditional averages and 41,185 events at two ranks](paths.txt) |
| [Radial products and exponent counts](angles.py) | [504 cycle types, 3,529,412 subsets counted by symmetry and 240 exact alternant splits](angles.txt) |
| [Cycle coefficients](cycles.py) | [5,618 nonidentity traces, 620 adaptive identities with distinct stopping ranks and 169 ordinary comparisons](cycles.txt) |
| [Nonintegral means](enlarge.py) | [13,751 conditional averages and 7,600 local enlargements](enlarge.txt) |
| [Column allocations](blocks.py) | [320 partitions in 8,560 blocks, including 124 partitions with every row at least as long as the cutoff](blocks.txt) |

The finite checks test identities and implementation details. They do not prove asymptotic decay, give an onset, or certify the conjecture.
