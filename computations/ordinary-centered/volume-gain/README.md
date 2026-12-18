# An upper-row product criterion for ordinary Foulkes

Local research drafts prepared with OpenAI Codex, 14 December 2026. No priority claim, publication or formal verification is implied. The proofs await independent mathematical review.

## Result for review

Read [Comparison](Comparison.md). Fix $R\ge3$, $\delta,c,C>0$. For some $M$ and all sufficiently large $b$ the draft proposes the following sufficient conditions for the characteristic-zero ordinary comparison. Let $1\le a<b$, $\lambda\vdash ab$, $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

* Assume $\lambda_1\ge\delta ab$ and $\sum_{i>R}\lambda_i^2\le C a^3$.
* For some $3\le k\le R$, assume $\lambda_k\ge M b\sqrt a$ and $\prod_{i=2}^k(\lambda_i/b)\ge c a^2$.

Then $T\ge S$. At bounded $b/a$ and height at most $a$, with the constants allowed to depend on the ratio bound, the draft gives $T\ge a^{(b-a)/2} S>0$. All thresholds are implicit. This allows only one part of order $ab$. The unbounded-height aspect comes from the arbitrary number of rows after $R$. For height above $a$ the comparison is automatic.

For instance at $b=a+1$ fix the second through fourth parts to be $\lfloor a^{5/3}\rfloor$, put $a-4$ parts of length $\lfloor a/2\rfloor$ below them and put all remaining boxes in the first part. The product divided by $a^2$ tends to one. There is just one macroscopic part. This family misses the preceding third-row criterion.

The same construction with $\lfloor a^{8/5}\rfloor$ in place of $\lfloor a^{5/3}\rfloor$ no longer meets the product test because the product is of order $a^{9/5}$. The leading transposition parameter in the local calculation can then grow without bound. No failure of the inequality follows. The unrestricted conjecture remains unresolved here.

## Proof and related statements

1. [Extension](Extension.md) checks the changes needed in the [contour](../intermediate-rows/Contour.md), [lower extraction](../intermediate-rows/Lower.md) and [Fourier](../intermediate-rows/Fourier.md) estimates when only one or two parts have positive limiting proportions. It retains the full weighted transposition trace, which can affect the leading constant.
2. [Comparison](Comparison.md) compares two finite minima and then allocates the long and intermediate parts for larger gaps. Check inequality (5) even when the largest difference is the first one. The external large-parameter input is [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).
3. The lower-character estimates ultimately use [the orbital integral formula](https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/) and [Meckes on concentration](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159) via [Concentration](../square-sum/Concentration.md).
4. The included [third-row comparison](../intermediate-rows/Comparison.md) permits arbitrary sizes through a fixed depth after the first three long rows. The [square-sum comparison](../square-sum/Comparison.md) permits a logarithmic factor in the square budget after macroscopic parts. The [fixed-dimension theorem statement of Xuyang Peng](https://github.com/Galuisss/foulkes-fixed-dimension-lean/blob/main/Foulkes/FixedTheorem.lean) allows the threshold to depend on total height. The external formalization was not run.

Earlier drafts in the archive include [rectangular labels](../rectangular-labels/Rectangles.md), [random corners](../random-corners/Comparison.md), [several leading rows](../logarithmic-traces/Several.md), [the relative degree-cap formula](../logarithmic-traces/Relative-window.md) and [the saddle correction](../logarithmic-traces/Saddle.md).

## Reproduction

Keep all extracted sibling folders. From this directory, with assertions enabled, run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies SHA-256 hashes and replays the exact subdivision and multiplicity checks. The second adds the analytic diagnostics and earlier tests. NumPy, SciPy and mpmath are needed for the full run. Output is compared byte for byte with the records. [package.py](package.py) rebuilds the archive.

* [product.py](product.py) tests 720 labels and 14,219 allocated pieces, all with the balancing gap above $k$. [Record](product.txt).
* [pairs.py](pairs.py) computes 14 full-height adjacent comparisons with a column below four parts. Subtract one by the [mixed character identity](../mixed-center/Mixed.md). At the source the upper coefficient is in $e_a[h_a]$. At the target it is in $h_a e_a[h_{a-1}]-h_1 e_{a+1}[h_{a-1}]$. The program uses exterior-power multiplication on a packed four-variable weight grid and then the Weyl alternant. Four endpoints are checked separately by direct unshifted Weyl extraction. Eleven sources are positive and all comparisons hold. [Record](pairs.txt).
* [columns.py](columns.py) uses all permutations before upper extraction, taking an empty or full lower column at three intermediate letters and one long letter, or two of each. For a column of size $m$, the cycle sum equals $\sum_{j=0}^m(-1)^{m-j}h_{m-j}(X^{-1})h_{n-j}[h_d(X)] e_j[h_{d-1}(X)]$ by the exterior series. This is checked by direct product enumeration at $n=8,12$ and by a higher-precision rerun at selected sizes. [Record](columns.txt).

The last ratios at $n=192$ are between $0.9979$ and $1.0000$. They are small-parameter diagnostics of the pre-extraction formula only. At $n=8$ one ratio is above four, and the numerical checks do not establish a uniform onset.

