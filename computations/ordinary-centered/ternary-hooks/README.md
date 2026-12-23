# An arbitrary hook below the second row

[Draft](Hook.md) · [Exact identities](Hook.md#21-the-coefficient-identities) · [Comparison formula](Hook.md#8-a-positive-average-of-gaussian-values) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

For every sufficiently large $a$, every $b>a$, and every partition $\lambda$ of $ab$ with $\lambda_4\le1$, the proposed result is
$$
                       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
In particular the third row and the number of ones after it may vary together, without a restriction on the gap. There is no numerical onset. The unrestricted conjecture remains open.

The [earlier hook calculation](../binary-asymptotics/Hooks.md) concerns a third row of two. The [first column allowance](../tail-prefix/Prefix.md) permits $q-1\le(2-\epsilon)a$ for $q=\lambda_3$ in the present family. The [exterior boundary argument](../ternary-edge/Edge.md) handles arbitrary $q$ under a restriction on $b-\ell(\lambda)$. Here we condition on the exact number of missing rows, including when it exceeds the number of present rows. This yields a comparison of two increments in the range left by the previous estimates.

## Argument

1. One column of deficits converts the [mixed character](../mixed-center/Mixed.md) into a product for distinct choices and a product for multisets. The extra outer degree excludes the unit letter from the second product. The cap loss involves only added diagonals.
2. The changes of inner degree can be grouped to keep $c-k$ large, where $c$ denotes the new inner degree and $k$ the new number of missing rows. This controls the loss even when $b-a$ exceeds the height.
3. The multiset with fixed size has a direct variance bound from log concavity. After checking the crossings, a Gaussian estimate for the distinct choices yields the positive average in (22). The proof requires no normal limit for the multiset.

[Section 1.2](Hook.md#12-deduction-of-theorem-1) lists the earlier asymptotic inputs. [Proposition 2](Hook.md#11-a-strict-comparison-on-sequences) gives a separate strict comparison and specifies the additional cost condition at the limiting product. Equality can occur there without it.

## Reproduction

Use Python 3.10 or later with assertions enabled. The scripts require the standard library and sibling files. Keep the [column calculation](../ternary-edge/family.py), [finite test utilities](../ternary-edge/finite.py), [exterior utilities](../ternary-exterior/check.py), [mixed utilities](../ternary-deviations/exact.py), [ordinary cycle traces](../common-roots/full.py) and [partition routines](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in steps grouped multisets saddle
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Recorded scope |
|---|---|
| [Steps](steps.py) | [2,088 individual comparisons](steps.txt) against ordinary trace calculations. The 3,753 additional identities use a reversed Laurent expansion at one, two or all three poles. |
| [Grouped changes](grouped.py) | [24,024 gap splittings](grouped.txt) and ten complete examples with separate gains, changes and final increments. |
| [Multisets](multisets.py) | [40 exact probability laws](multisets.txt), 1,060 covariance comparisons, 160 signed projections and 336 checks of cap bounds. |
| [Radii](saddle.py) | [Nine numerical stationary points](saddle.txt), differentiated moments, angular crossing counts and normalized finite gains. A separate minimum-cost case has no finite stationary point. |

The preliminary estimates are asymptotic. At small parameters a single grouped change can be negative even though the total comparison holds. The checks test exact identities and illustrate the estimates. They cannot establish the uniform asymptotic theorem.
