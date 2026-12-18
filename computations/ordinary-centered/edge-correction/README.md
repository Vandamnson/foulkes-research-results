# A finite lower bound for the ordinary multiplicity gap

Local research drafts prepared with OpenAI Codex, 15 December 2026. These are partial arguments awaiting independent mathematical review. There is no claim of priority or formal verification. The unrestricted ordinary conjecture remains open in this work.

## Finite result for review

Take $2\le a<b$, $\lambda\vdash ab$ padded to $a$ rows and $\lambda_2\ge1$. Let $l$ count the zero rows, and form $\rho$ from the positive parts of $(\lambda_i-1)_{i\ge3}$. For nonempty $\rho$ set
\[
  p=|\rho|,\quad w=\rho_1,\quad R=a-p-l,\quad W=\max(w,2w-3),
   \quad J=\lambda_2-1-\binom R2-\sum_i\binom{\rho_i}{2}.
\]
Under the two conditions
\[
                  R\ge W,\qquad J\le\min(a-p-1,\,2(R-W)+l+1)
\]
the proposed ordinary comparison is
\[
           [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a],
       \qquad\text{with strict inequality exactly if }J\ge l+1 .
\]
For empty $\rho$ the [column calculation](../binary-holes/Edge.md) gives equality. Neither result has a fixed gap or asymptotic threshold.

Read [the separate formulas](../finite-edge/Comparison.md), [the gap formula](../finite-edge/Gap.md) and [the first correction](Correction.md) in that order. The earlier gap formula is exact through $J=R-W+l$, then remains a lower bound up to the new cutoff. The additional terms come from using one fewer colored site. A negative term is paired with a horizontal strip and a site that uses one letter from each alphabet. A reciprocal product calculation gives positivity after this pairing. The next loss of two sites can contribute outside the new range.

For example take $(a,b)=(8,9)$, $\lambda=(46,17,4,1^5)$, with $\rho=(3)$ and $J=3$. The predicted leading gap is five, the correction is one, and the exact multiplicities are $5,11$.

## Other ranges included in the archive

* [Growing odd lengths](../binary-holes/Uniform.md) treats odd $c$ when $(b-a)c+\sum_{i=3}^a|\lambda_i-c|=o(\log a/\log\log a)$.
* [Repeated even lengths](../critical-count/Comparison.md) allows any even $0\le c\le b$ at fixed gap when all but a bounded number of rows have length $c$. The proposed conclusion is eventual. The $c=0$ case invokes [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1).
* [Simultaneous projection](../simultaneous-sites/Injection.md) gives a finite comparison near the full rectangle at variable gaps. The earlier [degree-cap limit](../logarithmic-traces/Saddle.md) and [relative comparison](../logarithmic-traces/Relative-window.md) use different hypotheses.

## Reproduction

With assertions enabled and all sibling folders extracted, run in this directory.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first checks the manifest and local outputs. The second also repeats all earlier tests including calculations requiring NumPy, SciPy and mpmath. The separate archive builder is [package.py](package.py).

[correction.py](correction.py) compares the correction with full mixed exterior characters. Its [record](correction.txt) checks 92,016 reciprocal coefficients and 3,594 legal nonnegative-index weights. Of the 545 additional weights beyond the earlier exact formula, 455 have a positive correction. The tests do not establish the universal inequalities.

