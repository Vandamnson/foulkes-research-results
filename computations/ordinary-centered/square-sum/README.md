# A square-sum criterion for ordinary Foulkes

Local research drafts prepared with OpenAI Codex, 14 December 2026. The arguments await independent mathematical review and have not been formally verified. No priority claim is made.

**Start with [Comparison](Comparison.md).** Fix $r\ge3$ and $\delta>0$. The proposed result is that for some $\gamma>0$, for every sufficiently large $b$, $1\le a<b$, and $\lambda\vdash ab$,
\[
    \lambda_r\ge\delta ab,\qquad
           \sum_{i>r}\lambda_i^2\le\gamma a^3\log a
       \quad\Longrightarrow\quad
           [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
At height through $a$ and $b\le20a$ the draft gives positivity on both sides and a target/source ratio at least $a^{(b-a)/2}$. The number of lower rows can grow all the way to $a-r$. The constants are implicit. No finite cutoff for the theorem is asserted.

For example at $b=a+1$ this permits three almost equal long parts above one part $\lfloor a^{3/2}(\log a)^{1/4}\rfloor$ and $a-4$ parts of length $\lfloor a/2\rfloor$. An intermediate part of size $\lfloor a^{7/4}\rfloor$ is outside this criterion. The first three parts in both examples are chosen to fill the remaining area. The unrestricted conjecture remains unresolved here.

## Proof and review guide

1. [Concentration](Concentration.md) uses a gradient estimate for the orbital integral with the sum of squared parts. The required moment generating function bound holds in a box. Averages over independent signs give a truncated square exponential moment. The external inputs are the [orbital integral formula](https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/) and [Meckes on Haar concentration](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=159).
2. [Moments](Moments.md) transfers logarithmic Taylor terms only through the net rank. The deterministic estimate is applied inside the full lower tableau law. Check contributions of repeated subtracted letters and the bounds for individual contents above the mean site degree.
3. [Cycles](Cycles.md) recombines the positive letters before estimating the high Taylor degrees. The estimate holds for all numbers of moved points in its specified range. Check the large-support summation, the cost of capped sites and the insertion of the moved coordinates into the weighted trace after rotating the pairs.
4. [Fourier](Fourier.md) tracks the losses of order $e^{C G}$ through the three angular regions and the division by the alternant. [Comparison](Comparison.md) makes them smaller than the adjacent gain by choosing $\gamma$ small. At large gaps the block size depends on the actual tail area. [Quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) is the external input for $b\ge a^2$.

These notes extend the [linear-tail calculation](../linear-tails/README.md) and use its exact contour and Taylor identities. Earlier drafts in the archive cover [bounded total lower size or deficits](../virtual-tails/README.md), [different scales at fixed height](../row-scales/README.md), [rectangles](../rectangular-labels/Rectangles.md), [random corners](../random-corners/Comparison.md), and [tails after several leading parts](../logarithmic-traces/Several.md). The earlier degree-cap results are [the relative formula](../logarithmic-traces/Relative-window.md) and [the saddle correction](../logarithmic-traces/Saddle.md). [Xuyang Peng's fixed-dimension theorem](https://github.com/Galuisss/foulkes-fixed-dimension-lean/blob/main/Foulkes/FixedTheorem.lean) allows the onset to depend on the number of rows. Its external formalization was not run.

## Checks

Keep all sibling folders together. With Python assertions enabled run from this directory

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first verifies the SHA-256 manifest and replays the exact allocation and trace checks. The second includes numerical diagnostics and the inherited tests. NumPy and SciPy are required for the full run. Program output is compared with the saved records. [package.py](package.py) rebuilds the archive.

* [allocation.py](allocation.py) checks integral subdivision and the estimate of $G$ on 1,792 labels and 16,832 pieces. All labels have a lower part exceeding $a^{3/2}$, and 1,209 have lower area above $a^2$. These test the allocation, with no assumption that the implicit threshold has been reached. [Record](allocation.txt).
* [traces.py](traces.py) uses determinant-twisted hook representations and a rational diagonal weight to check 180 trace identities and trace norm bounds. Applying the full weight in an eigenbasis changes 126 values. Omitting the moved weights entirely changes 138. [Record](traces.txt).
* [spike.py](spike.py) compares the exact identity-permutation contribution at equal upper letters with the predicted weighted average for a one-row lower partition. It computes the average by polynomial convolution and checks direct versus FFT convolution at the smaller sizes. [Record](spike.txt).

The spike diagnostic at $m=\operatorname{round}(0.4 n^{3/2}\sqrt{\log n})$ uses a chosen constant, with no claim that it meets the proof's smallness requirement. The isolated identity term is negative at $n=16$ and the exact-to-predicted ratio is about $0.928$ at $n=1024$. This test concerns only one analytic factor before extraction of the upper partition. It gives no certificate of the asymptotic comparison.

