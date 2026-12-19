# Veronese transfers and the ordinary Foulkes comparison

[Eight-page paper](output/pdf/Veronese-transfer.pdf) · [Editable proof](Comparison.md) · [Review record](REVIEW.md)

Research draft, 19 December 2026. Developed with OpenAI Codex. Byline left blank for review. Independent mathematical review and Lean verification are pending.

## A transfer with an exact threshold

For $V_t=\operatorname{Sym}^t V$, the operator $A_t$ takes $t$ letters from a donor monomial and puts them in one new bracket, summing over all choices. Brackets of equal degree are symmetric, including those present before the transfer. For $\dim V\ge2$, [Theorem 1](Comparison.md#1-inserting-sites-of-equal-degree) gives
$$
 A_t^z:V_{r+tz}\otimes\operatorname{Sym}^b V_t
       \longrightarrow V_r\otimes\operatorname{Sym}^{b+z}V_t
 \quad\text{injective}\quad\Longleftrightarrow\quad r\ge b
$$
for every $t,z\ge1$. At $t=1$ this recovers the usual lowering operator. For general $t$ the proof takes place over projective space, using the kernel bundle of evaluation of forms of degree $t$.

[Theorem 2](Comparison.md#2-a-scalar-matrix-controls-the-vector-maps) gives the kernel and image for a matrix of transfers in a range of donor degrees. On the entire representation the injectivity test in that range reduces to scalar linear algebra. The range improves on individual Schur types.

[Theorem 3](Comparison.md#4-relations-that-survive-simultaneous-translation) takes two polynomials in the operators that preserve the positive-site translation equations. A family of inputs with consecutive numbers of sites maps to one common target. All its relations come from the adjacent pairs, each with a uniquely determined coefficient. For the simplest pair that coefficient has a donor six degrees larger.

## What reaches the ordinary conjecture

[Section 5](Comparison.md#5-application-to-the-ordinary-increments) identifies both the selected cost and the selected gain inside the actual multiplicity increments. [Theorem 4](Comparison.md#6-separating-the-inputs-by-degree) changes the transfer to distinguish inputs by the largest degree used. [Section 7](Comparison.md#7-growing-families-and-a-rank-check) gives families at $b=a+1$ with arbitrarily many consecutive inputs, growing height and quadratic area below the first row. In one family every neighboring pair contributes a relation for the first map. The new map embeds all the selected inputs into the same target.

The results concern particular groups of summands. The unrestricted comparison requires a way to combine these groups, cover relations outside the separation range and handle degrees outside the lifting range. See also the separate [nonlinear-site construction](../nonlinear-sites/README.md).

## Reproduction

Run in this directory with Python 3.10 or later and assertions enabled. The five checks use the standard library and the repository's [bracket routines](../polarized-quotient/singleton.py). The relation calculation takes the most time.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in powers matrix relations separation increments
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Scope |
|---|---|
| [Powers](powers.txt) | 228 maps in two, three and four letters, including both sides of the sharp threshold |
| [Matrices](matrix.txt) | 200 matrices, 1,150 weight-space ranks, including 350 checks using the smaller bound |
| [Relations](relations.txt) | 26 centered polynomials, 78 commutator checks, direct elimination in the joint kernels |
| [Separation](separation.txt) | Both transfer maps compared on 360 scalar inputs and two joint highest-weight spaces |
| [Increments](increments.txt) | Two whole three-letter plethysm comparisons, ten selected transfers and 2,006 checks of the growing family parameters |

The optional reading copy uses TeX Live with the newpx fonts, ReportLab and the [earlier manuscript template](../sparse-increments/reading_copy.py). It can be rebuilt with Python by running the script [reading_copy.py](reading_copy.py).
