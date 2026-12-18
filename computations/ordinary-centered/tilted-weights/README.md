# Transfers, repeated contents and the ordinary comparison

Local research drafts prepared with OpenAI Codex, 15 December 2026. These arguments await independent mathematical review. No claim of priority or formal verification is intended.

## Proposed sufficient criterion

Read [Comparison](Comparison.md). Fix $R\ge3$ and $\delta,C,c>0$. For some $M$ and all sufficiently large $b$, take $1\le a<b$, $\lambda\vdash ab$ with

* $\lambda_1\ge\delta ab$ and $\sum_{i>R}\lambda_i^2\le C a^3$,
* for some $3\le k\le R$, $\lambda_k\ge M b\sqrt a$ and $\prod_{i=2}^k(\lambda_i/b)\ge c a^{3/2}$.

Then the draft gives $[s_\lambda]h_b[h_a]\ge[s_\lambda]h_a[h_b]$ in characteristic zero. For bounded $b/a$ and height at most $a$ the target is at least $a^{\theta(b-a)}$ times a positive source, for any fixed $0<\theta<1/2$ after possibly increasing the implicit thresholds. Above height $a$ the source is zero.

For example, at $b=a+1$ take $\lambda_2,\lambda_3,\lambda_4$ all equal to $\lfloor a^{3/2}\log a\rfloor$, one more row of length $\lfloor a^{3/2}\rfloor$, $a-5$ rows of length $\lfloor a/2\rfloor$ and the remaining area in the first part. For $R=4$ the product has order $a^{3/2}\log^3 a$. The [previous square-sum product criterion](../volume-gain/Comparison.md) required order at least $a^2$. The [signed integral theorem](../signed-integral/Comparison.md) restricted all remaining rows to $O(a)$.

The new test still misses general shapes with only two smaller upper scales whose product is $o(a^{3/2})$, as well as many shapes with a growing number of large parts. It does not resolve the unrestricted conjecture.

## How to review the proof

1. [Transfers](Transfers.md) proves a concentration estimate after tilting each weight space by the exponential of its equal-content transposition sum. Removing permutations meeting two specified letters makes the remaining operator commute with their transfers.
2. [Relative](Relative.md) uses the tilted probability to estimate rare weights relative to the actual trace. The central operator bound (3) does not require dividing by small fixed factors.
3. [Square](Square.md) extends the weight estimates to $\sum\beta_i^2=O(n^3)$. When $\beta_1=o(n^{3/2})$, a second commutator bounds the weighted trace of a diagonal block of $Q^2$. When $\beta_1$ is comparable to $n^{3/2}$, single-letter branching bounds the largest group of equal contents instead.
4. [Cap](Cap.md) keeps the exact degree cutoff on each fixed letter in the simplex expression. It combines both cases to prove the extension of the [upper extraction formula](../signed-integral/Fourier.md).
5. [Comparison](Comparison.md) changes rank and compares the two finite critical values. It uses the earlier [reserved subdivision](../volume-gain/Comparison.md) and [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) for the larger gaps.

The archive also includes [the degree-cap transition formula](../logarithmic-traces/Saddle.md), [the relative comparison in that window](../logarithmic-traces/Relative-window.md), [rectangular labels](../rectangular-labels/Rectangles.md), the [third-row criterion](../intermediate-rows/Comparison.md) and [the signed integral](../signed-integral/README.md).

## Reproduction

Keep the sibling directories after extraction. In this directory run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command verifies the manifest and the new checks with assertions enabled. The second also runs the earlier tests and numerical diagnostics, requiring NumPy, SciPy and mpmath. Outputs are compared byte for byte with the records. [package.py](package.py) rebuilds the archive.

* [commutator.py](commutator.py) tests both commutators on 2,110 tensor words. The full transposition operator fails to commute with the transfer on 1,076 of them. The reduced operator commutes on all words. All 48 reduced cyclic trace identities through power three are nonzero and agree. [Record](commutator.txt).
* [branching.py](branching.py) compares 2,728 factorial moment identities for equal contents against full weight tables for 214 shapes. It also computes the largest atom for a tied leading pair by the dimension formula. [Record](branching.txt).
* [marked.py](marked.py) checks the factorial cancellation with marked cap errors at equal upper letters using the [original root calculation](../virtual-tails/cycles.py). Of 177 exact checks, 118 have nonzero corrections, 59 of these have moved points and 16 have multiple marks. For positive degree $d$ and $r$ upper letters the polynomial extension first differs from the actual rule at $k=d+r$. With $s$ marks and $F$ fixed points before marking, the checks require $|\beta|-s(d+r)\le F-r-s$ so the remaining degrees fit in the Taylor range. [Record](marked.txt).
* [examples.py](examples.py) checks 21 full-height comparisons at $b=a+1$ by the [shifted weight calculation](../signed-integral/endpoints.py). All pass, including 12 strict inequalities, and nine sources are positive. Six individual endpoints also agree with direct unshifted calculation. These small examples use fixed scale constants to test arithmetic. They do not identify the unknown threshold $M$. [Record](examples.txt).

The finite checks concern individual steps and examples. They do not constitute an independent proof of the asymptotic estimates.
