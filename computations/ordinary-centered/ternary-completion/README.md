# Completing marked choices and comparing unequal degree changes

[Boundary proof](Completion.md) · [Grouped steps](Steps.md) · [Examples](Completion.md#8-examples-with-many-exceptional-boxes) · [A decreasing finite step](Steps.md#71-an-individual-step-can-decrease-at-small-degrees) · [Internal review](REVIEW.md)

Research drafts of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

## What the drafts propose

Write $\lambda=(A,B,q,\ldots)\vdash ab$ with height $L$ and append zeros. The ordinary comparison is $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ in characteristic zero. Put
$$
  m=\sum_{j\ge4}(\lambda_j-1)_+,\qquad
  d_r=\sum_{j=4}^{a}|\lambda_j-r|,\qquad
  U_0=\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\}.
$$
The following are separate sufficient conditions for all $b>a$ and sufficiently large $a$, with some absolute $\epsilon>0$.

| Condition | What counts |
|---|---|
| [Extra boxes](Completion.md#1-results) $m\le\epsilon\max\{L,U_0\}$ | Only boxes below row three and to the right of column one |
| [Odd repeated length](Steps.md#1-results) $d_r\le\epsilon a$ | Absolute deviations through row $a$ from any one positive odd integer $r$ |
| [Either parity](Steps.md#1-results) $d_r\le\epsilon U_0$ | The same deviations for any one positive integer $r$ |

The first three rows and the gap are unrestricted. There is no numerical onset or evaluated constant. The ordinary conjecture in full generality remains open.

The first proof treats the product $Bq$ near the minimum forced by a set of distinct lattice pairs. It addresses the case left by the [earlier odd block calculation](../ternary-exterior/Exterior.md). Each signed correction is compared to many positive terms that arise by inserting labels at unused pairs. This gives a [uniform interval above the limiting minimum](Completion.md#9-a-uniform-product-interval). The earlier [one-column argument](../ternary-count/Count.md) required a separation condition to get an allowance proportional to height. That restriction is removed.

The second proof increases the outer degree by one and lowers the inner degree by several units at a time. Measuring the distance through row $a$ removes a cost $r(b-a)$ that appeared in the [previous even estimate](../ternary-deviations/Deviation.md) and the [previous exterior estimate](../ternary-edge/Edge.md). In [one example](Steps.md#7-a-growing-gap-for-both-parities) this removed cost grows faster than $a$. A [second product criterion](Steps.md#1-results) uses $a-d_r$ for odd $r$ with a stated restriction on $r$ or $d_r$.

## Reproduction

Use Python 3.10 or later with assertions enabled. The tests use the standard library and sibling files for [marked choices](../ternary-extras/characters.py), [exterior tests](../ternary-exterior/check.py), [mixed characters](../ternary-deviations/exact.py), [cycle traces](../common-roots/full.py) and [partitions](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in profiles schur fibres unmarked triangles steps
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Recorded scope |
|---|---|
| [Marked groups](profiles.py) | [700 one-column steps and 266 odd pairs at base three](profiles.txt) against ordinary cycle traces, separating the marked and unmarked changes of cap |
| [Schur multiplicities](schur.py) | [1,151 comparisons](schur.txt) with tensor powers and 1,016 checks of extending the deficit partition |
| [Counting completions](fibres.py) | [269,568 ordered choices](fibres.txt) in a six-pair model, checking reverse counts and the exact assigned mass |
| [Unmarked coefficients](unmarked.py) | [3,508 dominant coefficients](unmarked.txt) tested for nonnegativity, including 627 empty multisets, with lattice cost checks at six slopes |
| [Triangles](triangles.py) | [Eight exact small comparisons](triangles.txt) and sizes for two asymptotic families |
| [Unequal steps](steps.py) | [534 steps along 375 paths](steps.txt) at both parities, a separate direct evaluation of the finite decrease, and sizes for a family with growing gap |

The checks test selected finite identities and inequalities. The large examples use integer parameters with displayed floating point ratios. No large multiplicities were computed for them.
