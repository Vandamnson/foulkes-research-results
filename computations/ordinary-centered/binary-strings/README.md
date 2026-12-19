# A transfer action on the finite Foulkes correction

[Six-page paper](output/pdf/Binary-strings.pdf) · [Proof](Comparison.md) · [Review record](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Proposed comparison

Let $b\ge3$ be odd, $a=b-1$, and let $\lambda\vdash ab$ have at most $a$ rows. Pad to $a$ parts. Use the width $c=b+1$ and put
$$
   e=\lambda_a,\qquad w=\sum_{i<a}|\lambda_i-c|,\qquad
   \sigma_1=\max(0,c-\lambda_{a-1}).
$$
[Theorem 1](Comparison.md#1-the-comparison-for-one-large-deficit) proposes the ordinary comparison
$$
  0\le e\le2,\quad b\ge 2w+4-\sigma_1
    \quad\Longrightarrow\quad
            S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a].
$$
If exactly one of the first $a-1$ rows is short, this condition becomes $b\ge (3w+2-e)/2+4$. There is no restriction on how the excess is distributed among the long rows. [Section 7](Comparison.md#7-a-family-beyond-the-earlier-bound) gives an example with a growing number of long rows, a positive source and unbounded loss from the target limit.

The [earlier comparison](../binary-correction/README.md) at $4b\ge7w+16+e$ remains useful for more dispersed deficits. The [binary formula](../binary-stability/README.md) handles $b\ge2w-1$ and the [disjoint transfer](../disjoint-transfer/Surplus.md) covers $e\ge3$. The unrestricted characteristic-zero conjecture remains open here.

## The operator

Write $A,B$ for the two limiting multiplicities. At the widths in question with $L=2w-b-1>0$ the source already equals $A$. A second $\mathfrak{sl}_2$ action expresses $B-T$ as a sum of multiplicities of high spins. Each selected copy supplies a vector at or near the middle that can be made balanced and fixed by the core swap.

The cost of restoring the first deficit row depends on the number of first letters used by those vectors. [Interpolation on products of chains](Comparison.md#4-interpolation-near-the-ends-of-chains) gives an injective projection that bounds this number. After the [polynomial substitutions](Comparison.md#6-restoring-the-first-row), the resulting $B-T$ vectors and the earlier $A$ source vectors are jointly independent inside the space counted by $B$.

## Reproduction

Run in this directory with Python 3.10 or later, assertions enabled and the repository siblings in place. The scripts use the standard library, the earlier [signed series](../binary-stability/correction.py), [orbit calculation](../binary-stability/orbits.py), [mixed characters](../mixed-center/mixed.py) and [finite calculation](../binary-correction/finite.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in chains strings swap
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Scope |
|---|---|
| [Interpolation](chains.py) | [529 nontrivial projections and five more rank certificates](chains.txt) |
| [Weight strings](strings.py) | [228 comparisons with the signed series](strings.txt) at all three auxiliary degrees |
| [Core swap and finite comparison](swap.py) | [130 cutoffs and five finite multiplicity calculations](swap.txt) |

The [PDF builder](reading_copy.py) uses TeX Live with newpx, Python with ReportLab and the [project template](../sparse-increments/reading_copy.py).
