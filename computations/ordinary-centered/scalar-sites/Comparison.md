# Reserving scalar sites in the ordinary Foulkes comparison

Research draft for review, 16 December 2026. Characteristic zero. This argument builds on [the two-site proof](../two-anchors/Comparison.md), referred to as **A**. It has not received independent mathematical or formal verification. We study ordinary multiplicities throughout.

## 1. Statement

Let $b\ge a\ge2$ be integers, $\lambda=(ab-m-p,m,\nu)$ a partition, $p=|\nu|$, $w=\nu_1$, $s=\ell(\nu)$, with missing entries zero. Write
\[
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
       \qquad H=\lceil60\sqrt m\log a\rceil .
\]
The logarithm is natural.

**Proposed theorem.** The following is sufficient for $T\ge S$.
\[
                         2w+10H+20\ \le\ a .                         \tag{1}
\]
In particular, for fixed $\delta>0$ and $m=o(a^2/(\log a)^2)$ the third row can reach $(1/2-\delta)a$ for all sufficiently large $a$. There is no additional restriction on the number of rows. The explicit constants are conservative. Keep the separate tests in A, which still allow larger $m$ in other ranges. Section 8 gives a strict family with third row $2a/5$.

The diagonal, a zero source from length greater than $a$, the case $m\le a$ and tails of width at most one follow from A, Section 8 and Appendix A. Hence assume $b>a$, $s\le a-2$, $m>a$, $w\ge2$. In (1) this implies $a\ge100$, $H\le a/10$, $\sqrt m<a$, $2m\le aH$ and $2(m+p)<a^2$ by $p\le aw$.

For $j$ sites write $Z_j(u)$ for the character in the letters $Y$ of symmetric polynomials of scalar degree $u$ on the centered locus
\[
                       \sum x_i=0,\qquad \sum Y_i=0 .
\]
We also use their unique extensions invariant under simultaneous translations, obtained by subtracting the means. Let $Z_j^\rho(u)=[s_\rho]Z_j(u)$ and take a negative scalar grade to mean zero. For $r=0,1,2$ set
\[
  G_r=h_r\!\left[\sum_{i\ge2}h_i(Y)\right],\qquad
  Z_j^{[r]}(u)=[s_\nu]G_r Z_j(u).
\]
Thus $G_r$ represents $r$ additional symmetric sites using only $Y$, each of degree at least two. All series are read in the given finite degree. Define
\[
 J=m-a-1,\quad Z=\sum_{t=0}^J Z_a^\nu(t),\qquad
 R=Z_{a-1}^{[1]}(J+1)+Z_{a-2}^{[2]}(J+2).
\]
We prove, apart from $J=0$ and $\nu$ a single row,
\[
                   T-S\ge (1-1/a)R \ge0 .                         \tag{2}
\]
The exception satisfies $T\ge S$.

## 2. The two comparisons

Use $I_j,M_{j,f}$ from A, Appendix A, for $\mu=(m,\nu)$ and take $D=I_{a+1}(\mu)-I_a(\mu)$. Thus $D$ counts the kernel of restriction by a zero site on unrestricted centered highest vectors. For $a<n\le b$ let
\[
 K_n=M_{n,a}-M_{n-1,a},\qquad C_n=M_{a,n}-M_{a,n-1}.
\]
By A, Section 2, using the [increment argument of Xuyang Peng](https://hexagonmath.org/pdf/2612.01518v1#page=5),
\[
         T-S\ge D-Z,\quad T-S=\sum_{n=a+1}^b(K_n-C_n),\quad
         C_n\le Z_{a-1}^\nu(m-n),\quad K_n\ge0 .                   \tag{3}
\]
We will obtain a second lower bound $R-a^{-30}D$ and show $Z\le a^8 R+a^{-30}D$. These two estimates suffice. The main change from A is in constructing $K_n$. We solve one transverse equation using a single denominator. We solve the other by centering and the scalar equation by a tensor product with $H$ pure scalar sites.

## 3. A lower bound at finite parameters

Use the integer parameters
\[
        L=a-w-1,\qquad k_n=n-w-H,\qquad k=k_{a+1}.
\]
Let $B_j(u;L)$ be the character of symmetric polynomials on $j$ sites of degree $u$ in unrestricted scalars $x_i$, with exponent at most $L$ at each site. Only the $Y$ variables are centered. Define
\[
 F_j^{[r]}(u)=[s_\nu]G_r\big(B_j(u;L)-B_j(u-1;L)\big).
\]
Without the bound on the exponents this would be $Z_j^{[r]}(u)$, since the scalar mean is an independent invariant. We prove for $a<n\le\min(b,m)$ and $t=m-n$ that
\[
             K_n\ \ge\ \sum_{r=0}^2 F_{k_n-r}^{[r]}(t+r) .         \tag{4}
\]
One may also retain any subset of the three terms. More generally the proof works at finite parameters when the lifting in A, Section 3 applies, $w\ge1$, $L=a-w-1\ge1$, $H\ge1$, $k_n\ge3$ and $2(t+k_n)\le HL$.

### 3.1. Solving the shear equation

In the quotient $\mathcal F$ of A, Section 3, the generators are $[x^iY^\alpha]$ in total degrees one through $a$. The operators $X,U_j,V_j$ act by the bracket derivations induced by $\partial_x,\partial_{Y_j},x\partial_{Y_j}$, dropping constants. By the lifting proof there, $K_n$ counts joint highest solutions at site degree $n$, $Y$ shape $\nu$, scalar grade $m$. The condition $2(m+p)<a^2$ has been checked.

Put $P=[x]$, $L_0=[Y]$ and $\mathcal R=\mathcal F/(L_0)$. Both $U_j$ and $X$ descend. After inverting $P$, the $V_j$ invariants restrict isomorphically to this slice. Indeed $Y\mapsto Y+vx$ sends $L_0$ to $L_0+vP$, so the unique correction uses $v=-L_0/P$. Restriction intertwines $U_j$ and, on the joint $U,V$ invariants, also $X$ because $[X,V_j]=U_j$. These assertions follow as well from (6) in A. A highest vector of shape $\nu$ on the slice lifts with denominator dividing $P^w$. Upon polarizing the brackets, each scalar coefficient is spanned by products of $w$ initial minors in the $Y$ array. A shear is a rank-one change, with at most one updated column per minor. Projection off constants and return to brackets preserve the bound, as in A, Section 4.

It suffices to construct $U,X$ solutions on $\mathcal R$ at $n-w$ sites and scalar grade $m-w$. Multiply them by $P^w$ and lift. This is injective by restriction and regularity. We use the shifted scalar grade, subtracting one per site. The required grade remains $t=m-n$.

### 3.2. The graded pieces for the other translation equation

In $\mathcal R$ keep only generators with $x$ exponent at most $L+1=a-w$. At shape $\nu$ each $Y$ degree at a single site is at most $w$, by horizontal Pieri, so the full cap is respected. The subalgebra is stable under $U,X$. At $k_n$ sites split by the number $r$ of sites with zero $x$ exponent. Such sites have $Y$ degree at least two. Write $j=k_n-r$ for the number with positive scalar exponent. The $U$ operators preserve $r$.

At $j>0$ simultaneous translation in $Y$ on the positive sites is ordinary translation. On the $r$ remaining sites it is translation modulo terms of $Y$ degree zero and one at each such site. These low degrees form a translation submodule on each site. Restriction to zero mean of $Y$ on the $j$ positive sites identifies the joint $U$ kernel at shifted grade $v$, in shape $\nu$, with the corresponding multiplicity space in
\[
                         G_r B_j(v+r;L).                           \tag{5}
\]
To invert, translate all sites by minus that mean and project away the low terms on the zero-exponent sites. This respects the quotient since the mean uses only the positive sites. To check caps one can first work with unbounded $Y$ degrees, using the equivariance and the per-site Pieri bound above after every operation. Each positive site's exponent is written as $1+h$, $0\le h\le L$, giving the shift by $r$. The two site sets are separately symmetric, as follows by selecting the zero-exponent subset before symmetrizing.

On the joint $U$ kernel write $X=X_0+X_1$, where $X_0$ preserves $r$ and $X_1$ increases it by one. Both components preserve that kernel. In (5), $X_0$ acts only on the scalar chains at the $j$ positive sites, with
\[
                   e_h\longmapsto (h+1)e_{h-1}\quad(h\ge1),
                      \qquad e_0\longmapsto0 .
\]
Here $e_h$ corresponds to exponent $1+h$. Projecting the derivative at $h=0$ to the same $r$ gives zero. At $r=k_n$ the space instead consists of the $U$ invariants on the zero-exponent sites alone and $X_0=0$. In particular, for $r=0,1,2$ the dimension of the $X_0$ kernel in grade $t$ is at least $F_j^{[r]}(t+r)$ by rank and nullity.

### 3.3. Correcting the terms that increase $r$

First work in the tensor product of these $k_n$-site $U$ invariants with
\[
                \operatorname{Sym}^H\langle[x],[x^2],\dots,[x^{L+1}]\rangle .
\]
Use the total scalar derivative. Its component preserving $r$ is $X_0$ plus the scalar derivative on the new factor. On each fixed $r$ it surjects from shifted grade $t$ to $t-1$. Indeed the displayed chain is conjugate by rescaling to the lowering chain on a binary form of degree $L$. Each of the $H+j$ positive sites has that chain. The simultaneous symmetric parts and $Y$ multiplicities commute with this $\mathfrak{sl}_2$ action, by (5). For $j=0$ the coefficient space simply carries the trivial action. The center of the weight string in ordinary chain indices is $(H+j)L/2$. The input index $t+r$ is at most $t+k_n\le m\le HL/2$, by (1) and $L\ge a/2$. In every irreducible string the lowering operator therefore covers the preceding weight. This also covers the zero target.

Start with a vector in the $X_0$ kernel at $r=0,1$ or $2$ and tensor it with $P^H$. Its derivative has only the term at the next $r$. Choose a linear right inverse just proved there, subtract that correction, and repeat in increasing order of $r$ until $k_n$. This gives a total solution. Multiply the two tensor factors in $\mathcal R$. Multiplication commutes with the derivations and preserves the count $r$ because all added factors have positive scalar exponent. The leading component is multiplication by $P^H$ in a polynomial ring, hence injective. In any dependence take the smallest initial $r$ with a nonzero input. Higher corrections cannot cancel this component. Thus the three initial spaces contribute their sum. Section 3.1 proves (4).


At small parameters the displayed differences in (4) can be negative. Each such term can be replaced by zero. For example at $a=7$, $n=8$, $m=11$, $\nu=(2,2)$ and the separate finite choice $H=3$, the differences are $(1,1,-1)$. At $a=13$, $n=15$, $m=21$, $\nu=(4,3,1)$ and $H=4$, the three differences are $510,1018,433$. Here $K_n=3368$ and $C_n=Z_{a-1}^\nu(6)=695$. The first difference by itself is too small and their sum is sufficient for this increment. Both examples use only Section 3.

## 4. Charging dimension losses to the unrestricted gain

Here and below $H$ again has the value in (1). Put $N=a-1$,
\[
 B=2H+w+4+(w\bmod 2),\quad d_c=w+5H+10,\quad
                  v_d=J+2+d-B .
\]
Let $W_d(v)$ count symmetric polynomials of scalar grade $v$ and $Y$ shape $\nu$ on $N$ independent sites with exactly $d$ sites of positive $Y$ degree. This is $[q^v]B_d(q)$ in A, Appendix B. Write $V_d$ for the same count at grade $v_d$ with each scalar exponent at most $H$. All counts at negative grades are zero. We use
\[
      D\ge\sum_{d=0}^N V_d,\qquad
      W_d(v)\le4a^{-58} V_d\quad(0\le v\le v_d-H).                \tag{6}
\]

The first assertion is precisely the recovery in A, Appendix B.1 with the current $H$. Its two distinguished sites have exponents $H+w+2$ and $H+2+(w\bmod2)$. For the second, A, Appendix D gives the partition ratio at most $a^{-58}$ for a gap at least $H$ and $a^{-28}$ for a gap at least $H/2$, throughout grades up to $m$. The tableau proof in A, Appendix B.2 works for every $d$ with the indicated grade gap. In detail, for each tableau with shift $\beta\le v$ the remaining scalar count is pairs of partitions with length bounds $d,N-d$. The larger length is at least $H$, so this factor has at least $1-ma^{-58}$ times the unrestricted partition count by removing a long part after conjugation. Convolution gives the two ratio estimates with factor two. At the target $v_d\le m$ the descent number is at most $\sqrt{2m}<H/2$. Removing an offending part from either partition therefore loses at most $4ma^{-28}$ of the target when we impose the two scalar caps. This proves (6).

We detail the bookkeeping used with (6). The spaces are symmetric under permutations of the ordinary sites. On $d$ sites of positive $Y$ degree and $e$ pure sites of positive scalar degree, this means separate symmetry in the two groups. Additional marks, when present, are $G_r$ for $0\le r\le2$. Each estimate is at the fixed total shape $\nu$ after multiplying by the marks. We also allow one specified $h_i$ instead of $G_1$.

* At fixed $d$, subtract one from the scalar exponent on every positive pure site. A partition of the remaining scalar weight with at most $e$ parts records those sites. If $e\le N-r-d$, it can be padded with zeros to $N-r-d$ positions. If $e>N-r-d$ and $N-r-d\ge H$, its count is at most twice the count with length at most $N-r-d$, by the same partition ratio argument. This is a dimension estimate and the pure sites carry trivial $Y$ action.
* To incorporate the marks into the $Y$-positive sites, choose the first absent scalar exponent in $0,\ldots,H$ among the $d$ sites and give it to all $r$ marks. Such a level exists because the total scalar grade under consideration is at most $m$ and $H(H+1)/2>m$. For a fixed recorded level the placement is injective. Indeed the scalar level separates the added symmetric factors from the others. The decomposition by occupied levels is equivariant in $Y$. The new grade costs at most $rH$.
* For a failure of the scalar cap $L$, first remove a high exponent $i>L$. On a pure site erase its part from the scalar partition, recording $i$. On a $Y$-positive site separate one occurrence at level $i$ and move it to a vacant level in $0,\ldots,H$ reserved separately from the marks. There are at least two vacant levels since $H(H-1)/2>m$. This move is injective for fixed old and new levels, by polarization in the symmetric power at level $i$ followed in reverse by multiplication, whose composite is the positive occupancy. One may select the largest offending level in a fixed group, first looking in the pure group. For the inverse the occupancy is read from the image. The scalar saving is at least $L+1-H$ before adding the marks. In this cap estimate we do not strip ones from the pure sites.

These arguments use the direct sum over the pure scalar weight and level profiles. For fixed recorded data, inversion on the $Y$-positive factors recovers the entire original profile. Pure scalar dimensions can be compared independently. The image is counted in $W_{d+r}(v)$, with the possible factor two for the pure length. We only apply this when $d+r\le N$.

## 5. From finite scalar counts to centered dimensions

We will need the following estimates, each with error at most $a^{-40}D$. Take $0\le r\le2$, $0\le u\le J+r$, $k-r\le j\le a-r$.
\[
 \begin{aligned}
   Z_{a-r}^{[r]}(u)-Z_j^{[r]}(u)&\le a^{-40}D,\\
   Z_j^{[r]}(u)-F_j^{[r]}(u)&\le a^{-40}D \quad (j\le N-r).
 \end{aligned}                                                    \tag{7}
\]
Only the first estimate is required when $j>N-r$. We will also need a free algebra estimate. Write
\[
   \mathcal A_{\rm free}=
   \operatorname{Sym}\!\left[\sum_{i\ge2}q^i+
       \sum_{i\ge1}q^ih_1+\sum_{i\ge0,\ell\ge2}q^ih_\ell\right].
\]
This is $Q\mathcal A$ of A with the count marker set to one. Write $A^\rho(u)=[s_\rho q^u]\mathcal A_{\rm free}$. In $[s_\nu q^u]G_r\mathcal A_{\rm free}$ restrict the degree in $Y$ outside the marks to at most $d_c$. The result is at most
\[
                           Z_{k-r}^{[r]}(u)+a^{-40}D.              \tag{8}
\]
The restriction counts the total number of letters outside the marks.

**Restriction.** From $\ell$ centered sites to $\ell-1$ the kernel is spanned by images of orbit sums with every site nonempty. In the independent ring these sums span the kernel by the orbit basis. In the centered quotient, lift a kernel element to a symmetric polynomial. Its restriction belongs to the ideal of the sums of the letters. Write it as a sum of those linear generators times coefficients and average the coefficients over the $\ell-1$ sites. Extend the coefficients symmetrically by surjectivity on independent sites and subtract the corresponding ideal element upstairs. This gives a lift vanishing on the independent restriction. Surjectivity on centered sites follows from the same independent restriction. This proof preserves all grades and works after taking products with $G_r$ and Schur multiplicities.

Telescope these kernels for $k-r<\ell\le a-r$. If $\ell=a-r$, eliminate the last site by writing its coordinates as minus the sums of the others. This realizes the centered functions injectively on $N-r$ independent sites. Every remaining site is still nonempty. Otherwise use the original $\ell$ sites. In both cases the number $l$ of nonempty ordinary sites satisfies $l\ge k-r$, $l\le N-r$. If $d$ have positive $Y$ degree the other $e=l-d$ have positive scalar degree. Apply the first two operations in Section 4 to get
\[
                v\le J+2-(k-r-d)+2H\le v_{d+r}-H,
\]
since $k\ge B+3H$. This gives the first estimate of (7).

**Scalar cap.** The difference defining $F$ loses at most the full omitted dimension at grade $u$. Before centering $Y$, the omitted scalar monomials on the $j$ sites give an upper bound, since centering preserves scalar profiles. Apply the last operation in Section 4, adding the marks as well. This gives
\[
                v\le J+2-(L+1)+3H\le v_{d+r}-H
\]
by $L+1\ge B+4H$. Here $j\le N-r$, so every placement fits. This proves the second estimate of (7).

**Free algebra.** The unrestricted algebra of symmetric functions on vector sites in each bidegree has the stable orbit sums as a basis and is polynomial on the single-site power sums of positive total degree. Indeed products of power sums equal their distinct-site terms plus collisions with fewer sites. The triangular change of basis has nonzero diagonal in characteristic zero. Killing the single-letter sums yields $\mathcal A_{\rm free}$. Its restriction onto a finite centered ring is surjective, with kernel spanned by images of the original stable orbit sums of length greater than the number of sites. This follows by lifting the ideal of letter sums as in the preceding restriction argument. In particular $Z_j^\rho(u)\le A^\rho(u)$.

For (8) these long sums have $l> k-r$ occupied sites, $d\le d_c$, $e=l-d\ge0$. We have $N-r-d\ge H$, so even if $e$ is very large the first operation in Section 4 applies. The same grade estimate as for restriction proves (8).

For clarity, the polynomial factors lost in these estimates are small compared with (6). In a single estimate one may record $l$ (at most $2a^2+1$ choices since $u+p\le2a^2$), $d$ (at most $a+1$), an offending level (at most $a^2+1$), two vacant levels (at most $(a+1)^2$), the resulting scalar grade (at most $a^2+1$) and which of the at most three operations involving a high level occurred, including none. There are at most $a^{12}$ records for $a\ge100$. For each, (6) bounds the cost by $8a^{-58}D$, giving the claimed errors.

In applying (4) we can fix $k$ in place of $k_n$ for every $n$. Use the $k$ active sites and $H$ scalar sites, then multiply the constructed $U,X$ solutions by $P^{n-a-1}$ before the final $P^w$ and shear lift. All added factors have shifted grade zero. The proof works at the same shifted grade $t=m-n\le J$ because $t+k\le m$. Thus only $j=k-r\le N-r$ is needed in (7). Using $r=0$ for every $n\le m$ and $r=1,2$ at $n=a+1$ gives from (3), (4) and (7)
\[
                         T-S\ge R-a^{-30}D .                       \tag{9}
\]
Indeed $Z_{a-1}^\nu(t)\le Z_a^\nu(t)$, the number of terms is at most $m+2$, and $C_n=0$ for $n>m$.


## 6. Obtaining the additional two contributions

Outside $J=0$ with $\nu$ a single row, we claim
\[
                          Z\le a^8 R+a^{-30}D .                    \tag{10}
\]
The shift by one deserves attention. There is no nonzero symmetric linear function of the centered scalars. We give details to avoid assuming monotonicity in scalar grade.

First suppose $p\le d_c$. In this case the free comparison in A, Section 6 gives
\[
               \sum_{t=0}^J A^\nu(t)
                    \le a^8 [s_\nu q^{J+1}]G_1\mathcal A_{\rm free}
\]
with the following count of copies. Separate one nonlinear generator of transverse size $j\ge2$ from a level $i\ge0$, or, when all generators containing $Y$ are linear in $Y$, polarize two such generators and project to the symmetric square. The projections over all ordered pairs of levels are jointly injective on shape $\nu$ since their common kernel is alternating in all letters and $w\ge2$. The exposed letters supply one mark. Keep the rest, increasing the scalar partition weight by $J+1-t$ plus the removed levels. At weight at least two this can be done injectively by increasing the largest part, or using a single part when starting empty. For each fixed shift, the input weight is recoverable. If the new partition weight is one, then $t=J$ and the only removed level was zero. On the remaining transverse sites increase grade by one by multiplying by the sum of their scalar coordinates. This is injective by the independent-site description of the free transverse factors, with the number of sites fixed. Their positive $Y$ degrees and the lower bound of one on scalar levels at linear factors persist. If no transverse factor remains we have exactly the exception. Separate copies suffice for this adjustment. The number of copies is at most
\[
          2(J+1)\big((p+1)(J+1)+(J+1)^2\big)\le a^8 .
\]
By (8) and monotonicity in the number of centered sites this proves (10) in this case.

Now let $p>d_c$. Use the translation-invariant extensions of the functions counted in $Z_a^\nu(t)$. A site is called nonlinear in a monomial when its $Y$ degree is at least two. All coefficient extractions below are equivariant in $Y$. We estimate the dimensions of successive images and continue on the common kernel each time.

**First extraction.** At the last site take the coefficients of scalar degree $i$ and transverse degree $j\ge2$, putting the other $a-1$ sites on their centered locus. Use all $i$ for $t<J$ and only $i\ge1$ for $t=J$. The residual scalar grade is $t-i$ and each image is bounded by $Z_{a-1}^{[1]}(J+1)$. Indeed for fixed $t,i$ we can keep all $j$ inside $G_1$ and multiply by an invariant of scalar degree $J+1-t+i\ge2$. Symmetric power sums in degrees two and three are nonzero on at least three centered sites, and their products realize every such degree. The polynomial ring on a centered locus has no zero divisors.

On the kernel these same coefficients vanish with the other sites independent. To see this, translate the other sites to zero mean and simultaneously subtract that mean from the last site. Substitution can only lower the degrees in the last site, separately in $x$ and $Y$. The tested set of bidegrees is upward closed. Symmetry gives the assertion at every site. Thus at $t<J$ only polynomials of degree at most one in $Y$ at each site remain. At $t=J$, a nonlinear site in any remaining monomial has scalar exponent zero.

**Two nonlinear sites.** At $t=J$ take terms nonlinear at both of the last two sites and center the others. The distinguished terms have scalar exponents zero on both sites. Their symmetry gives precisely the mark space $G_2$ as an ambient space. Multiply the remaining coefficient by the centered scalar power sum of degree two to bound the image by $Z_{a-2}^{[2]}(J+2)$. As in the first extraction, the common kernel has no monomials nonlinear at two sites, by translating the remaining sites to zero mean.

**One nonlinear site.** At $t=J$ extract the remaining nonlinear degrees $j\ge2$ at the last site and put the others on their centered locus. Write $p'=p-j$. All $p'$ letters on the others occupy distinct sites before passing to this locus. When $p'\le d_c$ the image for each $j$ is bounded by
\[
           [s_\nu q^J] h_j\mathcal A_{\rm free}.
\]
If $p'>0$ we can increase the grade by one on the free transverse part using the multiplication above. If $p'=0$ we have only a scalar partition. Increasing the largest part works for $J\ge2$, and $J=1$ gives zero. The only obstruction would be $J=0$ and $\nu$ a row, excluded here. Summing over these $j$ and using (8) therefore costs at most $Z_{a-1}^{[1]}(J+1)+a^{-40}D$.

For $p'>d_c$ eliminate one of the remaining centered sites. At least $p'-1$ sites of positive $Y$ degree remain on $N-1$ independent sites, since every unchanged site keeps its letter. With $d$ such sites insert the single mark at an absent level as in Section 4. The grade is at most $J+H\le v_{d+1}-H$ by the choice of $d_c$. The support profiles can be taken together for all $j$ because the mark recovers its own degree. Inequality (6) gives a cost at most $a^{-40}D$, with fewer records than in Section 5.

**All sites linear or constant in $Y$.** The remaining kernel, including the cases $t<J$, has all $p$ letters on distinct sites in each monomial. Eliminate the last site on the centered locus. At least $d\ge p-1\ge d_c$ of the $N$ independent sites still have positive $Y$ degree, with grade at most $J\le v_d-H$. By (6) this costs at most $a^{-40}D$ per $t$.

Together the first extraction uses at most $(J+1)^2$ copies of the first term in $R$. The further extractions use at most one copy of each term. The errors total at most $(J+3)a^{-40}D$. This proves (10).

## 7. Conclusion and exceptional case

In the ordinary case take the convex combination of the first inequality of (3) and (9) with respective weights $2a^{-30}$ and $1-2a^{-30}$. By (10) the coefficient of $D$ in the resulting lower bound is nonnegative, and the coefficient of $R$ is at least $1-1/a$. This proves (2).

If $J=0$ and $\nu=(p)$ then $p=w<k$. In scalar degree zero no orbit sum of transverse weight $p$ can have more than $p$ occupied sites. The stable restriction in Section 5 is exact at $k$ and $a-1$ sites. There is also no scalar truncation loss. Thus
\[
              K_{a+1}\ge F_k^{[0]}(0)=Z_{a-1}^\nu(0)\ge C_{a+1}.
\]
All later $C_n$ vanish, proving $T\ge S$ in this case as well.

## 8. A strict family

Take $a\ge10^{11}$ divisible by ten, $b=a+1$, $m=2a$, $w=2a/5$ and $\nu=(w^s)$ with $1\le s\le a-6$. Fill out the first row to $a(a+1)$ boxes. These are partitions and (1) holds since
\[
             \frac{10H+20}{a}\le
                    600\sqrt2\,\frac{\log a}{\sqrt a}+\frac{30}{a}<1/5.
\]
The middle function decreases on this range and one can use $\log(10^{11})<26$, $\sqrt2<3/2$, $\sqrt{10^{11}}>300000$ at its left endpoint. The third row is above the $a/3$ limit of the main inequality of A.

There is a nonzero source. On $a$ columns take the determinant on the first $s+2$ rows and $s+2$ chosen columns to power $w$. Use two disjoint additional pairs for two-row determinants to powers $a$ and $3a/5$. Each column degree is at most $b$, and the second weight is $w+a+3a/5=2a$. Fill every column to degree $b$ with the first coordinate. The average over column permutations is highest of the required weight and nonzero on generic real inputs with positive first coordinates, by evenness of the powers.

Let $P_l(u)$ count partitions of $u$ using only parts from $2$ through $l$. Then the excess satisfies
\[
           T-S\ge(1-1/a)P_{a-1}(a)>0 .
\]
Indeed the first term of $R$ suffices. Use $h_w$ for the mark. On the $a-1$ centered sites take an initial $(s-1)$-row transverse determinant to power $w$ and symmetrize, using $1$ for $s=1$. Its nonvanishing follows by choosing $s-1$ independent columns and balancing their sum in a spare column. Its shape is $(w^{s-1})$, which together with $h_w$ supplies $(w^s)$ by Pieri. The independent scalar invariant ring on these centered sites is polynomial in elementary symmetric functions of degrees $2,\ldots,a-1$, by the symmetric polynomial theorem and the single equation of the scalar mean. This gives the claimed count at grade $J+1=a$.

The bound (1) still excludes arbitrary third rows and the quadratic scale for $m$. The argument proves no injectivity statement for the canonical map.


## 9. An explicit inverse and finite checks

Here is one way to make the choice in Section 3.3 reproducible. Write $D_0$ for the lowering operator on all positive sites, including the $H$ reserved sites, and let $E$ act on each chain by
\[
            E e_h=\frac{(h+1)(L-h)}{h+2}e_{h+1}\quad(h<L),
                    \qquad E e_L=0 .
\]
On a defect $y$ at index $t+r-1$ the commutator $[D_0,E]$ acts by $\alpha=(H+j)L-2(t+r-1)>0$. A preimage is
\[
  \sum_{i\ge1}\frac{(-1)^{i-1}E^iD_0^{i-1}y}
                        {i!\,\alpha(\alpha+1)\cdots(\alpha+i-1)} .
\]
Indeed $D_0E^iD_0^{i-1}y=E^iD_0^iy+i(\alpha+i-1)E^{i-1}D_0^{i-1}y$, giving cancellation. The sum terminates by nilpotence. These chain operations commute with multiplying the factors into the bracket algebra because they act by the same rules on the reserved and other positive sites.

The review package checks 287 lifts with rational coefficients, including 212 with two transverse rows. It tests their initial components, caps and raising equations. Separate calculations compare (4) with 3,193 exact increment pairs for 11,797 choices of the number of scalar sites and test the loss estimates before applying the large-parameter bounds. These checks illustrate the argument at small values. The general proof depends on the preceding inequalities.

