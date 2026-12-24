# Counting fixed sites in ordinary Foulkes multiplicities

[Research draft](Sites.md) · [Moving permutations](Marks.md) · [Exact coefficient](Sites.md#3-the-fixed-site-expansion) · [Examples](Sites.md#8-examples-and-limitations) · [Review record](REVIEW.md)

Developed with OpenAI Codex, 23 December 2026. Byline left blank for review. Both arguments and the earlier project results they use await independent mathematical review. There is no formal verification or priority claim.

## What the draft gives

For $b>a$ and $\lambda\vdash ab$, set $D=\sum_{j\ge3}\lambda_j$. For every fixed $C>0$ the draft proposes that there is an $\epsilon_C>0$ such that for all sufficiently large $a$,
$$
 D\le Ca,\qquad \max(\lambda_3,\ell(\lambda))\le
         \frac{\epsilon_C a}{(1+\log\log a)^3}
 \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
The [full statement](Sites.md#1-two-bounds-in-terms-of-the-largest-row-and-column) allows larger $D$ depending on the second row. Its second version uses two diagrams measuring excesses and deficits below three leading rows relative to an even length. Both versions include examples of area asymptotic to $a\sqrt{\log\log a}$ with small enough sides. The constants and thresholds are unspecified.

The earlier [two-box argument](../slot-complex/Slots.md#1-main-result) covers every shape for $D\le(2-\delta)a$ with fixed $\delta>0$. The present draft allows much more area when the longest row and column of the remaining diagram are sufficiently short. The [neighboring-length argument](../ternary-three/Three.md#1-statement) permits longer columns of one-box deviations than the present estimate does. The unrestricted ordinary conjecture remains open.

## Why count fixed sites

For a permutation of the factors let $l$ be its number of fixed points. Keeping $l$ separate gives an explicit $l^D$ in the leading term. A bound for characters on permutations without fixed points controls the other terms even when $D/l$ grows. At a positive even length a new row of deficits gives a gain from the hook formula. At length zero a comparison of two differences retains the count $l$ in the power of the shifted variable. The individual summands can have either sign.

## Reproduction

Use Python 3.10 or later with assertions enabled, from this directory. The calculations use the standard library and sibling files [full.py](../common-roots/full.py), [cluster.py](../common-roots/cluster.py) and [exact.py](../ternary-deviations/exact.py).

| Check | Recorded output |
| --- | --- |
| [Diagonal hooks](classes_check.py) | [10,446 character evaluations](classes_check.txt), with 26,431 terms in the determinants |
| [Distinguished position](recurrence.py) | [219 recurrences](recurrence.txt) in two colors, using 96,883 permutation entries |
| [Signed fixed-site profiles](fixed.py) | [2,056 ordinary evaluations and 485 outer gains](fixed.txt) at zero and positive even bases, with gains only at zero |
| [Cap insertion](marked.py) | [400 rational comparisons](marked.txt) of power sums with direct products in two variables per color |
| [Shift by the first power](shift.py) | [1,342 steps](shift.txt), including 250 finite decreases for grouped changes |
| [Count model](count.py) | [48 rational models](count.txt) testing summation over fixed sites and the second-difference identity |
| [Parameter checks](scales.py) | [Three families](scales.txt) checking the shapes, areas and scale choices |

These checks overlap. The rational models omit the spatial integral. The size checks use high-precision logarithms and integer root bounds, with no large multiplicity evaluation. None of these computations certifies the limiting estimates.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in classes_check recurrence fixed marked shift count scales
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```
