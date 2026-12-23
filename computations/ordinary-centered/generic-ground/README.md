# A power bound on the number of short rows

[Proof](Ground.md) · [Generic evaluation](Ground.md#2-polynomial-covariants-of-bounded-degree) · [Dimension calculation](Ground.md#4-how-much-of-a-symmetric-power-has-small-spread) · [Example family](Ground.md#7-a-family-at-the-power-scale) · [Review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending.

For $a<b$ let $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ for a partition of $ab$. Pad with zeros to $a$ parts. Longer partitions have zero source. Set aside the last $s$ rows for $2\le s\le a$ and require $b+s$ even. Write
$$
     d=b-a+s,\qquad w=\sum_{i\le a-s}|\lambda_i-(b+s)|,\qquad
                         r=\binom{2d-1}{d}.
$$
The [proposed finite comparison](Ground.md#1-a-comparison-and-a-multiplicity-ratio) is
$$
        d\ge32,\quad b\ge 2^{18}d^8,\quad w\le b/(512d^5)
               \quad\Longrightarrow\quad
                     T\ge(1+b/r)^{r/4} S .
$$
For all gaps, Corollary 2 gives $S\le T$ when $b\ge\exp(3000)$, $s\le b^{1/8}/8$ and $w\le b^{3/8}$ with the same parity. This onset is impractically large.

The [previous proof](../hessian-slice/Jets.md) imposed a size condition exponential in $s$. The new argument uses normal derivatives to construct one basis for an entire multiplicity space. A Casimir trace estimate shows that at least half the dimension of a ground symmetric power is available in a controlled range of highest weights.

The [examples](Ground.md#7-a-family-at-the-power-scale) have $s=b^{1/8}/8-1$ empty rows, positive source, and $T/S\ge2^{b/4}$ eventually. This result requires the remaining rows to be close to $b+s$. The unrestricted comparison remains open in this work.

## Reproduction

The checks used Python 3.13.5, NumPy 2.3.1 and SymPy 1.14.0. Run in this directory with assertions enabled.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in cycle frame trace bounds dimensions
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Scope |
|---|---|
| [Signed cycles](cycle.py) · [output](cycle.txt) | Leading-term ranks on three full symmetric powers for both signs |
| [Matrix example](frame.py) · [output](frame.txt) | Explicit degree-44 covariants on a quintic in five variables and their trace pairing |
| [Casimir](trace.py) · [output](trace.txt) | Ten full Schur decompositions, averaged eigenvalues and masses below the cutoff |
| [Numerical bounds](bounds.py) · [output](bounds.txt) | Integer threshold checks, rational exponential bounds and seven members of the family |
| [Dimensions](dimensions.py) · [output](dimensions.txt) | Independent rational bounds on the ratio of binomial dimensions |

See the [internal review](REVIEW.md) for what each calculation can establish.
