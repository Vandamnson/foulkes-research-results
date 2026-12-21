# Three long rows in ordinary Foulkes multiplicities

Research draft of 20 December 2026. Independent review and formal verification are pending.

We propose the ordinary comparison when the third row occupies a fixed positive share of the diagram. The main estimate follows the differences between top and bottom rows under restriction. An exact sum over interlacing integers controls the loss of these differences. This supplies the additional decay needed to sum over transpositions when many rows of intermediate size are present.

## 1. The third row

Let $1\le a<b$, $\lambda\vdash ab$ and work over $\mathbb C$. Write
$$
               S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** Fix $\delta>0$. For sufficiently large $b$, uniformly in $a,\lambda$,
$$
                    \boxed{\quad \lambda_3\ge\delta ab
                              \quad\Longrightarrow\quad T\ge S.\quad}      \tag{1}
$$
Under this hypothesis, given a fixed $B>1$, if $b\le Ba$ and $\ell(\lambda)\le a$, then for sufficiently large $a$,
$$
                              T\ge a^{(b-a)/2}S>0.                 \tag{2}
$$
No numerical onset is claimed. In particular, a sequence of counterexamples with $b\to\infty$ would have $\lambda_3/(ab)\to0$. This leaves both the first two rows and the total area below them largely undetermined.

**Theorem 2.** For each fixed $\delta>0$ there is a fixed integer $Q$ such that for sufficiently large $b$,
$$
     \boxed{\quad \lambda_1\ge\delta ab,\qquad \lambda_Q\ge b a^{1/3}
                           \quad\Longrightarrow\quad T\ge S.\quad}
$$
This second criterion allows the second share to tend to zero. Together, the two results would force a sequence of counterexamples with first share bounded below to have third share tending to zero and fewer than $Q$ rows reaching $b a^{1/3}$.

Two earlier drafts cover [a fourth row of positive share](../four-long-rows/Four.md) and [a third row of positive share with a square-sum condition](../intermediate-rows/Comparison.md). To see the difference, put $b=a+1$ and divide half the area among three equal rows up to rounding. Divide the remaining area equally up to rounding among $\lfloor\log\log a\rfloor$ more rows. The fourth share tends to zero and the sum of squared parts below any fixed row is of order $a^4/\log\log a$. The [clipped variance test](../clipped-variance/Clipping.md) also misses these diagrams, since its statistic is $O((\log b)^{80}\log\log b)$.

## 2. The trace problem

For a partition $\omega$ of $nd$ with at most $n$ rows, let $D_n(\omega)$ be the dimension of $\mathbf S_\omega\mathbb C^n$, $K_n(\omega)$ the dimension of its weight $(d^n)$ and $\chi_\omega(\pi)$ the trace of a coordinate permutation on that weight. Write $k$ for the number of moved sites and $r=n-\#\mathrm{cycles}(\pi)$ with fixed points counted. Thus $k/2\le r\le k$. By matrix Cauchy and maximality of the balanced weight,
$$
      [s_\omega]h_n[h_d]=\frac1{n!}\sum_\pi\chi_\omega(\pi),\qquad
                D_n(\omega)/K_n(\omega)\le(Cd)^{n-1}.              \tag{3}
$$
The latter bound counts weak compositions, using two-coordinate strings for maximality.

With three parts of positive share [the previous trace estimate](../four-long-rows/Four.md#2-a-trace-estimate-with-a-cycle-count) gives $|\chi|/K\le d^{-(2-\epsilon)r}$ for any fixed $\epsilon>0$. Even a single transposition has order $n^2$ choices. We need a gain in the exponent.

**Proposition 3.** For each $\delta>0$ and fixed $D\ge4$ there is a fixed integer $Q\ge100$ such that, for sufficiently large $d$, $d^{9/10}\le n\le d^2$ and
$$
               \omega_1\ge\delta nd,\qquad \omega_Q\ge n d^{1/3},
$$
one has
$$
                \frac{|\chi_\omega(\pi)|}{K_n(\omega)}
                    \le d^{-Dk}\qquad (k\ge2).            \tag{4}
$$
Consequently the multiplicity is $(1+o(1))K_n(\omega)/n!>0$, by summing over at most $n^k$ permutations of support $k$.

The proof has two parts. First we retain spread in the rows below the first at a smaller rank. Then a formula for the degree cap and a bound for the Schur character on the tail provide the extra power in (4). The proof uses absolute values throughout. For the remaining diagrams we will use the earlier square-sum argument, which treats signs in the permutation sum.

## 3. An exact sum on an interlacing box

For strictly decreasing integers $X_1>\cdots>X_h>0$ set $X_{h+1}=0$. Write $\Delta(z)=\prod_{i<l}(z_i-z_l)$ and $(z)_u=z(z+1)\cdots(z+u-1)$ with $(z)_0=1$. For integers $M\ge0$,
$$
   \sum_{X_{i+1}\le z_i<X_i}\Delta(z)\prod_{i=1}^h(z_i+1)_M
       =\frac{\Delta(X)\prod_{i=1}^h(X_i)_{M+1}}
                    {\prod_{l=1}^h(M+l)}.                         \tag{5}
$$
Indeed the summand is the determinant with entries $(z_i+1)_{M+h-l}$, since removing the common row factors leaves monic polynomials of consecutive descending degrees. Sum each row using
$$
       \sum_{z=v}^{w-1}(z+1)_l=\frac{(w)_{l+1}-(v)_{l+1}}{l+1}.
$$
Adding successive rows from the bottom removes the subtracted terms. Factoring the resulting determinant gives (5).

Normalize the summands in (5) to a probability measure. If $B\ge M$ is positive and $1\le g\le M$ is an integer, then
$$
    \mathbb E\prod_{i=1}^h\left(\frac{X_i+B}{z_i+B}\right)^g
       \le \prod_{l=1}^h\frac{M+l}{M-g+l}
       \le \exp\left(\frac{hg}{M-g+1}\right).                     \tag{6}
$$
For each factor replace the $g$ shifts $B$ by $M-g+1,\ldots,M$. Each quotient increases. The denominators remove the last $g$ factors of $(z_i+1)_M$. Apply (5) at $M-g$ and cancel the added numerator factors.

## 4. The two ends of an ordinary restriction

An ordinary step at rank $j$ samples an interlacing child $\beta$ of $\alpha$ with probability $D_{j-1}(\beta)/D_j(\alpha)$. There is no size condition. In shifted coordinates
$$
            a_i=\alpha_i+j-i,\qquad b_i=\beta_i+j-1-i
$$
the support is the product of integer intervals $a_{i+1}\le b_i<a_i$, and the mass is proportional to $\Delta(b)$.

Choose a positive integer $q$ with $M=j-1-2q>0$. Condition on the middle entries $b_{q+1},\ldots,b_{j-1-q}$. Let $c$ be the floor of their mean. To read the lower end in descending order put
$$
        \widehat a_l=1-a_{j+1-l},\qquad \widehat b_l=-b_{j-l}.
$$
These lists satisfy the same half-open interlacing rule. For $i,l\le q$ write
$$
 \begin{aligned}
 x_i&=a_i-c+j,& x_i'&=b_i-c+j,\\
 y_l&=\widehat a_l+c+j,& y_l'&=\widehat b_l+c+j .
 \end{aligned}
$$

**Lemma 4.** Conditional on the middle entries, for any $1\le h\le q$ and integer $1\le g\le M$,
$$
      \mathbb E\exp\left(g\sum_{i=1}^h\log(x_i/x_i')\right)
                     \le\exp(hg/(M-g+1)),                         \tag{7}
$$
and the same bound holds for $y_l/y_l'$.

**Proof.** Condition further on all entries outside the first $h$. Put $X_i=a_i-c$ for $i\le h$, $z_i=b_i-c$ and use (5) as reference, including its convention $X_{h+1}=0$. The actual last lower endpoint is $a_{h+1}-c\ge0$. On the common support the ratio of actual to reference masses is proportional to
$$
              \prod_{i=1}^h
          \frac{\prod_{l=h+1}^{j-1}(b_i-b_l)}{(z_i+1)_M}.
$$
This is increasing in each $b_i$. Indeed just the middle entries in the log derivative of the numerator give at least $M/(b_i-\bar b)$ by convexity of the reciprocal, where $\bar b$ is their mean. This dominates $\sum_{v=1}^M1/(b_i-c+v)$. All other terms are positive. Extending by zero to the reference support preserves monotonicity. For the reflected lists use center $-c$. It differs from the reflected middle mean by less than one, so the same derivative comparison holds. The last lower endpoint is still nonnegative after centering because the first $h$ child entries lie strictly above the middle even at their lower endpoints.

The reference law is positively associated by the [interlacing box argument](../balanced-flags/Chain.md#3-positive-association). The mixed differences of $\log\Delta$ are nonnegative and the single-variable factors do not affect them. Thus weighting by an increasing likelihood ratio can only decrease the expectation of the decreasing product in (6). Apply that estimate with $B=j$ and remove the additional conditioning. This proves (7).

## 5. A logarithmic measure of spread

Let $\log^+ x=\max(0,\log x)$ and fix $F\ge4$. In rank $j>2q+1$ define
$$
  W_{il}=a_i-a_{j+1-l}+1+2j,\qquad
  T_j(\alpha)=\frac1q\sum_{i,l\le q}\log^+\frac{W_{il}}{Fj}.         \tag{8}
$$
The normalization is $1/q$, so the statistic can be of order $q$ times a logarithm. It is invariant under adding a constant to every part.

**Lemma 5.** In one ordinary step, for positive integers $g$ with $2g\le M=j-1-2q$,
$$
 \log\mathbb E\exp(g(T_j-T_{j-1}))
       \le gq\left(\frac1{M-2g+1}-\frac1j+\frac1{F(j-1)}\right).    \tag{9}
$$

**Proof.** Call a pair active if $W_{il}>Fj$. Inactive pairs contribute a nonpositive difference. For an active pair $W_{il}=x_i+y_l$, and the child numerator in (8) is $W'_{il}=x_i'+y_l'-1$. Hence
$$
 \begin{aligned}
 \log\frac{W_{il}}{Fj}-\log^+\frac{W'_{il}}{F(j-1)}
   &\le\log\frac{x_i+y_l}{x_i'+y_l'}-\frac1j+\frac1{F(j-1)}\\
   &\le\frac{x_i}{x_i+y_l}\log\frac{x_i}{x_i'}
       +\frac{y_l}{x_i+y_l}\log\frac{y_l}{y_l'}-\frac1j+\frac1{F(j-1)}.
 \end{aligned}
$$
For the first line use $W'_{il}+1\le\max(W'_{il},F(j-1))(1+1/(F(j-1)))$ and $\log(1-1/j)\le-1/j$. The second line is concavity of the logarithm.

Condition on the middle entries. Put
$$
       u_i=\frac1q\sum_{l:\ (i,l)\ \mathrm{active}}\frac{x_i}{x_i+y_l},
       \qquad
       v_l=\frac1q\sum_{i:\ (i,l)\ \mathrm{active}}\frac{y_l}{x_i+y_l}.
$$
Both sequences decrease weakly in their index, since the numerators decrease and the active sets are nested. They lie in $[0,1]$, and $\sum u_i+\sum v_l=A$, the number of active pairs divided by $q$. For $u_{q+1}=0$, write the weighted upper sum of logs as a sum of prefix sums with coefficients $u_h-u_{h+1}$. The coefficients add to at most one. By convexity of the log moment generating function, using also the zero prefix, (7) yields
$$
 \log\mathbb E\exp\left(2g\sum_i u_i\log(x_i/x_i')\right)
               \le\frac{2g\sum_i u_i}{M-2g+1}.
$$
The lower sum has the corresponding estimate. Apply Cauchy–Schwarz to combine them, with no independence assumption. The right side of (9) follows first with $A$ instead of $q$. The bracket is positive and $A\le q$, so we can remove the conditioning. The common pair denominator is what gives the coefficient one in front of $1/j$ after averaging.

**Two consequences.** For each fixed small $\eta>0$ take $F$ large enough in terms of $\eta$. At fixed $q$, for all sufficiently large $N$, a restriction from $N$ to $l$ with $N/3\le l<N$ satisfies
$$
                \Pr\{T_l<T_N-\eta q\}\le e^{-c_\eta qN}.          \tag{10}
$$
Indeed sum (9) over $N\ge j>l$, taking $g=\lfloor c_0\eta N\rfloor$. For $c_0$ small and $N$ large, the bracket is at most $C(q+g)/j^2+2/(Fj)$. Its sum is at most $\eta/2$ by first choosing $c_0$ small, then $F$ large and then $N$ sufficiently large compared to $q/\eta$. Use the exponential inequality. Here $c_\eta>0$ is independent of $q$.

A longer restriction is useful at the final step. Suppose $l,H\to\infty$, $l<N$ and $\log(N/l)=o(H)$. Then
$$
         \Pr\{T_l<T_N-qH/100\}\le\exp(-c qlH).              \tag{11}
$$
Use $g=\lfloor l/8\rfloor$ in the same sum. The sum of brackets is at most $C(1+\log(N/l))$, hence less than $H/200$ eventually. All bounds refer to the ordinary law.

## 6. From ordinary paths to balanced paths

We recall the parts of [the four-row argument](../four-long-rows/Four.md#3-moving-the-first-few-rows) that apply to any fixed number of leading rows. A balanced step deletes a coordinate of degree $d$, so the child of rank $m$ has size $md$. On deleting only fixed points of $\pi$, $\chi/K$ is a martingale, by branching, and is bounded by one in absolute value. At each full rank $m$ write $\omega^{(m)}=(L_m,\tau^{(m-1)})$. The tail has rank $m-1$, and its size is unrestricted in the ordinary law.

* By Lemma 3 of that argument, $\omega_1\ge\delta nd$ implies $\omega^{(m)}_1\ge\delta md/2$ except with probability $C_\delta e^{-c_\delta m}$. For this use its proof with one leading part. The test function there detects a single part at least $\delta$ in normalized size.
* From any rank $N+1$ with first part at least $\delta(N+1)d/2$, the probability of a tail path event under balanced restriction is at most $\exp(C_\delta(N+\log d))$ times its ordinary probability. This is [equation (7)](../four-long-rows/Four.md#4-one-change-of-measure), since the first part is forced by total size on every step.

Fix $\eta=1/400$ in (10), and $F$ accordingly. Put $H=\log d$. We will choose $A$ sufficiently large in terms of $\delta,D$, then $q\ge200$ sufficiently large depending on these constants. Set $Q=q+1$. The initial tail under the assumptions of Proposition 3 satisfies
$$
                         T_{n-1}\ge q(H/3-O(1)).                   \tag{12}
$$
Indeed the top $q$ tail entries are at least $nd^{1/3}$ and the last $q$ at most $2d$ when $n$ is large. Here $nd^{1/3}\gg d$ by $n\ge d^{9/10}$.

Let $M_0=\min(n,\lceil A kH\rceil)$. When $n>M_0$, halve the full rank by taking ceilings until the next step would pass $M_0$, ending exactly there. The corresponding tail ratios are at least $1/3$. There are at most $4H$ steps for large $d$. Require the first-part bound above at every starting rank and at $M_0$. The probability of any failure is at most $d^{-(D+3)k}$ by taking $A$ large, with the initial condition automatic when $M_0=n$.

For $c_\eta q>4C_\delta+10$, at a successful parent of tail rank $N$ the change of measure and (10) bound the probability of losing more than $\eta q$ by $e^{-c_\eta qN/2}$, since $N\ge A kH-1$ whenever a split is made. Choose $q$ large enough that the sum of these probabilities is at most $d^{-(D+3)k}$ as well. By (12), outside these exceptional events,
$$
            T_{M_0-1}\ge0.31qH,\qquad
            \omega^{(M_0)}_1\ge\delta M_0d/2 .                     \tag{13}
$$

**One final restriction.** Put $m=\min(n,\lfloor kH/\log H\rfloor)$, so $k\le m\le M_0$ eventually. From a label satisfying (13), use the ordinary law on the tail down to rank $R=m-1$. Except with probability $e^{-c q mH}$, the resulting tail $\rho$ has $T_R\ge0.30qH$. Indeed, when $m<M_0$ apply (11) with $N=M_0-1$, $l=R$, since $\log(M_0/m)=O_A(1+\log\log H)=o(H)$. When $m=M_0$ there is no failure.

On paths lifting to a full balanced label at rank $m$, $|\rho|\le md$. Put $w=\lfloor q/100\rfloor$. Then
$$
       T_R(\rho)\ge0.30qH
              \quad\Longrightarrow\quad
                \rho_w-\rho_{R+1-w}\ge m d^{1/4}.                  \tag{14}
$$
Indeed the pairs in (8) with $i<w$ or $l<w$ contribute at most $2(w-1)(H+O(1))$ by total size. If (14) fails all other pairs contribute at most $q(H/4+O(1))$ together, a contradiction. The distinction between ordinary and balanced paths in this last step will be used in Section 9.

## 7. A character estimate using several gaps

Let $Z$ be a diagonal unitary in rank $R$. Suppose two disjoint sets $I,J$ of eigenvalue indices have all cross distances at least $c_0 d^{-1/32}$, with $|I|\ge c_0 k$ and $|J|\ge c_0 R$. Here $c_0>0$ is a fixed small absolute constant. For fixed $w\ge1$ and $R,d$ sufficiently large, if $\rho_w-\rho_{R+1-w}=h\ge R d^{1/4}$, then
$$
                     |s_\rho(Z)|/D_R(\rho)\le d^{-c_1 w k}          \tag{15}
$$
for an absolute $c_1>0$ independent of $w$.

Use the [flag formula](../balanced-flags/Flow.md#2-the-real-flag). With $V_p$ the first $p$ columns of a Haar unitary, the normalized character is the expectation of the product of $\det(V_p^\ast Z V_p)$ raised to powers $\rho_p-\rho_{p+1}$ with $\rho_{R+1}=0$. Omit all factors outside $w\le p\le R-w$ after taking absolute values, and apply Hölder with weights $(\rho_p-\rho_{p+1})/h$ inside this interval. It suffices to estimate the expectation of each absolute determinant raised to $h$. For $P=V_p V_p^\ast$,
$$
            |\det(V_p^\ast Z V_p)|^h
              \le\exp(-h\|(1-P)ZP\|_{\mathrm{HS}}^2/2)
              \le\exp(-c h d^{-1/16}\|P_{I,J}\|_{\mathrm{HS}}^2).
$$
The first inequality follows from $\log x\le x-1$ on the squared singular values. The squared commutator norm is twice the first displayed squared norm and includes the cross distances squared times $|P_{ij}|^2$. We may replace $P$ by $1-P$ in the last expression, so take $P$ of rank $s=\min(p,R-p)\ge w$.

Take $u=\max(1,\lfloor c_2 k\rfloor)$ indices of $I$ for a sufficiently small absolute $c_2$. Use $I$ for this subset. We recall the integration from the [large-gap estimate](../random-corners/Large-gap.md#2-integrating-a-block) and give the change at middle ranks. Write $P=VV^\ast$ with $V$ a uniform $s$-frame.

**Small ranks.** If $s\le c_3R$ with $c_3$ small enough in terms of $c_0$, retain $L=\lfloor c_0R/2\rfloor$ rows of $J$ and put $G=V_J^\ast V_J$. Conditional on $V_J$, the remaining rows are a uniform $s$-frame in rank $R-L$ times $(1-G)^{1/2}$. Thus
$$
             \|P_{I,J}\|_{\mathrm{HS}}^2
                       \ \stackrel{\mathrm{law}}{=}\
                      \operatorname{tr}(XG(1-G)X^\ast),
$$
where $X$ consists of $u$ rows of that frame. Use $l=s$, $N=L$ in the common estimate below.

**Middle ranks.** If $c_3R<s\le R/2$, retain only $w$ rows of $J$ and put $G=V_J V_J^\ast$ of size $w$. Now the rows outside $J$ are a uniform $s$-frame times $(1-V_J^\ast V_J)^{1/2}$. The matrix $(1-V_J^\ast V_J)^{1/2}V_J^\ast$ has Gram matrix $G(1-G)$. By the invariance of the frame, its product with this matrix therefore has the law of a uniform $w$-frame in rank $R-w$ times $(G(1-G))^{1/2}$. This gives the same display with $X$ now $u$ rows of the $w$-frame. Use $l=w$, $N=s$. Since the adjoint of a Haar unitary is Haar, $G$ has the law of the column Gram matrix of $N$ rows of a uniform $l$-frame in rank $R$.

**Common estimate.** In each case $l\ge w$, $N$ and $R-N$ are bounded below by fixed multiples of $R$, and $l+2u<\min(N,R-N)/2$ for large $R$. Choose $c_3$ first, then $c_2$. The density of $X$ is at most $(CR)^{lu}$ in complex coordinates by the successive sphere densities in the linked block calculation. The ambient rank of its frame exceeds $l+u$. Gaussian integration gives
$$
      \mathbb E\exp(-c h d^{-1/16}\|P_{I,J}\|_{\mathrm{HS}}^2)
         \le (CRd^{1/16}/h)^{lu}\mathbb E\det(G(1-G))^{-u}.
$$
By the Gaussian polar representation and Gram–Schmidt,
$$
 \mathbb E\det(G)^{-2u}
      =\prod_{i=1}^l\prod_{z=1}^{2u}
                           \frac{R-i+1-z}{N-i+1-z}\le C^{2lu}.
$$
Use $R-N$ for $1-G$ and apply Cauchy–Schwarz. Since $Rd^{1/16}/h\le d^{-3/16}$ and $u\ge c k$, this proves (15).

## 8. The degree cap at the last rank

We give the signed trace formula needed at rank $m$, a direct form of the [degree-cap complex](../logarithmic-traces/Cap-complex.md). Let $\alpha=(L,\rho)\vdash md$, $R=m-1$, and write $\mathcal H(Y)=\sum_{i\ge0}h_i(Y)$ for the complete series in an alphabet $Y$. For a cycle $C$ of length $l_C$ use $Y^{l_C}$ for the alphabet of the corresponding powers. Then
$$
      \chi_\alpha(\pi)=[s_\rho(Y)]\,\mathcal H(Y)^{-1}
                       \prod_C\left(\sum_{i=0}^d h_i(Y^{l_C})\right).
                                                                    \tag{16}
$$
Indeed the full tensor-power trace character in letters $(x,Y)$ is $\prod_C h_d(x^{l_C},Y^{l_C})$ by tracing around cycles. Its Schur coefficient at $\alpha$ is the balanced trace by matrix Cauchy. In the Weyl extraction isolate the first letter. The cross factors after removing its staircase power are $\prod_{y\in Y}(1-y/x)$. Set $x=1$ since the required lower degree $|\rho|$ forces first degree $L$ by homogeneity. This gives (16).

In each cycle replace the truncation by the full series minus the sum above $d$. Mark cycles using the latter term. Let $I$ be their set of sites, $j=|I|$. The term $j=m$ vanishes by degree. On the $m-j$ unmarked sites, cancel the trivial eigenvalue of the permutation by $\mathcal H(Y)^{-1}$. The other eigenvalues are those on the sum-zero subspace. On the marked sites give each coordinate an independent uniform phase before applying the permutation. Matrix Cauchy gives the term, up to sign, as the integral of $s_\rho(Z)$ against one kernel per marked site, where the eigenvalues of $Z$ are those of the phased marked permutation and the unmarked sum-zero action together. The kernels are
$$
                \sum_{h=d+1}^{|\rho|}e^{-ih\theta}.
$$
Indeed a marked cycle has constant contributing degree around it, and this projection selects exactly its degrees above $d$. Each kernel has normalized $L^1$ norm at most $C H$ by the geometric sum, since $md\le d^3$. There are at most $2^m$ choices of marked cycles.

**Spectral separation.** Each moved cycle contributes rotated roots of unity on the marked sites or ordinary roots on the unmarked sites. One unmarked eigenvalue $1$ was deleted. For $k\ge4$ a fixed cover by arcs of angular radius $1/100$ gives a set of at least $cR$ eigenvalues in one arc. Outside the concentric arc of radius $1/4$ there are at least $k/2-1\ge k/4$ by root spacing. For $k=3$ a three-cycle retains two roots at distance at least one. The same holds at $k=2$ if the transposition is marked or some unmarked site is fixed. Given two points at distance at least $z$, at least one is at distance at least $z/2$ from at least half the list, by the triangle inequality. Thus (15) applies in all these cases for a sufficiently small absolute $c_0$.

In the remaining case the unmarked action is exactly one transposition, leaving $-1$ in the sum-zero space. The other $m-2$ eigenvalues are the independent phases of marked fixed points. If any is at distance at least $d^{-1/32}$ from $-1$, the same two-point argument applies. Otherwise the kernels are bounded absolutely, since these phases are far from $1$, and the normalized integral costs at most $(C d^{-1/32})^{m-2}$ using $|s_\rho(Z)|\le D_R(\rho)$. When $k=2$, $m$ tends to infinity, so this term is at most $d^{-c_1 w k}$ eventually for every fixed $w$.

Consequently if the spread in (14) holds, for a possibly smaller absolute $c_1>0$,
$$
          \frac{|\chi_\alpha(\pi)|}{D_R(\rho)}
                         \le (C H)^m d^{-c_1 w k}.                 \tag{17}
$$
Without the spread assumption this ratio is at most one, by $|\chi_\alpha|\le K_m(\alpha)\le D_R(\rho)$.

## 9. Cancellation in the path probabilities

Fix a full label $\gamma=(L_0,\tau)$ at rank $M_0$ satisfying (13). On an ordinary path from $\tau$ to $\rho$ of rank $R=m-1$, let $E$ denote validity of all first parts reconstructed by requiring total size $sd$ at each full rank $s$. When valid let the final full label be $\alpha=(md-|\rho|,\rho)$. Branching off fixed sites and the uniqueness of the lift give
$$
 \frac{\chi_\gamma(\pi)}{K_{M_0}(\gamma)}
   =\frac{D_{M_0-1}(\tau)}{K_{M_0}(\gamma)}
       \mathbb E_{\mathrm{ord}}\left[
              \mathbf1_E\frac{\chi_\alpha(\pi)}{D_R(\rho)}\right]. \tag{18}
$$
The integrand is defined as zero off $E$. Each ordinary path has mass $D_R(\rho)/D_{M_0-1}(\tau)$. This identity is why (17) has a tail dimension in its denominator. There is no new inverse balanced probability at rank $m$.

By (13) the prefactor in (18) is at most $\exp(C_\delta(M_0+H))\le d^{C'_\delta A k}$ for $A\ge1$. By the choice of $m$, $(C H)^m\le d^{2k}$ eventually. Choose $q$ sufficiently large after fixing $A$ so that $c_1\lfloor q/100\rfloor>C'_\delta A+D+6$ as well as the requirements of Section 6. On the success event in (14), (17) now leaves a bound of $d^{-(D+4)k}$ after multiplication by the prefactor.

If $m<M_0$, the ordinary failure probability from Section 6 is at most $e^{-c q mH}$. In this case $m=\lfloor kH/\log H\rfloor$, so after multiplying by the same prefactor this also costs at most $d^{-(D+4)k}$ eventually. For $m=M_0$ no such loss occurs. Averaging back to rank $n$ and including both earlier failures, the result is bounded by $2d^{-(D+3)k}+2d^{-(D+4)k}\le d^{-Dk}$. This proves Proposition 3.

## 10. Enough intermediate rows

We prove Theorem 2. Use $Q$ from Proposition 3 with the prescribed $\delta$ and $D=4$. We may take $\ell(\lambda)\le a$ by Pieri. For $b\ge a^2$ we use [OpenAI's quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). Hence we may assume $a\to\infty$.

Suppose $\lambda_1\ge\delta ab$, $\lambda_Q\ge b a^{1/3}$. At rank $b$ with $d=a$ both hypotheses of Proposition 3 hold. Thus $T=(1+o(1))K_b/b!>0$. If $a<2b/3$, for each rank added in Weyl dimension the first $Q$ factors give at least $(1+a^{1/3})^Q$. Since $b<a^2$, (3) yields
$$
             \log(T/D_a(\lambda))
                \ge (b-a)(Q/3)\log a-b\log(Ca)-b\log b-O(1).
                                                                    \tag{19}
$$
This gives $T\ge a^{b-a} S$ for large $a$, as $Q\ge100$ and $S\le D_a(\lambda)$.

If $a\ge2b/3$ apply Proposition 3 also at rank $a$, since $a b^{1/3}\le b a^{1/3}$. Write $K_j^\ast$ for the largest weight multiplicity at rank $j$ and $D_j'=ab/j$. In [the ordered minor estimate, equation (1)](../logarithmic-traces/Minors.md) take $l=8$ at each $a\le j<b$. Its variance parameter is at least $(\lambda_1-D_j')^2/(j^2-1)\ge c_\delta(D_j')^2$, and the seven tail averages are each at least $\lambda_Q/b$. Hence
$$
      K_{j+1}^\ast/K_j^\ast\ge c_\delta a^{7/3},\qquad
      T/S\ge(1-o(1))(c_\delta a^{7/3}/b)^{b-a}\ge a^{b-a}.           \tag{20}
$$
For any fixed $B$ and $b\le Ba$, Proposition 3 gives $S>0$ as well, including the range of (19). This proves Theorem 2 and the stronger estimate just used.

## 11. The third row near the diagonal

We turn to Theorem 1. As above assume $\ell(\lambda)\le a$ and $b<a^2$. Fix $\zeta=1/300$. First suppose $a<b\le2a^{1+2\zeta}$ and $\lambda_3\ge\delta ab$. Use $Q$ of Theorem 2 for $\delta$. If $\lambda_Q\ge a^{7/5}$, then $\lambda_Q\ge b a^{1/3}$ eventually. Section 10 gives the desired conclusions.

If $\lambda_Q<a^{7/5}$, use the [clipped variance comparison](../clipped-variance/Clipping.md#1-a-test-at-every-gap) whenever its hypothesis holds. Its trace estimate gives a positive target, and its comparison gives $T\ge b^{b-a}S$. At bounded ratios we justify source positivity separately below.

When the clipped test fails, let $H_b=\log b$. By the consequence of its variance bound, all except $O(H_b^4)$ rows have length at most $bH_b^{40}$ and the sum of their absolute deviations from an integer $c\le2a$ is $O(bH_b^{84})$. For the nonzero parts of index at least $Q$, split off the exceptional rows. On the remaining rows use $\lambda_i^2\le2c^2+2|\lambda_i-c|^2$. Thus
$$
            \sum_{i\ge Q}\lambda_i^2
                \le O\big(H_b^4 a^{14/5}+a^3+b^2 H_b^{124}\big)
                =O(a^3).                                         \tag{21}
$$
There are at most $a$ nonzero parts. The [intermediate-row theorem](../intermediate-rows/Comparison.md) with $R=Q-1$ proves (1), and (2) at bounded ratios.

**Positivity at bounded ratios.** Still suppose $\lambda_Q<a^{7/5}$, now with $b\le Ba$. Test the list $\beta_i=\min(\lambda_i,bH_b^{40})$ in rank $a$. Use the variance parameter $v_a$ defined in [the clipping draft](../clipped-variance/Clipping.md#1-a-test-at-every-gap). If $v_a(\beta)< C_B H_b^{84}$, the mean is at most $b$, so at most $O_B(H_b^4)$ rows are shortened. The sum of squares around the mean is $O_B(a^2 H_b^{84})$. Hence (21) holds again by using the mean instead of $c$ and $a b^2\le B^2 a^3$. The intermediate-row theorem gives positivity.

If $v_a(\beta)\ge C_B H_b^{84}$, the [proof of the clipped trace estimate](../clipped-variance/Clipping.md#5-transporting-a-clipped-diagram) applies with $n_0=a\ge b/B$, $d=b$, after increasing $C_B$. We spell out the adjustment since its stated rank range starts at $2b/3$. At the initial width $F_0=bH_b^{40}/a$ the quotient of the clipped variance by $F_0^2$ is at least $(C_B/B^2)H_b^4$, enough to start with $W=B_0 H_b^4$ there. For the chosen $F\ge F_0$ the initial mean bound $d\le B n_0$ is still at most $\epsilon n_0 F$ eventually. This gives the same width and strip-count estimates. The rank $n_0$ exceeds every fixed multiple of $W$ eventually, so the terminal halving used for small supports still takes place. The size bound $nd\le b^2$ and the upper rank bound $n\le b$ are unchanged throughout. The remaining estimates of Sections 5 through 10 there give $|\chi|/K_a\le b^{-3k}$, hence $S>0$ by (3). This completes (1) in the indicated range and (2) at every bounded ratio.

## 12. Large gaps

Assume $2a^{1+2\zeta}<b<a^2$ and $\ell(\lambda)\le a$. We adapt the [block calculation for four long rows](../four-long-rows/Four.md#10-a-block-retaining-the-short-rows). We shall have one block of rank $m\sim a^{1+2\zeta}$. The other blocks have ranks in a fixed interval $[K a,(K+1)a]$ with $K$ large enough depending on $\delta$, so we can use (2) already proved for those blocks.

**Choosing the reserve.** Let $D_0=\lceil4/\delta\rceil$, $\delta_0=\delta/(8D_0)$ and take $Q_0$ from Proposition 3 with $\delta_0$ and $D=4$. Put
$$
    L=\lfloor a^{1+\zeta}\rfloor,\qquad P=\lceil a^{7/5}\rceil,
       \qquad E(u)=\sum_i\min(\lambda_i,u).
$$
If $E(L)\ge a^{1+3\zeta}$, reserve the first $L$ columns. In the rest of this paragraph suppose $E(L)<a^{1+3\zeta}$. Then at most $O(a^{2\zeta})$ rows have length at least $L$. If $\lambda_{Q_0}<P$, we obtain
$$
            \sum_{i\ge Q_0}\lambda_i^2
              \le O(a^{2\zeta}P^2)+L E(L)=o(a^3).
$$
The intermediate-row theorem proves (1) directly. Otherwise reserve the first $P$ columns. Here $E(P)\le E(L)+O(a^{2\zeta}P)$.

In the two cases requiring blocks use $u=L$ or $P$ as chosen and set
$$
 \xi_i=\min(\lambda_i,u),\quad E=|\xi|=o(a^{2+2\zeta}),\quad
           y_i=\lambda_i-\xi_i,\quad h_i=y_i-y_{i+1},
$$
padding by zero. For $u=L$ the area estimate uses $E\le a L$. Since $y_3\ge\delta ab/2$ and $y_{D_0+1}\le\delta ab/4$ for large $a$, there is $3\le j\le D_0$ with $h_j\ge2\delta_0 ab$.

**Allocation.** Let $K>2$ be fixed with $D_0/K<\delta_0/4$. Use ranks $v=j\lceil K a/j\rceil$ until the remaining rank $m$ lies in $[a^{1+2\zeta},a^{1+2\zeta}+v)$. Denote the ranks by $n_l$, the final index by $s$, and $N_l=\sum_{z\le l}n_z$. For $i\ne j$ take
$$
 H_{i,0}=0,\quad H_{i,l}=j\left\lfloor\frac{N_l h_i}{bj}\right\rfloor
    \ (0<l<s),\quad H_{i,s}=h_i,\quad h_{i,l}=H_{i,l}-H_{i,l-1}.
$$
Choose $h_{j,l}$ so that
$$
                \sum_i i h_{i,l}=a n_l-\mathbf1_{l=s}E .
$$
The first $s-1$ solutions are integral by divisibility, the last by summation. Each height other than $j$ has nonnegative allocation and error at most $j$ from proportionality. Thus
$$
        |j h_{j,l}-j n_l h_j/b|
               \le |n_l/b-\mathbf1_{l=s}| E+j\sum_{i=1}^a i .
$$
The first term divided by $a n_l$ tends to zero, by $E=o(a m)$ for the last block and $E=o(ab)$ otherwise. The second divided by $a n_l$ is smaller than $\delta_0/2$ for large $a$ by the choice of $K$. Hence $h_{j,l}\ge\delta_0 a n_l$.

Use the partitions of consecutive differences $h_{i,l}$ and add $\xi$ rowwise in the last block. They sum rowwise to $\lambda$, have sizes $a n_l$ and have third parts at least $\delta_0 a n_l$. All blocks except the last have positive target multiplicity by the bounded-ratio conclusion of Section 11. Denote the last partition by $\nu$.

## 13. Paying for the upper rows

We have
$$
                  [s_\nu]h_m[h_a]\ge
                             \frac{D_m(\nu)}{2(Ca)^{m-1}m!}.       \tag{22}
$$
For $u=P$ the reserve ensures $\nu_{Q_0}\ge P\ge m a^{1/3}$ eventually. Apply Proposition 3 and (3), since $m\sim a^{1+2\zeta}$. For $u=L$ take the clipped list $\beta_i=\min(\nu_i,m(\log m)^{40})$ at rank $m$. The cutoff exceeds $L$, and at least $m-a$ entries are zero. The linear part of the variance gives
$$
         v_m(\beta)\ge\frac{(m-a)E(L)}{m^2-1}
                         \ge c a^\zeta .
$$
This exceeds every fixed multiple of $(\log m)^{84}$ eventually. The [clipped trace estimate](../clipped-variance/Clipping.md#2-reduction-to-permutation-traces) at full rank $m$ and (3) give (22).

In the symmetric algebra on $\operatorname{Sym}^a\mathbb C^b$, multiply the last block's space of highest vectors by a fixed nonzero highest vector from each other block. Multiplication is injective in this domain and the weights add. Thus $T$ is at least (22).

Let $t$ count the parts of $\lambda$ at least $u$, so $t\ge j\ge3$, and put $\rho=(\lambda_{t+1},\ldots,\lambda_a)$. Positions $t+1$ through $a$ in $\nu$ are exactly $\rho$. In Weyl dimension retain the internal factors for these positions and the pairs $i\le t$, $a<j'\le m$. Then
$$
         D_m(\nu)\ge D_{a-t}(\rho)
              (1+\delta_0 a)^{3(m-a)}(1+L/m)^{(t-3)(m-a)},
$$
with $D_0(\varnothing)=1$ in the dimension notation. Since $\log m\le(1+3\zeta)\log a$, $a=o(m)$ and $L=o(m)$, (22) implies
$$
                T\ge D_{a-t}(\rho)
                      \exp\big(m\log a/2+(t-3)L/4\big).
$$
But $S\le D_a(\lambda)\le D_{a-t}(\rho)(1+ab)^{ta}$ by keeping the same internal factors. As $b<a^2$, both $m\log a$ and $L$ grow faster than $a\log a$. The target bound dominates, completing Theorem 1.

A sequence still outside these comparisons can have two rows of positive share and an arbitrary number of smaller rows below the threshold in Theorem 2. When even the first share vanishes, the cost of passing from balanced to ordinary paths in Section 6 needs a new estimate. The unrestricted ordinary comparison remains open in this work.
