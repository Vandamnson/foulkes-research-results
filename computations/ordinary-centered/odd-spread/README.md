# Odd widths and the largest deviations

[Proof](Spread.md) · [Denominators](Spread.md#3-one-factor-per-column-of-a-diagram) · [Projection](Spread.md#4-projecting-the-product-after-normalization) · [Positive family](Spread.md#7-a-positive-family-with-a-growing-gap) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

For $\lambda\vdash ab$ of length at most $a$, append zeros to $a$ rows. Suppose $2\le a<b$ with $b$ odd. Set
$$
 d=b-a+1,\qquad
 w=\sum_{i<a}|\lambda_i-(b+1)|,\qquad
 L=(\lambda_1-b-1)_++(b+1-\lambda_{a-1})_+ .
$$
The [proposed sufficient condition](Spread.md#1-statement) for the ordinary comparison $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ is
$$
                         b\ge32(w+dL)+64d\log b+d(d-1).
$$
The [previous estimate](../repeated-parts/Window.md#9-applying-the-width-estimate-for-odd-b) used $38dw+d(d-1)$. The change helps when the total deviation is spread over many rows. In the example, $b=2^q+1$ for growing odd $q=b-a$ and the number of boxes moved from $(b^a)$ is $b+\lfloor b/160\rfloor$.

Together with the [even-width construction](../colored-twos/Labels.md), this gives a restriction on any counterexample with $M\le(1+10^{-9})b$ moved boxes and $b\ge\exp(30000)$. Such a counterexample would have odd width, gap between $10^4$ and $2\exp(280)\log b$, bottom row below $13q$, and $L>b/(64d)$. These large thresholds are not practical cutoffs. The unrestricted comparison remains open in this work.

## Reproduction

The tests used Python 3.13.5 and SymPy 1.14.0. Run in this directory with assertions enabled.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in minors translation compression estimates
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
```

| Check | What is tested |
|---|---|
| [Graph minors](minors.py) · [log](minors.txt) | Two matrix inversions, central translation, and a failure for a sum of wedges |
| [Bracket normalization](translation.py) · [log](translation.txt) | Ordered actions on 108 coordinates and a cleared product of two squared determinants |
| [Projection](compression.py) · [log](compression.txt) | The ground and tensor formulas for the compression, with four exact rank tests |
| [Estimates](estimates.py) · [log](estimates.txt) | Moments with large exponents and sufficient inequalities for the example |

See the [review](REVIEW.md) for the scope of the calculations.
