# Finite multiplicity ratios when one row dominates

Local research drafts prepared with OpenAI Codex, 15 December 2026. These are partial arguments awaiting independent review. They make no priority or formal verification claim. The unrestricted characteristic-zero Foulkes conjecture remains open in this investigation.

## Principal consequence

Fix $r\ge1,l\ge0,q\ge1$ and $b=a+q$. For weakly decreasing nonnegative lists $\alpha,\beta$ with $\beta_1\le c$ when present, consider
\[
 \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{a-r-l},
                                    c-\beta_l,\ldots,c-\beta_1)\vdash ab,
   \qquad B=\prod_{i=2}^r(1+\alpha_i/a).
\]
The proposed result is the eventual ordinary inequality $S=[s_\lambda]h_a[h_b]\le T=[s_\lambda]h_b[h_a]$ for **all** $0<c=o(a)$ with $B=o(a)$. For odd $c$ the source vanishes eventually. For even $c$, if $\max(c,\alpha_2)$ tends to infinity, with $\alpha_2=0$ for $r=1$, the target is eventually positive and $S/T\to0$.

The logarithmic transition was left by the [free product calculation](../free-deficits/README.md). The present argument keeps the degree and site restrictions throughout this transition. For $q=1,c=2,r=2,l=0$ and $m=\alpha_2$ it gives
\[
                 T/S\sim 3m/\pi^2\qquad(m\to\infty,\ m=o(a^2)).
\]
Earlier [finite tests](../free-deficits/ratios.txt) include a sequence where the finite source and target are each under one percent of their unrestricted values.

For $c=0$ the fixed-height case follows separately from [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1). The treatment of the count here is informed by [Section 7 of that preprint](https://hexagonmath.org/pdf/2612.01518v1#page=16). Positive common rows in this setting allow unbounded height. The model has both positive and deficit letters, an additional contraction polynomial, and a bound on a difference of degrees.

## Proof guide

1. [Scales](Scales.md) derives the consequence above from the transition calculation and the earlier free algebra. Its transition statement allows also some $B$ comparable with $a$.
2. [Sites](Sites.md) separates a joint saddle including the site count from a calculation which fixes the count of modes using letters after the longest one. In the latter the remaining count has a Gaussian binomial. Check particularly the critical equality and the use of a partial spatial Hessian.
3. [Inversion](Inversion.md) is the main analytic step. Section 3 takes a Taylor polynomial in the centered count to arbitrary fixed order before Weyl extraction. This allows cancellations even if few modes use a second letter. Section 4 divides local errors by small row differences. The continuation is of the approximating expression after the discrete truncation estimate.
4. [Conclusion](Conclusion.md) obtains the ratio constant for bounded deficits and uses a weight upper bound on the source for growing deficits.

For complementary ranges see [large products](../small-base-rate/Comparison.md), [common rows of linear size](../unequal-rows/README.md) and [a finite projection argument](../simultaneous-sites/Injection.md). The present work still leaves some intermediate products, growing numbers of exceptional rows, and variable gaps.

## Reproduction

Keep the sibling folders in place and use Python with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first checks the SHA-256 manifest and local exact output, the second includes the numerical record and previous tests with NumPy, SciPy and mpmath. See [package.py](package.py) for the archive builder.

* [colors.py](colors.py) expands by exact multiplicities of all nonzero colors, using a Gaussian polynomial within each color. It compares 790 finite results to the Euler recurrence and 156 of those to the mixed cycle recursion. The [record](colors.txt) includes 133 tied deficits, 677 cases with negative levels before summation, and 72 ordinary comparisons.
* [moments.py](moments.py) checks the approximation in the count variable for one extra letter of either sign. The [diagnostic](moments.txt) uses a truncated log series, double precision, two phase choices and six sizes up to 2,048. It compares orders zero, two and four of the local polynomial. Its normalized errors are illustrative and do not certify an error bound or the final Schur coefficient.

These checks concern specific identities, examples and approximation steps. They do not prove the general asymptotics.

