# Three or more macroscopic parts above arbitrary linearly bounded parts

Local research notes, 14 December 2026. Prepared with OpenAI Codex. All new arguments await independent mathematical review. No formal verification, publication or priority claim is made.

Read [Comparison](Comparison.md) for the statement and the deduction from the multiplicity estimate. For fixed $r\ge3$, $C,\delta>0$, $\lambda\vdash ab$ and $1\le a<b$, the proposed result for all sufficiently large $b$ is
\[
       \lambda_r\ge\delta ab,\quad\lambda_{r+1}\le C a
             \ \Longrightarrow\
             [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
In particular there can be $a-3$ rows below the first three, carrying a total of order $a^2$. At bounded $b/a$ and height through $a$ the proposed quantitative estimate for the target and source is
\[
      \log(T/S)=\log\frac{s_\beta(1^{b-r})}{s_\beta(1^{a-r})}
                         +(r-2)(b-a)\log a+O(b-a),
                \qquad \beta=(\lambda_{r+1},\ldots).
\]
The threshold can depend on the fixed constants. Shapes with fewer than three long parts, intermediate row sizes, or a growing number of macroscopic-scale parameters require additional arguments. The unrestricted conjecture remains unresolved in this work.

## Proof guide

* [Weights](Weights.md) bounds the exponential moments of lower tableau contents via the orbital integral and Haar measure concentration. Its external inputs are linked there.
* [Translation](Translation.md) transfers Taylor coefficients in the logarithms of signed letters to ordinary tableau moments through the rank. After centering, each positive letter used once vanishes. The negative assignments require the rising factorial in (3).
* [Cycles](Cycles.md) handles the degree cap, estimates above the Taylor cutoff and the remaining normalized trace. The key size is $D=d-|\beta|/n$, the average degree left over for the upper letters. The high-degree argument takes a large but fixed circle only after centering the lower character. Check Section 4 separately for many cap violations and Section 5 for weight operators under changes of basis.
* [Fourier](Fourier.md) extracts the upper partition using a common real tilt. A relative bound on the alternant is needed for equal leading parts.
* [Comparison](Comparison.md) gives the gain at comparable sizes and preserves the lower dimension at all larger gaps, using [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) for $b\ge a^2$.

The [earlier virtual-tail argument](../virtual-tails/README.md) works with a bound on the total number of lower boxes or deficits. It permits individual parts exceeding every fixed multiple of $a$ in its small-total case. The [fixed-dimension theorem of Xuyang Peng](https://github.com/Galuisss/foulkes-fixed-dimension-lean/blob/main/Foulkes/FixedTheorem.lean) allows the onset to depend on the number of parts. Its external formalization was not run here. Earlier material includes [relative degree caps](../logarithmic-traces/Relative-window.md), [the saddle correction](../logarithmic-traces/Saddle.md), [several leading rows](../logarithmic-traces/Several.md), and [rectangles](../rectangular-labels/Rectangles.md).

## Reproduction

Keep all sibling directories after extraction. From this directory, with assertions enabled, run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command verifies SHA-256 hashes and replays the exact moment and subdivision checks. The second adds the full-height diagnostic and all earlier tests. NumPy and SciPy are used by the inherited checks. Recorded outputs are compared byte for byte. [package.py](package.py) rebuilds the archive.

* [moments.py](moments.py) compares signed Laurent polynomials and tableau-based assignment counts for 840 Taylor coefficients. It checks 131 exact quadratic moments. The oversize shapes yield 198 zeros through rank, with 66 examples nonzero at higher degrees. [Record](moments.txt).
* [allocation.py](allocation.py) checks 1,680 labels including 1,508 with at least $a^2/4$ boxes below the leading block, divided into 26,122 pieces. [Record](allocation.txt).
* [full.py](full.py) uses determinant twisting and exact packed coefficients on 20 full-height adjacent pairs through $a=18$. The lower block is constant of length $c$, and the top excesses are nearly equal. Eight endpoints are cross-checked by direct Weyl extraction. The diagnostic scale only retains the lower dimension, powers of $D^2/2$ and factorials. The ratio after removing this scale need not tend to one. All comparisons hold, with 16 positive sources. [Record](full.txt).

These finite calculations check specific identities and examples. They do not certify any uniform estimate or an onset.

