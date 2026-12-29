# Two scales for ordinary Foulkes multiplicities near a rectangle

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statements

Let $b=a+g$, $g\ge1$. Pad $\lambda\vdash ab$ to $a$ parts. The source vanishes for longer partitions. Write
$$
 \lambda=(b+\alpha_1,\ldots,b+\alpha_r,b^{a-r-p},b-\beta_p,\ldots,b-\beta_1),
 \qquad |\alpha|=|\beta|=d,\quad \beta_1\le b .
$$
Here $\alpha,\beta$ are partitions with positive parts. Put $n=p+g$, $m=n+r$, and
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

Suppose $d>0$, so $m\ge3$. We measure the sizes of the changed parts by two numbers $B,N$. Define them by
$$
F_*(x)=\prod_{j=1}^r\max(1,\alpha_j/x)
                          \prod_{i=2}^p\max(1,\beta_i/x),\qquad
     B=F_*(B),\qquad N=(d/N)^g F_*(N).
$$
The solutions are unique in $[1,d]$ by monotonicity. Write $t$ for the number of entries of $(\alpha_1,\ldots,\alpha_r,\beta_2,\ldots,\beta_p)$ strictly larger than $B$.

**Theorem 1.** In either parity the ordinary comparison holds in the explicit range
$$
          \boxed{\quad b\ge m^{1000(t+1)(t+1+g)/g}\quad\Longrightarrow\quad S\le T.\quad}           \tag{1}
$$
In particular $b\ge m^{1000m^2/g}$ suffices. Thus as the size grows, $g,p,r$ can increase simultaneously. For a small absolute $c>0$ the condition holds at $m\le c\sqrt{\log b/\log\log b}$ and even at $m\le c'\log b/\log\log b$ when $g$ is a fixed positive fraction of $m$, with $c'$ depending on that fraction. If only boundedly many changed parts exceed $b^{1/3}$, the parameters can grow as a small fixed power of $b$ by Section 10. Separately, when $d=0$ the rectangle comparison for $b\ge13g$ follows from the [disjoint transfer](../disjoint-transfer/Surplus.md).

**Theorem 2.** Suppose $b$ is even and $d\ge m^{650}$. Then
$$
 \begin{aligned}
        m^{-134} B &\le \log S \le m^3 B,\\
        m^{-134} N &\le \log T .
 \end{aligned}                                                                    \tag{2}
$$
If in addition $d\ge b/2$, then $\log T\le m^3 N$. All logarithms are natural. The exponents are deliberately loose. The two scales depend on the individual part sizes and are accurate up to factors polynomial in the number of changed parts and the gap. No balance among the parts is required.

For example, for fixed $g,p,r$, if $d\ge b/2$ and every changed part of $\alpha,\beta$ is comparable to $d$, the exponents of growth are
$$
      \log S\asymp d^{1-1/(p+r)},\qquad
      \log T\asymp d^{1-1/(p+r+g)}
$$
along even widths. If there is one deficit and the excess partition is $(d-1,1)$, then $B=\sqrt{d-1}$ and $N=(d^g(d-1))^{1/(g+2)}$ for large $d$.

We first prove upper bounds by counting monomials. The main work is in the opposite direction. Sections 3–8 construct many independently specifiable harmonic highest vectors for the target. Section 9 adapts the construction to the source, where the number of sites has to be controlled separately. Section 10 compares the scales. Appendix A verifies the constants. Throughout, a polynomial bound means at most $m^C$ for an absolute $C$, with all parameter choices made in the order of the proof.

## 2. Mixed characters and upper bounds

Use the [mixed character formula](../mixed-center/Mixed.md) via the rational Cauchy argument of [the one-deficit comparison](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices) and [harmonic multiplication](../harmonic-products/Algebra.md). Twist by $b$ and dualize. The negative partition in both models is $\alpha$. The positive partitions are $\beta$ and $\mu=(b^g,\beta)$, respectively. The site counts are $a,b$, each site's positive degree minus negative degree is respectively $0,g$, and the permutation character is $\operatorname{sgn}^b$. The rank inequalities are exactly $p+r\le a$ and $n+r\le b$.

For even $b$ the target multiplicity is the dimension of the space of joint highest vectors of weights $\mu,\alpha$, in the joint kernel of the derivations induced by $\partial_{X_i}\partial_{Z_j}$ in the polynomial algebra
$$
   \mathcal A=\operatorname{Sym}\left(\bigoplus_{l\ge0}
     \operatorname{Sym}^{l+g}\mathbb C^n\otimes\operatorname{Sym}^l\mathbb C^r\right).
$$
We call such kernels harmonic. A generator is one site, written using letters $X$ and $Z$. The site count of any vector with the stated weights is forced by their size difference $gb$. Products of harmonic highest vectors are harmonic highest vectors and multiplication by a nonzero vector is injective. We use this algebra also at intermediate site counts where no connection to an ordinary multiplicity is needed.

The source uses the analogous algebra with shift zero and $p$ positive letters. At odd $b$ one takes the exterior power in the site variables instead, and we need only the resulting upper bound for the source.

At even $b$ drop the harmonic and highest conditions. A site is determined by the negative exponents and the positive exponents after the first, since the remaining exponent follows from the degree difference. The multiplicity of the site with zero recorded exponents is determined by the total site count. For the source record
$v=(\alpha_1,\ldots,\alpha_r,\beta_2,\ldots,\beta_p)$ and use $Y=B$. For the target use $Y=N$ and append to this list $g-1$ copies of $b$ and one of $\beta_1$, assuming $d\ge b/2$. In either case the desired dimension is bounded by
$$
                     [z^v]\prod_{0\ne h\in\mathbb N^{|v|_0}}
                              (1-z^h)^{-1},
$$
where $|v|_0$ denotes the number of entries. Set $z_i=\exp(-2mY/v_i)$. The logarithmic cost of coefficient extraction is at most $2m^2Y$. For $\ell\ge1$ the inner sum in the logarithm of the product satisfies
$$
 \sum_{h\ne0} z^{\ell h}
 \le\prod_i(1+v_i/(2\ell mY))-1
 \le\ell^{-1}\prod_i(1+v_i/(2mY))
 \le \exp(1)Y/\ell.
$$
Indeed each original factor is bounded by $(1+1/m)\max(1,v_i/Y)$. Each additional factor is at most $(1+1/m)d/Y$, since $b\le2d$ in the target estimate. Apply the defining equation for $Y$. Summing with another factor $1/\ell$ gives $\log(1+S)\le m^3B$ and, under the extra hypothesis, $\log(1+T)\le m^3N$.

## 3. Harmonic tensors and scalar padding

Use formal variables $t,U$ of lengths $n,r$. Brackets denote one site, and $Q=\sum_j U_j^2$. Put
$$
 f_k(t,U)=\frac{[(X\cdot t)^k(Z\cdot U)^{k-g}]}{k!(k-g)!},\qquad
 F(t)=\sum_{k\ge g} f_k(t,U).
$$
The coefficients of these $f_k$ are independent polynomial generators up to nonzero factors. The derivations send $F$ to $t_i U_j F$. With subscripts giving total $t$ degree and $\omega$ a primitive cube root of unity, we have the following harmonic tensors.
$$
 A=f_g,\quad C_h=[F(t)F(-t)]_h,\quad
 D_h=[F(t)F(\omega t)F(\omega^2t)]_h,\quad E_h=[F(t)^3 F(-3t)]_h.
$$

We use ordinary symmetric polarization of the formal variables to form tensor indices. Contraction of positive indices by a determinant on the first $q$ letters means summation with the alternating tensor on the index set $1,\ldots,q$. This gives a highest factor of weight $(1^q)$, and similarly in negative letters. Uncontracted indices remain ordinary tensor positions for subsequent contractions. All these operations preserve harmonicity. At specialization a pure directional tensor supplies copies of its direction, up to the specified scalar. Equivalently one can read every contraction as a sum of products of coefficients with the alternating signs of initial minors. This convention is used throughout.

### 3.1. Directed groups of indices

Use the low threshold $K_0=100n^2$. Specialize coefficients at $k\le K_0$ by
$$
 f_k=F_k(t) Q^{(k-g)/2}\quad(k\equiv g\bmod 2),\qquad f_k=0\quad\text{otherwise}.
$$
The scalar forms $F_k$ are free. Put $e=1$ if $g$ is odd and $e=2$ otherwise. Choose disjoint degree pairs
$$
             k_i=10n+(g\bmod 2)+4(i-1),\qquad k_i+2,\qquad 1\le i\le n.
$$
Each pair has gcd $e$ and both entries lie between $10n$ and $15n$. For tests specialize $F_k=\epsilon^{k^2}t_i^k$ at both entries of pair $i$ and $F_g=\epsilon^{g^2}t_1^g$, all others zero. For each such $k$ the leading terms in $\epsilon$ of $C_{2k},D_{3k}$ are nonzero multiples of $f_k^2,f_k^3$ respectively. This follows by strict convexity at fixed sum and all indices in these products are low.

For any $J\ge10000 n^2$ divisible by $e$ we can form a product carrying $J$ positive indices, pure in direction $i$ to leading order. Indeed write
$$
 J=a_i k_i+b_i(k_i+2),\qquad a_i\ge2,\quad b_i\ge2+k_i/e.
$$
After reserving the lower bounds the two-coin bound applies upon dividing by $e$, since both degrees are at most $15n$. Every multiplicity at least two is a sum of twos and threes. We call this product a packet of length $J$. Its site count $a_i+b_i$ lies between $J/(15n)$ and $J/(10n)$. The change $(a_i,b_i)\mapsto(a_i+(k_i+2)/e,b_i-k_i/e)$ preserves $J$ and increases the site count by $2/e$. When $2e\mid J$ and $J\ge20000 n^2$ we can always use an even number of sites by doubling a packet of length $J/2$.

### 3.2. Scalar pairs

At positive height $q>g$ call $(J,s)$ available if some product of harmonic low tensors, fully contracted by $J$ positive determinants of height $q$ and using $s$ sites, specializes to a nonzero scalar times $Q^{(qJ-gs)/2}$ for generic low forms. The pairs form an additive semigroup. The exponent of $Q$ follows simply by summing the degrees.

Use $J=10000n^2$ and $J+e$. Contract $q$ packets, one in each of the first $q$ directions, by $J$ or $J+e$ determinants. Their leading terms give nonzero values. Slopes $s/J$ are at most $1/10$. The group generated by these pairs contains the vertical step $(0,2/e)$ by variation of one packet, and the first coordinates generate $e\mathbb Z$. Since all pairs have $qJ-gs$ even, the group contains
$$
              \mathcal L_q=\{(J,s)\in\mathbb Z^2:J\text{ even},\
                                             qJ-gs\text{ even}\}.
$$
Indeed for $g$ odd the parity of $s$ at each $J$ is fixed and the vertical step is two. For $g$ even the step is one and all even first coordinates occur.

For a slope above one we use a ground invariant on the first $g$ letters. On two ordered lists of $g$ copies of $A$ take the two determinants across the lists, one per list. For each $i=1,\ldots,g-1$ take two more determinants after swapping the entries in position $i$ of the original two lists. Each copy of $A$ uses exactly $g$ indices. At the specialization $F_g=\epsilon^{g^2}\sum_{i=1}^g t_i^g$ each list must be a permutation basis and the swaps require agreement at every position. Thus every surviving sign is positive, including $g=1$. This gives $2g$ ground sites and order $2g$ at height $g$, as in [the ground determinant calculation](../disjoint-transfer/Surplus.md).

Now take the first multiple $J$ of $2g$ at least $10000n^2$ and repeat the construction $J/(2g)$ times. Extend each of its $J$ determinants from height $g$ to $q$ by one letter of a length-$J$ packet in each direction $g+1,\ldots,q$. Strict convexity is unaffected by the new $F_g$. At leading order the appended directions are pure, so the earlier nonvanishing remains true. There are $J$ ground sites and at least $(q-g)J/(15n)$ more. The slope exceeds one by at least $1/(15n)$.

Consequently for $C_0=40$,
$$
  (J,s)\in\mathcal L_q,\qquad J\ge m^{C_0},\qquad
               |s-J|\le J/(50n)
       \quad\Longrightarrow\quad (J,s)\text{ available}.                      \tag{3}
$$
Indeed two bounding pairs of slopes below and above one generate a subgroup of index $O(n^4)$ in $\mathbb Z^2$. Every residue attained by the group generated by the displayed constructions has a representative using at most that many nonnegative summands. In the finite quotient inverses are positive multiples, and a shortest path never repeats a vertex. Subtract such a representative. The remainder is in the subgroup of the two bounding pairs and still in their cone by the slope margins and polynomial size of the representative. Thus its two coefficients are nonnegative integers. The separate specializations prove nonvanishing on nonempty Zariski opens, so all finitely many required padding factors may be used together.

## 4. Arbitrary coefficient prescriptions

Fix a main positive height $q_0>g$. Put
$$
  p_0=q_0-g,\quad l=\gcd(2q_0,g),\qquad
  u=\operatorname{lcm}(2,l),\qquad M=2g/l.
$$
For an even negative degree $D$, existence of an even order $K_D$ with $q_0K_D\equiv D\bmod g$ is equivalent to $u\mid D$. The possible orders form one residue class modulo $M$. We allow the two admissible orders bracketing $\xi D$, using just the center if it is admissible, where
$$
                   |p_0\xi-1|\le 1/(10000n^2).                                \tag{4}
$$
If degrees $D_i$ have sum $D_*$ and $\xi D_*$ is admissible for that sum, individual choices can be made to sum to $\xi D_*$. Indeed the lower and upper sums bracket it in the correct residue class and one can pass between them by steps $M$. Ordinarily $\xi=1/p_0$.

Let $F_0$ be the first multiple of $2 e p_0$ at least $20000n^2$. Choose $h\ge K_0$, $H=F_0h$, and integers $v_i\ge0$ summing to $h$ with $v_1\ge1$. For the choice $C_1=52$ assume
$$
                        D\ge m^{C_1} h,\qquad u\mid D.                         \tag{5}
$$

**Ordinary form.** If $v_i=0$ for $i>q_0$, there exists a harmonic form in negative variables of degree $D$ and positive weight $(K_D^{q_0})$ whose specialization can be prescribed as
$$
                     Q^{(D-H+2g)/2}\, P_{H-2g}(U)                               \tag{6}
$$
for an arbitrary homogeneous polynomial $P$ of the indicated degree.

Use $C_H$ in $H$ determinants, putting one central index in each. For $F_0v_i$ of them complete the determinant by packets in all the first $q_0$ directions except $i$, one packet of length $F_0$ per direction per group. Choose even-site packets. The initial site count $s_0$ is even and at most $H+2$. Add the scalar padding
$$
              (K_D-H,\ (q_0K_D-D)/g-s_0).
$$
This pair is in $\mathcal L_{q_0}$ by parity. Its first coordinate is of order $D/p_0$, while the difference of second and first is $(p_0K_D-D)/g+H-s_0$. By (4) and $|K_D-\xi D|\le M$, the relative difference is at most $1/(50n)$ at $C_1=52$ by Appendix A. Thus (3) applies.

The term of $C_H$ involving its newest variable is $2(-1)^g f_g f_{H-g}$, as $H$ is even. At the directional specialization, before the scalar padding and after stripping the common $Q$ power, the leading functional of this new variable reads its coefficient at
$$
                         F_0v-g\,\mathbf e_1.                                   \tag{7}
$$
Indeed each packet contributes its pure leading direction. Dividing each test row by its own power of $\epsilon$ gives distinct nonzero coordinate functionals in the limit, hence full row rank generically. All factors outside $C_H$ specialize with the common $Q$ power in (6), by their total negative degree. Each coefficient of the newest variable is an arbitrary polynomial in $U$ of degree $H-2g$. The linear tests on it are onto, so one can offset all lower contributions. This proves (6) simultaneously for any finite family of distinct pairs $(h,v)$ by proceeding in increasing $h$, since $H-g>K_0$. The separate scalar conditions are simultaneous by genericity.

**One free positive position.** Still use $v_i=0$ for $i>q_0$, but let $E_{H+1}$ supply the $H$ central indices and one extra positive index in the whole alphabet of length $n$. Use the same padding formula, now with $s_0$ increased by two. The padded site count stays $(q_0K_D-D)/g$ while the total positive degree becomes $q_0K_D+1$. Thus the actual negative degree is $D+1$. The positive weight consists of the same determinant factors and this one free position. In its $j$th component one may prescribe
$$
                     Q^{(D-H+4g)/2}\, P_{H+1-4g,j}(U)                           \tag{8}
$$
independently in all $n$ components. The newest term has nonzero coefficient
$$
          \left((-3)^{H+1-3g}+3(-3)^g\right) f_g^3 f_{H+1-3g}.
$$
Leaving one positive letter free by polarization changes (7) to $F_0v+\mathbf e_j-3g\,\mathbf e_1$. These are again distinct nonnegative indices, with positive polarization factors. Use separate $h$ levels from (6), so all newest variables stay strictly ordered. The determinant positions use only the first $q_0$ letters, whereas the free position transforms as an ordinary positive index.

**Variable positive heights.** This variant of (6) will be used for the many independent coefficients. Take arbitrary $v$, and fix heights $q(i)\ge\max(i,g+1)$ with $q(i)=q_0$ for $i\le g+1$. Assign the $F_0v_i$ central positions to height $q(i)$, omitting direction $i$ in the completion of each determinant. Put
$$
  a_q=F_0\sum_{i:q(i)=q}v_i,\quad A_*=\sum_q(q-g)a_q,\qquad
                  K=(D-A_*)/p_0 ,
$$
taking $D$ divisible by $u p_0 M$. Then $K$ is even. Add padding of height $q_0$ with pair $(K,K+H-s_0)$. Both entries are even and (3) applies by (5), since $A_*\le nH$. This gives negative degree $D$ and positive gap sizes $a_q$ with $K$ added at $q_0$, on exactly $K+H$ sites. The tests (7) and prescription (6) remain valid, including many $v$ at one high level after any fixed lower levels have been used.

## 5. Creating free negative positions

We give the details needed for exact residual weights, including those not divisible by any prescribed step. The next three constructions work at either choice of order in Section 4.

**Gaussian contraction.** Take $W$ even and contract $s$ negative forms of degree $W$ by $W$ determinants on the first $s$ letters of the negative alphabet. If the first $s-1$ forms have value $Q^{W/2}$, the resulting functional on the last one is a nonzero multiple of integration over the real unit sphere in the first $s$ coordinates (extended by zeros in the rest). Indeed $Q^{W/2}$ is a positive multiple of the $W$th symmetric moment of a standard Gaussian vector. On a pure last tensor $v^W$ the expectation of the $W$th power of the determinant of independent Gaussian columns and $v$ is orthogonally invariant and positive if the projection of $v$ is nonzero. This determines the functional by polarization, including $s=1$. In particular we can supply any negative rectangle $(W^s)$ using $s$ ordinary forms with (6) set equal to $Q^{W/2}$ whenever (5) holds.

**Paired positive and negative positions.** Take one form (8) of formal degree $W$ and prescribe in each component $Q^{W/2}L$ for any linear $L$, independently. Leave one negative position free and contract the other $W$ with $s-1$ ordinary forms of degree $W$ as in the Gaussian contraction. The functional on the free negative position is proportional to the sphere integral of the gradient of $Q^{W/2}L$. For the coefficient vector $v$ of $L$ this equals
$$
                       v+(W/s)\operatorname{pr}_s(v),
$$
with $\operatorname{pr}_s$ the first-$s$ coordinate projection. This is invertible. Thus the tensor on one positive and one negative free position is arbitrary, with an additional negative rectangle $(W^s)$.

**A block of $u$ free negative positions.** Take $u$ ordinary forms of degree $W$ and $s-1$ auxiliary forms of degree $E_0=u(W-1)$, using fresh levels in (6). Choose $W$ a sufficiently large multiple of $u$. In $E_0$ negative determinants of height $s$ use the auxiliary forms as the first $s-1$ columns and $W-1$ positions of each of the $u$ main forms in the last column. This leaves $u$ ordered free positions with an additional rectangle $(E_0^s)$. Specialize each auxiliary form to $Q^{E_0/2}$. For values $G_i$ of the main forms the resulting tensor is proportional to
$$
                  \int \nabla G_1(z)\otimes\cdots\otimes\nabla G_u(z)\,dz ,       \tag{9}
$$
on the unit sphere in the first $s$ coordinates, by the Gaussian argument and the polarization formula for one free index. Each $G_i$ may be $Q^{(W-k)/2}$ times any homogeneous polynomial of even degree $k\le 4u+4$, by (6).

**Spanning lemma.** The tensors (9) span the full ordered tensor power.

To prove this, let a real multilinear form $C$ annihilate all such tensors. Write $V$ for the first $s$ coordinate space. The gradient on its sphere can have only $V$ components of the form
$$
               \phi_f(z)=\nabla_S f(z)+Wz f(z)
$$
for any even polynomial $f$ of degree at most $4u+4$ on the sphere. This follows by homogenizing in $V$ with the squared norm and using the extra power of $Q$. Alternatively it can have just one complementary component with any odd polynomial coefficient of degree at most $4u+3$, by including the corresponding coordinate once. At every fixed point these choices span all vectors even when restricted to degree two before supplying the power of $Q$. Indeed a quadratic form can have arbitrary value and arbitrary tangent gradient at that point.

If one slot takes a fixed complementary vector, insert gradients obtained from degree two in all the other slots. The resulting scalar is an odd polynomial of degree at most $3(u-1)$ since $u$ is even. Use that same polynomial as the coefficient of the complementary vector in (9). Its square has zero integral, so it vanishes pointwise. By pointwise spanning, $C$ vanishes whenever any slot is complementary.

On $V$ the claim at $s=1$ follows immediately since $u$ is even. At $s\ge2$, take the first $u-1$ gradients from quadratics and write
$$
                 A_j(z)=C(\phi_{f_1},\ldots,\phi_{f_{u-1}},e_j).
$$
Integration by parts on the sphere in the final slot gives
$$
            (W+s-1) z\cdot A-\sum_j(\nabla_S)_j A_j=0                          \tag{10}
$$
pointwise. Indeed $\operatorname{div}_S(e_j-z_jz)=-(s-1)z_j$, and the left side is an even polynomial of degree at most $3(u-1)+1$, orthogonal to every allowed $f_u$ and hence to itself.

At a fixed point vary a single quadratic $f_i$ by $(v\cdot z)^2/2$ with $v$ tangent at that point. The value and gradient do not change there, and the tangent Hessian changes by $v\otimes v$. Equation (10) forces $C$ to vanish with $v$ in slot $i$ and in the last slot. The other slots can have arbitrary values. Every vector in $V$ is tangent at some point, so polarization shows that $C$ is alternating in each such pair, hence in all slots. Extend each $\phi_{f_i}$ to the gradient of the corresponding homogeneous $G_i$. The full divergence of $A$ in $V$ vanishes since each Hessian is symmetric and $C$ alternating. Removing the radial derivative by homogeneity gives
$$
                 \sum_j(\nabla_S)_j A_j=-(u-1)(W-1)z\cdot A.
$$
Equation (10) forces $z\cdot A=0$. Pointwise spanning and variation of $z$ give $C=0$. This proves the lemma over the reals and then over the complex numbers.

## 6. Exact residual weights

Here is the positivity assertion used after extracting many independent vectors. We allow even width $b'$ with positive partition $\mu'=(b'^g,\beta')$, $\ell(\beta')\le p$, and negative partition $\alpha'$ of length at most $r$, with $|\alpha'|=|\beta'|=d'$. For $d'\ge m^{C_2}$ there exists a nonzero harmonic highest vector of this weight, with $C_2=645$. We use the algebra with $n,r$ letters even if some final parts vanish.

### 6.1. A central rectangle and polynomially many other columns

First treat the case
$$
           \mu'=(K^{q_0})+\nu,\qquad
           K\ \text{even},\quad q_0>g,\quad t=\nu_1,\quad z=|\nu|.
$$
Suppose $z\le m^A$ for a fixed absolute $A$ and $d'$ is sufficiently large polynomially in $m$, with exponent allowed to depend on $A$. Since the first $g$ parts of $\mu'$ equal $b'=K+t$, those of $\nu$ equal $t$. Thus $t$ is even, and
$$
           D_* = d'-z=p_0 K-gt,\qquad q_0K-D_*=g(K+t).
$$
In particular $u\mid D_*$, $D_*$ is large and $\xi=K/D_*$ satisfies (4). We must supply $z$ paired positions from Section 5 and additional negative positions, with total formal degree $D_*$ and total central order $K$. The rounding rule of Section 4 will ensure the latter once all formal degrees are chosen.

A gap at height $s$ means the difference of consecutive parts $\eta_s=\alpha'_s-\alpha'_{s+1}$, with zero appended. Choose $s$ at a largest gap, of size at least $d'/r^2$. Fix a polynomially bounded multiple $J$ of $u$, sufficiently large for (5) at the first four levels, so negative rectangles of width $J$ and $J+u$ are available at every height by Section 5. The same ordinary forms may be repeated and both choices of order may be reserved. Gaussian nonvanishing works in every height.

Reduce all gaps of $\alpha'$ modulo $J$ to obtain a partition $\tau$. Then $|\tau|\equiv z\bmod u$. Enlarge its gap at $s$ by multiples of $J$ until $|\tau|\ge z$, keeping $|\tau|\le r^2 J+z+rJ$. This fits in the initial gap if $d'$ is sufficiently large. Take $z$ paired positions and $(|\tau|-z)/u$ blocks of $u$ free negative positions, all with extra rectangles at height $s$. Use fresh levels for each form. The number of levels needed is bounded by
$$
                   4+s z+(s+u)(|\tau|-z)/u ,
$$
so $W$ and $E_0$ in Section 5 may be chosen polynomially bounded by (5), independently of $d'$. Their additional rectangular widths at $s$ sum to a polynomial bound and each is divisible by $u$.

On the free positions take products of initial determinants for shapes $\nu$ and $\tau$ in the positive and negative alphabets. This is a nonzero functional on the full tensor product of free positions. Independent prescriptions, the paired construction and the spanning lemma imply it is nonzero on some evaluation. The factors already contracted give only the indicated determinant shifts. This supplies the required positions and rectangles. All remaining negative gaps other than the one at $s$ are multiples of $J$. The remaining gap at $s$ is a sufficiently large multiple of $u$ and thus a nonnegative combination of $J,J+u$, by the two-coin bound after dividing by $u$. Add the corresponding rectangles by Gaussian contraction. Multiplication preserves nonvanishing even if two factors use different specialization witnesses.

Every form here has formal degree divisible by $u$. The actual negative degree is $d'$ and exactly $z$ of the forms have one extra actual degree. Thus the formal sum is $D_*$, so all orders can be fixed beforehand to total $K$ by Section 4. The constructions work for either local order. This proves the assertion with threshold $m^{C(A)}$ for any fixed $A$, in particular with $\nu=0$.

### 6.2. Reduction of arbitrary weights

For general $\mu'$ write $\theta_q=\mu'_q-\mu'_{q+1}$ at $q\ge g$. Then
$$
                  \sum_{q\ge g}\theta_q=b',\qquad
                  \sum_{q>g}(q-g)\theta_q=d'.
$$
Choose $q_0>g$ maximizing $\theta_q$ over these latter heights. In particular $\theta_{q_0}\ge d'/p^2$. Leave this entire height untouched at first.

At each other $q>g$ remove an even number $K_q\le\theta_q$ of columns at that height, coupled with a sublist of whole negative columns of total weight $(q-g)K_q$. Require $K_q=0$ or that this weight exceeds the threshold in Section 6.1 for $\nu=0$, using main height $q$ there. In the latter case Section 6.1 provides the required nonzero harmonic multiplier of positive weight $(K_q^q)$, on $K_q$ sites, with negative shape formed by the sublist. The initial $q$ positive coordinates give highest vectors also in the full alphabet.

At most polynomially many columns need to remain at each such height. Indeed the remaining negative mass is always the weighted sum of the remaining positive gaps, hence is at least $(q-g)\theta_q$. Take negative columns until including the next one would exceed this allowance, so unused allowance is less than $r$ unless exhausted exactly. Set $L_q=2(q-g)$. Within the taken columns repeatedly set aside a nonempty sublist of length at most $L_q$ and weight divisible by $L_q$, while at least $L_q$ columns remain. Such a sublist exists by the partial sums among the next $L_q$ columns. Keep the union of the set-aside sublists and return the fewer than $L_q$ remaining columns to the stock. This loses less than $r L_q$ additional weight. If the retained weight is too small, return the entire block instead. In all cases $\theta_q-K_q$ is polynomially bounded with an exponent fixed by the $\nu=0$ threshold alone.

At height $g$ remove multiples of $2g$ by the ground invariant of Section 3.2, leaving fewer than $2g$ columns. Take $K$ equal to the original $\theta_{q_0}$ rounded down to even. The remaining positive weight is $(K^{q_0})+\nu$ with $|\nu|$ polynomially bounded, including any single leftover column at $q_0$. Its width is even and its remaining negative mass is at least $d'/p^2$. Apply Section 6.1 again with this new fixed polynomial bound. This entails no recursive growth of exponents because only the pure rectangle case was used in removing columns. Multiplying all the factors proves the residual assertion.

## 7. Reading independent coefficients with exact highest weights

Return to the original $\mu,\alpha$ of Section 2, writing $\theta_q$ for the positive gaps and $\eta_s$ for the negative gaps. Choose $q_0$ as in Section 6.2. For each $i$ choose $q(i)\ge\max(i,g+1)$ maximizing $\theta_q$ over those $q$, using $q_0$ at every $i\le g+1$. Then
$$
            \theta_{q_0}\ge d/p^2,\qquad
            \beta_{i-g}\le p\,\theta_{q(i)}\quad(i>g+1).
$$
Similarly let $s(j)\ge j$ maximize $\eta_s$ over $s\ge j$, so $\alpha_j\le r\eta_{s(j)}$. Use $\xi=1/p_0$.

Reserve one ordinary form of degree $D_0$, a polynomially bounded multiple of $u p_0 M$, and for each $j$ two of degree $D_0-u$, one per order choice. Use distinct levels beginning at $K_0$, choosing $D_0$ large enough for (5) at these levels. The degree-$D_0$ form has exact order $D_0/p_0$.

For $s=s(j)$ prepare $D_0$ negative determinants of height $s$ with $s-1$ columns filled by the form of degree $D_0$. Fill the last column by the symmetric product of the form of degree $D_0-u$ and $u$ input letters. This contributes negative weight $(D_0^s)$ including these letters. The operation on the input letters can be specialized to the product of their $j$th coordinates, simultaneously for all $j$ and both order choices. Indeed give the first form value $Q^{D_0/2}$ and prescribe $Q^{D_0/2-u}$ times an arbitrary homogeneous polynomial of degree $u$ in the first $s$ variables for the second, possible by (6). The Gaussian contraction gives on degree-$u$ polynomials the sphere integral pairing, nondegenerate since it is positive definite on real forms. This realizes the indicated symmetric functional since $j\le s$.

Now use a variable-height form from Section 4 at a later $(h,v)$, of degree $D$ divisible by $u p_0M$. Let $\zeta_1,\ldots,\zeta_r$ be nonnegative multiples of $u$ summing to $D$. For each $j$ feed $\zeta_j/u$ groups of its polarized negative input letters to the above operations. The resulting highest vector has negative gaps
$$
                 \gamma_s=D_0\sum_{j:s(j)=s}\zeta_j/u,\qquad
                 d_\gamma=\sum_s s\gamma_s.
$$
The additional ordinary degrees sum to $d_\gamma-D$, divisible by $u p_0 M$. By the rounding rule of Section 4 the orders of these extra forms can total exactly $(d_\gamma-D)/p_0$. Together with the original variable-height weight the positive gaps are
$$
              \sigma_q=a_q+\mathbf 1_{q=q_0}(d_\gamma-A_*)/p_0 .
$$
In particular $\sum_q(q-g)\sigma_q=d_\gamma$, and the site count $\sum_q\sigma_q$ is even. The latter follows from even $F_0$, the divisibility of $A_*$ by $2p_0$, and the choice of $D_0$.

These vectors are algebraically independent as $(h,v)$ and the $\zeta$ list vary, provided $D$ is fixed for each $(h,v)$ and
$$
                         \sum_{j>1}\zeta_j\le H-2g.                             \tag{11}
$$
Indeed at the simultaneous specialization they read the coefficients at $U^\zeta$ of (6), up to nonzero constants. For each fixed $(h,v)$ take the coefficients of $P_{H-2g}$ with the same powers outside $U_1$, allowed by (11). The map to the indicated coefficients is triangular by total degree outside $U_1$, with nonzero diagonal from the top $U_1$ power of $Q$. Distinct $(h,v)$ are independent by Section 4. Every finite set of the resulting vectors can therefore be prescribed arbitrarily, proving the assertion.

## 8. Counting independent choices

Put
$$
                     L=d/N,\qquad A_j=\alpha_j/N,\qquad B_i=\beta_i/N .
$$
Choose a polynomially bounded integer $R\ge 10ur$ exceeding four times all reserved levels of Section 7. For $v$ use integers in the ranges
$$
 10RL\le v_1\le20RL,\quad
 0\le v_i\le L\ (2\le i\le g+1),\quad
 0\le v_i\le B_{i-g}\ (i>g+1).
$$
Pair consecutive $v_1$ values disjointly at fixed other entries, dropping one if necessary. For all pairs use the same $D$, rounding $m^{52}$ times the largest possible $h$ up to a multiple of $u p_0 M$. Thus $D\le m^{66}L$ by Appendix A. We write $C_3=66$. In passing to a partner, $a_{q_0}$ increases by $F_0$ and $A_*$ increases by $p_0 F_0$. Hence the two changes cancel in $\sigma_{q_0}$, and all other positive gaps also agree.

For $j>1$ choose $\zeta_j$ independently among multiples of $u$ from zero to $u A_j$, and let $\zeta_1$ absorb the remainder. The sum outside the first coordinate is at most $u L$ so (11) holds and $\zeta_1$ is nonnegative. Keep the same list within each pair. The two members then have exactly the same positive and negative weights.

There are at least $L$ disjoint pairs of $v_1$ values, and each other interval of the form $[0,x]$ gives at least $\max(1,x)$ integers. Thus the number of independent pairs is at least
$$
         L^{g+1}\prod_{i=2}^p\max(1,B_i)\prod_{j=2}^r\max(1,A_j)
             \ \ge\ N
$$
by $L\ge\max(1,A_1)$ and the defining equation for $N$. No exponential cost in rank is incurred in this count, since all choices of $v$ use the same degree.

For a common polynomial bound $\Lambda=m^{C_4}$ each such vector satisfies
$$
                 \gamma_s\le\Lambda\eta_s/N,\qquad
                 \sigma_q\le\Lambda\theta_q/N.
$$
Indeed $\zeta_1\le D\le m^{C_3}r\alpha_1/N$ and the other $\zeta_j$ have the stated smaller bounds. Use $\alpha_j\le r\eta_{s(j)}$ and the polynomial size of $D_0$. For $q\ne q_0$ use $\beta_{i-g}\le p\theta_{q(i)}$ in the formula for $a_q$. For $q=q_0$ use $\theta_{q_0}\ge d/p^2$ and $d_\gamma\le \Lambda d/N$ from the negative costs, enlarging the common polynomial once.

Choose $\lfloor N/(2\Lambda)\rfloor$ of these pairs. Choosing one member per pair yields independent products by algebraic independence. The residual gaps on either side retain at least half their original sizes. The remaining positive partition still has its first $g$ entries equal, to an even width, and the weighted gap identity of Section 7 ensures its tail and the negative residual have the same size $d'\ge d/2$. Multiply every product by the same nonzero residual vector from Section 6. This preserves independence. Since $N\ge d^{g/(g+1)}\ge\sqrt d$, the hypothesis $d\ge m^{650}$ with $\Lambda=m^{132}$ as in Appendix A ensures the residual threshold holds and $N\ge4\Lambda$. Thus $\log T\ge(\log 2)N/(4\Lambda)$, giving the target lower bound in (2).

## 9. A matching lower estimate for the source

For the source keep the original $m=p+r+g$ and $b=a+g$, but perform the algebraic constructions in Sections 3–8 with **site shift zero**, $p$ positive letters and $r$ negative letters. Thus inside those constructions put $g=0$, $n=p$, $\mu=\beta$ and use $B$ in place of $N$. The total positive and negative degrees both equal $d$. We detail the modifications, since a zero shift changes the lattice and no longer fixes the number of sites.

### 9.1. Degree and site count

At zero shift drop the site-count equalities of Sections 4, 6 and 7 throughout. We replace them with a bound on the sites used, followed by individual padding. The ground generator $f_0$ is harmonic. Specialize it to one in all nonvanishing and independence arguments. The even degree pairs of Section 3.1 work with $e=2$, and we continue to use the numerical block length $F_0$ of Section 4. The site shift being zero, there is no requirement to use the larger-slope construction from Section 3.2. For every height $q\ge1$ and even $J\ge10000p^2$, contract $q$ packets of length $J$ on their $q$ distinct directions. This supplies the scalar padding with $J$ determinants of height $q$, using at most $qJ/(10p)$ sites. Its specialization is a nonzero multiple of $Q^{qJ/2}$.

For a main height $q_0$ use $p_0=q_0$, $u=2q_0$, $M=2$, $\xi=1/q_0$ and $K_D=D/q_0$ for $u\mid D$. This is an even integer. In the ordinary and one-free-position prescriptions of Section 4 add scalar padding of order $K_D-H$ at height $q_0$. For variable heights add order $(D-A_*)/q_0$. These are even, and sufficient for the packet construction under (5). No division by the shift is needed. The new variable in the ordinary prescription is $f_H$, with coefficient $2f_0$. In the prescription with a free positive position it is $f_{H+1}$ with coefficient $((-3)^{H+1}+3)f_0^3\ne0$ after specialization. The coordinate tests and strict ordering of the levels are unchanged.

Every form of actual negative degree $W$ produced this way uses at most $W/(10p)$ sites. In fact the packets use at most one site for every $10p$ positive indices supplied. The additional $C_H$ or $E_{H+1}$ uses at most four sites and supplies at least $H\ge40p$ indices. All subsequent tensor products and contractions preserve this budget.

### 9.2. Finishing the construction

The operations of Section 5 are unchanged. In Section 6 there is no requirement that the width of the positive weight be even. Given a central rectangle of even order $K$ and exceptional weight of size $z$, the total formal degree is $D_*=d'-z=q_0K$, divisible by $u$. The order of every form is fixed, so they sum to $K$. Use the same gap completion on the negative side. In Section 6.2 take all positive heights $q\ge1$ in the removal procedure with $q-g=q$, omitting the height-zero ground step. The remaining positive mass at the selected height is at least $d'/p^2$. This proves the same residual assertion, now for any positive and negative partitions of the same size $d'\ge m^{645}$, subject to the two alphabet lengths.

Use Sections 7–8 with $q(1)=q_0$ and the other heights selected by the same maximizing rule. Pairing consecutive $v_1$ values works even for $p=1$. The number of independent pairs is at least
$$
          (d/B)\prod_{i=2}^p\max(1,\beta_i/B)
                 \prod_{j=2}^r\max(1,\alpha_j/B)\ \ge B
$$
since $d/B\ge\max(1,\alpha_1/B)$. The same gap estimates allow $\lfloor B/(2m^{132})\rfloor$ pairs. Here $B\ge\sqrt{\alpha_1}\ge\sqrt{d/r}$, which suffices at $d\ge m^{650}$. The coefficients can be prescribed with $f_0=1$, so independence holds in that specialization. The residual vector also survives the specialization by its construction.

Form all the products in the actual polynomial algebra, with the ground site still a variable. After multiplying each by the common residual vector, the total site count of each product is at most $d/(10p)\le b/10<a$, using $b\ge d/p\ge m^{649}$ and the original $g\le m$. Multiply each separately by a power of $f_0$ to reach exactly $a$ sites. Specializing $f_0=1$ proves independence of these padded products. This gives $\log S\ge (\log 2) B/(4m^{132})\ge m^{-134}B$ and completes (2).

## 10. From growth to comparison

First compare the two scales. Since $B\le d$, monotonicity gives $B\le N$. Each of the $t$ factors active at $B$ loses at most a factor $N/B$ when evaluated at $N$. Hence
$$
           N\ge(d/N)^g (B/N)^t B,\qquad B\le(d/B)^t.
$$
Together these imply
$$
             N/B\ge (d/B)^{g/(t+1+g)}
                   \ge d^{g/((t+1)(t+1+g))}.                                  \tag{12}
$$
Suppose now that (1) holds. In particular $b\ge m^{1000(t+1)}\ge26g$. If $d<b/2$ we have $\lambda_a\ge b-d> b/2$ and may apply [Theorem 2 of the disjoint transfer](../disjoint-transfer/Surplus.md). For $d\ge b/2$ we have $d\ge m^{650}$, and (12) gives $N/B\ge m^{1000}/2$. For even $b$, (2) proves the comparison.

For odd $b$ we show that $S=0$ when $d\ge b/2$. The letters among the entries defining $F_*$ that have mass at most $B$ carry a total of at most
$$
        m B\le m (mb)^{t/(t+1)}\le b m^{-998},
$$
using $d\le pb$ and $b\ge m^{1000(t+1)}$. Remove every site using one of these letters in a putative exterior monomial of the source. This removes at most $bm^{-998}$ sites. At most $t+1$ letters remain across both alphabets, including the letter for $\beta_1$. Since $d\le (t+1)b+bm^{-998}$ by the positive degrees, at most $d/(4(t+1))$ sites have degree above $4(t+1)$ in either alphabet, the two degrees being equal. From the original $a=b-g$ sites we retain at least $b/2$ with both degrees at most $4(t+1)$. There are only
$$
        \binom{9(t+1)}{t+1}\le 2^{9(t+1)}< b/2
$$
possible monomials even allowing all total degrees up to $8(t+1)$. This contradicts distinctness in the exterior product.

The simplified condition in Section 1 follows from $t+1\le p+r$. For another sufficient condition let $t'$ be the number of entries defining $F_*$ exceeding $b^{1/3}$. Then (1) also suffices with $t'$ substituted for $t$. Indeed under that condition $m\le b^{1/1000}$. If $d\ge b/2$, then $B\ge\sqrt{d/r}\ge \sqrt{b/(2m)}>b^{1/3}$, so $t\le t'$. The smaller $d$ case was already covered directly. For instance if $t'\le t_0$ for a fixed $t_0$, then $m\le b^{1/(1000(t_0+1)(t_0+2))}$ suffices uniformly in $g$.

## Appendix A. Explicit estimates

### A.1. Scalar pairs and prescribing tensors

Each of the finitely many pairs constructed in Section 3.2 to generate the subgroup and bound the cone has both coordinates at most $m^{11}$, since the largest starting order is at most $10000n^2+2g+2$ and the upper site count is at most $1.1$ times the order. Hence the two bounding pairs generate a subgroup of index at most $m^{22}$. Each needed residue has a representative whose two coordinates are at most $m^{33}$. Subtracting it from a pair with $J\ge m^{40}$ in the indicated strip changes the slope by at most $4m^{-7}<1/(30n)$. The two bounding slopes are at most $1/10$ and at least $1+1/(15n)$ respectively. This proves (3) with $C_0=40$.

Use $C_1=52$ in (5). Indeed $F_0\le m^{12}$, $H\le D/m^{40}$ and $s_0\le H+4$. For the ordinary and one-free-position constructions, $K_D-H\ge D/(2p_0)\ge m^{40}$, and the absolute difference between the two coordinates of the padding is at most
$$
           D/(10000n^2) + 2p_0 +2H +4
            \le D/(10000n^2) + D/m^{38}.
$$
Even after division by $D/(2p_0)$ this is at most $1/(50n)$. For variable heights, $A_*\le nH$, so $K\ge D/(2p_0)$ and the absolute slope error is at most $(2H+4)/K$.

### A.2. Residual weights

For Section 6.1 with $z\le m^A$, take any nonnegative integer $A$ and impose $d'\ge m^{2A+210}$. Then $|p_0\xi-1|=gt/(d'-z)\le 2m^{1+A}/d'$ satisfies (4). The first four levels are at most $m^7$. Choose $J$ to be the first multiple of $u$ at least $m^{61}$, giving $J\le m^{62}$. Take the remaining fresh levels consecutively. Since $|\tau|\le m^{A+66}$, the highest level needed is at most $m^{A+70}$. Choose $W$ to be the first multiple of $u$ at least $m^{A+123}$, so $W\le m^{A+124}$. Both $W$ and $E_0=u(W-1)$ satisfy (5). The extra widths used at height $s$ have sum
$$
          z W+(|\tau|-z)(W-1)\le |\tau|W\le m^{2A+190}.
$$
The starting gap is at least $d'/r^2\ge m^{2A+208}$. Consequently $\tau$ and these widths fit, leaving more than $J(J+u)/u$ for the two-coin completion.

In Section 6.2 use the pure threshold $m^{210}$ just proved with $A=0$. The unremoved weighted amount at each other height $q>g$ is at most $m^{210}+r+2r(q-g)\le m^{211}$. Hence $|\nu|\le m^{214}$ including the residues at $g,q_0$. For $d'\ge m^{645}$ the remaining negative mass is at least $d'/p^2\ge m^{643}$, exceeding $m^{2\cdot214+210}$. This proves Section 6 with $C_2=645$.

### A.3. Reading coefficients

In Section 7 all reserved levels are at most $m^7$. Take $D_0$ the first multiple of $u p_0 M$ at least $m^{60}$, so $D_0\le m^{61}$ and both $D_0,D_0-u$ satisfy (5). Take $R=m^{10}$ in Section 8. Then $h\le(20R+g+1)L\le m^{13}L$, and rounding $m^{52}h$ at the largest allowed $h$ up to a multiple of $u p_0 M$ gives $D\le m^{66}L$.

Since $\zeta_1\le D\le m^{67}\alpha_1/N$ and $\zeta_j\le u\alpha_j/N$ for all other $j$, one gets $\gamma_s\le m^{130}\eta_s/N$ and $d_\gamma\le rD_0D/u\le m^{128}L$. Thus $\sigma_{q_0}\le H+d_\gamma\le m^{129}L\le m^{131}\theta_{q_0}/N$. For $q\ne q_0$ use $F_0\le m^{12}$ and $\beta_{i-g}\le p\theta_{q(i)}$ to obtain $\sigma_q\le m^{14}\theta_q/N$. We can take $\Lambda=m^{132}$. Now $d\ge m^{650}$ ensures $d/2\ge m^{645}$ and $N\ge\sqrt d\ge4\Lambda$. This yields $\log T\ge(\log2)N/(4\Lambda)\ge m^{-134}N$.

For Section 9 the same estimates hold with the original $m$, with $n=p$ in the packets, and $B$ replacing $N$ in the counting estimates. Here $u=2q_0\le 2m$, $M=2$, and $p_0=q_0$. Both $K_D-H$ and $(D-A_*)/q_0$ are at least $D/(2q_0)\ge10000p^2$. The estimates for the residual weights require no slope bounds in this case. Finally $B\ge\sqrt{d/r}\ge m^{324}\ge 4\Lambda$.
