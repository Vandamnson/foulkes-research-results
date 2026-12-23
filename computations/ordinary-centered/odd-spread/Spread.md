# A width bound for lifting at odd Foulkes degrees

Research draft of 23 December 2026. We work in characteristic zero. This argument and the earlier project drafts used here await independent review.

## 1. Statement

Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ for $\lambda\vdash ab$. We may suppose $\ell(\lambda)\le a$ by Pieri and pad with zeros. Suppose $2\le a<b$ and $b$ is odd. Put
$$
 q=b-a,\quad d=q+1,\quad c=b+1,\quad e=\lambda_a .
$$
Delete the bottom row and record the positive deficits and excesses relative to $c$ in decreasing order,
$$
 \sigma=(c-\lambda_{a-1},\ldots,c-\lambda_1)_+,\qquad
 \theta=(\lambda_1-c,\ldots,\lambda_{a-1}-c)_+ .
$$
Let
$$
 h=|\sigma|,\qquad v=|\theta|,\qquad w=h+v,\qquad
                         L=\sigma_1+\theta_1 ,
$$
with empty first parts interpreted as zero. The size identity is $e+v-h=d$.

**Theorem 1.** With natural logarithms,
$$
       \boxed{\quad b\ge32(w+dL)+64d\log b+d(d-1)
                        \quad\Longrightarrow\quad S\le T .\quad}    \tag{1}
$$

The [preceding odd bound](../repeated-parts/Window.md#9-applying-the-width-estimate-for-odd-b) used $b\ge38dw+d(d-1)$. In (1) the factor $d$ multiplies the sum of the two largest deviations, while the total $w$ has an absolute coefficient. The proof has two steps. Inverting translation matrices costs one determinant per column of each tail diagram, by alternating the letters in that column. Then a single projection of the entire lift retains the injected subspace. Projecting the translation determinants individually before inversion could destroy the minor identities.

**Corollary 2.** Let $1\le a\le b$ and $b\ge\exp(30000)$. Let $M=\sum_i(\lambda_i-b)_+$ and suppose
$$
                             M\le(1+10^{-9})b .
$$
If $S>T$, then $b$ is odd, $2\le a<b$, and the following inequalities are necessary.
$$
 \begin{gathered}
       10^4\le q<2\exp(280)\log b,\qquad e<13q,\\
       (\lambda_1-b-1)_+ +(b+1-\lambda_{a-1})_+
                             >\frac{b}{64(q+1)}.                    \tag{2}
 \end{gathered}
$$
The numerical onset is extremely large. The assertion still leaves diagrams with a large first-row excess or a large penultimate-row deficit.

**Deduction.** For even $b$ use [the uniform even result](../colored-twos/Labels.md#1-a-fixed-fraction-of-a-second-row). Equality holds for $a=b$ or $a=1$. The [disjoint transfer argument](../disjoint-transfer/Surplus.md) gives the condition on $e$. For $0<q<10^4$ use [the earlier finite bound](../repeated-parts/Window.md#1-a-linear-increment-at-fixed-gap) with $K=\lfloor10^{-9}b\rfloor$. Its odd threshold is at most $38d(6K+43q+4)+d(d-1)<b$. For $q\ge2\exp(280)\log b$ use the argument of the even corollary for large gaps, which uses only $M\le2b$. For $a\le\sqrt b$ apply quadratic stabilization. Otherwise use [the two order bounds](../orbit-orders/Orders.md#1-two-bounds) with $ab-M\ge(a-2)b$ for $q\ge b/4$, and $\min(b,\lambda_{\lfloor b/2\rfloor+1})\ge b-8$ for smaller gaps.

For $S>0$ the [exterior count](../rectangle-window/Comparison.md#8-odd-width-and-a-change-of-reference) gives $w\le6K+43q+4$. Indeed at reference $b$ an alternating monomial uses at most one empty site, at least $2a-2-M$ degree-one sites, and at most $M-b+e$ of these can use any deficit letter beyond the first. All remaining degree-one sites need different excess letters. Thus $v\le3K+15q+2$ and $w=2v+e-d$ gives the stated estimate. In the remaining gap range, writing $y=\log b$, we have $d\le3\exp(280)y$ and $32w+64dy+d(d-1)< b/2$ for $y\ge30000$ by direct substitution. If $L\le b/(64d)$, (1) now gives the comparison. $\square$

## 2. The slice at reference b plus one

We recall the [mixed model and odd-width injection](../repeated-parts/Window.md#9-applying-the-width-estimate-for-odd-b). At reference $c$ both problems use symmetric sites. The positive letters are core letters $x$ of dimension $D$ followed by $Z$ of type $\sigma$. The negative letters are $X$ of type $\theta$. The source has $D=1$ and $a$ sites. The target has $D=d$ and $b$ sites. Modes are generators
$$
       [p(x)Z^\eta X^\nu],\qquad
       s=|\eta|,\quad t=|\nu|,\quad\deg p=D+t-s
$$
in a polynomial algebra, with brackets linear in their contents. The ground modes have $(s,t)=(0,0)$. A product has site degree the number of brackets. Besides separate highest conditions, impose the common kernel of the derivations acting inside each bracket by
$$
       A_{ij}=x_i\partial_{Z_j},\qquad
       B_{il}=\partial_{x_i}\partial_{X_l},\qquad
       C_{jl}=\partial_{Z_j}\partial_{X_l}.                          \tag{3}
$$
Use all modes through $s\le\max(1,h)$ and $t\le\max(1,v)$. The source core weight is $c-e$. The target requires $(c^{d-1},c-e)$ in $H=\mathbb C^d$, equivalently $\det^c$ after tensoring with an auxiliary $S^eH$ untouched by (3). These are the mixed contraction and raising equations at the stated reference.

The source restricts injectively to ground value one with all modes of bidegrees
$$
                              (1,0),\ (0,1),\ (1,1)                   \tag{4}
$$
set to zero. Indeed the exponentials of the first two families translate the first two groups independently, then the third clears the last. Homogeneity restores the nonzero ground value. Modes left in a monomial other than ground number $k\le w$.

For each such monomial insert $x_2\cdots x_d$ into the core of each of its $k$ brackets. Tensor with $x_1^e$, apply $\prod_{i=2}^d x_i\partial_{x_1}$ in the combined core action and average over core permutations. Write $f_k$ for the linear output at each $k$. It has balanced core weight $((k+1)^d)$, since the starting weight is $(k+d,k,\ldots,k)$. This is injective on the source slice. All contributions on a monomial are nonnegative and at least one survives. Forgetting the core powers recovers the source monomial. The operation respects the $Z,X$ groups and introduces none of (4). Thus each $f_k$ is of the required two highest types.
## 3. One factor per column of a diagram

Let $x_*=x_1\cdots x_d$, $p_i=x_*/x_i$, $u_i=x_*x_i$, and let $F$ extract the coefficient of $x_*$. At a dual point with ground $G$, put
$$
        P=\det\big(G(x_jp_i)\big),\qquad
        Q=\det\big(G(\partial_j u_i)\big),\qquad R=G(x_*).
$$
At $F$ these are $1,2^d,1$. On $PQR\ne0$ use the ordered exponentials in (3) with parameters $a_{ij},b_{il},z_{jl}$ to set
$$
                      [p_i Z_j],\quad [u_i X_l],\quad [x_* Z_jX_l]   \tag{5}
$$
to zero, in that order. This is the [original normalization](../rectangle-window/Comparison.md#9-normalization-with-a-degree-bound). The first two linear systems are independent with the displayed coefficient matrices. The central parameters are determined by the remaining values divided by $-R$. The only nonzero brackets between the derivations up to order are $[B_{il},A_{i'j}]=\delta_{ii'}C_{jl}$. Thus every orbit has one normalized point wherever defined. The normalized point depends equivariantly on $Z,X$ and rationally with parameters of site degree zero.

**Lemma 3.** If $f$ has highest types $\sigma,\theta$ in the two tails, the pullback of $f$ under normalization is polynomial after multiplication by
$$
                              P^{\sigma_1}Q^{\theta_1}R^w .          \tag{6}
$$

**Proof.** Regard $a,b$ as matrices with columns indexed by the corresponding tail letters. Every minor of the graph matrix $\binom{I}{a}$ has denominator dividing $P$. Expand along identity rows to reduce to an ordinary minor of $a$. Since $a$ is an inverse matrix times a matrix of polynomial entries, this follows by Cauchy–Binet and the complementary-minor formula for an inverse. Equivalently, complete the selected right sides to a square system with the unaltered columns and use Cramer's rule once for the entire minor. The same holds for $\binom{I}{b}$ and $Q$.

We explain why the graph matrices also control the central step. Before the division by $-R$, the translated coordinate $[x_* Z_jX_l]$ has form
$$
             T_{jl}+\sum_i U_{il}a_{ij}+\sum_i V_{ji}b_{il}
                      +\sum_{i,i'}W_{ii'}a_{ij}b_{i'l}.             \tag{7}
$$
Here the coefficients are unnormalized mode coordinates or their linear combinations. Indeed, there is at most one operation on either letter. Accordingly $z_{jl}$ is a bilinear form on column $j$ of the first graph matrix and column $l$ of the second, with only $R$ in the explicit denominator.

Lift the tail variables to ordered tensor positions, symmetrizing inside brackets and among equal bracket types by the characteristic-zero section. This respects both letter groups. The highest tensor of type $\sigma$ is a linear combination of permutations of products of wedges of heights $\sigma'_j$, by tensor Schur–Weyl duality. The analogous assertion holds for $\theta$. These expansions can be used simultaneously since they act in separate alphabets.

In a term of the exponential expansion each original tail occurrence is either retained, used by its first translation, or paired with an opposite occurrence by the central translation. For a fixed choice of positions and pairs, the dependence on each original $Z$ letter factors linearly through its graph column. This is the identity part for a retained occurrence, the $a$ part for the first translation and (7) for a paired occurrence. The same holds for $X$. This description is multilinear on ordered tensor positions, including the sums over positions that give the derivative coefficients for repeated letters. Thus one first applies the two tensor powers of the graph matrices and then a linear map with coefficients having only powers of $R$ in their denominators. At most $\min(h,v)\le w$ pairings occur. On a wedge the tensor power uses minors, so each column of $\sigma$ contributes at most one $P$ denominator and each column of $\theta$ at most one $Q$ denominator. This proves (6). $\square$

Use (6) on $f_k$, multiplying by $R^{w-k}$ as well. Normalize by the constant $Q(F)^{\theta_1}$. This gives a polynomial lift of site degree
$$
                   b_0=dL+2w,\qquad m_0=b_0+1 .
$$
Its combined core degree is $dm_0$ by $e+v-h=d$. It is killed by (3) since it is invariant on the dense open set, and the tail highest types are preserved. Set *all* of (4) to zero while keeping the ground variable. Normalization is the identity there and the lift restricts to
$$
                P^{\sigma_1}(Q/2^d)^{\theta_1}R^{2w-k}\, f_k .       \tag{8}
$$

## 4. Projecting the product after normalization

Use the standard unitary inner products on symmetric powers, scaled to give monomials squared norm the product of exponent factorials. Write $\Pi$ for projection onto the sum of core types of first row at most $c$. This projection is natural under equivariant linear maps since it selects whole isotypic components. We will show that applying $\Pi$ to the polynomial lift and evaluating at $F$ with (4) zero is injective on the $f_k$.

Let $r=\sigma_1$, $s=\theta_1$ and take the following unit vector $\xi$,
$$
 \begin{aligned}
 \xi\ \in\ E={}&
  \big(\textstyle\bigwedge^d S^{d-1}H\otimes\det H\big)^{\otimes r}
    \otimes
  \big(\textstyle\bigwedge^d S^{d+1}H\otimes\det H^*\big)^{\otimes s}
    \otimes (S^dH)^{\otimes(2w-k)} .
 \end{aligned}
$$
Use respectively the normalized wedges of the $p_i$, the normalized wedges of the $u_i$, and copies of $x_*$. The determinant factors use the ordered coordinate basis and its dual.

There is an equivariant linear map $\Phi:E\to S^{b_0-k}(S^dH)$ that sends $\xi$ to the ground factor in (8) and satisfies
$$
                             (\Phi v)(F)=\langle v,\xi\rangle .       \tag{9}
$$
Indeed evaluate the first wedges by the determinant of multiplication by the $d$ basis letters followed by $G$, and the second by the determinant of differentiating in the $d$ basis directions followed by $G$. These operations use the indicated determinant twists. Use $G$ on the remaining factors and multiply. At $G=F$ each determinant extracts exactly the indicated wedge coefficient, since the individual functionals extract $p_i$ or $u_i$ up to constants. Rescale once to take value one on $\xi$. We use the inner product linear in its first argument.

Setting (4) to zero commutes with the core group. Consequently the projected lift restricted to (4) zero is $(\Phi\otimes I)\Pi(\xi\otimes f_k)$. After setting the ground to $F$, call this $U_k f_k$. Formula (9) gives the identity
$$
             \langle U_k f_k,f_k\rangle
                         =\|\Pi(\xi\otimes f_k)\|^2 .                \tag{10}
$$
Thus we only need to exclude vectors of this form supported entirely on widths above $c$. This step allows the use of the actual determinants in Section 3, with no restriction on the widths of those determinants separately.

## 5. Controlling the first row on the injected space

Let $J$ count first-letter degree in the core, and set $t=6/5$. On a determinant twist of exponent $l$, $t^J$ multiplies by $t^l$. We bound
$$
                   \langle g(\xi\otimes f_k),t^Jg(\xi\otimes f_k)\rangle
$$
for unitary $g$. A normalized monomial $x^\alpha/\sqrt{\alpha!}$ has corresponding moment at most
$$
                        (5/3)\,2^{\sum_i(\alpha_i-2)_+}.              \tag{11}
$$
In fact in [the derivative estimate](../repeated-parts/Window.md#8-a-first-row-estimate-in-exterior-powers) use $\binom{\alpha_i}{j}\le 2^j 2^{(\alpha_i-2)_+}$, which follows from Pascal's formula starting at $\alpha_i\le2$. The $j$th binomial moment is then at most $2^j$ times the overflow factor in (11). Sum with weights $(t-1)^j$.

The wedges in $\xi$ use only exponents at most two. The exterior moment is a Gram determinant, bounded by the product of the individual moments. Including twists gives
$$
                \langle g\xi,t^Jg\xi\rangle
                     \le t^{r-s}(5/3)^{dL+2w-k}.                  \tag{12}
$$


For $f_k$ embed the symmetric brackets isometrically into ordered tensors. Fix the ordered list of tail monomials, an orthogonal decomposition respected by the core group. Before transferring the $d-1$ letters of Section 2, that list determines every core monomial. Each transfer can hit any of $k+1$ factors including the auxiliary one. Thus at most $d!(k+1)^{d-1}$ different monomial tensors occur for this list, including the permutation average. Every letter except the original $x_1$ has exponent at most two in each factor before the final permutation. The overflow in $x_1$ is at most $v+e=h+d\le w+d$, because it starts at $1+t_i-s_i$ in a bracket of bidegree $(s_i,t_i)$ and at $e$ in the auxiliary factor, and only decreases. Permutations preserve the total overflow. Apply Cauchy–Schwarz to the images of these orthogonal monomial tensors under $t^{J/2}g$ and sum over the tail lists. This yields
$$
        \langle gf_k,t^J gf_k\rangle
           \le d!(k+1)^{d-1}(5/3)^{k+1}2^{w+d}\|f_k\|^2 .             \tag{13}
$$
In particular the estimates hold on arbitrary linear combinations of the injected inputs.


**Comparison of moments.** By (12) and (13), for a nonzero $f_k$ the logarithm of the ratio of the joint moment to $\|f_k\|^2$ is at most
$$
 \begin{aligned}
 &(r-s)\log t+(dL+2w+1)\log(5/3)+(w+d)\log2\\
 &\hspace{30mm}+\log(d!)+(d-1)\log(k+1)
                \le 2(w+dL)+4d\log b .
 \end{aligned}                                                       \tag{14}
$$
Here $d\ge2$, $k+1\le b$ and $b\ge3$.

The space before applying $\Phi$ may have rational types due to the dual determinant. Twist temporarily by $\det^s$ to make it polynomial. A type $\gamma$ before twisting has total size $dm_0$, last part at least $-s$, and first part $D$ with $D+s\le d(m_0+s)\le2db$ by (1). Averaging over the unitary group, the normalized trace of $t^J$ on this type is at least
$$
                    t^D\binom{D+s+d-1}{d-1}^{-1}.
$$
Indeed the proportion of maximal first-letter degree is unchanged by twisting. Branching and the Weyl dimension formula give the bound on this proportion at first part $D+s$ in the polynomial type. For $D>c$ the logarithm of the normalized trace is therefore at least
$$
                       b/6-3d\log b > 2(w+dL)+4d\log b ,
$$
using $\log(6/5)>1/6$, $2db+d\le b^3$ and (1). This contradicts (14) if all types in $\xi\otimes f_k$ have $D>c$. Formula (10) proves the required injectivity.

## 6. Returning to the target

The projection of the polynomial lift preserves the kernel of (3), since the system is stable under the core group. It commutes with the tail groups. Sum the projected lifts over $k$ to obtain $P_0$. The restrictions in (10) for distinct $k$ remain separate since their numbers of nonground sites differ. In particular restriction to $G=F$ with (4) zero is injective on the constructed space.

Put $n=b-b_0$. By (1) we have $n\ge d(d-1)$ and $n+m_0=c$ is even. Use the [compact projection formula](../repeated-parts/Window.md#9-applying-the-width-estimate-for-odd-b) with these parameters. There is a single ground multiplier $Q_0$ of degree $n$ for which
$$
       \int_{SU(d)}Q_0(F\cdot g)f(g)\,dg
                     =\int_{\mathcal L}\chi(l)^n f(l)\,dl
$$
for all matrix coefficients of the polynomial types of size $dm_0$ and first row at most $c$. Here $F\cdot g$ acts by $p\mapsto F(gp)$, $\mathcal L$ denotes the determinant-one unitary monomial matrices, and $\chi$ the permutation sign. The cited formula uses [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) to represent the symmetric polynomials of degree $n$ in each row by ground multipliers.

Multiply $P_0$ by $Q_0$ and take the $SU(d)$ average. This preserves (3) and selects $\det^c$ by total degree. On the slice $G=F$ with (4) zero the functions $f(g)$ obtained by evaluating coefficients of $gP_0$ satisfy $f(l)=\chi(l)^{m_0}f(1)$. To see this, permutation matrices and determinant-one diagonal matrices fix $F$. They also fix the ground factor in (8) and $f_k$. Indeed permutations permute the two indices of each determinant simultaneously, and the diagonal weights within the determinants balance. The projection commutes with both groups. Each $l$ is a product of such matrices and a scalar whose $d$th power is $\chi(l)$. The asserted factor follows. The integral thus returns $f(1)$ because $n+m_0$ is even.

Consequently the average recovers all the injective restrictions from (10). Removing the auxiliary factor by the determinant identity of Section 2 gives $S\le T$. $\square$

## 7. A positive family with a growing gap

Let $q$ tend to infinity through odd integers, take $b=2^q+1$, $a=b-q$, $d=q+1$ and $s=\lfloor b/160\rfloor$. Generalizing the [earlier adjacent family](../rectangle-window/Comparison.md#13-two-families-with-positive-source), set
$$
   \lambda=\big((b+3)^{s+d/2},(b+1)^{a-1-2s-d/2},(b-1)^s,0\big).
$$
The tail diagrams are $\sigma=(2^s)$ and $\theta=(2^{s+d/2})$. Thus $w=4s+d$, $L=4$, $M=b+s$. The right side of the threshold in (1) divided by $b$ tends to $4/5$, while $38dw/b$ tends to infinity. Theorem 1 applies directly, even though this family eventually exceeds the allowance on $M$ in Corollary 2. This compares the two sufficient conditions only.

For positivity use the source slice of Section 2. Take a squared $Z$ determinant on $s$ sites and a squared $X$ determinant on those and $d/2$ further sites. Put one core letter on each of the first sites and three on each further site. The result is symmetric separately on the two sets, hence gives a nonzero highest polynomial in free modes of bidegrees $(2,2)$ and $(0,2)$. For the one-dimensional core the normalization of Section 3 has $P,Q,R$ all constant multiples of the one ground coordinate. At most $3w$ ground powers clear the parameters even by the direct per-letter count. Since $s+d/2+3w\le a$ eventually, pad by ground to degree $a$. The core weight is $a+v-h=c$ and the restriction recovers the nonzero input, proving $S>0$.

The argument leaves the large values of $L$ in (2) untreated. In particular it does not settle the unrestricted conjecture.
