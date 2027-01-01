# Repeated extraction with one omitted donor in even degree

Let $d\ge4$ be even. Work over $\mathbb C$ on $d+1$ alternating slots of degree $d$, writing $D_{u,J}=\prod_{i\in J}E_{ui}$ and $E_{ui}=u\cdot\partial_i$. Take a nonzero highest vector $A$ of type $\lambda$ with $D_{u,[d+1]}A=0$. We use the [odd alternating theorem](../alternating-critical/Proof.md), [critical height](../critical-height/Height.md) and [full height](../critical-factor/Descent.md). At height at most two the source is the binary rectangle. At height at least $d$ the cited results leave only the height-$d$ rectangle for even $d$. We may therefore suppose
$$
                        3\le m=\ell(\lambda)\le d-1.
$$
Let $P$ be the greatest power with $E_{xy}^P A\ne0$ for distinct old slots $x,y$. It is independent of the ordered pair by alternation. The two-slot labels are $(d+p,d-p)$ with $p$ odd by the exchange sign. At equal weights the largest such $p$ is exactly $P$. In particular $1\le P\le d-1$.

## 1. The repeated transfers and their local labels

Leave $x$ out and write $I=[d+1]-x$. For $s\ge1$ let
$$
       Y_s=\prod_{j=1}^s D_{u_j,I} A,\qquad
                 C=\{x,u_1,\ldots,u_s\}.
$$
All $s$ receivers are fresh. Each transfer $E_{u_jx}$ kills $Y_s$ by the initial equation. The two relevant degrees are both $d$, so the opposite transfers also kill it. Their commutators give every off-diagonal transfer on $C$. Thus $Y_s$ has determinant character of power $d$ on $C$, and the remaining $d$ donors all have degree $d-s$.

For any $y\in I$, every type of $Y_s$ on $C+y$ is
$$
        (d+p,d^s,d-s-p),\qquad 1\le p\le \min(P,d-s),\quad p\text{ odd}.       \tag{1}
$$
Here $d^s$ in a partition denotes $s$ copies. Branching from the determinant on $C$ first gives this list without the bounds by $P$ or parity and allowing $p=0$. To see the extra restrictions, project
$$
         Z=\prod_{j=1}^s D_{u_j,I-y} A
$$
to the chosen type on $C+y$. This projection is nonzero because $Y_s=(\prod_j E_{u_j y}) Z$ and all these transfers are internal. Write $Z'$ for the projection and twist by $\det^{-d}$ on $C+y$. Its weights on $x,y$ are zero, those at all receivers are $-1$. It alternates in $x,y$, and
$$
              E_{u_j x}E_{u_j y}Z'=0
$$
for every $j$. Indeed these statements hold before projecting and the equations commute with the projection.

Take $p'$ greatest with $E_{xy}^{p'}Z'\ne0$. Then $p'\le P$ since the initial transfers in $Z$ commute with $E_{xy}$. On each triple $x,y,u_j$ use the [one-receiver calculation](../critical-factor/Pair.md#1-one-receiver) with the alternating exchange sign. Its traceless model gives types $(a,0,-a-1)$, exchange sign $(-1)^a$, and largest nonzero power exactly $a$ on each nonzero solution of that type. Thus $p'$ is odd. For every $j$ the vector $E_{xy}^{p'}Z'$ belongs to type $(p',0,-p'-1)$ on that triple. In particular all raises into $x$ kill this vector, since the $x$ weight is already $p'$ in every triple. In an irreducible type on $C+y$ the space killed by these raises has $x$ weight its first part, by taking a highest vector for the other slots. This proves $p=p'$ and hence (1).

View the slots as letter covectors. At any fixed independent values of $C$, the polynomial $Y_s$ in $y$ vanishes to order at least $d-s-p_{\max}$ on the span of $C$, where $p_{\max}$ is the largest allowed index in (1). Indeed in type (1) every polynomial is in the $(d-s-p)$th power of the ideal of maximal minors of the matrix on $C+y$, by the highest-minor construction and matrix Cauchy. Each such minor is linear in $y$ and vanishes on the indicated span.

Consequently if $Y_s\ne0$ then
$$
    m\ge s+1,\qquad \lambda_{s+1}\ge d,\qquad
    \sum_{i>s+1}\lambda_i\ge d(d-s-p_{\max}).                            \tag{2}
$$
The first two statements use the determinant on $C$ and branching. For the last, the highest polynomial remains nonzero with $C$ the first $s+1$ coordinate vectors. Indeed the determinant character allows any change of basis in $C$, and simultaneous lower triangular unipotent matrices on the coordinate vectors, preserving a highest polynomial, reach every subspace in the open graph chart. At this specialization all $d$ outside donors require at least $d-s-p_{\max}$ letters beyond these coordinates. In particular at even $s$ the right side of (2) is at least $d$.

## 2. The second transfer survives

If $Y_2=0$ then $Y_1$, holding $x,u_1$ fixed, belongs to the alternating critical kernel on $I$ in degree $d-1$. The [odd theorem](../alternating-critical/Proof.md) applies. Since the chosen highest polynomial uses only the first $m<d$ letters, $Y_1$ is binary on $I$. Thus every three-column minor of derivatives on $I$ kills it. Such derivatives commute with $D_{u_1,I}$. After differentiating $A$, the three affected donors have degree $d-1$ and all others have degree $d$. The transfers can be cancelled, taking the three affected donors first since $d-1\ge3$. Thus every such derivative kills $A$. Varying the omitted slot gives all three-column derivatives, impossible for $m\ge3$ by [the minor criterion](../alternating-critical/Residue.md#2-keeping-one-donor-in-reserve).

In particular $m\ge4$, $\lambda_3\ge d$ and $\sum_{i\ge4}\lambda_i\ge d$. This already settles $d=4$.

## 3. Excluding the largest pair

Assume $d\ge6$ and that the proposed even critical classification has been established at $d-2$. Suppose $P=d-1$ and set $J=I-y$, $g=E_{xy}^P A$,
$$
                 G_j=\prod_{i=1}^j D_{u_i,J} g .
$$
Then $G_2\ne0$ since there are $d-1$ donors of degree initially $d$ and then $d-1$. We claim that $G_2$ on the four slots $x,y,u_1,u_2$ has the sole untwisted type $(2d-1,2d-1)$, and that $G_3=0$.

Indeed at $j=2,3$, twist by $\det^{-d}$ and use the argument of §1 if $G_j\ne0$. The largest pair exponent before applying $E_{xy}^P$ is exactly $P$, so the first part on $x,y,u_1,\ldots,u_j$ is $P$, the slot $x$ is highest, and the pair type on $y,u_i$ is $(0,-P-1)$ for every $i$. In the [three-receiver argument](../alternating-critical/Three.md#2-a-constraint-on-successive-rows) the conditional Casimir test on $y$ and two receivers allows only $(0,0,-P-2)$ or $(P,-P-1,-P-1)$, independently of parity. Here the former is impossible since $-P-2<-d$. Thus the latter is forced on every triple of this kind. Undoing the twist gives the desired type for $G_2$. For $j=3$ the final interlacing contradiction of that argument uses only $P\ge2$ once this triple type is forced. This proves the claim.

Consequently $G_2$ is in the degree-$(d-2)$ critical alternating kernel on $J$. The induction hypothesis allows only binary types and $((d-1)^{d-2})$. The latter cannot occur. Indeed the two-row type on the complementary four slots, multiplied by a type of width $d-1$, gives $\lambda_3\le d-1$ by the Littlewood–Richardson rule, contrary to §2. Equivalently each of the $d-1$ columns of that type can add at most one box to the third row.

So $G_2$ is binary on $J$. Cancelling after three-column minor derivatives as in [rank recovery](../alternating-critical/Residue.md#2-keeping-one-donor-in-reserve) yields that $g$ is binary on $J$. Its pair on $x,y$ has type $(2d-1,1)$, and hence the whole type has at most four rows. In fact $\lambda_4\le1$. Indeed the pair type is a summand of $S^{2d-1}V\otimes V$. A horizontal strip on a binary type creates at most a third row, then just one box remains. This contradicts $\sum_{i\ge4}\lambda_i\ge d$ from §2. Thus $P\le d-3$, and the same pair decomposition shows that $A$ vanishes to order at least three whenever any two donors become proportional.
