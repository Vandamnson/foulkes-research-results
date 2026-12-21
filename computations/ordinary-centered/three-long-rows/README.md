# Three long rows in ordinary Foulkes multiplicities

[Read the paper](output/pdf/Three.pdf) · [Text and proofs](Three.md) · [Internal review](REVIEW.md)

This research draft is awaiting independent review. It concerns ordinary multiplicities over $\mathbb C$. The unrestricted conjecture remains open in this work.

For $1\le a<b$ and $\lambda\vdash ab$, let $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. For every fixed $\delta>0$, the draft proposes two comparisons for sufficiently large $b$.

* **[Theorem 1](Three.md#1-the-third-row)** gives $T\ge S$ if $\lambda_3\ge\delta ab$, with unrestricted lower rows. If also $b/a$ is bounded and $\ell(\lambda)\le a$, it gives $T\ge a^{(b-a)/2}S>0$.
* **[Theorem 2](Three.md#10-enough-intermediate-rows)** gives $T\ge S$ if $\lambda_1\ge\delta ab$ and $\lambda_Q\ge b a^{1/3}$ for a fixed $Q=Q(\delta)$. This allows the second and third shares to tend to zero.

Consequently, along a sequence of counterexamples with $b\to\infty$, the third share would tend to zero. If the first share stayed bounded below, only a bounded number of rows could reach $b a^{1/3}$. The proof gives neither a practical value of $Q$ nor an explicit onset.

## How the trace estimate works

The [previous estimate](../four-long-rows/Four.md#2-a-trace-estimate-with-a-cycle-count) left a deficit for transpositions at three long rows. [Proposition 3](Three.md#2-the-trace-problem) gains an arbitrarily large fixed power per moved site by using sufficiently many intermediate rows when they are present.

1. An [interlacing sum](Three.md#3-an-exact-sum-on-an-interlacing-box) bounds moments for both ends of a row of a Gelfand–Tsetlin pattern. [Pairing the two ends](Three.md#5-a-logarithmic-measure-of-spread) keeps track of differences that survive changes of the common row length.
2. [Restriction](Three.md#6-from-ordinary-paths-to-balanced-paths) takes the problem to a smaller rank. A [unitary character estimate](Three.md#7-a-character-estimate-using-several-gaps) uses the remaining spread.
3. [Degree caps](Three.md#8-the-degree-cap-at-the-last-rank) give a signed expression for the trace. A [path identity](Three.md#9-cancellation-in-the-path-probabilities) cancels the dimension in its denominator.
4. [The final comparison](Three.md#11-the-third-row-near-the-diagonal) also uses [clipped variance](../clipped-variance/Clipping.md) and the earlier [intermediate-row theorem](../intermediate-rows/Comparison.md). The [large-gap proof](Three.md#12-large-gaps) uses two possible choices of columns to keep together. For $b\ge a^2$ the external input is [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

## Reproduction

Use Python 3.10 or later with assertions enabled. The five checks use the standard library. The optional last line also needs pdfLaTeX and the [shared header](../sparse-increments/reading_copy.py).

```sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in interlace spread cap flags reserve
do
  python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
```

| Check | Recorded result |
|---|---|
| [Interlacing and conditional domination](interlace.py) | [1,785 sums, 10,710 moment inequalities and 2,066 conditional laws](interlace.txt) |
| [Paired differences](spread.py) | [8,766 conditional distributions with exact rational bounds](spread.txt) |
| [Degree caps and ordinary path weights](cap.py) | [4,508 character traces and 6,438 path identities](cap.txt) |
| [Frame moments and spectra](flags.py) | [580 single and 290 joint checks, plus 77,452 cycle markings counted by type](flags.txt) |
| [Column allocations](reserve.py) | [72 partitions and 8,136 blocks](reserve.txt) |

These tests check finite identities and the implementation of the constructions. They do not verify the asymptotic theorem.
