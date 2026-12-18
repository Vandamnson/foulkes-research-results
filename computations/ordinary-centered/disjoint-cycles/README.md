# Beyond the square-root estimate for smaller row changes

Local research drafts prepared with OpenAI Codex, 15 December 2026. Independent review is pending. The ordinary characteristic-zero Foulkes conjecture remains open in this investigation.

For $b=a+q>a$ pad a partition of $ab$ to $a$ rows. Choose $c\ge0$, fix $d\ge2$, and write
\[
 \mu_i=\lambda_{i+1}-c\ (1\le i\le d),\qquad
 P=\prod_{i=1}^d\max(1,\mu_i/a),\qquad
 m=q(c+1)+\sum_{i=d+2}^a|\lambda_i-c|.
\]
Suppose $\liminf\mu_d/a>0$, $\mu_1=o(a^2)$. The [new theorem](Theorem.md) gives the eventual ordinary comparison for odd $c$ and $m=o(a^{1/(d+1)})$, or for any $c$ with $P/a\to\infty$ and $m=o(a)$. In the latter case $T>0$ eventually and $S/T\to0$. The last section gives a uniform consequence with small fixed constants. The [previous estimate](../many-changes/Theorem.md) had half these exponents.

## Reading guide

1. [Subsets](Subsets.md) expresses the smaller Schur coefficient as a central scalar in a product of symmetric groups. Its log can be large. Deleting one label controls the change in this log, uniformly over the shape. The proof includes the terms coming from the Weyl factors.
2. [Bounds](Bounds.md) gives two different estimates for the marked coefficient. Near the real point the log is analytic and the quotient for the two labels is small. Farther away we need only a coarse estimate, valid also at zeros of the one-site sums.
3. [Saddle](Saddle.md) moves the stationary point by incorporating the exact marked coefficient, then averages close prices. Formula (3) is the target asymptotic including ties. The source bound uses the same contour.
4. [Theorem](Theorem.md) uses the [finite test](../odd-cap/Cap.md) at odd common length, then compares the two extracted multiplicities. Other results included in the archive are the earlier [fixed gap and bounded exception theorem](../reverse-growth/Theorem.md) and the [degree-cap transition calculation](../logarithmic-traces/Saddle.md).

## Reproduction

Extract the archive keeping the sibling directories together. From the directory containing this guide, with Python assertions enabled, run

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first command checks the manifest and the two new standard-library calculations. The second also runs the previous scripts, some requiring NumPy, SciPy and mpmath. [Builder](package.py).

* [gas.py](gas.py) compares the trace recurrence to direct multiplication of all factors followed by Weyl extraction, in exact arithmetic. Its [record](gas.txt) includes 264 label tests through total degree five, with both signs and both colors. These are tests of a signed intermediate coefficient.
* [checks.py](checks.py) verifies the deletion bound on 7,984 branching edges with rational parameters. Its [record](checks.txt) also illustrates why keeping only the leading term can fail. For a flat alphabet with $G=t^4$ modes and an exterior singleton label of size $m=t^3$ in one row, the normalized coefficient is $\prod_{j<m}(1-j/G)$. Its log tends to minus infinity although each single deletion changes the ratio by $o(1)$.

The exact tests verify finite identities and inequalities. They provide no onset for the asymptotic theorem.

