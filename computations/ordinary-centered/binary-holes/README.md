# Ordinary comparison for a repeated odd length and two unrestricted rows

Local research drafts prepared with OpenAI Codex, 15 December 2026. These arguments await independent mathematical review. There is no claim of priority or formal verification. The unrestricted ordinary characteristic-zero Foulkes conjecture remains unresolved here.

Let $a<b$, $q=b-a$, $\lambda\vdash ab$ of height at most $a$, padded by zeros, and write
\[
           S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]

**Proposed result.** Along any sequence with $a\to\infty$, if there is a positive odd $c$ such that
\[
       qc+\sum_{i=3}^a |\lambda_i-c|
                   =o\!\left(\frac{\log a}{\log\log a}\right),
\]
then $S\le T$ eventually. The two leading row lengths can vary without further conditions. The number of exceptions, their sizes, the gap and the common length can grow within this bound. For example one can take $q=1$, $c=3$ and a growing number $\lfloor\sqrt{\log a}\rfloor$ of rows of length four after the first two, with all remaining rows of length three. The proposition concerns every legal choice of the first two rows. No explicit onset is given.

**Earlier even case.** At fixed gap, if all but a bounded number of rows are equal to an even $c$ in $[0,b]$, [the previous argument](../critical-count/Comparison.md) gives the proposed eventual comparison with no size bound on the exceptional rows. The odd argument here is independent of those analytic estimates. Both use [the mixed character identity](../mixed-center/Mixed.md).

## Reading the proof

1. [Comparison](Comparison.md) treats fixed data. In the mixed exterior power, replace the uncolored binary sites by the missing binary monomials via exterior duality. The largest tensor degree occurs when all other sites use one additional letter each. At $c\ge3$ the target gains at least four tensor degrees. At $c=1$ the degrees agree, but the two leading permutation coefficients differ unless every row after the first two has length at most one.
2. [Bulk](Bulk.md) takes the binary Weyl difference by averaging a second difference. This treats the center, including tied leading rows. Nonidentity permutation terms are bounded by their pole orders, with the four-factor exception checked separately.
3. [Edge](Edge.md) handles the one-column equality, a three-factor case, and the region near the largest possible binary weights by exact reciprocal products.
4. [Uniform](Uniform.md) makes all three steps simultaneous for growing data. The proof bounds the cost by $(D+2)^{O(D)}$ for a specified total tensor degree $D$. Check especially the lower bound for the uniform sum density derivative and the point at which terms other than the largest tensor degree disappear.

The archive also contains [the earlier finite projection](../simultaneous-sites/Injection.md), [the count transition](../critical-count/Limit.md) and [the degree-cap transition](../logarithmic-traces/Saddle.md). No implication about the kernel of the canonical Foulkes–Howe map is needed in this binary argument.

## Checks

Keep sibling directories in place and run with assertions enabled.

~~~sh
python3 -B reproduce.py
python3 -B reproduce.py --numeric --inherited
~~~

The first checks the manifest and the local outputs, using the Python standard library. The second includes the earlier records including NumPy, SciPy and mpmath diagnostics. See [package.py](package.py) for archive creation.

* [holes.py](holes.py) computes complete binary characters using the exterior recurrence and complementary exterior powers. The [record](holes.txt) has 21,904 legal binary weights across 281 groups at $c=1,3,5$, including 180 independent mixed-recursion multiplicity checks.
* [edge.py](edge.py) tests [the reciprocal identity](edge.txt) in 78,408 coefficients and the actual gap in 180 extreme weights, with 156 positive gaps.
* [bulk.py](bulk.py) tests [the density and difference formulas](bulk.txt) at 1,755 and 1,990 rational or integer data points respectively. At $a=160$ the actual gaps divided by their bulk predictions in the six recorded examples are between $0.972$ and $0.997$.

These finite checks do not certify the universal estimates or threshold.

