# Normal derivatives and several short rows

[Proof](Jets.md) · [Hessian identity](Jets.md#3-normal-coordinates-from-the-hessian) · [Projection](Jets.md#4-realizing-prescribed-leading-derivatives) · [Examples](Jets.md#7-positive-sources-at-distance-sb) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal proof checking are pending.

Let $S,T$ be the ordinary characteristic-zero Foulkes multiplicities for $a<b$ and $\lambda\vdash ab$, in source and target order. Pad with zeros to $a$ rows, as longer partitions have $S=0$. Set aside the bottom $s$ rows, where $2\le s\le a$ and $b+s$ is even. Write
$$
         d=b-a+s,\qquad w=\sum_{i\le a-s}|\lambda_i-(b+s)|.
$$

* **Two short rows.** For $s=2$ the proposed bound is $b\ge(2d^2+2d)w+2d(d-1)(d-2)+2(d-1)$. At adjacent even width this reads $b\ge24w+16$.
* **Several short rows.** If $b\ge(500d^3)^3$, $b\ge(200d^3)^2\binom{2s-1}{s}$ and $w\le b/(4d^3)$, the proposed comparison is $T\ge(1+\lfloor b/(16d^3)\rfloor)S$.
* **All gaps.** [Corollary 2](Jets.md#1-statement) gives a separate range uniform in $b-a$. It permits $s$ up to $\log_4 b-O(\log\log b)$ subject to parity, with an impractically large onset.

The [positive family](Jets.md#7-positive-sources-at-distance-sb) has all $s$ bottom rows empty, so $sb$ boxes have moved from the original rectangle. It includes a growing number of long rows on each side of $b+s$. The bound controls their total deviation from that width. The unrestricted comparison remains open in this work.

The main construction realizes prescribed leading terms of Taylor expansions in directions transverse to products of linear forms. The Hessian supplies equations with the required first derivatives, and projection recovers the first surviving coefficient. For $s\ge3$ a counting argument assigns distinct monomials to the original coefficients while controlling permutation symmetry.

## Reproduction

The tests used Python 3.13.5 and SymPy 1.14.0. Run in this directory with assertions enabled.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in hessian average encoding multiplicities bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Scope |
|---|---|
| [Hessian](hessian.py) · [output](hessian.txt) | Normal ranks in dimensions three to six, polynomial identities and exact evaluations |
| [Ternary projection](average.py) · [output](average.txt) | Transformed derivatives and five compact averages for a specific ground multiplier |
| [Encoding](encoding.py) · [output](encoding.txt) | Stabilizers for two rows and 1,744 permutation orbit representatives for larger sources |
| [Multiplicity comparison](multiplicities.py) · [output](multiplicities.txt) | 42 exact comparisons with the projected lower bound, including 26 positive sources |
| [Estimates](bounds.py) · [output](bounds.txt) | Finite and logarithmic cutoffs and positive-family parameters |

See the [review](REVIEW.md) for the exact limitations of the examples and tests.
