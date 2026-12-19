# Moving a row and more from a Foulkes rectangle

[Twelve-page paper](output/pdf/Rectangle-window.pdf) · [Proof](Comparison.md) · [Internal review](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Proposed comparison

For $\lambda\vdash ab$ with at most $a$ rows, append zeros and let
$$
 q=b-a,\qquad M=\sum_{i=1}^a(\lambda_i-b)_+.
$$
Then $M$ counts how many boxes have moved from the rectangle $(b^a)$. Emptying the bottom row costs $b$.

[Theorem 1](Comparison.md#1-how-far-the-boxes-move) proposes, for $q\ge1$ and $K\ge0$ integral,
$$
 M\le b+K,\quad \sqrt b\ge 10^6(K+(q+1)^2)
 \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
Together with the [interpolation draft](../slot-interpolation/main.tex), this gives a proposed comparison for all sufficiently large $b$, uniformly in $a\le b$, when $M\le b+\sqrt b/(2\cdot10^6)$. The onset in this corollary is implicit.

For **odd** $b$, [Section 12](Comparison.md#12-a-linear-allowance-at-fixed-gap-for-odd-width) allows $M\le b+K$ as soon as
$$
             b\ge 2d(d+1)(6K+43q+4)+d(d-1),\qquad d=q+1.
$$
At fixed gap this permits a positive fraction of a second row to move. For arbitrary gap and sufficiently large odd $b$ the proposed increment is $b\exp(-C_1\sqrt{\log b})$ for a suitable constant $C_1>0$. The [examples](Comparison.md#13-two-families-with-positive-source) include two families of positive source multiplicity with a growing number of short rows.

These are partial results on the ordinary multiplicities in characteristic zero. Two empty rows already give $M\ge2b$. The unrestricted conjecture remains open in this work.

## What changes in the proof

For even width, a first nonzero derivative tests injectivity of restriction to the matrix equations. A pair of consecutive degrees gives a second independent copy of a highest space. Polarizing into distinct degrees uses those extra copies to handle inputs supported on few columns. [Proposition 6](Comparison.md#14-what-limits-the-argument) bounds the tail of any highest weight that could be lost at the restriction step.

For odd width, alternation bounds the degree left after moving the reference width to $b+1$. A single ground polynomial makes determinant projection recover an entire space of slice polynomials. [Lemma 5](Comparison.md#11-an-exact-projection-using-products-of-forms) uses [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) at the smaller core dimension. The even proof uses the same theorem to build its first determinant block.

## Reproduction

Run with Python 3.10 or later and the repository siblings in place. The checks use the standard library. The example script also imports [the earlier mixed routine](../mixed-center/mixed.py) and its [cycle calculation](../rectangular-labels/cycle.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in restriction pairings splitting moments examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Recorded outcome |
|---|---|
| [Restrictions](restriction.py) | [Full rank in nine cases](restriction.txt) and a deficient example outside the range |
| [Determinants](pairings.py) | [Two squarefree coefficients and two Gram matrices](pairings.txt) |
| [Splitting](splitting.py) | [Boundary calculations, an actual large split and diagonal scalars](splitting.txt) |
| [Moments](moments.py) | [Nine simultaneous solutions and one inconsistent control](moments.txt) |
| [Examples](examples.py) | [Ten cross-checks and four larger multiplicity pairs](examples.txt) |

The [PDF builder](reading_copy.py) uses TeX Live with newpx, Python with ReportLab and [the earlier template](../sparse-increments/reading_copy.py). The checks test individual steps and sample calculations. They do not verify a universal implication.
