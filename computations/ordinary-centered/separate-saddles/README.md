# Separate critical points for the ordinary Foulkes comparison

Local research drafts prepared with OpenAI Codex, 15 December 2026. No priority claim or formal verification is intended. The proofs await independent mathematical review.

## Main claim

Read [Third row](Third-row.md). Fix $R\ge3$ and $\delta,C>0$. For some $M$ and all sufficiently large $b$, take $1\le a<b$ and $\lambda\vdash ab$ with
\[
          \lambda_1\ge\delta ab,\qquad
          \lambda_3\ge M b\sqrt a,\qquad
          \sum_{i>R}\lambda_i^2\le C a^3.
\]
Then the draft gives $T=[s_\lambda]h_b[h_a]\ge S=[s_\lambda]h_a[h_b]$ in characteristic zero. At bounded $b/a$ and height at most $a$, the stronger claim for any fixed $0<\theta<1$ is
\[
           T\ge \left(\frac{\lambda_2\lambda_3}{a b^2}\right)^{\theta(b-a)} S>0
\]
with thresholds also depending on $\theta$ and the ratio bound. Above height $a$ the source vanishes. We do not know an explicit starting value or $M$.

The change from [the preceding criterion](../tilted-weights/Comparison.md) is that the product condition on $\lambda_2,\lambda_3$ disappears. At $b=a+1$, the two parts can both be $\lfloor a^{3/2}\log a\rfloor$ with arbitrarily many smaller parts satisfying the square bound. The general comparison remains open here. In particular the argument leaves unresolved cases where both parts are close to or below $b\sqrt a$.

## Proof guide

1. [Transfer](Transfer.md) changes the weight in a trace before applying the transfer commutator. This gives a first-moment error that can be absorbed.
2. [Minima](Minima.md) keeps the entire logarithm of the stabilizer class sum and uses a separate critical point on each isotypic component. Removing two coordinates changes each log weight by $O(n/B)$. Joint spectral minima preserve the needed commutations.
3. [Extraction](Extraction.md) proves the Fourier estimate first with $\beta_1=O(n)$. The contour shift is made separately on each component. The alternant division handles exact ties. [Comparison](Comparison.md) proves the corresponding linear lower-row result, including a sharper source bound and a subdivision reserving differences for the last block.
4. [Second](Second.md) uses the same order of operations on the commutator for the diagonal block of the square of the Casimir coupling. [All weights](All-weights.md) retains the cap, bounds the amplitudes in expectation before translating, and obtains the extraction estimate for $\sum_i\beta_i^2=O(n^3)$.
5. [Third row](Third-row.md) gives the resulting criterion and the subdivision at depth $R$. The external large-gap input is [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

The archive includes the [capped integral](../tilted-weights/Cap.md), [signed log alphabet identity](../signed-integral/Integral.md), [separated contours](../intermediate-rows/Contour.md), [degree-cap transition](../logarithmic-traces/Saddle.md), [relative degree-cap formula](../logarithmic-traces/Relative-window.md) and [rectangular comparison](../rectangular-labels/Rectangles.md).

## Reproduction

Keep all sibling directories. From this directory run with assertions enabled

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command checks the SHA-256 manifest and new exact tests. The second includes the new numerical tests and earlier checks. NumPy, SciPy and mpmath are needed for the full run. The program compares stdout byte for byte with the recorded files. [package.py](package.py) rebuilds the archive.

* [blocks.py](blocks.py) tests all positions of the largest gap, including ties and both sides of the truncations. In total 1,560 labels give 6,397 pieces. Tests include fourth rows below $b\sqrt a$ where only the last block needs a large fourth row. [Record](blocks.txt).
* [source.py](source.py) compares 74 lower restrictions using direct Weyl extraction and stabilizer trace sums. It also tests both sides of the source bound with rational letters $X_i=\lambda_i/(\lambda_i+a)$ for $i=2,3$. [Record](source.txt).
* [examples.py](examples.py) computes 16 exact full-height comparisons with $b=a+1$ on the new scales using the [determinant shift](../mixed-center/Mixed.md). Four endpoints also agree with direct unshifted computation. All comparisons pass, with 14 positive sources and 14 strict inequalities. [Record](examples.txt).
* [operators.py](operators.py) checks joint minima over four parameter choices on 160 tensor weight spaces. For 80 nonempty transfer blocks it checks commutation with both the first and second transfer, and the weighted trace identity of Second. The finite factor-three operator comparison is a sanity check only. [Record](operators.txt).
* [saddles.py](saddles.py) uses the exact scalar class sum in the trivial and sign cases, comparing their continuous critical points with the unperturbed one. It uses two working precisions and derivative steps. The last column divides the exact multiplicity by the Gaussian scale at the new saddle, omitting the bounded analytic amplitude. The finite ratios range from about $0.27$ to $1.57$. They do not test convergence to one. [Record](saddles.txt).

These tests check finite calculations and examples. They do not certify the asymptotic arguments.
