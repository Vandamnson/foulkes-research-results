# Missing rows and extra boxes in the ordinary Foulkes comparison

[Draft](Count.md) · [Statement](Count.md#1-a-bound-independent-of-the-number-of-missing-rows) · [Count estimate](Count.md#53-an-integral-with-a-vanishing-factor) · [Positive average](Count.md#63-positivity) · [Examples](Count.md#8-a-family-beyond-the-square-root) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

For $b>a$, $\lambda\vdash ab$ and $m=\sum_{i\ge4}(\lambda_i-1)_+$, the draft proposes
$$
       m\le\epsilon\frac{a}{(\log a)^5}
       \quad\Longrightarrow\quad
                    [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
for some absolute $\epsilon>0$ and all sufficiently large $a$. Only boxes below the third row and to the right of column one count. The first three rows, the height and the gap are unrestricted. The draft also gives a larger allowance away from the product $\lambda_2\lambda_3/\ell(\lambda)^3=2/9$. There is no evaluated cutoff or constant. The full conjecture remains open.

| Earlier argument | Quantity bounded | Scale up to a constant |
|---|---|---|
| [Exterior boundary](../ternary-edge/Edge.md) at base one, simple version | $m+b-\ell(\lambda)$ | $a/(\log a)^5$ |
| [Growing deviations](../ternary-extras/Extras.md) | $m$ | $\max\{\sqrt{\ell(\lambda)},\sqrt a/(\log a)^{1/3}\}$ |
| [Present draft](Count.md), simple version | $m$ | $a/(\log a)^5$ |

The proof chooses the multiset count radius using the full coefficient of the extra boxes. The shift in count can then be rounded to an integer. A weighted integral bound controls the rounding error even when the cheapest letter accounts for almost all count variance. The [boundary example](Count.md#81-an-example-at-the-critical-product) also uses a finite estimate for the minimum cost of the extra boxes.

## Reproduction

Use Python 3.10 or later with assertions enabled. The five checks use the standard library and sibling files for [mixed coefficients](../ternary-extras/characters.py), [power sums](../ternary-extras/estimates.py), [exterior utilities](../ternary-exterior/check.py), [the mixed formula](../ternary-deviations/exact.py), [ordinary traces](../common-roots/full.py) and [partitions](../common-roots/cluster.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in shift condition marker integrals examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Recorded scope |
|---|---|
| [Shifted coefficient](shift.py) | [2,293 exact steps](shift.txt) with cap changes of two and three compared with ordinary cycle traces. Of 89 negative requested exponents after shifting, three give positive gain. |
| [Conditioned exponents](condition.py) | [40 rational laws](condition.txt) with 1,644 neighboring mean comparisons and 320 tests at central sizes. |
| [Marked coefficient](marker.py) | [88 exact product comparisons](marker.txt) for both a value and a derivative, plus real sign, scale and cap tests at 144 parameter and shape choices. |
| [Count angle](integrals.py) | [18 numerical integrals](integrals.txt), each sampled at 4,096 points, against direct extraction. The estimated integral and the approximation with the rounded shift have separate errors. |
| [Example families](examples.py) | [15 parameter sets](examples.txt) using integer sizes, with ratios displayed in floating point. No multiplicities are computed at those sizes. |

The tests verify finite identities and illustrate estimates. They cannot certify the uniform asymptotic argument or its earlier project inputs.
