# The first derivative in coefficient degree $2n-3$

Local research draft in characteristic zero. The argument is for review. We use [Separating high degrees](../cap-separation/Separation.md), denoted by S, and the [pairwise power relations](Powers.md), denoted by P. This is the degree required at the adjacent step for $L=3a$.

## 1. Statement

Take $n\ge9$, $p=n-1$, $m=p-1$, $D=2n-3=2p-1$. On a space of $m$ letters let $v_1,\ldots,v_p$ be centered sites. Write $E_i=v_i\cdot\partial_x$ for transfer from a donor $x$ of degree $n$. We claim the kernel of $\prod_i E_i$ on $V_n\otimes (R_p)_D$ has character
\[
                         \sum_{q=n}^{D}s_{(q,n)} I_{n-2}(D-q).
\]
Equivalently this is the claim on types of length at most $n-2$ in any larger alphabet. The conclusion extends [the previous degree](../next-derivative/Next.md). Here the high terms can intersect for the first time in the intermediate calculation.

Use exponent $p$ throughout, so high means belonging to $\sum J_i^p$ on the specified centered positions. On either $p$ or $m$ of them P Section 3 applies through degree $2p+1$ since $p\ge8$ and $p+2(m-2)>2p+1$.

## 2. Isolating the low profiles

For a kernel element $F$ put $H_j=E_j F$. Treat the $m$ sites $z_i$ other than $j$ as independent and write $S_z=\sum_i z_i=-v_j$. The remaining transfers kill each multidegree separately. A failing step $i$ in decreasing order of site degrees requires total degree at least $i(p+1-i)$ by S Section 8.1. The total site degree is $2p$. Outside the terms with one degree at least $p$, only steps $2$ and $p-1$ are possible. Thus
\[
       H_j=A_j+U_j+Q(v_{\ne j}).
\]
Here $A_j$ has some independent degree at least $p$ in every monomial. Every monomial of $Q$ has degree at least two in all $m$ positions, with two further letters in total. The pair part $U_j$ has degree $p-1$ in two positions $h,l$ and total degree two elsewhere. These alternatives are disjoint.

For a fixed pair write its contribution as
\[
    \sum_{t\ne h,l} f(z_h,z_l;z_t)
                 +g(z_h,z_l; S_z-z_h-z_l),
\]
where the sums run among the $m$ independent positions, and $f,g$ are quadratic in their last argument. The $x$ variable is suppressed. Indeed symmetric degree-two terms on the remaining list split into a sum of individual quadratics and a quadratic on the sum, by polarizing the terms using two distinct sites. The same $f,g,Q$ work for every labeling by permutation symmetry.

At $S_z=0$ the entire $H_j$ is zero and the $g$ terms are high. Fix distinct sites $h,l,t$ and three other sites $a,b,c$. Apply $p-2$ paired derivatives from $a$ to $h$ and $p-2$ from $b$ to $l$, one from $c$ to each of $h,l$, and two from $c$ to $t$. All directions are arbitrary. The valences are
\[
                        p-1,\ p-1,\ 2,\ p-2,\ p-2,\ 4.
\]
A seventh site is untouched. At total order $2p$ every high term is killed, and the untouched site kills $Q$. Only the indicated pair can occur in $f$. All derivatives incident at $h,l$ must hit those slots. The last two derivatives give twice the polarized quadratic, once at $t$ and once at $c$ with the same sign. Hence $f=0$ and $Q$ is high on the centered $m$ sites. It vanishes twice at every zero site, so P Section 3 makes it zero on this centered tuple.

On the original $p$ centered sites, modulo high terms,
\[
                  H_j\equiv\sum_{h<l,\ h,l\ne j}g(v_h,v_l;v_j)
                                +Q(v_{\ne j}).
\]
Indeed terms of $g$ involving either member of the pair in the last slot raise that degree to at least $p$. Sum over $j$ and use $\sum E_j=0$. The same six-position derivative now isolates $g$. At least two positions are untouched, so each $Q(v_{\ne j})$ vanishes in the test. The two possible quadratic positions again contribute with the same sign. Consequently $g=0$. In particular
\[
         H_j=A_j+Q_j,\qquad Q_j=Q(v_{\ne j}),\qquad
                            \sum_j Q_j\ \text{is high}.               \tag{1}
\]

## 3. Vanishing to order three

On the original centered tuple each $Q_j$ vanishes to order two at the other zero positions. It also vanishes when $v_j=0$ by Section 2. Thus $\sum_i Q_i$ vanishes at every zero site. At $v_j=0$ its first transverse derivative is precisely that of $Q_j$ and is high on the remaining centered tuple by P Section 3. This derivative vanishes to order two at every remaining zero site. For any such site one can compensate the derivative away from it, since the zero restriction of $Q_j$ makes the result independent of that choice. Hence P Section 3 makes this derivative zero. We conclude that $Q_j$ vanishes twice at every zero position, including $j$.

Commutation of the donor derivatives gives
\[
                        E_i Q_j-E_j Q_i\quad\text{high}
\]
by (1). It is of degree $2p+1$ and vanishes to order two at every zero site, so P Section 3 makes this an identity $E_iQ_j=E_jQ_i$.

Fix $i$ and take the quadratic normal coefficient of $Q_i$ at $v_i=0$, denoting it by $B(x;u;v_{\ne i})$ where $u$ is the free direction. For $j\ne i$ this gives
\[
                             E_j B=0
\]
on $m$ centered arguments, since $E_iQ_j$ vanishes to order three at $v_i=0$. Now $B$ has donor degree $p$ and site degree $2p-2$. Choose $m-1$ independent sites $z_1,\ldots,z_{m-1}$ on this tuple. Over the field of rational functions in them and $u$ they span a hyperplane. A polynomial killed by all their donor derivatives must therefore have the form
\[
                    c\,\det(x,z_1,\ldots,z_{m-1})^p .
\]
The maximal minors of the generic $m$ by $m-1$ matrix have no common factor. For example two different maximal minors are nonassociate irreducible determinants. The displayed power is thus primitive as a polynomial in $x$ and $c$ is polynomial. But $p(m-1)>2p-2$, so $B=0$. This proves order at least three at $v_i=0$ for every $Q_i$.

## 4. A determinant-square remainder

The independent-site polynomial $Q(z_1,\ldots,z_m)$ now belongs to the cube of the coordinate ideal of $S_z$. For scalars $c_i$ define a quadratic form $q_Z$ by
\[
             Q(c_1z_1,\ldots,c_mz_m)
                      =\left(\prod_i c_i^2\right)q_Z(c),
                 \qquad Z=(z_1,\ldots,z_m).
\]
This is polynomial by the multidegrees of $Q$. Put $c=\operatorname{adj}(Z)y$ for an auxiliary vector $y$. Since $Zc=(\det Z)y$, the left side is divisible by $(\det Z)^3$. The determinant is coprime to every coordinate of $\operatorname{adj}(Z)y$ by its irreducibility and degree. Hence
\[
              R_Z(y)=q_Z(\operatorname{adj}(Z)y)/(\det Z)^2
\]
is polynomial and divisible by $\det Z$. On invertible matrices it is $q_Z(Z^{-1}y)$. Rescaling the columns shows $R_Z$ has degree two in each column, and permutation of the columns leaves it invariant. Its quotient by $\det Z$ is alternating multilinear, so
\[
                  R_Z(y)=\det(Z)^2 C(x;y),\qquad
                  Q(z)=\det(Z)^2 C(x;S_z)
\]
with $C$ quadratic in its second slot.

By (1) and P Section 3 the sum $\sum_j Q_j$ is zero since all its terms now vanish twice at every zero site. The squares of the maximal minors omitting one position are equal on the centered tuple. Cancel their common nonzero polynomial factor. The result is $\sum_j C(x;v_j)=0$. Evaluating at $v,-v,0,\ldots,0$ gives $C=0$. Thus $Q=0$ even on independent sites.

## 5. Recovering the kernel despite pair intersections

Write $H_j=\sum_i H_{ji}$ with $H_{ji}\in J_i^p$ and $H_{jj}=0$, using $A_j$ in Section 2. The column sums $R_i=\sum_j H_{ji}$ obey $\sum_i R_i=0$ in degree $2p$. By P Section 2 write $R_i=\sum_{l\ne i}P_{il}$ with $P_{il}=-P_{li}$ of degrees $(p,p)$ on the indicated pair. For each unordered pair choose some $j$ outside it. Subtract $P_{il}$ from $H_{ji}$ and add it to $H_{jl}$. Both indicated powers are preserved, and the row sums and zero diagonal are unchanged. After all corrections the column sums vanish as well.

Now apply S Section 8.3 to the operator $\sum_{j<p}E_{xv_j}E_j$. Its invertibility on $m$ letters, preservation of each $J_i^p$, and the column-sum identity show $F$ is high. In degree $2p-1$ the sum is direct by P Section 2, so $F=\sum_i F_i$ uniquely with $F_i\in J_i^p$.

There is one more intersection issue. For fixed $i$, $E_i F_i$ belongs to $J_i^{p+1}$ and equals a sum of terms in the other powers by the zero diagonal of $H$. By P Section 2 it is a sum of terms of degrees $(p,p)$ on pairs containing $i$. Its degree-$p$ normal coefficient at $v_i=0$ is zero. The individual pair coefficients there are in the distinct $p$th powers on the remaining centered sites at total degree $p$, which are direct. Each therefore vanishes, and a pair form of degrees $(p,p)$ is determined by that coefficient. Thus $E_i F_i=0$.

Conversely such a sum is killed by the product of the transfers. The unique summands are permuted equivariantly. The one distinguished site calculation in S Section 8.3 now gives precisely the character in Section 1.
