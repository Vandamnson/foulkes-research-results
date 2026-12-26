# Regularity and the endpoint sectors

Use [the strict case](Proof.md#3-the-two-parities). In a sector of initial size $i$, the old core degree is $i-l$, the new degree before the determinant twist is $i-d$. In this note support on the row side means the image of the dual of the core power.

## 1. A regular preimage

Positive source gives a unit vector with the simultaneous limiting core and row moments $\lim\mu_t/a,\tau$ by [the containment argument](../sliding-window/Fixed.md#1-the-source-moment). The mean old degree is greater than one by (1), so a degree at least two occurs.

At odd $b$ the old degrees present are positive and odd. Apply the [linear-block padding lemma](../adjacent-window/Linear.md#1-statement) on the occupied row supports, or [padding from quadrics](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two) when all occupied degrees are at least two. At even $b$ apply the latter to all positive degrees, which are even, and put any old constant with the same row vector on the new variable alone. The positive degrees carry the entire positive definite old core moment. The last construction is exactly [padding with a constant](../adjacent-window/Geometry.md#1-preserving-the-support-moments), with the constant now allowed a fixed row support line. In all cases the new core entry is one and every occupied row density is preserved. For the separate row support groups the infinitesimal unitary stabilizer has scalar core.

After restoring the determinant factor the core moment shifts by $D$ times the identity. This realizes the desired limiting pair. The connected stabilizer in the true row and core groups still has scalar core, with Lie algebra embedding in the row algebra, as in [the twisted argument](../two-sided-window/Moments.md#1-padding-the-occupied-sectors).

Use a nonzero Hermitian stabilizer direction with scalar core value $z$, and the torus basis of [the negative-subset argument](../two-sided-window/Moments.md#2-negative-subsets). The value on a subset $B$ is
$$
                     w(B)=cz+\sum_{i\in B}(y_i+z)
$$
for row values $y_i$. All supported subsets have value zero and their weighted mean incidence is $\tau$ up to permutation. **At least one** supported subset has size at least $d+2$ by (1), so admits every pair of flips. If no allowed subset has negative value, this one set minimizes over the entire parity class by additivity on disjoint pairs of flips. Every supported set is then also a global minimizer since its value is zero, even when its own two-position deletions would be unavailable. As in the cited proof this contradicts variation of membership or strictness of the opposite-parity distances. Thus some allowed subset is negative.

## 2. A sharper charge at the smallest size

Let $m_0$ be the smallest supported size and let $D_0,D_+$ count negative sets of the allowed parity at size $m_0$ and above that size respectively. The [exchange proof](../two-sided-window/Roots.md) sharpens to
$$
                          n\le3D_0+4D_+                                      \tag{3}
$$
for the number of negative roots. The only issue is a class $C$ of $u\ge3$ positions with identical membership using the deletion and addition procedure of Section 3 there.

For any $u\ge3$ values, let $A$ count pairs of nonzero sum. There are at most $2A$ unequal pairs. To prove this, group positions by absolute value. Between different groups every pair has nonzero sum. Within a nonzero group of size $s\ge3$ with sign counts $p,q$ one has
$$
                         pq\le2\left(\binom p2+\binom q2\right).
$$
Indeed $3pq\le s(s-1)$ by $pq\le s^2/4$ for $s\ge4$, and $s=3$ is immediate. A size-two group of opposite signs contributes one unequal pair with no internal nonzero sum. Each such group meets at least two cross-group pairs and each cross-group pair is incident to at most two such groups. Their number is therefore bounded by the number of cross-group pairs, which have a spare unit in $2A$. Zeros have no internal unequal pairs. This proves the claim.

If $u\ne4$ the two constructions in that proof have disjoint outputs. At $u=4$ overlap requires adding to a supported set of size at least $m_0$, so occurs only strictly above $m_0$. Hence the nonzero-sum pairs cost at most one per output at the smallest size and at most two per output above it. Multiplication by two gives the charge for unequal pairs. In the four-member overlap case there is no single replacement charge on these outputs, since each splits the class into two pairs. The other procedures there cost at most two per set before the single replacement charge. This proves (3).

For $i\ge d+3$ the extra core dimension $P_i-P_{0i}$ is at least $2\binom{f+2}3/3>4$ by the dimension ratio. At $i=d+2$ it is $(f^2-f+2)/2\ge4$ and at $i=d+1$ it is $f-1\ge4$ when that size occurs, since then $b$ is even. Only one of these two sizes is present, and it is at or below $m_0$. Even size $d$, when available, has one extra coordinate. Thus the negative transverse dimension strictly exceeds (3), also when all negative sets have size below $m_0$. Here we used the [orthogonality to the orbit](../odd-support/Geometry.md#4-the-extra-symmetric-coordinates) on the complements of the occupied core supports. The [transverse criterion](../moment-padding/Padding.md#2-a-criterion-at-a-vector-with-symmetries) gives regularity.

## 3. The upper endpoints

For $2\le h\le k-2$ use the [finite-order estimates for sizes $h,h+2$](../two-sided-window/Moments.md#3-avoiding-finite-symmetries) directly. At $h=k$ or $h=k-1$ only $h-2,h$ occur, with new degrees one and three, and $f\ge5$.

At $h=k$ the smaller size has old degree zero. Its row vector in $\bigwedge^{k-2}U$ corresponds by duality to an alternating two-form with determinant factor. If $k$ is odd the form has a kernel vector. In a unitary basis starting with that vector all exterior monomials in size $k-2$ must contain the first position. So do those in size $k$. This gives a row eigenvalue one, impossible. Thus $k$ is even and at least four. At $h=k-1$ already $k\ge4$.

For a nonscalar core of finite order let $D_F$ be the dimension of its conjugacy class. A prescribed eigenspace of cubics misses at least $D_F$ coordinates. For $f\ge6$ use [the ordered pair and cubic count](../fixed-window/Cubic.md#2-avoiding-finite-symmetries). At $f=5$ write $e$ for five minus the largest eigenvalue multiplicity. Then $D_F\le e(9-e)$. The [ordered triple bound](../adjacent-window/Geometry.md#3-finite-symmetries-in-small-dimension) gives loss at least $\lceil20e/3\rceil$, enough for $e\ge2$. At $e=1$ the two-letter cubic count gives $11>8$.

If $2\le h-2\le k-2$, the linear sector supplies the remaining loss. For a nonscalar row matrix with conjugacy class dimension $2J$ the [exchange graph bound](../two-sided-window/Moments.md#3-avoiding-finite-symmetries) gives loss at least $fJ/2>2J$, since each core eigenletter tests one row eigenspace. For a scalar row and nonscalar core the linear sector still supplies a positive loss. Thus together the losses beat the sum of class dimensions, allowing also a scalar core.

The remaining case is $k=4,h=3$. With nonscalar core the four cubic copies miss at least $4(\binom{f-1}2+f)>f^2-f+12$ coordinates. With scalar core and nonscalar row the third exterior power is projectively faithful, giving at least $\binom{f+2}3>12$ missed coordinates. This completes finite-order avoidance in every case, requiring both sectors nonzero for the scalar kernel. $\square$
