# Alternating columns in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The arguments and earlier inputs await independent review. The comparison here concerns characteristic-zero multiplicities. It makes no assertion about injectivity of the canonical map.

## 1. How many rows change

Let $b>a$, $g=b-a$, and take $\lambda=(ab-B-p,B,\nu)\vdash ab$ with $|\nu|=p$ and $\ell(\lambda)\le a$. For a positive integer $c$, count boxes and rows of deviation from width $c$ below the first two rows. Include zeros through $b$. Write
$$
 \begin{gathered}
 D_n=\sum_{i=3}^n|\lambda_i-c|,\qquad D=D_b=D_a+gc,\qquad
 H=\#\{3\le i\le b:\lambda_i\ne c\},\\
 M=\sqrt B,\qquad S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
 \end{gathered}                                                               \tag{1}
$$
Thus $g\le H$ and $c\le D$. Both $c$ and $g$ may vary.

**Theorem 1.** There is an absolute $\eta>0$ with the following property. Along any sequence satisfying
$$
 \begin{gathered}
 M\longrightarrow\infty,\qquad M=o(a),\qquad D=o(a),\\
 X=\log(M/H)\longrightarrow\infty,\qquad R=1+D/M,\qquad
                      R\log(2R)\le\eta X,
 \end{gathered}                                                               \tag{2}
$$
the following conclusions hold.

* For odd $c$, eventually $S=T=0$.
* For even $c$, eventually $S>0$ and $T/S\to\infty$.

In particular, any fixed multiple of $M$ is allowed for $D$ when $H=o(M)$. The [previous estimate](../fixed-columns/Fixed.md#11-an-estimate-independent-of-the-width-near-rectangles) allows $D\le\epsilon M$ with no separate restriction on $H$. The two estimates are complementary.

**Corollary 2.** For each fixed $0<\delta<1$ there is $\epsilon_\delta>0$ such that, for all sufficiently large $a$ and every $b>a$, the ordinary comparison $S\le T$ holds if for some $c\ge1$
$$
                 H\le a^{1-\delta},\qquad
                 D\le \epsilon_\delta\,a/\log\log a .                          \tag{3}
$$
There is no restriction on $B$ in this corollary.

Indeed on a sequence of failures $\lambda_3\le c+D=o(a)$. By the [short third row estimate](../moving-center/Center.md#1-statement) this forces $M=o(a)$. The [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result) gives $\lambda_3+64\lceil80M\log a\rceil+1>a$, hence $M\ge a/(10^4\log a)$ eventually. Now $X\ge(\delta/2)\log a$ and $R\le 1+10^4\epsilon_\delta\log a/\log\log a$. Taking $\epsilon_\delta$ sufficiently small gives (2), a contradiction. The two earlier estimates are only needed for this reduction. Partitions longer than $a$ have $S=0$ by Pieri.

**Example.** Take $b=a+1$, an even $c\sim a/(\log\log a)^2$, $B=\lfloor a^2/(\log a)^2\rfloor$ and $\nu=(2c,c^{a-4},c/2)$ with the first part of $\lambda$ fixed by degree. Then $H=3$, $D=5c/2$ and $D/M\to\infty$. The theorem gives a divergent ratio for these shapes, whose area below row two is of order $a^2/(\log\log a)^2$.

**Plan.** We collect the finite Weyl factors into three Schur functions. One of the missing letters lies outside its alphabet. A determinant handles this letter without estimating a large alternating sum by its absolute values. Long auxiliary columns can still shift the lowest scalar power past the coefficient we need. A dimension bound for the sign representation permits removing all such columns while charging their contributions to shorter diagrams. The comparison then adds a rectangle to just one diagram in each surviving term. Section 10 quantifies the resulting gain.

## 2. Alternating tensors of several representations

For a partition $\gamma\vdash v$ write $[\gamma]$ for its Specht module and $f^\gamma$ for its dimension. The sign representation in the following lemma is for the diagonal copy of the symmetric group on $v$ letters.

**Lemma 3.** Suppose $\gamma_1,\ldots,\gamma_r\vdash v$ have at most $H$ rows. Put $J=\max(H,\lceil\sqrt v\rceil)$. For $v\ge4erJ$,
$$
 \frac{\dim\operatorname{Hom}(\operatorname{sgn},
                 [\gamma_1]\otimes\cdots\otimes[\gamma_r])}
      {\prod_t f^{\gamma_t}}
 \le 4^{rv}\max\left\{\frac1{\lceil v/2\rceil!},
                        \left(\frac{4erJ}{v}\right)^v\right\}.                 \tag{4}
$$

**Proof.** In each $\gamma$ separate the top rows of lengths $m_1,\ldots,m_l\ge J$ and call the rest $\xi$. Embed $[\gamma]$ into the representation induced from the trivial modules of the top rows and $[\xi]$ on the remaining letters. Pieri gives the embedding by prefixing those rows from shortest to longest. The ratio of induced dimension to $f^\gamma$ equals the product of hooks in the top rows divided by $\prod m_i!$. Each row of length $m$ contributes at most $\binom{m+H}m\le4^m$. Allow the resulting factor $4^{rv}$ in (4).

Use a unitary model of the induced tensor product. It is an orthogonal sum of spaces indexed by $r$ assignments of letters to labeled rows and a residual set, with prescribed sizes. On each summand the internal spaces are the residual Specht modules. We bound the normalized trace of the sign projector by bounding its diagonal block on each summand. For any subgroup, the sign projector of the full group is bounded as a positive operator by the projector onto the restricted sign character of the subgroup. The subgroup may be chosen separately for each diagonal block.

Call a letter fully assigned if every factor places it in a labeled row. If there are $m\ge v/2$ such letters, use their symmetric group. A repeated tuple of row labels gives a transposition acting trivially on the summand, hence zero projection. Otherwise only the identity in this subgroup preserves the summand, giving diagonal block $1/m!$ times the identity.

In the other case assign each letter that is not fully assigned to one factor in whose residual set it occurs. This gives disjoint sets of sizes $u_1,\ldots,u_r$ with $u=\sum u_i>v/2$. Use the product of their symmetric groups. It preserves the summand. Decompose each internal representation under this subgroup. In the $i$th factor every constituent for the group on $u_i$ letters has a diagram inside $\xi_i$ by restriction. It has at most $H$ rows and width less than $J$, hence dimension at least $(u_i/(2eJ))^{u_i}$ by the hook formula.

For a fixed irreducible module $W$ of a finite group and any $V$, the fraction of $W\otimes V$ occupied by a prescribed one-dimensional character is at most $(\dim W)^{-2}$. Indeed every contributing copy in $V$ uses $\dim W$ dimensions. Apply this bound to each of the disjoint groups on each tuple of constituents, then average. The fraction is at most
$$
             \prod_{u_i>0}(2eJ/u_i)^{2u_i}
                   \le(2erJ/u)^{2u}\le(4erJ/v)^v .
$$
This proves (4).

**Consequence for Schur functors.** Fix a sufficiently small absolute $\zeta>0$. Use (2). For a column of length $v$ and a degree $r$ with
$$
                 v>\zeta r M/R,\qquad rv\le D,                                \tag{5}
$$
we have $r\le R/\sqrt\zeta$ and $v\ge\zeta M/R$. Here $R=O(\log M)$ and $\log(2R)=o(X)$, including when $R$ stays bounded. Thus $\log(v/J)\ge X/2-o(X)$ and $\log v\ge X-o(X)$. For sufficiently small $\eta$ depending only on $\zeta$, (4) is at most $\exp(-vX/4)$, uniformly in (5).

For $i+j=r$ define $V_{ij}=\operatorname{Sym}^i U\otimes\operatorname{Sym}^j Y$. In extracting final diagrams of heights at most $H$, we can bound
$$
        \bigwedge^v V_{ij}\ \preceq\
              e^{-vX/4}\ U^{\otimes iv}\otimes Y^{\otimes jv}.                  \tag{6}
$$
The inequality concerns multiplicities, including after tensoring by any further polynomial characters with nonnegative multiplicities. Embed $V_{ij}$ in ordered tensors. Regroup $v$ copies into $r$ blocks of size $v$ and apply Schur–Weyl duality in each block. Taking the exterior power selects sign under simultaneous permutation of the copies. The ordered tensor has coefficient $\prod f^{\gamma_t}$ for the same tuple of block diagrams. Every block diagram must lie inside the corresponding final diagram by the Littlewood–Richardson rule. Thus (4) applies before multiplying out the block characters. This also proves (6) for a product of columns, with the product of the bounds.

## 3. The character as a sum over diagrams

Work in either orientation $(n,f)=(a,b),(b,a)$. Let $\alpha$ consist of the positive entries of $(\lambda_i-c)_{3\le i\le n}$, and $\beta_n$ of the reversed positive deficits. Then $|\alpha|+|\beta_n|=D_n$ and $\beta_b=(c^g,\beta_a)$. Put
$$
 A_l=1+q+\cdots+q^{l-1},\qquad F_{ij}=f-c+1-i+j,\qquad
 G(k)=h_k[A_{F_{00}}]=\prod_{t=1}^k\frac{1-q^{f-c+t}}{1-q^t}.
$$
We use $A_l$ as an alphabet. The [mixed character identity](../mixed-center/Mixed.md) in the form of [equation (34)](../fixed-columns/Fixed.md#11-an-estimate-independent-of-the-width-near-rectangles) gives the coefficient of $q^{B-c}z^n s_\alpha(U)s_{\beta_n}(Y)$ in
$$
 \begin{split}
 (1-q)&\prod_{u\in U}(1-u)(1-u/q)
       \prod_{y\in Y}(1-y)(1-qy)\prod_{u,y}(1-uy)\\
 &\hspace{14mm}\cdot
             \prod_{i,j\ge0}\mathcal A_c[z A_{F_{ij}}\otimes V_{ij}].
 \end{split}                                                                   \tag{7}
$$
Here $\mathcal A_c$ denotes the full symmetric algebra for even $c$ and exterior algebra for odd $c$. In the mixed identity the positive alphabet is $(1,q,U)$. The first two letters account for $A_{F_{ij}}$ at degrees $(i,j)$. The remaining binary Weyl factors give $1-q$ and the two factors per $u$. Homogeneity determines the first row. In (2) we have $B>c$ eventually, $2+H\le n$ and $F_{ij}=a+o(a)$ for all relevant degrees $i+j\le D$. For odd $c$ at least $n-D$ positions come from $(0,0)$, forcing degree at least $\binom{n-D}2-D>B-c$. This proves the vanishing assertion.

Suppose $c$ even. A list $\rho$ contains one diagram $\rho_{ij}$ for each $i+j>0$. Empty diagrams are implicit. Write
$$
 \begin{gathered}
 h_{ij}=|\rho_{ij}|,\qquad k=n-\sum h_{ij},\qquad
 m_\rho=[s_\alpha(U)s_{\beta_n}(Y)]\prod_{i+j>0}s_{\rho_{ij}}[V_{ij}],\\
 P_\rho=G(k)\prod_{i+j>0}s_{\rho_{ij}}[A_{F_{ij}}].
 \end{gathered}                                                               \tag{8}
$$
We only need $m_\rho>0$. Consequently $\sum(i+j)h_{ij}=D_n$ and $k\ge n-D$. The two singleton diagrams $\rho_{10},\rho_{01}$ lie in $\alpha,\beta_n$, respectively.

**Exact grouping.** In the three groups $10,01,11$ use the respective lists of letters
$$
                    (1,q^{-1}),\qquad(1,q),\qquad(1).                           \tag{9}
$$
Introduce $w$ and replace each corresponding $s_\tau[A_F]$ in (8) by $s_\tau[A_F-wC]$, with $C$ its list in (9). The minus denotes virtual subtraction, so subtracting $x$ gives
$$
              s_\tau[A-x]=
           \sum_{\tau/\sigma\ \mathrm{vertical}}(-x)^{|\tau/\sigma|}s_\sigma[A]. \tag{10}
$$
A vertical strip has at most one box in each row. In the resulting product of nonempty groups replace $w^j$ linearly by $G(k+j)$. Denote the result by $Z_\rho$. Then the multiplicity is exactly
$$
                  \sum_\rho m_\rho [q^{B-c}](1-q)Z_\rho .                       \tag{11}
$$
Indeed Cauchy with the alphabet $z A_F-C$ includes precisely the exterior factors of (7) on $V_{ij}$. Factoring $z^{h_{ij}}$ sets $w=z^{-1}$. Thus crossing letters cost no site, explaining the increase of the empty count in (11).

## 4. The positive approximation

A list is short if every nonempty diagram of degree $r=i+j$ has height at most $\zeta r M/R$. The singleton diagrams are automatically short since $HR/M=Re^{-X}=o(1)$. For $d_{10}=d_{01}=2$, $d_{11}=1$ and other $d_{ij}=0$, set
$$
             P_\rho^\circ=G(k)\prod_{i+j>0}
                   s_{\rho_{ij}}[q^{d_{ij}}A_{F_{ij}-d_{ij}}],
       \qquad C_\rho=[q^{B-c}](1-q)P_\rho^\circ.                              \tag{12}
$$

**Proposition 4.** Under (2), with $\zeta$ sufficiently small and then $\eta$ sufficiently small, in either orientation the multiplicity is
$$
                    (1+o(1))\sum_{\rho\ \mathrm{short}}m_\rho C_\rho,           \tag{13}
$$
where every displayed $C_\rho$ is positive eventually. The errors are uniform in the lists. The sum includes the list using only the two singletons $\alpha,\beta_n$.

We prove the proposition in Sections 4 through 8. The shifts in (12) delete the first letters of three scalar alphabets. There are two issues with making these deletions directly in (11). The empty count depends on $j$, and $q^{-1}$ is not the second letter of the positive alphabet.

**Scalar estimates.** Put $q_0=e^{-1/L}$ and $\mu=-\partial_t\log P_\rho^\circ(e^{-t})$, $V=\partial_t^2\log P_\rho^\circ(e^{-t})$ at $t=1/L$. For every short list there is an $L$ such that
$$
            c_0 M/R\le L\le C_0 M,\quad \mu=B-c,\quad
            c_1 L^3\le V\le C_1(L^3+D L^2),                                  \tag{14}
$$
with absolute positive constants independent of $\zeta\le1/4$. At that radius,
$$
       C_\rho\sim
          \frac{q_0^{-(B-c)}(1-q_0)P_\rho^\circ(q_0)}{\sqrt{2\pi V}} .           \tag{15}
$$
The same bounds on $V$ hold throughout the interval in (14).

Here are details to ensure uniformity. For $N(\tau)=\sum_i(i-1)\tau_i$ and content $j-i$ in box $(i,j)$, use
$$
 s_\tau[A_F]=q^{N(\tau)}
           \prod_{\square\in\tau}
           \frac{1-q^{F+\operatorname{ct}(\square)}}
                {1-q^{\operatorname{hook}(\square)}} .                          \tag{16}
$$
The total initial exponent in (12) is at most $\zeta M D/(2R)+2D\le B/4$ eventually, by summing over columns. On the complex disk of radius $1/(2L)$ about $1/L$, each log factor $\log(1-e^{-jt})$, $j\ge1$, has derivatives of orders $s=1,2,3$ bounded by $O(L^s)$ by the geometric series. Thus the extra boxes beyond $G$ cost $O(DL^s)$ after removing the initial exponent.

Both sides of the empty rectangle are $a+o(a)$. For $1\ll L=o(a)$ its mean and variance have orders $L^2,L^3$ and the third derivative is $O(L^4)$. These estimates follow by summing the denominator derivatives, using $[L,2L]$ for lower bounds and exponential decay past $2L$. The log numerator is $O(a e^{-a/(3L)})=o(L)$ on the disk, with correspondingly smaller derivatives on a disk of half the radius. Variances add and all factors are positive polynomials in the sense of nonnegative coefficients. Small and large absolute multiples of $M/R$ and $M$ respectively bracket the desired mean. This proves (14).

On $q=q_0 e^{\mathrm i\theta}$, $|\theta|\le\pi$, the empty factor alone satisfies
$$
      |G(k)(q)|/G(k)(q_0)
         \le C_2\exp\{-c_2 L\min(1,L^2\theta^2)\}.                              \tag{17}
$$
This holds also for every empty count in (11). Sum $1-\cos(j\theta)$ on $[L,2L]$ in the denominator, using the quadratic bound for small $L|\theta|$, Riemann sums on compact intervals away from zero and the geometric sum for large $L|\theta|$. The numerator costs $\exp(o(L))$ globally and $\exp(o(L^3)\theta^2)$ near zero by the derivative bounds. This is the empty rectangle case of the [scalar estimate](../fixed-columns/Fixed.md#3-scalar-estimates).

Call $|\theta|\le L^{-7/5}$ central. On this arc the cubic error in the log expansion is $O((1+D/L)L^{-1/5})=o(1)$ since $D/L=O(R^2)$ and $R=O(\log M)$. The linear term cancels after coefficient extraction, and $(1-q)/(1-q_0)=1+o(1)$. Outside this arc (17) saves $\exp(-\Omega(L^{1/5}))$ and the other factors cost at most their real values. Gaussian integration proves (15). At any radius in (14), the absolute integral of a product of the empty factor and nonnegative factors, including $1-q$ in the extraction, is bounded by its real product times
$$
                C_3 q_0^{-(B-c)}(1-q_0)L^{-3/2}.                               \tag{18}
$$
Indeed $|1-q|/(1-q_0)\le1+O(L|\theta|)$. Relative to (15) this crude integral bound costs at most $O(R)$ for the same real product.

## 5. Two estimates for the deleted letters

Throughout this section use (14) and a length $F=a+o(a)$. Write $d(\tau)=f^\tau/|\tau|!$. If $\tau$ has height $l$ and $\sigma$ is obtained by removing one box then, at $q_0$,
$$
             \frac{s_\sigma[A_F]}{s_\tau[A_F]}
         \le \frac{2e^{l/L}}{L}\frac{d(\sigma)}{d(\tau)}.                         \tag{19}
$$
The change in $N$ costs at most $e^{l/L}$, the missing numerator at most two, and the deleted hook contributes $1-q_0\le 1/L$. For each hook shortened from $u$ to $u-1$ the cost is at most $u/(u-1)$ by monotonicity of $(1-e^{-x})/x$. Their product is the displayed ratio of $d$ values. In particular, when $l\le L/10$, summing over all successive paths removing $j$ boxes costs at most $(3|\tau|/L)^j$ by branching.

**Vertical strips.** For any fixed $A>0$, if $l/L$ is sufficiently small depending only on $A$, then
$$
       \sum_{\tau/\sigma\ \mathrm{vertical}}
             A^{|\tau/\sigma|}s_\sigma[A_F](q_0)
                \le s_\tau[A_F](q_0)\exp(6A|\tau|/L).                           \tag{20}
$$
Indeed for $z\ge0$, $zl<1$,
$$
       \sum_{\tau/\sigma\ \mathrm{vertical}}
        z^{|\tau/\sigma|}\frac{d(\sigma)}{d(\tau)}
                 \le\prod_j(1-z\tau'_j)^{-1}.
$$
This is [the single inverse factor inequality](../short-suffix/Dual.md#2-a-single-inverse-factor) applied to $\tau'$ and transposed. For a direct verification, the coefficients on the left are the signed falling factorial coefficients $E_j$ defined by
$$
         \prod_{i=1}^l(x-\tau_i-l+i)
              =\sum_{j=0}^l(-1)^j E_j\,(x)_{\downarrow l-j}.
$$
To see this, apply the determinant for the Vandermonde at the $l$ points $\tau_i+l-i$ and one additional point $x$, in the monic falling factorial basis. In the minor omitting degree $l-j$, the first $j$ column degrees increase by one relative to $l-1,\ldots,0$. Dividing by the Vandermonde at the first $l$ points gives $[s_\tau]e^{p_1}e_j/d(\tau)$ by Weyl extraction, as required by Pieri. Padding with zeros does not change these coefficients. Add columns from shortest to longest, padding to the next height $m$ before each addition. Translation $x\mapsto x-1$ replaces $E_j$ by $\sum_{k\le j}E_k(m-k)_{\downarrow j-k}\le\sum_{k\le j}E_k m^{j-k}$. This proves the inequality. Now apply (19) along one path per strip with $z=3A/L$, using $zl\le1/2$. This gives (20).

Take $\zeta$ small enough that (20) holds for $A=8$ in the three special groups of a short list. This is possible since their heights are at most $2\zeta M/R$ and $c_0$ is independent of $\zeta$. The bound iterates over any fixed number of deletions. Also, uniformly in short lists at any radius in (14),
$$
              1\le P_\rho(q_0)/P_\rho^\circ(q_0)\le e^{O(D/L)}.                 \tag{21}
$$
For (21) use (16) in the three groups. The shift costs $\exp(O(D/L))$ and the change in each numerator costs $\exp(O(1/L))$ since its exponent is at least $a-o(a)$.

**The empty count.** For short lists replace $G(k+j)$ by $G(k)$ in (11), thus setting $w=1$. On the whole circle the ratio minus one has modulus at most
$$
                   C_4 j e^{-a/(2L)}2^j,\qquad j\ge1,
$$
by telescoping the $j$ new factors in the product for $G$. Absolute values of all the letter weights are at most two. We can absorb $j2^j$ and these weights in (20) with $A=8$, retaining $G(k)$ for (17). By (18), (20) and (21) the resulting coefficient error divided by $C_\rho$ is
$$
                     O(R)\exp\{-a/(2L)+O(D/L)\}=o(1),                           \tag{22}
$$
since $D=o(a)$, $a/L\gg a/M\to\infty$ and $R=o(a/M)$. After the replacement the groups $01,11$ are exactly as in (12).
## 6. One letter outside the alphabet

Let $\tau=\rho_{10}$ have height $l$, write $N=F_{10}-1$, $b_i=\tau_i+l-i$, $x_i=q^{b_i}$ and $Q=q^{N-l}$. Define $F(z)=s_\tau[A_N-z]$. After setting $w=1$ the group $10$ is $q^{|\tau|}F(q^{-2})$, while (12) uses $q^{|\tau|}F(1)$.

**Lemma 5.** With the empty case interpreted as one, the following is a rational function identity.
$$
 \frac{F(z)}{F(1)}=
 \prod_{j=0}^{l-1}\frac{zq^{-j}-Q}{q^{-j}-Q}
 \sum_{k=0}^l e_k(x_1^{-1},\ldots,x_l^{-1})
              \prod_{j=0}^{k-1}\frac{1-zq^{-j}}{zq^{-j}-Q}.                    \tag{23}
$$

By (16), apart from factors depending only on $N,l$, $s_\tau[A_N]$ is the Vandermonde in the $x_i$ times
$$
               \prod_i\frac{\prod_{j=1}^{N-l+b_i}(1-q^j)}
                                  {\prod_{j=1}^{b_i}(1-q^j)}.
$$
This follows also by principal specialization of the Weyl determinant. For a row shortened by one, the prefactor changes by $(1-x_i)/(1-Qx_i)$ and $x_i$ becomes $q^{-1}x_i$. Thus (10) is a determinant with rows obtained by subtraction. Invalid choices give equal rows in the Vandermonde before subtraction. Clearing $1-Qx_i$ from each row gives entries
$$
             x_i^j\big((1-zq^{-j})+(zq^{-j}-Q)x_i\big),\qquad 0\le j<l.
$$
To get distinct exponents one must take the first summand through column $k-1$ and the second thereafter. The missing exponent $k$ gives $e_{l-k}(x)$ times the original Vandermonde by the alternant formula. At $z=1$ only $k=0$ survives. Division gives (23).

Set $L_-=c_0 M/R$ with $c_0$ as in (14). Call a short list wide if $\tau_1>X L_-/8$, using zero for the empty shape. For every other short list use (23) at $z=q^{-2}$. The initial product differs from one by $O(H/L)$ on the central arc since $|Q|=o(1)$ and $H=o(L)$. The $k$th summand for $k\ge1$ has modulus at most
$$
           \frac{(H e^{X/8+H/L})^k}{k!}
                       (C_5/L)^k(k+1)! .                                      \tag{24}
$$
Indeed $|1-q^{j+2}|\le (j+2)|1-q|$ and $|1-q^{N-l+j+2}|$ is bounded below. The series after the constant is $o(1)$ since $H/L\le R e^{-X}/c_0$. Thus the scalar on the central arc equals $P_\rho^\circ(1+o(1))$ after the empty count replacement. On the complement (20) and (21) allow a cost of $\exp(O(D/L))$ against (17), negligible even after division by (15). Together with (22) this proves
$$
             [q^{B-c}](1-q)Z_\rho=(1+o(1))C_\rho                              \tag{25}
$$
for short lists which are not wide. We next show why the long rows excluded here have negligible total weight.

## 7. Moving a horizontal strip

Write $\mathcal C=\sum_{\rho\ \mathrm{short}}m_\rho C_\rho$. We show
$$
   \sum_{\rho\ \mathrm{wide}}m_\rho
       \big(C_\rho+|[q^{B-c}](1-q)Z_\rho|\big)=o(\mathcal C).                   \tag{26}
$$
The definitions of short and wide are independent of the individual radii. This matters because we estimate each contribution at the radius of a different list.

Choose a large absolute $A_0$ and $P=\lceil A_0 R^2\rceil$. For each wide list some $P\le r\le2P$ has $r h_{r0}\le L_-/10$, by $\sum r h_{r0}\le D$ and $D/L_-\le R^2/c_0$. Take the first such $r$. Choose $A_0$ also large enough that $r>R/\sqrt\zeta$ and $r\ge100$. Write
$$
          t=\lfloor L_-/r\rfloor,\qquad w=rt,\qquad \psi=\rho_{r0}.
$$
Uniformly $t\gg M/R^3$. Remove one box from each of the last $w$ columns of $\tau=\rho_{10}$, giving $\sigma$. This is a horizontal strip and leaves every changed row of length at least $X L_-/9$ eventually. Indeed they are the rows crossing the last $w$ columns and the new row lengths are at least $\tau_1-w$. We have
$$
 \mathbf S_\tau U\ \subseteq\ \mathbf S_\sigma U\otimes\operatorname{Sym}^w U,
 \qquad
 \operatorname{Sym}^w U\ \subseteq\
          \operatorname{Sym}^t(\operatorname{Sym}^r U).
$$
The second inclusion follows by splitting a completely symmetric tensor into equal blocks. Pieri on $\operatorname{Sym}^r U$ now bounds $m_\rho$ by the sum of the multiplicities for lists with $\sigma$ at $10$ and $\psi^+$ at $r0$, where $\psi^+/\psi$ is a horizontal strip of size $t$. All other nonempty diagrams stay fixed and the empty count increases by $w-t$. Every receiving list with positive multiplicity is short, since (5) is impossible in degree $r$.

**Scalar cost.** Use the radius $L$ of each receiving list. By (19) in reverse and $|\psi^+|\le 2L_-/r$, the gain at $r0$ in the unshifted real scalar is at least
$$
               (L/(3|\psi^+|))^t\ge 2^t .
$$
The empty factor increases. We claim that the cost at the singleton satisfies
$$
                   \log\frac{s_\tau[A_{F_{10}}]}{s_\sigma[A_{F_{10}}]}
                               \le o(t)                                      \tag{27}
$$
at $q_0$. The initial power and numerator in (16) can only reduce this ratio. Unchanged rows have hooks weakly increased on returning to $\tau$, and therefore cost at most one. For a changed row of new length $m$ in $\sigma$, its hooks run between the ordinary row hooks and those hooks plus $H$. Set $p_j=-\log(1-e^{-j/L})$. The log cost in this row is at most
$$
        \sum_{j\ge1}p_j-\sum_{j=1}^m p_{j+H}
             \le O\big(H\log(eL/H)+L e^{-m/L}\big).                            \tag{28}
$$
Indeed $1-e^{-j/L}\ge j/(2L)$ for $j\le H$ and $m/L\ge c_0 X/(9 C_0 R)\to\infty$. There are at most $9D/(X L_-)=O(R^2)$ changed rows. The first term in (28) is $O(M e^{-X}(1+X))$. For the second, $R^5\exp(-c_0 X/(9 C_0 R))\to0$ by taking $\eta$ sufficiently small in (2), also when $R$ stays bounded. These estimates give (27).

For $C_\rho$ and the absolute contribution from (11), (18), (20) and (21) permit the unshifted real scalar times $\exp(O(D/L))$, with the common coefficient factors in (18). For (11) use $G(k+j)(q_0)/G(k)(q_0)\le2^j$ and (17) for the actual empty count. The same cost covers converting the receiving product to (12). Thus relative to each receiving coefficient (15), the total scalar ratio is at most
$$
                   O(R)\exp(O(R^2)+o(t))\,2^{-t}.
$$
For a fixed receiving list there are at most $2P$ choices of $r$ and at most $\exp(O(\sqrt D))$ choices for the two old diagrams. The latter bound follows by evaluating the partition product at $e^{-1/\sqrt D}$ and expanding its logarithm, which is at most $\sqrt D\sum_{j\ge1}j^{-2}$. Since $\sqrt D+R^2=o(t)$, summing the ratios proves (26).

## 8. Removing the tall columns

It remains to bound the lists outside the short sum. In each such list remove all columns satisfying (5), leaving diagrams $\bar\rho_{ij}$. These are initial columns in their respective diagrams. Neither singleton changes in this removal. Record the group $(i,j)$ and length $v$ of every removed column, in a fixed order. Put
$$
                     V_0=\sum v,\qquad W_0=\sum (i+j)v .
$$
In particular $V_0\ge\zeta M/R$ and $W_0\le (R/\sqrt\zeta)V_0$.

**Transverse multiplicity.** A Schur module on $V_{ij}$ embeds into the tensor product of the remaining Schur module and the exterior powers for the removed columns, by repeated vertical Pieri. Apply (6) to these exterior powers. Restore the ordered letters to the two singletons by successively adding boxes, using $iv$ positive and $jv$ deficit letters per column. With one term per pair of paths, this gives
$$
                   m_\rho\le e^{-V_0 X/4}\sum_{\mathrm{paths}} m_{\rho^+}.        \tag{29}
$$
We fix the order of the letters on each side once for the record. The new empty count is $k+V_0-W_0\ge n-D$. All receiving lists with positive multiplicity are short, since each final singleton lies in the prescribed output and the other diagrams were shortened to the cutoff.

**Scalar factors.** Work at the radius of each receiving list. To bound the scalar of (11) absolutely, apply (20) at every short special group, including the original singletons. Use (17) on each term and allow a factor $2^j$ for the change $G(k)\mapsto G(k+j)$ at $q_0$. In the groups with removed columns, scalar Pieri gives
$$
         s_{\rho_{ij}}[A_F]\le s_{\bar\rho_{ij}}[A_F]
                                       \prod_{v\ \mathrm{removed}} e_v[A_F]      \tag{30}
$$
at the real point. There is one qualification if $11$ has a removed column. Its letter in (9) shortens the original diagram by an arbitrary vertical strip. Let $v$ be the first column length. After a strip of size $u$ the result is obtained from the diagram with that first column deleted by adding a vertical strip of size $v-u$. Thus the sum over all these shortened shapes is bounded by the same product with the first $e_v$ replaced by
$$
                  \sum_{u=0}^v 2^u e_{v-u}[A_F]\le 2^v\exp(A_F(q_0)),
$$
including its share of the empty count change. The sum over shapes at fixed $u$ uses Pieri with multiplicity one. This avoids applying a small-height estimate to the removed column.

For all other removed columns $e_v[A_F]\le\exp(A_F(q_0))$ and $A_F(q_0)\le 2L$. The number of columns is at most $R V_0/(\zeta M)$. Thus these charges together cost $\exp(O(R V_0))$. Changing from the receiving empty count to the old one costs at most $2^{W_0}$. Apart from the two singleton ratios, (18), (20), (21) and (30) bound the original coefficient in absolute value relative to the receiving $C_{\rho^+}$ by
$$
                    O(R)\exp\big(O(R^2+R V_0+W_0)\big).                        \tag{31}
$$

**Sum over paths.** For a fixed record and receiving list the old nonsingleton diagrams are determined. Sum both singleton ratios over all inverse paths, including every possible old singleton shape. The branching bound after (19) gives at most $(1+3D/L)^{W_0}$. Combining (29) and (31) gives a total relative bound for this record of
$$
    O(R)\exp\{-V_0 X/4+O(R^2+R V_0\log(2R))\}\le e^{-V_0 X/8}                   \tag{32}
$$
eventually, by reducing $\eta$ once more. All implied constants were chosen independently of $\eta$ after fixing $\zeta$. There are at most $D R/(\zeta M)=O(R^2)$ columns in any record. Specifying their groups and lengths costs only $\exp(O(R^2\log(2D)))$ possibilities. This is negligible against (32). We have bounded the total absolute contribution of the excluded lists by $o(\mathcal C)$. Together with (25) and (26) this proves Proposition 4.

## 9. Adding the missing rectangle

Take a short source list in (13). Change only its deficit singleton $\rho_{01}=\tau$, replacing it by $\widehat\tau=(c^g,\tau)$. This is defined since $\tau\subseteq\beta_a$. The new list is short since $\ell(\widehat\tau)\le H$. It has the same multiplicity, because $\beta_b/\widehat\tau$ is a translate of $\beta_a/\tau$. Pair the remaining deficit character with the skew Schur function to see equality for every term of the other factors. The map is injective.

At the target radius in (14) compare the real products (12). The two empty side lengths decrease by $g$ and $(c-1)g$. This costs a log loss of $O(gc e^{-a/(2L)})$ by the formula for $G$ and its symmetry. For the original nonempty boxes all hooks are unchanged. Alphabet lengths decrease by $g$, and old boxes of $\tau$ also lose $g$ in content. Their combined log numerator loss is $O((gD/L)e^{-a/(2L)})$ by (16). New boxes lose at most $O(gc e^{-a/(2L)})$ in log numerators. The initial powers including the shift by two cost $(g|\tau|+2gc)/L$. The new denominator hooks contribute at least
$$
       g\sum_{j=1}^c -\log(1-e^{-(H+c-j)/L}),                                   \tag{33}
$$
since the final height is at most $H$. Here $H/L=o(1)$.

If $c\le L$, (33) is at least a fixed positive multiple of $gc$. For bounded $c$ it is also at least $gc\log(L/(H+c))$. All losses are $o(gc)$ using $|\tau|\le cH$ and $D=o(a)$. If $c>L$, the last $\lfloor L\rfloor$ terms alone give a fixed positive multiple of $gL$. All losses are $o(gL)$ since $D/L=O(R^2)=o(L)$, $c\le D$ and $(D/L)e^{-a/(2L)}=o(1)$.

**Passage to coefficients.** At the target radius use (15) for the target and the absolute integral for the source. The proof of (15) gives the same Gaussian upper bound with the source variance there, since the linear term in the exponent has modulus one after exponentiation. In fact
$$
                  V_{\rm target}\le V_{\rm source}+O(L^3+gc L^2).
$$
Both empty variances are $O(L^3)$, old denominator hooks are identical and new hooks cost $O(L^2)$ each. All nonempty numerator variances in absolute value total $O(D a^2 e^{-a/(2L)})=o(L^3)$ by $D=o(a)$. Consequently the upper bound for the source costs at most an extra factor $O(\sqrt{1+gc/L})$ in the comparison.

For $c\le L$ this factor is absorbed by the exponential gain from (33) whenever $gc\to\infty$. For bounded $gc$ the logarithmic bound in (33) tends to infinity. For $c>L$ the gain is exponential in $gL$ while $gc/L\le D/L=O(R^2)$. Thus the ratio of target to source coefficients tends uniformly to infinity. Sum over the injection and use (13) to prove Theorem 1.

## 10. Size of the gain

**Corollary 6.** Under (2) for even $c$, there is an absolute $\kappa>0$ such that eventually
$$
                 \log(T/S)\ge
                      \kappa gc\log\left(1+\frac{M}{R(H+c)}\right).              \tag{34}
$$
If $R(H+c)=o(M)$ one can take the sharper lower bound
$$
                   gc\left(\log\frac{M}{R(H+c)}-O(1)\right).                    \tag{35}
$$

Indeed take first $c\le L$ at the receiving radius. Put $x=(H+c)/L\le2$. On $(0,2]$, $-\log(1-e^{-x})$ is at least an absolute positive multiple of $\log(1+1/(c_0x))$, by continuity and the limit of their ratio at zero. Apply this to all $gc$ new hooks using $L\ge c_0 M/R$. For $c>L$ the right side of (34) without $\kappa$ is at most $gM/R\le gL/c_0$. Thus the estimates of Section 9 give (34) after decreasing the absolute constant. The losses there are negligible against the hook gain, including along bounded $gc$ sequences. For (35) simply use $1-e^{-x}\le x$ on each hook and absorb the constants in Section 9. Both bounds are uniform before summing over the injection, and the relative error in (13) costs $o(1)$ in the logarithm.

In the example of Section 1, $M/R\asymp a(\log\log a)^2/(\log a)^2$ and $c\gg M/R$ with $cR/M\to\infty$. Thus for some absolute $k>0$ the gain satisfies
$$
              T\ \ge\ S\exp\left(k\,\frac{a(\log\log a)^2}{(\log a)^2}\right)
                     \quad\text{eventually}.
$$

**Why the wide lists matter.** Even a single row of length $h$ can make the deleted alphabet negative. In Lemma 5,
$$
                  s_{(h)}[A_N-q^{-2}]
            =h_{h-1}[A_N]\left(\frac{1-q^{N+h-1}}{1-q^h}-q^{-2}\right)
$$
for $h\ge1$. At real $0<q<1$ the parenthesis is negative for all large enough $h$ at fixed $q,N$. The horizontal strip argument permits this failure at individual diagrams by bounding their aggregate contribution.

**Scope.** The row restriction enters twice. It keeps the one-letter determinant close to its value at a genuine deletion and forces a dimension loss for tall alternating columns. Many changes of size one can violate that restriction even at a modest total deviation. The proof gives no numerical onset and leaves the unrestricted ordinary conjecture open.
