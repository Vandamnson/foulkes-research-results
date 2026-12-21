# Column heights for ordinary Foulkes multiplicities

[Paper](output/pdf/Profile.pdf) · [Text](Profile.md) · [Review record](REVIEW.md)

This research draft proposes a comparison, a limiting ratio and a rule for strict inequality in characteristic zero. Independent mathematical review of the proof and its inputs is pending. There is no numerical onset or formal verification. The unrestricted conjecture remains open here.

Write $b>a$, $\lambda=(ab-B-p,B,\nu)$, $p=|\nu|$ and
$$
          S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

## What changes

The [linear area draft](../linear-area/Area.md#1-results) treats $p\le\epsilon a$ for a small absolute $\epsilon$ at every second row. The [height draft](../cycle-sums/Cycles.md#1-the-comparison) treats height at most a small fraction of $a$ when $B\ge\delta a^2$.

Here [Theorem 1](Profile.md#1-statements) proposes $S\le T$ at **all heights** when $B\ge\delta a^2$, $p\le Ca$ and $\nu_1\le\epsilon a$, for every fixed $C$ and $\delta>0$ and all sufficiently large $a$. The constants may depend on $C,\delta$. In place of the area bound one can assume height at most $(1-\eta)a$ for fixed $\eta>0$, changing the constants. The comparison permits every gap. In particular every fixed bound on the third row is allowed in this second-row range.

For gaps $o(a)$ and third rows $o(a)$, [Theorem 2](Profile.md#1-statements) locates a boundary by the least number of changes needed to make the rows below the first two into an odd-width rectangle, with zeros included. Above the boundary the formula gives the limiting value of $(S/T)^{1/(b-a)}$. Below it both multiplicities vanish. [Theorem 3](Profile.md#11-where-the-inequality-is-strict) uses the actual integer data for strictness and includes two exceptional families.

## Three equal columns

Take $b=a+1$ and $\nu=(3^{3a/4})$ for multiples of four. The proposed first positive difference is at
$$
                    B_\ast=3a/4+\binom{a/4+4}{2}.
$$
For sufficiently large $a$ the difference stays positive through the last possible $B$. The table quotes [integer calculations](rectangles.txt), rounded only in the ratio columns. The [last line](parameters.txt) comes from solving the limiting equations.

| $a$ | First $B$ with $T>S$ | $S/T$ at $B=a^2/4$ | $S/T$ at largest $B$ |
|---:|---:|---:|---:|
| 12 | 30 | 0 | 0.013986 |
| 20 | 51 | 0.006325 | 0.018555 |
| 28 | 76 | 0.010695 | 0.020586 |
| 32 | 90 | 0.012079 | 0.021226 |
| Predicted limit | | 0.021633 | 0.025564 |

At $a=8$ the three-column example falls under the full-rectangle exception in Theorem 3. The gap is zero at $B=22,26$ after a first positive difference at $21$.

## Reproduction

Use Python 3.10 or later with assertions enabled. The calculations use the standard library and the sibling [ordinary weight routines](../sum-bound/characters.py). The optional PDF build uses pdfLaTeX and the [shared header](../sparse-increments/reading_copy.py). Run in this directory in a shell with pipefail.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in transposed edge parameters rectangles
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
python3 -B reading_copy.py
~~~

[Transposed](transposed.py) uses direct weight inversion and the signed character series. [Edge](edge.py) checks identities for the maxima and the width-one pairing. [Parameters](parameters.py) checks the numerical limit equations. [Rectangles](rectangles.py) extracts integer coefficients by specializing the finite transposed product. The review record explains the scope of each test.
