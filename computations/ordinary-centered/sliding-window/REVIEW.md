# Internal review

This is a self-review. The argument inherits the representation-theoretic and geometric dependencies of the [uniform result](../uniform-window/REVIEW.md). Independent mathematical review and formal verification remain pending.

## Sign and degree

Twisting and dualizing below $b$ changes the sign of the site degree. The ordinary mixed character can instead be evaluated by swapping the two alphabets. This interchanges a kernel equation with the same equation in the opposite order. After transposing the excess letters the parity is still that of the reference width plus the exterior row degree. The [ordinary checks](ordinary.txt) use both orientations of each signed shift against direct weight enumeration.

The true core sizes and the true number of sites are used in both degree equations. The intermediate vector obtained by adjoining variables serves only to exhibit the required moments. It need not represent a solution at an intermediate partition. In particular the exact scalar congruence involves $b$, even at a reference smaller than $b$.

## Cases and uniformity

* The [disjoint transfer estimate](../disjoint-transfer/Surplus.md) ensures at least one genuinely short row in a failure, after reducing the gap. The case $t=1$ is retained for strict inequalities. The virtual core at zero shift has dimension $t+l\ge2$.
* A tight opposite-parity inequality forces the neighbors omitting each of the first $j$ positions to occur with positive proportion. This first gives $j\ge l+1$. At equality in this bound the deficit matrix after the odd shift would have core degree zero, so it could not carry the full $j$-row type. This excludes the case. The same matrix test excludes $t=1$ at any tight inequality.
* At fixed gap the actual old ranks are smaller than the comparison ranks in dimension $f-1$. Only the final padding step requires regularity. The finite-order tests use the actual scalar kernel at the target degree. In the two-matrix argument the smallest first-form degree is three, with the old degree allowed to be one.
* With growing gap, an extra single for parity must be chosen directly on the target when the corresponding old degree is negative. The large-support monomial in [the comparison](Proof.md#4-the-comparisons) is separated from all low-support corrections. The initial degrees and the spread overhead stay within the hypotheses of the earlier completion.

The uniform constants follow by negating the conclusion with allowance tending to zero. This does not give a formula for them. The row interval has lower endpoint at least $a+1$. The proof uses $s>0$ both for the scalar kernel and to force the number of sites at fixed core and row sizes. Allowing $s=0$ would require a separate argument.
