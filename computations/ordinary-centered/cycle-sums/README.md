# Degree and height bounds for ordinary Foulkes multiplicities

[Degree note](output/pdf/Degrees.pdf) · [Height paper](output/pdf/Cycles.pdf) · [Internal review](REVIEW.md)

These are proposed results in characteristic zero, pending independent review of the arguments and their dependencies. No Lean verification is claimed. The full ordinary conjecture remains open in this work.

Use $1\le a<b$, $\lambda\vdash ab$, $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$. A counterexample means $S>T$. The thresholds below are asymptotic and have no numerical value supplied here.

## What the two arguments give

| Assumptions for sufficiently large $a$ | Proposed conclusion |
|---|---|
| $b\ge C a^{3/2}$ for an absolute constant $C$ | $S\le T$ for **every** partition, by the [two-page note](Degrees.md#1-a-bound-with-no-condition-on-the-partition) |
| $b>a$ and $ab-\lambda_1\ge\delta a^2$ for a fixed $\delta>0$ | $S\le T$ up to height $\epsilon_\delta a$ for some $\epsilon_\delta>0$, by [Theorem 1](Cycles.md#1-the-comparison) and the [last paragraph](Cycles.md#11-a-positive-limiting-relative-gap) |
| $b=a+g$ with fixed $g\ge1$, two leading rows of order $a^2$, and a growing lower diagram as in [Theorem 2](Cycles.md#1-the-comparison) | An explicit limit below one for $S/T$ in (2), including equal leading lengths |

The [degree deduction](Degrees.md) combines [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) with [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds). It does not require the new height paper. At $b$ comparable to $a^{3/2}$, the [further deduction](Degrees.md#2-what-could-happen-at-this-scale) uses two additional arguments. A counterexample at this scale would have both $\lambda_2,\lambda_3$ comparable to $a^{3/2}$ and a linear number of boxes after every fixed block containing the first three rows.

The [height paper](Cycles.md) starts from the [linear deviation theorem](../thin-classes/Thin.md#1-the-comparison). Its new step allows order $a$ boxes distributed among a growing number of lower rows. The [recurrence](Cycles.md#4-the-recurrence-at-a-distinguished-letter) controls sums of marked permutations. The [limit equations](Cycles.md#5-limits-of-marked-cycles) identify the missing radii. The [exact integral](Cycles.md#6-an-exact-coefficient-integral) uses the inverse moments of a gamma distribution to cancel the falling factorials. The [relative coefficient formula](Cycles.md#9-relative-inversion-including-ties) permits division at equal lengths.

For example, take $b=a+1$ and $\lfloor\sqrt a\rfloor$ rows of length $\lfloor C\sqrt a\rfloor$ below the two leading rows. Divide the remaining boxes evenly between the two leading rows up to rounding. When $C=1$, the [limiting equations](Cycles.md#2-the-limiting-parameters) predict a limit of approximately $0.729721337$ for $S/T$. The numbers in [the table](stationary.txt) are evaluations of the limit formula.

## Reproduction

Use Python 3.10 or later with assertions enabled. Keep the sibling directories. The scripts use the standard library, the earlier [class routines](../absolute-rows/classes.py), [ordinary multiplicities](../absolute-rows/coefficients.py) and [character routines](../sum-bound/characters.py). The optional PDF build also uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in recurrence integral marked coupled crossing stationary
do
  python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

| Check | Recorded result |
|---|---|
| [Distinguished letter](recurrence.py) | [90 recurrences in the group algebra](recurrence.txt) |
| [Inverse moments](integral.py) | [1,064 exact multiplicities, including 121 leading ties](integral.txt) |
| [Marked cycles](marked.py) | [198 hook specializations and log derivatives, 360 deletions and one-row data](marked.txt) |
| [Coupled equations](coupled.py) | [160 exact coefficients and two nonlinear examples through scale 6,400](coupled.txt) |
| [Crossing factors](crossing.py) | [3,054 vertical strip bounds and a determinant at repeated lengths](crossing.txt) |
| [Stationary parameters](stationary.py) | [60 choices of where to separate the rows, 15 equalities and 45 strict inequalities](stationary.txt) |

Floating point output may vary slightly across platforms. The checks concern identities and numerical diagnostics in the height argument. They cannot certify the asymptotic estimates in either paper.
