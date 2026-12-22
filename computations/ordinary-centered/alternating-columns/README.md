# Alternating columns in ordinary Foulkes multiplicities

[Eleven-page paper](output/pdf/Columns.pdf) · [Proof](Columns.md) · [Internal review](REVIEW.md)

Byline-free research draft of 21 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. The unrestricted ordinary conjecture remains open in this project.

For $\lambda\vdash ab$ of length at most $a<b$, pad with zeros through $b$. Fix any positive integer $c$ and measure the changes below the first two rows by
$$
      H=\#\{3\le i\le b:\lambda_i\ne c\},\qquad
      D=\sum_{i=3}^b|\lambda_i-c|.
$$
The extra zero rows count toward both quantities.

## Proposed comparison

For each fixed $0<\delta<1$ the draft proposes the characteristic-zero inequality
$$
              [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
for all sufficiently large $a$ if $H\le a^{1-\delta}$ and $D\le\epsilon_\delta a/\log\log a$, with a sufficiently small positive $\epsilon_\delta$. The width and gap can grow. This is [Corollary 2](Columns.md#1-how-many-rows-change), which uses two earlier draft bounds. There is no numerical onset.

## A ratio bound with the second row specified

Write $M=\sqrt{\lambda_2}$, $R=1+D/M$ and $X=\log(M/H)$. [Theorem 1](Columns.md#1-how-many-rows-change) assumes $M\to\infty$, $M=o(a)$, $D=o(a)$, $X\to\infty$ and $R\log(2R)\le\eta X$ for a sufficiently small absolute constant $\eta>0$. For odd $c$ both multiplicities vanish eventually. For even $c$ the source is eventually positive and the ratio of target to source diverges. [Section 10](Columns.md#10-size-of-the-gain) bounds its logarithm below by an absolute positive constant times
$$
                   (b-a)c\log\left(1+\frac{M}{R(H+c)}\right).
$$
This includes $D=O(M)$ when $H=o(M)$ and allows $D/M\to\infty$. The [earlier estimate](../fixed-columns/Fixed.md#11-an-estimate-independent-of-the-width-near-rectangles) applies to $D\le\epsilon M$ without the separate row condition.

## Reproduction

Run the following from this directory with Python 3.10 or later, keeping [the shared character routines](../sum-bound/characters.py) in their repository location.

```sh
python3 -B reproduce.py
```

This verifies [the manifest](SHA256SUMS) and compares three fresh outputs with their records.

* [Virtual letter](determinant.py) compared 5,620 Schur ratios with integer Jacobi–Trudi determinants, including 370 negative ratios. See [output](determinant.txt).
* [Alternating columns](alternating.py) calculated 3,005 sign multiplicities by character orthogonality and checked bounds from the induced representations. See [output](alternating.txt).
* [Grouping](grouping.py) checked 1,287 ordinary multiplicities against full weight counts and Kostka inversion. The groups in (11) are evaluated by interlacing and vertical strips, with both auxiliary alphabets of length at most two. See [output](grouping.txt).

To rebuild the PDF separately, run `python3 -B reading_copy.py` with pdfLaTeX, the [shared template](../sparse-increments/reading_copy.py) and ReportLab. The PDF hash refers to the recorded build environment. The finite computations test identities and proof ingredients. They do not certify asymptotic estimates.
