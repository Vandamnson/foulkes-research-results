# One exchange for the Foulkes transfer

[Eight-page paper](output/pdf/Gradient.pdf) · [Proof](Gradient.md) · [Internal review](REVIEW.md) · [Previous paper](../successive-corrections/Successive.md)

Research draft of 20 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and Lean verification are pending. The unrestricted ordinary Foulkes comparison remains open in this work.

## What can be tested by exchanging two letters

Extract one letter from each of $a$ polynomial slots and put those letters in a common slot. Given a candidate output, set aside all but $0,1,\ldots,a-1$ letters of the respective donors by polarization. With the smaller degrees every step can be undone. Test symmetry between the first recovered letter and one letter set aside in its own slot.

* [Theorem 1](Gradient.md#1-the-exchange) characterizes when this single test recognizes the entire image. The condition always holds for equal residual degrees at least $a-1$. The [proof](Gradient.md#2-generating-the-relations-from-one-extra-letter) gives independent directions that pass without lifting whenever the condition fails in two or more letters.
* [Theorem 3](Gradient.md#3-the-ordinary-comparison-at-every-gap) puts both ordinary multiplicities at $(a,a+d)$ on the same domain for every $d\ge1$. One kernel uses the letter test above. The other uses exchange of an entire symmetric factor. The required rank comparison on every irreducible multiplicity space remains open.
* [Corollary 4](Gradient.md#4-using-only-the-part-missed-by-the-square) shows that a nonzero tensor in the first kernel supported on the canonical square kernel must use at least $d+3$ independent square coefficients. It also controls all the intermediate splittings. At order five an additional calculation proves injectivity on a particular eight-dimensional space of square coefficients at every gap.
* [Proposition 5](Gradient.md#5-what-the-gradient-equations-can-detect) treats a different test using simultaneous gradient equations. It works under the degree condition for two or three donors. For each larger number of donors there is an unequal-degree counterexample in two letters. The equal-degree gradient question for general $a$ remains open.

## Reproduction

Keep the neighboring folders in the checkout. Use Python 3.10 or later with assertions enabled and NumPy installed. The tests use the shared [inverse](../exterior-transfer/reverse.py), [rational elimination](../square-correction/eliminate.py) and [square computation](../tangent-transfer/square.py), which imports [highest vector routines](../averaged-pairs/flags.py) and [character routines](../sum-bound/characters.py). Run here in Bash or Zsh.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in gradient three staircase orders singular
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Program | Record | Scope |
| --- | --- | --- |
| [Gradient](gradient.py) | [Output](gradient.txt) | Integer preimages and a separating functional for four donors |
| [Two and three donors](three.py) | [Output](three.txt) | Rational ranks of every equation at the two starting weights |
| [Exchange](staircase.py) | [Output](staircase.txt) | Direct extraction and inversion, then seven comparisons of weight dimensions |
| [Donor orders](orders.py) | [Output](orders.txt) | Balanced weights modulo 10009 and seven rational calculations over all binary weights |
| [Square string](singular.py) | [Output](singular.txt) | Exact nonvanishing on all six highest lines in a 448-dimensional space at order five |

The [PDF builder](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py). Run it with Python, ReportLab and TeX Live to rebuild the paper. The PDF hash can depend on the installation.
