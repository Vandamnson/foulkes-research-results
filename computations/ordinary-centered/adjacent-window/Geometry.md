# Regular moments with a linear empty form

Use the [notation and cases](Proof.md#2-reduction-to-a-linear-form-and-higher-forms) of the comparison. Here $f=t+1\ge3$. In the two-matrix case the representations in the target are $F$ and $\operatorname{Sym}^3 F\otimes Z$ with $\dim F=f$. In the interior use all even row sectors of (2).

## 1. Preserving the support moments

Keep the full density on the support of every row sector separately, as in [the separate support argument](../fixed-window/Cubic.md#1-separating-the-degree-zero-row-sector). All nonempty sectors have old degrees at least two. They give a positive definite total old core moment since the empty sector contributes zero there. For the nonempty sectors together use [padding from quadrics](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two). This gives their old core moment with an additional entry equal to their total mass, preserving the separate row densities. It gives only scalar infinitesimal core stabilizers even with the enlarged row groups. A single row support overall is allowed by the pure-power construction there.

Add the old empty mass on the new variable alone, using a vector of squared norm that mass. The new core entry is now one. A stabilizer for the enlarged groups is already scalar on the core by the preceding paragraph. Thus we have regularity in the trace hyperplane. With two matrices the empty mass is positive, and dropping its scalar row group gives regularity on the whole core and $Z$ moment space. Indeed one can solve for the omitted trace as the core trace minus three times the $Z$ trace.

## 2. The interior with few extra copies

Use [the argument for exterior row factors](../odd-support/Geometry.md#3-counting-the-symmetries) from the step with the enlarged row groups. It gives scalar core action on the connected stabilizer and at least one negative even subset for each nonzero test direction by strictness of (3). Write $D_+$ for the number of negative **nonempty** subsets. We sharpen its root bound to
$$
                             n(H)\le5D_+ .                                  \tag{G}
$$
For roots detected by a single nonzero row replacement at most $D_+$ are used, since the empty subset cannot occur that way. The commutator argument cited above puts all remaining roots inside classes of identical membership in the supported subsets. We recall the charge for such classes to check the improved constant.

In a class of size $u\ge3$ let $A$ count unordered pairs with nonzero sum of the shifted weights $h'_i$ of the cited proof. There are at most $3A$ pairs with unequal weights. Indeed for each opposite nonzero pair and each third position, one incident sum is nonzero, giving at most $2A$ opposite nonzero pairs by double counting. For each nonzero sum delete the pair from a fixed supported set containing the class if the sum is positive, or add it to a fixed supported set missing the class if negative. These are negative subsets, nonempty since they split the class. They split no other class. The two operations leave $u-2$ or two members of this class in the set, so their outputs are distinct for $u\ne4$. For $u=4$ there are at least $A/2$ distinct outputs. In this case there are at most $2A$ unequal pairs. To see this, among the six pairs, at most four have zero sum unless all four entries are zero. With exactly four zero sums the entries are $x,x,-x,-x$ for $x\ne0$, giving only four unequal pairs. With three or fewer zero sums $2A\ge6$. This proves a factor of four for all these classes.

A class of size two uses at most one root. The [two-element argument](../odd-support/Geometry.md#3-counting-the-symmetries) produces a negative set splitting it and possibly a second two-element class or part of another class. It is nonempty and can be charged by at most two such classes. It cannot be one of the outputs counted above since those never split a two-element class. Thus the charges on all classes give at most $4D_+$ additional roots. This proves (G).

The orthogonal complements of the actual core supports provide at least $\nabla_i$ transverse copies at every negative subset of size $i$, by [the extra coordinates argument](../odd-support/Geometry.md#4-the-extra-symmetric-coordinates). For $i\ge2$ these numbers are at least $\nabla_2=f(f^2+5)/6\ge7$ by the binomial differences. For the empty set there are at least $f-1$ copies. Thus even if just the empty set is negative the strict transverse inequality holds. This proves regularity on the two full moment spaces.

## 3. Finite symmetries in small dimension

We check avoidance of noncentral finite-order stabilizers as required in [the interpolation argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials). Write $B_3=\binom{f-1}2+f$ for the two-letter lower bound on the number of dimensions outside any one cubic eigenspace of a nonscalar transformation.

**Two matrices.** For a nonscalar finite-order core transformation let $d$ be the largest multiplicity of any one eigenvalue on the core. The condition that the linear form be an eigenvector costs at least $f-d$ dimensions. The full-rank cubic matrix must span an invariant $l$-plane with $0<l< P_2$. By [the fixed-plane bound](../all-pairs/Orbit.md#1-a-choice-of-point) the codimension here is at least the number of cubic dimensions outside the largest eigenspace.

For any prescribed product of three eigenvalues there are at most $f^2d$ ordered triples of basis indices with that product. Of these at most $fd$ are fixed by a specified transposition and at most $f$ by a specified three-cycle. Averaging fixed counts over the six permutations gives at most $(f^2d+3fd+2f)/6$ unordered triples with repetitions. Thus the cubic codimension is at least $f(f+3)(f-d)/6$.

The conjugacy class dimension is at most $(f-d)(f+d-1)$. If $d\le f-2$ then $1+f(f+3)/6> f+d-1$ for $f\ge3$. At $d=f-1$ use $1+B_3>2(f-1)$. This proves avoidance, since there are only countably many finite-order conjugacy classes. A scalar core must fix the nonzero first vector, hence acts trivially. Full rank then gives trivial row stabilizer.

**Interior.** For a nonscalar core the first vector and the pair sector miss at least $1+B_3\binom k2$ dimensions, exceeding $f^2-f+k^2-k$ for $f,k\ge3$. For scalar core and nonscalar row element, the [paired eigenvector count](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials) gives at least $\binom{f+2}3(k-2+\binom{k-2}3)>k^2-k$. Thus the scalar kernel, with core value one and row value of square one, is the only unavoidable symmetry. This proves the claims used in Section 3 of the comparison. $\square$
