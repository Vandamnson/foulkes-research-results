# Consecutive powers at odd width

Use the [notation of the even comparison](Proof.md#1-comparison-at-both-parities) except that $b=a+1$ is now **odd**. This is a proposed proof, pending independent mathematical review and formal verification.

**Theorem 2.** The same conclusion (1) of Theorem 1 holds for $b$ odd.

## 1. Positive row sectors

Make the same [initial reductions](Proof.md#2-reduction-to-a-linear-form-and-higher-forms), which did not use parity until the site model. In (2) the site parity becomes $1+i\bmod2$. The commuting initial sectors on $U$ have all odd degrees $i$. The normalized distances (3) are at least one for every **even** subset. We may assume
$$
                              \lim J/a>1 .
$$
Indeed $J$ is the entire excess over $b$ as all omitted parts are below $b$. When $J/a\to1$ the [uniform increment](../directional-lift/Directions.md#1-a-common-bound-at-both-parities), Corollary 2, applies. The empty subset gives $J/a\ge1$ in the limit. This excludes $k=0,1$ and also $k=2$ by the opposite inequality from the full pair. In particular some initial sector of row degree at least three has positive limiting mass, since all but $o(a)$ of the letter cost is on the commuting sectors.

If equality holds for an even subset, take the first $j$ indices of its size. At $j=2$ use [the joint pair pivots](Joint.md). For $j\ge4$ the shifted absolute cost at $b+j$ is $a+o(a)$ by [the reference identity](../fixed-window/Proof.md#4-all-equality-cases). When $j\ge t$ omit $j$ rows and apply [the two-sided result](../odd-dual/Proof.md#1-statement). For $j<t$ use [the padding comparison](../moment-padding/Proof.md#1-result), Theorem 2, since the deficit at $b+j-1$ is at least $a-t-\gamma_1$.

## 2. Regular moments for the strict interior

Suppose every distance inequality is strict. The two commuting representations are
$$
           \bigoplus_{\substack{1\le i\le k\\ i\ {\rm odd}}}
                    \operatorname{Sym}^{n+i} F_v\otimes\bigwedge^i U ,
                            \qquad (v,n)=(t,0),(f,1).
$$
As in [the earlier interior estimate](../odd-support/Proof.md#3-proof-of-proposition-2), simultaneous containment on a positive source gives a unit vector with the prescribed limiting core and row moments. The former is positive definite by the bottom reduction. Enlarge the row groups on each support and apply [the linear-form lemma](Linear.md#1-statement), using the positive higher mass of Section 1. This gives the exact new core entry one with unchanged row densities. In particular the connected unitary stabilizer upon returning to the exterior row representation has scalar core.

Use [the negative subsets argument](../odd-support/Geometry.md#3-counting-the-symmetries). Write $D_1,D_3$ for the counts of negative singleton sets and negative sets of size at least three respectively for a given nonzero test direction. At least one count is positive. The argument of [the even case](Geometry.md#2-the-interior-with-few-extra-copies) gives
$$
                            n(H)\le3D_1+5D_3 .
$$
Here are the refinements for singletons. Besides the first root charge of at most one per negative set, a singleton can arise from a class of size two with at most two charges, or by deleting a pair within a class of size three. In the latter case the produced subsets are distinct and there are at most twice as many unequal pairs as pairs of nonzero sum. Indeed if only one pair has nonzero sum, two of the three entries coincide, and the other cases are immediate. A singleton splitting a class of size three cannot split a two-element class as well. Classes of size four or greater in that construction always leave at least two positions in the class. This proves the stated count.

In degree one there are at least $\nabla_1=\binom{f+1}2-(f-1)\ge4$ transverse copies per singleton. In all higher odd degrees there are at least $\nabla_3=\binom{f+3}4-\binom{f+1}3\ge11$. As in [the transverse argument](../odd-support/Geometry.md#4-the-extra-symmetric-coordinates) these bounds hold in the orthogonal complement of the actual orbit since all core directions have zero character and row directions use only the occupied core supports. This proves regularity.

## 3. Exact weights and estimates

For a nonscalar finite-order core transformation the two-letter strings in degree two and four respectively miss at least $f-1$ and $B_4=\binom f3+\binom{f-1}2+2(f-2)+2$ dimensions per row eigenvector in those sectors. Thus the missed dimension is at least
$$
                    (f-1)k+B_4\binom k3\ \ge\ f^2-f+k^2-k .
$$
Equality in this numerical estimate is possible only at $f=k=3$. There the conjugacy class is smaller than this bound unless the core has three distinct eigenvalues. With three distinct eigenvalues choose two with eigenvalue ratio of order at least three. On their degree-two string at most one of the three monomials belongs to a given eigenspace, improving the bound. For scalar core and nonscalar row use the row eigenvector pairing in degrees one and three. This misses at least
$$
                    \binom{f+1}2+\binom{f+3}4\binom{k-2}2\ \ge\ k^2-k .
$$
At the only numerical equality $f=k=3$ either the row class has smaller dimension or its three eigenvalues are distinct and at least two rows of singles are missed. Hence [the interpolation argument](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials) applies. Here the scalar kernel is $(z,z^{-2})$ with $z^2=1$.

Take $R_0,R$ as in [the even counts](Proof.md#4-counting-the-two-sides), summing over **odd** $i$ now. Use the maximum free residual dimension $N$ at the prescribed later highest types and at fixed count and defect. Since the core label can be imposed directly and the initial exterior choices are bounded, $S\le C N a^{R_0}$. Use [the lift with triples](../odd-support/Lift.md) at $s=1$. We check the small degrees. The first two singles can be coprime quadrics, the first a nonsingular quadratic, giving the required product and derivative ranks. The two pure quartic columns on triples exist. For $f,k\ge3$ the list and copy inequalities there hold since
$$
    \binom k2\left(\binom{f+2}3-2\right)>kf,\quad
    k\nabla_0=k(f-1)\ge f,\quad k\nabla_2\ge f,\qquad
    \binom k2\min(\nabla_1,\nabla_3)\ge k .
$$
All uses of the degree in that lift are through these systems, nonnegative site degrees, the fixed denominator costs and the grading. The parity of defect can therefore be chosen to equal that of $J-b$. This is the required scalar condition by the identity in [the earlier count](../odd-support/Proof.md#3-proof-of-proposition-2) at $s=1$.

Multiplying by the free products on all retained sectors and using interpolation now gives
$$
                     T\ge c N a^{R-\lceil k/2\rceil-f^2-k^2}.
$$
Here even the unsharpened Cauchy loss suffices, since
$$
        k\nabla_1+\binom k3\nabla_3 >\lceil k/2\rceil+f^2+k^2
$$
for $f,k\ge3$, starting at $23>20$ and increasing by the binomial differences. This excludes the strict interior and proves Theorem 2. $\square$
