# Pairings in the odd adjacent Foulkes comparison

[Proof draft](Odd.md) · [Independence of matchings](Odd.md#5-linear-independence-of-matchings) · [Internal review](REVIEW.md)

Let $a$ be odd, $b=a+1$, and $\lambda$ have exactly $a$ rows with last part one. Delete the first column and let $p$ count the remaining boxes below row two. The draft proves injectivity of the directional derivative modulo the determinant relations when
$$
   a\ge \max\left(6p-5,\ 4p-1+\left\lfloor (p-1)^2/4\right\rfloor\right).
$$
The consequent ordinary Foulkes comparison includes an unbounded number of extra boxes. For example $p=10$ works at every odd $a\ge59$. The [preceding draft](../binary-omissions/Binary.md) treats $p\le3$ without an onset and even $a$ with $a\ge14p-30$. The general comparison remains open.

A relation with the most occupied outside factors gives two equations on a tensor with one fewer exterior position than active factors. The first restricts its evaluations. The second comes from replacing a whole block by binary letters. Together they give a decomposition by pairings and a test on the position left over.

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with assertions enabled and keep the [sibling exterior operations](../alternating-recovery/operators.py) in place. The scripts use the standard library.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in bounds edges tests system
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Record |
|---|---|
| [Thresholds on block sizes and graph rows](bounds.py) | [All size patterns through 25 outside letters from 4](bounds.txt) |
| [Contraction identities and edge maps](edges.py) | [Six insertion matrices and six sets of traces](edges.txt) |
| [Cubic relations and moving quotient](tests.py) | [Evaluation ranks and isotropic spans](tests.txt) |
| [Equations (1) and (2) together](system.py) | [Eight central weights](system.txt) |

These calculations support the argument. The bound in this draft is analytic. The [earlier small-degree calculations](../binary-omissions/ranks.txt) are used through the binary inverse. Modular ranks give lower bounds in characteristic zero. A modular nullity alone does not certify a rational kernel.
