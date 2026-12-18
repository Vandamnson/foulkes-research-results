# Ordinary Foulkes for a constant middle portion and comparable upper differences

Local research draft prepared with OpenAI Codex, 15 December 2026. The arguments await independent mathematical review. No priority claim, publication or formal verification is implied.

## Result for review

Work in characteristic zero. Fix integers $q\ge1$, $r\ge1$, $l\ge0$ and a real $\delta>0$. Put $b=a+q$ and consider partitions of area $ab$, padded to $a$ parts, of the form
\[
    \lambda=(c+\alpha_1,\ldots,c+\alpha_r,\ c^{a-r-l},
                             \ c-\beta_l,\ldots,c-\beta_1).
\]
Here $0\le c\le a$ is integral. The two lists $\alpha,\beta$ are weakly decreasing and nonnegative, with $\beta_1\le c$ when present. Impose
\[
                   \alpha_r\ge\delta|\alpha|,\qquad
                            \beta_l\ge\delta a\quad(l>0).
\]
Then for all sufficiently large $a$ the proposed conclusion is
\[
                  [s_\lambda]h_a[h_b]\ \le\ [s_\lambda]h_b[h_a].
\]
The onset may depend on the fixed parameters. This is an ordinary multiplicity comparison and makes no rank assertion for the canonical map.

For example, at $q=1$ and $r=3$, take **any** $0\le c\le a$ and split $a(a+1-c)$ among the three upper differences with each receiving at least a tenth of the total. Put all other rows equal to $c$. The claim covers this entire family eventually, including both $c=a-\lfloor\sqrt a\rfloor$ and $c=a-1$. The first of these scales with three comparable upper differences need not satisfy the product hypothesis in the [centered variance estimate](../centered-variance/Comparison.md).

The hypotheses matter. For example, this proof does not cover a growing number of exceptional rows, upper differences with a vanishing relative size, or a nonempty fixed group of shorter rows whose smallest deficit is positive and $o(a)$. It is also limited to fixed gap and $c\le a$. The unrestricted ordinary conjecture remains unresolved in this investigation.

## How the cases fit together

Write $S,T$ for the left and right multiplicities. Let $d=a-c$. The area constraint gives $|\alpha|=a(d+q)+|\beta|$. The [mixed character identity](../mixed-center/Mixed.md) expresses each coefficient using a symmetric power at even $c$ and an exterior power at odd $c$. The deficit label changes from $\beta$ to $(c^q,\beta)$ at the target.

For $r=1$ the source is independent of $q$ with the tail fixed. In the mixed identity set the single positive variable to one, since its exponent is determined by the total degree. Then $W_{d+q}(1,Y)=\sum_{k\ge0} h_k(Y)$ is independent of $q$. At $q=0$ the first part is $c+ad+|\beta|$, so the label still fits. Multiplication in the symmetric algebra on $\operatorname{Sym}^a$ by the $q$th power of its first highest coordinate injects the diagonal highest space into the target. This proves the comparison in this case without an asymptotic condition.

Now take $r\ge2$. On any proposed sequence of failures extract a subsequence with $c/a$ and $H_d/a$ converging in the extended sense, where $H_d=\binom{d+r-1}{r-1}$. Use the following cases.

| Range | Main argument |
|---|---|
| $H_d/a\to0$ | [Sparse](Sparse.md) uses multiplication to reduce the number of sites. At odd $c$ the source eventually vanishes. At even $c$ the target has a larger order of logarithmic growth. |
| $\liminf H_d/a>0$ and $\liminf c/a>0$ | [Finite](Finite.md) compares the limiting pressure with its part at zero in every added deficit coordinate. Where $S>0$ the lower bound on $a^{-1}\log(T/S)$ is strictly positive in the limit inferior. |
| $c/a\to0$ and $r\ge3$ | [Third row](../separate-saddles/Third-row.md) applies, since the first three parts occupy positive proportions and the lower square sum after row $r$ is at most $a^3$. |
| $c/a\to0$ and $r=2$ | Necessarily $l=0$. Use [Binary](Binary.md) for even $c$ and [Exterior](Exterior.md) for odd $c$. |

Every possible subsequence gives a contradiction. All exponents and multiplicities in the proofs are for the displayed orientation of the ordinary comparison.

## Proof details to check

1. [Algebra](Algebra.md) realizes the contraction character as a kernel. Multiplication by a harmonic highest vector is injective in the symmetric algebra on the single-site space. The complementary minor construction provides upper rectangles at both parities of large degree.
2. [Degree one](Degree-one.md) constructs simultaneous rectangles in both alphabets when upper rectangles alone are unavailable. Check the passage from rational to polynomial invariants, the strict inequality on deficit consumption, and rounding by successive differences at ties.
3. [Extraction](Extraction.md) treats finitely many deficit variables. The Fourier coordinates count every period from the multidegree. Analytic division is needed for a relative estimate when several parts agree. [Parameters](Parameters.md) derives an interior exterior-power solution from source support. In the symmetric case a barrier allows some of the prescribed weight to be supplied by multiplication.
4. [Reduced](Reduced.md) uses an independent site variable, and a different scale for each alphabet. The bounds are uniform at the two endpoints of the limiting ratio $d/(d+L)$. In [Sparse](Sparse.md), the source estimate pays for all zero-deficit modes and then applies a separate product estimate to the positive deficits.
5. [Binary](Binary.md) keeps the small factor at equal top parts before Clebsch–Gordan summation. In [Exterior](Exterior.md) the identity contribution is bounded below uniformly up to the largest source weight. The other cycles and contraction losses are compared at that same weight.

The earlier [degree-cap transition](../logarithmic-traces/Saddle.md), [relative estimate](../logarithmic-traces/Relative-window.md), and [centered variance comparison](../centered-variance/README.md) are included in the cumulative review archive.

## Reproduction

Keep the extracted sibling directories together. In this directory with Python assertions enabled run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command verifies the SHA-256 manifest and replays the exact tests. The second adds numerical diagnostics and the inherited suites. The full run needs NumPy, SciPy and mpmath. Recorded outputs are compared byte for byte. The builder [package.py](package.py) is separate from reproduction.

* [kernel.py](kernel.py) computes rational ranks directly on symmetric and alternating words. The comparison with multiplication by the contraction polynomial covers 1,598 torus weights in 44 cases. [Record](kernel.txt).
* [rectangles.py](rectangles.py) evaluates the minor symmetrizations through degree 13 at heights one to three, checks seven mixed rectangles at degree one and tests 82 multiplication inequalities. [Record](rectangles.txt).
* [examples.py](examples.py) checks 341 ordinary comparisons using the mixed formula, including 171 positive sources. It cross-checks 172 individual multiplicities by unshifted recursion. [Record](examples.txt).
* [binary.py](binary.py) checks 132 equalities for $c=1$, additional profiles for $c=3$, and 720 tensor comparisons at $c=2$ against Gaussian polynomials. [Record](binary.txt).
* [parameters.py](parameters.py) solves five limiting systems for the finite-density comparison. It then compares the reduced-site integral with lattice sums at five ratios including zero and one. These are numerical diagnostics on slices of the parameter space. [Record](parameters.txt).

The computations test finite identities and selected examples. They do not certify the asymptotic estimates or yield a threshold.
