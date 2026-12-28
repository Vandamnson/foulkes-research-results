# The estimate for $sL\ge6$

Use [the notation of Section 3](Proof.md#3-reduction-to-an-integral). We prove that the portion of (2) on $0\le u\le1$ exceeds $1/5$, and the absolute integral on $u\ge1$ is less than $1/5$. Decimal constants are rational. All finite numerical inequalities below use [directed integer arithmetic](directed.py) and [these checks](deep.py), with [output](deep.txt).

## 1. Scale estimates

Let $J_0$ consist of the two prefixes $1,\ldots,x$ and $1,\ldots,B$, and put
$$
 U=\sum_{j\in J_0}\lambda(sj),\qquad R=\min(m,1/s).
$$
The function $\lambda$ is decreasing and log concave, by differentiating twice and using $2\sinh(z/2)\ge z$. In particular $\lambda(z+v)\le\lambda(z)\lambda(v)$ on the nonnegative axis. Also $\kappa$ decreases from two, since $z(2+\cosh z)\ge3\sinh z$ by series. Its ratio to $\lambda$ increases. By series or integration by parts
$$
 \int_0^\infty \lambda=\pi^2/3,\quad \int_0^\infty\kappa=\pi^2,\quad
 \int_0^\infty z^2\lambda(z)\,dz=24\zeta(4).
$$
For the second identity use $\kappa=2\lambda-z\lambda'$.

We have
$$
              U\ge19,\qquad U\ge0.85 R,\qquad 0.85 U\le V\le1.106 U .       \tag{3}
$$
For the first, replacing the prefixes by a single prefix of length $m-1$ gives a lower bound. If $m\ge100$ use the first 99 terms at $s=0.165$. Otherwise $L\ge302$ and $s\le0.11$ by the mean bound, so use 29 terms at $0.11$. For $R\ge20$ at least $R-1$ terms have $sj\le1$, where $\lambda\ge0.92$. For smaller $R$ the first inequality suffices. On the numerator list $\sum\lambda(sa)\le1+0.09(U+1)$ since $\lambda(6)<0.09$. The full denominator sum is at most $U+2$. This proves (3).

On $J_0$ the sum of $\kappa(sj)$ is at most $3.2 U$. For either prefix the ratio of the sums is bounded by the ratio for the infinite list by monotonicity of $\kappa/\lambda$, hence by $\pi^2/(\pi^2/3-s)<3.2$. Thus the full sum on either side is at most $3.2U+4$, using monotonicity for the numerator. Since the phase is a difference of nonnegative sums,
$$
                |\Phi|\le(3.2U+4)u^3/6\le0.18 w^3.                          \tag{4}
$$

## 2. The integral through $u=1$

First, for $z\ge0$,
$$
 0\le\lambda(z)u^2/2-f_z(u)\le c(z)u^4,\qquad
                c(z)=\lambda(z)(6\lambda(z)+z^2)/24 .
$$
Use $1-\operatorname{sinc}^2 v\le v^2/3$ and $\log(1+h)\ge h-h^2/2$. We have $z^2\lambda(z)\le5$, $c(z)\le0.30$ and $c(z)\le0.14$ for $z\ge6$. The check through eight uses steps of $1/100$, evaluating powers at the upper end and $\lambda$ at the lower. On $[6,\infty)$ both $z^2\lambda$ and $c$ decrease by differentiation. There $\lambda(z)\le (403/402)^2 z^2 e^{-z}$, giving $\int_6^\infty c\le0.35$ by integration. Thus on the numerator list the sum of $c$ is at most $0.30+0.35R$ and
$$
                     A\le w^2/2+0.035w^4 .                                   \tag{5}
$$

For $u\le1$, let $A_0=\sum_{j\in J_0} f_{sj}(u)$. The inequality $\log(1+h)\ge2h/(2+h)$ gives
$$
          A_0\ge\frac{Uu^2}{2+u^2}\max(1-0.75u^2,0.57).
$$
Here are details for the weighted average of the squared sinc. On either prefix the weighted average of $z^2$, $z=sj$, is at most that for the infinite list, hence at most
$$
            \frac{24\zeta(4)+5s}{\pi^2/3-s}<9.
$$
Indeed $z^2\lambda(z)$ is unimodal by its logarithmic derivative, so the right sum with mesh $s$ exceeds the integral by at most $5s$. This proves the first alternative. For the second use the decreasing lower bound $\max(0,1-z^2/24)^2$ for the squared sinc. Again its weighted average is bounded below by that on the infinite list. The integral of its product with $\lambda$ is at least $2.07$ by a lower right sum of mesh $1/1000$ through five. Hence the average is at least $(2.07-s)/(\pi^2/3)>0.57$.

The $m$ large numerator factors have total $f$ at most $0.05 Uu^2$ by (3) and the estimate for $\lambda$. It is also at most $0.0051 R\le0.006U$, including for $u>1$, since
$$
                     f_z(u)\le\log\coth(z/2)
                       \le 0.0051 e^{6-z}\quad(z\ge6).
$$
Sum the geometric series starting at $z\ge6+s$. The remaining numerator factor contributes at most $u^2/2$. Setting $h=\min(1,w^2/16)$ we obtain
$$
 A\ge\frac{w^2}{1.106}
 \left(\max\left\{\frac{\max(1-0.75h,0.57)}{2+h}-0.05,\ 0.178\right\}
                  -\frac1{38}\right).                                        \tag{6}
$$
For the constant $0.178$, if $u^2\le1/2$ the first bound with $h$ replaced by $u^2$ is at least $0.20$. Otherwise use $0.57/3-0.006/u^2\ge0.178$.

For $\psi=0.18w^3$ we have
$$
 K\ge\max\{-\sqrt{1+0.26^2 w^2},\
                 1-\psi^2/2-0.26 w\min(1,\psi)-0.004\}.
$$
Indeed $\theta\le0.165$, $\sqrt V\ge4$, and $(s/2)\coth(s/2)<1.04$. Integrate the lower bound by a mesh of $1/100$ on $[0,9]$, using the right end for this kernel bound. Where it is nonnegative use (5) at the right end. All these intervals lie below four, hence in the range. Where negative, use (6) with the left end for the prefactor and the right end for $h$. Such intervals can be included in full even if they cross or exceed $\sqrt V$. Beyond nine use $A\ge0.13w^2$, $|K|\le w$. The resulting lower bound is greater than $1/5$.

## 3. Beyond $u=1$

Dropping the two extra denominator terms, and using $f_{sd}(u)\le\tfrac12\log(1+u^2)$, the absolute integral is bounded by
$$
      \sqrt V\,e^{0.0051 R}\int_1^{\pi/s}(1+u^2)\exp(-A_0)\,du.               \tag{7}
$$

**For $s\ge1/200$.** Cover $s$ by intervals $[p,q]$ starting at $1/200$, increasing the left end by a factor $1.05$ rounded down to a multiple of $10^{-15}$ each time. The mean estimate gives
$$
 L\le M=\lfloor3.30/p^2+1/p\rfloor,\qquad x+B\ge h=\max(29,400-M).
$$
Keep any two subprefixes of total length $h$, each of length between three and $M$. Such lengths exist since $x,B\ge3$. Cover the angles from $p$ through $\pi$ by intervals $[a,b]$ of step $p/8$ rounded down in the same units. Form
$$
 R_i=\prod_{j=1}^i\left(1+
    \frac{(\min_{a\le\theta\le b}|\sin(j\theta/2)|)^2}{\sinh^2(qj/2)}\right).
$$
A lower bound for $e^{2A_0}$ is the minimum of $R_i R_{h-i}$ over $\max(3,h-M)\le i\le h/2$. In (7) use $V\le 6.6/p+2$ by the integral of $\lambda$, $R\le1/p$, $u\le b/p$ and interval length $(b-a)/p$ in $u$. These bounds give less than $1/5$ on each of the 72 intervals for $s$.

**For $s\le1/200$.** Truncate each prefix at $\lfloor1/(2s)\rfloor$. At least $0.49R$ terms remain. On a retained prefix of length $n$ with $n\theta\le3$ each $f_{sj}$ is at least $0.17$, since $\lambda(1/2)>0.97$, $\operatorname{sinc}(1.5)>0.66$, $u\ge1$. If $n\theta>3$, use concavity in $\sin^2$ and the finite cosine sum,
$$
 \sum_{j=1}^n f_{sj}\ge\log\coth(1/4)\sum_{j=1}^n\sin^2(j\theta/2)
 \ge1.4\left(\frac n2+\frac14-\frac{1}{4\sin(\theta/2)}\right)
 \ge0.17 n .
$$
The last step uses $\sin(\theta/2)\ge\theta/\pi$. Thus $A_0\ge0.08R$. As $V\le6.6R+2$, elementary maximization gives
$$
                \sqrt V\,e^{0.0051 R-A_0/5}
                \le \sqrt{6.6R+2}\,e^{-0.0109 R}\le14 .
$$

For the remaining four fifths of $A_0$ use subprefixes of total length 29, each of length at least three. For $\theta\le0.1$ we have $j\theta/2\le1.3$ and $sj\le0.13$. Hence $e^{-4A_0/5}\le(1+0.54u^2)^{-11.6}$ since $\operatorname{sinc}(1.3)>0.74$ and $\lambda(0.13)>0.998$. The sinc bounds here follow from the Taylor lower bound through the negative term of degree six. On $[1,2]$ use right endpoints for $1+u^2$ and left endpoints for the power with exponent reduced in magnitude to $11.5$, mesh $1/100$. Beyond two use $1+u^2\le2u^2$ and $0.54^{-12}u^{-23}$ for the other factor.

For $0.1\le\theta\le0.3$ keep ten terms with $j\le10$. They give $e^{-4A_0/5}\le(0.43u^2)^{-4}$ and $u\ge20$. Finally for $\theta\ge0.3$ the two sine square sums total at least $15-1/(2\sin(0.15))$. Each is multiplied in the concavity bound by at least $\log(1/(13s))$. Thus $e^{-4A_0/5}\le(13s)^9$ and the contribution here is at most $28(\pi/s)^3(13s)^9$. The sum of the three bounds is less than $1/5$. This finishes (7).

**Rounding.** In [the elementary routines](directed.py) rounded real numbers have unit $10^{-15}$. Exponential bounds reduce to $[0,1]$ by halving, truncate the Taylor series at twelve for a lower bound or double the last term for an upper bound, then square with directed rounding. For an absolute sine minimum use the lower distance to the nearest multiple of $\pi$ using $3.14159<\pi<3.14160$, zero if a crossing is possible. At this lower distance $v$ use $v-v^3/6$. Products are accumulated downwards when lower bounds are needed. Integer square roots bound the square root in either direction by using the floor or adding one.
