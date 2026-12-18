# Rectangular labels in ordinary Foulkes

Byline-free local research drafts, 14 December 2026. Developed with OpenAI Codex. Independent review and formal verification remain outstanding. No priority claim or submission is implied.

**Start with [Rectangles](Rectangles.md).** The proposed theorem is that for all sufficiently large $b$, all $1\le a\le b$ and every rectangular partition $\lambda=(L^r)$ of $ab$,
\[
                     [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
This concerns rectangular **output labels** of the two ordinary plethysms. The onset is implicit. The argument does not cover arbitrary labels or certify all finite cases.

## Proof map

1. For $a<b\le a^2$ and $3\le r\le a^{1/100}$, [Local](Local.md) proves a uniform absolute estimate for every label of length at most $r$, relative to the prefactor specified there. [Central](Central.md) gives the comparison inside a central region which contains the rectangle. It also includes shapes whose parts are unequal. This part can be read independently of all earlier comparison bounds.
2. For larger $r<a$, divisibility forces either $r\le b/2$ or $b-r\ge\sqrt r$. In both cases the variation statistic is at least $c b^{1/200}$ in the above parameter range. Thus [the earlier balanced trace comparison](../balanced-flags/Comparison.md) suffices. Its [review guide](../balanced-flags/Review.md) gives the underlying proof obligations. The stronger [logarithmic estimate](../logarithmic-bound/Comparison.md) is optional.
3. For $r=a$, the rectangular invariant input uses the [even-partition theorem](https://arxiv.org/pdf/1003.4474#page=1) and [Bürgisser and Ikenmeyer, Proposition 3.24](https://arxiv.org/pdf/1511.02927#page=15). The reduction for $b\ge a(a-1)$ uses [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). The paper links and the complete rectangular induction are in Rectangles.

The new calculation is in the number $r$ of rows. It integrates over $\mathrm U(r)$ modulo scalar phase, so it has a different range from the earlier analysis in the number of sites. The conditional cycle distribution retains nonidentity cycles even when the number of sites and the dimension of the inner symmetric power are comparable. The orbital Fourier identity is recalled in [Fourier, Section 1](../random-corners/Fourier.md).

### Points to audit

* In Local (3), conditioning the independent Poisson counts costs order $\sqrt n$. The square sum is centered at the **unconditional** mean $n(1+n/D)$ for concentration. The conditional mean is $n(D+n)/(D+1)$.
* The quotient torus has volume factor $\sqrt r$ in the chosen hyperplane coordinates. The Vandermonde has squared degree $r(r-1)$, giving total Gaussian scaling exponent $(r^2-1)/2$.
* In Local (1), the error is inside parentheses, so the estimate is only relative for sufficiently central labels. Central (1) ensures that both Gaussians are above this error. The growth of the binomial factor for $r=3$ and $b>100a$ is checked separately.
* The height reduction needs exact divisibility by $r$. In particular a rounded rectangle just below the source height does not automatically satisfy that reduction.

## Checks

Extract all sibling directories. From this directory run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command verifies the SHA-256 manifest and the two new exact suites. The second adds the larger packed computation, including floating-point displays of the ratios to the leading term, and all inherited tests. The inherited numerical tests use NumPy and SciPy. The package builder [package.py](package.py) is unnecessary for reproduction.

* [cycle.py](cycle.py) uses Newton recursion on torus weights and Weyl alternation. It checks 48 rectangular comparisons, 21 coefficients against a second algorithm, exact cycle expectations and the covariance of the inner symmetric power. [Record](cycle.txt).
* [normalization.py](normalization.py) checks the scalar and quotient volume factors, Gaussian moment determinants and 267,595 divisible heights below the source rank. [Record](normalization.txt).
* [packed.py](packed.py) uses integer fields for the rank-three multiset coefficients. Its counts and comparisons are exact. The display uses logarithms for readability. [Record](packed.txt).

These checks are finite. They cannot establish the asymptotic error or certify the prior uniform estimates. In particular the displayed sizes for the rank-three examples need not be in the eventual range of the theorem.

## Other results retained

[Random corners](../random-corners/README.md) gives a separate sufficient criterion $m^2\lambda_m\ge Aab\log b$ at some $m\le a^\kappa$, without conditions on the larger parts. [Tail compression](../tail-compression/README.md) gives a criterion after disregarding the first part. The [degree-cap analysis](../logarithmic-traces/README.md) gives the transition formula, the correction to the limiting distribution and the earlier multirow estimates. These are included for reproducibility and do not all enter the proof for rectangles.

