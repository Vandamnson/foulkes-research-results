# Many boxes below the second row

Keep the [notation of the large-partition argument](Large.md) and suppose $K-E\ge2$, $q\ge2$ and $\ell(\nu)\le N-1$. In this note we need only
$$
          E\ge(1+\epsilon)hL,\qquad
                 Y=\frac{p}{hL^3}\ge10^5,\qquad K\to\infty           \tag{1}
$$
for a fixed $\epsilon>0$. Then the stronger adjacent estimate $T_{a+1}-S_a\ge I_N(K,\nu)$ holds eventually.

The point is to count the scalar and transverse weights at each label **together**. At small supports this gives an upper bound in which the contribution per label depends on $Y$ even when $p/(hL)$ is much larger. We construct enough nearly balanced weights at a larger support to cover this bound.

## 1. The charges at large supports

Keep $r,C,F,\mathcal B$ from [Large, Section 1](Large.md#1-estimating-the-two-losses). All the numerical checks there still apply since $E^2/K\to\infty$. We may assume $0<\epsilon<1/4$ by decreasing it. Choose $\beta_1<1$ so that $\beta_1(1+\epsilon/2)>1$. Write
$$
       D_e(m)=\langle P_{K-1}(m),A_e(m)\rangle_m,\qquad
                       g=0.71 hL .
$$
The calculation giving (4) of Large with $H=1+\epsilon$ and rate $\beta_1$ still shows that $\mathcal B$ costs $o(1)D_e(N)$ at every support. For $e\ge(1+\epsilon/2)hL$ through $C$ the last range of Section 3 there applies with $1+\epsilon/2$ replacing $1.1$. For $g\le e\le(1+\epsilon/2)hL$ take $\beta_2=1.41<\sqrt2$. Then $N-e\ge E-e\ge(\epsilon/2)hL$, so the [faster growth estimate](Growth.md#2-two-sources-of-growth) applies, and the [change of rank](Growth.md#4-comparing-the-two-ranks) costs a factor of at most $1+o(1)$. Since $1.41\cdot0.71>1$, (5) of Large gives $o(1)D_e(N)$ for the scalar cost $C_e$ here too.

Thus to prove (2) of Large it remains to cover the costs of $C_e$ at $1\le e\le g$. For these use the entire permutation power $P_K(N+1)$.

## 2. Counting joint orbits

Fix $e$ in this range and let $d_e$ be the maximum multiplicity of a weight with all entries positive in $S_\nu\mathbb C^e$, zero if none occur. We claim
$$
       \langle P_K(N+1),A_e(N+1)\rangle_{N+1}
          \le d_e\,\exp\big(0.71hL(\log Y+4.6)+O(h)\big).            \tag{2}
$$
Before centering, the support-$e$ piece is induced from the sum of these positive weight spaces on $e$ labels and a trivial factor on the others. Its quotient after centering cannot increase the pairing. By Frobenius reciprocity, on the $e$ labels count orbits of pairs consisting of the transverse weight vector and the scalar exponent vector. Each orbit contributes at most $d_e$, by projecting an invariant onto the weight and exponent data of one representative. On the other labels only a scalar partition is needed. The number of such partitions of weight at most $K$ is $\exp(O(h))$ by [the partition bound](Weights.md).

Each joint orbit is a multiset of $e$ pairs $(j,i)$ with $j\ge1$, $i\ge0$, summing to $(p,k)$ for some $k\le K$. Put
$$
             z=\exp(-e/p),\quad w=\exp(-e/K),\quad t=e^3/(pK).
$$
Here $e$ denotes the support, so $e^3$ is its cube. The number of these orbits is at most
$$
          t^{-e}z^{-p}w^{-K}
                  \prod_{j\ge1,\,i\ge0}(1-tz^jw^i)^{-1}.
$$
Indeed every such monomial has weight at least $t^e z^p w^K$. Since $t\le0.71^3/(\sigma^2Y)<10^{-5}$ with $\sigma=\pi/\sqrt6$, the logarithm of the product is at most
$$
          \frac{t}{1-t}\frac{p}{e}(1+K/e)
                         =\frac{e}{1-t}(1+e/K)\le1.01e
$$
eventually. Thus the logarithm of the count is bounded by
$$
        e(\log(pK/e^3)+3.01)
            \le g(\log(pK/g^3)+3.01)
            \le 0.71hL(\log Y+4.6) .
$$
The expression is increasing up to $g$, and $pK/g^3=Y\sigma^2/0.71^3$. This proves (2).

## 3. More labels and an exact total weight

Take
$$
 r_0=\lceil0.32 L^2\rceil,\qquad
 f=2r_0\left\lceil\frac{hL}{2r_0}\right\rceil,\qquad x=p/f .
$$
Eventually $hL\le f<C$ and $f/(hL)\to1$. We claim
$$
                         D_f(N)\ge d_e\,Y^f/(1+2p)                  \tag{3}
$$
for every $1\le e\le g$.

Use the subspace $M_f^{(2)}$ of $S_\nu\mathbb C^f$ with all weights at least two in each coordinate. The [singleton decomposition](Singleton.md) at $s=0$ gives an entire summand of $A_f(N)$ induced from this module and the trivial representation on $N-f$ labels. In particular we do not need $2f\le N$. In the group $\mathfrak S_f$ take the subgroup $G=(\mathfrak S_{r_0})^{f/r_0}$ permuting labels in consecutive blocks of size $r_0$. Assign successive scalar exponents $0,1,\dots,f/r_0-1$ to these blocks. Their total weight
$$
      f(f/r_0-1)/2\sim h^2/0.64<K-1
$$
leaves a positive balance, which we put on just one of the $N-f$ other labels. This orbit under $\mathfrak S_f\times\mathfrak S_{N-f}$ gives
$$
                           D_f(N)\ge\dim(M_f^{(2)})^G
$$
by Frobenius reciprocity.

Suppose $d_e>0$. Pad a weight attaining $d_e$ with zeros to $f$ labels. Every nonnegative weight of total $p$ with entries at most $1.4x$ is dominated by it after decreasing rearrangement. Indeed $p/e\ge x/0.71>1.4x$. By the [two-coordinate argument](Weights.md) each such weight has multiplicity at least $d_e$.

Fix integers $c_i=\lfloor x\rfloor$ or $\lceil x\rceil$, $1\le i\le f$, of total $p$. In the first half of the blocks choose integers $u_i$ from $[-T,T]$, $T=\lfloor0.195x\rfloor$, distinct within each block. In the second half do the same independently. Form the weight with entries $c_i+2u_i$ in the first half and $c_i-2u_i$ in the second. All entries are at least two and at most $1.4x$ for large $K$. Distinctness persists within a block since any two $c_i$ differ by at most one. Each half has at least
$$
                 (2T+1-r_0)^{f/2}\ge(0.38x)^{f/2}
$$
choices, since $r_0/x=(0.32+o(1))/Y$. The sum of the $u_i$ on a half has at most $1+fT\le1+2p$ values. The two distributions of sums have identical counts. Matching the sums by Cauchy–Schwarz gives at least $(0.38x)^f/(1+2p)$ distinct weights of total exactly $p$.

Their stabilizers in $G$ are trivial. An orbit of weights therefore contributes the dimension of one weight space to the invariants. Since $|G|\le r_0^f$ and $0.38x/r_0\ge Y$ eventually, this proves (3).

## 4. Comparison

By (2) and (3) the sum of all costs through $g$ is bounded by $D_f(N)$ times the exponential of
$$
    -hL(0.29\log Y-0.71\cdot4.6)+O(h+\log p+\log g).
$$
This tends to zero as a ratio, uniformly even for unbounded $Y$. Indeed $0.29-0.71\cdot4.6/\log(10^5)>0$ and $\log p=\log Y+O(L)$. If $D_f(N)=0$, all these costs vanish by (3) and (2). The fraction left at $f$ by Section 1 thus suffices. This proves the adjacent estimate. $\square$

As in [the main proof](Proof.md#2-proof-of-the-ordinary-comparison), the ordinary comparison follows at all gaps under (1). At each shifted step requiring the stronger estimate the new parameter $K'$ tends to infinity, and $h'\log h'$ and $h'(\log h')^3$ are no larger than their original values.
