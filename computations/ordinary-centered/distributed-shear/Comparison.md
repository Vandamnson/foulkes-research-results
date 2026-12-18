# Ordinary Foulkes multiplicities with a third row approaching the outer degree

Local research draft, 16 December 2026. Work over the complex numbers, or extend scalars from characteristic zero. Independent review and formal verification are pending. No claim of priority is made.

## 1. The result

Work in characteristic zero. Let $b\ge a\ge2$ be integers, $\lambda=(ab-m-p,m,\nu)$ a partition, $p=|\nu|$, $w=\nu_1$, $s=\ell(\nu)$, with missing entries zero. Write
\[
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
       \qquad H=\lceil80\sqrt m\log a\rceil .
\]
The logarithm is natural.

**Proposed theorem.** The following is sufficient for $T\ge S$.
\[
                       \boxed{\quad w+64H+1\le a.\quad}             \tag{1}
\]
In particular, for $m=o(a^2/(\log a)^2)$ and each fixed $\delta>0$ one can take $w\le(1-\delta)a$ eventually. There is no further constraint on the number of rows or their total area. Section 8 gives a family with $w/a\to1$, positive source and strictly larger target.

The construction uses pure scalar factors twice. They enforce vanishing when a site is deleted and carry part of a shear correction. This gives a bound in terms of $a-w$.

The diagonal is immediate. The source is zero if $\ell(\lambda)>a$ by Pieri. The cases $m\le a$ and $w\le1$ follow from Appendix A and Section 3.4, respectively. Henceforth suppose $b>a$, $s\le a-2$, $m>a$ and $w\ge2$. Condition (1) implies $a\ge100$, $H\le a/64$, $2m\le aH$ and $2m+p<a^2$ since $p\le aw$. Put $\mu=(m,\nu)$. Call each vector argument a site and write its coordinates as a scalar $x$ and further letters $Y$.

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
Except when $J=0$ and $\nu$ is a single row of size at most $30H$, we prove
\[
                   T-S\ge (1-1/a)R \ge0 .                         \tag{2}
\]
The exception satisfies $T\ge S$.

## 2. The two comparisons

Write $I_j(\rho)$ for the multiplicity of shape $\rho$ on $j$ centered sites, now taking highest weight in all the letters $x,Y$. As in Appendix A, let $M_{j,f}$ denote the multiplicity of $(jf-|\mu|,\mu)$ in $h_j[h_f]$ and put $D=I_{a+1}(\mu)-I_a(\mu)$. This is the dimension of the kernel of restriction by a zero site in shape $\mu$ from $a+1$ centered sites to $a$. The required first rows are legal by $2m+p<a^2$. For $a<n\le b$ set
\[
 K_n=M_{n,a}-M_{n-1,a},\qquad C_n=M_{a,n}-M_{a,n-1}.
\]
Following the [increment comparison of Xuyang Peng, equations (2.1) to (2.3)](https://hexagonmath.org/pdf/2612.01518v1#page=5), we have
\[
         T-S\ge D-Z,\quad T-S=\sum_{n=a+1}^b(K_n-C_n),\quad
         C_n\le Z_{a-1}^\nu(m-n),\quad K_n\ge0 .                   \tag{3}
\]
The identity telescopes and the first estimate is proved in Appendix A. Multiplication by the initial pure power gives $K_n\ge0$. Taking the top degree $n$ at the last site in a translation-invariant polynomial of cap $n$ has kernel the previous cap space by symmetry. The coefficient at that degree is translation invariant in the other sites, by translating all sites and comparing the terms of degree $n$. By horizontal Pieri,
\[
 C_n\le \sum_{\mu/\eta\ \mathrm{horizontal},\ |\mu|-|\eta|=n} I_{a-1}(\eta).
\]
Each such $\eta$ interlaces $\nu$ with $|\eta|-p=m-n$. Branching in $x$ proves the remaining bound.

Sections 3 to 5 will give $T-S\ge R-a^{-30}D$. Section 6 will bound $Z$ by $a^8 R+a^{-30}D$ outside the exception. We will combine the two lower bounds on $T-S$ to eliminate the unknown $D$.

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
One may also retain any subset of the three terms. More generally the proof works at finite parameters when $2m+p\le(n-1)a$, $w\ge1$, $L=a-w-1\ge1$, $H\ge1$, $k_n\ge3$ and $2(t+k_n)\le HL$.

### 3.1. Solving the shear equation

In the algebra $\mathcal F$ of Appendix B the generators are $[x^iY^\alpha]$ in total degrees one through $a$. They arise from setting the initial pure power to zero in the symmetric algebra on degree-$a$ forms. Inside a bracket the operators $X,U_j,V_j$ act by $\partial_x,\partial_{Y_j},x\partial_{Y_j}$, dropping constants. They extend by the product rule. By Appendix B, $K_n$ counts their joint kernels at site degree $n$, $Y$-highest shape $\nu$ and scalar grade $m$.

Put $P=[x]$, $L_0=[Y]$ and $\mathcal R=\mathcal F/(L_0)$. Both $U_j$ and $X$ descend. After inverting $P$, the $V_j$ invariants restrict isomorphically to this slice. Indeed $Y\mapsto Y+vx$ sends $L_0$ to $L_0+vP$, so the unique correction uses $v=-L_0/P$. Restriction intertwines $U_j$ and, on the joint $U,V$ invariants, also $X$ because $[X,V_j]=U_j$. A highest vector of shape $\nu$ on the slice lifts with denominator dividing $P^w$. Upon polarizing the brackets, each scalar coefficient is spanned by products of $w$ initial minors in the $Y$ array. A shear is a rank-one change, with at most one updated column per minor. Projection off constants and return to brackets preserve the bound, as detailed in Section 4.1.

It suffices to construct $U,X$ solutions on $\mathcal R$ at $n-w$ sites and scalar grade $m-w$. Multiply them by $P^w$ and lift. This is injective by restriction and regularity. We use the shifted scalar grade, subtracting one per site. The required grade remains $t=m-n$.

### 3.2. The graded pieces for the other translation equation

In $\mathcal R$ keep only generators with $x$ exponent at most $L+1=a-w$. At shape $\nu$ the $Y$ degree at a single site is at most $w$, by horizontal Pieri, so the full cap is respected. The subalgebra is stable under $U,X$. At $k_n$ sites split by the number $r$ of sites with zero $x$ exponent. Such sites have $Y$ degree at least two. Write $j=k_n-r$ for the number with positive scalar exponent. The $U$ operators preserve $r$.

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
Use the total scalar derivative. Its component preserving $r$ is $X_0$ plus the scalar derivative on the new factor. On each fixed $r$ it surjects from shifted grade $t$ to $t-1$. Indeed the displayed chain is conjugate by rescaling to the lowering chain on a binary form of degree $L$. Each of the $H+j$ positive sites has that chain. The simultaneous symmetric parts and $Y$ multiplicities commute with this $\mathfrak{sl}_2$ action, by (5). For $j=0$ the coefficient space simply carries the trivial action. The center of the weight string in ordinary chain indices is $(H+j)L/2$. The input index $t+r$ is at most $t+k_n\le m\le HL/2$, by (1) and $L\ge64H$. In every irreducible string the lowering operator therefore covers the preceding weight. This also covers the zero target.

Start with a vector in the $X_0$ kernel at $r=0,1$ or $2$ and tensor it with $P^H$. Its derivative has only the term at the next $r$. Choose a linear right inverse just proved there, subtract that correction, and repeat in increasing order of $r$ until $k_n$. This gives a total solution. Multiply the two tensor factors in $\mathcal R$. Multiplication commutes with the derivations and preserves the count $r$ because all added factors have positive scalar exponent. The leading component is multiplication by $P^H$ in a polynomial ring, hence injective. In any dependence take the smallest initial $r$ with a nonzero input. Higher corrections cannot cancel this component. Thus the three initial spaces contribute their sum. Section 3.1 proves (4).


At small parameters the displayed differences in (4) can be negative. Each such term can be replaced by zero. For example at $a=7$, $n=8$, $m=11$, $\nu=(2,2)$ and the separate finite choice $H=3$, the differences are $(1,1,-1)$. At $a=13$, $n=15$, $m=21$, $\nu=(4,3,1)$ and $H=4$, the three differences are $510,1018,433$. Here $K_n=3368$ and $C_n=Z_{a-1}^\nu(6)=695$. The first difference by itself is too small and their sum is sufficient for this increment. Both examples use only Section 3.

### 3.4. Tails of width zero or one

For completeness apply the Schur involution in $Y$ followed by specialization to one variable $y$. This keeps precisely column shapes (including the empty shape). Before multiplying by the Weyl factors that involve the first two letters $1,q$, the generating function for all outer degrees $l$ at inner degree $c$ becomes
\[
       \prod_{i=0}^{c-1}(1+zyq^i)\,
                        \prod_{i=0}^c(1-zq^i)^{-1}.
\]
Indeed positive degrees above one in the inner transverse alphabet vanish after the involution and specialization. Linear transverse generators become exterior. The coefficient of $z^l y^k$ equals
\[
     q^{\binom k2}\frac{(q)_{l+c-k}}{(q)_{l-k}(q)_{c-k}(q)_k},
           \qquad (q)_r=\prod_{i=1}^r(1-q^i),
\]
by choosing distinct linear levels and weakly increasing pure levels using Gaussian polynomials. It vanishes if $k>\min(l,c)$. This is symmetric in $l,c$. The Weyl factors $(1-q)\prod_j(1-Y_j)(1-Y_j/q)$ for the two initial letters are common to both orientations. Applying the same involution and specialization to these factors preserves the equality, proving $S=T$.

## 4. Distributing the shear

Set $N=a-1$, $M=N-w$, $d_c=30H$. The $Y$-degree of a site is its total degree in the letters following $x$. For $d+e=N$ let $W_d(v)$ count symmetric polynomials of shape $\nu$ in $Y$ and scalar degree $v$ with exactly $d$ sites of positive $Y$-degree in each monomial. The other $e$ sites are pure scalar sites, possibly empty. Counts are zero at negative grades. We will prove
\[
 \boxed{\quad 0\le v\le J+4H,\qquad
       d\ge d_c\ \text{or}\ v\le J-5H
            \quad\Longrightarrow\quad W_d(v)\le a^{-68}D .\quad}   \tag{6}
\]
In each case the grade must lie in the indicated range. We first construct a family of independent vectors contributing to $D$.

### 4.1. Using two sources for the same translation

Introduce $W^+_{d,e'}(v)$ on $d+e'$ sites as for $W_d(v)$ with the additional condition that a site of $Y$-degree one has positive scalar exponent. We call the forbidden combination a transverse singleton. A superscript in parentheses $(H)$ on a count will further bound all scalar exponents by $H$.

Fix any $0\le f\le\min(w,e)$ and put
\[
 g=w-f,\qquad A=H+2+g,\qquad C=H+2+(g\bmod2),\qquad
 B=A+C,\qquad v_*=m-e-B=J+2+d-B .
\]
For this individual choice of $d,f$ we claim
\[
                 D\ \ge\ W^{+,(H)}_{d,e-f}(v_*).                 \tag{7}
\]
At $f=0$ we may omit the prohibition on transverse singletons and use $W_d^{(H)}(v_*)$. The construction works also with arbitrary integers $H\ge0$ in (7). We never sum (7) over different choices of the parameters.

Write the input in bracket form. A product of brackets denotes the permutation average of the corresponding monomials at distinct sites, one per site. Include a bracket $[1]$ for every empty site. Equivalently, products belong to the symmetric algebra on the vector space of single-site polynomials. The correspondence is a vector space isomorphism at fixed site count and commutes with linear changes of letters. Multiplication of brackets followed by this correspondence symmetrizes over the combined set of sites.

Multiply every pure site of the input by its own $x$. This reversible operation gives a bracket polynomial $F$ on $N-f$ sites, with scalar degree $m-B-f$ and exponents at most $H+1$. All sites are nonempty. At $f>0$ the only allowed singleton in $F$ is $P=[x]$. Let $L_0=[Y]$ be the column of linear brackets.

For two additional distinguished sites $i,j$ form the following element on those sites and $N$ free sites. The letter $z$ is an auxiliary indeterminate.
\[
 x_i^A x_j^C P^f [z^g](1+z)^w
 F\left(x,\ Y-x\,\frac{zY_i/x_i+L_0/P}{1+z}\right).             \tag{8}
\]
First treat the shift parameters as independent of the brackets in $F$, applying the substitution to every bracket. Then replace them by the displayed expressions. The $f$ extra free sites enter through $P^f$ and the terms containing $L_0$.

By matrix Cauchy, at fixed scalar monomial a polarized $Y$-highest polynomial of shape $\nu$ is spanned by products of $w$ initial minors. Here the rows of each minor are the first letters of $Y$, and its columns are chosen sites. To see the spanning statement, act by arbitrary changes of site basis on the product for the highest weight on both sides and expand the resulting minors. Each minor is affine in a common vector shift multiplied by the row of scalar entries, since the change has rank one. This applies before returning to brackets. Therefore the polynomial in the common shift has degree at most $w$.

A homogeneous shift term using $u$ copies of $Y_i/x_i$ and $h$ copies of $L_0/P$ has the factor $z^u(1+z)^{w-u-h}$. For the coefficient in (8), $u\le g$ and $h\le w-g=f$. Thus (8) is polynomial and divisible by $x_i^{H+2} x_j^{H+2}$. The shift preserves the total degree in each original site, and every added free bracket has degree one. The scalar degree is $m$. Each of $Y_i/x_i$ and $L_0/P$ changes by $b'$ under $Y\mapsto Y+xb'$, for any constant vector $b'$. Their weighted average changes by $b'$ as well. Equivariance in $Y$ and this invariance give full highest weight $\mu=(m,\nu)$.

### 4.2. Recovery after centering

Sum (8) over all ordered pairs $i\ne j$ on $N+2=a+1$ sites, interpreting the free bracket products by permutation average. The result vanishes when any site is zero and so gives an element counted by $D$ on the centered locus. There specialize
\[
  x_1=T_0,\quad Y_1=0,\qquad
  x_2=-T_0-\sum_{l\ge3}x_l,\qquad Y_2=-\sum_{l\ge3}Y_l .
\]
Reduce modulo $x_l^{H+2}$ for all $l\ge3$ and take the coefficient of $T_0^B$. Only $(i,j)=(1,2),(2,1)$ can survive by divisibility. Of their terms, only $u=0$ contributes since every use of $Y_i/x_i$ lowers the degree in $T_0$.

When $f>0$, discard monomials having any transverse singleton among the free sites. Every term with $h>0$ is discarded, since it contains an explicit $L_0$ on a separate free site. When $f=0$, $h$ is already zero and this projection is omitted. The remaining expression is
\[
                    2(-1)^A \binom wg\,P^f F .                    \tag{9}
\]
Indeed $A$ and $C$ have the same parity, and the surviving coefficient of $(1+z)^w$ is $\binom wg$. The free scalar cutoff does not change this term. Multiplication by $P^f$ is injective in the bracket algebra and the first scalar multiplication was reversible. This proves (7).

The singleton restriction matters even before centering. With $w=f=1$ and $F=[Y_1]$ for one transverse letter, the free expression is $P[Y_1]-[Y_1]P=0$. Here the subscript on $Y$ indexes a letter. Section 4.4 will replace all offending singletons without a large increase in scalar grade.

### 4.3. Comparing two scalar grades

For this step take
\[
 f=\min(w,\max(0,e-H)).
\]
If $e\ge H$, then $e-f\ge H$ and $d-g=\min(d,M-H)$. If $e<H$ we have $f=0$ and $d-w>M-H$. We claim the following comparison for $0\le v\le v_*-H$.
\[
 \begin{array}{ll}
  W^+_{d,e}(v)\le4a^{-78}D & (e\ge H),\\
  W_d(v)\le4a^{-78}D       & (e<H).
 \end{array}                                                       \tag{10}
\]
The grade $v_*$ is at most $m$. We give the details, in particular because the number of pure sites changes in the first line.

Select the $d$ sites of positive $Y$-degree before symmetrization. When $e\ge H$, further fix the number $l$ of linear sites among them. These linear sites use scalar exponents starting at one. The other $d-l$ have $Y$ degree at least two and scalar exponents starting at zero. All choices of the subsets give the induced permutation module, so restricting to one choice and imposing the stabilizer symmetry suffices. Before imposing symmetry let the space of $Y$-highest polynomials with these site degrees and no scalars carry the natural action of $\mathfrak S_l\times\mathfrak S_{d-l}$. For each pair of Specht modules $[\sigma]\otimes[\tau]$ in it, simultaneous symmetry with the scalar factors gives the product
\[
 s_\sigma(q,q^2,\ldots)\ s_\tau(1,q,\ldots)\ h_e(1,q,\ldots)
\]
by Schur–Weyl duality and self-duality. Here $q$ records scalar degree and the last factor counts pure sites. For the lower construction at $v_*$ replace $e$ by $e-f$ and end all alphabets at $q^H$. For $e<H$ use a single group $\mathfrak S_d$ for all positive $Y$ sites, with scalar alphabet starting at $q^0$. Use the unrestricted form of (7). The pure factor then has the same length on both sides.

Standardize each semistandard tableau by ordering equal entries from left to right. For a standard tableau of size $j$ the exponents in the resulting order are weakly increasing with strict steps at the descents, where the next number is in a lower row. Conversely these steps precisely ensure the required standardization. For starting exponent $b'\in\{0,1\}$, subtract $b'$ and the number of preceding strict steps from each exponent. The result describes a partition of length at most $j$, with fixed grade shift
\[
         b'j+\sum_{i\text{ a descent}}(j-i).
\]
For $h$ descents the sum is at least $h(h+1)/2$. The finite alphabet bounds each part by $H-b'-h$. Only shifts at most $v$ matter. Thus every part bound is at least $H/2$ since $h\le\sqrt{2m}$. The pure sites contribute a partition with length bound $e$ or $e-f$ and no shift.

By Appendix C, for the ordinary partition numbers $\mathsf p(s)$ at $s\le m$, decreasing the grade by at least $H$ reduces the count by a factor at most $a^{-78}$. The factor for a decrease at least $H/2$ is at most $a^{-38}$. At length bound at least $H$, the partition count is between $(1-ma^{-78})\mathsf p(s)$ and $\mathsf p(s)$. Indeed conjugate the partition and remove a part greater than the length bound, summing over its size.

Among the partition factors there is one with length at least $H$ on both sides. Use the pure factor if $e\ge H$ and the factor of length $d$ otherwise. All other lengths are unchanged. Hence before the bounds on the largest parts, convolution gives the comparison with factor $2a^{-78}$, including the possible shortening of the pure factor. Within the target, the same argument gives $2a^{-38}$ for a decrease of at least $H/2$. Removing one offending part from one of at most three partitions therefore loses at most $6ma^{-38}$ of the target. This is less than half. Summing with the same nonnegative Specht multiplicities and applying (7) proves (10).

### 4.4. Removing the transverse singletons

We prove (6). If $e<H$ the second line of (10) suffices, since $v_*\ge J+M-3H-3$ and $M\ge64H$. Assume $e\ge H$. Fix the number $c$ of transverse singletons. They contribute the single symmetric factor $h_c(Y)$ at scalar level zero. The $l=d-c$ remaining positive $Y$ sites have no transverse singletons.

If $v\le J-5H$ or $l\ge9H$, replace the $c$ singletons for $c>0$ by a single site of $Y$ degree $c$ at the first vacant scalar level among $1,\ldots,H$ on the $l$ sites. Such a level exists by $H(H+1)/2>m\ge J+4H$. Record it. This embeds each fixed-level piece since the new site can be identified. If $c=0$ leave the input unchanged. Denote the new count by $d'$, and pad unused pure positions with scalar exponent zero. The new grade $v'$ is at most $v+H$ and the new number of pure sites is at least $H$. At this count
\[
                  v_*'\ge J+\min(d',M-H)-2H-3.
\]
Thus $v'\le v_*'-H$ in both cases. Apply (10).

It remains to handle $d\ge30H$ and $l<9H$, so $c>21H$. Put $q_0=\lfloor c/2\rfloor$. Arrange the $c$ letters in $q_0$ symmetric sites of degree two, using one site of degree three instead when $c$ is odd. The Cartan component of this product contains $h_c$. Explicitly, polarization into groups of the specified sizes is invariant under exchanges of equal groups and is injective, since multiplication back is a nonzero scalar. Use scalar level zero for all the new sites. Raise every scalar exponent on the $l$ remaining positive $Y$ sites by one. This separates the two groups and costs only $l$. The new count is $d'=l+q_0\le d$ and the grade is $v'=v+l$. Both $d'$ and $M-H$ are at least $l+10H$, so $v'\le v_*'-H$ again.

In each placement, pure-site dimensions can only increase under padding, by the description as partitions. The separated level and the usual symmetry within each group justify the injections on the full $Y$ representations and hence at shape $\nu$. There are at most $(a+1)(H+1)$ records for the choice of $c$ and the level. Applying (10) separately for each record proves (6). This argument uses only individual lower bounds on $D$.

## 5. From finite scalar counts to centered dimensions

### 5.1. Recording changes of sites

To apply (6) we will record a few levels and numbers of sites. The spaces are symmetric under permutations of the ordinary sites. On $d$ sites of positive $Y$ degree and $e$ pure sites of positive scalar degree, this means separate symmetry in the two groups. Additional marks, when present, are $G_r$ for $0\le r\le2$. Each estimate is at the fixed total shape $\nu$ after multiplying by the marks. We also allow one specified $h_i$ instead of $G_1$.

* At fixed $d$, subtract one from the scalar exponent on every positive pure site. A partition of the remaining scalar weight with at most $e$ parts records those sites. If $e\le N-r-d$, it can be padded with zeros to $N-r-d$ positions. If $e>N-r-d$ and $N-r-d\ge H$, its count is at most twice the count with length at most $N-r-d$, by the same partition ratio argument. This is a dimension estimate and the pure sites carry trivial $Y$ action.
* To incorporate the marks into the $Y$-positive sites, choose the first absent scalar exponent in $0,\ldots,H$ among the $d$ sites and give it to all $r$ marks. Such a level exists because the total scalar grade under consideration is at most $m$ and $H(H+1)/2>m$. For a fixed recorded level the placement is injective. Indeed the scalar level separates the added symmetric factors from the others. The decomposition by occupied levels is equivariant in $Y$. The new grade costs at most $rH$.
* For a failure of the scalar cap $L$, first remove a high exponent $i>L$. On a pure site erase its part from the scalar partition, recording $i$. On a $Y$-positive site separate one occurrence at level $i$ and move it to a vacant level in $0,\ldots,H$ reserved separately from the marks. There are at least two vacant levels since $H(H-1)/2>m$. This move is injective for fixed old and new levels, by polarization in the symmetric power at level $i$ followed in reverse by multiplication, whose composite is the positive occupancy. One may select the largest offending level in a fixed group, first looking in the pure group. For the inverse the occupancy is read from the image. The scalar saving is at least $L+1-H$ before adding the marks. In this cap estimate we do not strip ones from the pure sites.

These arguments use the direct sum over the pure scalar weight and level profiles. For fixed recorded data, inversion on the $Y$-positive factors recovers the entire original profile. Pure scalar dimensions can be compared independently. The image is counted in $W_{d+r}(v)$, with the possible factor two for the pure length. We only apply this when $d+r\le N$.

### 5.2. Three loss estimates

We will need the following estimates, each with error at most $a^{-40}D$. Take $0\le r\le2$, $0\le u\le J+r$, $k-r\le j\le a-r$.
\[
 \begin{aligned}
   Z_{a-r}^{[r]}(u)-Z_j^{[r]}(u)&\le a^{-40}D,\\
   Z_j^{[r]}(u)-F_j^{[r]}(u)&\le a^{-40}D \quad (j\le N-r).
 \end{aligned}                                                    \tag{11}
\]
Only the first estimate is required when $j>N-r$. We will also need a free algebra estimate. Write
\[
   \mathcal A_{\rm free}=
   \operatorname{Sym}\!\left[\sum_{i\ge2}q^i+
       \sum_{i\ge1}q^ih_1+\sum_{i\ge0,\ell\ge2}q^ih_\ell\right].
\]
Write $A^\rho(u)=[s_\rho q^u]\mathcal A_{\rm free}$. In $[s_\nu q^u]G_r\mathcal A_{\rm free}$ restrict the degree in $Y$ outside the marks to at most $d_c$. The result is at most
\[
                           Z_{k-r}^{[r]}(u)+a^{-40}D.              \tag{12}
\]
The restriction counts the total number of letters outside the marks.

**Restriction.** From $\ell$ centered sites to $\ell-1$ the kernel is spanned by images of orbit sums with every site nonempty. In the independent ring these sums span the kernel by the orbit basis. In the centered quotient, lift a kernel element to a symmetric polynomial. Its restriction belongs to the ideal of the sums of the letters. Write it as a sum of those linear generators times coefficients and average the coefficients over the $\ell-1$ sites. Extend the coefficients symmetrically by surjectivity on independent sites and subtract the corresponding ideal element upstairs. This gives a lift vanishing on the independent restriction. Surjectivity on centered sites follows from the same independent restriction. This proof preserves all grades and works after taking products with $G_r$ and Schur multiplicities.

Telescope these kernels for $k-r<\ell\le a-r$. If $\ell=a-r$, eliminate the last site by writing its coordinates as minus the sums of the others. This realizes the centered functions injectively on $N-r$ independent sites. Every remaining site is still nonempty. Otherwise use the original $\ell$ sites. In both cases the number $l$ of nonempty ordinary sites satisfies $l\ge k-r$, $l\le N-r$. If $d$ have positive $Y$ degree the other $e=l-d$ have positive scalar degree. Apply the first two operations in Section 5.1 to get
\[
                    v\le J+2-(k-r-d)+2H .
\]
As $k=a+1-w-H\ge63H+2$, if $d+r<d_c$ then $v\le J-5H$. Otherwise $v\le J+2+2H\le J+4H$, since we only subtract existing pure units. In either case (6) applies at $d+r$.

**Scalar cap.** The difference defining $F$ loses at most the full omitted dimension at grade $u$. Before centering $Y$, the omitted scalar monomials on the $j$ sites give an upper bound, since centering preserves scalar profiles. Apply the last operation in Section 5.1, adding the marks as well. This gives
\[
                 v\le J+2-(L+1)+3H\le J-5H
\]
since $L\ge64H$. Here $j\le N-r$, so every placement fits.

**Free algebra.** The unrestricted algebra of symmetric functions on vector sites in each bidegree has the stable orbit sums as a basis and is polynomial on the single-site power sums of positive total degree. Indeed products of power sums equal their distinct-site terms plus collisions with fewer sites. The triangular change of basis has nonzero diagonal in characteristic zero. Killing the single-letter sums yields $\mathcal A_{\rm free}$. Its restriction onto a finite centered ring is surjective, with kernel spanned by images of the original stable orbit sums of length greater than the number of sites. This follows by lifting the ideal of letter sums as in the preceding restriction argument. In particular $Z_j^\rho(u)\le A^\rho(u)$.

For (12) these long sums have $l> k-r$ occupied sites, $d\le d_c$, $e=l-d\ge0$. We have $N-r-d\ge H$, so even if $e$ is very large the first operation in Section 5.1 applies. The same grade estimate as for restriction proves (12).

For clarity, the polynomial factors lost in these estimates are small compared with (6). In a single estimate one may record $l$ (at most $2a^2+1$ choices since $u+p\le2a^2$), $d$ (at most $a+1$), an offending level (at most $a^2+1$), two vacant levels (at most $(a+1)^2$), the resulting scalar grade (at most $a^2+1$) and which of the at most three operations involving a high level occurred, including none. There are at most $a^{12}$ records for $a\ge100$. For each, (6) bounds the cost by $2a^{-68}D$, giving the claimed errors.

In applying (4) we can fix $k$ in place of $k_n$ for every $n$. Use the $k$ active sites and $H$ scalar sites, then multiply the constructed $U,X$ solutions by $P^{n-a-1}$ before the final $P^w$ and shear lift. All added factors have shifted grade zero. The proof works at the same shifted grade $t=m-n\le J$ because $t+k\le m$. Thus only $j=k-r\le N-r$ is needed in (11). Using $r=0$ for every $n\le m$ and $r=1,2$ at $n=a+1$ gives from (3), (4) and (11)
\[
                         T-S\ge R-a^{-30}D .                       \tag{13}
\]
Indeed $Z_{a-1}^\nu(t)\le Z_a^\nu(t)$, the number of terms is at most $m+2$, and $C_n=0$ for $n>m$.

## 6. Obtaining the additional two contributions

Outside the exception in Section 1, we claim
\[
                          Z\le a^8 R+a^{-30}D .                    \tag{14}
\]
The shift by one deserves attention. There is no nonzero symmetric linear function of the centered scalars. We give details to avoid assuming monotonicity in scalar grade.

First suppose $p\le d_c$. In this case we claim
\[
               \sum_{t=0}^J A^\nu(t)
                    \le a^8 [s_\nu q^{J+1}]G_1\mathcal A_{\rm free}
\]
with the following count of copies. Separate one nonlinear generator of transverse size $j\ge2$ from a level $i\ge0$, or, when all generators containing $Y$ are linear in $Y$, polarize two such generators and project to the symmetric square. The projections over all ordered pairs of levels are jointly injective on shape $\nu$ since their common kernel is alternating in all letters and $w\ge2$. Indeed embed the product in a tensor power of letter and level pairs by symmetrization. Testing every level pair forces antisymmetry of the first two letter positions. Simultaneous symmetry then gives antisymmetry of every pair. The exposed letters supply one mark. Keep the rest, increasing the scalar partition weight by $J+1-t$ plus the removed levels. At weight at least two this can be done injectively by increasing the largest part, or using a single part when starting empty. For each fixed shift, the input weight is recoverable. If the new partition weight is one, then $t=J$ and the only removed level was zero. On the remaining transverse sites increase grade by one by multiplying by the sum of their scalar coordinates. This is injective by the independent-site description of the free transverse factors, with the number of sites fixed. Their positive $Y$ degrees and the lower bound of one on scalar levels at linear factors persist. If no transverse factor remains we have exactly the exception. Separate copies suffice for this adjustment. The number of copies is at most
\[
          2(J+1)\big((p+1)(J+1)+(J+1)^2\big)\le a^8 .
\]
By (12) and monotonicity in the number of centered sites this proves (14) in this case.

Now let $p>d_c$. Use the translation-invariant extensions of the functions counted in $Z_a^\nu(t)$. A site is called nonlinear in a monomial when its $Y$ degree is at least two. All coefficient extractions below are equivariant in $Y$. We estimate the dimensions of successive images and continue on the common kernel each time.

**First extraction.** At the last site take the coefficients of scalar degree $i$ and transverse degree $j\ge2$, putting the other $a-1$ sites on their centered locus. Use all $i$ for $t<J$ and only $i\ge1$ for $t=J$. The residual scalar grade is $t-i$ and each image is bounded by $Z_{a-1}^{[1]}(J+1)$. Indeed for fixed $t,i$ we can keep all $j$ inside $G_1$ and multiply by an invariant of scalar degree $J+1-t+i\ge2$. Symmetric power sums in degrees two and three are nonzero on at least three centered sites, and their products realize every such degree. The polynomial ring on a centered locus has no zero divisors.

On the kernel these same coefficients vanish with the other sites independent. To see this, translate the other sites to zero mean and simultaneously subtract that mean from the last site. Substitution can only lower the degrees in the last site, separately in $x$ and $Y$. The tested set of bidegrees is upward closed. Symmetry gives the assertion at every site. Thus at $t<J$ only polynomials of degree at most one in $Y$ at each site remain. At $t=J$, a nonlinear site in any remaining monomial has scalar exponent zero.

**Two nonlinear sites.** At $t=J$ take terms nonlinear at both of the last two sites and center the others. The distinguished terms have scalar exponents zero on both sites. Their symmetry gives precisely the mark space $G_2$ as an ambient space. Multiply the remaining coefficient by the centered scalar power sum of degree two to bound the image by $Z_{a-2}^{[2]}(J+2)$. As in the first extraction, the common kernel has no monomials nonlinear at two sites, by translating the remaining sites to zero mean.

**One nonlinear site.** At $t=J$ extract the remaining nonlinear degrees $j\ge2$ at the last site and put the others on their centered locus. Write $p'=p-j$. All $p'$ letters on the others occupy distinct sites before passing to this locus. When $p'\le d_c$ the image for each $j$ is bounded by
\[
           [s_\nu q^J] h_j\mathcal A_{\rm free}.
\]
If $p'>0$ increase grade by one on the free transverse part as above. If $p'=0$, increase the largest scalar part for $J\ge2$. The case $J=1$ with no letters left gives zero. Summing these terms over $j$ and using (12) costs at most $Z_{a-1}^{[1]}(J+1)+a^{-40}D$.

There is one extra possibility when $p'=J=0$ and $\nu$ is a row. Here $p>d_c$ and the image has dimension at most one. This is covered by one further copy of $Z_{a-2}^{[2]}(2)$. Indeed $G_2$ contains the row of length $p\ge4$ by splitting off a pair and symmetrizing, and the centered scalar power sum of degree two is nonzero.

For $p'>d_c$ eliminate one of the remaining centered sites. At least $p'-1$ sites of positive $Y$ degree remain on $N-1$ independent sites, since every unchanged site keeps its letter. With $d$ such sites insert the single mark at an absent level as in Section 5.1. The grade is at most $J+H$ and $d+1\ge d_c$. The support profiles can be taken together for all $j$ because the mark recovers its own degree. Inequality (6) gives a cost at most $a^{-40}D$, with fewer records than in Section 5.

**All sites linear or constant in $Y$.** The remaining kernel, including the cases $t<J$, has all $p$ letters on distinct sites in each monomial. Eliminate the last site on the centered locus. At least $d\ge p-1\ge d_c$ of the $N$ independent sites still have positive $Y$ degree, with grade at most $J$. By (6) this costs at most $a^{-40}D$ per $t$.

Together the first extraction uses at most $(J+1)^2$ copies of the first term in $R$. The further extractions use at most two copies of each term. The errors total at most $(J+3)a^{-40}D$. This proves (14).

## 7. Conclusion and exceptional case

In the ordinary case take the convex combination of the first inequality of (3) and the bound (13) with respective weights $2a^{-30}$ and $1-2a^{-30}$. By (14) the coefficient of $D$ in the resulting lower bound is nonnegative, and the coefficient of $R$ is at least $1-1/a$. This proves (2).

If $J=0$ and $\nu=(p)$ with $p\le d_c$ then $p=w<k$. In scalar degree zero no orbit sum of transverse weight $p$ can have more than $p$ occupied sites. The stable restriction in Section 5 is exact at $k$ and $a-1$ sites. There is also no scalar truncation loss. Thus
\[
              K_{a+1}\ge F_k^{[0]}(0)=Z_{a-1}^\nu(0)\ge C_{a+1}.
\]
All later $C_n$ vanish, proving $T\ge S$ in this case as well.

## 8. A strict family of increasing height and width

Take even $a\ge10^{14}$, $b=a+1$, $m=2a$ and
\[
 w=2\left\lfloor\frac{a-1-64H}{2}\right\rfloor,\qquad
 \nu=(w^s),\qquad 1\le s\le a-6 .
\]
Fill out the first row to $a(a+1)$ boxes. Condition (1) holds, $w/a\to1$, and $w>0.97a$ throughout this range. Indeed
\[
       \frac{a-w}{a}\le5120\sqrt 2\,\frac{\log a}{\sqrt a}+\frac{66}{a}<0.03 ,
\]
using $\log(10^{14})<33$, $\sqrt2<3/2$ and monotonicity.

There is a nonzero source. On $a$ columns take the determinant on the first $s+2$ rows and $s+2$ chosen columns to power $w$. Use two disjoint additional pairs for two-row determinants to powers $a$ and $a-w$. Each column degree is at most $b$, and the second weight is $w+a+(a-w)=2a$. Fill every column to degree $b$ with the first coordinate. The average over column permutations is highest of the required weight and nonzero on generic real inputs with positive first coordinates, by evenness of the powers.

Let $P_l(u)$ count partitions of $u$ using only parts from $2$ through $l$. Then the excess satisfies
\[
           T-S\ge(1-1/a)P_{a-1}(a)>0 .
\]
Indeed the first term of $R$ suffices. Use $h_w$ for the mark. On the $a-1$ centered sites take an initial $(s-1)$-row transverse determinant to power $w$ and symmetrize, using $1$ for $s=1$. Its nonvanishing follows by choosing $s-1$ independent columns and balancing their sum in a spare column. Its shape is $(w^{s-1})$, which together with $h_w$ supplies $(w^s)$ by Pieri. The independent scalar invariant ring on these centered sites is polynomial in elementary symmetric functions of degrees $2,\ldots,a-1$, by the symmetric polynomial theorem and the single equation of the scalar mean. This gives the claimed count at grade $J+1=a$.

### 8.1. A small example using just the finite construction

Take $(a,b)=(14,15)$ and $\lambda=(183,15,8,2,1,1)$. Here $J=0$, $\nu=(8,2,1,1)$, and $Z=2$. In (7) use the finite choice $H=1$, $N=13$, $d=5$, $e=f=8$, $g=0$. Thus $A=C=3$ and $v_*=1$. The count on the right of (7) is 11. One can compute it as
\[
       [s_\nu]\left(\sum_{i\ge1}h_i\right)
                         h_4\!\left[\sum_{i\ge2}h_i\right].
\]
There is one transverse site with scalar exponent one and four with exponent zero. This certifies $T-S\ge 11-2=9$. For comparison, taking $f=0$ at this $H$ gives zero at every $d$. The full multiplicities are $92\,402$ and $93\,679$. The review package computes these by a separate character calculation. The example illustrates the finite construction outside the hypotheses of (1).

The unrestricted comparison remains open in this work. In particular the proof does not cover a general third row equal to $a$ or a second row comparable with $a^2$.

## Appendix A. Centered configurations and the one-site loss

Write $U=\langle x,Y\rangle$, allowing sufficiently many $Y$ letters for the requested shape $\nu$. We use polynomial representations throughout. Let $H_j$ denote the sum-zero representation on $j$ sites. For any partition $\rho$, set
\[
  I_j(\rho)=\dim(\mathbf S_\rho H_j)^{\mathfrak S_j},\quad
  M_{j,f}=[s_{(jf-|\mu|,\mu)}]h_j[h_f],\quad
  D= I_{a+1}(\mu)-I_a(\mu).
\]
The definition of $M_{j,f}$ assumes legal padding. Matrix Cauchy identifies the first dimension with the space of site-symmetric highest polynomials of shape $\rho$ on the locus $\sum_i(x_i,Y_i)=0$. Equivalently extend by subtracting the mean from each site. These extensions are the simultaneous translation invariants.

Restriction by adjoining a zero site is surjective on the unrestricted spaces. Extend by centering and write any symmetric polynomial as a polynomial in sums of single-site monomials of positive degree. This follows because products of those sums yield the sums over distinct sites by subtracting collision terms. Extend the generators to the larger configuration using the same sums. Equivariance and semisimplicity give surjectivity at every highest weight. Thus $D$ measures the kernel of restricting from $a+1$ to $a$ centered sites in shape $\mu$.

The cap $f$ at each independent site in the translation-invariant extension gives the subspace of $I_j(\mu)$ counted by $M_{j,f}$. Indeed add a new first coordinate at every site, homogenize each site to degree $f$ and use highest weight in the full letter group. Dehomogenization is invertible on these site degrees, and the raising operators to the new first coordinate become simultaneous translation derivatives. Conversely a symmetric polynomial with the indicated highest and translation conditions gives a highest vector by homogenization.

The degree at one site is at most $m$ before imposing the cap. To see this and estimate the loss, split the sum-zero site representation as
\[
      H_j=H_{j-1}\oplus\mathbb C v,\qquad
      v=e_j-\frac{1}{j-1}\sum_{i<j}e_i .
\]
The degree in the $v$ variables is the last-site degree on independent inputs, by taking the top coefficient, since the other variables miss the last site. The degrees by branching are $|\mu|-|\eta|$ for interlacing $\mu_i\ge\eta_i\ge\mu_{i+1}$, hence at most $m$. If $m\le a$, all relevant caps are automatic and $S=I_a(\mu)\le I_b(\mu)=T$. In general testing the last site suffices by symmetry. Project onto all degrees above the cap and bound the image by the invariants under the stabilizer of that site. It follows that
\[
 0\le I_j(\mu)-M_{j,f}\le
    \sum_{\substack{\mu_i\ge\eta_i\ge\mu_{i+1}\\|\mu|-|\eta|>f}}
                      I_{j-1}(\eta).
\]
At $j=a+1$, $f=a$, all these labels satisfy $\eta_i\ge\nu_i\ge\eta_{i+1}$ and $0\le|\eta|-|\nu|\le J$. Branching in the letter $x$ therefore bounds the right hand side by $\sum_{t=0}^J Z_a^\nu(t)$. For $b>a$ we have $T\ge M_{a+1,a}$ by multiplication by a power of the initial pure generator in the symmetric algebra of $\operatorname{Sym}^a$. Also $S\le I_a(\mu)$. This proves the first estimate of (3).

## Appendix B. Lifting at every legal preceding first row

We include the degree-one case of the translation cohomology argument in [Xuyang Peng, Asymptotic Foulkes' conjecture in every fixed dimension, proof of Lemma 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5). It gives exactly the vanishing needed for the quotient by the initial pure power.

Assume $2m+p\le(n-1)a$. Put $U=\langle x,Y\rangle$ and let $x_0$ be the first letter. Consider
\[
     \mathcal P=\operatorname{Sym}(\operatorname{Sym}^a(\mathbb C x_0\oplus U)),
        \qquad z_0=[x_0^a],\qquad \mathcal F=\mathcal P/(z_0).
\]
Square brackets denote a single generator. Give each generator site degree one. After suppressing the homogenizing powers of $x_0$, $\mathcal F$ is the polynomial ring on nonconstant monomials in $x,Y$ of degrees $1,\ldots,a$. The operators raising into $x_0$ are the derivations induced by differentiating a single monomial and dropping the constant. Denote them by $X$ in direction $x$ and $U_i$ in directions $Y_i$. Write $V_i$ for the derivation induced by $x\partial_{Y_i}$. Operators on one generator extend by the product rule.

At site degree $n$ the multiplicity $K_n$ equals the dimension of the space in $\mathcal F$ of $Y$-highest vectors of shape $\nu$ and scalar grade $m$ killed by $X,U_i,V_i$. Here and below $a<n\le b$.

To see the lifting assertion involved in this statement, take cochains on $\mathcal P_j$ with differential
\[
                   \partial=\sum_i E_{0i}\epsilon_i
\]
where $i$ runs over $U$, and $\epsilon_i$ wedges the $i$th basis vector of $U$. Take the unitary inner products so $E_{0i}^*=E_{i0}$ and $\epsilon_i^*=\iota_i$. The total $U$-degree includes the exterior degree. In degree one the Laplacian is
\[
  \partial\partial^*+\partial^*\partial=
  \sum_i E_{i0}E_{0i}+E_{00}
                -\sum_{i,j} E_{ji}\otimes\epsilon_i\iota_j.         \tag{B1}
\]
The identity follows from the commutators and the exterior relations. At site degree $n-1$ and total $U$-degree $|\mu|$, the middle term is $(n-1)a-|\mu|+1$. We only need positivity on the $\mu$-isotypic component for the letter group of $U$.

Let $u=\dim U$ and $Q=\sum_{i,j=1}^u E_{ij}E_{ji}$. This operator commutes with each matrix unit by the commutator formula. On an irreducible of highest weight $\rho$ its scalar is
\[
                 c(\rho)=\sum_{i=1}^u \rho_i(\rho_i+u+1-2i),
\]
as one sees on a highest vector by commuting each raising operator to the right. On one-cochains the last sum in (B1) is half the difference of $Q$ on the tensor product and the sum of its two separate actions, since $\epsilon_i\iota_j$ acts as $E_{ij}$ on the extra letter. If the polynomial factor has type $\rho$ and the tensor product has type $\mu$, Pieri gives $\mu=\rho+\square_i$ with the new box in row $i$. Thus the last sum acts there by
\[
                 \frac{c(\mu)-c(\rho)-u}{2}=\mu_i-i\le m-1 .
\]
Consequently (B1) is bounded below by $(n-1)a-|\mu|-m+2\ge2$ on that component. A closed one-cochain there is therefore a boundary by orthogonal decomposition. The differential is equivariant because the exterior letter compensates the index of each raising operator.

Lift a degree-zero cocycle of type $\mu$ from $\mathcal F_n$ to the same type in $\mathcal P_n$ by semisimplicity. Its differential is $z_0$ times a closed one-cochain as above. Subtract $z_0$ times a primitive to obtain a cocycle lift. The kernel on cocycles is exactly $z_0$ times the cocycles in $\mathcal P_{n-1}$. Everything is equivariant for the letter group of $U$, so the conclusion passes to $U$-highest vectors by semisimplicity. This proves the assertion about $K_n$ and its nonnegativity.

## Appendix C. An elementary partition estimate

We give the estimate used in Section 4, with explicit constants. Let $m\ge100$ and let $0\le u\le v\le m$ be integers. Then
\[
                      \frac{\mathsf p(v-u)}{\mathsf p(v)}
                         \le \exp(6-u/\sqrt m).                    \tag{C1}
\]
Taking $H=\lceil80\sqrt m\log a\rceil$ and $a\ge100$ gives the factors $a^{-78}$ at $u\ge H$ and $a^{-38}$ at $u\ge H/2$, since $e^6\le a^2$. In particular no effective remainder in a partition asymptotic is needed.

Write $t=1/\sqrt m\le1/10$, $L=\lceil6/t\rceil$ and $\sigma(k)=\sum_{j\mid k} j$. The logarithmic derivative of $\prod_{j\ge1}(1-q^j)^{-1}$ gives the exact identity
\[
                     v\,\mathsf p(v)=\sum_{k=1}^v
                                       \sigma(k)\mathsf p(v-k).  \tag{C2}
\]
We need only the divisors $k$ and, for even $k$, $k/2$. They imply
\[
 \begin{aligned}
          \sum_{k=1}^L\sigma(k)e^{-tk}
          &\ge\sum_{j=1}^L j e^{-tj}
                    +\sum_{j=1}^{\lfloor L/2\rfloor}j e^{-2tj}\\
          &\ge (e^{-t}+\tfrac14 e^{-2t})(1-6e^{-5})m>m .
 \end{aligned}
\]
Indeed on $j-1\le x\le j$ one has $j e^{-rj}\ge e^{-r}x e^{-rx}$. Integrate and sum with $r=t,2t$, respectively. The upper integration limits after scaling are at least five, since $2t\lfloor L/2\rfloor\ge6-t$. Also $e^{-t}\ge0.9$, $e^{-2t}\ge0.8$ and $e^5>100$.

Fix $v-u=v_0$ and induct on $u$ to prove
\[
          \mathsf p(v_0+u)\ge e^{tu-6}\mathsf p(v_0).
\]
For $u<L$ use monotonicity, by adding ones. For $u\ge L$, keep the first $L$ terms of (C2) and apply induction at $u-k$. This gives
\[
      v\,\mathsf p(v)\ge e^{tu-6}\mathsf p(v_0)
                \sum_{k=1}^L\sigma(k)e^{-tk}
                 \ \ge\ v e^{tu-6}\mathsf p(v_0)
\]
because $v\le m$. This proves (C1).

### C.1. An explicit inverse in the scalar construction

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
