# The ordinary Foulkes comparison with a linear third row

Research draft, 16 December 2026. Independent mathematical review pending. Work in characteristic zero, extending scalars to $\mathbb C$.

## 1. Result

Let $\lambda=(ab-m-p,m,\nu)\vdash ab$ with $w=\nu_1$, $s=\ell(\nu)$ and $p=|\nu|$. Missing parts are zero. Write
\[
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
**Theorem.** For all integers $b\ge a\ge2$,
\[
  \boxed{\quad 3w+4\lceil20\sqrt m\log a\rceil+6\le a
                    \quad\Longrightarrow\quad T\ge S.\quad}        \tag{1}
\]
For example, it suffices to have
\[
                  m\le\left(\frac{a}{400\log a}\right)^2,
                  \qquad w\le a/4 .
\]
More generally, every fixed $\delta>0$ permits $w\le(1/3-\delta)a$ when $m=o(a^2/(\log a)^2)$. There is no further bound on $p$ or $s$. The logarithm is natural. The bounds are explicit. For the displayed example the rounding cost is at most ten, absorbed when $a\ge200$. At smaller $a$ that bound on $m$ forces $m\le a$, which is automatic for the comparison by Appendix A.

There is a second sufficient condition for tall diagrams. For $a\ge2$ take $H=\lceil20\sqrt m\log a\rceil$, $b>a$, $m>a$ and $s\le a-2$. Then
\[
                   s\ge w+3H+6\quad\Longrightarrow\quad T\ge S.   \tag{1a}
\]
Indeed $H\le(a-1)/2$ and $2m+p\le a(a+1)$ in this case. For the latter use $p\le aw\le a(a-3H-6)$ and $2m\le aH$, since $H\le(a-1)/2$ implies $\sqrt m\le a$. By Appendix A the unrestricted gain $D$ needs to pay at most $\sum_{t=0}^{J}Z_a(t)$, where $J=m-a-1$. Relax symmetry to the first $N=a-1$ sites and eliminate the last one by centering. At least $s$ of the independent sites must carry transverse letters for a shape of height $s$, by Cauchy. Hence the cost is at most $\sum_{d\ge s}U_d\le a^{-10}D$ by Appendix B. This proves (1a).

For (1) we can assume $b>a$, $s\le a-2$, $m>a$. The diagonal and zero source are immediate, and $m\le a$ follows by centering as in Appendix A. Empty and column tails give equality by the binary calculation in Section 8, so take $w\ge2$ in Sections 2–7. The bound $2(m+p)<a^2$ holds since $p\le aw$, $w\le a/3$ and $m\le (a/(80\log a))^2$.

In both arguments with $m>a$, the bound $H\le(a-1)/2$ forces $a\ge100$ since $\sqrt a\ge40\log a$. We call each vector argument a site. We separate terms by how many sites carry a letter after the first two. With many such sites, we use two distinguished sites to construct independent polynomials that vanish on restriction. With few, we solve the highest equations in the quotient by the initial pure power. A denominator bound in terms of $w$ is essential here. Section 7 combines two lower bounds on the same difference. Appendix E gives an explicit positive family.

## 2. Two simultaneous upper bounds

Use scalar letter $x$ of grade one, marked by $q$, and further letters $Y$. Write $\mu=(m,\nu)$, $N=a-1$, $J=m-a-1$, $H=\lceil20\sqrt m\log a\rceil$, $d_0=w+3H+6$. Use $I_j$, $M_{j,f}$ and $D=I_{a+1}(\mu)-I_a(\mu)$ of Appendix A. All the indicated first rows are legal. For $a<n\le b$ set
\[
       K_n=M_{n,a}-M_{n-1,a},\qquad C_n=M_{a,n}-M_{a,n-1}.
\]
The [increment comparison of Xuyang Peng, Section 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5) gives the first identity below and motivates the estimates. The needed facts are proved here.
\[
 T-S=\sum_{a<n\le b}(K_n-C_n),\qquad
 T-S\ge D-\sum_{t=0}^J Z_a(t),\qquad
 C_n\le Z_{a-1}(m-n).                                               \tag{2}
\]
Here $Z_j(t)$ counts $Y$-highest polynomials of shape $\nu$ and scalar degree $t$ on $j$ centered sites, symmetric in the sites. Use zero for negative grades. The identity telescopes, and the second bound is proved in Appendix A. For the third, taking degree $n$ in the last site of a translation-invariant polynomial with cap $n$ has kernel the previous cap space. Its leading coefficient takes values in translation invariants on the other $a-1$ sites, by translating the full polynomial and comparing that degree. Thus by horizontal Pieri,
\[
 C_n\le \sum_{\mu/\eta\ \mathrm{horizontal},\ |\mu|-|\eta|=n} I_{a-1}(\eta).
\]
Each such $\eta$ interlaces $\nu$ with $|\eta|-p=m-n$. Branching in $x$ proves (2).

Let $\mathcal S$ denote the symmetric algebra. Write $h_j=h_j(Y)$ and define
\[
 Q=\prod_{i\ge2}(1-q^i)^{-1},\qquad
 \mathcal A=\mathcal S\!\left[z\,\frac{q h_1+\sum_{j\ge2}h_j}{1-q}\right],
 \qquad
 \mathcal E=\mathcal S\!\left[zq^{-1}\sum_{j\ge2}h_j\right].
\]
Thus $z$ counts each generator of positive transverse degree once, including repeated occurrences. Define
\[
 \begin{aligned}
 A_t&=[q^ts_\nu z^{\le d_0}] Q\mathcal A,\\
 E_t&=[q^ts_\nu z^{\le d_0}] Q\mathcal A(\mathcal E-1),\\
 W_t&=\sum_{d\ge d_0}[q^t] B_d(q).
 \end{aligned}                                                       \tag{3}
\]
Here $B_d(q)$ counts by scalar grade the site-symmetric $Y$-highest polynomials of shape $\nu$ on $N$ independent sites, with exactly $d$ sites of positive $Y$-degree in each monomial. The condition is preserved by the $Y$-letter group. The extraction in $z$ sums all coefficients indicated. All series are locally finite at the stated degrees.

We claim
\[
            Z_a(t),\ Z_{a-1}(t)\ \le A_t+W_t,\qquad
                    \sum_{t=0}^J W_t\le a^{-10}D.                  \tag{4}
\]
For the first inequality use the spanning set of orbit sums on centered sites having no site of total degree one. Indeed if an orbit sum uses a singleton, multiply the sum over distinct sites for all its other factors by the sum of the singleton letter over all sites. This is zero on the centered locus. Expanding gives the desired ordered sum plus collisions with fewer occupied sites. Induct and use characteristic zero to pass between ordered and unordered sums. Orbit sums span the symmetric part of the quotient by averaging.

Group the resulting terms by the number $d$ of sites with positive $Y$-degree. These spans are preserved by the $Y$-letter group. The part with $d\le d_0$ is a quotient of a subspace of $Q\mathcal A$ at those counts, upon ignoring the total number of sites. For $a-1$ sites the remaining terms are bounded by $W_t$ just by taking them before centering. For $a$ sites substitute the last site as minus the sum of the others. This is an injective realization of functions on the centered locus, symmetric in the first $N$ sites. Each monomial which used $d>d_0$ sites of positive $Y$-degree still has at least $d-1\ge d_0$ such sites. This proves the first bound. Appendix B proves the second one for precisely this cutoff.

## 3. The quotient by the initial pure power

We need a lower bound for $K_n$ itself. Put $U=\langle x,Y\rangle$ and let $x_0$ be the first letter. Consider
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
                -\sum_{i,j} E_{ji}\otimes\epsilon_i\iota_j.         \tag{5}
\]
This follows from the commutators and the exterior relations. At site degree $n-1$ and total $U$-degree $|\mu|$, the middle term is $(n-1)a-|\mu|+1$. The final sum has norm at most $|\mu|-1$. Indeed in the tensor realization of $\mathcal P_{n-1}$ it is a sum of swaps between the extra $U$-letter and the tensor positions occupied by $U$. For a specified set of $U$-positions these are $|\mu|-1$ operators of norm one, and the other positions contribute zero. The indicated sets are orthogonal invariant summands for this sum on the full tensor space. Since $2|\mu|<a^2$, (5) is positive definite. A closed one-cochain is therefore a boundary by orthogonal decomposition.

Lift a degree-zero cocycle from $\mathcal F_n$ to $\mathcal P_n$. Its differential is $z_0$ times a closed one-cochain as above. Subtract $z_0$ times a primitive to obtain a cocycle lift. The kernel on cocycles is exactly $z_0$ times the cocycles in $\mathcal P_{n-1}$. Everything is equivariant for the letter group of $U$, so the conclusion passes to $U$-highest vectors by semisimplicity. This proves the assertion about $K_n$ and its nonnegativity.

## 4. Solving the equations in the transverse letters

Inside $\mathcal F$ set
\[
             P=[x],\quad P_2=[x^2],\qquad L_0=[Y],\quad L_1=[xY],
\]
where the last two are columns of generators. We use the slice $L_0=L_1=0$. The resulting quotient is denoted $\overline{\mathcal F}$. The operator $X$ descends to it, since $X L_1=L_0$ and $X L_0=0$. In both rings $X P=0$.

The commuting operators $U_i,V_i$ exponentiate on generators to
\[
                  [f(x,Y)]\longmapsto [f(x,Y+u+vx)],             \tag{6}
\]
with constant terms dropped. They fix $P,P_2$ and send $L_0,L_1$ to $L_0+vP,L_1+uP+vP_2$ respectively. Invert $P$. There is a unique translation to the slice, given by
\[
                      v=-L_0/P,\qquad
                      u=-L_1/P+P_2 L_0/P^2 .                     \tag{7}
\]
Therefore restriction gives an isomorphism from the joint invariants in $\mathcal F[P^{-1}]$ to $\overline{\mathcal F}[P^{-1}]$. Its inverse applies (6) with the parameters treated first as constants, then replaced by (7). Indeed every orbit with $P\ne0$ meets the slice once, and these formulas give regular maps there. The isomorphism respects $Y$-letters, scalar grade and site degree. In particular both parameters have site degree zero, and $v$ has scalar grade $-1$. Also $[X,U_i]=0$ and $[X,V_i]=U_i$, so $X$ preserves the joint invariants. The isomorphism intertwines $X$ since restriction does.

**Denominators.** For any $Y$-highest polynomial of shape $\nu$ on the slice, its lift has denominator dividing $P^{2w}$. Indeed represent the polynomial by the same expression in the generators other than $L_0,L_1$. This inclusion of polynomial rings respects $Y$-letters. Polarize site degree into a symmetric tensor on independent sites. Equivalently replace a product of brackets by the symmetrized product of their contents on separate sites. Work first with indeterminate $u,v$. At each fixed scalar monomial the coefficient of this polarized input is a $Y$-highest polynomial of shape $\nu$. It is a linear combination of products of $w$ initial minors, by matrix Cauchy. The changes by $u$ and by $vx_i$ are each of rank one across the sites. Thus the degree after substitution is at most $w$ in $u$ and at most $w$ in $v$, by multilinearity and alternation in each minor. Dropping the constant at each site and returning to brackets preserves these bounds. To see the sharper denominator, substitute (7) in each minor before taking the product. A term with just one updated column uses at worst $P^{-2}$. A term with two updated columns uses a multiple of
\[
                         u\wedge v=P^{-2}L_1\wedge L_0.
\]
The apparent cubic denominator vanishes by alternation. More than two updated columns give zero. This argument can be applied before dropping constants, with $L_0,L_1,P,P_2$ regarded as auxiliary indeterminates independent of all polarized sites. Dropping constants and returning to brackets are linear over those auxiliaries. Identifying them with the specified generators afterwards preserves the denominator bound. This proves the claim.

It follows that the joint $X$-kernel of shape $\nu$ in $P^{2w}\overline{\mathcal F}$ lifts injectively into the space counted by $K_n$ at site degree $n$ and scalar grade $m$. Here multiplication by $P^{2w}$ precedes restriction to these degrees. The corrected element is polynomial, and vanishing of its derivatives after localization implies vanishing in the original ring. Neither a choice of basis in a multiplicity space nor surjectivity of the polynomial lift without the power of $P$ is required.

## 5. Counting solutions on the slice

In the quotient the pure scalar modes are $[x^i]$, $1\le i\le a$. The linear transverse modes are $[x^iY]$, $2\le i\le a-1$, and a transverse mode of size $j\ge2$ uses $0\le i\le a-j$. The operator $X$ preserves the count $d$ of transverse modes. It lowers scalar grade by one and preserves $P^{2w}\overline{\mathcal F}$. Hence its kernel in each $Y$-highest weight space is bounded below by the dimension at grade $m$ minus that at $m-1$.

Subtract one scalar grade per site. Put $\mathcal B=\mathcal A\mathcal E$. At size $j=1$ the generator levels in $\mathcal B$ start at $1$, and at size $j\ge2$ they start at $-1$. Let $\mathcal B^{(a)}$ retain just levels $\le a-1-j$ at size $j$ and no generators at $j>a$. Set
\[
       Q_{e,a}=(1-q)\sum_{\tau\subseteq((a-1)^e)}q^{|\tau|}.
\]
The $2w$ reserved sites contribute grade zero after the shift. The other $e=n-d-2w$ pure scalar sites yield the rectangle in this formula. Thus for $a<n\le b$ and $t=m-n\ge0$,
\[
       K_n\ \ge\sum_{d=0}^{d_0}
           [q^t s_\nu z^d]\,Q_{n-d-2w,a}\mathcal B^{(a)}
        \ \ge\ (1-a^{-11})(A_t+E_t).                              \tag{8}
\]
At $t=0$ we also have $K_{a+1}\ge A_0$.

Here are details of the second estimate. For the ordinary partition numbers $\mathsf p(v)$, Appendix D proves the following bounds for $0\le u\le v\le m$, $a\ge100$ and $m>a$.
\[
     \frac{\mathsf p(v-u)}{\mathsf p(v)}\le
       \begin{cases}
         a^{-18}& u\ge H,\\
         a^{-8}& H/2\le u<H.
       \end{cases}                                                \tag{9}
\]
Write $Q_v=[q^v]Q$. For $v\ge2$,
\[
                  \mathsf p(v)/(v+1)\le Q_v\le\mathsf p(v),
\]
by removing ones, since counts without ones are nondecreasing from two onwards by increasing the largest part. Also $Q_0=1,Q_1=0$.

For $d\le d_0$ we have $e\ge a+1-d_0-2w\ge H+1$. The difference between the rectangle count at weight $v$ and $\mathsf p(v)$ is bounded by removing a part of size at least $H$ from a bad partition or its conjugate. Applying the same argument at $v-1$ gives
\[
          \left|[q^v]Q_{e,a}-Q_v\right|\le a^{-13}Q_v
                                    \quad (0\le v\le m).           \tag{10}
\]
Indeed the relative error for $v\ge2$ is at most $2m(m+1)a^{-18}\le a^{-13}$. The formula is exact below $H$, including $v=1$. In particular the truncation is harmless in this range even though $Q_{e,a}$ can have negative coefficients at later grades.

We detail the transverse truncation. Fix the counts $d_j$ of each size, with $\sum d_j=d$. We may take $j\le w$ whenever $d_j>0$, by horizontal Pieri applied before symmetrizing the $d$ positions. For each $j$, order its $d_j$ positions temporarily. The space of $Y$-highest vectors of shape $\nu$ in $\bigotimes_j(\operatorname{Sym}^j Y)^{\otimes d_j}$ carries an action of $\prod_j\mathfrak S_{d_j}$. Decompose it into products of Specht modules. As in Appendix B.2, imposing simultaneous symmetry with the level variables gives a nonnegative sum of products of principal specializations of Schur polynomials, one for each $j$. The alphabet for that factor starts at grade $b_1=1$ or $b_j=-1$ for $j\ge2$. Its upper endpoint for the capped series is $a-1-j$.

For each tuple of standard tableaux, let $h_j^*$ be the number of descents and $\beta_j$ the sum of $d_j-i$ over the descents $i$. Standardization gives a fixed shift $\sum_j(b_jd_j+\beta_j)$ and one partition of length at most $d_j$ for each $j$. The additional upper bound on each part in that partition is
\[
                      a-1-j-b_j-h_j^*\ \ge\ H ,
\]
since $h_j^*\le d_j-1$ on occupied types and $a-w-d_0\ge H+w$. The remaining weight $v=t-\sum_j(b_jd_j+\beta_j)$ is at most $m$ because $t\le m-a-1$ and $d\le d_0$. A negative weight contributes zero. Take the product of the unbounded partition generating functions with $Q$ and call its coefficients $c_v$. For $u\ge H$ and $v\le m$ we have $c_{v-u}\le a^{-15}c_v$, by (9) and the bound on $Q_v$, applied to the $Q$ factor and then convolved with the others. The estimate includes zeros by taking negative indices as zero. Removing one offending part from one partition costs at most $dm$ choices of size and value. Thus imposing all upper endpoints loses at most $dma^{-15}c_v$. Apply (10) as well and sum the nonnegative multiplicities. Since $dm\le a^3$ and $a^{-12}+a^{-13}\le a^{-11}$, this proves (8). At $t=0$ all terms of $A_0$ have level zero throughout. They survive exactly in the finite product since $w<a$ and the degree-zero coefficient of $Q_{e,a}$ is one. The rest contributes nonnegatively by (10).

## 6. A reserve in the small-count estimate

For $w\ge2$ we prove
\[
                   \sum_{t=0}^J A_t\le a^9 E_J                    \tag{11}
\]
except possibly when $J=0$ and $\nu$ is a single row. We will treat that exception directly. The point is to compare the full range of upper coefficients with the unused part of the lower bound at just $n=a+1$.

Fix $0\le t\le J$. A term from $Q\mathcal A$ of $Y$-shape $\nu$ contains at least one transverse factor. Keep track first of the factors from $\mathcal A$.

* If a size $j\ge2$ occurs at level $i$, choose the first such type in a fixed order. Polarize out one occurrence and place it in $\mathcal E$ at level $-1$. This is injective with the type recorded. Polarization followed by multiplication on occupancy $k$ is multiplication by $k>0$. The saving in scalar grade is $i+1$.
* For terms with only linear factors, polarize out two and project the two letters to $\operatorname{Sym}^2 Y$, using all ordered pairs of levels $i,l$. This is jointly injective on shape $\nu$. Indeed embed into a tensor power with paired letter and level slots, by symmetrization. The maps are the projections of the first two letters to their symmetric square tested against all basis pairs of levels. A common zero is alternating in the first two letter positions and hence in every pair by simultaneous symmetry. Its letter type is exterior, excluded by $w\ge2$. Place the exposed square at level $-1$ in $\mathcal E$. The saving is $i+l+1\ge3$.

The count has not increased. For each recorded choice the saving $g$ is fixed and there are at most $(p+1)(J+1)+(J+1)^2$ choices. If the input partition from $Q$ has weight $u$, the output weight needed in $Q$ is $u'=u+J-t+g\le J+1$, since the remaining transverse levels are nonnegative. When $u'\ge2$, $Q_u\le(u'+1)Q_{u'}$ by monotonicity of $\mathsf p$ and Section 5. For this fixed choice, $u$ is recovered from $u'$.

There is one possible gap when $u'=1$. Then $t=J$, $u=0$ and we moved a higher factor of level zero. If at least one transverse factor remains in $\mathcal A$, raise its aggregate grade by one injectively and leave the scalar partition empty. To do this, realize the remaining factors as a symmetric polynomial on their sites, each of positive $Y$-degree with scalar exponent at least one for linear $Y$-degree. Multiplication by the sum of the scalar coordinates on those sites is injective, preserves these conditions and is equivariant. The count is unchanged. If no factor remains we must have $J=0$ and $\nu=(p)$, the stated exception.

We can use separate copies for the special adjustment. Summing over the choices and $t$ costs at most
\[
        2(J+1)(J+2)\big((p+1)(J+1)+(J+1)^2\big)\le a^9
\]
since $a\ge100$ and $J,p\le a^2$. This proves (11), also when the right side is zero.

## 7. Combining the estimates

First let $J=0$ and $\nu=(p)$. Then $p=w<d_0$, so $W_0=0$. We have $C_{a+1}\le A_0$ and $K_{a+1}\ge A_0$ by the additional bound at zero in (8). All later cap increments vanish and all $K_n\ge0$, which suffices.

Otherwise put $A_*=\sum_{t=0}^J A_t$, $\eta=a^{-10}$ and $\epsilon=a^{-11}$. Equations (2) and (4) give one lower bound. In the telescoping comparison, when $n>m$ we have $C_n=0$ and $K_n\ge0$. At $n\le m$ apply (4) and (8), keeping the extra term $E_J$ from $n=a+1$ only. We therefore have both
\[
 \begin{aligned}
 T-S&\ge (1-\eta)D-A_*,\\
 T-S&\ge (1-\epsilon)E_J-\epsilon A_*-\eta D .
 \end{aligned}
\]
Weight the two bounds by $\eta$ and $1-\eta$, respectively. The terms involving $D$ cancel. By (11) and $a\ge100$,
\[
 \begin{aligned}
 T-S&\ge (1-\eta)(1-\epsilon)E_J-
                           \big(\eta+(1-\eta)\epsilon\big)A_*\\
    &\ge (1-2/a) E_J\ge0 .
 \end{aligned}                            \tag{12}
\]
This is a convex combination of lower bounds on a number. No independence of the two constructed images is assumed. This proves the theorem when $w\ge2$. Appendix E gives a family with a positive right side.

## 8. The column case

For completeness apply the Schur involution in $Y$ followed by specialization to one variable $y$. This keeps precisely column shapes (including the empty shape). Before crossing with the first two letters $1,q$, the generating function for all outer degrees $l$ at inner degree $c$ becomes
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

The proof leaves the unrestricted conjecture open. For example the hypothesis does not cover a general third row of length $a$, or second rows comparable with $a^2$. No assertion is made about injectivity of the canonical map.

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
At $j=a+1$, $f=a$, all these labels satisfy $\eta_i\ge\nu_i\ge\eta_{i+1}$ and $0\le|\eta|-|\nu|\le J$. Branching in the letter $x$ therefore bounds the right hand side by $\sum_{t=0}^J Z_a(t)$. For $b>a$ we have $T\ge M_{a+1,a}$ by multiplication by a power of the initial pure generator in the symmetric algebra of $\operatorname{Sym}^a$. Also $S\le I_a(\mu)$. This proves the middle estimate of (2).

## Appendix B. Gaining dimension from two distinguished sites

We prove the last bound in (4). The only hypotheses needed here are $a\ge100$, $m>a$, $m\le a^2$, $s\le a-2$, $H=\lceil20\sqrt m\log a\rceil\le(a-1)/2$ and $d_0=w+3H+6$. Define $U_d=\sum_{t=0}^J[q^t]B_d(q)$. Let $B_d^{[H]}$ additionally impose that every scalar exponent is at most $H$. Choose
\[
     R_1=H+w+2,\qquad R_2=H+2+(w\bmod2),\qquad B=R_1+R_2.
\]
The two exponents have the same parity. Set
\[
                   V_d=[q^{J+2+d-B}]B_d^{[H]}(q).
\]
We claim
\[
              D\ge\sum_d V_d,\qquad U_d\le a^{-10}V_d
                                     \quad(d\ge d_0).              \tag{B1}
\]
The sums over $d$ are taken within $0,\ldots,N$.

### B.1. Recovering a polynomial after symmetrization and centering

On the direct sum in $\sum_d V_d$, multiply each monomial by one $x_i$ at every site $i$ of zero $Y$-degree. This map is reversible by inspecting the $Y$-degrees, also across the different $d$. It preserves the $Y$-highest equations. The resulting polynomial $F$ has scalar grade $J+2+d-B+N-d=m-B$, all scalar exponents are at most $H+1$, and every site has positive total degree in each monomial.

For each ordered pair of distinct sites $A,C$ among $N+2=a+1$ sites form
\[
        x_A^{R_1}x_C^{R_2}
         F\left(\left(x_i,Y_i-x_iY_A/x_A\right)_{i\ne A,C}\right).
\]
The ordering of the remaining sites does not matter. Each scalar monomial of the original $F$ has as its coefficient a combination of products of $w$ initial minors of the $Y$ array, by Cauchy and the orbit of the highest vector under site transformations. Here initial means that the rows of a minor are the first $\nu'_j$ rows for the corresponding column $j$. The substitution is of rank one across sites. Each minor is affine in its coefficient, so the denominator divides $x_A^w$. Therefore the expression is a polynomial divisible by $x_A^{H+2}x_C^{H+2}$.

Sum over all ordered pairs. The result is $Y$-highest by equivariance and unchanged by the simultaneous shear $Y_i\mapsto Y_i+z x_i$ for any vector $z$. Its full highest weight is $(m,\nu)$. Every site retains positive degree in each monomial, so restriction to the centered locus gives an element of the kernel counted by $D$.

On this locus specialize
\[
     x_1=T_0,\quad Y_1=0,\qquad x_2=-T_0-\sum_{i\ge3}x_i,\qquad
                            Y_2=-\sum_{i\ge3}Y_i .
\]
Modulo $(x_i^{H+2}:i\ge3)$ the coefficient of $T_0^B$ is
\[
                   \big((-1)^{R_1}+(-1)^{R_2}\big)F .
\]
Indeed any distinguished site numbered at least three kills its term by divisibility. The substitution in $F$ is trivial for $(1,2)$. For $(2,1)$ every nonconstant term of the perturbation lowers the degree in $T_0$ by at least one. The multiplier is nonzero by parity. No scalar monomial of $F$ was lost in the quotient. This proves the first inequality in (B1). The construction concerns the unrestricted kernel. The cap loss was separately charged in Appendix A.

### B.2. Comparing the graded dimensions

Fix the first $d$ sites as those of positive $Y$-degree, and put $e=N-d$. The symmetric space is identified by restriction of monomial support with the space invariant under $\mathfrak S_d\times\mathfrak S_e$ for this choice. Its inverse sums translates over all choices of the set.

Let $F_d$ be the space of $Y$-highest polynomials of shape $\nu$ on these $d$ sites with positive $Y$-degree at each, before imposing site symmetry, using only $Y$. Write $c_\sigma$ for the multiplicity of $[\sigma]$ in this $\mathfrak S_d$-module. By Schur–Weyl duality on the tensor power of the space with basis $1,x,x^2,\ldots$,
\[
 B_d(q)=\sum_{\sigma\vdash d} c_\sigma\,
               s_\sigma(1,q,q^2,\ldots)\,h_e(1,q,q^2,\ldots).      \tag{B2}
\]
For $B_d^{[H]}$ use the same $c_\sigma$ and stop both alphabets at $q^H$. The infinite identity follows coefficientwise from the finite one. In particular $B_d=0$ for $d<s$ by Cauchy.

Here are details of the shift in each summand. For a standard tableau $P$ of shape $\sigma$ write $A(P)$ for its descent set, where $i+1$ lies in a lower row than $i$. Set
\[
          h=|A(P)|,\qquad \beta=\sum_{i\in A(P)}(d-i)
                                \ \ge\ h(h+1)/2 .
\]
Standardizing a [semistandard tableau](https://www.symmetricfunctions.com/schur.htm#schurCombinatorial) by ordering equal entries from left to right gives a weakly increasing sequence of nonnegative exponents with strict steps at $A(P)$. Conversely these conditions give exactly the tableaux standardizing to $P$. Indeed consecutive entries in a tie cannot move to a lower row, and an entry strictly below another in a column forces a descent between their numbers. Subtract the number of preceding strict steps at every position. The resulting sequence is weakly increasing with sum reduced by $\beta$ and upper bound $H-h$ in the finite case. Thus each $P$ contributes the counts of pairs of partitions, of lengths at most $d,e$ and total weight equal to the requested grade minus $\beta$. The finite case also bounds their largest parts by $H-h,H$, respectively.

Only $\beta\le J$ is relevant to $U_d$. Then $h\le\sqrt{2m}<H/2$. Let $C(v)$ count such pairs before the bounds on largest parts, with $C(v)=0$ for $v<0$. We claim that for $0\le v\le m$ and integral $u\ge H/2$,
\[
      C(v-u)\le
       \begin{cases}
          2a^{-18}C(v)& u\ge H,\\
          2a^{-8}C(v)& H/2\le u<H .
       \end{cases}                                                  \tag{B3}
\]
To see this let $P_l(j)$ count partitions of $j$ of length at most $l$. One of $d,e$ is at least $N/2$. Write $l$ for the larger one, so $l\ge H$. By conjugation a violation of the length bound $l$ is counted by partitions with a part above $l$. Removing such a largest part and summing over its value gives $P_l(j)\ge(1-ma^{-18})\mathsf p(j)$ throughout $0\le j\le m$, by (9). Hence the ratios for this length factor satisfy (9) with the additional multiplier two. Convolve with the other length factor to obtain (B3).

At weight $v\le m$, failure of either largest-part bound is likewise counted by removing one part exceeding $H/2$. The number of bad pairs is at most $4ma^{-8}C(v)$. Now take
\[
                      v=J+2+d-B-\beta .
\]
For $d\ge d_0$ this exceeds $J-\beta$ by at least $H$. Also $v\le m$ since $d\le a-1$. By (B3), the sum of counts over grades through $J-\beta$ is at most $2(m+1)a^{-18}C(v)$, whereas the bounded count at $v$ is at least $(1-4ma^{-8})C(v)$. Since $m\le a^2$ and $a\ge100$, this proves the second part of (B1) for each such tableau and hence after summation. We used no estimate on the coefficients $c_\sigma$.

## Appendix C. A finite check with a nonzero loss

The finite two-site construction permits smaller scalar cutoffs than the general estimates. Take $a=15$, $b=16$, $\lambda=(204,16,2^{10})$ with ten rows of length two. For this example alone, set $H=1$ and use equal exponents $R_1=R_2=5$. The construction in B.1 is unchanged, since $R_i\ge H+w+2$. It gives
\[
            D\ \ge\ \sum_{d=0}^N V_d=15,\qquad
           \sum_{t=0}^J Z_a(t)\ \le\ \sum_{d=0}^N U_d=2 .
\]
The upper bound follows by relaxing symmetry to the first fourteen sites. Thus even the two elementary finite bounds give $T-S\ge13$.

Here is a way to check the counts. Apply the Schur involution to the transverse letters, and use two letters $u,v$ to extract the transposed shape $(10,10)$. For $B_d^{[1]}$ take the coefficient of $z^{14}y^d$ in
\[
       \prod_{i=0}^1
        \frac{(1+zyq^i u)(1+zyq^i v)}
             {(1-zq^i)(1-zyq^i uv)}.
\]
Then take the coefficient at $u^{10}v^{10}$ minus that at $u^{11}v^9$, by the two-letter Weyl formula. As $J=0$, the sum of $U_d$ is obtained by setting $q=0$ and summing over $d$. For $V_d$ take grade $d-8$. The contributions at $d=10,11,12$ are $3,9,3$ respectively. All others vanish.

For comparison, ordinary extraction gives
\[
                 S=917,\qquad T=1205,\qquad D=289.
\]
In the same two transverse letters, for outer degree $l$ and inner degree $c$, use
\[
     \frac{(1-q)\prod_{i=0}^{c-1}(1+zq^iu)(1+zq^iv)}
      {(1+u)(1+v)(1+u/q)(1+v/q)
          \prod_{i=0}^{c}(1-zq^i)\prod_{i=0}^{c-2}(1-zq^iuv)} .
\]
This time extract $z^lq^{16}$ and the same difference of transverse coefficients. The extra denominator is the involution of the two sets of crossing factors. The centered dimensions are obtained by averaging the corresponding Schur character over cycle types on the sum-zero representation, giving $I_{15}=917$ and $I_{16}=1206$ for this tail. The cap removes exactly one dimension on the target. This example tests the construction outside the hypotheses of (1).


## Appendix D. An elementary partition estimate

We give the estimate used in Sections 5 and B.2, with explicit constants. Let $m\ge100$ and let $0\le u\le v\le m$ be integers. Then
\[
                      \frac{\mathsf p(v-u)}{\mathsf p(v)}
                         \le \exp(6-u/\sqrt m).                    \tag{D1}
\]
Taking $H=\lceil20\sqrt m\log a\rceil$ and $a\ge100$ gives (9), since $e^6\le a^2$. In particular no effective remainder in a partition asymptotic is needed.

Write $t=1/\sqrt m\le1/10$, $L=\lceil6/t\rceil$ and $\sigma(k)=\sum_{j\mid k} j$. The logarithmic derivative of $\prod_{j\ge1}(1-q^j)^{-1}$ gives the exact identity
\[
                     v\,\mathsf p(v)=\sum_{k=1}^v
                                       \sigma(k)\mathsf p(v-k).  \tag{D2}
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
For $u<L$ use monotonicity, by adding ones. For $u\ge L$, keep the first $L$ terms of (D2) and apply induction at $u-k$. This gives
\[
      v\,\mathsf p(v)\ge e^{tu-6}\mathsf p(v_0)
                \sum_{k=1}^L\sigma(k)e^{-tk}
                 \ \ge\ v e^{tu-6}\mathsf p(v_0)
\]
because $v\le m$. This proves (D1).

## Appendix E. Strict comparison with positive source

Under (1) suppose $b>a$, $m>a$ and the nonempty partition $\nu$ has even row lengths. If $s\le d_0$ and $J+s\ge2$, we have
\[
                        T-S\ \ge\ (1-2/a)\,Q_{J+s}>0.             \tag{E1}
\]
Indeed use $s$ sites in the negative level of $\mathcal E$. On the $s$ columns of a square transverse array take the product of the initial $i$ by $i$ principal minors to powers $\nu_i-\nu_{i+1}$, with $\nu_{s+1}=0$. It is highest of weight $\nu$, and the column degrees are $\nu_1,\ldots,\nu_s$, all at least two. Averaging over columns is nonzero. On real inputs every term is nonnegative and at the identity at least one term is positive. Thus the negative level alone supplies a copy of shape $\nu$ at grade $-s$. The scalar series gives $E_J\ge Q_{J+s}$. The exception of Section 7 is excluded by $J+s\ge2$, so (12) gives (E1).

For a concrete family take $a\ge10^8$ divisible by eight, $b=a+1$, $m=2a$ and $w=a/4$. For every $1\le s\le a/4$ put $\nu=(w^s)$ and use the first part $a(a+1)-2a-ws$. This is a partition. The hypothesis (1) holds since $\log a/\sqrt a$ decreases in this range and
\[
          \frac{4H+6}{a}
             \le 80\sqrt2\,\frac{\log a}{\sqrt a}+\frac{10}{a}
             <\frac14 .
\]
For example use $\log(10^8)<19$ and $\sqrt2<3/2$. Also $s\le d_0$ and $J=a-1$.

To see the positive source, work on $a$ columns with the first $s+2$ letters. Take one determinant of order $s+2$ to power $w$. Use two further disjoint pairs of columns for determinants on the first two letters, one to power $a$ and the other to power $3a/4$. There are enough columns since $s+6\le a$. The second weight is $w+a+3a/4=2a$. The lower weights are exactly $\nu$. Each column has degree at most $b$, so fill its remaining degree with the first letter. This highest polynomial has the desired first weight by total degree. Average over the $a$ columns. All the determinant powers are even, and on real inputs with positive first coordinates and generic remaining entries the average is positive. Therefore
\[
               S\ge1,\qquad T-S\ge(1-2/a)Q_{a-1+s}.
\]
The family allows both the third row and the number of rows to grow linearly in $a$. The example illustrates the bounds and makes no claim of priority for this family.
