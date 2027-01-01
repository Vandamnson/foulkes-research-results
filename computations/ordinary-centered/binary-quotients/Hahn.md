# Higher-order transvectants through the Hahn recurrence

**Claim.** In the notation of §1 of the [higher-order draft](../centered-raising/Even.md), if $k\ge6$ is even and $n\ge 10k$, every pairing (1) for $m\ge n$ is positive with $s=\lfloor n/2\rfloor$. Thus for all $m\ge k$ the generic degree-$n$ transvectant has full column rank. For $k\le m<n$ use the incidence and two-monomial tests in §5 of the [main draft](../centered-raising/Proof.md).

This gives an alternative to §§3–5 of the earlier argument and lowers its sufficient ratio from 40 to 10. The second-order and fourth-order results there still apply. All decimals below are exact. The [reproduction file](hahn.py) checks the numerical inequalities and sample identities.

## 1. A symmetric tridiagonal matrix

Let $A=s-k+1,\ B=n-s-k+1,\ W=A+B=n-2k+2$. Write $(z)_h=z(z+1)\cdots(z+h-1)$ for rising factorials and $[z]_h$ for falling factorials. Define
$$
 Q_d(j)=\sum_{h=0}^d (-1)^h \binom dh
  \frac{(d+W-1)_h}{(A)_h}\frac{[j]_h}{[m]_h}.
$$
These are the Hahn polynomials with $\alpha=A-1,\ \beta=B-1,\ N=m$ in the convention of [NIST DLMF 18.20.5](https://dlmf.nist.gov/18.20.E5). In particular
$$
 c_k(j)=[m]_k[s]_k\, Q_k(j).
$$
To verify this, expand
$$
 \frac{[j]_a[m-j]_{k-a}}{[m]_k}
 =\sum_{h=a}^k(-1)^{h-a}\binom{k-a}{h-a}\frac{[j]_h}{[m]_h}
$$
by inclusion-exclusion on ordered draws without replacement, the first $a$ from a fixed $j$-subset and the remainder outside it. After collecting coefficients use
$\sum_{a=0}^h\binom ha[n-s]_a/(A)_a=(A+n-s)_h/(A)_h$
by Vandermonde, and $A+n-s=k+W-1$.

For $0\le d<k$ put
$$
 a_d=\frac{(d+W-1)(d+A)(m-d)}{(2d+W-1)(2d+W)},\qquad
 u_d=\frac{d(d+B-1)(m+d+W-1)}{(2d+W-2)(2d+W-1)}.
$$
The [three-term recurrence](https://dlmf.nist.gov/18.22.E2) becomes
$$
 -jQ_d=a_d(Q_{d+1}-Q_d)+u_d(Q_{d-1}-Q_d),
$$
with the $u_0$ term omitted. To check directly, compare coefficients of $[j]_h/[m]_h$ using $j[j]_h=[j]_{h+1}+h[j]_h$. For $1\le h\le d$ division by $h$ times the coefficient in $Q_d$ reduces the identity to
$$
 -1+\frac{(m-h+1)(A+h-1)}{(d+1-h)(d+W-2+h)}
 =\frac{1}{2d+W-1}
 \left(\frac{(d+A)(m-d)}{d+1-h}-
       \frac{(d+B-1)(m+d+W-1)}{d+W-2+h}\right).
$$
The two endpoint coefficients follow immediately from the sum.

For $t=1-2j/m$ it follows from the tridiagonal determinant recurrence that $Q_k(j)$ is a positive constant times
$P(t)=\det(tI-J)$, where $J$ is real symmetric, indexed from $0$ to $k-1$, with diagonal $b_i=1-2(a_i+u_i)/m$ and adjacent entries $v_i=2\sqrt{a_{i-1}u_i}/m$ at $(i-1,i)$.

Set $b=1/W\le 1/50$. When $A=B=W/2$ the diagonal vanishes. Relative to this case $a_i,u_i$ acquire factors $1-\eta/(2i+W)$ and $1+\eta/(2i+W-2)$ respectively, where $\eta=n-2s\in\{0,1\}$. Since $u_0=0$, this gives $|b_i|\le b$. For $1\le i<k$ the off-diagonal squares satisfy
$$
 v_i^2\le g_i (1+W/m),\qquad
 g_i=\frac{i(i+W-2)}{(2i+W-2)^2-1},
$$
as the two correction factors multiply to at most one, and
$(m-i+1)(m+i+W-1)\le m(m+W)$.

For a chain $m=nN+r+\epsilon$ with $N\ge1$, put
$$
 R^2=0.36(1+0.8/N).
$$
Then $v_i\le R/2$. Indeed $g_i$ increases in $i$, since $4g_i=1-((W-2)^2-1)/((2i+W-2)^2-1)$. With $x=k/n\le 1/10$, $y=(k-1)/(n-2)\le x-0.8/n$,
$$
 g_{k-1}=\frac{y(1-y)}{1-1/(n-2)^2}\le x(1-x)-0.6/n .
$$
Here $x(1-x)-y(1-y)\ge0.64/n$ and $1/((n-2)^2-1)\le 0.04/n$ for $n\ge60$. Multiplying by $1+W/m\le1+(1-2x+2/n)/N$ gives
$$
 v_i^2\le x(1-x)(1+(1-2x)/N)\le R^2/4
$$
by monotonicity on this interval.

## 2. Polynomial bounds

Remove the diagonal to obtain $J_0$. Conjugating by alternating signs negates $J_0$, so its eigenvalues pair as $\pm z_i$ for $1\le i\le k/2$. By the row sums $0\le z_i\le R$, and by the trace of the square,
$$
 \frac{2}{k}\sum_i z_i^2=\frac{2}{k}\sum_{i=1}^{k-1}v_i^2\le R^2/2.
$$
By the variational principle the ordered eigenvalues of $J$ differ from those of $J_0$ by at most $b$. Pair them accordingly.

At $w=|t|-b\ge R$, the product of the two distances in each pair is at least $w^2-z_i^2$, so
$$
 P(t)\ge [w^2(w^2-R^2)]^{k/4}.
 \tag{3}
$$
Indeed the logarithm of $w^2-z_i^2$ lies above the chord between $z_i^2=0$ and $R^2$, and the average $z_i^2$ is at most $R^2/2$. Use continuity at equality.

For all $t$, set $C=R+3b$. We claim
$$
 P(t)\ge -C^k/k .
 \tag{4}
$$
Take $t\ge0$ by reflecting all roots if needed and suppose $P(t)<0$, so $t<R+b$. If $t\le(R+b)/\sqrt{2}\le R$, each absolute pair product is at most
$$
 |t^2-z_i^2|+2bR+b^2 .
$$
By convexity in $z_i^2$ the average first term is at most $\max(t^2,R^2/2)$. Therefore the average absolute pair product is at most $(R+b)^2/2+2bR+b^2\le C^2/2$. This gives $|P(t)|\le C^k2^{-k/2}\le C^k/k$ by arithmetic and geometric means.

If $t>(R+b)/\sqrt2$, one pair has negative product, of absolute value at most $(R+b)^2-t^2$, since both roots lie in $[-R-b,R+b]$. Positive pair products are at most $(t+b)^2$, as the smaller root is below $t$ and the two are within $b$ of opposite numbers. This upper bound also covers the negative pairs here. Thus
$$
 |P(t)|\le ((R+2b)^2-(t+b)^2)(t+b)^{k-2}
       \le (R+2b)^k/k,
$$
by maximizing and using $2(1-2/k)^{k/2-1}\le1$.

## 3. Chains

It suffices to prove positivity of the $A_\ell$-weighted mean of $P(t_\ell)$, $t_\ell=1-2(r+n\ell)/m$. Since $A_\ell$ is convex, the total normalized weight of the two endpoints is at least $2/(N+1)$. More generally the weighted mean of any convex symmetric function of $\ell/N$ dominates its uniform grid mean, by pairing $\ell,N-\ell$ and applying the rearrangement inequality. The uniform mean dominates the integral, by the trapezoidal bound and the endpoint mean.

For $N=1$, both points satisfy
$$
 |t_\ell|-b\ge1-\frac{2(k-1)}{n+k-1}-\frac1{n-2k+2}
 \ge1-\frac{2k}{n+k}\ge9/11>R.
$$
The middle step uses $2n/((n+k)(n+k-1))\ge1/(n-2k+2)$. For every $N$,
$$
 |t_\ell|\ge|1-2\ell/N|-0.2/N,
$$
by interpolating at the endpoints. For $N=2$ we have $R^2=0.504$ and the endpoint lower bound is at least
$(0.88^2-0.504)^{k/2}$ from the individual pairs. The middle point satisfies $|t_1|=|\epsilon-r|/m\le0.05$. By arithmetic and geometric means applied to the squared distances to the roots,
$$
 |P(t_1)|\le \left(\operatorname{tr}(t_1 I-J)^2/k\right)^{k/2}
 \le (0.07^2+0.504/2)^{k/2}.
$$
This is strictly less than the endpoint bound.

If $3\le N\le9$, then $R^2\le0.456$, $C\le0.736$. At both endpoints $w\ge0.913$, so (3) exceeds $C^k$ by $0.913^2(0.913^2-0.456)>0.736^4$. Their total normalized weight is at least $1/5>1/k$, sufficient by (4).

Finally suppose $N\ge10$. Then $R^2\le0.3888$ and $C\le0.684$. Define
$$
 f(z)=\left[w_z^2 (w_z^2-0.3888)_+\right]^{k/4},
 \qquad w_z=(|1-2z|-0.04)_+.
$$
This function is convex and symmetric, being a product of nonnegative nondecreasing convex functions of $|1-2z|$. By (3) and (4),
$P(t_\ell)\ge f(\ell/N)-0.684^k/k$.
Write $T=0.96,\ U=T^2-0.3888$. The integral of $f$ on $[0,1]$ is
$$
 \int_0^T [w^2(w^2-0.3888)_+]^{k/4}\,dw
 \ \ge\ \frac{U}{T(k+2)} (T^2U)^{k/4}.
$$
Indeed at $w=T-y$ both $w^2/T^2$ and $(w^2-0.3888)/U$ are at least $1-2Ty/U$. This lower bound exceeds $0.684^k/k$ since
$$
 \frac{kU}{(k+2)T}\left(\frac{T^2U}{0.684^4}\right)^{k/4}>1
$$
at $k=6$ and increases thereafter. This proves the claim.
