# Internal mathematical review

Separate model readers checked the main components of the argument. External mathematical review and formal verification are pending.

## The exact criterion and its application

The transpose of a contraction wedges on the left. The sign $(-1)^{d_j}$ from the volume identification is independent of the assignment. Reversing columns restores their order. The projection to products of minors is injective on the Cartan component by irreducibility and nonvanishing on initial wedges. A product of distinct first-letter derivatives uses each minor once, giving exactly the monomial ideal (2).

The Koszul shifts are $r+t$. The cohomology degree is $r-1$, so the shifted first entry must strictly exceed the entry originally in position $r+1$. For $t<h$, at least $h-t$ complementary columns have height at least $M-N+t+1$, forcing the opposite inequality. The extra letter allows the comparison also at $r=M$. The obstruction outside (1) kills every assignment separately.

The scalar calculation needs just one complementary site missed by one enlarged determinant. The last marked column provides it since $d_h\le g$ and every surviving term uses at least one marked site in that determinant. Differentiate the new endpoint of the path first, then work back to the original four sites.

## The height argument

The centered argument needs surjectivity only for adjoining zeros on unrestricted symmetric functions, where extending a power-sum expression and projecting to the highest type suffices. The use of $G$ as a functional on exterior products is valid because a Cartan projection is onto and averaging reaches all symmetric highest vectors. The tests use simultaneous coverage by the selected factors alone, allowing the other factors to remain arbitrary by linearity.

For $B=a+k$, $q\le a-k$, the number of short columns is $p=B-q\ge2k$. Keeping at most $r=p-k$ uses per site in the short factors ensures the degree test regardless of the other factors. In the scalar polynomial description the cap is equivalent to the common kernel of $\partial_{t_i}^{r+1}$. Homogenizing at the cap gives the binary highest space of site multidegree $(r,\ldots,r)$. Cauchy decomposition and the initial minor product give spanning by monomials in first-row entries and two-row determinants. Exactly $p$ determinants occur because the degree in the second letter is $p$. After dehomogenizing they are the claimed products of differences. Dualizing the intersection of the kernels gives precisely (3), with coefficients in the dual of the other tensor factors.

The expansion (4) allows arbitrary coefficients at the start. Uniqueness is unnecessary. Choose a largest occupied degree $t$ of a projected component. The $t$ edges avoiding $z$ retain some nonzero value by polarization and spanning of $H_z$. There are at least $n-1\ge a\ge H+1\ge k+2$ outside labels, so even after excluding the common endpoints of these edges there remain at least $t+1$ choices of distinct star endpoints. For $z'\ne z$ at least $t+1$ of the chosen $2t+1$ edges avoid $z'$. This kills every summand at $z'$ because at most $t$ arguments can go into its projected component. The $t$ edges avoiding $z$ must all go into that component for the surviving term at $z$. The two-star case for $t=0$ also isolates the desired pure power. The free degree $m$ is positive even at $p=2k$, $t=k-1$.

The exchange identity applied in a free slot forces divisibility by $\ell_z$ in every exterior covector argument. Thus contraction uses the whole kernel of the map to $\bigwedge^{c_j-1}H_z$. In the covering test all chosen auxiliary short factors are free to stay fixed because the remaining $m$ short coordinates and the nonsingleton products suffice to cover more than $a$ labels whenever their original union exceeds $a-m$. Every pure coordinate vector has nonzero $\ell_z$ evaluation. The bound $a-m\le q+k-1$ follows in both branches, using $k\ge2$ at $t=0$.

The contracted evaluations on $O$ are multiples of difference wedges. They span, and the maximum nonzero union size is at most $q+k-1\le a-1<|O|$. Replacing a set with no private label using a point outside that union would increase its size in every expanded term. Each of the $q-1$ other sets therefore contributes a distinct label outside one set of size $H$, contradicting the upper bound when $H\ge k+1$. No estimate in this argument requires the final gap to be one.

## Combining the bounds

For the second alternative in (B), only boxes in the first $q$ rows of $\nu$ matter. A violation $i+c>q+g$ must occur in a column $c>g$ and is equivalent to failure at $j=c-g$ in (4). The inequality persists as $g$ increases. The initial pair for (A) automatically has $B+q\le2a$ once $B\ge a+3$. The cases of width $a+1$ and $a+2$ are covered by the cited comparison drafts.

The comparison test uses centered characters as in [the preceding draft, Section 5](../squarefree-wedges/Proof.md#5-finite-verification-and-telescoping). The exceptional endpoints with $B=q=a+1$ require inclusion and exclusion through every full row. The first implementation of this additional check stopped after two, which the direct test caught at $(a,b)=(4,5)$ and shape $(5,5,5,5)$. In the corrected calculation, removing $j$ excessive factors at cap $a$ requires $j$ rows of length $B$ and each factor has degree $B$. In the exterior power of $j$ such factors the rectangle $(B^j)$ occurs for $j\ge2$ precisely when $B$ is odd, by the permutation character of the determinant power. Deleting that rectangle leaves the subsequent rows. These terms have alternating signs, as implemented in the check. The proof at this endpoint uses the separate first-width result. The correction concerns the supplementary numerical test.
