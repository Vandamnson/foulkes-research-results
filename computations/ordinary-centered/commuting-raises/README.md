# Commuting raising operators and growth in the Foulkes comparison

[Nine-page paper](output/pdf/Commuting-raises.pdf) · [Editable proof](Comparison.md) · [Internal review](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Proposed comparison

Take even $a$, let $b=a+q$ for $q=1,2,3$ and pad a partition $\lambda$ of $ab$ of length at most $a$ to $b$ entries. Set $c=a+2$ and record the positive differences from this width on the two sides.

* The deficits, in decreasing order, are $(c,g,h,\beta)$. Assume at least three.
* The excesses are $(v-|\tau|,\tau)$, where $v$ is their total.
* Let $u=|\beta|+|\tau|$. Thus $u$ is the size left over after the first three deficits and first excess.

[Theorem 1](Comparison.md#1-three-gaps-at-even-outer-degree) proposes, for $v\ge10^{48}$ and $u\le10^{-8}v$, the characteristic-zero inequality
$$
              [s_\lambda]h_b[h_a]
             \ \ge\ \exp(v^{3/4}/10000)\,[s_\lambda]h_a[h_b].
$$
This implies strict comparison whenever the source is positive. The threshold is conservative. The result applies eventually when $v$ grows and $u=o(v)$.

**Width increments.** For $q=1,2$ and $g-h\ge2$, Theorem 2 gives the same factor for the differences from the preceding width. Decrease $a,b,c,g$ by two and keep $h,\beta$ and the excesses fixed to form the smaller label. [Section 9](Comparison.md#9-an-example-with-linearly-many-exceptional-rows) constructs an infinite family with linearly many exceptional rows and positive source increment. The unrestricted ordinary conjecture remains open.

## Construction

The [lifting paper](../rank-one-ground/Comparison.md) identifies two restrictions that give the gains as the width increases by two. [Theorem 3](Comparison.md#3-two-commuting-operators) describes the target restriction by two commuting raising operators. One of the equations is the precise condition for extending a polynomial across the divisor where the chosen coordinate is zero.

The [growth argument](Comparison.md#6-independent-variables-on-the-target) keeps the smaller letter representations intact. A frame of three vectors gives quadratically many independent scalar coordinates at each degree, compared with the linear count on the source. Low-degree factors bring the constructed vectors to a common weight and degree. The [final comparison](Comparison.md#8-returning-to-the-ordinary-multiplicities) handles tied rows separately.

## Reproduction

Use Python 3.10 or later with assertions enabled. The scripts use only the standard library. Keep the sibling directories in the repository in place.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in linear checks budget witness
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Evidence |
|---|---|
| [Two operators](linear.py) | [Matrix dimensions](linear.txt) at each stage, including 54 down to three and 51 down to seventeen |
| [Previous formulas](checks.py) | [142 pairs](checks.txt) compared with the first-order and nonlinear operators, 94 width comparisons and two seed multiplicities |
| [Degree budgets](budget.py) | [126,048 labels](budget.txt), 36,000 scalar completions and integer checks at the onset and larger values |
| [Nonvanishing](witness.py) | [Exterior calculation](witness.txt) of the second seed and five direct determinant tests |

The proofs give the general arguments. The finite computations check ingredients. They reuse the [integer reduction](../orthogonal-flags/rotation.py), [first-order](../rank-one-ground/first_order.py) and [rank one](../rank-one-ground/residual.py) calculations, [spin counts](../binary-strings/strings.py), [partitions](../binary-stability/orbits.py) and [mixed characters](../mixed-center/mixed.py). The [PDF builder](reading_copy.py) uses the [earlier template](../sparse-increments/reading_copy.py), ReportLab and TeX Live with newpx.
