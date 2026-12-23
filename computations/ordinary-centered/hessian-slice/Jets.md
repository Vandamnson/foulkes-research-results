# Normal derivatives and several short rows in the ordinary Foulkes comparison

Research draft of 23 December 2026. Work in characteristic zero. This argument and the earlier project results it uses await independent mathematical review.

## 1. Statement

Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ for $\lambda\vdash ab$. Suppose $a<b$, with at most $a$ parts, and append zeros to length $a$. A longer partition has $S=0$ by Pieri. Choose $2\le s\le a$ and put
$$
 q=b-a,\qquad d=s+q,\qquad c=b+s=a+d,\qquad
 w=\sum_{i=1}^{a-s}|\lambda_i-c|,\qquad
 g_j=\binom{2j-1}{j}.
$$
We require $c$ even. The last $s$ parts are called the short rows. We allow all of them to be zero. The other rows may be longer or shorter than $c$.

**Theorem 1.** The ordinary comparison $S\le T$ holds under either of the following conditions.

* For $s=2$ it suffices that
$$
             b\ \ge\ (2d^2+2d)w+2d(d-1)(d-2)+2(d-1).              \tag{1}
$$

* For any $s\ge2$ suppose
$$
      b\ge (500d^3)^3,\qquad b\ge (200d^3)^2 g_s,\qquad
                          w\le \frac{b}{4d^3}.                      \tag{2}
$$
Then in fact
$$
                    T\ge\left(1+\left\lfloor\frac{b}{16d^3}
                                       \right\rfloor\right)S .       \tag{3}
$$

In particular, for $b=a+1$ even, (1) allows $24w+16\le b$, with no numerical onset beyond this inequality. The constants in (2) are deliberately conservative. A more precise criterion appears in Section 5.

**Corollary 2.** Write $y=\log b$ using natural logarithms. For every $a<b$, with $s$ and the parity as above, the following conditions suffice for $S\le T$.
$$
             y\ge3000,\qquad
             4^s\le\frac{\exp(-1700)b}{y^6},\qquad
             w\le\frac{\exp(-845)b}{y^3}.                           \tag{4}
$$
Thus $s$ may grow up to $\log_4 b-O(\log\log b)$, subject to parity. The onset in (4) is impractically large.

**Scope.** The [bounded-exception argument](../reverse-growth/Theorem.md) allowed arbitrary deviations on a fixed number of rows at fixed gap. The [exterior argument](../exterior-rectangle/Comparison.md#1-a-bound-from-below-on-the-long-rows) already treats $\lambda_{a-s}\ge c-1$ for fixed $s,q$ and sufficiently large $a$. Here the number of rows above the last $s$ that fall below $c-1$ can grow linearly in $b$ at fixed $s,q$. The [previous uniform result near a rectangle](../directional-lift/Directions.md#1-a-common-bound-at-both-parities) used the number $M$ of boxes moved from $(b^a)$. In Section 7 we give examples with $S>0$ and $M=sb$. The present hypotheses control the deviation from a different rectangle. They do not cover arbitrary partitions at distance $sb$.

The proof uses derivatives transverse to the locus of products of linear forms. For two short rows one transverse coordinate for each added letter corrects the core weights. For more short rows we use distinct monomials in transverse coordinates to keep track of the ground coefficients of the source. The determinant projection recovers these data in the first nonzero Taylor term.

## 2. A slice for either multiplicity

Let $\delta=(\lambda_{a-s+1},\ldots,\lambda_a)$, $e=|\delta|$. We take $\delta_1<c$. Indeed $e\le sd+w$ by the size identity below, and $sd+w<c$ in the finite criteria (1) and (2). In (4) we use this model only after verifying (2). For the first $a-s$ rows let $\sigma,\theta$ be the lists of positive deficits and excesses relative to $c$, each decreasing. Write $h=|\sigma|$, $v=|\theta|$. Then
$$
                    w=h+v,\qquad e+v-h=sd .                         \tag{5}
$$

Use $(D,n,p)=(s,a,d)$ in the source and $(D,n,p)=(d,b,s)$ in the target. In particular $n+p=c$ and $Dp=sd$. Put $H_D=\mathbb C^D$ with basis $x_i$, and take two tail alphabets $Z,X$ of dimensions $\ell(\sigma),\ell(\theta)$. Use the polynomial algebra on brackets
$$
           [f(x)Z^\eta X^\nu],\quad u=|\eta|,\quad t=|\nu|,\quad
                         \deg f=D+t-u\ge0 .
$$
Each bracket is one generator, linear in the enclosed polynomial, and has site degree one. Ground brackets have $(u,t)=(0,0)$. Use all modes needed through $u\le\max(h,1)$ and $t\le\max(v,1)$. Tensor the algebra with the auxiliary space $\mathbf S_\delta H_D$.

In site degree $n$ take the common kernel of the derivations acting inside brackets by
$$
 x_i\partial_{Z_j},\qquad \partial_{x_i}\partial_{X_l},\qquad
                       \partial_{Z_j}\partial_{X_l}.                 \tag{6}
$$
These act trivially on the auxiliary space. Select the two tail highest weights $\sigma,\theta$ and the combined core type $\det^c$. The dimension is $S,T$ respectively by the [mixed harmonic model](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models). In fact, dualizing the site module and twisting by $\det^c$ gives the positive core type $\det^c\otimes(\mathbf S_\delta H_D)^*$, padding $\delta$ by zeroes. Tensoring with the auxiliary space and taking the determinant line selects precisely this type with multiplicity one. The first equations impose raising between the core and the other positive letters, and the others are all the contractions. The column character is trivial because $c$ is even. The total number of positive and negative rows does not exceed $n$.

Let $x_*=x_1\cdots x_D$ and $F$ be the functional extracting its coefficient in $S^D H_D$. Write $G$ for a variable ground functional. Set just the following coordinates to zero.
$$
             [(x_*/x_i) Z_j],\qquad [x_* x_i X_l],\qquad
                                [x_* Z_j X_l].                       \tag{7}
$$
Let $U_D$ be the span of all other nonground brackets and put
$$
 \mathcal V_{D,k}
    =\left[S^k U_D\otimes\mathbf S_\delta H_D\right]_{\sigma,\theta},
           \qquad \mathcal V_D=\bigoplus_{0\le k\le w}\mathcal V_{D,k} .
$$
Here the subscript denotes joint highest vectors. The letter $S$ alone denotes the source multiplicity, and superscripts on vector spaces in the form $S^k U$ denote symmetric powers. These spaces carry the action of $K_D$, generated by core permutations and determinant-one diagonal unitary matrices. Every monomial in $\mathcal V_{D,k}$ has combined core degree $D(k+p)$.

We record the [normalization argument](../rectangle-window/Comparison.md#9-normalization-with-a-degree-bound). On the dual space the three families of exponentials of (6) can be applied in the indicated order, since the only nonzero brackets between the families are central and belong to the third. The first two translate their respective blocks in (7) with matrices
$$
         \big(G(x_j x_*/x_i)\big)_{ij},\qquad
         \big(G(\partial_{x_j}(x_*x_i))\big)_{ij}.
$$
They have values $I,2I$ at $F$ and each leaves the other block fixed. The final translation clears the third block with scalar $G(x_*)$. Write $\Delta$ for the product of these two determinants and the scalar, normalized to one at $F$. Use the same ground factors also for absent alphabets. The ordered parameters are unique for $\Delta\ne0$, so the normalized point is constant on each orbit. The first two denominators divide their respective determinants. In the third block at most one of each preceding parameter can occur in a term, so its parameter denominator divides $\Delta$. All parameters have site degree zero.

Two consequences will be used.

* With $G$ variable, restriction to (7) is injective on the kernel by density. On the source, after expanding in ground monomials, the coefficients with $k$ nonground sites thus belong to $\mathcal V_{s,k}$. If $s=2$, it suffices to set $G=F$ on the determinant type. On the fiber at $F$ the translations recover all points from (7). The orbit of this nonsingular binary quadratic is open dense, so by core equivariance vanishing over the entire fiber implies vanishing everywhere. This restriction lands in $\mathcal V_2^{K_2}$ since $c$ is even.
* A polynomial in $\mathcal V_{D,k}$ pulls back by normalization to a rational expression in the kernel. A bracket of bidegree $(u,t)$ uses at most $u+t$ parameters per term. Multiplication by $\Delta^w[x_*]^{w-k}$ gives a polynomial of site degree $(2D+2)w$ agreeing with the input on (7) at $G=F$. This preserves the tail highest conditions since normalization uses the same matrices for every letter and is equivariant in the two alphabets.

## 3. Normal coordinates from the Hessian

Use $D\ge3$ and identify the ground functional with the form
$$
             P_G(z)=G\!\left((\textstyle\sum_i z_i x_i)^D\right)/D! .
$$
Thus $P_F=z_1\cdots z_D=P_0$. The independent products of $D$ linear forms are the orbit of $F$. Infinitesimal linear substitutions give its tangent monomials at $F$, with exponent vectors $\mathbf 1$ and $\mathbf 1+\epsilon_i-\epsilon_j$ for $i\ne j$. Write $\mathcal A_D$ for the other degree-$D$ exponent vectors, equivalently those having at least two zero entries. Let $N_D$ be the space of linear functions $Y_\alpha(G')=G'(x^\alpha)$ for $\alpha\in\mathcal A_D$. These functions kill the tangent space. They transform under $K_D$ by permuting subscripts and by the weights $\alpha$. In particular
$$
                        \dim N_D=g_D-1-D(D-1).
$$

**Lemma 3.** For every $\alpha\in\mathcal A_D$ there is a homogeneous polynomial $Q_\alpha$ in the ground brackets of site degree $2D-2$, vanishing on the whole product locus, such that
$$
                      Q_\alpha(F+tG')=tY_\alpha(G')+O(t^2).          \tag{8}
$$

**Proof.** Put $A(P)=\det(\partial_i\partial_jP)$, $B(P)=P^{D-2}$ and $\kappa=(-1)^{D-1}(D-1)$. For $P_0$ the Hessian matrix is $P_0 L(J-I)L$, with $L=\operatorname{diag}(1/z_i)$ and $J$ the all-ones matrix. Thus $A(P_0)=\kappa B(P_0)$. For $P(z)=P_0(Cz)$ the chain rule gives $A(P)=\kappa\det(C)^2B(P)$, including singular matrices by polynomiality.

For $\nu=(D-2)\mathbf1$ and $\mu=(D-3)\mathbf1+\alpha$ consider
$$
          A(P_G)_\mu B(P_G)_\nu-A(P_G)_\nu B(P_G)_\mu ,
$$
using subscripts for monomial coefficients. This vanishes on products. At $F$, $B_\nu=1$, $A_\nu=\kappa$, $B_\mu=A_\mu=0$. The derivative is the coefficient at $\mu$ of the variation of $A-\kappa B$.

For a perturbation $z^\beta$ of degree $D$, use $(J-I)^{-1}=J/(D-1)-I$ in the derivative of the determinant. The Hessian contribution is
$$
 \kappa P_0^{D-3}
     \left(\frac{\sum_{i,j}z_i z_j\partial_i\partial_j}{D-1}
                         -\sum_i z_i^2\partial_i^2\right)z^\beta
   =\kappa\left(D-\sum_i\beta_i(\beta_i-1)\right)P_0^{D-3}z^\beta .
$$
Subtracting $\kappa$ times the derivative of $B$ replaces $D$ in the parentheses by $2$. Only $\beta=\alpha$ contributes to $\mu$. The resulting scalar $\kappa(2-\sum_i\alpha_i(\alpha_i-1))$ is nonzero, since restoring at least two missing entries requires at least two units above one in other entries. Multiply the displayed minor by $\alpha!$ divided by this scalar to account for the normalization of $P_G$. This proves (8). $\square$

## 4. Realizing prescribed leading derivatives

The next statement uses either side of the comparison. Let $L\ge0$ and set
$$
 B_0=(2D+2)w+(2D-2)L,\qquad m_0=B_0+p,\qquad n_1=n-B_0 .
$$

**Lemma 4.** If
$$
                      Dm_0\le c,\qquad n_1\ge D(D-1),                \tag{9}
$$
the corresponding multiplicity is at least
$$
         \sum_{\ell=0}^L\dim\left(S^\ell N_D\otimes
                                           \mathcal V_D\right)^{K_D}. \tag{10}
$$
For $D=2$ we use this only with $L=0$ and take $N_2=0$.

**Proof.** Fix one order $\ell$ and a vector $f$ in the indicated invariant space. View the $Y_\alpha$ as variables in a Taylor expansion in the ground direction $G'$. Replace every such variable by $Q_\alpha$. On the remaining factors perform the polynomial normalization of Section 2. Pad by $[x_*]^{(2D-2)(L-\ell)}$. The resulting polynomial $P_f$ is in the kernel of (6) and has the correct tail highest types. Its site degree is $B_0$ and its combined core degree is $DB_0+e+v-h=Dm_0$. At $G=F+tG'$ with (7) zero the coefficient of $t^\ell$ is $f$. Moreover for every core transform $gP_f$ all lower coefficients vanish even without (7), since each of the $\ell$ ground factors from Lemma 3 vanishes at $F\cdot g$, where $(F\cdot g)(r)=F(gr)$.

We recall the exact [compact projection formula](../repeated-parts/Window.md#9-applying-the-width-estimate-for-odd-b). Write $\mathcal L=SU(D)\cap(\text{monomial matrices})$ and let $\chi$ be the permutation sign. There is a single polynomial $Q\in S^{n_1}(S^D H_D)$ such that for every coefficient function $u(g)$ of the combined action in degree $Dm_0$,
$$
        \int_{SU(D)} Q(F\cdot g)u(g)\,dg
             =\int_{\mathcal L}\chi(l)^{n_1}u(l)\,dl .              \tag{11}
$$
All measures are Haar probabilities. Here (9) implies every irreducible label $\gamma$ in this degree has first row at most $c$.

For clarity, average $u(lg)$ against $\chi(l)^{n_1}$ to get $u_{\mathcal L}$. Its complex conjugate on $SU(D)$ is represented by a polynomial of degree $Dn_1$ in $g$, since the dual twisted by $\det^c$ has nonnegative highest weight $(c-\gamma_D,\ldots,c-\gamma_1)$ of that size. Average on the left by determinant-one diagonal unitaries to get degree $n_1$ in each row. A row permutation corrected by a diagonal matrix of determinant its sign then shows that the polynomial can be symmetrized in the rows without changing the conjugate on $SU(D)$. Indeed both the correction and the character contribute the same sign to power $n_1$. By [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) this conjugate has the form $Q_u(F\cdot g)$, up to a scalar absorbed into $Q_u$, since $n_1\ge D(D-1)$. If the left side of (11) vanishes at $u$ for every multiplier, it vanishes for $Q_u$, giving $\|u_{\mathcal L}\|^2=0$ by orthogonal projection. Thus $u_{\mathcal L}(1)=0$. Finite-dimensional duality gives (11) with one multiplier for the whole coefficient space.

Multiply $P_f$ by $Q$ and average by $SU(D)$. Ground multiplication and averaging preserve the equations and tail types. The total core degree $Dc$ selects exactly $\det^c$. Take the coefficient of $t^\ell$ at $F+tG'$ with (7) zero. The vanishing at every $F\cdot g$ proved above means the multiplier enters only via $Q(F\cdot g)$. Thus each output coefficient has the form on the left of (11), with $u(g)$ given by a linear functional on $gP_f$.

For $l\in\mathcal L$, write $l=\zeta k$ with $\zeta^D=\chi(l)$ and $k\in K_D$. The latter fixes $F$ and preserves (7). Its action on the leading term is exactly the action on $f$, including the normal directions, so $u(l)=\chi(l)^{m_0}u(1)$. The right side of (11) returns $u(1)$ since $n_1+m_0=c$ is even. We recover $f$ as the leading term. In any dependence across orders, taking the least order present now gives a dependence at that order. This proves (10). $\square$

## 5. Encoding the source without losing permutation symmetry

On the target put $D=d,n=b,p=s$ in Lemma 4. Define $L_0=q$ if $s=2$. If $s\ge3$ put
$$
   K=g_d-1-d^2-d
$$
and take any integer $R\ge0$ satisfying
$$
       \binom{K+R}{K}\ \ge\ \binom{a+g_s-1}{g_s-1}.
       \qquad\text{Set}\qquad L_0=d(w+2R+2d^2).                     \tag{12}
$$

**Proposition 5.** For any integer $j\ge0$, if (9) holds on the target with $L=L_0+dj$, then
$$
                                  T\ge(j+1)S .                       \tag{13}
$$

**Proof.** The hypotheses imply $sd+w<c$ as required in Section 2. In both cases embed nonground brackets from $U_s$ by multiplying their core parts inside the brackets by $x_{s+1}\cdots x_d$. This is injective and lands in $U_d$. Indeed a selected bracket for an old index could only arise from the corresponding selected source bracket. A new letter has exponent one, excluding the first two selections with that index, and the third selection also has a selected preimage. Use the inclusion $\mathbf S_\delta H_s\to\mathbf S_\delta H_d$ on the auxiliary factor. This respects the two tail actions. For a vector of degree $k$ in nonground brackets the combined degree after insertion is $d(k+s)$ by (5).

**Two short rows.** Use the injection of the source into $\mathcal V_2^{K_2}$ from Section 2. Before insertion each of the old letters has weight $k+d$ on the part with $k$ nonground sites. After insertion each new letter has weight $k$. Multiply by
$$
                          \prod_{i=3}^d Y_{d\epsilon_i}.
$$
All these variables are available since $d\ge3$. The weight becomes constant, so we have invariance under the determinant-one diagonal torus. Average over the $d$ core permutations. In the component of this specific monomial in the normal variables only the permutations preserving the set of new indices contribute. They act trivially on the embedded vector by the old swap symmetry and symmetry in the new letters. Extracting the component therefore recovers a nonzero scalar multiple of the entire input.

**Three or more short rows.** Here $d\ge4$. Retain the ground variables of the source and expand at (7) in their monomials. At $k$ nonground sites there are at most $\binom{a+g_s-1}{g_s-1}$ choices of ground monomial, since its degree is $a-k$. The coefficient of each such monomial has a specified core weight. In fact the entire restricted vector has weight $(c^s)$ by diagonal invariance up to $\det^c$, and the ground monomial has a known weight. After insertion let $\eta$ denote the weight of the coefficient, including the auxiliary factor. Thus
$$
                    |\eta|=d(k+s),\qquad
                         \max_i\eta_i\le s(k+d).
$$
The latter follows because the old letters share degree $s(k+d)$ and the new letters have degree $k$ each.

Reserve the following $2d$ normal variables, with cyclic indices.
$$
                 P_i=Y_{d\epsilon_i},\qquad
                 T_i=Y_{(d-1)\epsilon_i+\epsilon_{i+1}} .
$$
Both kinds are normal and all are distinct. There are $K$ other normal variables. For each $k$ choose an injection from the source ground monomials into monomials $A$ of degree at most $R$ in these $K$ variables, using (12). Multiply the inserted coefficient by its assigned $A$. Write $\eta'$ for the resulting weight. Its sum is divisible by $d$ and each component is at most $s(k+d)+dR$.

Choose integers $t_i$ satisfying
$$
             t_i\equiv\eta'_i+t_{i-1}\pmod d,\qquad
                     R+(i-1)d<t_i\le R+id .
$$
The cyclic congruences are consistent by the divisibility just noted. Fix the residue of $t_d$ to be zero and solve successively. Take $\Lambda$ to be the least multiple of $d$ at least $s(k+d)+2dR+d^3$. Put
$$
        p_i=\frac{\Lambda-\eta'_i-(d-1)t_i-t_{i-1}}d .
$$
These are integers by the congruences and nonnegative since $t_i\le R+d^2$. The full normal monomial
$$
                             A\prod_i T_i^{t_i}P_i^{p_i}            \tag{14}
$$
balances the inserted coefficient to weight $(\Lambda^d)$. Its order is $\Lambda-k-s$ by total degree. This is at most $L_0$ since $s\le d-1$ and $\Lambda<s(k+d)+2dR+d^3+d$.

Average over all core permutations. Among variables indexed by permutations of $(d-1,1,0,\ldots,0)$, precisely the $T_i$ have exponents greater than $R$. Their respective intervals determine $i$. Consequently a permutation carrying one monomial of form (14) to another must fix every $i$, by the position of the entry $d-1$. Thus extracting the monomials of form (14) recovers all inserted coefficients up to the factor $1/d!$. Their number $k$ of nonground sites is visible separately and $A$ determines the original ground monomial at that $k$. This proves injectivity.

**Multiple copies.** In either construction we may multiply before averaging by
$$
                       (P_1\cdots P_d)^r,\qquad 0\le r\le j,
$$
where $P_i=Y_{d\epsilon_i}$ also for $s=2$. This preserves the torus and permutation symmetries, and adds $dr$ to the order. For $s=2$ the different copies have different orders $q+dr$. Otherwise the intervals for $t_i$ and the identification by $A,k$ remain intact, and the original $p_i$ are determined from $A,k$ and the source ground weight. Thus $r$ is also recovered. This proves joint injectivity into the sum (10), and Lemma 4 gives (13). $\square$

## 6. Estimates

For $s=2$ take $j=0$. Then $B_0=(2d+2)w+(2d-2)(d-2)$, and $d(B_0+2)\le c$ is (1). This implies the second part of (9), since $B_0+2\ge d$ and $b-B_0=c-(B_0+2)$. More generally this implication works whenever $B_0+s\ge d$, which holds for all uses of Proposition 5.

For (2) we show that when $s\ge3$ one can take $R\le b/(32d^3)$ in (12).

* For $s=3$ we have $g_s=10$ and $K\ge14$. Take $R=\lceil14 b^{2/3}\rceil$. Then $\binom{K+R}K\ge(R/14)^{14}\ge b^9$. The right side of (12) is at most $(a+1)^9\le b^9$ by recording the first nine multiplicities. The claimed bound on $R$ follows from $b^{1/3}\ge500d^3$.
* If $s\ge4$, then $K\ge2g_s$. Indeed $g_{i+1}/g_i=4-2/(i+1)$, so $g_i-1-i^2-i$ is increasing for $i\ge4$. At $d=s+1$ it suffices that $(2-2/(s+1))g_s\ge 1+(s+1)^2+(s+1)$, true at $s=4$ and preserved by the ratio. Take $R=\lceil5\sqrt{bg_s}\rceil$. Then
$$
   \binom{K+R}{K}\ge (R/(2g_s))^{2g_s}
        \ge (25b/(4g_s))^{g_s}
        \ge \binom{b+g_s}{g_s}\ge\binom{a+g_s-1}{g_s-1}.
$$
Here $\binom{b+g_s}{g_s}\le(2\exp(1)b/g_s)^{g_s}$ since $g_s\le b$. Also $b\ge(200d^3)^2g_s$ gives the stated limit on $R$, including rounding.

Use $R=0$ for the following estimate when $s=2$. Then $L_0\le d(w+2R+2d^2)$ in every case. Put $j=\lfloor b/(16d^3)\rfloor$. We have
$$
   d(B_0+s)\le (2d^3+2d)w+4d^3R+4d^5+d^2+2d^3j < b .
$$
Indeed the term in $w$ is at most $5b/9$, the terms in $R,j$ at most $b/8$ each, and $4d^5+d^2<b/32$. This proves Theorem 1 by Proposition 5.

For Corollary 2, $s\le y$ and $w<b$. The moved boxes satisfy
$$
            M=\sum_i(\lambda_i-b)_+=\sum_{i=1}^a(b-\lambda_i)_+
                       \le sb+w .
$$
Indeed the bottom $s$ rows contribute at most $sb$ to the deficits and the other deficits are bounded by $w$. By [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) we may take $a>\sqrt b$.

If $q\ge2\exp(280)y$ use [the order bounds](../orbit-orders/Orders.md#1-two-bounds). For $q\ge b/4$, $q(ab-M)\ge b^2(a-s-1)/4>\exp(280)b^2y^2$. For $q<b/4$, summing the deficits of at least $b/4$ rows gives $\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge b-4(s+1)\ge b/2$. Either test proves $S\le T$.

If $q<2\exp(280)y$, then $d\le3\exp(280)y$. Now (4) gives (2). In fact $(500d^3)^3\le b$ at $y=3000$ using this upper bound on $d$, and $y^9\exp(-y)$ decreases thereafter. For the other two bounds use $g_s\le4^s$, $200^2\cdot3^6<\exp(20)$ and $4\cdot3^3<\exp(5)$. This proves Corollary 2. $\square$

## 7. Positive sources at distance sb

Let $s,d$ satisfy (2) as far as the size of $b$ is concerned, with $sd$ even and $c$ even. Put $r=\lfloor b/(32d^3)\rfloor$ and $l=r+sd/2$. Take
$$
               \lambda=\big((c+2)^l,c^{a-s-r-l},(c-2)^r,0^s\big) .
$$
The size is $(a-s)c+2(l-r)=ab$. The multiplicities of the displayed parts are nonnegative since $a-s=b-d$ and $2r+sd/2\le b-d$. All of the first $a-s$ rows have length at least $b$, so precisely $M=sb$ boxes move. Here $\sigma=(2^r)$, $\theta=(2^l)$, $w=4r+sd\le b/(4d^3)$ and $\delta=0$.

In the source slice on $l$ labelled sites take the square of the determinant of $X$ on all $l$ sites and the square of the determinant of $Z$ on the first $r$. Insert core monomial $x_*$ in each of the first $r$ sites, and $x_*$ times a quadratic monomial on each of the others. To choose the latter, list $d$ copies of each of the $s$ core letters and pair them arbitrarily. This uses $sd/2$ sites. The bidegrees are $(2,2)$ and $(0,2)$, so none is selected in (7). Both tail weights are highest by the determinant construction. The core weight is balanced since each core letter occurs $l+d$ times.

Multiply the brackets, and average over the core permutations. This polynomial is nonzero. In labelled tensor coordinates the two squared determinants are invariant under permutations within the two sets of sites. Symmetrizing there only averages the assigned core monomials, with nonnegative coefficients and at least one nonzero term. Multiplication into the two symmetric bracket powers identifies this invariant tensor space with its image. The core permutation average likewise has nonnegative coefficients in the core factors and leaves the tail determinants unchanged.

We have thus exhibited a nonzero element of $\mathcal V_s^{K_s}$. Use Lemma 4 on the source at $L=0$. Its inequalities follow from
$$
           s((2s+2)w+d)\le (2d^2+2d)w+d^2 < b,
                \qquad a-(2s+2)w\ge s(s-1)
$$
by (2). Hence $S>0$. At fixed $s,q$ the two sets of modified long rows can each grow linearly with $b$. Taking even $s$ growing slowly, even $b$ and $q=1$ also gives $M/b\to\infty$. The argument leaves the unrestricted ordinary conjecture open.
