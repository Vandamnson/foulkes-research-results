# Two receivers in the Foulkes transfer

[Nine-page paper](output/pdf/Binary.pdf) · [Proof](Binary.md) · [Internal review](REVIEW.md) · [Previous paper](../gradient-lift/Gradient.md)

Research draft of 20 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and Lean verification are pending. The unrestricted ordinary conjecture remains open in this work.

## The argument

A degree-$a$ equation $P$ of split degree-$b$ forms gives an extracted polynomial $P(uG)$, with $u$ linear and $G$ of degree $b-1$. Fix two letters. In the variable $u$ discard all monomials using just those letters.

* [Theorem 1](Binary.md#1-what-the-extracted-factor-remembers) says this projection is injective on the canonical kernel whenever $2\le a\le b$. It remains injective on each successive quotient by order of vanishing. The [first derivative](Binary.md#3-detecting-the-first-derivative) uses a repeated binary projection. The [induction](Binary.md#4-two-receivers-detect-every-higher-derivative) uses two independent receiver directions to detect the largest remaining degree.
* [Order of vanishing](Binary.md#5-cost-of-vanishing-on-split-forms) gives an inequality on every type. At order $r$ at least $b-a+3r$ boxes must lie below the first two rows. For instance, vanishing of all first derivatives on split forms costs at least $b-a+6$ boxes.
* [The ordinary comparison](Binary.md#6-the-ordinary-comparison-and-the-square-kernel) excludes simultaneous cancellation on the square coefficients killed by all raises from later letters into the first two. This includes every highest vector and their orbits under the two diagonal blocks. Combining the projection with the [tangent result](../tangent-transfer/Tangent.md#2-one-multiplication) and the [rank argument](../gradient-lift/Gradient.md#4-using-only-the-part-missed-by-the-square) raises the minimum number of independent square coefficients to $d+4$ at gap $d=b-a\ge1$. The multiplicity bound (20) retains only horizontal strips using at least one box below row two.
* [Sharpness](Binary.md#7-sharpness-of-the-degree-threshold) gives an explicit failure of projected injectivity at $a=b+1$ for every $b\ge2$. [Theorem 3](Binary.md#8-the-exact-ordinary-difference-with-two-boxes-below-row-two) uses these equations in the reverse direction. It gives the exact ordinary multiplicity difference with two boxes below row two and proves generation of the weight-two equations by those in the adjacent degree.

The first derivative argument builds on the separate project note *Canonical injectivity from projection to a binary plane* of 11 December 2026. The paper supplies the argument in full and identifies the weaker derivative hypothesis it uses. The universal rank comparison from the previous paper is still missing.

## Reproduction

Keep the neighboring folders. Run here in Bash or Zsh with Python 3.10 or later, assertions enabled and NumPy installed. All matrix ranks are computed by exact arithmetic over the rationals or a stated finite field.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in spaces receivers square_jets wronskian difference
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Program | Record | Scope |
| --- | --- | --- |
| [Spaces](spaces.py) | [Output](spaces.txt) | All weights in ten small polynomial spaces, then three adjacent examples outside the theorem |
| [Receivers](receivers.py) | [Output](receivers.txt) | Rational tests of the degree bound and the leading coefficient with two receivers |
| [Square derivatives](square_jets.py) | [Output](square_jets.txt) | Exact first derivatives on the genuine order-five square kernel |
| [Wronskian equations](wronskian.py) | [Output](wronskian.txt) | Determinant generators, extraction, powers and multiplication by binary coordinates |
| [Difference](difference.py) | [Output](difference.txt) | Exterior resolution, two direct weight counts and 343 independent Schur differences |

The scripts use the earlier [square](../tangent-transfer/square.py), [highest vectors](../averaged-pairs/flags.py), [characters](../sum-bound/characters.py), [monomials and modular rank](../gradient-lift/staircase.py), [rational rank](../gradient-lift/three.py), [binary routines](../gradient-lift/gradient.py), [elimination](../square-correction/eliminate.py) and [polynomial operations](../exterior-transfer/reverse.py). Run the [PDF builder](reading_copy.py) with Python, ReportLab and TeX Live to rebuild the paper using the [shared header](../sparse-increments/reading_copy.py). The PDF hash can vary with the installation.
