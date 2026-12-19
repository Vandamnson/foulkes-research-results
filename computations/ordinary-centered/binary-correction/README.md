# Absorbing the finite correction at adjacent odd widths

[Six-page paper](output/pdf/Binary-correction.pdf) · [Proof](Comparison.md) · [Review record](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Proposed comparison

Let $b$ be odd, $a=b-1$, and $\lambda\vdash ab$ with at most $a$ rows, padded to $a$ parts. Set
$$
           e=\lambda_a,\qquad w=\sum_{i<a}|\lambda_i-(b+1)| .
$$
[Theorem 1](Comparison.md#1-a-comparison-below-the-stabilization-threshold) proposes the ordinary comparison
$$
       0\le e\le2,\quad 4b\ge7w+16+e
       \quad\Longrightarrow\quad S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a].
$$
The [earlier binary formula](../binary-stability/README.md) covers $b\ge2w-1$. The [transfer draft](../disjoint-transfer/Surplus.md) covers $e\ge3$. If $M$ counts boxes moved from $(b^a)$, Corollary 2 gives the comparison for $M\le b+K$ and $2b\ge21K+51$. For an empty last row, $2b\ge21K+29$ suffices.

The unrestricted characteristic-zero conjecture remains open here.

## What the proof does

Write $A,B$ for the two stable multiplicities. The [earlier calculation](../binary-stability/Comparison.md) gives $S=A$ and expresses $B-T$ by an alternating series in the range of interest. The coefficient order is $L=2w-b-1$. At $L=0$ the loss is at most one copy. The present proof handles a growing range of positive orders simultaneously.

The [first-row calculation](Comparison.md#3-removing-the-two-free-rows) converts the loss into the dimension of a polynomial space. The construction puts this space inside the stable target and keeps its image independent of the earlier copy of the source. The [last section](Comparison.md#8-range-and-limitation) includes a family with $S>0$ in which both the number of short rows and $B-T$ grow without bound.

## Reproduction

Run with Python 3.10 or later, assertions enabled and the repository siblings in place. The tests use the standard library, the earlier [signed correction](../binary-stability/correction.py), [orbit calculation](../binary-stability/orbits.py), [mixed characters](../mixed-center/mixed.py) and their cycle helpers.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in reduced lift finite
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Scope |
|---|---|
| [Positive correction](reduced.py) | [138 signed comparisons](reduced.txt) and two series of examples |
| [Polynomial lift](lift.py) | [16,246 input monomials](lift.txt) with one primed letter in each alphabet |
| [Finite multiplicities](finite.py) | [Five cross-checks and four larger examples](finite.txt) from the full mixed character and stable monomial counts |

The [PDF builder](reading_copy.py) uses TeX Live with newpx, Python with ReportLab and the [project template](../sparse-increments/reading_copy.py).
