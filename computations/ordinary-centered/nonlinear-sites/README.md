# Nonlinear sites in the ordinary Foulkes comparison

[Eight-page paper](output/pdf/Nonlinear-sites.pdf) · [Editable proof](Comparison.md) · [Internal review](REVIEW.md)

19 December 2026. Research draft developed with OpenAI Codex. Byline left blank for review. Independent mathematical review and Lean verification are pending. The unrestricted ordinary conjecture remains open in this work.

## What changes

In the [preceding note](../linear-limit/Obstruction.md), the target summands with all low sites linear can be too small by an unbounded factor. A site here is one vector argument. Low sites have degree at most $c$, and a nonlinear site has degree at least two.

[Theorem 1](Comparison.md#2-the-exact-number-of-nonlinear-sites-for-the-obstructed-family) keeps the high multiset fixed and uses nonlinear low sites. At each input of the preceding obstruction, $n$ is the number of ordinary high sites and $q$ the initial linear degree. The least possible number of nonlinear low sites in the positive-site quotient is

$$
                        r=\left\lceil\frac{n+q}{c-1}\right\rceil .
$$

That many suffice. With $r+1$ alone, the target contains at least $a^{100}$ copies of the selected input terms together. This comparison concerns the part $X_d$ of the cap increment from the earlier note. The other parts still matter.

[Theorem 2](Comparison.md#3-a-comparison-for-arbitrary-lists-with-few-nonlinear-sites) treats arbitrary height. The construction shifts existing degrees, uses a consecutive interval for new degrees, and varies their multiplicities. Each group of equal degree $v$ receives a single symmetric power of degree $v$ times the group size. This preserves symmetry and gives enough choices to cover overlaps.

[Theorem 3](Comparison.md#6-a-reduction-for-the-full-comparison) gives a reduction under $d=ab-\lambda_1\le10^{-34}a^2$, $\lambda_2>a$ and $\lambda_3\ge a/1000$. In the comparison of the gain $K_i$ from a new site with the cost $C_i$ of raising the degree cap, the draft gives

$$
                      K_i-C_i\ge\frac{K_i}{3a^{40}}-D_i .
$$

The term $D_i$ measures a projection of the actual cap image onto leading supports with more than $\lfloor\lfloor a/10^8\rfloor/10000\rfloor$ nonlinear sites. A sufficient bound on that term remains to be found. The constants are conservative.

## Reproduction

Keep the sibling folders from this repository in place. Use Bash or Zsh and Python 3.10 or later with assertions enabled. All four calculations use the standard library. The exact elimination in the last test takes the longest.

~~~sh
set -e
set -o pipefail
for script in minimum construction bounds support
do
    python3 -B "$script.py" | diff -u "$script.txt" -
done
shasum -a 256 -c SHA256SUMS
~~~

| Program and record | Scope |
| --- | --- |
| [minimum.py](minimum.py) · [output](minimum.txt) | Binary character comparison at the minimum and the next site count, plus large integer endpoint checks |
| [construction.py](construction.py) · [output](construction.txt) | Exact profiles, dominance, cutoff shifts, repeated degrees, prescribed excess and reverse reconstruction |
| [bounds.py](bounds.py) · [output](bounds.txt) | Arithmetic of the count, the gain and the final reduction |
| [support.py](support.py) · [output](support.txt) | Actual marked images, support filtration and the zero-linear-bracket restriction by integer elimination |

The [reading copy script](reading_copy.py) uses TeX Live with New PX and imports the [earlier preamble](../sparse-increments/reading_copy.py), which requires ReportLab. Run <code>python3 -B reading_copy.py</code> to rebuild the PDF. A different TeX installation may change its hash.
