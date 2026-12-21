# A polynomial range of heights in the Foulkes comparison

[Eleven-page paper](output/pdf/Jets.pdf) · [Proof](Jets.md) · [Two directions](Jets.md#5-two-directions-and-the-local-statement) · [Examples](Jets.md#9-families-beyond-the-exponential-cost) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. The ordinary conjecture for unrestricted partitions remains open here.

## The result

For $b=a+g$, $1\le g<a$, and $L\ge2$ set $c=L(L+1)$ and $t=g+2c$. Let $\lambda$ be a partition of $ab$ with at most $a$ parts. Under
$$
 \begin{gathered}
 a\ge16L^3(4L+1),\qquad 2a-b\ge2(3c+L),\qquad \lambda_{a-L}\ge t,\\
 \sum_{i=2}^a(\lambda_i-t)_+
       <\min\left\{\frac{(2a-b)^2}{8}-L,\frac{a^2}{40L^4}\right\},
 \end{gathered}
$$
[Theorem 1](Jets.md#1-the-comparison) gives the ordinary multiplicity comparison $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ in characteristic zero. [Theorem 2](Jets.md#2-a-finite-test) permits other column cuts and two separate prefixes.

The [previous recursion](../adaptive-receivers/Adaptive.md#3-choosing-the-steps) has exponential degree cost in $L$ even with optimally chosen step sizes. Here the number of missing rows can grow proportionally to $a^{1/4}$ at any fixed limiting degree ratio strictly between one and two. The upper bound on residual area still decreases with $L$.

## How the proof changes

1. [Partial extraction](Jets.md#3-extraction-from-a-finite-taylor-expansion) uses just a finite number of Taylor coefficients. It applies after contractions that may destroy the highest weight property.
2. The [divided equations](Jets.md#4-a-smaller-average-and-its-divided-equations) use a form $y$ near $x$. Tests with apparent denominators in $y$ become [polynomials](Jets.md#5-two-directions-and-the-local-statement) to the required order.
3. When a marked position [returns to the outside](Jets.md#7-freeing-the-tests), the fixed receivers contribute the power that cancels the varying part of its test. The auxiliary outside power stays constant. After [each round](Jets.md#8-ending-the-round) the extraction lemma removes it.

For the [family](Jets.md#9-families-beyond-the-exponential-cost) with $a=128L^4 J$, the paper treats both $b/a=3/2$ and $b/a=2-1/(2L)$. With $J=1$ and $L\ge20$ every schedule and cut of the preceding test fails. Each source multiplicity is at least $a/8+1$ by explicit highest vectors. There is no full plethysm computation at these sizes. The earlier calculation still permits more residual area in some small-$L$ cases.

## Reproduction

Use Python 3.10 or later with assertions enabled. Keep the sibling directories in place for the [ordered derivative calculation](../several-free-slots/blocks.py). The six checks use only Python's standard library and the linked code. In Bash or Zsh run from this directory

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in extraction quotients return_series degrees lists families
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The [review](REVIEW.md) gives the scope of these checks. Rebuild the reading copy with `python3 -B reading_copy.py` using pdfLaTeX, ReportLab and the packages in the [shared header](../sparse-increments/reading_copy.py). The distributed PDF checksum may vary with the TeX installation.
