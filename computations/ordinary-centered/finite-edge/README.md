# An exact ordinary Foulkes gap for two leading rows

Local research drafts prepared with OpenAI Codex, 15 December 2026. These partial arguments await independent mathematical review. There is no claim of priority or formal verification. The full conjecture remains unresolved in this work.

## Finite comparison

Take $2\le a<b$ and $\lambda\vdash ab$ with at most $a$ rows, padded by zeros, with $\lambda_2\ge1$. Let $l$ count the zeros. Form $\rho$ by subtracting one from each positive row **after the first two**, discarding zero differences. Write
\[
 \begin{gathered}
     p=|\rho|,\quad w=\rho_1,\quad R=a-p-l,\quad W=\max(w,2w-3),\\
     J=\lambda_2-1-\binom R2-\sum_i\binom{\rho_i}{2},\qquad
     S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
 \end{gathered}
\]
If $\rho$ is empty, [the column calculation](../binary-holes/Edge.md) gives equality. Otherwise the proposed result is
\[
                  R\ge W,\quad J\le a-p-W
       \quad\Longrightarrow\quad
                T\ge S,\qquad T>S\ \Longleftrightarrow\ J\ge l+1
\]
where the equivalence is under the same two hypotheses. The gap is one at $J=l+1$ when in this interval. There is no fixed-gap assumption or asymptotic onset.

* [Comparison](Comparison.md) gives the individual formulas on $R>W$, $J<R-W$ by keeping track of the weight lost in every term with fewer occupied colors. It includes a family with $a=4u+4$ and $u$ rows of length two beyond the first two.
* [Gap](Gap.md) proves a formula for the difference through $J=R-W+l$. It pairs terms before taking the difference. Check the column extraction within a nonzero color, the extra displacement for a consumed deficit unit and the first unequal numerator degree.
* At $(a,b)=(8,9)$ and $\lambda=(37,28,2,1^5)$ the multiplicities are $3,6$. Extending the individual formulas would give $4,7$. Their difference still gives the correct gap of three.

## Other results in the archive

| Range | Argument |
|---|---|
| Odd $c$ with $(b-a)c+\sum_{i=3}^a\lvert\lambda_i-c\rvert=o(\log a/\log\log a)$ | [Binary exterior powers](../binary-holes/Uniform.md) give eventual comparison. |
| Even $0\le c\le b$ repeated in all but a bounded number of rows, fixed $b-a$ | [Critical count](../critical-count/Comparison.md) combines the count estimate with earlier ranges. For $c=0$ it invokes [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1). |
| Close to the full rectangle, variable gap | [Simultaneous projection](../simultaneous-sites/README.md) gives a separate finite criterion by total displacement and number of shortened rows. |
| Degree-cap transition | [The limiting formula](../logarithmic-traces/Saddle.md) and [the relative estimate](../logarithmic-traces/Relative-window.md) treat a different asymptotic range. |

These results concern the ordinary multiplicities. General odd lengths at the boundary for distinct monomials, general gaps and arbitrary shape variation are still open in this investigation.

## Reproduction

With sibling directories intact and Python assertions enabled, run in this directory.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first checks the manifest and local record. The second adds all earlier records including calculations with NumPy, SciPy and mpmath. See [package.py](package.py) for the archive builder.

[window.py](window.py) checks both formulas against the full exterior recurrence. The [record](window.txt) includes 15,815 comparisons in the shorter range, 420 further gap comparisons and 42 cases with $R=W$. It checks the worked example independently using mixed cycle recursion. On the first level excluded by the individual formulas, 200 of 256 comparisons differ from their separate predictions. On the first level excluded by the gap formula, 167 of 256 differ from the predicted gap. All the tested actual differences on that next level are nonnegative. The examples delimit these formulas and do not prove the general comparison.

