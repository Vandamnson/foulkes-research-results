# Two consecutive lengths in ordinary Foulkes multiplicities

[Proof draft](Pairs.md) · [Statement](Pairs.md#1-statement) · [Exact column identity](Pairs.md#3-an-exact-column-identity-in-both-directions) · [Examples and limitations](Pairs.md#8-examples-and-scope) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

## Proposed result

For $b>a$ and $\lambda=(A,B,q,\ldots)\vdash ab$ the ordinary comparison in characteristic zero is
$$
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
For some absolute $\epsilon>0$ and all sufficiently large $a$, the draft proves it under the following condition for any integer $j\ge0$, with zero padding.
$$
   \sum_{i=4}^a\min\{|\lambda_i-j|,|\lambda_i-j-1|\}
     \le\epsilon\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\}.
$$
The number of rows at either length is free. For example, one may have half at $j$ and half at $j+1$, while the first three lengths, the gap and $j$ itself can grow. The constants and onset are unspecified. The unrestricted conjecture remains open.

The [previous comparison](../ternary-completion/Steps.md) measured distance to one length through row $a$. Here we twist by the odd member, remove a column from one of the two diagrams of differences and condition on its length. The [count argument](../ternary-count/Count.md) supplies a weighted integral estimate. The proof uses both signs of the column, the [two-alphabet expansion](../ternary-deviations/Deviation.md) and the [interval near the exterior minimum](../ternary-completion/Steps.md#1-results). At $j=0$ the [height estimate](../ternary-completion/Completion.md#1-results) gives a stronger statement.

## Reproduction

Use Python 3.10 or later with assertions enabled. The tests use the standard library and these sibling files for [alternants and splits](../ternary-deviations/exact.py), [ordinary cycle traces](../common-roots/full.py) and [partitions](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in columns poles marked step sizes
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Recorded scope |
|---|---|
| [Columns](columns.py) | [4,536 exact matches](columns.txt) against ordinary cycle traces, including 879 with both small alphabets and 2,537 with missing rows |
| [Crossings](poles.py) | [5,895 individual reversals](poles.txt) of the simple fractions for the three leading letters, with both signs of the column |
| [Remaining Schur factors](marked.py) | [444 rational evaluations](marked.txt), 408 branching checks and 60 direct product checks including the count derivative |
| [Unequal steps](step.py) | [1,757 finite changes of degree](step.txt) with the fixed and growing column, including 143 decreases |
| [Growing sizes](sizes.py) | [Parameter checks](sizes.txt) for the two examples in Section 8 and one with $\rho\to0$, in both directions |

Several grids overlap. The tests check finite formulas and sizes. The signs of the large-degree comparisons require the analytic argument.
