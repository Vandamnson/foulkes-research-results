# One free site in the ordinary Foulkes comparison

18 December 2026. Research draft in characteristic zero, developed with OpenAI Codex. No byline assigned. Independent review and formal verification are pending.

## 1. Two finite bounds

Take integers $b\ge a\ge2$ and a partition $\lambda$ of $ab$. Write $\mu=(\lambda_2,\lambda_3,\ldots)$ and $\tau=(\lambda_4,\lambda_5,\ldots)$, using zero for missing parts. Work over the complex numbers. We study the ordinary inequality
\[
                         [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
\]
We make no assertion about the rank of the canonical map.

**Proposed theorem.** Either of the following conditions suffices.
\[
 \boxed{\quad
     |\mu|-\ell(\mu)\le2a-1
       \qquad\text{or}\qquad
     |\mu|+\mu_1+\mu_2\le4a+3 .
 \quad}                                                            \tag{1}
\]
The first expression counts boxes remaining after deleting the first row and first column. The second condition counts the second and third rows twice and all subsequent rows once. Neither has an asymptotic qualification. For instance at height $a$ the first condition allows $3a-2$ boxes below the first row.

The [preceding kernel paper](../critical-kernel/Next.md) proposes the comparison for $|\mu|\le2a+3$ without further restrictions. Here we give a separate proof of (1) including the overlap with that paper. We use no finite rank calculations. Put
\[
            n_0=a+1,\qquad |\mu|=L=2a+2+s,\qquad s\in\mathbb Z.
\]
For $s\ge0$ the alternatives in (1) say
\[
                       \ell(\tau)>s \qquad\text{or}\qquad
                       |\tau|>2s .                               \tag{2}
\]
For $s<0$ both (1) and (2) hold automatically. For example take $a=11$, $b=12$, $\lambda=(106,12,8,2,2,2)$. Here $s=2$ and both tests apply. The source and target multiplicities are $32{,}361$ and $37{,}974$. Section 6 refines the size test using parity. Section 7 determines the derivative kernel and completes (1) for $s<2$. Section 8 covers every second row of length $a+1$ when $L\le3a-3$.

## 2. Centered polynomials and the cap

Write $h_i,e_i,s_\nu$ for complete, elementary and Schur functions. Let $V$ be a letter space and $V_i=\operatorname{Sym}^i V$. A site is a vector argument in $V^*$. Let $R_j$ be the polynomial ring on $j$ sites with sum zero, invariant under permuting the sites. Write $I_j(d)$ for its degree $d$ character, zero at negative degrees. A letter is a coordinate function on a site. Let $P$ be the free symmetric algebra on the $V_i$ with $i\ge2$, in their indicated degrees. We also write $P_d$ for the degree $d$ character. Sending a generator $f$ to $\sum_i f(v_i)$ gives a surjection $P\to R_j$. Indeed products of sums on single sites give the sums on distinct sites up to terms with coincidences, and the degree-one sums vanish. Restriction by a zero site gives a surjection $R_j\to R_{j-1}$ since it preserves these generators.

For fixed $\mu$ put
\[
 M_{j,c}=[s_{(jc-L,\mu)}]h_j[h_c],\quad
 K_n=M_{n,a}-M_{n-1,a},\qquad C_n=M_{a,n}-M_{a,n-1}.
\]
For now suppose $a\ge\max(6,s+4)$. Then $2L\le a^2$ and all first rows used for $n>a$ are legal. Summing $K_n-C_n$ from $a+1$ to $b$ gives the desired difference. We recall the character calculation to distinguish it from the new argument in Section 3. The increment method is also used in [Xuyang Peng, Section 2](https://hexagonmath.org/pdf/2612.01518v1#page=5).

Put $W=\sum_{i\ge0}(-1)^i e_i$ on the alphabet of $V$. Weyl extraction of the first row, setting its variable to one by homogeneity, gives
\[
               M_{j,c}=[s_\mu]\,W h_j[1+h_1+\cdots+h_c].
\]
For $I_j$ take the same expression before Schur extraction, without the cap $c$. The factor $W$ removes polynomials in the mean of the sites. Consequently $I_j-I_{j-1}$ uses exactly $j$ positive sites, and $P-I_j$ uses more than $j$ positive sites, both with factor $W$.

### 2.1. A count of the discarded shapes

Consider the degree $p+e$ part of $W$ times the character of exactly $p$ positive sites, with $e\ge0$. At exterior degree $i$ there are at most $e-i$ nonsingletons. Their total degree is at most $2(e-i)$. The singletons supply a single symmetric power. By Pieri every shape has length at most $1+e$ and at most $2e$ boxes below its first row. Thus multiplying by one further symmetric power cannot give type $\mu$ in (2) when $e\le s$. The same count applies term by term to any sum of such contributions.

We claim the exact identity at every $n=n_0+j$, $j\ge0$, writing $D=L-n$,
\[
     K_n-C_n=[s_\mu]\big(I_n(L)-I_{n-1}(L)-h_n P_D\big)
            =[s_\mu]\big(I_n(L)-I_{n-1}(L)-h_n I_{n-1}(D)\big).   \tag{3}
\]
For the inner cap increase, the terms with exactly one site of degree $n$ contribute $h_n I_{a-1}(D)$ after ignoring the remaining cap. Here any terms inadvertently counted or missed have at least two high sites of degree at least $n$. Their remaining total degree is at most $s$, including the contribution from $W$. When $s<0$ there are no such terms. The two high sites give a subrepresentation of a product of two symmetric powers, also for equal degrees. Such terms cannot reach (2), by Pieri. Thus $C_n=[s_\mu]h_n I_{a-1}(D)$.

For the outer increment at exactly $n$ positive sites every loss has one site of degree $q\ge n_0$. There cannot be two, since $2a+n>L$. The remaining $n-1$ sites have excess $L-q-(n-1)\le s+1-j$. Only $j=0$, $q=n_0$ survives the preceding count. Its contribution is exactly
\[
                  h_{n_0}\big(I_a(D)-I_{a-1}(D)\big).
\]
Combining with the inner cost gives $h_{n_0} I_a(D)$ at $j=0$ and $h_n I_{a-1}(D)$ at $j\ge1$. In either case replacing the remaining factor by $P_D$ leaves the required coefficient unchanged. Indeed the newly included counts start at $a+1$ in the first case and $a$ in the second, so have excess at most $s$. The same holds for replacing $P_D$ by $I_{n-1}(D)$ since $D-n=s-2j\le s$. This proves (3).

## 3. Keeping one free direction

The character $I_n(L)-I_{n-1}(L)$ counts symmetric polynomials on $n$ centered sites vanishing at a zero site. For $D\ge0$ choose a letter-equivariant linear section of the restriction $(R_n)_D\to(R_{n-1})_D$. Multiply the lifted polynomial by the symmetric multilinear polarization of a degree $n$ donor. This gives a map
\[
     V_n\otimes(R_{n-1})_D\longrightarrow
                  \ker\big((R_n)_L\to(R_{n-1})_L\big).            \tag{4}
\]
We prove injectivity in type $\mu$ under (2), $s\ge2$ and $\ell(\mu)\le a-1$. In view of (3) this will prove each required increment. For $D<0$, (3) already gives a nonnegative difference.

Take a relation $F$ of type $\mu$ in the source of (4), represented as a polynomial of degree $n$ in the donor position $x$ with coefficients on $n-1$ centered sites. Take the first $n-2$ sites to be independent vectors $z_1,\ldots,z_{n-2}$, put $w=-\sum_i z_i$, and let the last two sites be $w-\epsilon x$ and $\epsilon x$. The coefficient of $\epsilon$ depends only on the restriction of the section, because the donor already uses the last site once. Up to a nonzero normalization it is
\[
          \left(\prod_{i=1}^{n-2} E_{z_i x}\right)G,\qquad
          G=E_{wx}F(x;z_1,\ldots,z_{n-2},w),\quad
          E_{yx}=y\cdot\partial_x.                               \tag{5}
\]
The donor left after the transfers is linear, evaluated at the free vector $x$. Thus vanishing of (4) gives vanishing of the first expression in (5). The argument does not require any compatibility of the section with derivatives.

All operators here are letter-equivariant. The two-position string rule gives injectivity of $E_{yx}$ on degrees $(p,d)$ in two independent positions for $p>d$. Indeed it is the lowering operator from a positive weight of a finite-dimensional $\mathfrak{sl}_2$ module.

### 3.1. The dependent position

First regard $w$ as one independent position by changing coordinates. The other $n-2$ positions may be taken to be $z_i+w/(n-2)$, with their sole relation that their sum is zero. The subgroup permuting the $z_i$ preserves $F$. At degree $c$ in $w$ the other positions therefore give the centered character $I_{n-2}(D-c)$. If $c\ge n$ this remaining degree is at most $s$. Its height is at most $\lfloor s/2\rfloor$ by the generators of $P$. Adding the donor and the $w$ factor, both symmetric powers, cannot give (2). Thus only degrees $c<n$ occur. They remain separate after transfer, so $F\mapsto G$ is injective on the required isotypic component.

### 3.2. The independent positions

Return to the $n-2$ independent $z_i$. The polynomial $G$ is symmetric in them. Its donor degree is $n-1$ and their total degree is $D+1$. No site can have degree $\ge n-1$ in a nonzero component of $G$ in the required type. Indeed, at fixed degree at such a site, the other sites are symmetric of total degree at most $s+2$. On independent sites with this total degree the height is at most $\lfloor(s+3)/2\rfloor$. To see this, either every occupied degree is at least two, or there are singletons which together supply one row and cost at least one letter. Adding the two symmetric factors gives height at most $2+\lfloor(s+3)/2\rfloor\le s+2$ and at most $s+2\le2s$ boxes below row two. This excludes both tests in (2).

Order the site degrees of a fixed multidegree of $G$ as $b_1\ge\cdots\ge b_{n-2}$. Different multidegrees have different outputs under the product in (5). Within each we may therefore commute the transfers into this order. At step $i$ we need $b_i<n-i$. The case $i=1$ was proved above. For $2\le i\le n-2$ failure would imply
\[
               D+1\ge i(n-i)\ge 2n-4.
\]
But $D+1\le n+s+1\le2n-4$, since $n\ge s+5$. Equality is necessary. Thus $n=s+5=a+1$ and $i=2$ or $n-2$. For $i=2$ the profile must be $(n-2,n-2,0,\ldots,0)$. This has only three position groups including the donor, so has height at most three. The number of boxes below row two is at most $n-2=s+3$ by Pieri. For $s\ge3$ this is already at most $2s$. At $s=2$ one would need the third row to have size five. In that case the two degree-five positions are symmetric, and their joint character $h_2[h_5]$ has second part even and at most four. The donor thus cannot give a third part greater than four. Thus this case also disappears.

### 3.3. The all-quadratic endpoint

Only the profile with all $n-2$ degrees equal to two could remain in $G$. Every other profile has just been shown to vanish in a relation. Write $p=n-2$. In the all-quadratic profile $G$ vanishes when $\sum z_i=0$ by the factor $w$ in its definition. Since it is homogeneous in each $z_i$, it vanishes whenever those vectors have a dependence with every coefficient nonzero.

Compute a multiplicity on $\ell(\mu)$ letters. This suffices because setting later letters to zero preserves highest spaces of this length, and all calculations in (3) can be performed on this alphabet. We have $\ell(\mu)\le a-1=p$. If the alphabet has fewer than $p$ letters a general tuple has such a dependence and $G=0$. In dimension $p$ the rank $p-1$ tuples with such a dependence are dense on the determinant hypersurface. Thus $G$ is divisible by $\det(z_1,\ldots,z_p)$, since this determinant is irreducible. As $G$ is symmetric the quotient is alternating, and its degrees in the $p$ positions are all one. Consequently
\[
                      G=B(x)\det(z_1,\ldots,z_p)^2 .
\]
This space is a single irreducible, the determinant square times $V_{n-1}$. On $B(x)=x_1^{n-1}$ the remaining product in (5) gives
\[
                 (n-1)!\,x_1\prod_i(z_i)_1\det(z_1,\ldots,z_p)^2 ,
\]
which is nonzero. The last possibility is excluded. This proves injectivity in (4) and hence comparison, including at the endpoint. In particular the increment difference is the multiplicity of type $\mu$ in the cokernel of (4).

## 4. Smaller degrees relative to the excess

We first finish the case $s\ge2$. We may take $b>a$ and $\ell(\lambda)\le a$. The diagonal gives equality, and above this height the source is zero by Pieri. When $\mu_1\le a$, all multiplicities in the source are already stable at inner degree $a$. Indeed every type $\mu$ on the sites has degree at most $\mu_1$ at each site by Pieri. Dehomogenizing in the first letter identifies the initial highest equations with translation invariance, and homogenizing back puts the cap at the inner degree. The diagonal first row is legal since $L+\mu_1\le a\mu_1$. The target is nondecreasing with the outer degree by multiplication by the pure initial generator. These observations prove the comparison in this case.

Take $\mu_1\ge a+1$ and $a\le s+3$. The height alternative of (2) is impossible. Under the other alternative we have
\[
                        \mu_2\le a-s\le3 .
\]
If $\mu_2\le2$, then $|\tau|\le 2(a-3)\le2s$, a contradiction. Thus we must have $a=s+3$, $\mu_1=a+1$, $\mu_2=3$. Here $a\ge5$ and $L=3a-1$ so the comparison from the diagonal uses legal first rows.

The inner cost from $a$ to $a+1$ is bounded by the multiplicity in $h_{a+1}P_{2a-2}$. To see this, take the top degree at one site in a translation-invariant polynomial with cap $a+1$. Its kernel has cap $a$ at every site by symmetry. The coefficients of the top degree are translation-invariant on the remaining sites and their ring is a quotient of $P$. By Pieri the only possible residual partition is $(\mu_2,\mu_3,\ldots)$, since the removed horizontal strip has the full width. But $P_{2a-2}$ has no constituent of width three. A factor of degree at least four is impossible. Two or more cubics are impossible because $\operatorname{Sym}^2 V_3$ has width at least four in every constituent and further symmetric powers embed in its product with the remaining cubics. The total degree is even, so only quadratics remain. The symmetric powers of $V_2$ have only even row lengths. Indeed on symmetric matrices a highest vector is determined by its values on diagonal matrices, since unitriangular congruence diagonalizes on a dense open set. The weights there are even. Thus the cost is zero. Higher inner increments vanish by the width cap. This finishes (1) for $s\ge2$.

## 5. What the two inequalities measure

At height $r$ the first bound allows $2a+r-2$ boxes below the first row. At height $a$, one family lying exactly on this boundary is
\[
                 \lambda=(ab-3a+2,\,a+2,\,2^{a-2}).
\]
For a different example, $(302,19,14,7)$ at $(a,b)=(18,19)$ has tail size $40$ and height four. It satisfies only the second bound. Here the adjacent increment difference is $2{,}372{,}663$.

**Strict comparison.** Suppose $s\ge2$, $a\ge s+4$, $b>a$, $\ell(\lambda)\le a$ and (2) holds. If all the parts of $\mu$ are even, then for each even integer $0\le d\le\min(s,\mu_1-\mu_2)$ we have
\[
      [s_\lambda]h_a[h_b]\ge1,\qquad
      [s_\lambda](h_b[h_a]-h_a[h_b])\ge p_{\ge2}(d),              \tag{6}
\]
where $p_{\ge2}$ counts partitions using parts at least two, including the empty partition at zero.

Indeed the free-direction test (5) is injective on the source of (4) in this type. Any subspace in the target vanishing to order at least two when a site is zero is therefore disjoint from its image. Use the first increment $n=a+1$. In the even partition $(\mu_1-d,\mu_2,\ldots)$ take pairs of equal columns. For each pair use the square of a determinant in the initial letters with order the column height. Assign its rows to distinct sites by continuing cyclically through the $n$ sites over successive pairs. There are $(L-d)/2\ge n$ assignments, so every site is used. Symmetrize the product on the centered locus. The result is highest, vanishes to order at least two at every zero site, and is nonzero. Each determinant can be made nonzero since its order is less than $n$ and a spare site can impose centering. Thus they are simultaneously nonzero on a real open set, and squares prevent cancellation.

Multiply by any symmetric polynomial of degree $d$ in the first letter on the centered sites. This preserves linear independence because the centered coordinate ring is a domain. The dimension of these choices is $p_{\ge2}(d)$ by the elementary symmetric generators of degrees $2,\ldots,n$, since $d\le s<n$. This gives (6) at the first increment and the others are nonnegative.

For the source use the full diagram on $a$ sites, pairing its equal columns of height at least two. There are $(L+\mu_1)/2$ assignments. Give each site the necessary pure initial letters to reach degree $b$. This is possible since
\[
         2\left\lceil (L+\mu_1)/(2a)\right\rceil
                   \le 2\lceil a/2\rceil\le b .
\]
Here $L+\mu_1\le a^2$. On real inputs with positive initial coordinates some averaged summand is positive and none is negative. This proves the first assertion. In particular for every even $a\ge6$ the full-height example above has positive source and gap at least $p_{\ge2}(a-4)$.

## 6. Further exclusions at the cap

Write $o(\tau)$ for the number of odd parts. When $s\ge4$ and $a\ge s+5$ we can also use
\[
                         3|\tau|+o(\tau)>6s .                    \tag{7}
\]
For instance $|\tau|=2s$ is covered as soon as at least one part is odd. We give the extra check because the upper bound on size in Section 2.1 alone does not see this distinction.

In the count in Section 2.1 suppose $0\le e\le s$. Let $i$ be exterior degree, $p_2$ the number of doubles and $p_l$ the number of sites of degree $l\ge3$. Then $e=i+\sum_{l\ge2}(l-1)p_l$. The double factors have only even row lengths. Apart from the two single-row factors consisting of the collected singletons and the separate high site, all other factors have total degree
\[
        R=2p_2+i+\sum_{l\ge3} l p_l=2e-B,\qquad
                 B=i+\sum_{l\ge3}(l-2)p_l .
\]
Starting from an even shape, the exterior and high-degree factors can create at most $i+\sum_{l\ge3} l p_l\le3B$ odd parts. By Pieri twice, $\tau$ must be contained in the resulting shape of size $R$. Removing $R-|\tau|$ boxes gives
\[
                o(\tau)\le3B+R-|\tau|\le3(2s-|\tau|).
\]
This contradicts (7). Consequently the count exclusions and (3) still apply, since (7) also implies $|\tau|>3s/2\ge s+2$. That last inequality excludes the high positions in Section 3. The exceptional final multidegree cannot occur because $n\ge s+6$. This proves the additional criterion.


### 6.1. Checks of the transfer and the counts

The proof for $s\ge2$ does not rely on a finite search. We give numerical checks for the reader. At $n=7$, $D=9$ the two transfer endpoints of Section 3.2 meet. The source of (4) has eleven eligible nonzero highest spaces of length at most five. At eight sites three additional examples were tested.
\[
  \begin{array}{c|r|r|r|r}
   n &\text{shapes}&\text{candidate columns}&
        \text{source multiplicity sum}&\text{rank sum}\\ \hline
   7&11&69&17&17\\
   8&3&18&6&6
  \end{array}
\]
To form columns use an initial determinant for each tableau column on the donor and the arguments of a product of power sums. Evaluate the power sums on centered sites and polarize the donor on those sites and one arbitrary direction, as in (5). The ranks use the prime $1{,}000{,}003$. Source multiplicities were computed by cycle averaging on the permutation hyperplane and also by free algebra characters.

The identity (3) was checked on 238 increments by ordinary weight computations and cycle traces. In 42 of them the first outer cap loss is nonzero. At $a=9$, $\mu=(10,6,5,3)$ the test (7) applies at equality $|\tau|=2s$ in the size bound. The adjacent difference there is $5{,}806$. The first cap loss has multiplicity three. The accompanying calculation record includes the code and exact outputs.

## 7. The kernel of the first derivative

Here is a second way to analyze (5). It works without (2), at the cost of one degree at the upper endpoint. It will finish the smaller values of $s$ in (1) and give another family in Section 8.

**Kernel formula.** Suppose $n\ge6$, $0\le D\le2n-6$. Put $p=n-1$. On the full space $V_n\otimes(R_p)_D$ take the derivative test
\[
       F\longmapsto \left(\prod_{i=1}^{p} E_{v_i x}\right) F,
                       \qquad \sum_i v_i=0 .
\]
The kernel character, restricted to shapes of length at most $n-2$ on both sides, is
\[
                 \sum_{q=n}^{D}s_{(q,n)} I_{n-2}(D-q).          \tag{8}
\]
In particular it is injective on types with second part below $n$. For this statement we work on $n-2$ letters. Restriction to that alphabet preserves the multiplicities in question by the Schur character formula and exactness on polynomial representations. The number of independent site positions now equals the dimension of the letter space.

### 7.1. Separating the high powers

Work in the full polynomial ring of the $p$ centered sites, allowing additional coefficients in the donor variables. Let $J_i$ be the ideal of the coordinates of $v_i$. In site degree $d\le2p-3$ the spaces $J_i^p$ form a direct sum.

Indeed take a relation $\sum_i A_i=0$ with $A_i\in J_i^p$. Fix $i$. Take $p$ directional derivatives, each adding a vector to $v_i$ and subtracting it from another site. Use each of the $p-1$ other sites once and one of them twice. All $A_j$ for $j\ne i$ are killed. At most two derivatives can affect the $p$ required factors at $j$, and there are only $d-p\le p-3$ other factors. The directions can be chosen independently. Take coordinates including $v_i$. If the least degree there in $A_i$ is $c\ge p$, the resulting degree $c-p$ comes solely from differentiating that component $p$ times in $v_i$. Some such derivative is nonzero in characteristic zero. This contradiction proves the assertion.

Suppose $F$ is in the kernel and write $H_j=E_{v_j x}F$. Use all sites except $j$ as independent positions. Their total degree in $H_j$ is $D+1\le2n-5$. The donor degree is $n-1$. On each multidegree apply the other transfers in decreasing order, as in Section 3.2. Failure at step $i\ge2$ requires at least $2n-4$ letters. Thus every surviving multidegree has degree at least $p$ at one of the independent sites. We obtain unique decompositions
\[
      H_j=\sum_{i\ne j} H_{ji},\qquad H_{ji}\in J_i^p,\qquad
      H_{ii}=0,\qquad \sum_j H_{ji}=0 .
\]
The last equation follows from $\sum_j H_j=0$ by directness. This uses $D+1\le2p-3$, precisely the bound just proved.

### 7.2. Recovering the donor

Choose the first $p-1$ positions as coordinates and set
\[
             A=\sum_{j<p} E_{x v_j} E_{v_j x}.
\]
This operator is independent of the linear basis of the site positions, since one change of basis is inverse to the other in the contraction. It preserves every $J_i^p$ by using a basis containing $v_i$ and observing that each summand preserves the individual degrees. It is invertible in our bidegree. Indeed, with orthogonal monomials of squared norm the product of the exponent factorials, the displayed factors are adjoints. If all $E_{v_j x}F$ vanish, the donor gradient vanishes at every configuration where the sites span, a dense open set. Positive donor degree then gives $F=0$.

Now $AF=\sum_{j<p} E_{x v_j}H_j$ lies in the sum of the high powers. For $i<p$ the derivative of $H_{ji}$ with $j\ne i$ leaves $v_i$ fixed. For $i=p$ use the last equation of Section 7.1 to write the contribution as
\[
              \sum_{j<p-1}(E_{x v_j}-E_{x v_{p-1}})H_{jp}.
\]
These differences leave $v_p$ fixed. Invertibility and preservation of the finite-dimensional subspaces now give $F=\sum_i F_i$ uniquely with $F_i\in J_i^p$. Taking $E_{v_i x}$ and comparing the $J_i^p$ components of $H_i$ gives $E_{v_i x}F_i=0$. Conversely any such sum passes the kernel test, since the donor derivatives commute.

By symmetry the entire tuple is determined by $F_p$, invariant under permutations of the other sites. Conversely take any such $F_p$ satisfying the kernel equation and sum its translates over the choice of distinguished site. Directness recovers $F_p$. In coordinates $v_p$ and the centered remaining sites, the kernel of $E_{v_p x}$ at degrees $(n,q)$ is zero for $q<n$ and has character $s_{(q,n)}$ for $q\ge n$. Indeed in the two-position decomposition the summands have shapes $(n+q-i,i)$ with $0\le i\le\min(n,q)$. Only $i=n$ can be the bottom of its lowering string. This proves (8).

### 7.3. Completing the two original bounds

Suppose $a\ge6$ and $s\le1$. For every required $n$ the degree $D$ is at most $n+1\le2n-6$. Every type in (8) has $\mu_2\ge n$. This would give $|\tau|\le L-2n\le s$, contrary to (2). Thus (3) and (4) give comparison. Negative degrees $D$ were already settled by (3).

For $2\le a\le5$ use the following small calculation when $s\le1$. As in Section 4 take height at most $a$ and $m=\mu_1>a$. For each tail satisfying (1) of size at most $2a+3$, use $a<b\le m$ with $ab-|\mu|\ge m$. The endpoint $b=m$ is legal since $|\mu|\le(a-1)m$. It suffices thereafter by the degree cap and monotonicity in Section 4.
\[
\begin{array}{c|r|r|r|r}
 a&\text{tails}&\text{legal cases}&\text{equal}&\text{strict}\\\hline
 2&3&3&3&0\\
 3&10&18&18&0\\
 4&29&60&40&20\\
 5&70&155&70&85
\end{array}
\]
To reproduce each entry, count multisets of the specified outer size of nonnegative exponent vectors of the inner degree whose sum is the desired weight. Alternate these counts at $\lambda+\delta-\pi\delta$ over permutations $\pi$ with $\delta=(r-1,\ldots,0)$ and $r=\ell(\lambda)$. Negative weights count as zero. The accompanying program performs the count by Newton recurrence and by permutation cycles. This completes (1).


## 8. When the second row has length one more than the smaller degree

**Additional bound.** If $b\ge a\ge2$, then the ordinary comparison also holds whenever
\[
                     \lambda_2\le a+1,\qquad L\le3a-3.            \tag{9}
\]
The case $\lambda_2\le a$ needs no bound on $L$ by Section 4. For $\lambda_2=a+1$ only the first increment needs attention. The diagonal first row is legal for $a\ge4$ since $L+\lambda_2\le4a-2\le a^2$. For $a<4$ the result follows from (1). We take $b>a$ and $\ell(\lambda)\le a$ as before.

Write $n=a+1$, $D=L-n=n+s$. We may suppose $s\ge0$ since (1) covers smaller sizes. Then $s\le n-6$. The loss in (8) can now be nonzero because $\mu_2$ may equal $n$. We will make up this loss with polynomials vanishing to order two at a zero site.

### 8.1. A second copy of the polarization

Use two donors of degree $n$, symmetric under interchange. Polarize each on the same $n$ sites, multiply, and multiply again by the centered evaluation of a free power-sum polynomial. We claim the resulting map
\[
     \operatorname{Sym}^2(V_n)\otimes P_s\longrightarrow (R_n)_{2n+s}
                 \quad\text{is injective for }0\le s\le n-6.      \tag{10}
\]
We use the block argument of [Pairs and triples, Sections 2 and 3](../sparse-increments/Blocks.md) with both donors. Expand $P_s$ into profiles of generator degrees $d_1,\ldots,d_l\ge2$, symmetric in slots of equal degree. Suppose a sum is in the kernel. Choose a nonzero profile with $l$ maximal.

Write the input sites as $c_i u_i$ with $\sum_i c_i u_i=0$. Divide the evaluation by $\prod_i c_i^2$ before allowing any $c_i=0$. Both polarized donors now use just the directions $u_i$. The power sums retain the scales. The divided relation holds also at zero scales in a balanced configuration with at least one nonzero scale. Indeed perturb the zeros and adjust the direction of a site with nonzero scale to keep the sum zero.

Give each even $d_i$ a pair of sites with equal direction $z_i$ and scales $t_i(1,-1)$. Give each odd $d_i$ a triple with equal direction $z_i$ and scales $t_i(1,1,-2)$. Write $k_i=2,3$ respectively. Use zero scales at all other sites, with arbitrary directions. For $l>0$ extract $\prod_i t_i^{d_i}$ from the divided relation, initially with all $t_i\ne0$. Every block must receive a generator, so by maximality there is exactly one on each block. Only the chosen profile contributes. Its nonzero scalar includes $2$ or $2-2^{d_i}$ from the sum of powers on each block and positive counting factors from permuting equal degrees.

The resulting operation is to transfer $k_i$ letters from each donor in turn to position $z_i$, starting with degree $d_i$ there. Write $m=n-\sum_i k_i$. After either transfer the sending donor has at least
\[
            m=n-s+\sum_i(d_i-k_i)\ge6+d_i-k_i\ge d_i+k_i
\]
letters left. Before the first transfer the receiving degree is $d_i$ and before the second it is $d_i+k_i$. Thus both powers of the transfer are injective by the two-position strings. Indeed a lowering operator to power $k$ is injective if the initial weight difference is at least $k$. After each pair of transfers the donors are still symmetric under interchange.

### 8.2. The remaining directions

The remaining test evaluates two symmetric donors of degree $m$ on the same $m$ arbitrary directions. It is injective. In two letters, products of $m$ linear factors exhaust binary forms of degree $m$ over the complex numbers, so a quadratic form vanishing on these products is zero. In one letter injectivity is immediate. In any number of letters all constituents of $\operatorname{Sym}^2(V_m)$ have length at most two by Pieri. A nonzero invariant kernel would thus have a highest vector on the first two letters, already excluded. This argument applies with other positions as coefficients.

For $s=0$ there is no nonzero scale to start the limit with. In this case only the two-letter test is needed. For $n\ge6$ a generic list of $n$ binary directions has a linear dependence with all coefficients nonzero, so division is legal on a dense open set. This supplies the same arbitrary-direction test. The contradiction to a nonzero maximal profile proves (10).

### 8.3. Comparing the losses

At type $\mu$ with $\mu_1=n$, summands with any site of degree greater than $n$ disappear by Pieri. Write $U=I_n(L)-I_{n-1}(L)$. The outer loss relative to $U$ consists of one degree $n$ site and $n-1$ other positive sites, since $L<3n-2$. The inner increase has one or two degree $n$ sites. In characters, after extracting type $\mu$,
\[
 \begin{aligned}
 K_n&=[s_\mu]\big(U-h_n(I_{n-1}(D)-I_{n-2}(D))\big),\\
 C_n&=[s_\mu]\big(h_n I_{n-2}(D)-e_2[h_n]P_s\big).
 \end{aligned}                                                     \tag{11}
\]
Indeed marking one high site in the inner increase gives $h_n I_{n-2}(D)$. Two high sites then have factor $h_n^2$ in place of $h_2[h_n]$, giving the exterior-square correction. Their remaining character is $I_{n-3}(s)=P_s$ since $s\le n-6$.

In (8) only $q=n$ can contribute, with residual character $I_{n-2}(s)=P_s$. Take a letter-equivariant complement of that derivative kernel in the source of (4). Its image is disjoint from (10) because the derivative is injective on it and vanishes on (10). Both images lie in the restriction kernel. Consequently
\[
 [s_\mu]U\ \ge\
 [s_\mu]\big(h_n I_{n-1}(D)-s_{(n,n)}P_s+h_2[h_n]P_s\big).
\]
Combining with (11) gives a lower bound of $[s_\mu](h_n^2-s_{(n,n)})P_s$ for the gap. This is nonnegative by Pieri. In fact it is zero at width $n$ since $h_n^2-s_{(n,n)}=h_{n+1}h_{n-1}$. The comparison now follows for every $b>a$ by stability of the inner degree at $n$ and monotonicity of the outer degree.

### 8.4. Check at the new boundary

For example, at $a=9$, $b=10$ the shape $(66,10,10,4)$ satisfies (9) with equality in both tests. It fails both tests in (1). The multiplicities are $4{,}080$ and $5{,}568$. The check of (11) covered 99 shapes, including 38 outside (1). The derivative loss on these examples totaled twelve copies. Eight were accounted for by (10) and four by the exterior-square correction.

In separate tests with two letters, the derivative had rank $2{,}476$ in a source of dimension $2{,}488$ summed over ten weights. The second map had rank $300$ on $300$ columns summed over the tested weights. These calculations check the proposed formulas. The arguments for (8) and (10) use no numerical rank assumptions.

For larger second rows the terms discarded in (11) can contribute. The derivative formula alone does not control those terms. The unrestricted conjecture remains open in this work.
