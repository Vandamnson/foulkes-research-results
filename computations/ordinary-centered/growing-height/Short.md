# Short rows and the polynomial Vandermonde

Retain the saddle and notation of [Choice](Choice.md). Use the polynomial Vandermonde $\Delta(X)=\prod_{i<j}(X_i-X_j)$. In this note $X$ denotes just the first $d$ variables, and $Y$ denotes the other $s=t-d$. Their real radii are denoted by $x,r$ respectively. Thus the maximum of the geometric means $x_i/(1-x_i)$ is still the quantity called $Y$ in Choice, denoted by $Y_{\max}$ here. Write $U=a^\tau$.

Choose a gap in $[U,2U]$ of length at least $U/(t+1)$ with no shifted exponent in its interior, and split the strictly decreasing exponents at its midpoint. The first $d$ are above the split and the remaining ones are $\beta_j=\ell_{d+j}$ below it. We have $d\ge1$ since $\ell_1\ge k$. Each $\beta_j$ is a positive integer $\le2U$. Empty products apply when $s=0$. Put
\[
          p=\sum_j\beta_j-\binom{s}{2},\qquad
     B=B(\zeta,X)=\zeta\left(\prod_{i\le d}(1-X_i)^{-1}-1\right).
\]
Let $\zeta,X$ range over the complex chart of [Prices, Section 2](Prices.md) centered at $z,x$ with the $r$ fixed. Thus the permitted displacements in log coordinates, after multiplication by $V,\sigma_i$, have moduli at most $a^{\tau/8}$. Define
\[
 \begin{aligned}
 C(\zeta,X)&=[Y^\beta]\,
    \Delta(Y) W(Y)\prod_{i,j}(1-Y_j/X_i)
                   \frac{P_a(\zeta,X,Y)}{P(\zeta,X)},\\
 \mathcal A(\zeta,X)&= W(X)\prod_i X_i^s\ C(\zeta,X)
                            \frac{P(\zeta,X)}{P(\zeta,X,r)} .
 \end{aligned}                                                       \tag{1}
\]
These functions are symmetric in $X$. In particular the full polynomial Vandermonde has supplied the factor $\prod_i X_i^s$. We prove
\[
 \begin{gathered}
 C(\zeta,X)=(1+o(1))\,
   \frac{B^p\Delta(\beta)}{\prod_j\beta_j!}
     \prod_j(1-\beta_j/B)\prod_{i,j}(1-\beta_j/(B X_i)),              \tag{2}\\
 \mathcal A(\zeta,X)=(1+o(1))\mathcal A(z,x),\qquad
   \mathcal A(z,x)>0,\qquad
          |\log(\mathcal A(z,x)r^{\beta})|\le a^{o(1)} .            \tag{3}
 \end{gathered}
\]
The uniform relative error in (2) matters because the cross factors can have a very small product.

## 1. Separating the two lists

At the real center $B_0=B(z,x)$ satisfies
\[
 B_0=M(1+O((1+tU)/M)),\qquad
           B_0 r_j=\beta_j(1+O((1+tU)/M)).
\]
In fact $r_j=O(U/M)$ by (1) of Choice, and (3) of Prices gives the second assertion. At any real $x_i\le M^{-1/2}$ the same expansion gives
\[
             B_0 x_i=\ell_i(1+O(M^{-1/2}+tU/M)).
\]
Larger $x_i$ satisfy $B_0x_i\gg U$ with a diverging ratio. The split therefore gives $B_0 x_i-\beta_j\gtrsim U/(t+1)$ throughout. In the chart
\[
 \left|\frac{B}{B_0}-1\right|\le a^{\tau/8+o(1)}/\sqrt M,\qquad
          |X_i/x_i-1|\le a^{-3\tau/8+o(1)} .
\]
Use $y_i/\sigma_i\le1/\sqrt M$, $V\gtrsim\sqrt{M}$ up to an absolute factor for large $a$ by (1) of Prices, and $M\ge a^{1/6}$. Consequently
\[
          |B X_i-\beta_j|\gtrsim U/(t+1),\qquad |B|\asymp M.         \tag{4}
\]

Set $Y_j=L_j/B$ and write
\[
 \frac{P_a(\zeta,X,L/B)}{P(\zeta,X)}
            =\exp\left(\sum_j L_j\right)G(L).
\]
Then $G$ is analytic and symmetric in $|L_j|\le U^3$, with
\[
                       G=1+O(a^{-1/8}) .                           \tag{5}
\]
To verify it first use the uncapped product. The terms of total degree one in $L$ in the log are exactly $\sum_j L_j$. Put $q=\sum_j |L_j/B|\le a^{3\tau+o(1)}/M$. In the first power of the logarithmic series the remaining terms involving $L$ cost $O(Mq^2)$ by geometric summation. For powers $l\ge2$ the terms cost in sum at most $C M\sum_{l\ge2}q^l$ since $|\zeta|^l\prod_i(1-|X_i|^l)^{-1}\le C M$. This is $O(a^{-1/8})$ as $\tau\le1/500$. For the cap, on any such chart the omitted log has modulus at most $\exp(-a^{15\tau})$. Indeed increase every log modulus of a spatial letter by $1/(8(1+Y_{\max}))$. This increases the product of geometric sums by at most $C^t$ and reserves $\exp(-a/(8(1+Y_{\max})))$ for degrees above $a$. At the original moduli each omitted monomial is exponentially small, so its log is bounded by twice its modulus including the count factor. Now use (2) of Choice and $t=a^{o(1)}$. These estimates also hold with no tiny letters.

## 2. Division at integer collisions

Define
\[
 R(L)=\prod_j(1-L_j/B)\prod_{i,j}(1-L_j/(B X_i)).
\]
In the desired coefficient replace $G$ by its Taylor polynomial $G_*$ of total degree $\le p$, without changing it because $\Delta$ is homogeneous of degree $\binom{s}{2}$. For complex $b=(b_1,\ldots,b_s)$ introduce a polynomial functional by
\[
        \mathscr L_b(L^u)=\prod_j (b_j)_{\downarrow u_j},
\]
where the falling factorial is one for exponent zero. At $b=\beta$ this is extraction against $\exp(\sum L_j)$ times $\prod_j\beta_j!$. We need
\[
          \frac{\mathscr L_b(\Delta R G_*)}{\Delta(b)R(b)}
                         =1+o(1)\qquad(b=\beta).                   \tag{6}
\]
The numerator is an alternating polynomial in $b$, so division by $\Delta(b)$ is exact.

Here and in [Alternation](Alternation.md) we use the following elementary consequence of the maximum principle. For finitely many real centers and $h>0$, take the union of open discs of radius $jh/(s+1)$ around **all** centers as the domain of variable $j$, or take its component containing the designated center. Each boundary lies at distance $jh/(s+1)$ from the finite set. The distance function is 1-Lipschitz. Thus on the product of the boundaries all points are pairwise separated by at least $h/(s+1)$. A holomorphic function on a neighborhood of the product closures is bounded at the centers by its supremum there, by successive one-variable maximum principles.

Apply this to the left side of (6) minus one with centers $\beta$ and $h=U^{9/10}$. All roots of the one-variable factors of $R$ stay outside these closures by (4) and $|B|\asymp M$. On the boundaries expand $\Delta(L)R(L)$ in powers of $L-b$ and divide by $\Delta(b)R(b)$. It is a product of $a^{o(1)}$ linear factors normalized to have constant one. The sum of absolute coefficients in each total degree $j$ is at most
\[
                             (U^{-9/10}a^{o(1)})^j.
\]
The degree is at most $s(s-1)/2+s(1+d)=a^{o(1)}$. On $|L_j|\le U^3/(2s+2)$ we have $G_*=1+O(a^{-1/8+o(1)})$. Indeed Cauchy's bounds from (5) and at most $s^j$ monomials of degree $j$ give this bound. Thus at $b$ its constant is $1+o(1)$ and the sums of absolute coefficients of positive degrees $j$ about $b$ are bounded by $(a^{o(1)}U^{-3})^j$.

For total degree $q\ge1$ a centered monomial has functional value bounded by
\[
        \left|\mathscr L_b((L-b)^u)\right|
                  \le (C(\sqrt{qU}+q))^q,\qquad |u|=q .
\]
For one coordinate the exponential moment series is $(1+w)^{b_i}e^{-b_iw}$. On $|w|\le1/2$ the log has modulus at most $CU|w|^2$. Use Cauchy at radius $\min(1/2,\sqrt{u_i/U})$ for positive $u_i$ and multiply. Up through twice the degree bound of the polynomial $\Delta R$ this costs $(U^{1/2}a^{o(1)})^q$. For larger $q$ it costs at most $(Ua^{o(1)})^q$ since $p\le 2tU$, and at least half the degree must come from $G_*$. The two geometric sums over positive degrees are $o(1)$. This proves (6) on the separated boundaries and hence at the desired integers. Restoring $B^{\sum\beta_j-\binom{s}{2}}$ proves (2).

## 3. Size and variation

All factors on the right of (2) at the center are positive. Their relative changes together are $o(1)$ by (4), the chart estimates on $B,X$, $p\le2tU$ and $t=a^{o(1)}$. The same applies to $W(X)\prod_i X_i^s$, using $(1+y_i)/\sigma_i\le a^{-\tau/2+o(1)}$ on the main variables. At the fixed tiny radii
\[
      \log\frac{P(\zeta,X,r)}{P(\zeta,X)}
                      = B\sum r_j+O((tU)^2/M)
\]
by the uncapped calculation of Section 1. Its change is $o(1)$ by the bound on $B/B_0-1$. This proves the variation claim. For the size, the terms involving large factorials reduce in the log to
\[
      \sum_j\{\beta_j\log(B_0r_j)-\log(\beta_j!)-B_0 r_j\}.
\]
The factor $r^\beta$ in (3) accounts for the tiny inverse monomial $r^{-\beta}$ already included in $C$. All other logs are bounded in total by $O((1+t)^2\log a)$ by (4), the polynomial scales and distinct integer exponents. Stirling's estimate and $B_0r_j=\beta_j(1+O((1+tU)/M))$ give the same bound for the displayed sum.

