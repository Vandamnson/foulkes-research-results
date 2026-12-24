# Short sides below row two in ordinary Foulkes multiplicities

[Draft](Sides.md) · [Large-area proposition](Sides.md#11-the-comparison-at-large-area) · [Ratio](Sides.md#8-the-limiting-multiplicity-ratio) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending. No claim of priority is made.

## Proposed bounds

For $b>a$ and $\lambda=(A,B,\gamma)\vdash ab$, let $h$ be the larger of the longest row and column of $\gamma$, and set $D=|\gamma|$. Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

For each fixed $\delta>0$, the draft gives the ordinary characteristic-zero comparison
$$
                  h\le a/(\log a)^{8+\delta}
                             \quad\Longrightarrow\quad S\le T
$$
for all sufficiently large $a$. In particular the result applies if both sides are at most $a^{1-\epsilon}$ for any fixed $\epsilon>0$. The first two rows and gap have no upper restrictions, and there is no separate bound on $D$. A [second version](Sides.md#1-a-comparison-without-an-area-hypothesis) uses $a^2/B$.

For $R=a^2/B\to\infty$, $R=O((\log a)^2)$ and $b/a\to1$, suppose
$$
      c\log R\le D/a\le C R^K,\qquad
            h(1+D/a)^2=o(a)
$$
for some fixed $c,C,K>0$. The draft then gives eventual $T>S>0$. At fixed positive gap $g=b-a$ the proposed ratio is
$$
                    T/S\sim \max(1,e^{D/a}/R)^g .
$$
At $D/a=\log R+\tau+o(1)$ the limit is $e^{g\max(0,\tau)}$. When this is one, strictness uses the separate [comparison of the gains](Sides.md#7-comparing-the-two-changes). For arbitrary $g=o(a)$ the proposition gives a sum for the log ratio up to $o(g)$.

The proof combines the [earlier small-area result](../fixed-sites/Sites.md), [a character estimate](../fixed-sites/Marks.md) and the [variation bound](../thin-classes/Thin.md). In the large-area calculation, a geometric sum cancels before bounding the degree cap. The argument then compares the fluctuation scale of the fixed-site sum with the count variance from the longer cycles. The onset is unspecified and tails with a side of order $a$ remain outside the uniform side bound. The full conjecture remains open.

## Reproduction

Use Python 3.10 or later with assertions enabled, from this folder. The scripts use the standard library and sibling files [fixed.py](../fixed-sites/fixed.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py) and [cluster.py](../common-roots/cluster.py).

| Test | Recorded output |
| --- | --- |
| [Cancellation](geometric.py) | [160 power-sum polynomial comparisons](geometric.txt), with 7,200 Schur evaluations |
| [Ordinary steps](steps.py) | [446 finite comparisons](steps.txt) using 622 intermediate steps and 2,488 trace comparisons |
| [Unshifted quotient](quotient.py) | [1,216 scalar coefficients](quotient.txt) and 576 fixed-index comparisons |
| [Stationary equations](transition.py) | [28 variance checks and 15 ratio illustrations](transition.txt) in a simplified finite scalar model |
| [Examples](families.py) | [24 square-tail inputs](families.txt) with transition and large-area parameter checks |

These tests overlap and do not establish the limiting estimates. The last two scripts use numerical calculations. They do not evaluate the large ordinary multiplicities.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in geometric steps quotient transition families
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```
