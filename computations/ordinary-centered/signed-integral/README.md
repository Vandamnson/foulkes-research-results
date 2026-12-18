# Signed lower-alphabet integral and the ordinary Foulkes comparison

Local research drafts prepared with OpenAI Codex, 15 December 2026. The arguments await independent mathematical review. No priority claim or formal verification is intended.

## Scope

See [Comparison](Comparison.md) for the proposed theorem and the comparison proof. In characteristic zero write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. Fix $\delta,C>0$. For all sufficiently large $b$, $1\le a<b$ and $\lambda\vdash ab$, the draft obtains $T\ge S$ in any one row of this table.

| Leading parts | Last specified large part | Bound on next part |
|---|---|---|
| $\lambda_1\ge\delta ab$ | $\lambda_3\ge\delta b\,a^{3/4}$ | $\lambda_4\le Ca$ |
| $\lambda_1\ge\delta ab$ | $\lambda_4\ge\delta b\,a^{3/5}$ | $\lambda_5\le Ca$ |
| $\lambda_2\ge\delta ab$ | $\lambda_3\ge\delta b\,a^{2/3}$ | $\lambda_4\le Ca$ |

Height can grow all the way to $a$, and above $a$ the source is zero. For height at most $a$ and a fixed bound on $b/a$, one gets $T\ge a^{(b-a)/3}S>0$ eventually. All thresholds are implicit.

At $b=a+1$ take rows two through four of length $\lfloor a^{8/5}\rfloor$ and $a-4$ rows of length $\lfloor a/2\rfloor$ below them, with the remaining area in the first row. This was outside the [previous product criterion](../volume-gain/Comparison.md) and falls in the second row of the table. Replacing the three equal parts by $\lfloor a^{3/2}\rfloor$ goes beyond these estimates. The unrestricted conjecture remains open in this work.

## Guide to the proof

* [Integral](Integral.md) converts the signed log alphabet into a simplex integral up to a degree cutoff. After reassembling the permutation cycles, (4) has exponentially small absolute error. Check the centering twist and the cancellation of the two falling factorial ratios.
* [Trace](Trace.md) controls the permutation sum separately on each weight space. The resulting positive trace can be exponentially smaller than the dimension. In (9) the bounded corrections are kept inside analytic amplitudes on each transposition eigenspace.
* [Fourier](Fourier.md) keeps a Gaussian factor from the varying transposition phase when $n^2/B$ is of order $\sqrt n$. The alternating error estimate applies also to equal parts.
* [Comparison](Comparison.md) uses the extension of contents by zeros, the two finite saddles and the [reserved partition subdivision](../volume-gain/Comparison.md). For $b\ge a^2$ it uses [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

The analytic arguments use the [upper contours](../intermediate-rows/Contour.md), [signed translation](../linear-tails/Translation.md), [linear concentration](../linear-tails/Weights.md) and [cycle estimates](../intermediate-rows/Lower.md). Earlier results in the archive include the [relative degree-cap limit](../logarithmic-traces/Relative-window.md), [saddle correction](../logarithmic-traces/Saddle.md), [rectangular comparison](../rectangular-labels/Rectangles.md) and [third-row criterion](../intermediate-rows/Comparison.md).

## Replay

Keep all sibling directories after extraction. In this directory run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command uses the standard library and checks the hashes and exact test outputs. The second includes numerical and earlier tests. NumPy, SciPy and mpmath are needed for the full run. The numerical output records use the local Python and library versions. Assertions must be enabled. [package.py](package.py) rebuilds the review archive.

* [dirichlet.py](dirichlet.py) tests 478 moments through the rank cutoff. [Record](dirichlet.txt).
* [reassembly.py](reassembly.py) compares the original root-cycle method with the simplex expression exactly at equal letters. All 285 tests in the guaranteed degrees agree, including 135 nonidentity profiles. Among 729 comparisons outside the guarantee, 722 differ. [Record](reassembly.txt).
* [rank.py](rank.py) tests 4,305 identities for powers up to four of the transposition operator after adding one zero coordinate. [Record](rank.txt).
* [endpoints.py](endpoints.py) uses a [determinant shift](../mixed-center/Mixed.md) and weight extraction with integer arithmetic for 35 full-height comparisons with $b=a+1$. All pass, with 26 positive sources and 30 strict inequalities. The ten individual endpoints at $a=5$ also agree with direct unshifted calculation. [Record](endpoints.txt).
* [classsum.py](classsum.py) evaluates 780 class eigenvalues by rational arithmetic and measures the logarithmic error. A separate scalar limit illustrates why the bounded correction must be kept. [Record](classsum.txt).
* [boundary.py](boundary.py) checks the integral before upper extraction for $\beta$ empty or a full column, $d=n$, $r=3$, $X=(1,e^{-1/A},e^{-1/A})$, $A=n^{3/4}$. For $\beta=(k^{n-r})$, $k=0,1$, the cycle polynomial changes only its first power sum by $-H\sum t_i X_i^{\mu-k}$, so one can integrate the resulting exponential series directly. Compare to the [virtual exterior series](../volume-gain/README.md) at two precisions. For the full column at $n=8$ the actual lower Laurent expression is negative although the integral is positive. This is before the upper extraction, where the actual expression need not be nonnegative at finite parameters. At $n=48$ both relative errors are below $10^{-33}$. [Record](boundary.txt).

Finite diagnostics check separate steps. They do not prove the eventual bounds or supply a uniform starting value.
