# A uniform increment at odd width

[Proof](Directions.md) · [Contractions](Directions.md#3-clearing-contractions-one-direction-at-a-time) · [Alternating tensors](Directions.md#4-extending-alternating-tensors-to-impose-the-shears) · [Projection](Directions.md#7-injectivity-and-projection-to-the-determinant) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

For a partition $\lambda$ of $ab$ let $M$ count the boxes moved from the rectangle $(b^a)$. In characteristic zero the [proposed comparison](Directions.md#1-a-common-bound-at-both-parities) gives
$$
          [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
uniformly over $1\le a\le b$ in the following ranges.

| Width | Moved boxes | Onset |
|---|---|---|
| Odd | $M\le 1.02b$ | $b\ge\exp(1800)$ |
| Either parity, using the [even estimate](../colored-twos/Labels.md) | $M\le(1+10^{-9})b$ | $b\ge\exp(30000)$ |

The onsets are impractically large. The unrestricted conjecture remains open in this work.

For odd $b$ and $2\le a<b$, a finite criterion is available without the exponential onset. Pad $\lambda$ with zeros to $a$ rows, as longer partitions have zero source. It suffices that
$$
                  b\ge 8\sum_{i<a}|\lambda_i-b-1|+10^4(b-a+1)^6 .
$$
The [earlier odd-width bound](../odd-spread/Spread.md) has a smaller additive cost in the gap but also multiplies the two largest deviations by the gap plus one. The present proof handles even the [example](Directions.md#8-concentration-at-both-ends) with the excess and deficit each concentrated in a single row above the bottom and $M/b\to1.05$. The proof uses shared ground brackets for alternating tensors and a projection estimate on ordered tensors.

## Reproduction

The checks used Python 3.13.5 and SymPy 1.14.0. Run with assertions enabled in this directory.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in matching alternating compression energy bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Scope |
|---|---|
| [Matchings](matching.py) · [output](matching.txt) | Simultaneous shifts under both contraction families at 21 exact samples |
| [Alternation](alternating.py) · [output](alternating.txt) | Two full binary examples and three ternary evaluations, including vanishing choices |
| [Projection](compression.py) · [output](compression.txt) | Seven binary lists, with the character cutoff and an explicit compact average |
| [Energy](energy.py) · [output](energy.txt) | Matrix entries and row sums in dimensions two through five |
| [Bounds](bounds.py) · [output](bounds.txt) | Rational exponential estimates, 170 boundary checks and six growing-gap examples |

The [review](REVIEW.md) records the assumptions and limits of these checks.
