# Growing leading rank in ordinary Foulkes multiplicities

[Comparison](Interval.md) · [Row and column factors](Roots.md) · [Exact multiplicities](Shell.md) · [One possible row count](Frontier.md) · [Second-row interval](Window.md) · [Internal review](REVIEW.md)

Research drafts of 24 December 2026, developed with OpenAI Codex. Byline left blank for review. Independent mathematical review and formal verification are pending, including for the earlier project inputs. No claim of priority is intended.

## What the comparison gives

For $\lambda\vdash ab$ in characteristic zero put
$$
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Write $L$ for the height and $d_\square=\max\{i:\lambda_i\ge i\}$ for the side of the Durfee square. Fix any $C_0,\eta>0$. [Theorem 1](Interval.md#1-height-bounds-and-a-test-at-every-height) proposes $S\le T$ for all sufficiently large $a$ and all $b\ge a$ when
$$
                   d_\square\le a^{1/(4\cdot10^{19})}
$$
and **at least one** of the following holds.

* $L\le C_0 a/(\log a)^{2/3}$.
* $\lambda_3\le C_0 a$ and $L\le C_0 a/(\log a)^\eta$.
* $\lambda_{\lceil2\log\log a\rceil}\ge a$.

The Durfee exponent is extremely small. This test would require $\log a\ge 4\cdot10^{19}\log 2$ even to allow side two. The onset is unknown. The result concerns ordinary coefficients, and the unrestricted conjecture remains open.

[Theorem 2](Interval.md#11-a-test-by-distinct-monomials) more generally permits a growing number of unrestricted rows above a growing interval of lengths, with a separate condition at odd widths. At fixed leading rank the [preceding power-width theorem](../power-interval/README.md) needs no such condition. The proofs handle different ranges. See [the examples](Interval.md#7-examples-and-the-remaining-boundary). The [earlier project history](../four-slot-transfer/README.md) concerns an adjacent comparison at two full columns.

## Where a failure could remain

* [One possible index](Frontier.md#1-statement). For example, fix $0<\gamma<1$ and take lower rows $(B,\lfloor\gamma a\rfloor^m,1^{H-2-m})$. At large $a$, for each $B,H$ with $H\le a$, only the first $m$ passing a finite linear feasibility test can admit a failure, even over all gaps $b-a$. The statement assumes $B\ge\lfloor\gamma a\rfloor$ when the repeated rows occur. The proof also covers [unequal prescribed rows](Frontier.md#1-statement) under the stated hypotheses.
* [Logarithmic density](Frontier.md#5-a-logarithmic-density-conclusion). Set $B=\lfloor a^2/(\log a)^2\rfloor$ and $H=\lfloor ha\rfloor$ with $0<h,\gamma\le1$ fixed. The draft gives $S\le T$ simultaneously for all $m,b$ in this family outside a set of $a$ of logarithmic density zero.
* [One interval of second parts](Window.md#1-statement). At fixed $a$ and fixed rows from the third down, for $k\le(\log a)^{1/5}$ and under the width and area conditions there, all possible failures across $b\ge a$ must have $\lambda_2$ in a specified interval with endpoint ratio tending to one.

## An exact finite calculation

[The last price level](Shell.md) is independent of the stationary argument. Once the height $H$ and rows three onward are fixed, a linear program gives a threshold $B_{\rm start}$. Both multiplicities vanish below it. They are equal throughout [the next interval](Shell.md#31-a-finite-interval-in-the-second-row) of length $a-H+1$ on legal labels with $b>a\ge H$. The difference at the right endpoint is also explicit.

For example let $m\ge8$, $H=\binom{m+1}2+3$, $F=\binom{m+1}3$, and fix the lower rows
$$
                      (F+2m,F+m+2,1^{H-3}).
$$
For all $b\ge a\ge H$ the [common multiplicity](Shell.md#4-equal-multiplicities-growing-without-bound) counts $2i+3j=m-2$ in nonnegative integers. Increasing the second row by $m-2$ and taking $a=H+m-3$ gives the [difference](Shell.md#41-a-quadratic-gap-at-the-next-threshold) $T-S=\#\{(i,j)\in\mathbb Z_{\ge0}^2:2i+3j\le m-2\}$ for every $b>a$. In both cases choose the first row to make the size $ab$.

## Reproduction

Run the following in this directory on Python 3.10 or newer with assertions enabled. All computations use the standard library. Retain the sibling routines [boolean.py](../power-interval/boolean.py), [operators_check.py](../mixed-deletions/operators_check.py), [curvature.py](../power-interval/curvature.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py) and [cluster.py](../common-roots/cluster.py).

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in cut prices phases overlap falling powers shell levels staircase packing thinning transition window plateau
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

| Check | Record and scope |
| --- | --- |
| [Simultaneous cutoff](cut.py) | [360 inputs](cut.txt) including 162 with both dimensions of the excess above half the cutoff |
| [Real prices](prices.py) | [19,081 geometric bounds and 210 scalar moments](prices.txt) |
| [Phase test](phases.py) | [Exact matrix bounds](phases.txt) through dimension 40 and a counting diagnostic with 1,024 later axes |
| [Overlapping supports](overlap.py) | [Four group algebra identities](overlap.txt) with controls removing each correction |
| [Truncated transform](falling.py) | [15 full and 57 low-degree identities](falling.txt) plus hook evaluations with both types of factors |
| [Powers](powers.py) | [37 arithmetic comparisons](powers.txt) and the exponents for the two regimes |
| [Last level](shell.py) | [1,162 distinct ordinary calculations](shell.txt) including tests at the equality cutoff and at the first possible difference |
| [Three choices](levels.py) | [The two explicit families](levels.txt) for $8\le m\le160$ |
| [Growing rank example](staircase.py) | [Direct enumeration and price certificates](staircase.txt) |
| [First feasible index](packing.py) | [405 optima and 478 ordinary pairs](packing.txt) |
| [Independent retention of units](thinning.py) | [Exact mass and moment checks](thinning.txt) with a probability identity through dimension 256 |
| [Repeated rows](transition.py) | [900 two-sided estimates](transition.txt) and the explicit cutoff through $m=1000$ |
| [Second-row center](window.py) | [528 finite comparisons](window.txt) and four examples with unequal prices |
| [Finite equality interval](plateau.py) | [112 thresholds](plateau.txt), with ordinary pairs below, within and at the right endpoint |

These computations test specific formulas, inequalities and constructions. They do not establish the asymptotic estimates or verify all the preceding proofs.
