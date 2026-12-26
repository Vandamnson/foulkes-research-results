# A polarized ground tensor for arbitrary gaps in the ordinary Foulkes comparison

Research draft of 26 December 2026, developed with OpenAI Codex. We work over $\mathbb C$ with ordinary characteristic-zero multiplicities. Independent mathematical review and formal verification are pending.

## 1. The bound and the multiplicative gain

Let $1\le a<b$, $b$ odd and $\lambda\vdash ab$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 g=\sum_{i<a}(b-\lambda_i)_+ .
$$
We can assume $\ell(\lambda)\le a$, since otherwise $S=0$ by Pieri. Pad with zeros to length $a$. Put
$$
       e=\lambda_a,\qquad c=b+1,\qquad d=b-a+1,\qquad
       m=2\lceil d/2\rceil .
$$

**Theorem 1.** For every such gap,
$$
            \boxed{\qquad c\ge m(8g+4d-4e+2)
                     \quad\Longrightarrow\quad S\le T .\qquad}      \tag{1}
$$
For $d\ge3$ and every integer $r\ge0$,
$$
             c\ge m(8g+4d-4e+2)+4dr
                   \quad\Longrightarrow\quad T\ge(r+1)S .          \tag{2}
$$
In particular the sufficient width in (1) is $O(dg+d^2)$ uniformly, with no lower cutoff for $a$. At gap one use the sharper [adjacent argument](../shared-quadratics/Proof.md) for the inequality.

**Corollary.** Let $q=b-a$ and let $M=\sum_i(\lambda_i-b)_+$ count the boxes moved from $(b^a)$. For $K\ge0$ and odd $b$ the following conditions suffice for $S\le T$.
$$
            M\le b+K,\qquad b+1\ge m(8K+56q+2).                    \tag{3}
$$
Indeed use the [disjoint transfer comparison](../disjoint-transfer/Surplus.md) at $e\ge13q$. Otherwise $M=b-e+g$ gives $g\le K+e$, and $8g+4d-4e+2\le8K+4e+4d+2\le8K+56q+2$.

The proof gives a lower bound at every width using a sum of smaller rectangular multiplicities. The construction uses a logarithmic derivative from the [earlier direct injection](../unequal-rows/Injection.md#2-ground-letters-and-projections). Polarizing a **single power across all brackets** allows the degrees at different brackets to differ. It also produces the correct core character without a subsequent projection. The unrestricted conjecture remains open.

## 2. A lower bound by rectangular multiplicities

Let $\sigma,\theta$ list the strictly positive deficits and excesses from $c$ among the first $a-1$ parts, in decreasing order. Put $h=|\sigma|$, $v=|\theta|$, $\ell=\ell(\sigma)$. Thus
$$
                  h=g+\ell,\qquad v-h+e=d .
$$
Use positive letters $Z$ and negative letters $X$ of dimensions $\ell,\ell(\theta)$. Let $A_k$ be the dimension of the joint highest space of types $\sigma,\theta$ in polynomial degree $k$ on the generators
$$
                Y_{\eta,\nu},\qquad s=|\eta|,\quad t=|\nu|,\qquad
       (s,t)=(2,1)\ \text{or}\ (t\ge2,\ 0\le s\le t+1) .            \tag{4}
$$
The block at $(s,t)$ is $\operatorname{Sym}^s Z\otimes\operatorname{Sym}^t X$. Set $A=\sum_k A_k$, including the constant when appropriate.

For $H=\mathbb C^d$ let
$$
       \mathcal I_n=\left(\operatorname{Sym}^n(\operatorname{Sym}^d H)
                                      \right)^{SL(H)},\qquad
       I_n=\dim\mathcal I_n=[s_{(n^d)}]h_n[h_d].
$$
Take $I_0=1$ and set $I_n=0$ for negative $n$.

**Theorem 2.** With $K_k=h+v+k+1$, at every odd width under consideration one has
$$
       \boxed{\quad S\le A,\qquad
                   T\ge\sum_{k\ge0} A_k I_{c-mK_k} .\quad}          \tag{5}
$$
Also $S=A$ if $a\ge v+\sigma_1$, using zero for an absent first part. Thus $A$ gives the source limit for fixed $d,\sigma,\theta$ as odd $b$ increases.

We recall the [mixed model](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models). A bracket $[p]$ is linear in a one-site polynomial $p$, and the brackets of monomials freely generate a polynomial algebra. The site degree counts brackets. Symmetric site permutations occur since $c$ is even. At the source the core has one letter, the positive type is $(c-e,\sigma)$, the negative type $\theta$, the site degree $a$ and the positive minus negative degree in each bracket is one. At the target the core is $H$, the types are $(c^{d-1},c-e,\sigma)$ and $\theta$, the site degree is $b$ and this difference is $d$. The $d-1$ additional top parts come from padding $\lambda$ to $b$ rows. In each case the two lengths fit in the site count. The harmonic equations are the derivations induced on single brackets by contracting any positive and any negative letter. The highest conditions include raising from $Z$ to the core.

The source argument of [Sections 2–4 of the harmonic lift](../binary-brackets/Proof.md#2-the-matrix-model-and-the-one-letter-limit) uses no gap assumption beyond its core weight calculation. Explicitly, setting $[u]=1$ and
$$
                    [z_j]=[u^2\xi_l]=[u z_j\xi_l]=0
$$
for the core letter $u$, $z_j\in Z$, $\xi_l\in X$, is injective on harmonic highest vectors. The shear and contraction actions translate these coordinates to zero on the open set $[u]\ne0$, and homogeneity restores $[u]$. What remains is (4), with the unique core power $1+t-s$. Conversely the translated powers in that proof lift each $t\ge2$ bracket on at most $t$ sites. Keep $[zz'\xi]$ on the slice for $t=1$. The substitution $z\mapsto z-[z]u/[u]$ costs at most one more $[u]$ per alternating column, hence $\sigma_1$ in total. With $a\ge v+\sigma_1$ we can pad to $a$ sites and still recover the original basis by the least number of brackets with positive $X$ degree. The resulting core weight is $a+v-h=c-e$, as required.

If $A_k>0$, at least $\ell$ of its brackets have $s>0$ by Pieri. At most $g$ have $t=1$, since each then has $s=2$ and $\sum(s-1)_+\le h-\ell=g$. Hence
$$
   \ell\le k\le(v+g)/2,\quad
   \ell\le2g+d-e,\quad v\le3g+2d-2e,\quad
   K_k\le8g+4d-4e+1.                                               \tag{6}
$$

## 3. Normalizing the mixed equations

Write $u_i$ for the core letters. At the target take the joint kernel of derivations acting inside a bracket by
$$
       A_{ij}=u_i\partial_{z_j},\qquad
       B_{il}=\partial_{u_i}\partial_{\xi_l},\qquad
       C_{jl}=\partial_{z_j}\partial_{\xi_l}.
$$
Include the external factor $\operatorname{Sym}^e H$ in the core action only. Extracting $\det^c$ on the combined core imposes precisely the desired core type since
$\det^c\otimes(\operatorname{Sym}^e H)^*$ has label $(c^{d-1},c-e)$. We still require the $\sigma,\theta$ highest conditions.

Let $G$ be the functional on $\operatorname{Sym}^d H$ given by the pure core brackets $G(f)=[f]$. Use a nonzero $D\in\mathcal I_m$, available by the [ground lemma](../unequal-rows/Ground.md). Define
$$
             \Omega(G)=\frac{dD_G}{mD(G)}\in\operatorname{Sym}^d H .
$$
The numerator is the differential with respect to the ground functional. The tensor has site degree $-1$. For $u\in H$ and $\alpha\in H^*$ one has
$$
             G(\Omega)=1,\qquad G(u\partial_\alpha\Omega)=\alpha(u).
                                                                         \tag{7}
$$
Indeed use Euler homogeneity for the first equality. For the second differentiate the character $\det^m$ of $D$ under $u\otimes\alpha$. If $G\cdot L$ sends $p$ to $G(Lp)$ for $L\in GL(H)$, the same covariance gives $\Omega(G\cdot L)=L^{-1}\Omega(G)$.

In the localization at $D$, use the following coordinates. Brackets extend linearly over coefficients from the localized ground algebra.
$$
 \begin{aligned}
   \alpha(S_j)&=[(\partial_\alpha\Omega)z_j],&
   P_l(u)&=\tfrac12[\Omega u\xi_l],&
   R_{jl}&=[\Omega z_j\xi_l].
 \end{aligned}                                                       \tag{8}
$$
Here $S_j\in H$ and $P_l\in H^*$. Each coordinate has site degree zero and denominator dividing $D$.

For fixed vectors $U_j$, covectors $T_l$ and scalars $V_{jl}$ act on the algebra by
$$
 \exp A(U)\exp B(T)\exp C(V) ,
$$
where the one-site operations are respectively $\sum U_j\partial_{z_j}$, $\sum\partial_{T_l}\partial_{\xi_l}$ and $\sum V_{jl}\partial_{z_j}\partial_{\xi_l}$. The rightmost operation acts first on expressions. They induce a transformation on dual points by evaluation. The three coordinates change to
$$
 \begin{aligned}
    S_j+U_j,\qquad P_l+T_l,\qquad
    R_{jl}+2P_l(U_j)+T_l(S_j)+T_l(U_j)+V_{jl}.                     \tag{9}
 \end{aligned}
$$
For instance the $B$ change in $P_l(u)$ uses
$G(\partial_{T_l}(\Omega u))=2T_l(u)$ by (7). Applying $A$ to the $B$ change of $R_{jl}$ supplies the cross term $T_l(U_j)$.

Thus use the unique parameters
$$
           U_j=-S_j,\qquad T_l=-P_l,\qquad
                       V_{jl}=-R_{jl}+2P_l(S_j)                    \tag{10}
$$
to set (8) equal to zero. Substitute these values **after** evaluating the fixed-parameter operations. Their only potentially nonzero commutators up to reversal are $[B_{il},A_{i'j}]=\delta_{ii'}C_{jl}$, which are central. Hence ordered products exhaust the action and the unique normalization is constant on each orbit. It is equivariant in all letter spaces by (7)–(9) and the transformation rule of $\Omega$. In particular pulling back any polynomial from the normalized point gives a rational function killed by all three families.

The first two parameters in (10) have denominators dividing $D$, the third dividing $D^2$. A use of the first or second consumes one smaller letter, and a use of the third consumes two. On bidegree $(h,v)$ the normalization therefore uses at most $h+v$ powers of $D$ in a common denominator.

## 4. One polarized power

Fix $k$ and a monomial with $k$ generators in (4). For its $i$th factor the target needs $p_i=d+t_i-s_i$ core letters. Including the auxiliary factor the sum is
$$
                        \sum_i p_i+e=dk+v-h+e=d(k+1).
$$
Use the symmetric tensor $\Omega^{k+1}$ of precisely this degree. Split it into factors of degrees $p_1,\ldots,p_k,e$ by the polarization sending $u^{d(k+1)}$ to $\bigotimes_i u^{p_i}\otimes u^e$ on pure powers. In each of the first $k$ pieces send a polynomial $f_i$ to the bracket $[f_i Z^{\eta_i}X^{\nu_i}]$. Multiply the brackets and keep the last piece as the auxiliary factor.

The construction is linear on the source polynomial ring in the specified graded piece. It respects reordering of the brackets by symmetry of the tensor, and commutes with both smaller groups. It is invariant in the combined core action since changing the ground by $L$ changes $\Omega$ by $L^{-1}$, canceling the changes in the brackets and in the auxiliary factor. The site degree is $k-(k+1)=-1$. Its denominator divides $D^{k+1}$.

Now pull back by (10), and multiply by $D^{K_k}$. This gives a polynomial by the denominator count. The site degree is $mK_k-1$ and the core character is $\det^{mK_k}$. For $N=c-mK_k\ge0$ multiply further by any $J\in\mathcal I_N$. Ground multipliers preserve all equations. We obtain site degree $c-1=b$ and character $\det^c$ as required.

**Independence with all ground multipliers.** Fix any $G$ with $D(G)\ne0$. Set all brackets of bidegrees $(1,0),(0,1),(1,1)$ to zero. Then (8) is zero so normalization acts trivially. None of these bidegrees occurs in (4). Choose a covector $\rho\in H^*$ with $\Omega(\rho)\ne0$, where we evaluate symmetric tensors as polynomials on the dual. Such a choice is possible by (7). Set each bracket used in the construction to
$$
               [f Z^\eta X^\nu]=f(\rho)\,Y_{\eta,\nu}
$$
and evaluate the auxiliary factor at the same $\rho$. This is consistent across all lists because $s,t$ determine the core degree. By the pure-power definition of polarization, a source vector $P$ of degree $k$ paired with $J$ now gives
$$
                  D(G)^{K_k}\Omega(G)(\rho)^{k+1} J(G)P(Y).         \tag{11}
$$
The different $k$ remain separated by the degree in $Y$. A relation among the constructed vectors therefore forces the corresponding linear combination of the $J(G)$ for each member of each source basis to vanish. This holds on the dense open set $D\ne0$, so the polynomial relations on the ground vanish identically. Choosing a basis of each $\mathcal I_N$ proves (5).

## 5. Completing the estimate

By the [ground lemma](../unequal-rows/Ground.md), $I_N\ge1$ for every even $N\ge m$. In (1) the residual $N=c-mK_k$ is even and at least $m$ for every contributing $k$, by (6). This proves (1).

For completeness we recall the [two independent multipliers](../disjoint-transfer/Surplus.md#1-two-independent-multipliers) at $d\ge3$. There are nonproportional $J_1,J_2\in\mathcal I_{4d}$. At $2d$ sites in two ordered groups of $d$, take the two determinants and include $d-1$ further pairs of determinants obtained by swapping one column of the first group with the corresponding column of the second, for each of the first $d-1$ positions separately. Each column has degree $d$. Average over all columns. Evaluation on the functional $G_0(f)=\sum_{i=1}^d f(e_i^*)$ gives a positive number. The first two determinants force the two lists to be permutation bases and the swaps force them to agree. Every surviving product is one. Square the resulting nonzero polynomial to obtain $J_1$.

Use for $J_2$ a product of nonzero invariants in degrees $2d-2$ and $2d+2$. The diagonal matrix with a primitive $d$th root of unity in its first entry and ones elsewhere fixes $G_0$, but acts nontrivially in determinant exponent $2d-2$. Thus $J_2(G_0)=0$, whereas $J_1(G_0)\ne0$. Their ratio is nonconstant, so their $r+1$ monomials of total exponent $r$ are independent. Multiply them by a common nonzero ground invariant of degree $N-4dr$ if this is even and at least $m$. We get
$$
                       I_N\ge r+1\qquad (N\ge m+4dr,\ N\text{ even}).
$$
Under (2) this applies simultaneously to all terms of (5) with $A_k>0$. Hence $T\ge(r+1)A\ge(r+1)S$. $\square$

## 6. A family with both the gap and the height variable

For $d\ge3$, $g,r\ge0$ integral, set
$$
 \begin{aligned}
   c&=m(8g+4d+2)+4dr,\qquad b=c-1,\quad a=c-d,\quad e=0,\\
   \sigma&=(g+1,1^{2g+d-1}),\qquad \theta=(g+d+1,1^{2g+d-1}).
 \end{aligned}
$$
Form the first $a-1$ rows by putting the excesses above $c$, leaving the intervening rows at $c$, then subtracting the deficits in reverse order. Append zero. The two lengths sum to $4g+2d\le a-1$. The sizes are $h=3g+d$, $v=3g+2d$, so the partition has size $ab$. We claim
$$
                                S=1,\qquad T\ge r+1 .              \tag{12}
$$
The second inequality follows from the first by (2). For the first, $a\ge v+\sigma_1$ gives $S=A$. The height $2g+d$ forces equality in the bracket count (6). Every bracket meets the first column and exactly $g$ brackets have $t=1$. These use all $g$ extra positive letters. Thus the list is $(2,1)^g,(1,2)^{g+d}$.

Before symmetrizing equal brackets, the positive highest tensor is unique up to scale. It is a determinant on all the brackets times a first coordinate on each of the $g$ brackets with $s=2$. This is nonzero on separate dual arguments and alternates in each group. Symmetrizing requires the negative label $\theta$ in
$$
               \bigwedge^g X\otimes
                        \bigwedge^{g+d}(\operatorname{Sym}^2 X).
$$
By vertical Pieri and the height bound $g+d$ for the second factor, the $g$ added boxes must create new rows. The second factor needs $(g+d+1,1^{g+d-1})$. The first weight forces the wedge of $\xi_1^2$ and all $\xi_1\xi_i$ for $2\le i\le g+d$. This vector spans the weight space and is highest by repetition under raising. This proves (12).

For a separate finite example let $d=3$, $e=0$, $\sigma=\varnothing$, $\theta=(3)$. Only a single bracket of type $(0,3)$ contributes. Here $m=4$ and $K_1=5$. The [finite calculation](finite.py) gives

| $a$ | $b$ | $S$ | $T$ | $I_{c-20}$ |
|---|---|---|---|---|
| 21 | 23 | 1 | 65 | 1 |
| 33 | 35 | 1 | 115 | 2 |
| 45 | 47 | 1 | 165 | 3 |
| 57 | 59 | 1 | 215 | 4 |

These are examples of the lower bound in (5). No formula for the exact target as the width varies is inferred from the table.
