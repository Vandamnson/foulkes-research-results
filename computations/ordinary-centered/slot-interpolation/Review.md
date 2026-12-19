# Internal proof review

13 December 2026 · Ordinary Foulkes comparison · OpenAI Codex

## Starting point

I rechecked the shared-coefficient proof in the previous *Tall columns and multiplicity growth in Foulkes' conjecture* draft. Its nine checksums verified and the diagnostic script reproduced its saved output. I found no blocking issue in the following dependencies.

- For fixed graph and fixed total degrees the array $L$ is chosen before varying the products. A replacement contributes a signed monomial because the new columns have their whole support inside the original old set and the matching on the removed labels is unique. Subtracting those edge counts from $L$ leaves the correct transfer margins.
- On the residual multidegree, $D_H^*D_H$ is invertible by the transfer argument and both factors commute with coordinate operations. The preimage can therefore be chosen inside the correct highest weight space. The same extraction $[Z^L]$ recovers all the selected products for that graph.
- The proposed lower bound for a product span comes from projecting the tensor product of exterior powers to its highest summand and averaging a rank-one projector on the unitary orbit. The sum of diagonal entries on a selected subset is bounded by the rank of its projections. The cost of the first flag event depends only on the tolerance. Later conditional concentration estimates can change the size threshold with the graph degree.

The earlier proof required enough columns to cover every short independent set in a graph. The new argument recognizes row supports by a different condition and does not use that earlier proof as a lemma.

## New argument and pressure points

**1. Field of inversion.** Each row of the evaluation matrix defines an average with the same input $F$. If all outputs vanish as polynomials, the vector with entries $F(X_\pi)$ is in the kernel over $\mathbb C(X)$. Evaluating at the sparse matrix establishes that the matrix determinant is a nonzero polynomial. It is unnecessary to recover $F$ from a single value at that sparse matrix. The general theorem divides the dimension lower bound by $b!$.

**2. Recognition of supports of unequal sizes.** If a product survives, preimages of all row supports are hitting sets. A hitting set of size at most $d+3$ contains a support, but it might a priori contain a smaller one. Bijection on the smallest supports and induction by size remove this ambiguity, using the antichain property. The size-two columns of the incidence system encode a rigid tree. Distinctness of the other incidence columns is essential after fixing that tree.

**3. Uniform estimates.** The row construction uses $r$ growing at most on the order of $\sqrt{\log b}$. The bounds $d\ge Lr$ and $\log(n/2)\ge(3/4)\log h$ hold uniformly eventually. In particular the repeated-column bound is at most $b^2(2/n)^r\le b^{-5/2}$. For the intersection estimate the exponent $j\ge d/8\ge Lr/8$ also absorbs the union bound over row pairs.

**4. Avoiding a set.** When the closest row misses just one element outside the forbidden set, treating all rows alike can lose the required probability. Set aside that row. Every other list has at least $d/3$ choices after deletion by the pairwise intersection bound. Each intermediate family satisfies the marginal lemma. The surviving fraction is at least $(1-6/d)^{r(d+3)}$, which exceeds $e^{-14r}$ in the range used. Restore the exceptional row by counting extensions. Completion without replacement costs at worst $e^{-24Lr}$. These factors leave slack in $A=30L$.

**5. Padding.** The first tests may have quite different slot counts. Their maximum is controlled before applying a permutation. A second, much longer list reserves representatives separately for each required order. With the common target vector fixed, the residual capacities are within one percent of the mean. The middle range of the cut inequalities uses the upper bound $b/2$ on all test sizes. The choices of padding for different orders are independent existence statements. Their number never enters a probabilistic union bound.

**6. Complementary columns.** Reversing the rows after inverse transpose converts complements to initial minors. Slot permutations commute with this operation. The common degrees become $t-w_i$. The proof uses one side of the height split at a time. Mixing the two specializations inside the same product would need another argument.

**7. Dimension and thresholds.** Removing arbitrary chosen columns leaves a partition and adds back their heights row by row. The product map is nonzero by leading minors and its target is irreducible for the slot action. Weyl's formula gives the gain from changing the number of slots from $a$ to $b$. Both the $b!$ cost of simultaneous recovery and the number of possible residual weights are included. At the polynomial cutoff one must keep $h\le k$ when passing to complementary heights.

**8. Fractions and exact scope.** The support count in Theorem C uses an explicit exponentially large family of positive source multiplicities. The dimension estimate separately bounds the sum of multiplicities and the dimension-weighted sum. The latter is for coordinate dimension $a$. Neither estimate implies the comparison for an individual omitted shape. The displayed constant makes the asymptotic bound unsuitable for numerical predictions at small $b$.

**9. Independent calculations within this review.** The six-slot rank calculation was repeated with a second determinant implementation that expands the permuted columns directly in their given order. It returned the same residue 133189. The recorded script uses a cache of sorted minors with permutation signs and computes the full determinant in integer arithmetic. The second calculation was a check on sign conventions. The separate plethysm calculation enumerates multiset weights in the symmetric power and alternates against the Weyl denominator.

## Remaining work

This is an internal review of an AI-assisted argument. No independent referee or proof assistant has verified the results. No priority claim is made. The thin shapes and small-gap regime remain the main limitations of this approach.
