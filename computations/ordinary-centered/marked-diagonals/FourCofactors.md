# Marked interpolation with four cofactors

Use the notation of [FrameMarks](FrameMarks.md). Work in characteristic zero, with $n\ge6$ labelled arguments $v_i$ and the interpolation map to values on $Q_i=\prod_{j\ne i}v_j$ from symmetric $(n-1)$-linear forms with coefficients of degree $b-1$ in each $v_j$. An invariant tuple is equivariant under simultaneous permutation of arguments and entries.

**Theorem.** At $b\ge n$, interpolation is onto invariant tuples of every letter type with $\lambda_{n-1}\ge4$.

For $b>n$ the same holds for all labelled tuples of these types that agree at each pair coincidence. In fact the symmetry hypothesis enters the argument below only at $b=n$.

The height $n$ assertion follows from [the labelled result](../pointed-interpolation/Pointed.md#4-from-one-prescribed-point-to-all-points). At height $n-1$ we can take the letter dimension to be $n-1$ by stability of the multiplicity spaces. Put
$$
  c=4,\qquad e=b-c\ge k=n-c\ge2,\qquad
  p_i=(-1)^i\det(v_1,\ldots,\widehat v_i,\ldots,v_n).
$$
As in [FrameMarks §3](FrameMarks.md#3-a-labelled-result-at-height-one-less-than-full), products with four full minors span the target types in question. Thus it is enough to work with classes
$$
             [i;r;R]=\delta_i p_i\prod_j p_j^{r_j} R,\qquad
             \sum_j r_j=3,\qquad \deg_j R=e+r_j .
$$
Here $\delta_i$ means the single marked entry $i$, and $r\ge0$ except that $r_i=-1$ is allowed. The actual exponents $d=r+\mathbf e_i$ of the cofactors sum to four. Every monomial with at least three distinct cofactors vanishes on all pair coincidences since at $v_h=v_l$ only $p_h,p_l$ can be nonzero.

## 1. The dual equations

Use arbitrary linear functionals annihilating the interpolation image. Their evaluations on the indicated classes as functions of $R$ give polynomials $A_i(r)$ in dual variables $x_1,\dots,x_n$, of degrees $e+r_j$, using factorial pairing (pair monomials with their multi-index factorials). Write $E_j=w\cdot\partial_{x_j}$ and $D_J=\prod_{j\in J}E_j$ with $w$ fresh. Any $D_J$ on $|J|\le e$ distinct donors of degrees $\ge e$ and initial $w$ degree zero is injective by the ordinary two-slot strings. More generally a starting degree $d_0$ is allowed when $d_0+|J|\le e$.

For a profile $s$ of sum two and entries at least zero except possibly $s_i=-1$, the cofactor relation $\sum_j p_j v_j=0$ gives
$$
                    \sum_j E_j A_i(s+\mathbf e_j)=0.                        \tag{1}
$$
For integer $f\ge0$ take $s$ of sum $3-f$ with entries at least $-1$, and a centered polynomial $P(t)$ of degree $n-1-f$ with individual degrees at most $1+s_j$. Centered means invariant under common translation. Then
$$
  \sum_i\sum_{\substack{|J|=f\\i\notin J}} b_{J+i}\,
              D_J A_i(s+\mathbf1_J)=0,\qquad
  b_B=[\prod_{h\notin B}t_h]P .                                               \tag{2}
$$
Omit zero coefficients. All indices with $s_h=-1$ must lie in $J+i$, so each term is defined.

Indeed set $u=\sum_j t_jp_jv_j$ and prescribe the value of the form on $u^{n-1}$ by
$$
             \ell(u)^f P(t)\prod_jp_j^{1+s_j} R',\qquad \deg_j R'=e+s_j .
$$
Here $P$ is homogeneous. The caps clear the denominators as in [FrameMarks §1](FrameMarks.md#1-a-general-frame-prescription), with $\ell$ a linear functional. On rescaling one old slot all $p_jv_j$ scale together, so in that slot $P$ contributes $-(n-1-f)$ and the whole degree is $b-1$. Extracting the squarefree coefficient off $i$, dividing by $\prod_{j\ne i}p_j$ and discarding a common factorial gives the primal relation against $\prod_{j\in J}\ell(v_j)R'$. Factorial duality gives (2) with $w$ the coordinates of $\ell$.

## 2. A missing cofactor

At a fixed $d$ with $d_i=0$ write $B_i=A_i(d-\mathbf e_i)$. First suppose $d$ has at least two positive entries and at least one repeated unit. There are at least $k+1$ zero indices. For any $k$ of them, a set $T$, take $f=k-1$, $s=d-\mathbf1_T$. On the four indices outside $T$ take the polynomial of four differences in [FrameMarks §4](FrameMarks.md#4-the-scalar-squarefree-coefficients). It has nonzero squarefree coefficient and obeys all the caps. This follows as well by using a squared difference between two highs, then attaching the other two indices by a path or as leaves, using the spare capacities. Equation (2) gives
$$
                     \sum_{i\in T} D_{T-i}B_i=0.                             \tag{3}
$$
For distinct zero sites $i,j$, choose $k-1$ further zeros $H$. Apply $E_j$ to (3) on $H+i$ and $E_i$ to (3) on $H+j$, then subtract. This gives
$$
                      D_H(E_j B_i-E_i B_j)=0 .
$$
The donors in $H$ have degree $e$ and $w$ starts at degree one, so $D_H$ cancels. In (3) all terms therefore agree. They must all be zero and injectivity of the transfers gives $B_i=0$.

For squarefree $d$, there are just $k$ zero positions $T$. Equation (3) still holds on that set by taking the product of two squared differences pairing the other four indices. If the original functional is invariant, the $B_i$ are an invariant tuple for the $k$ zero positions, since permutation of the slots changes four cofactor factors by the fourth power of the sign. The polynomial $B_i$ has degree $e-1$ at $i$ and $e$ at other zero positions. The remaining variables are spectators. Thus (3) is the invariant mixed transfer $L_{k,e}$ on these slots in this case. We will use the equation directly, without assuming anything about that smaller map.

## 3. Three highs and the exceptional missing marks

Let $r=\mathbf1_U$ on three highs $U$, with complementary low set $M$ of size $k+1$. Write
$$
   X_i=A_i(r)\quad (i\in M),\qquad
   B_i^j=A_i(r+\mathbf e_j-\mathbf e_i)
                 \quad(i,j\in M,\ i\ne j).
$$
Take two lows $i,j$ and $K=M-\{i,j\}$. In (2) use $f=k-1$, $s=r-\mathbf1_K$. The five active indices are the three highs, each of cap two, and $i,j$ each of cap one. The polynomial of edge differences of any path from $i$ to $j$ through the three highs uses just those capacities. Its squarefree omitted-point coefficients alternate along the path by rooting at the missing vertex. At an omitted high $h$ the contributing expression is exactly $D_K A_h(r)$, since a mark in $K$ with a shifted unit at $h$ vanishes by §2. At omitted $j$ it is
$$
                 C_{ij}=D_K X_j+
                    \sum_{a\in K}D_{M-\{i,a\}} B_a^j .
$$
Changing the middle high along the path shows $D_K A_h(r)$ is independent of the high $h$. By injectivity, $A_h(r)$ is a common polynomial $Y$, and the path equation reads
$$
                           C_{ij}+C_{ji}=D_K Y.                              \tag{4}
$$

Use (2) again, now at $f=k$, $s=r-\mathbf1_{M-j}$. On $U+j$ take the product of one difference connecting $j$ to a high and one squared difference between the other two highs. The two opposite nonzero coefficients equate the terms omitting $j$ and the chosen high. This gives
$$
       D_{M-j} X_j+E_j\sum_{a\in M-j}D_{M-\{j,a\}}B_a^j =D_{M-j}Y.
$$
By (3) the sum is zero. Thus $X_j=Y$ by injectivity. Relation (1) at $s=r-\mathbf e_i$ now gives
$$
                      E_iY+\sum_{j\in M-i}E_j B_i^j=0.                       \tag{5}
$$
Applying $D_{M-i}$ and summing over $i$ annihilates the second term by (3) multiplied by $E_j^2$. Consequently
$$
                                 D_M Y=0.                                   \tag{6}
$$

## 4. Vanishing at the square

First observe a further consequence of §2. If $r$ has sizes $2,1$ at two highs and zero elsewhere, then every low mark $i$ gives $A_i(r)=0$. Indeed apply (1) with $s=r-\mathbf e_i$. Every term other than $E_i A_i(r)$ has a missing mark, with at least two positive cofactor powers and a repeated unit. It vanishes by §2. The equation $E_i A_i(r)=0$ implies the claim since the degree at $i$ is positive.

At $e>k$, equation (6) gives $Y=0$ for every functional under consideration since $|M|=k+1$. At $e=k$ assume the functional is invariant. Then the polynomial $Y$ is symmetric on the low slots since there are four cofactors and their fourth-power sign is trivial. The [critical one-factor theorem](../three-donors/Proof.md) applied to (6) gives zero if $k$ is odd and only type $(k^{k+1})$ in these slots if $k$ is even. The other arguments can be held as spectators.

For even $k$ fix two high indices $U_0$ and let $W$ be their complement of size $k+2$. Write $Y^j$ for the common marked polynomial on the profile high on $U_0+j$ with ones there. Apply (1) with $s=\mathbf1_{U_0}$, marking at any index in $W$. Both destinations in $U_0$ vanish by the first paragraph of this section. Hence
$$
                           \sum_{j\in W} E_jY^j=0.                            \tag{7}
$$
The tuple of these polynomials is equivariant under permutations of $W$.

Freeze the two spectator slots. If the remaining system has a nonzero solution, take a highest vector for the letter action on the other slots and $w$, preserving the equations. On each entry row Pieri gives one of
$$
                   (2k+1-l,k^k,l),\qquad 0\le l\le k ,
$$
once, from the low rectangle times a row of size $k+1$. Write $\Delta$ for the determinant on $W$ in the first $k+2$ coordinates, $p'_j$ for the signed minor off $j$ in the first $k+1$ coordinates and $z_j$ for the first coordinate of $x_j$. The highest vector in entry $j$ is proportional to
$$
                        \Delta^l(p'_j)^{k-l}z_j^{k+1-l}.
$$
Indeed this has the stated letter weight and low-slot determinant character. The constants coincide by equivariance since $k$ is even. In (7) set $w=x_i$ for each $i\in W$. The derivative of $\Delta$ at $j$ gives $\delta_{ij}\Delta$, while $p'_j$ is independent of $x_j$. After dividing by the common constant and by $\Delta^l z_i$, the equations become
$$
       l (p'_i z_i)^{k-l}+(k+1-l)\sum_{j\in W}(p'_j z_j)^{k-l}=0
                     \qquad(i\in W).
$$
Summing over $i$ shows the sum of powers vanishes. If $l>0$ each power must then be zero, impossible. If $l=0$ the sum is nonzero on a generic real matrix since $k$ is even. This proves $Y=0$ in all cases.

## 5. A third active index

The following argument avoids cancelling transfers into a receiver of initial degree two. It works as soon as $Y=0$ on every three-high profile.

Use $U_0,W$ as above. Choose distinct $i,j,h\in W$ and put $K=W-\{i,j,h\}$ of size $k-1$. For a pair of indices $j,h$ and $a$ off that pair write
$$
        B_a^{jh}=A_a(\mathbf1_{U_0+j+h}-\mathbf e_a).
$$
Thus $B_a^{jh}=B_a^{hj}$ by its definition, with no permutation of polynomial arguments. Set
$$
                    T_i=E_j E_h\sum_{a\in K} D_{K-a} B_a^{jh},
$$
and define $T_j,T_h$ by cycling $i,j,h$.

Use (4) at the three-high set $U_0+h$ and pair $i,j$. The $X$ and $Y$ terms vanish, leaving precisely
$$
             E_j\sum_{a\in K}D_{K-a} B_a^{jh}
             +E_i\sum_{a\in K}D_{K-a} B_a^{ih}=0.
$$
Applying $E_h$ gives $T_i+T_j=0$. The other two choices of the third high give the other two pair sums, so $T_i=T_j=T_h=0$.

Now use (3) for the four cofactors at $U_0+j+h$, whose zeros are $K+i$. Multiply it by $E_j E_h$ and subtract $E_i T_i=0$. The only remaining term says
$$
                            E_j E_h D_K B_i^{jh}=0.                         \tag{8}
$$
This transfer is injective. First move one letter from each of the $k-1$ degree-$e$ donors in $K$. The receiver has degree $k-1$. The last two donors $h,j$ each have degree $e+1\ge k+1$ and can be used successively. Every step has donor degree strictly larger than receiver degree. Thus $B_i^{jh}=0$. This covers every squarefree missing-cofactor profile.

By duality every representative involving at least three distinct cofactors has average in the interpolation image. Indeed, a functional separating such an average from the image could itself be averaged without changing its value on that average. When $e>k$ even the unaveraged representatives are in the image. These are exactly the missing marks just treated or in §2, the three-high profiles in §4, and the low marks on two-high profiles at the beginning of §4.

## 6. Two highs and coincidences

First work with arbitrary functionals, without the invariance requirement. Consider a profile with two highs $h,l$ of sizes $2,1$. For any $k-1$ lows $K$ take (2) at $s=r-\mathbf1_K$, $f=k-1$. For every omitted active index, the terms marked in $K$ vanish by §2 since shifting a unit outside $K$ gives a repeated unit and at least two highs. The other terms give $D_K A_i(r)$ on the five active indices. These have capacities $(3,2,1,1,1)$ summing to eight. The squarefree coefficients of a tree of differences with these degrees again alternate between its bipartition classes. For each choice of one low $a$, choose the size-three capacity with $a$ on one side, of total four. A realizing tree joins the highs, attaches $a$ to the size-two capacity and attaches the other two lows to the size-three capacity. Subtracting equations for two choices of $a$ and cancelling $D_K$ shows the three low marks have the same value $X$. The high values are $3X+Z,2X+Z$, respectively. Varying $K$ gives this description simultaneously for all marks.

Pass now to the quotient by interpolation and by representatives on at least three cofactor indices. Thus the dual consists of functionals annihilating both spaces. In primal notation the two high values at fixed $R$ still have the shape $3X+Z,2X+Z$, and all low values equal $X$, by testing on the dual. Move one cofactor unit from the size-two high $h$ by writing $R=\ell(v_h) R'$ termwise and using $\sum_j p_j\ell(v_j)=0$. All destinations except the other high $l$ give a three-high profile. Thus the marked classes change sign when moving from $h$ to $l$. Writing $X',Z'$ at the new profile gives $X'=-X$ from a low mark, and
$$
                           X+Z+Z'=0,\qquad -X+Z+Z'=0
$$
from the two highs. Therefore $X=0$, also clear from §4. Only the common high mark remains.

Nonnegative profiles with just one high reduce to two highs by moving one unit. Profiles with one nonzero cofactor power and a missing mark reduce by the same operation either to §2 or to a nonnegative profile with one high. At two highs the sign-changing move above allows a fixed positive profile and a fixed mark for the pair. By moving one letter from $h$ to $l$ and a different one back, the class is unchanged on exchanging arbitrary residual letters at those positions. Hence it depends only on $R$ restricted to $v_h=v_l$.

Each class discarded in forming the quotient still obeys pair compatibility, since it is a lift or vanishes on every pair coincidence. At $v_h=v_l$, only the designated reduced pair can contribute to the difference of entries $h,l$, with a factor of cofactors generically nonzero there. Compatibility therefore kills that representative by the preceding symmetry argument. It follows that every compatible tuple in the desired types is a sum of lifts and the discarded classes. The latter have average in the image by §5. At $e>k$ they are already in the image before averaging. Invariant tuples are compatible, proving the assertion. $\square$
