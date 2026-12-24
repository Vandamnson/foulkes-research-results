# Two small diagrams and many column factors

Supporting argument for [the power-width comparison](Interval.md). This is a research draft awaiting independent review. We use the notation of that paper and prove the estimates for $B_F$ needed in its stationary calculation. The same estimates hold for the old shape and cap. All bounds are along the selected sequence.

## 1. Separation after transposition

Put $H_j(x)=\sum_{|u|\le j}x^u$ in the scalar letters and
$$
            L_\pm=\sum_I z_I H_{F-|I|\mp1}(x),\qquad
            K_0=A X\prod_{i=3}^t Y_i.
$$
At $p_0$ the singleton sums satisfy $L_\pm\sim K_0=a^{1+o(1)}$, by (12) in [the main paper](Interval.md#32-the-real-minimum). The finite caps remove a negligible relative tail since $\alpha a\to\infty$ and $\beta_i\gtrsim R^{-C}$ for $i\ge3$. Both sums remain within a small relative change on complex neighborhoods of radius $a^{-o(1)}$. We may shrink these neighborhoods by further factors $a^{-o(1)}$ when needed. This follows by the scalar geometric sums, the scale $s=a\alpha$ and $m=a^{o(1)}$ for the changes of the subset weights.

Apply the power-sum involution $p_l\mapsto(-1)^{l-1}p_l$ in each of $P,Q$ before specializing, and then divide the two alphabets by $L_+,L_-$, respectively. Thus the desired diagrams are now $\nu=\gamma'$ and $\mu=\xi'$ and the coefficient must be multiplied by $L_+^{|\nu|}L_-^{|\mu|}$. Use $P,Q$ also for the rescaled alphabets. For any list $C$ define
$$
               R_C(P)=\prod_{p\in P}\prod_{v\in C}(1-p/v).
$$
The original inverse column factors in (10) become $R_{C^+}(P)R_{C^-}(Q)$ with
$$
                 C_j^+=L_+ y_j,\qquad C_j^-=L_-/y_j .                        \tag{1}
$$
At $p_0$,
$$
              C_j^\pm\ge(1+\tau/2)h_*                                         \tag{2}
$$
for all large $a$. To see this, consider first $y_j<a^{-\delta/2}$. All subsets containing $j$ have fugacity at most $e^W y_j\le a^{-\delta/2+o(1)}$. The mean count on those subsets is bounded above by $(1+a^{-\delta/2+o(1)})$ times the first power sum of their site weights. Toggle $j$ off in each of them. The new scalar cap for the same sites is exactly $F-|I|-1$ for $I$ omitting $j$, the cap in $L_+$. Hence
$$
                  h_j\le (1+a^{-\delta/2+o(1)}) y_j L_+ .
$$
For $y_j>a^{\delta/2}$ instead toggle $j$ on in the subsets omitting it. This gives $n-h_j\le(1+a^{-\delta/2+o(1)})L_-/y_j$. For the other bounds use $L_\pm a^{-\delta/2}\gg h_*$. This proves (2) by (8) of the main paper. The direct toggles avoid a relative truncation error that could exceed the gap $\tau$.

We have $|\nu|+|\mu|=D\le U_*a^{o(1)}$, and by (9) there,
$$
   \ell(\nu),\ell(\mu)\le U_*a^{-3\epsilon},\qquad
                     \nu_1,\mu_1\le(1-\tau)h_* .                             \tag{3}
$$
The centers in (1) are bounded above by a fixed power of $a$. Throughout a suitably reduced complex neighborhood, (2) holds in modulus with $\tau/4$ in place of $\tau/2$. All these assertions persist at cap $F+e$ because the real singleton sums only increase, and also for subshapes. They place the two lists in the range of [Dual, Section 3](../short-suffix/Dual.md#3-uniform-relative-estimate) and [Content](../mixed-deletions/Content.md) with scale $U_*$ and exponent $\epsilon$.

## 2. The two-alphabet estimate

For a partition $\lambda$ define $d_\lambda=\dim[\lambda]/|\lambda|!$ using the symmetric group irreducible. Write
$$
 \mathcal P_{\nu,\mu}(Z)=
 \frac{[s_\nu(P)s_\mu(Q)]\,e^{p_1(P)+p_1(Q)}Z}{d_\nu d_\mu},
 \quad r_\nu(C)=\prod_{i,j}(1-\nu_i/C_j).
$$
Use one subscript for one alphabet. The coefficient norm at $u$ sums absolute power-sum coefficients, weighted by $u$ to the combined degree.

**Lemma 1.** Assume (1)–(3) with the modulus bounds above. Suppose $G=\sum_{l\ge2}G_l$ in both alphabets has combined homogeneous degree $l$ terms satisfying
$$
                  \|G_l\|_1\le K^l a^{1-l},\qquad K=a^{o(1)}.
$$
Then for some fixed $\epsilon'>0$, uniformly also on subshapes,
$$
 \mathcal P_{\nu,\mu}(R_{C^+}R_{C^-} e^G)
          =r_\nu(C^+)r_\mu(C^-)\,
                          \mathcal P_{\nu,\mu}(e^G)(1+O(a^{-\epsilon'})).       \tag{4}
$$
The last site scalar has an analytic log of size $O(D^2 K^2/a)$, with variation on removing one box $O(D K^2/a)$, enlarging $K$ by an absolute factor if needed. The estimate (4) persists, with a possibly smaller exponent, on multiplying inside the left side by $Z$ with $\|Z-1\|_{4D}\le a^{-\epsilon}$.

**Proof.** We detail the extension of [Factorization](../mixed-deletions/Factorization.md) to avoid imposing independence on the two site alphabets. Use two disjoint sets of labels with sizes $|\nu|,|\mu|$, and let $A_0$ be their union. For $B\subseteq A_0$, denote its two parts by $B_+,B_-$. The map $\mathcal L_B$ takes combined bidegree $(|B_+|,|B_-|)$ to the product group algebra by sending each pair of power sums to the two uniform class averages multiplied by $|B_+|!|B_-|!$. Extend by the identity elsewhere. Then
$$
       \mathcal L_B(F_1F_2)=\sum_{J\subseteq B}
                       \mathcal L_J(F_1)\mathcal L_{B\setminus J}(F_2).
$$
This follows separately in each color by the binomial factors. On a pair of types the scalar of $\mathcal L_B(e^{p_1(P)+p_1(Q)}Z)$ is the normalized coefficient. Put
$$
       W_J=\mathcal L_J(R_{C^+}R_{C^-}),\qquad
       J_B=\mathcal L_B(e^{p_1(P)+p_1(Q)+G}).
$$

The operator $J_B$ is a sum of products on disjoint subsets of size at least two. A particular block of size $l$ has coefficient norm bounded by $l!K^l a^{1-l}$, since the two factorials have product at most $l!$. Give it a multiplier $\prod_{i\text{ in block}}w_i$ to obtain $J_B(w)$. With $T=a^{\epsilon/4}$ and $|w_i|\le1+T$, insertion of one distinguished label gives a difference of its consecutive ratio from the identity of norm at most
$$
      \sum_{l=2}^{D}\binom{D-1}{l-1}l!((1+T)K)^l a^{1-l}2^{l-1}
                   \lesssim (1+T)^2K^2D/a=o(1).
$$
Induct on $|B|$ from the empty set. Each removed label in the block apart from the distinguished one uses an earlier inverse ratio of norm at most two. At $w_i=1$ use the same calculation with $T=0$ and restrict to each one-box branch in the product representation. This gives the site log and its corner bound by summing the near-identity logs.

Set $J=J_{A_0}$ and define the ordered differences
$$
 \begin{aligned}
    K_H&=\sum_{E\subseteq H}(-1)^{|H|-|E|}J_{A_0\setminus E}J^{-1},\\
    \widehat R_H&=\sum_{D'\supseteq H}W_{D'} .
 \end{aligned}
$$
By changing the coordinates of $H$ one at a time and comparing through deletion, the norm of $J_{A_0}(1-w)J^{-1}$ for $|w_i|\le T$ on $H$ and zero elsewhere is at most $2^{|H|}$. The coefficient of $\prod_{i\in H}w_i$ is $K_H$ by multiaffinity. Hence $\|K_H\|\le(2/T)^{|H|}$. Boolean inversion gives
$$
      \mathcal L_{A_0}(e^{p_1(P)+p_1(Q)+G}R_{C^+}R_{C^-})J^{-1}
          =\sum_{D'} W_{D'}J_{A_0\setminus D'}J^{-1}
          =\sum_H\widehat R_H K_H .                                           \tag{5}
$$
All factors remain in this order.

In $[\nu]\otimes[\mu]$ the empty term is the product $P_*=\mathcal P_\nu(R_{C^+})\mathcal P_\mu(R_{C^-})$. For $1\le h=|H|\le a^\theta$, $\theta=\epsilon/1000$, use [Content (1)](../mixed-deletions/Content.md) on the two factors of $\widehat R_H$ separately. Indeed $\widehat R_H$ is a tensor product, since $W_{D'}$ is such a product and each sum over supersets splits. In each factor the sum over supersets is the alternating deletion difference there, using $\sum_{J\subseteq B} W_J$ for the two-color version. A zero-size side just contributes its scalar. The norm is therefore at most
$$
                        |P_*|(h a^{12\theta}/U_*)^h.
$$
The sum of norms after multiplication by $K_H$ is at most $|P_*|a^{-\epsilon/5}$ eventually, by $\binom{D}{h}\le(eD/h)^h$ and $D/U_*\le a^{o(1)}$.

For the remaining terms take normalized trace on the product irreducible. Replace the centers in $W_{D'}$ by their negative moduli, obtaining $W^+_{D'}$. By dual Cauchy the eigenvalues of this operator dominate the moduli of the original ones on each pair of restricted types. The absolute normalized trace of $W_{D'} K_H$ is bounded by $(2/T)^h$ times the normalized trace of $W^+_{D'}$, using orthogonal decomposition. Set $\omega=T^{-1/2}$. The sum of these bounds for $H\subseteq D'$ and $h>a^\theta$ gains at most $(2/(T\omega))^{a^\theta}(1+\omega)^{|D'|}$ as multiplier of that trace. Summing in $D'$ gives the first factor times the product of the two normalized root scalars with centers $-|C^\pm|/(1+\omega)$. By [Dual (4)](../short-suffix/Dual.md#3-uniform-relative-estimate) their product and $1/|P_*|$ are bounded by $\exp(a^{o(1)})$. This proves (4) by the same relative estimate for $P_*$, since the whole left side of (5) acts by a scalar.

Finally on deleting $j$ boxes in total, the normalized scalar on the left of (4) changes by a ratio of modulus at most $2\cdot 2^j$ eventually by (4), the site corner bound and [Dual (5)](../short-suffix/Dual.md#3-uniform-relative-estimate). Applying [the skew character estimate](../short-suffix/Extraction.md#1-relative-and-absolute-estimates) separately to the two colors bounds the relative perturbation by $2\|Z-1\|_{2D}$. This proves the lemma, including the empty-shape conventions. $\square$

## 3. Applying the estimate

After transposition and rescaling in Section 1 the site log has linear terms $p_1(P)+p_1(Q)$. Its remaining terms of degree $l\ge2$ have norm bounded by $K^l a^{1-l}$ with $K=a^{o(1)}$. Indeed a powered scalar sum at cycle length $s'\le l$ before normalization is bounded by
$$
            C^l A e^{(s'-1)W} X\prod_{i\ge3}Y_i .
$$
Sum absolute monomial weights at the real parts of the prices and use the maximum fugacity and geometric sums as in [G Section 4.1](../growing-interval/Interval.md#41-the-two-small-diagrams). The complete functions on powered letters have power-sum norm one. The involution only changes signs. The number of choices of the bidegree and cycle length is polynomial in $l$, absorbed by the constant to the $l$-th power. Normalize by the two singleton scales $a^{1+o(1)}$ and use $W=o(\log a)$.

The scalar roots after transposition are products of $(1+p/(L_+v))^{-1}$ and $(1+q'v/L_-)^{-1}$ for $v\in\mathcal T$. We have $1/|v|\le a^{\delta-4\epsilon+o(1)}$ by (7) in [the main paper](Interval.md#22-a-cutoff-between-the-leading-lengths) and the conditional bound $e^{\beta_i}\lesssim e^W\max(1,a/M_i')$. The first entry of the maximum covers $\beta_i\le W+1$. Above that threshold the conditional mean is $O(e^{W-\beta_i})$ by the geometric tail bound. Therefore the norm of their log at $4D$ is at most $a^{-4\epsilon+o(1)}$ by a geometric series. The contraction is preserved by the two involutions and becomes $\prod(1-pq'/(L_+L_-))$. Its log at $4D$ costs $O(D^2/|L_+L_-|)=a^{-2\delta+o(1)}$ or less. Exponentiating gives the allowed perturbation in Lemma 1.

Consequently, on a complex neighborhood of radius $a^{-o(1)}$,
$$
       B_F=d_\gamma d_\xi L_+^{|\gamma|}L_-^{|\xi|}\exp(E),\qquad
                             |E|\le a^{1-2\delta+o(1)}.                      \tag{6}
$$
Use $d_{\gamma'}=d_\gamma$, and the analogous equality for $\xi$. The product of the two $r$ factors in (4) has a log of size $a^{o(1)}$ by (2),(3), using $D/U_*\le a^{o(1)}$ and $m=a^{o(1)}$. The other log comes from $D^2 K^2/a$ and a uniformly small relative error. The real value is positive. On removing a corner from either diagram, $E$ changes by $o(1)$ by (4) and the same bounds, with the same site series for both shapes. In particular
$$
                   |B_F^-/B_F|\le (a^{-\delta+o(1)})^c                       \tag{7}
$$
for $c>0$, by branching along $c$ corners and $D/|L_-|\le a^{-\delta+o(1)}$. The ratio is one for $c=0$. The estimates through degree $D$ may always be used at smaller shapes.

For the global torus estimate normalize at the real singleton scales. Each linear coefficient has modulus at most one. The column root terms have unsigned Schur majorants with negative real centers by dual Cauchy. Their products with the absolute linear exponential have normalized coefficients bounded by $\exp(a^{o(1)})$ on all subshapes by Dual. Use the skew character bound separately on both sides for the remaining terms as in [Extraction (3)](../short-suffix/Extraction.md#1-relative-and-absolute-estimates). The norm of the higher site log at $D$ costs $O(D^2 K^2/a)$ and the perturbation remains small. Combining with (6) bounds the ratio to the real $B_F$ by
$$
                              \exp(a^{1-2\delta+o(1)}).                        \tag{8}
$$

### 3.1. Directions with large prices

Use the changed coordinate $w_0=w+\sum_{j\in I_0}v_j$ fixing the set $I_0$ from $p_0$. Call the directions $\beta_i\ge H/4$ or $|v_j|\ge H/4$ at $p_0$ the set $E_1$, where $H=\delta\log a$. All others, including $s,w_0,\beta_3$, form $E_0$. On shrinking the neighborhood by a factor $a^{-o(1)}$, all log derivatives of $B_F$ of each fixed positive order are bounded by $a^{1-\delta+o(1)}$, and those with any differentiation in $E_1$ by
$$
                                a^{1-5\delta/4+o(1)} .                       \tag{9}
$$
Indeed the error in (6) satisfies the sharper bound by Cauchy's estimate. For the main terms, derivatives of $L_\pm$ in such a scalar direction require a positive exponent and gain $e^{-\beta_i}$ by geometric summation. Changing $v_j$ at fixed $w_0$ differentiates only subsets opposite to $I_0$ in bit $j$, of total fugacity $A/(1+e^{|v_j|})$ at $p_0$. Both savings persist up to factors $a^{o(1)}$ on the neighborhood by the absolute sums and the lower bounds on $|L_\pm|$. Higher derivatives follow by Cauchy's estimate. Matrix or tensor norms of fixed order cost only $a^{o(1)}$ since $m=a^{o(1)}$.

### 3.2. Changing the cap

On this same scale of complex neighborhoods put $\alpha'=\Re s/a$. At a fixed shape, using compatible logs,
$$
                 |\log B_{F+e}-\log B_F|
                      \le e\,a^{-\delta+o(1)}
                                        e^{-\alpha'(F-D-m)}.                \tag{10}
$$
Here the first $e$ is the positive integer cap increase. To see the factor $a^{-\delta}$, interpolate all added powered sums in the site log with a single complex parameter $\lambda$. At cycle length $s'\le l$ and degree $l$ before rescaling, the additions are bounded by
$$
        e\,C^l A e^{(s'-1)W} R^C e^{-\alpha'(F-D-m)} .
$$
Indeed fix the exponent on axis two from the diagonal, then sum on the other axes using $\Re\beta_i-\alpha'\gtrsim R^{-C}$. For $l=1$ this bounds the change of each singleton sum. On the disk
$$
              |\lambda|\le \frac{a^{1-o(1)}}{e}
                                           e^{\alpha'(F-D-m)}
$$
choose the subpower loss large enough that the relative singleton changes are at most $\tau/100$ and the higher-degree bounds of Section 3 persist. This is possible since the quotient of the added singleton bound by the original scale is at most $e\,a^{-1+o(1)}e^{-\alpha'(F-D-m)}$. For higher degrees the remaining factors are at most a subpower to the $l$-th power. The scalar roots and the column centers are always normalized with the interpolating singleton sums. In particular the margin in (2) remains a fixed fraction of $\tau$, uniformly on the disk. Its radius tends to infinity since $e\le a^{4/5+o(1)}$.

The proof of (6) therefore holds throughout the disk and the change of log from the center is at most $O(D)+a^{1-2\delta+o(1)}$. Cauchy's estimate from zero to one proves (10). Applying this argument to the entire small coefficient avoids an additive relative error of order $a^{-\epsilon'}$ when comparing the two caps. The actual increment in the empty symmetric subset can be much smaller than that. $\square$
