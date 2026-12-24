# Long rows and columns in ordinary Foulkes multiplicities

[Comparison](Proof.md) · [Characters](Characters.md) · [Coefficient formula](Marks.md) · [Angles](Angles.md) · [Sign](Sign.md) · [Transition](Ratio.md) · [Internal review](REVIEW.md)

Research draft of 24 December 2026, developed with OpenAI Codex. The byline is blank for review. The statements are proposed results in characteristic zero. Independent mathematical review and formal verification are pending, including for earlier project inputs. We make no claim of priority.

## The comparison

For a partition $\lambda$ of $ab$, set $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Fix $0<\epsilon<1$. [Theorem 1](Proof.md#1-statement) proposes that for all sufficiently large $a$ and every $b\ge a$,
$$
     k=\lfloor a^{\epsilon/10^{31}}\rfloor,\qquad
          \max(\lambda_{k+1},\lambda'_{k+1})\le a^{1-\epsilon}
                                  \quad\Longrightarrow\quad S\le T .
$$
The top $k$ rows and leftmost $k$ columns can be long simultaneously. Theorem 2 gives a smaller power when an initial rectangle with some bottom deficits is also allowed.

The [previous simultaneous test](../middle-columns/Proof.md#1-the-assertion) allowed $k=\lfloor(\log\log a)/240\rfloor$. The new powers are tiny, with no usable threshold. The change in order of growth is useful for [diagrams with a succession of nearly linear lengths](Proof.md#11-a-family-with-no-large-gap-in-lengths) and a large square. The proof uses multiplicities of lengths in counting the long rows and columns. It does not extend the previous separate [bound in terms of distinct lengths](../middle-columns/Proof.md#12-a-consequence-for-the-number-of-distinct-parts). The unrestricted ordinary conjecture remains open in this work.

The key estimate in [Characters](Characters.md#4-weights-for-short-patterns-in-the-full-series) assigns a weight to each cycle of a marked permutation. This lets the side of the residual diagram approach a crossing factor even when the diagram has large area. [Marks](Marks.md#1-exact-extraction) keeps the crossing singletons through the integration of the factorials. [Angles](Angles.md#2-a-bound-retaining-the-individual-weights) tracks the curvature separately for each row or column of smaller weight. The [last comparison](Sign.md#3-the-relative-estimate) retains the sign through repeated lengths.

## A second result on the ratio

Under the separate assumptions of [Theorem 3](Ratio.md#1-statement), write $\mu=(\lambda_3,\lambda_4,\ldots)$, $D_0=|\mu|$, $B=\lambda_2$ and $R=a^2/B$. In particular $R$ diverges, $D_0/(a\log R)$ has finite limit at least one, and both lists of lengths divided by $a$ have bounded sums of squares. The height stays a fixed fraction below $a$, and the inner area condition (2) of that theorem is required.

At a fixed gap $g=b-a>0$ the formula is
$$
 \frac{\log(T/S)}g=
 \max\left\{
    \log\max_{|I|\ {\rm even}}\prod_{j\in I}\frac{\mu'_j}{a-\mu'_j},
    \ \frac{D_0}a-\log R-\sum_i\psi(\mu_i/a)+\sum_j\phi(\mu'_j/a)
       \right\}+o(1),
$$
where $\psi(x)=x-\log(1+x)$ and $\phi(x)=-\log(1-x)-x$. Both start at $x^2/2$. There is also an averaged formula for $1\le g=o(a)$. In the [two examples](Ratio.md#5-two-different-limits-with-all-fractions-tending-to-zero) at $g=1$ the total areas agree and all fractions tend to zero. They give limits $1$ and $\exp(1/8)$ through the different square sums.

## Reproduction

Run from this directory with the sibling directories in place, using Python 3.10 or newer with assertions enabled. The scripts use the standard library plus the project routines in [leading.py](../leading-interval/leading.py), [full.py](../common-roots/full.py) and [cluster.py](../common-roots/cluster.py). [The check record](REVIEW.md#finite-checks) distinguishes exact computations from estimates and illustrative data.

```sh
set -eo pipefail
for name in recurrence pieri cutoff centers ordinary weights parity examples scales
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
