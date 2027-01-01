# From one omitted donor to two

Work over $\mathbb C$ with $E_{ij}=v_i\cdot\partial_{v_j}$.

**Lemma.** Let $d\ge2$ be even. Suppose $K$ has degrees $d,d$ in $x,y$ and $d-1$ in each of $w_1,\ldots,w_r$, $r\ge1$, symmetric in $x,y$ and separately symmetric in the $w$'s. Assume
$$
                E_{u,x}E_{u,y}K=0
                        \qquad(u=w_1,\ldots,w_r).                 \tag{1}
$$
Then
$$
                  \left(\prod_{i=1}^r E_{w_i,y}\right)K=0
                       \quad\Longrightarrow\quad K=0.             \tag{2}
$$
Arbitrary spectator variables are allowed.

Twist the slot representation by $\det^{-d}$. The slot weights are now $0,0,-1,\ldots,-1$. The off-diagonal operators are unchanged, and swaps act as before since $d$ is even. We will use the highest weight rule for a first slot. In an irreducible module, a vector killed by all raises into that slot has first weight equal to the largest part. Indeed the space of such vectors is stable under changes of the other slots and a highest vector there is globally highest. The remaining type is the highest weight with its first part removed.

## 1. One receiver

Restrict to $x,y,u$ for just one $u$. The types supporting $K$ in this block are
$$
                  (p,0,-p-1),\qquad p\ge0\text{ even}.             \tag{3}
$$
On the solutions of (1) of this type, $E_{x,y}^p$ is injective and $E_{x,y}^{p+1}$ is zero.

Indeed $E_{u,y}$ is injective on the initial weight by the two-slot strings. The image is killed by $E_{u,x}$ at equal degrees in $x,u$, hence also by its opposite. It transforms trivially on these two slots in the twisted convention. Branching through $(0,0)$ gives the shape in (3).

Use the model with variables $X_i,Y_i$ for the standard representation and its dual. The module is the bidegree $(p,p+1)$ part of
$$
       \mathbb C[X_i,Y_i:i=x,y,u]\Big/\left(\sum_i X_iY_i\right),
 \qquad E_{ij}=X_i\partial_{X_j}-Y_j\partial_{Y_i}.
$$
Indeed the highest product $X_x^pY_u^{p+1}$ survives and the dimension after subtracting the multiples of the relation is the Weyl dimension for (3). Put $T_i=X_iY_i$. The initial weight consists of
$$
                    Y_u F(T_x,T_y),\qquad \deg F=p ,
$$
where $T_u=-T_x-T_y$. The operator in (1) on this expression gives
$$
                 X_uY_xY_y\,\partial_{T_x}\partial_{T_y}(T_u F).
$$
The quotient is a domain and $T_x,T_y$ are algebraically independent in it. Thus $F$ is a multiple of
$$
                 (T_x^{p+1}-(-T_y)^{p+1})/(T_x+T_y).
$$
This has exchange character $(-1)^p$, giving the parity. On $T_y=-T_x$ the quotient is $(p+1)T_x^p$. Taking $E_{x,y}^p$ differentiates $F$ by $(\partial_{T_y}-\partial_{T_x})^p$ and multiplies by $(X_xY_y)^pY_u$. This proves the claims.

## 2. Two overlapping pairs

Suppose a vector $v$ has weights $(-P,-1,-1)$ at $y,u,w$, where $P>0$ is even, and is symmetric in $u,w$. If its restrictions to $y,u$ and $y,w$ are both supported on $(0,-P-1)$, then it belongs to the type $(0,0,-P-2)$.

Project to one irreducible of these three slots containing a nonzero component. The operators
$$
              C_{ij}=(E_{ij}E_{ji}+E_{ji}E_{ij})/2
$$
for $y,u$ and $y,w$ act by scalars on this vector by the two-slot Casimir. The sum of the three pair operators is scalar on the weight space, by subtracting the diagonal squares from the quadratic Casimir of $\mathrm{GL}_3$ and dividing by two. Consequently $C_{u,w}$ also acts by a scalar on the vector.

Take the Gelfand–Tsetlin basis along $y,u,w$. At the given weight the bottom entry is $-P$ and the middle row $(a,c)$ has $a+c=-P-1$. The vector has only the middle row $(0,-P-1)$. The allowed first entries $a$ are consecutive by interlacing. On this interval $C_{u,w}$ connects each row to each adjacent row with nonzero coefficient. Indeed it differs from $E_{23}E_{32}$ by a diagonal operator. For $(a+1,c-1)$ the unique path lowers $c$ and then raises $a$. For $(a-1,c+1)$ it lowers $a$ and then raises $c$. Each intermediate row interlaces if both endpoints do, and the two coefficients are nonzero by [Molev, Theorem 2.3, (2.6)–(2.7)](https://arxiv.org/pdf/math/0211289#page=11). Thus the indicated middle row is the only one.

Write the top row as $(q,-h,-P-1-s)$, where $q,h,s\ge0$, $h+s=q+1$, $h\le P+1$. If $1\le h\le P$, the middle row $(-1,-P)$ also interlaces. If $q,s>0$, then $(1,-P-2)$ does. This leaves the asserted type and the alternative $(P,-P-1,-P-1)$. In that alternative the representation is $\det^{-P-1}\otimes S^{2P+1}\mathbb C^3$. Its indicated weight is represented by the monomial $y u^P w^P$ times the determinant twist. Exchanging $u,w$ acts by $-1$ since $P$ is even. This excludes the alternative.

## 3. All receivers

If $K\ne0$, let $P$ be maximal with $L=E_{x,y}^P K\ne0$. For **each** receiver $u$, Section 1 shows that $P$ is even and $L$ has type $(P,0,-P-1)$ on $x,y,u$. Indeed distinct summands of that restriction are preserved by $E_{x,y}$, so the largest surviving exponent is exactly the largest $p$. The $x$ weight has reached $P$, so all raises into $x$ kill $L$. On $y,u$ the vector $L$ is supported on $(0,-P-1)$.

Suppose first $P>0$. On the block $y,w_1,\ldots,w_r$, the types of $L$ all have largest part zero. To see this fix $u$. On the indicated two-slot space $E_{u,y}$ is injective, as follows from the dual symmetric power with dual degrees $P,1$. It raises the $u$ weight to zero. The image is killed by $E_{u,y}$, and for any other receiver $w$ it is killed by $E_{u,w}$ by Section 2, since $u$ has reached the largest weight in that triple. Thus the claim follows from the first-slot rule. Projection to an isotypic component of the block commutes with the two-slot operations and projections.

We may therefore realize each summand as a subspace of a tensor power of the dual standard representation on this block. Its weight has $P$ occurrences of $y$ and one of each receiver. For each receiver $u$, the two-slot type $(0,-P-1)$ means symmetry among the $P+1$ positions occupied by $y,u$, after fixing the other positions and their entries. Indeed projection to any such choice is equivariant for this two-slot group, and the symmetric power occurs there just once. Thus the coefficients agree under swapping any $y$ and any receiver. As $P>0$, these exchanges generate every word of the given content. So $L$ belongs to copies of the dual symmetric power of degree $P+r$.

For $P=0$ use the full slot group including $x$. All raises into $x$ already kill $L$ and its $x$ degree is zero, so it lies in dual polynomial representations. In a dual tensor realization the $r$ receivers each occur once. Their permutation symmetry gives the full symmetric tensor again.

In either case $\prod_i E_{w_i,y}$ is injective on this weight of the dual symmetric power. It replaces the one copy of each receiver by $y$, up to sign. It also commutes with $E_{x,y}^P$, proving (2).
