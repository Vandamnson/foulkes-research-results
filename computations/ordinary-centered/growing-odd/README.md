# Ordinary Foulkes comparison with two arbitrary leading rows

Local research drafts prepared with OpenAI Codex, 15 December 2026. Awaiting independent mathematical review. No priority claim or formal verification. The unrestricted ordinary conjecture remains open in this work.

## A larger range for odd common lengths

For $a<b$, $q=b-a$ and $\lambda\vdash ab$ padded to $a$ rows, the goal is
\[
                 S=[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]=T.
\]
The [proposed power bound](Comparison.md) gives this inequality eventually whenever a positive odd $c$ satisfies
\[
               qc+\sum_{i=3}^a |\lambda_i-c|=o(a^{2/3}).
\]
There is no further condition on the split between $\lambda_1$ and $\lambda_2$. This extends the [earlier logarithmic range](../binary-holes/Uniform.md). For example take $c=3$, $q=\lfloor\sqrt a\rfloor$, then $\lfloor a^{3/5}\rfloor$ rows of length four after the first two, with every remaining row of length three. The comparison applies to every legal split of the remaining area for sufficiently large $a$. The proof gives no explicit starting value.

At $c=1$ with at least one extra box below row two, the argument also locates the equality cutoff when the number of changes plus the gap tends to infinity. At $c\ge3$ it gives eventual strict comparison for positive sources under the same growth condition.

## Proof and points for review

1. [Comparison](Comparison.md) states the hypotheses and separates the two large binary variables in the mixed character. Check the grouped multiplicity bound by the numbers of paths of box removals and the change of support per missing colored site.
2. [Small index](SmallIndex.md) handles weights near the top. The last step of the reciprocal product comparison gives a lower bound of the required size. A geometric sum estimate controls the coefficients lost to finite numerator factors and to the other groups.
3. [Fourier](Fourier.md) treats binary Schur characters in the rest of the range. The hook formula controls a central interval. The permutation expansion controls the other frequencies, including when $a$ grows very rapidly.
4. [Large index](LargeIndex.md) gives relative asymptotic formulas for the **gap** including ties. At $c=1$ the quotient of the two main terms and the column restriction on deficit letters are both needed to control a leading difference as small as order $1/D$ of the target. The total bound for terms with fewer colored sites relative to this scale is $O(D^3/a^2)$.

## An independent finite identity

For $\lambda=(\lambda_1,\lambda_2,2,1^{a-n-2})$, $1\le n\le a-2$, [Single](Single.md) gives a product for the exact binary character of the difference. For $b=a+1$ this is
\[
                     \bigwedge^{n+1}U_{a-2}\otimes
                             \operatorname{Sym}^n U_{a+1},
                     \qquad U_i=\operatorname{Sym}^i\mathbb C^2.
\]
The gap is the multiplicity of $U_{\lambda_1-\lambda_2}$, so the finite comparison follows for all adjacent degrees in this family. The general product still requires a positivity argument for larger gaps outside proved ranges.

## Reproduction

Keep the extracted sibling directories together. Run in this directory with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first checks the SHA-256 manifest and replays both local scripts from the Python standard library. The second replays the previous checks as well, including some requiring NumPy, SciPy and mpmath. The archive builder is [package.py](package.py).

* [exact.py](exact.py) checks the grouped characters, their leading hook products, the exact quotient at two evaluations and the ordinary comparison at 64,874 weights. This includes 40 cross-checks by the unseparated mixed recursion. See [record](exact.txt).
* [single.py](single.py) checks the product on 1,224 groups, including 136 adjacent factorizations, 53,289 alternating-sum coefficients and 3,587 comparisons with the exterior Newton recurrence. It also compares exact gaps to the two predictions in [Large index](LargeIndex.md) at eight parameter choices. The [record](single.txt) shows appreciable finite-size errors. These numerical examples illustrate convergence and do not establish a threshold.

The [previous finite range](../paired-colors/Theorem.md), [repeated even length result](../critical-count/Comparison.md), [degree-cap transition](../logarithmic-traces/Saddle.md) and [relative estimate](../logarithmic-traces/Relative-window.md) are included in the cumulative review archive.
