# Ordinary Foulkes one box above mean two

Research draft over the complex numbers. We use the notation and results of [GeneralRow](../mean-two/GeneralRow.md), [EqualMean](../mean-two/EqualMean.md) and the [binary supplement](PlusPair.md). Finite checks form part of the latter proof.

**Proposition.** Let $1\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$. Put $m=\ell(\nu)$ and $p=|\nu|$. If
$$
                    p=2m+1,\qquad \nu\ne(6,2^w,1^3)\quad(w\ge0),
$$
then
$$
                 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

The exceptional family is excluded from this argument only. The new issue is at a hook in the first two nontrivial site counts. At the second count the cap can actually remove a centered increment. A second cohomology row restores exactly the missing generator, as a graded module.

## 1. Internal cuts and the correction

Take $q=\nu_1\ge5$ by the width-four result. With $\rho=\nu-(1^m)$ put
$$
       R=|\rho|=m+1,\qquad L=m+2,\qquad
       N=\sum_i(\nu_i-2)_+,\qquad f=N-1.
$$
Thus $f$ counts ones, $f\ge q-3\ge2$, $k=\ell(\rho)\le m-q+3$, $q\le L$, $m\ge3$. We take $b>a\ge L$, the other cases being immediate. Keep $K_{n,c}$, $P_{s,c}$ and $Y_{n,c}$ as in GeneralRow.

In the shuffle formula of [GeneralRow §2](../mean-two/GeneralRow.md#2-a-single-shuffle-and-the-small-degrees), suppose $t<m$ and $i+t>0$. Deleting the leading row leaves at least $2(m+1)+f$ boxes by the centered necessary condition. The upper bound for $i>0$ is $p+q-4$, strictly smaller. At $i=0$ the upper bound is
$$
                 p+q-2=2m+q-1\le2(m+1)+f .
$$
Equality requires $t=1$, $h_2=q-1$, $N=q-2$. Thus $\nu=(q,2^w,1^{q-3})$ and the centered shape is $(q-1,q-1,2^w,1^{q-3})$.

Apply [the strip argument](../mean-two/Strip.md) with $\Delta=0$, $d=w+2$, $h=q-3$. There are exactly $h$ cubic factors and $d$ quadratics of shape $(2^d)$. The top $d$ rows of the skew tableau therefore have content $(h,h)$, and the remaining $h$ entries form a vertical strip. Restricting the cubic factors to the component alternating in these last $h$ letters forces $(h,h)$ in $\bigwedge^h\operatorname{Sym}^2\mathbb C^2$. Indeed the content $(h,h)$ uses only the first two variables. For $h\ge2$ this requires $h=3$, since the exterior square has shape $(3,1)$ and the space before taking the exterior power has dimension three. This is exactly the excluded family.

Consequently only $(t,h)=(m,0)$ can occur in the correction formula, giving
$$
                   K_{b,a}-K_{a,b}\succeq Y_{b,a}-Y_{a,b}.                  \tag{1}
$$

For clarity, [Proposition 3 of the correction proof](../hook-classification/Proof.md#2-the-criterion-at-every-gap) states $q\le L-1$. Its proof here uses $c\ge a\ge L\ge q$, excluding $i>0$ by the first-row bound $c\le q-2$, and allowing the uncapped centered identification for $\rho$. The binary index is $nc+\beta$ with $\beta=-1$, so $Mc+\beta-J\ge c-1$ at each start $M\ge2$ and $J\le c$. In the final sum $E\ge(M-1)a+\beta+1=(M-1)a$, so all exceptions in that proof are excluded. This gives (1) also at $q=L$.

## 2. The minimal site count

At $s=L$, $P_{s,c}=K_{s,c}$ for $c\ge L$ by the same correction formula, since $s-M\le m$ at all starts. We prove a free expansion in the same way as [EqualMean §2](../mean-two/EqualMean.md#2-a-free-decomposition-at-the-minimal-site-count). Peel a determinant, giving the transverse $\rho$ shear kernel on $s$ alternating sites of degree $c-1$, and use this alternating kernel at all $c\ge1$. Take $k$ transverse variables.

For the positive shuffles of the alternating calculation, if the first letter stays fixed we have at most $R+q-3=m+q-2$ letters outside it. Distinct monomials require at least $2s-2-(k+1)=2m+1-k\ge m+q-2$. Equality forces $k=m-q+3$, $\rho=(q-1,1^{k-1})$, $t=1$, $h_2=q-2$, and the label after the first letter is $(q-2,q-2,1^{k-1})$.

At the minimum cost there is one constant after dehomogenization, all $k+1$ linears, and the other $q-3$ monomials are quadratic. The linears remove a determinant, leaving $(q-3,q-3)$ in the exterior power of the quadratics. This again forces the excluded family.

If the first letter moves then $s(c-1)\le R+2(q-3)-2\le3m-3$, so $c\le3$. At $c=3$ the bound needs $m\le2q-11$, whereas the first exponent $q-3$ cannot exceed $k+3\le m-q+6\le q-5$ on distinct quadratic monomials. At $c=1,2$ the exterior space itself vanishes.

Finally $R=s-1<s$, so in the complex on the product of lines there are no first cohomology sites at $c\ge1$, since even one requires cost at least $s$ as in EqualMean. At $c\le0$ only sheaf degree $s$ is possible and at zero all terms vanish. The base-point-free Koszul proof there therefore gives a free expansion with shifts two through $s$.

## 3. The higher site counts

Take $s=m+1+r$, $2\le r\le m$. Use the occupied complex of GeneralRow §§2–5. The line count gives $c(1-u)\ge r$ for $u$ first-cohomology sites and $c\ge1$. In particular we have only sections and the twist one vanishes. The nonpositive twists behave exactly as there since $p<2s$.

Take $c\ge2$. In column $-j$ there are $n=s-j\ge m+r-c$ sites. For $2\le c\le q-2$,
$$
               nc-R\ge c(m+r-c)-m-1\ge q-3.
$$
The concave lower bound has minimum at an endpoint, and at both endpoints it is increasing in $m,r$. Equality is possible only when
$$
       r=2,\quad m=q-2,\quad c\in\{2,q-2\},\quad n=n_0=s-c-1 .               \tag{2}
$$
In this case $\rho=(q-1)$ and $\nu=(q,1^{q-3})$. Away from equality the bound is at least $q-2$. Thus GeneralRow (3)–(6) and exclusion of the shuffles $i>0,t=m$ still hold except possibly at (2). The increment calculation needs $M+c\ge s>R$, which holds at every $M\ge s-c$. The only positive row away from (2) has height $m$ and binary string $U_{nc-1}$.

At (2) the additional shuffle must have $i=1$, $h_1=q-2$ and full shape $(q-2,q-2)$. Its multiplicity is zero for odd $q$ and one for even $q$, by the symmetric square formula for $n_0=2$ and the even-row formula for $c=2$. In the formal first-row extraction (6) of GeneralRow the label $(q-3,q-1)$ straightens to the negative of this same rectangle. For odd $q$ nothing changes. For even $q$, let $M=n_0+1=s-c$. In the notation of GeneralRow the increment at $M$ now satisfies
$$
           \dim I_M^{(c)}-\dim I_{M-1}^{(c)}= e_M-1.                        \tag{3}
$$
This follows since the formal coefficient at $M-1$ is $-1$ while the actual highest space is zero. All larger increments are unchanged.

In the quotient by the degree-zero shear kernels we compute shear cohomology first as in GeneralRow §4. For a starting site count $M'$ put $J'=s-M'$. The row $m$ gives the modules
$$
                 B_{M',c}=G(J',c-J')U_{M'c-1-J'}                             \tag{4}
$$
of total degree $m-J'$, with multiplicity $e_{M'}$ except for (3). The evaluation argument still applies since $J'\ge s-R=r\ge2$, and $M'\ge2$, $c\ge J'$ imply $M'c-1-J'\ge0$. The additional shuffle at (2) instead has shear degree $m+1$. Its entire row consists of one string $U_{n_0c-1}$ in column $-c-1$, including the trivial binary factor $\bigwedge^{c+1} U_c$. The only possible differential on subsequent pages goes to column $-c+1$ on row $m$. The target is a sum of
$$
                        U_{c-1}\otimes U_{n_0c+c},
$$
whose smallest index is $n_0c+1$. Thus this string survives. It has exactly the index of (4) at $M'=M$ and the same total degree $m-c$. This restores $e_M$ at the level of characters.

## 4. The action at the restored generator

We prove restoration also as a graded module. At every ordinary start $J'=s-M'$ we choose lifts through (5) of GeneralRow. In case (3), choose $e_M-1$ such lifts at $J=c$, and complete the basis at twist $J+1$. For twists at least $J+1$ the usual proof then gives (4) as modules with these bases. Since the total degrees $m-J'$ distinguish the starts, only the map from $J$ to $J+1$ for this $M$ still needs proof.

Write $X,Y$ for the binary letters, with $X$ highest, and let $d=J$ or $J+1$ denote the twist. At every column of the quotient complex retain the weight $-m$ in $Y$ on the **non-exterior** part, meaning the site polynomials together with their shear cochains, excluding the outer wedge $\bigwedge^j U_d$. This is a quotient of complexes. The minimum possible weight is $-m$ from the $m$ shear duals involving $Y$, the vertical differential preserves the weight, and the horizontal differential cannot decrease it. The subcomplex of degree-zero shear kernels projects to zero. Multiplication by $X^s$ respects this quotient.

In the quotient all $m$ such duals occur and there is no $Y$ in the polynomials. After removing the transverse determinant carried by those duals, the transverse type is the row $(R)$. Hence just one transverse letter $T$ suffices for the remaining calculation. At $n$ sites the two vertical terms in degrees $m,m+1$ are
$$
                W_n^d(R)\longrightarrow W_n^d(R-1),
        \qquad W_n^d(l)=[T^l]\operatorname{Sym}^n(\operatorname{Sym}^d
                                      \langle X,T\rangle).
$$
Here $[T^l]$ denotes the total $T$ weight space and the arrow is the sum of $X\partial_T$ over sites, up to a uniform choice of sign. Indeed the remaining shear duals form a transverse exterior power, of which only orders zero and one can occur in a row. Horizontal multiplication can only use $X^d$.

Thus for each subset $S$ of positive $Y$ exponents in the outer wedge, set $j'=|S|$ and $M'=s-j'$. There are just two horizontal columns $-j'-1,-j'$, according to whether the zero exponent is included. Multiplication by $X^d$ is injective and its image consists of the orbit sums having a site with zero $T$ exponent. The horizontal quotient is therefore the positive-site quotient $\overline W_{M'}^d(l)$. In the present case $s=q+1$, $d\le q-1$, so these counts have $M'\ge2$.

For $l=R,R-1$ the cap on the positive sites is automatic since $M'+d\ge s>R$. The induced vertical map is surjective. Subtract one from each positive exponent and identify $T^u$ with $u T^{u-1}$ for $u\ge1$ after setting $X=1$. This intertwines the induced derivative with the usual derivative since $u(u-1)$ is the coefficient on either side and the image of a linear term is discarded. The ordinary sum of derivatives on symmetric polynomials is onto by integrating in the mean coordinate. The kernel has dimension $e_{M'}$, also directly by the difference of positive-site counts at $R,R-1$ in formula (6) of GeneralRow for a row.

In total degree $m-J$ of the quotient we must therefore have $j'=J$. The least $Y$ weight at that degree is
$$
                       -m+J(J+1)/2,
$$
coming from $S=\{1,\ldots,J\}$. Its space has dimension $e_M$, and $X^s$ identifies these two quotient spaces at $d=J,J+1$ since it changes none of the exponents.

The projection from the full quotient by shear kernels induces an isomorphism at this weight. We check this on the shear-first spectral sequences. At vertical cohomology the projection simply retains the non-exterior weight $-m$, since it takes a weight summand of each column. For each ordinary copy in (4), represent the highest vector at the starting column by the exterior evaluation kernel. In alternating coordinates $w_1,\ldots,w_J$ and the fixed point $x$ its polynomial is proportional to
$$
       \prod_{i=1}^J [x,w_i]\prod_{i<j}[w_i,w_j]\,
          x_X^{Md-1-J}\prod_i w_{i,X}^{d-J},
$$
where the brackets here denote determinants. Projecting to the highest non-exterior weight sets $x=(1,0)$, giving a nonzero alternant with exponents $S=\{1,\ldots,J\}$. The multiplicity vectors are independent modulo the horizontal images from the preceding site count because they lift the increment quotient. This proves independence on the second page. The additional copy at $d=J$ has exterior exponents $\{0,\ldots,J\}$ and its highest vector already has non-exterior $Y$ weight $-m$, by the shuffle with $t=m$. It too survives on the second page, in a different bidegree. There are no higher differentials for a fixed $S$ in the projected complex since just two columns occur. This proves the claimed isomorphism by the dimensions and the survival in §3.

Thus $X^s$ acts isomorphically between the highest weight spaces of largest binary index in the two degrees. To conclude, put $\mathcal B_d=\mathcal O(Md-1-J,d-J)$ on $\mathbf P^1\times\mathbf P^J$, so $B_{M,d}=H^0(\mathcal B_d)$.

The map from degree $J$ into $\operatorname{Hom}(U_s,e_M B_{M,J+1})$ lands by commutativity in $e_M$ copies of
$$
  \ker\left(\operatorname{Hom}(U_s,B_{M,J+1})
         \longrightarrow\operatorname{Hom}(\bigwedge^2 U_s,B_{M,J+2})\right)
                                \simeq B_{M,J}.
$$
Indeed a linear assignment $v\mapsto b_v$ with $u b_v=v b_u$ divides locally by any generating section $v$ nonzero there, and these local quotients glue uniquely because $U_s$ is base-point free on this product. The source and target are sums of $e_M$ copies of the same irreducible at $J$. The highest weight calculation proves injectivity, hence the isomorphism. This restores exactly the missing start as a module.

## 5. Assembly

We now have [GeneralRow (8)](../mean-two/GeneralRow.md#4-several-repeated-root-modules-in-different-degrees) at every $s>L$, with $\delta=-1$. The identical Koszul proof gives (9)–(11) of that draft. The twist $MJ+\delta-J$ is nonnegative and at $M=r+1$ we still have $b_1=rm-R>0$. Thus the separate relation contributions and the generation bound through $s$ hold. Apply the argument of GeneralRow §7 at $s>L$ using [PlusPair](PlusPair.md) for positive $x$ and odd gaps. At $s=L$ use the free expansion directly.

For clarity, any remaining loss at adjacent gap is scalar, impossible since $ab-p$ is odd. If $s=5$ then $s=L$ and the twist-one comparison at a larger odd gap can use [the five-site supplement](../binary-kernel/Proof.md#4-the-small-site-count), whose sole exception again has only a scalar loss, at $a=6,b=9$. Even gaps use the quotient transfer. Thus (1) gives the proposition.
