# Review record

Internal review of [A transfer action on the finite Foulkes correction](Comparison.md), 19 December 2026. Independent mathematical review and formal verification are pending.

## Dependencies and range

The [binary calculation](../binary-stability/Comparison.md) supplies the stable spaces, the earlier source injection, the finite signed series and the $L\le0$ comparison. The [preceding draft](../binary-correction/Comparison.md) supplies the idea of deleting a free row and the paired substitution. Both are explained again in the present proof. The new argument uses the full excess alphabet.

For $L>0$ and $\sigma_1\ge L+5$ we have $v\ge h\ge L+5+r$, hence $b=2w-1-L\ge w+1$. The finite formulas apply on both sides. The equality $D=r+3v-L=c+2-e-\sigma_1$ uses $v-h=2-e$. The lower bound $D\ge2$ follows from $\lambda_{a-1}\ge e$. The conclusion concerns ordinary multiplicities. There is no rank claim for the canonical Foulkes–Howe map.

## Points checked

1. After removing the free $Z$ row, every occurrence of $Z$ has cost at least one per letter, even in the numerator. Pieri and branching agree because $\sigma_1\ge L$. Specializing only $Z_0$ leaves the free $X$ generators. At $t=1$, the costs for $u=0,1,2,3$ are respectively $0$ through $6$, $2$ through $6$, $4$ through $6$ and $6$. In particular the contraction removes the cost-four copy at $(1,1)$ before grouping. At $t\ge2$ permuting exponents gives the desired character on three letters. This is an identity of weight multiplicities.
2. The swap on every factor is $(-1)^m g$. Multiplying the signs on a multidegree gives $(-1)^{r+v}$, even when several factors are symmetrized. The total spin parity can vary. At weight zero one must retain just the copies with $J-D$ even. At $e=2$ the second channel uses every $J\ge D+1$ exactly once. Its auxiliary exponents keep it separate from the weight-zero channel.
3. In the proof of Lemma 3 the grid equations prevent spurious terms past the end of a chain. Each conversion to the next binomial degree has a cofactor of degree at most $d-1$. This degree bound is needed in the induction. When the slice has distance at least $d+6$ from both ends, removing one coordinate reduces either distance by at most six. When the degree drops to zero, vanishing on a residual slice means the specialization is identically zero.
4. The projection in Corollary 4 keeps positions simultaneously for the entire sum of high spins. In the tensor realization of a ternary power each occurrence of the first deficit letter contributes exactly one to the distance from the ends. At $t=1$ that distance is $3-u-|m_i|$. Both embeddings preserve this grading term by term, so injectivity descends to symmetric tensors and the smaller highest spaces.
5. The budget for the shear substitutions is $2\sum\lceil u/2\rceil$. For $(u,t)=(2,0)$ its contribution is two, which agrees with $2(u+t-1)$. For $t\ge1$ the bound follows from $\lceil u/2\rceil\le u$. Balance gives $p\equiv v+e-r\equiv\sigma_1$ modulo two. After setting the mixed quadratic generators to zero, terms with no extra purely primed quadratic recover the original monomial upon removing $W$. This works across different $p$ and different factor counts.
6. A retained monomial with no quadratic generator must have at least one factor linear in $X$. Otherwise $d<0$. If all those factors had $s=2$, they would use at least $2n_1-r$ first deficit letters while the projection permits at most $n_1-3r$. The earlier source uses only $s=2$ at $t=1$. The substitution changes no internal bidegree and every extra factor has $t=0$.
7. In Section 7 the source determinant uses $2m+2$ deficit letters. The extra bracket uses the remaining $2n-2m-2$ and has core degree three. Both determinants have the square of the determinant character by congruence. The proposed high vectors have distinct spins with $J-D=2(n-m-4-j)$. Their contribution is at least $n-m-3$.

## Reproducible checks

The [chain matrices](chains.py) are integer matrices of divided powers. Full column rank modulo the checked prime $1000003$ certifies full column rank over the rationals. The grid includes nonsymmetric choices of caps. One central slice retained 3,130 of 9,331 positions and all 21 columns remained independent.

The [weight computation](strings.py) builds the weights from the new modes and applies the two smaller Weyl differences. For $L=2,4,6$ it compares against the separate [signed series](../binary-stability/correction.py) at $\sigma_1=L+5$ for tails of size at most two and excess partitions of length at most two. Among 228 comparisons, 122 losses are positive, all below the threshold of the preceding draft.

The [swap computation](swap.py) checks ranks against spin counts for all three auxiliary degrees on 130 tensor cutoffs. Its finite examples use one row in each smaller partition, $e=0$, $h=L+6$, $v=L+8$. The earlier [finite extraction](../binary-correction/finite.py) computes $S,T$ before the signed reduction and $A,B$ by separate monomial counts. In particular the test at $b=57$ gives $S=A=14639$, $T=109108147$ and $B-T=269$. These finite examples have a different excess partition from Section 7. See the [records and commands](README.md#reproduction).

The tests address the stated finite grids. They do not verify all highest spaces, the unrestricted conjecture or the earlier papers independently.
