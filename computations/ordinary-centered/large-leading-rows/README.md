# Two large leading rows in the ordinary Foulkes comparison

Local research drafts prepared with OpenAI Codex, 15 December 2026. The proofs await independent mathematical review and have no formal verification. The unrestricted ordinary characteristic-zero conjecture remains open in this investigation.

## Results and scope

For $\lambda\vdash ab$ padded to $a$ rows let $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$.

* [Theorem A](Theorem.md) fixes $r\ge2$, $\delta>0$, $C>1$. It gives $S\le T$ for all sufficiently large $a$ whenever $a<b\le Ca$, $\lambda_2\ge\delta ab$ and for some $c\ge0$,
\[
                    (b-a)c+\sum_{i>r}|\lambda_i-c|\le\gamma a .
\]
Here $\gamma>0$ depends on the fixed parameters. This allows a linear number of small changes. There is no numerical value of $\gamma$ or onset in the proof.
* [Theorem B](Theorem.md) permits unbounded $b/a$ and arbitrary second-row proportion in the range where $\prod_{i=2}^{d+1}\max(1,(\lambda_i-c)/b)$ grows faster than $b$. It requires $\liminf(\lambda_{d+1}-c)/b>0$, $d\ge2$ fixed and $(b-a)c+\sum_{i>d+1}|\lambda_i-c|=o(b)$. It also gives conditional conclusions at comparable product.
* The earlier [comparison with smaller leading rows](../disjoint-cycles/Theorem.md), [fixed-gap and bounded-exception result](../reverse-growth/Theorem.md) and [degree-cap transition](../logarithmic-traces/Saddle.md) are included.

## Proof guide

1. [Target](Target.md) keeps the leading row in the homogeneous integral until all ties have been treated. The smaller labels use the [disjoint subset formula](../disjoint-cycles/Subsets.md). Formula (3) gives the target multiplicity including the Gaussian and Weyl factors.
2. [Comparison](Comparison.md) controls a growing change of cap. At zero common length with two positive area fractions, [Interval](Interval.md) gives the sign, including the derivative at the square. In this case a third main row is essential for strictness of that calculation.
3. For odd common length with two positive area fractions, [Boundary](Boundary.md) isolates the minimum of a sum of squared occupancies. On that minimum the argument groups the signed terms by genuine target copies. [Hooks](Hooks.md) sums the costs of all corner removals and treats the possibly small gain at common length one. The delicate step is (7)–(9) of Hooks, where a relative estimate for the individual multiplicities could lose the sign of their difference.
4. When no third main row remains, the proof uses either [the earlier binary estimate at zero](../binary-asymptotics/Connected.md), [the odd binary comparison](../retained-sites/Theorem.md) or the positive even case of Target and Comparison.

## Checks

Keep the directory tree intact after extraction. Run from this directory with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The default checks use the standard library. The inherited run includes earlier numerical scripts requiring NumPy, SciPy and mpmath. [Archive builder](package.py).

* [interval.py](interval.py) verifies 360 rational instances of the optimizer inequality. It also evaluates 80 pairs of minimized integrals and 20 derivatives, including the binary equalities. [Record](interval.txt).
* [corners.py](corners.py) checks 12,996 summed hook bounds and the equal-top decomposition on 11,558 coefficient indices of ten unmarked pairs. These tests concern individual copies in the boundary calculation. [Record](corners.txt).
* [ties.py](ties.py) computes the actual ordinary coefficients at $b=a+1$, equal first two rows, and lower parts $(a/3)$ or $(a/3,1,1)$ for $a=6,12,\ldots,36$. The limiting prediction for $S/T$ from Comparison is about $0.955800$ in both series. At $a=36$ the [exact counts](ties.txt) give $0.951589$ and $0.940025$. These finite checks do not prove convergence or provide a threshold.

