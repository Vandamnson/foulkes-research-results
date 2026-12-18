# Ordinary Foulkes with a long block of equal rows

Local research drafts prepared with OpenAI Codex, 15 December 2026. Independent review is pending. The proofs have not been formalized. The unrestricted characteristic-zero conjecture remains open in this investigation.

## Main statement for review

Fix $q\ge1$ and $k\ge0$. For $b=a+q$, pad $\lambda\vdash ab$ to $a$ rows if its height is at most $a$. The [combined theorem](Theorem.md) gives
\[
                  [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
\]
for all sufficiently large $a$ if at least $a-k$ of these rows have one common length $0\le c\le b$. The common length may depend on $a$, and the exceptional rows may have arbitrary sizes. There is no numerical estimate of the threshold.

For example, at $q=1$ choose $c$ odd of order $a^{1/3}$, make two rows longer than $c$ by amounts of order $a^{3/2}$, another longer by $\lfloor\log\log a\rfloor$, and a final row zero. Make all remaining rows except the first equal to $c$, filling the first from the area. This has five exceptions. The product of the two large secondary scales is of order $a$. The small positive change and the two target deficits all grow.

The [main proof, Section 2](Theorem.md) identifies the earlier results used in the reduction. These include the [even case](../critical-count/Comparison.md) with [Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1) at $c=0$, the [linear base result](../unequal-rows/README.md), the [two large rows result](../two-fractions/Theorem.md) and the [large product estimate](../small-base-rate/Comparison.md). These dependencies are necessary for the combined statement. The new calculation focuses on the odd case with $c=o(a)$, $\lambda_2=o(a^2)$ and product comparable to $a$. It generalizes the [preceding boundary calculation](../exterior-boundary/README.md) with fixed changes. The archive includes the earlier [degree-cap limit](../logarithmic-traces/Saddle.md) and [relative window](../logarithmic-traces/Relative-window.md).

## Where to check the new argument

1. In [Theorem](Theorem.md) the [finite obstruction](../odd-cap/Cap.md) is used only to obtain a price gap when it does not already prove the comparison. A growing deficit is counted as an active coordinate. Only bounded-degree letters are removed in estimating the number of remaining distinct monomials.
2. [Prices](Prices.md) shows that the main transition has width at least a constant times $\sqrt R$ in the largest spatial direction. This survives both signs in the cap. A small coordinate may have price above or below the site parameter.
3. [Moments](Moments.md) gives the variance $N_j$ up to constant factors in both possibilities. Every $N_j$ diverges. The cost of an inverse letter divided by the leading size tends to zero even when that coordinate grows very slowly.
4. [Inversion](Inversion.md) uses one phase scale per small coordinate and averages nearly equal prices before taking the alternating factors. Check the full domain in (1), the decay in (2) and the Taylor error in (3).
5. [Extraction](Extraction.md) gives positivity and $S/T\to0$ under the price hypothesis. When $c$ grows, simply dropping the $q$ new active deficits gives a useful source bound at the target parameters. Other cases, including those settled by the finite obstruction alone, need not have a strict comparison.

The theorem leaves the gap or number of exceptions growing with $a$ outside its uniformity. At fixed $q,k$ a common length above $b$ is also possible, and the [earlier reverse argument](../unequal-rows/Reverse.md) leaves the case of even $c>b$ with total excess above $c$ of order $o(a)$.

## Checks

After extracting, keep the sibling directories together. Run from this directory with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric
python3 -B reproduce.py --numeric --inherited
~~~

The default verifies all checksums and repeats the two local exact checks using the standard library. The second invocation adds NumPy and SciPy diagnostics. The last includes the earlier tests, some using mpmath. [Archive builder](package.py).

* [splits.py](splits.py) compares 255 choices of active and bounded coordinates against complete exterior extraction and checks the leading term separately by dual Jacobi–Trudi. In 75 splits there are both active and bounded deficits. In one example the three terms $8,-6,1$ give multiplicity $3$. [Record](splits.txt).
* [cost.py](cost.py) checks the necessary price inequality in 118,086 tests over 762 instances of genuine cap loss. Equality occurs in 1,757 tests. [Record](cost.txt).
* [numeric.py](numeric.py) solves six mixed moment systems with tied main coordinates, a growing small positive coordinate and a growing deficit. It bounds tails omitted from the numerical moment sums and reports scaled variances, covariance eigenvalues and the cost from inverse letters. [Record](numeric.txt).

These are finite consistency tests. Neither numerical convergence nor the checksums verify the asymptotic estimates.
