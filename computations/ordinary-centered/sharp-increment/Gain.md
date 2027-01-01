# A scalar gain at each shape

Let $\sigma=\pi/\sqrt6$, $h=\sqrt K/\sigma$ and $L=\log h$. Assume
$$
                 K\to\infty,\qquad m\ge(1+\epsilon)hL,\qquad
                      e\ge e_0=\lceil5h\rceil
$$
with $\epsilon>0$ fixed. For every $\theta\vdash m$ we claim
$$
 \boxed{\quad
 \sum_{u=0}^K [\theta:J_{u+e+1}(K-u,m)]
                   \le (1-\Omega(1/h))[\theta:P_{K-1}(m)] .
 \quad}                                                            \tag{1}
$$
Here $P_j$ denotes the permutation symmetric power as in [the first-row test](../missing-site/Row.md). The constant is uniform in the shape and the displayed parameters. In the application $m=N+1$. The estimate applies even when the Specht tail size exceeds $e$.

## 1. Full tableaux and a fixed cutoff

By inclusion of the scalar ideals it suffices to prove (1) at $e=e_0$. The string condition $2K\le m e_0$ holds for large $K$. Thus the multiplicity in an ideal in degree $t$ is the count of nonnegative semistandard tableaux at weight $t$ with maximum at least the ideal exponent minus the count at weight $t-1$ with the same restriction, by [the scalar tableau formula](../simultaneous-powers/Charge.md#3-the-scalar-inequality). The sum in (1) is the full count at weight $K$ minus the coefficient at $z^K$ in
$$
     (1-z)\sum_{u\ge0}z^u s_\theta(1,z,\dots,z^{u+e_0}).             \tag{2}
$$
Summing first over the allowed $u$ for each tableau replaces its monomial $z^w$ by $z^{w+(b-e_0)_+}$, with $w$ its weight and $b$ its largest entry.

Standardize the entire tableau, breaking ties from lower rows to higher and left to right within a row. For a standardization $T$ set
$$
     \tau=|\operatorname{Des} T|,\qquad
     v=\sum_{i\in\operatorname{Des} T}(m-i),\qquad X=K-v .
$$
The least nonnegative word starts at zero and increases by one after each descent. Thus $\tau$ is its maximum and $v$ its sum. The increments, taken in reverse order, form a partition $\gamma$ of length at most $m$. Only $v\le K$ can contribute, so $\tau(\tau+1)/2\le v$ gives $\tau<2h$.

Write $\mathsf p_m(t)$ for the number of partitions of $t$ of length at most $m$. The standardized full contributions at $K$ and $K-1$ are $\mathsf p_m(X)$ and $\mathsf p_m(X-1)$, with negative arguments giving zero. The contribution in (2) is the coefficient at $X$ of
$$
          Q_d(z)=\sum_{\ell(\gamma)\le m}z^{|\gamma|+(\gamma_1-d)_+},
                   \qquad d=e_0-\tau,\qquad 3h\le d\le6h.           \tag{3}
$$
If $X\le d$ this contribution is $\mathsf p_m(X)$, leaving zero on the left of (1). Henceforth $X>d$.

## 2. Repeated largest parts

Write $p(t)$ for the unrestricted partition number and $q_0(t)=p(t)-p(t-1)$ for the number of partitions with no ones. We use
$$
   b(s)\le O_\beta(1)\exp(-\beta(t-s)/H)\,b(t)
         \quad(0\le s\le t\le \sigma^2 H^2)                         \tag{4}
$$
for $b=p,q_0$, any fixed $0<\beta<1$ and large $H$, with the pair $(s,t)=(0,1)$ excluded for $q_0$. This follows by the positive recurrence of [the growth estimate](Growth.md#1-the-recurrence), keeping the parts from two through a fixed multiple of $H$. Omitting the single part size one does not change the Riemann sums there. For $q_0$ the initial monotonicity applies from degree two by increasing a largest part, with $q_0(0)=q_0(2)$. Start the induction through the truncation length plus two so the excluded pair never arises.

Let $H_2(k)$ count the partitions without ones of weight $k$ having a repeated largest part. Then for large $k$,
$$
                        H_2(k)\ \ge\ \Omega(p(k-2)/k).               \tag{5}
$$
Indeed $H_2(k)=q_0(k)-q_0(k-1)$ for $k\ge3$, by raising a largest part. Apply (4) at $H=\sqrt k/\sigma$. Summing it gives $p(k-2)\le O(\sqrt k)q_0(k-2)$, and a sufficiently large constant $A$ gives $q_0(k-2-\lceil A\sqrt k\rceil)\le q_0(k-2)/2$. Telescope this last difference using $H_2(j)$. At each intervening index $j\le k-2$ we have $H_2(j)\le H_2(k)+1$, since adjoining a fixed set of twos and threes of weight $k-j$ preserves a repeated largest part unless the largest part had been two. Also $H_2(k)\ge1$ for all large $k$. This proves (5).

For $1\le i\le \sqrt X/100$, at least $\Omega(p(X-1)/X)$ of the partitions counted by $H_2(X+i)$ have length at least $i$. In fact (5) gives this count before imposing the length requirement. Shorter partitions are negligible. By conjugation their number is bounded at $z=\exp(-1/(10\sqrt X))$ by
$$
 z^{-X-i}\prod_{j=1}^{i}(1-z^j)^{-1}
       \le \exp((X+i)/(10\sqrt X))\, (20\sqrt X)^i/i!
       \le \exp(0.2\sqrt X)
$$
for large $X$, using $i!\ge(i/\mathrm e)^i$ and monotonicity of $i\log(20\mathrm e\sqrt X/i)$ in this range. On the other hand $p(X-1)\ge2^{\lfloor\sqrt X\rfloor-1}$ by taking subsets of $2,\ldots,\lfloor\sqrt X\rfloor$ and padding with ones.

## 3. Summing the finite losses without a factor of $h$

Transpose $\gamma$ in (3) and increase every part by one, obtaining a partition $\eta$ with parts from $2$ to $m+1$. Its new weight in (3) is $|\eta|-\min(d,\ell(\eta))$. Therefore
$$
 \begin{aligned}
     Q_0(z)&=\prod_{j=2}^{m+1}(1-z^j)^{-1},\\
     Q_d(z)-Q_0(z)&=\sum_{i=1}^d (z^{-i}-z^{1-i})
         \sum_{\substack{\eta_j\in[2,m+1]\\\ell(\eta)\ge i}}
                                      z^{|\eta|}.                    \tag{6}
 \end{aligned}
$$
The degree $X$ coefficient of $Q_0$ is at least $\mathsf p_m(X)-\mathsf p_m(X-1)$, by retaining only parts through $m$ in the product.

In the $i$th summand of the second line at degree $X$, increase a largest part of each eligible partition of size $X+i-1$. This is injective with an image having a unique largest part, except that inputs with largest part $m+1$ cannot be used. Removing one such part leaves a partition with no ones. The total loss over all these inputs is thus at most
$$
            \sum_{i=1}^d q_0(X+i-m-2)
                     \le p(X+d-m-2).                               \tag{7}
$$
This telescoping is important when $m$ is close to $h\log h$.

For $1\le i\le\lfloor\sqrt X/100\rfloor$ use in addition the outputs with repeated largest part counted in Section 2. These $i$ are within $1,\ldots,d$ since $X\le K$ and $d\ge3h$. Before imposing the upper bound on parts their total number is at least $\Omega(p(X-1)/\sqrt X)$. Those with largest part above $m+1$ can be bounded by removing two copies of this part. Again summing first in $i$ bounds this correction by
$$
    \sum_{j\ge m+2}\sum_{i=1}^d q_0(X+i-2j)
                        \le\sum_{j\ge m+2}p(X+d-2j).               \tag{8}
$$

Fix $\beta<1$ with $\beta(1+\epsilon)>1$. Since $d\le6h$ and $m\ge(1+\epsilon)hL$, (4) with $H=h$ and target $X-1$ bounds (7) and (8) together by
$$
      O\big(\exp(-\beta m/h)+h\exp(-2\beta m/h)\big)p(X-1)
                       =o(h^{-1})p(X-1).
$$
As $\sqrt X\le\sigma h$ this is negligible against the additional outputs. Thus (6) gives
$$
    [z^X]Q_d(z)\ \ge\
             \mathsf p_m(X)-\mathsf p_m(X-1)
                         +\Omega(1/h)\mathsf p_m(X-1).
$$
Subtracting from the full count and summing over standardizations proves (1). $\square$
