# Internal review of the nonlinear-site construction

[Manuscript](Comparison.md) · [PDF](output/pdf/Nonlinear-sites.pdf) · [Reproduction](README.md#reproduction)

This record covers a self-review and reproducible tests. Independent mathematical review and formal verification are pending.

## Mathematical checks

1. **Scope of the minimum.** The minimum in Section 2 applies to a homogeneous positive-site quotient at fixed high multiset. Lifting to ordinary multiplicities uses [the earlier character calculation](../degree-shift/Comparison.md). The result does not control how many nonlinear sites occur in an arbitrary lift. The input multiplicities are the terms $X_d$ from [the earlier obstruction](../linear-limit/Obstruction.md).

2. **Independence of repeated degrees.** The block coefficient selects a maximal number of nonsingletons. With one such position per block it distinguishes multisets, even when several blocks use the same degree. On a block of size three the square of the lowering operator is used through its full injective range. The two individual moves need not separately be injective on the entire intermediate weight space. The factor for a repeated new degree comes from polarizing one symmetric power.

3. **The extra site.** The total deficit at $r+1$ is at least $c-1$. The 512 variable deficits consume at most $c/2$, so the four balancing deficits are strictly larger than every variable one. After removing them and subtracting the correct number of padding zeros, the variable multiset is recovered even when it itself contains zero.

4. **Uniform changes of old degrees.** In each step of Section 3 the cutoff must be absent in the current list. This allows inversion from the changed degrees at most that cutoff. New cutoffs are selected after earlier steps. Consequently the forward count is a product of lower bounds on successive numbers of choices. In the reverse count all cutoff sequences are allowed. No simultaneous block of missing consecutive integers is assumed.

5. **Degree conservation.** The changes to the old list use $A$ powers. If the new list contains $u$ sites their combined degree is $M+l-A+u$, leaving $k-l-u$ singleton powers. The donors still exceed $c/4$, and each total per new group is below $c/8$. Dominance is applied before polarization into equal groups.

6. **Counting overlaps.** At fixed $t$ the output high end recovers $\gamma'$ and the low end recovers all freely chosen counts. The cutoff sequence then gives $\gamma$ and $M$. The remaining list $\sigma$ has repetitions, so the factorial saving in (9) is taken only after turning it into a strictly increasing list. Once $\sigma$ has been selected the value of $p$ is forced. The possible reuse of the same target at different $t$ is accounted for by the geometric series.

7. **Small support.** The slice at zero linear brackets in Section 6 applies before splitting the entire small-support piece into its individual support counts. For larger support we use the leading images and then project to the part with many nonlinear sites. The kernel of that projection is bounded by the full monomial spaces on the remaining profiles. The proof does not assert that the projection itself is a translation invariant.

8. **The residual part.** The [additional double](../sparse-increments/Blocks.md) and [surplus estimate](../sparse-increments/Surplus.md) supply (12). The parameter in the surplus estimate is $i-1$ and the ordinary output degrees used in its proof are at most $5H+4$. The bound on $D_i$ required to deduce the ordinary comparison is not established here. In particular, the proof of the minimum does not settle every three-row comparison.

## Reproducible checks

* [Minimum](minimum.txt) uses exact binary weights on 432 output profiles, 1,041 comparisons with the full site increment and 16,016 endpoint checks. Schur multiplicities of the full increment use [Weyl extraction](../polarized-quotient/mixed.py). The smaller examples use only the local block and lifting inequalities.
* [Construction](construction.txt) uses compressed integer counts, including a profile with the maximal number of copies of degree two, an occupied cutoff boundary, repeated large degrees and a donor much larger than $a$. It constructs 144 profiles and reverses 479,232 steps. It checks the remaining ambiguity in $\sigma$ by testing the forced $p$ for a specified $\sigma$.
* [Bounds](bounds.txt) verifies 3,240 combinations of the degree and gain margins, 100 factorial estimates and 200 numerical instances of the reduction. These evaluate integer inequalities and do not construct large representation matrices.
* [Support](support.txt) computes the joint kernel of both transverse derivatives and letter raising on the full site space. A coefficient at a marked monomial comes from a unique original monomial. Several choices of mark for a given word have the same support statistics. Ordering the variables first by whether a mark occurs, then by support and nonlinear count, makes the dimension of each successive projection the number of free columns in the corresponding suffix. A second order checks injectivity of the slice on the bottom piece. The total marked dimensions are checked separately by Weyl extraction. The small cutoffs in this diagnostic test the filtration identities and do not meet the asymptotic size requirements of Theorem 3.
