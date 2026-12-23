# Binary directions in the adjacent Foulkes comparison

[Proof draft](Directions.md) · [Even degree](Directions.md#4-even-degree) · [Odd degree](Directions.md#5-replacing-a-block-at-odd-degree) · [An obstruction at equality](Directions.md#9-limits-of-the-argument) · [Internal review](REVIEW.md)

For $b=a+1$ and a partition of $a(a+1)$ with exactly $a$ rows and $\lambda_a=1$, delete the first column. Let $p$ count the remaining boxes below row two. The draft proves injectivity of a single derivative modulo the determinant relations and hence the ordinary comparison when
$$
                               2p<a .
$$
For $p=10$ this starts at $a=21$. The previous [odd](../odd-matchings/Odd.md) and [even](../binary-omissions/Binary.md) estimates started at $59$ and $110$ respectively. The earlier comparison for $p\le3$ has no onset. An example outside the [earlier area and partial sum tests](../alternating-recovery/Matchings.md) is $(1187,476,21,1^{38})$ at $(41,42)$. The [quadratic second row argument](../quadratic-second/Second.md) combined with those tests already covers the region eventually, with no numerical onset. The unrestricted conjecture remains open.

At even degree, simultaneous tests in several binary directions force a tensor with too many exterior positions for its active factors. At odd degree, they allow the removal of the alternating form from a substitution identity. The proof then inverts successive derivatives to pair the exterior positions with distinct active factors and applies a separate test at the remaining factor.

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with assertions enabled and keep the sibling [exterior operations](../alternating-recovery/operators.py) in place. The checks use the standard library. Run from this directory.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in bounds directions collision undo assignments
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Record |
|---|---|
| [Bounds and families](bounds.py) | [250,500 parameter triples and example weights](bounds.txt) |
| [Simultaneous tests](directions.py) | [Gram matrices and exterior ranks](directions.txt) |
| [Direct expansion of (5)](collision.py) | [Six injective examples and two kernels at equality](collision.txt) |
| [One derivative and its image](undo.py) | [Monomial columns and bracket coefficients](undo.txt) |
| [Two separate decompositions and final evaluation](assignments.py) | [Intersections and truncated ranks](assignments.txt) |

These are checks of individual steps. No finite rank assumption enters the proof. Ranks modulo $10009$ are lower bounds over the rationals. The two nonzero nullities at equality are computed over the rationals.
