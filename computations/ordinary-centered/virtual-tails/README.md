# Ordinary Foulkes with an arbitrary number of lower rows

Local research drafts prepared with OpenAI Codex, 14 December 2026. Independent mathematical review remains outstanding. No formal verification, publication or priority claim is made.

## Main draft

Read [Comparison](Comparison.md) first. In characteristic zero fix $r\ge3$, $C>0$, $0<\delta<1/r$. The first proposed theorem gives
\[
   \lambda_r\ge\delta ab,\qquad\sum_{i>r}\lambda_i\le C a^{3/2}
       \quad\Longrightarrow\quad
         [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
\]
for all sufficiently large $b$, $1\le a<b$ and $\lambda\vdash ab$. There is no height restriction in this ordinary comparison. Above height $a$ the source vanishes. For heights through $a$ and any fixed bound on $b/a$ the proposed strengthening gives both multiplicities positive and a factor of at least $a^{(b-a)/2}$ in their ratio.

The second theorem permits a constant base length $c\le(1-\eta)a$ with $r$ macroscopic excesses. It allows an arbitrary list of deficits on the remaining $a-r$ rows, including zeros, provided the sum of the deficits plus $(b-a)c$ is at most $C a^{3/2}$. Both signs of the site permutation character are covered.

For example take $r=3$, $b=a+1$ and all $a-3$ lower rows of length $\lfloor\sqrt a\rfloor$. Divide the remaining area as equally as possible among the top three rows. The first theorem applies. Alternatively replace the lower lengths by $\lfloor a/2\rfloor-\lfloor\sqrt a\rfloor$ or by any decreasing list within $\lfloor\sqrt a\rfloor$ below $\lfloor a/2\rfloor$ and redistribute the remaining area on top. The second theorem applies.

The thresholds are implicit and $r$ is fixed. Arbitrary lower lists with total of order $a^2$ can be far from both ranges. Two long rows do not supply the power of $a$ used here. The unrestricted conjecture remains unresolved in this work.

## Proof and review priorities

1. [Translation](Translation.md) expands a Schur function around equal letters. A signed alphabet with $M$ net letters obeys the ordinary binomial formula through degree $M$. Larger degrees require a separate bound. Compare [Okounkov and Olshanski](https://arxiv.org/abs/q-alg/9605042). Check the first nonzero moment of the centered functional, and the two choices for each pair of points in (6).
2. [Cycles](Cycles.md) removes the lower partition from the signed cycle expansion. The degree cap on a site is restored by a separate functional supported above that degree. The two transposition factors act on different spaces. Check the tableau exponential bound for many exceptional sites, and the summation over permutations outside the bounded transposition range.
3. [Fourier](Fourier.md) treats all three angular regions. The exterior estimate uses an unsigned dimension bound only at large enough separation. The local integral must keep a linear phase of order one at the largest allowed size. Division by the alternant handles ties.
4. [Comparison](Comparison.md) uses the same tilt in the two endpoint formulas. For large gaps the entire lower partition is retained in the last summand of an integral subdivision. Its dimension offsets the corresponding factor in the source bound. The external input for $b\ge a^2$ is [OpenAI's quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex).

[Xuyang Peng's fixed-dimension theorem statement](https://github.com/Galuisss/foulkes-fixed-dimension-lean/blob/main/Foulkes/FixedTheorem.lean) allows the onset to depend on the total number of rows. The feature sought here is uniformity while that number grows. The external formalization was not run. Earlier work in this archive includes [row scales](../row-scales/README.md), [mixed shapes](../mixed-center/README.md), [rectangular labels](../rectangular-labels/Rectangles.md), [random corners](../random-corners/Comparison.md), and the [relative cap formula](../logarithmic-traces/Relative-window.md) with its [saddle correction](../logarithmic-traces/Saddle.md).

## Reproduction

From this directory after extracting all siblings, with assertions enabled, run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first checks the manifest and the exact tests. The second includes diagnostics and the earlier tests. The full set uses NumPy and SciPy. Recorded output is checked byte for byte. [package.py](package.py) rebuilds the archive.

| Test | What it checks |
|---|---|
| [translation.py](translation.py) · [record](translation.txt) | Interpolation on signed alphabets at 1,713 degrees, including 479 zeros. In 141 examples, higher degrees of oversize shapes were nonzero. |
| [cycles.py](cycles.py) · [record](cycles.txt) | Independent power-sum cycle and monomial recurrences for 990 identities including 477 at full lower height. Discarding the cap correction changes 48 values. |
| [verify.py](verify.py) · [record](verify.txt) | 924 exact comparisons and source bounds, 1,136 rank extensions, 1,120 allocations with 31,484 pieces. Zero targets occur at small sizes. |
| [edge.py](edge.py) · [record](edge.txt) | Exact row and column expressions at equal upper letters. Row results concern only the identity permutation. The column includes all permutations. |
| [contour.py](contour.py) · [record](contour.txt) | Numerical local contour estimate for the row, compared at two quadrature settings and with exact coefficients through $n=400$. |

The edge diagnostics concern the analytic factor before upper Schur extraction. The one-row deficit calculation at $m\sim n^{3/2}$ tests the analytic identity for a formal lower alphabet. Such a single deficit need not fit the base in Theorem 2. At $n=25$ the ordinary one-row identity term is negative. At $n=400$ the two identity terms are still about $0.57$ and $1.58$ times the leading predictions. Local quadrature at $n=1,638,400$ gives ratios within 1% of one. It has no rigorous error enclosure and does not establish the limiting theorem.

