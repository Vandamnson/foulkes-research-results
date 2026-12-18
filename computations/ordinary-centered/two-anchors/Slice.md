# A linear third row and a second row up to a constant times $a^2/(\log a)^2$

Research draft for independent review, 16 December 2026. All multiplicities are in characteristic zero. The proof uses the [two-site construction with unequal exponents](Unequal.md). It does not use a random flag estimate. The constants have been adjusted from the [initial argument](Small-cut.md).

## 1. Result

Let $\lambda=(ab-m-p,m,\nu)\vdash ab$ with $w=\nu_1$, $s=\ell(\nu)$ and $p=|\nu|$. Missing parts are zero. Write
\[
              S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]
**Theorem.** For all sufficiently large $a$ and all $b\ge a$,
\[
  \boxed{\quad 3w+4\lceil100\sqrt m\log a\rceil+6\le a
                    \quad\Longrightarrow\quad T\ge S.\quad}        \tag{1}
\]
In particular it suffices to have
\[
                  m\le\left(\frac{a}{2000\log a}\right)^2,
                  \qquad w\le a/4 .
\]
More generally, every fixed $\delta>0$ permits $w\le(1/3-\delta)a$ when $m=o(a^2/(\log a)^2)$. There is no further bound on $p$ or $s$. The logarithm is natural. The constants are conservative and there is no estimate of the numerical onset.

We can assume $b>a$, $s\le a-2$, $m>a$. The diagonal and zero source are immediate, and $m\le a$ follows by centering as in [Section 2 of Proof](Proof.md). Empty and column tails give equality by the binary calculation in Section 8, so take $w\ge2$ in Sections 2–7. The bound $2(m+p)<a^2$ holds since $p\le aw$, $w\le a/3$ and $m\le (a/(400\log a))^2$.

The comparison is organized by the number of sites carrying any of the letters $Y$ after the first two. On many such sites the two-site construction gives a large unrestricted gain. On few sites we instead solve the highest equations in the algebra in which the initial pure power is zero. A denominator bound in terms of $w$ is essential here. The two estimates bound different spaces. Section 7 explains how to combine them without adding overlapping lower bounds.

## 2. Two simultaneous upper bounds

Use scalar letter $x$ of grade one, marked by $q$, and further letters $Y$. Write $\mu=(m,\nu)$, $N=a-1$, $J=m-a-1$, $H=\lceil100\sqrt m\log a\rceil$, $d_0=w+3H+6$. Use $I_j$, $M_{j,f}$ and $D=I_{a+1}(\mu)-I_a(\mu)$ of [Proof](Proof.md). All the indicated first rows are legal. For $a<n\le b$ set
\[
       K_n=M_{n,a}-M_{n-1,a},\qquad C_n=M_{a,n}-M_{a,n-1}.
\]
The [increment comparison of Peng, Section 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=5) gives the first identity below and motivates the estimates. The needed facts are proved here.
\[
 T-S=\sum_{a<n\le b}(K_n-C_n),\qquad
 T-S\ge D-\sum_{t=0}^J Z_a(t),\qquad
 C_n\le Z_{a-1}(m-n).                                               \tag{2}
\]
Here $Z_j(t)$ counts $Y$-highest polynomials of shape $\nu$ and scalar degree $t$ on $j$ centered sites, symmetric in the sites. Use zero for negative grades. The identity telescopes, and the second bound is exactly (3)–(4) of Proof, before relaxing permutation symmetry. For the third, taking degree $n$ in the last site of a translation-invariant polynomial with cap $n$ has kernel the previous cap space. Its leading coefficient takes values in translation invariants on the other $a-1$ sites, by translating the full polynomial and comparing that degree. Thus by horizontal Pieri,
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
 W_t&=\sum_{d\ge d_0}[q^t] B_d(q),
 \end{aligned}                                                       \tag{3}
\]
where $B_d$ counts the raw symmetric polynomials on $N$ independent sites in [Proof, (5)](Proof.md). The extraction in $z$ sums all coefficients indicated. All series are locally finite at the stated degrees.

We claim
\[
            Z_a(t),\ Z_{a-1}(t)\ \le A_t+W_t,\qquad
                    \sum_{t=0}^J W_t\le a^{-10}D.                  \tag{4}
\]
For the first inequality use the spanning set of orbit sums on centered sites having no site of total degree one. Indeed if an orbit sum uses a singleton, multiply the sum over distinct sites for all its other factors by the sum of the singleton letter over all sites. This is zero on the centered locus. Expanding gives the desired ordered sum plus collisions with fewer occupied sites. Induct and use characteristic zero to pass between ordered and unordered sums. Orbit sums span the symmetric part of the quotient by averaging.

Group the resulting terms by the number $d$ of sites with positive $Y$-degree. These spans are preserved by the $Y$-letter group. The part with $d\le d_0$ is a quotient of a subspace of $Q\mathcal A$ at those counts, upon ignoring the total number of sites. For $a-1$ sites the remaining terms are bounded by $W_t$ just by taking them before centering. For $a$ sites substitute the last site as minus the sum of the others. This is an injective realization of functions on the centered locus, symmetric in the first $N$ sites. Each monomial which used $d>d_0$ sites of positive $Y$-degree still has at least $d-1\ge d_0$ such sites. This proves the first bound. For the second, use the [unequal-exponent lemma](Unequal.md), with precisely this $d_0$.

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
        \ \ge\ (1-a^{-30})(A_t+E_t).                              \tag{8}
\]
At $t=0$ we also have $K_{a+1}\ge A_0$.

Here are details of the second estimate. We use the [partition estimate](https://dlmf.nist.gov/27.14.E8) $\mathsf p(v)\asymp (v+1)^{-1}\exp(K\sqrt v)$ with $K=\pi\sqrt{2/3}>2.5$ as in Proof. If $0\le u\le v\le m$ and $u\ge H$, (1) gives
\[
           \mathsf p(v-u)\le a^{-100}\mathsf p(v).                  \tag{9}
\]
Indeed the ratio is at most $C(m+1)\exp(-Ku/(2\sqrt m))$ and $H/\sqrt m\ge100\log a$. Write $Q_v=[q^v]Q$. For $v\ge2$,
\[
                  \mathsf p(v)/(v+1)\le Q_v\le\mathsf p(v),
\]
by removing ones, since counts without ones are nondecreasing from two onwards by increasing the largest part. Also $Q_0=1,Q_1=0$.

For $d\le d_0$ we have $e\ge a+1-d_0-2w\ge H+1$. The difference between the rectangle count at weight $v$ and $\mathsf p(v)$ is bounded by removing a part of size at least $H$ from a bad partition or its conjugate. Applying the same argument at $v-1$ gives
\[
          \left|[q^v]Q_{e,a}-Q_v\right|\le a^{-85}Q_v
                                    \quad (0\le v\le m).           \tag{10}
\]
It is exact below $H$, including $v=1$. In particular the truncation is harmless in this range even though $Q_{e,a}$ can have negative coefficients at later grades.

We detail the transverse truncation. Fix the counts $d_j$ of each size, with $\sum d_j=d$. We may take $j\le w$ whenever $d_j>0$, by horizontal Pieri applied before symmetrizing the $d$ positions. For each $j$, order its $d_j$ positions temporarily. The space of $Y$-highest vectors of shape $\nu$ in $\bigotimes_j(\operatorname{Sym}^j Y)^{\otimes d_j}$ carries an action of $\prod_j\mathfrak S_{d_j}$. Decompose it into products of Specht modules. As in [Proof, Section 4](Proof.md), imposing simultaneous symmetry with the level variables gives a nonnegative sum of products of principal specializations of Schur polynomials, one for each $j$. The alphabet for that factor starts at grade $b_1=1$ or $b_j=-1$ for $j\ge2$. Its upper endpoint for the capped series is $a-1-j$.

For each tuple of standard tableaux, let $h_j^*$ be the number of descents and $\beta_j$ the sum of $d_j-i$ over the descents $i$. Standardization gives a fixed shift $\sum_j(b_jd_j+\beta_j)$ and one partition of length at most $d_j$ for each $j$. The additional upper bound on each part in that partition is
\[
                      a-1-j-b_j-h_j^*\ \ge\ H ,
\]
since $h_j^*\le d_j-1$ on occupied types and $a-w-d_0\ge H+w$. The remaining weight $v=t-\sum_j(b_jd_j+\beta_j)$ is at most $m$ because $t\le m-a-1$ and $d\le d_0$. A negative weight contributes zero. Take the product of the unbounded partition generating functions with $Q$ and call its coefficients $c_v$. For $u\ge H$ and $v\le m$ we have $c_{v-u}\le a^{-95}c_v$, by (9) and the bound on $Q_v$, applied to the $Q$ factor and then convolved with the others. The estimate includes zeros by taking negative indices as zero. Removing one offending part from one partition costs at most $dm$ choices of size and value. Thus imposing all upper endpoints loses at most $dma^{-95}c_v$. Apply (10) as well and sum the nonnegative multiplicities. This proves (8). At $t=0$ all terms of $A_0$ have level zero throughout. They survive exactly in the finite product since $w<a$ and the degree-zero coefficient of $Q_{e,a}$ is one. The rest contributes nonnegatively by (10).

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
for large $a$, since $J,p\le a^2$. This proves (11), also when the right side is zero.

## 7. Combining the estimates

First let $J=0$ and $\nu=(p)$. Then $p=w<d_0$, so $W_0=0$. We have $C_{a+1}\le A_0$ and $K_{a+1}\ge A_0$ by the additional bound at zero in (8). All later cap increments vanish and all $K_n\ge0$, which suffices.

Otherwise write $A_*=\sum_{t=0}^J A_t$. If $D>2A_*$, (2) and (4) give
\[
                       T-S\ge (1-a^{-10})D-A_*>0.
\]
If $D\le2A_*$, take the telescoping comparison instead. When $n>m$ we have $C_n=0$ and $K_n\ge0$. At $n\le m$ apply (4) and (8), keeping the extra term $E_J$ from $n=a+1$ only. With (11) we get
\[
 \begin{aligned}
 T-S&\ge (1-a^{-30})E_J-a^{-30}A_*-\sum_{t=0}^J W_t\\
    &\ge (1-a^{-30}-a^{-21}-2/a) E_J\ge0 .
 \end{aligned}
\]
This uses each lower bound in its own comparison. In particular no independence between the two constructed images is assumed. This proves the theorem when $w\ge2$.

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

