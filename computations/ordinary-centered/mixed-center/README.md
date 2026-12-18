# Mixed shapes and the ordinary Foulkes comparison

Byline-free research drafts, 14 December 2026. Developed with OpenAI Codex. The proofs await independent mathematical review. No priority claim, publication or formal verification is implied.

**Start with [Comparison](Comparison.md).** Take $b=a+q$, $q\ge1$, and a shape of area $ab$ padded to $a$ rows
\[
  \lambda=(c+\alpha_1,\ldots,c+\alpha_r,\ c^{a-r-s},
                                      \ c-\beta_s,\ldots,c-\beta_1).
\]
There are $r$ long rows, a constant middle, and $s$ short rows, possibly zero. Their deficits $\beta_j$ may be arbitrary integers from zero to $c$ in decreasing order. Put $d=a-c$,
\[
     y_i=\alpha_i-|\alpha|/r+(r+1-2i)/2,\qquad
                 V_T=\frac{bd(d+r)}{r(r+1)}.
\]
Assume $3\le r\le a^{1/100}$, $\|y\|^2\le V_T\log a/100$ and fix $\delta>0$. Write
$S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

For sufficiently large $a$ the proposed conclusion is $T\ge a^{q/2} S>0$ in the following ranges. Fixed values of $q,s$ satisfy the last column eventually.

| Long rows | Sufficient lower bound on $d$ | Allowed total $s+q$ |
|---|---|---|
| $r=3$ | $\delta a$ | at most $(\log\log a)/10$ |
| $r\ge4$ | $\delta a$ | $o(\sqrt{\log a})$ |
| $r=4$ | $\delta a^{2/3}$ | at most $(\log\log a)/10$ |
| $r\ge5$ | $\delta a^{3/5}$ | $o(\sqrt{\log a})$ |

The growing ranges refer to sequences satisfying the stated bounds. See [Growing](Growing.md) and [Base](Base.md). The onset is implicit. The last section of Comparison gives an example with $r=\lfloor\sqrt{\log a}\rfloor$, $c=\lfloor a/2\rfloor$, $b=a+1$, outside the preceding row and variation conditions. Neither a constant block in all shapes nor centrality of the long rows follows from the conjecture's hypotheses. The general comparison remains unresolved here.

## Proof guide

1. [Mixed](Mixed.md) proves a two-alphabet character identity by Weyl alternants and ordinary Cauchy. The twist by $\det^c$ chooses between a symmetric and an exterior power, and a polynomial removes contractions. Both parts of the formula affect finite examples.
2. [Extraction](Extraction.md) estimates normalized Schur extraction against $\prod_i(1-y_i)^{-N}$ by evaluation at an explicit real point. Divided differences after Jacobi–Trudi avoid a spacing condition on $\beta$. Check the complex neighborhood, the determinant ratio for repeated parts, and the tail of the Schur series.
3. [Local](Local.md) applies that estimate after scaling the second alphabet. The transposition correction retains the parity of $c$. Integration over the first alphabet uses the Gaussian computation of [the short-rectangle analysis](../rectangular-labels/Local.md), including the centered staircase in the orbital Fourier transform.
4. [Comparison](Comparison.md) adds $q$ initial parts of size $c$ to the deficit partition at the target. The corresponding Schur dimension only increases. [Growing](Growing.md) makes the dependence on the number of deficits explicit. [Base](Base.md) retains the scaling factor $e^{\ell|\beta|}$ in comparing the binomial dimensions at smaller positive site degree.

## Related results in this package

* [Rectangular labels](../rectangular-labels/Rectangles.md) gives the proposed ordinary comparison on every rectangle once $b$ is sufficiently large, using the earlier [balanced trace argument](../balanced-flags/Comparison.md) for intermediate heights.
* [Random corners](../random-corners/Comparison.md) gives the independent condition $m^2\lambda_m\ge Aab\log b$ for some $m\le a^\kappa$, with no constraints on earlier parts.
* [Degree caps](../logarithmic-traces/README.md) gives the relative transition formula and its cubic correction. [Full variation](../logarithmic-bound/Comparison.md) and [variation below the first row](../tail-compression/Comparison.md) give complementary sufficient conditions for the ordinary comparison.

## Reproduction

Extract all directories. Run from this directory, with Python assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the SHA-256 manifest and runs the exact mixed-identity and determinant tests. The second also runs the center diagnostic and all inherited checks including the NumPy and SciPy diagnostics. Every recorded output is compared with the corresponding program. [package.py](package.py) rebuilds the archive and is unnecessary for reproduction.

* [mixed.py](mixed.py) compares (1) of Mixed with direct weight recursion and Weyl alternation for 1,729 labels. Omitting the contraction polynomial changes 624 results, ignoring parity changes 434. [Record](mixed.txt).
* [extraction.py](extraction.py) checks 1,548 skew determinant ratios by counting chains of horizontal strips, including 1,080 with tied parts. It evaluates the scaled error on five families. [Record](extraction.txt).
* [center.py](center.py) evaluates the exact second-alphabet coefficient before integration over the first alphabet, with upper letters set to one. It compares the predictions with and without the transposition correction at both parities. [Record](center.txt).

The checks concern finite identities and diagnostics. They do not certify the asymptotic bounds or provide an onset.

