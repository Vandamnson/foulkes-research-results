# Ordinary Foulkes near a rectangle and with a long constant block of rows

Research drafts prepared with OpenAI Codex, 15 December 2026. Independent mathematical review is pending. These are partial results, with no formal verification or priority claim. The unrestricted characteristic-zero conjecture remains open in this investigation.

Write $1\le a<b$, $q=b-a$, $\lambda\vdash ab$ of height at most $a$, padding by zeros, and
\[
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
The two arguments below concern the ordinary comparison $S\le T$. They do not require injectivity of the canonical Foulkes–Howe map.

## 1. A finite injection

Read [Injection](Injection.md) and its short input [Ground](Ground.md). Set
\[
                  M=\frac12\sum_{i=1}^a|\lambda_i-b|,\qquad
                     e=2\lceil q/2\rceil .
\]
For even $b$, the draft constructs an injection of the relevant highest weight spaces whenever
\[
                               b\ge (3M+1)e .
\]
It also works at $b=3Me>0$. At $q=1$ the simpler bound $b\ge3M$ suffices for even $b$. At odd $b$ the source vanishes if $M<a-1$. This statement allows arbitrary gap and any number of changed rows within the budget on $M$. For instance at $(a,b)=(11,12)$ and $\lambda=(16,12^9,8)$ one has $M=4$, $S=2$, $T=5$.

The construction takes the mixed character realization at base $b$ and exchanges the alphabets on the target. A logarithmic derivative of a relative invariant on the new $q$ letters gives a rational map on the site generators. Two families of substitutions impose the extra highest weight and contraction equations. Their commutator is a contraction already zero on the source. Restricting the coefficients of both substitutions to zero recovers the original polynomial. Clearing denominators gives the explicit bound.

## 2. Arbitrary upper and lower differences at fixed gap

Fix $r\ge1$, $l\ge0$, $q\ge1$ and $\delta>0$. Consider all labels of area $ab$ of the form
\[
        \lambda=(c+\alpha_1,\ldots,c+\alpha_r,\ c^{a-r-l},
                                   \ c-\beta_l,\ldots,c-\beta_1),
                         \qquad \delta a\le c\le b .
\]
The lists $\alpha,\beta$ are nonnegative and weakly decreasing, with $\beta_1\le c$ if present. **There are no further conditions on their individual sizes.** The proposed result is $T\ge S$ for all sufficiently large $a$, with no explicit threshold. One may equally bound the number of rows differing from $c$ by a fixed integer, by a finite union of these cases.

This removes the comparability assumption on upper differences in [Unequal deficits](../unequal-deficits/README.md) throughout the stated range of $c$. For example at $b=a+1$ use $c=a-1$, upper differences $(2a-3,2,1)$ and all other rows equal to $c$. The earlier assumption fails even though the base differs from $a$ by only one. The previous argument retains its own range when $c=o(a)$ and the upper differences are comparable.

To prove the result, take a sequence of alleged failures, pass to subsequences and use the following cases. When $c\le a$ put $B=\prod_{i=2}^r(1+\alpha_i/a)$.

| Range | Proof |
|---|---|
| $c\le a$ and $\liminf B/a>0$ | [Many](Many.md) includes the smaller upper differences with the deficit coordinates, changing the sign in the degree constraint. It gives $\liminf a^{-1}\log(T/S)>0$ where $S>0$. |
| $c\le a$ and $B/a\to0$ | [Source](Source.md) proves vanishing at odd $c$ and bounds the symmetric source on the scale of [Few](Few.md). The latter gives a positive lower bound on the target logarithm divided by that scale. |
| $a<c\le b$ | [Reverse](Reverse.md) exchanges alphabets in the target. For $c=b$ and $|\alpha|=o(a)$ use Section 1. Otherwise pass to $|\alpha|\asymp a$ and apply Few with bounded degree. |

On a further subsequence one of the cases always holds. In addition [Reverse, Section 4](Reverse.md) handles $c>b$ whenever $|\alpha|\ge\delta' a$ with $\delta'>0$ fixed. Cases left by these criteria include a growing number of exceptional rows, some sublinear bases with widely separated upper differences, and $c>b$ with $|\alpha|=o(a)$.

## Review priorities

* Check [Injection, equations (2)–(3)](Injection.md) directly. The first degree of the ground functional equals the number of new letters, which fixes the normalization of its logarithmic derivative. Both exponentials must be evaluated in independent parameters before their negative shifts are substituted.
* In [Many](Many.md), small positive frequencies and deficit frequencies enter the composition constraint with opposite signs. Check the exterior support inequality and the extension of [sublinear extraction](../unequal-deficits/Rare.md) to two alphabets, including bounded parts and coinciding limits.
* In [Few](Few.md), the reserve is taken only where a row exceeds the chosen cutoff. The common scale is chosen before subsequent limit data are fixed. When just one row is large the simplex disappears and a boundary strip must be discarded. [Source, equation (2)](Source.md) prevents a logarithmic loss at the largest of several different scales.
* In [Reverse](Reverse.md) the ratio required for degree one depends on the height of the **positive** rectangle. The two-letter construction supplies the strict inequality needed at that height.

The cumulative archive includes [the degree-cap transition](../logarithmic-traces/Saddle.md), [the relative window](../logarithmic-traces/Relative-window.md), [centered variance](../centered-variance/Comparison.md) and [the harmonic algebra](../harmonic-products/Algebra.md).

## Reproduction

Keep all extracted sibling directories. In this directory run with Python assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command checks the SHA-256 manifest and replays the exact local tests. The second adds the scale diagnostics and all inherited tests, requiring NumPy, SciPy and mpmath. Test output is compared byte for byte with the records. The archive builder [package.py](package.py) is separate.

* [injection.py](injection.py) constructs the ground invariant in dimensions one to three. At rational points with one letter in each old alphabet it checks the two shifts, central action, determinant and site scaling, and special linear changes in the nontrivial dimensions. It records 180 exact output checks and rank two on a pair of degree-four inputs for every tested gap. [Record](injection.txt).
* [examples.py](examples.py) checks 28 instances of the injection range, three degree-one simultaneous rectangles, 624 cases with small upper differences, and 24 with two negative degree shifts. There are 522 individual cross-checks by unshifted recursion. [Record](examples.txt).
* [scales.py](scales.py) checks the clipping and rounding inequalities on 3,456 lists, including 962 with ties, then computes six lattice diagnostics with one principal positive coordinate. [Record](scales.txt).

These are finite checks and diagnostics. They do not certify the general constructions or the asymptotic estimates.
