# Marked interpolation in ordinary Foulkes multiplicities

[Seven-page paper](output/pdf/Interpolation.pdf) · [Proof in text](Interpolation.md) · [Review](REVIEW.md) · [Finite examples](matching.txt)

This draft gives finite lower bounds for the ordinary target multiplicity $T=[s_\lambda]h_b[h_a]$ and, under additional hypotheses, for the difference $T-S$ with $S=[s_\lambda]h_a[h_b]$. It addresses diagrams with exactly $a$ rows. The proofs await independent review. The unrestricted conjecture remains open.

## What the bounds do

Take $b=a+g$ and remove $c$ full columns. Suppose at most $d$ rows below the first still have boxes. If $\binom{m+d}d\le a$, evaluations at $a$ generic points determine a polynomial of degree at most $m$ in $d$ variables. In the [determinant construction](Interpolation.md#3-interpolation-on-repeated-points), repeating points allows these evaluations independently at each of the $g$ extra sites. The leading row hypothesis in [Theorem 1](Interpolation.md#1-two-finite-bounds) guarantees that all these marked terms can be lifted to highest vectors.

Theorem 2 gives an explicit comparison when the [upper group of site degrees](Interpolation.md#4-a-common-cutoff) can be lowered by transfer. The [degree of each mark](Interpolation.md#5-transfer-and-what-remains) recovers the number of donors. The unused summands give the lower bound on the gap. The proof allows even and odd $c$ and does not require the two multiplicities to have stabilized to centered invariants.

## Example

For $m\ge16$, $a=\binom{m+2}2$ and $1\le g\le m/4$, [Section 6](Interpolation.md#6-strict-comparison-with-two-active-caps) constructs a full-height family with second row of order $a^{3/2}$. The proposed lower bound for $T-S$ is at least $2^{\lfloor m/2\rfloor-2}$. Neither degree cap can be dropped. The stronger partition counts give, at $(a,b)=(153,157)$,
$$
 \lambda=(22083,971,817,1^{150}),\qquad
               S\ge1\,330\,771,\qquad T-S\ge6\,201\,356 .
$$
The bounds use explicit independent vectors. No numerical onset or estimate for an unspecified constant enters the calculation. The earlier [matching test](../alternating-recovery/Matchings.md#1-the-comparison) includes non-strict comparisons in overlapping cases. Here the additional conclusion is the positive lower bound.

## Reproduction

Use Python 3.10 or later with assertions enabled. The direct weights use the earlier [multiset routines](../sum-bound/characters.py). The optional PDF build requires pdfLaTeX and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in multiplicities recovery matching
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

[Multiplicities](multiplicities.py) checks the bounds against exact coefficients. [Recovery](recovery.py) checks list assignments and evaluation determinants. [Matching](matching.py) evaluates the matching polynomials recursively and checks the partition counts.
