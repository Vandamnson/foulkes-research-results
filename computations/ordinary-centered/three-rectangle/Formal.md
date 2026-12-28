# A midpoint estimate for formal bracket products

This note gives the analytic part of the [exchange argument](Proof.md). In particular we keep the error in comparing coefficients on opposite sides of the center. Our functions may have poles on the integration circle. We use short arcs on that circle and join them to a circle of smaller radius.

## 1. The product and the comparisons

Take $N\ge260$, $m=N-L\ge52$, $3L\ge N-4$. Consider
$$
 f(q)=\frac{(1-q)\prod_{a=L+1}^N(1-q^a)}
 {P_x P_y\prod_{j=1}^{h}(1-q^{e_j})},\qquad
 P_i=\prod_{j=1}^i(1-q^j),\quad x+y+h=m+1.
$$
We use two cases.

* The two prefixes have $1\le x,y\le L$, $1\le h\le5$. The $e_j$ are integers from one through $N$, each at most $m+1$ or greater than $L$. Those greater than $m+1$ must be distinct.
* There is one prefix of length $x=m+1\le L$, with $y=h=0$.

Write $\mathcal A,\mathcal B$ for the lists in the numerator and denominator, respectively. Let $D=\sum a-\sum b$ for those lists and $f_k=[q^k]f(q)$ at zero, extending by zero to negative indices.

**Proposition.** We have
$$
 \begin{array}{ll}
    f_k\ge f_{k-1} & (0\le 2k\le D),\\
    f_k\ge f_{D-k-1} & (D<2k\le D+2N-1).
 \end{array}                                                               \tag{1}
$$
The first comparison excludes $k=1$ in the one-prefix case. There $f_0=1$, $f_1=0$.

The proof uses the single-factor estimates of the [central angle calculation](../hook-coefficients/Center.md), [outer angle calculation](../hook-coefficients/Outside.md) and [large tilt calculation](../hook-coefficients/Edge.md). Below we specify the bounds needed with the new lists. All decimal constants are rational. The programs use the [same directed arithmetic](../hook-coefficients/directed.py).

### Initial coefficients

We have $L\ge86$. With two prefixes cancel the two copies of one against the numerator of $(1-q)f$ and retain subprefixes of total original length 48, each nonempty before cancellation. For the resulting reciprocal denominator with coefficients $c_k$, [the short calculation](edge.py) checks for each split
$$
                    c_k\ge\sum_{i=87}^k c_{k-i}\qquad (k\le600).
$$
Therefore multiplying successively by the $1-q^a$, $a>L$, leaves nonnegative coefficients through 600. Indeed the loss at each index is bounded by the sum above, by induction since the intermediate coefficients are bounded above by $c_k$. Restoring the other reciprocal denominators preserves the conclusion.

With one prefix $L\ge130$. Let $v_k$ be the coefficients of $(1-q)/\prod_{j=2}^{x}(1-q^j)$. The same calculation for $53\le x\le600$ checks $2v_k\ge[q^k]\,(\sum |v_i|q^i)\prod_{j=131}^{600}(1+q^j)$ through 600 except at index one. This covers $x>600$ by truncation. The nonempty subsets bound the possible losses from multiplying by the high factors. This proves the initial comparisons in both cases.

## 2. Inversion

Use the notation
$$
 \begin{gathered}
 \alpha=m/N\le0.673,\qquad
 b_0=\min(1,1-\alpha+\alpha^2/3+0.005)/12,\qquad P=mb_0,\qquad T_0=\sqrt{m/12},\\
 M(\xi)=e^{D\xi/(2N)} f(e^{-\xi/N})/f(1),\quad
 U(\xi)=2N\sinh(\xi/(2N)),\quad \xi=Z-iv,\quad v=N\theta,\quad Z=sN,\\
 R_Z=(\log M)''(Z),\qquad V=Z^2R_Z,\quad w=\sqrt{R_Z}v,\qquad
 e^{-A}=|M(\xi)|/M(Z).
 \end{gathered}
$$
Use removable values at zero. The function $M$ is even, with $M(0)=1$. For the ordinary difference put $\delta=D/2-k+1/2$. For the second comparison put $b=2k-D+1$, so $2\le b\le 2N$.

### The central contour

Use this contour for the second comparison and for the first if $\delta\le N\sqrt P/2$. Up to positive scalars the integrands against $dv$ are
$$
      M(\xi)\frac{N}{\delta} U(\xi)e^{-\delta\xi/N},
         \qquad M(\xi)\frac{2N}{b}U(b\xi)e^{-\xi/(2N)},                       \tag{2}
$$
respectively for the ordinary and the second comparison. These follow by Cauchy inversion of the two coefficient differences. Integrate in the direction of increasing $v$, with $dv=i\,d\xi$ on the joining segments. It suffices to take the real part on the upper half of the $q$-circle. We take $Z=0$ up to
$$
                v_*=\begin{cases}
                  4,&\alpha\ge1/20,\\
                  1/\alpha,&\alpha<1/20 ,
                \end{cases}
$$
then join at $v=v_*$ to $Z=2$ for the rest up to $v=\pi N$. Indeed on the initial arc with $v\le4$ all factor arguments satisfy $v j/N<2\pi$. For the longer initial arc cancel the $e_j>m+1$ when present, using distinctness. All remaining denominator indices are at most $m+1$ there. Thus the deformation from $Z=2$ never meets a pole. On the imaginary axis the real parts in (2) are
$$
        M(iv)v^2\operatorname{sinc}(v/(2N))\operatorname{sinc}(\eta v),
        \qquad \eta=\delta/N\ \text{or}\ b/(2N),                              \tag{3}
$$
where $\operatorname{sinc}(t)=\sin(t)/t$.

### The tilted contour

For the other ordinary differences assume $k>600$ and $\delta>N\sqrt P/2$. Choose $s>0$ satisfying
$$
       \mu_s=-\partial_s\log f(e^{-s})=D/2-N(\log M)'(sN)=k-1/2 .
$$
Such a value exists below $0.08$. Indeed $\mu_0=D/2$ by continuity and $\mu_s\le3.30/s^2+5/s$ by summing $j/(e^{sj}-1)$ on the two prefixes by an integral and bounding the extra terms separately. The variance $R_Z$ is positive by the estimates below. As in [the tilted inversion](../first-site/Products.md#2-normalization-and-two-contours) we integrate $e^{-A}K$ against $dw$ with
$$
 K=\cos(\theta/2)\cos\Phi+\coth(s/2)\sin(\theta/2)\sin\Phi ,
$$
where $\Phi$ is the phase after subtracting $\mu_s\theta$. Only absolute bounds on the sine term will be used. Before taking the real part the integrand against $dw$ is
$$
                 \frac{M(\xi)}{M(Z)}e^{-\delta(\xi-Z)/N}
                                 \frac{U(\xi)}{U(Z)} .                        \tag{4}
$$
In particular $|K|\le\sqrt{1+(v/Z)^2}$. If $Z<2$, deform the portion $v\ge4$ to real part two with a joining segment at four. The endpoint segments at $\pm\pi N$ cancel for the full integral by periodicity. All denominators are nonzero inside the disk.

## 3. The interval through four for $sL\le6$

We give the constants and the verification details for this range. Put
$$
 \lambda(t)=t^2/(4\sinh^2(t/2)),\qquad
 T(Z,c)=(1-\lambda(Zc))/Z^2,\qquad T(0,c)=c^2/12.
$$
Write $H$ for the sum of $T(Z,j/N)$ over the denominator, $H_1$ for the contribution of the extra entries only. In the one-prefix case we can count its last entry as an extra. We have $R_Z=\sum_{a\in\mathcal A} T(Z,a/N)-H\le P$ since the numerator one cancels and the mean of $(a/N)^2$ for $L<a\le N$ is at most $1-\alpha+\alpha^2/3+1/N$. Thus $M(Z)\le e^{PZ^2/2}$.

The following bounds were checked in [scale.py](scale.py). Set $C(Z)=2/((39+Z^2)(23+Z^2))+0.00014$, and take $(c_1,c_2)=(0.16,0.030)$ below $Z=3$ and $(0.23,0.036)$ thereafter.
$$
 \begin{aligned}
 &\sqrt{R_Z}>0.33,\quad \sqrt{R_Z}>0.49\ (Z<3),\quad R_0\ge2.65,\quad R_0\ge0.68P,\\
 &R_Z\ge0.58P\ (Z\le1),\quad V\ge1\ (1\le Z\le3),\qquad V\ge12\ (Z\ge3),\\
 &H\le0.40 R_Z\ (Z\le3),\qquad 0.1H+0.133H_1\le0.052R_Z\ (Z\le2),\\
 &0.22H+0.133H_1\le0.27R_Z,\quad 0.283H+0.07H_1\le0.327R_Z\qquad (Z\le10),\\
 &96(m+1)\le4R_Z Z^4\qquad (Z\ge10),\\
 &402 T_0^3 e^{2P-7.5R_Z}\le1/32,\qquad
       20 T_0^3\min(N,20m)e^{2P-7.5R_Z}\le0.23\quad(Z\le2),\\
 &(m+1)\min(Z C(Z),1/(3Z^3))\le c_1 R_Z^{3/2},\\
 &(m+1)\min(C(Z),1/(3Z^4))\le c_2 R_Z^2 .
 \end{aligned}                                                              \tag{5}
$$

For the [21,743 boxes](scale.txt), subdivide $\alpha$ at intervals $1/200$ through $0.673$ and use steps of $1/16$ through $6/(1-\alpha)$ for $Z$. In a box $[a,b]\times[p,q]$ take $m_0=\max(52,260a)$. Use a lower bound on $R_Z/m$ by averaging $T(q,1-bj/96)$ for $1\le j\le96$ and subtracting an upper bound on $H/m$. For the latter average $T(p,\min(1-a,bj/96+1/260))$ and add $5T(p,1)/m_0$. This uses decreasing order in the large numerator indices and increasing order in the prefixes. The index at position $l$ in the latter is at most $\min(l,L)$. The sums bound the corresponding integrals by monotonicity of $T$ in each argument. The one-prefix convention leaves precisely $m$ terms for that average. In the exponentials use these bounds and $m=m_0$, since the magnitude of the negative exponent there exceeds $5/2$ and the resulting functions decrease for greater $m$. This last assertion also follows from the first exponential inequality at $m_0$.

Applying the [real part and phase estimates](../hook-coefficients/Center.md#2-real-part) gives, for $v\le4$,
$$
 \begin{gathered}
      0.60\le 2A/w^2\le1.55,\qquad
      2A/w^2\ge0.938\ (Z\le2),\quad
      2A/w^2\le1.15\ (Z=0,\ v\le8/3),\\
      |\Phi|\le c_1w^3,\qquad |\Phi|/\sqrt V\le c_2w^3 .
 \end{gathered}                                                               \tag{6}
$$
Indeed for $Z\le10$ the individual ratio to the $T$ term lies in $[0.87,1.223]$, narrowed to $[0.94,1.09]$ for $v j/N\le8/3$. The prefix indices are at most $2N/3$ when its last term is counted separately in the one-prefix case. The error beyond the wider interval is bounded on the two sides by $(0.22H+0.133H_1)/R_Z$ and $(0.283H+0.07H_1)/R_Z$. For $Z\le2$ the individual lower bound is $0.99$, giving the lower bound in (6) by (5). At zero on the shorter interval use $1.09+0.15\cdot0.40=1.15$. For $Z\ge10$, the [quartic error](../hook-coefficients/Edge.md#2-the-integral-through-u1) in $A$ is at most $0.30(m+1)(v/Z)^4\le0.20w^2$. The [phase estimate](../hook-coefficients/Center.md#3-phase) uses $m+1$ entries on each list, giving the last two inequalities in (6).

For (4) we have $\delta/N\le ZP$ by integration. Thus $Z\sqrt P>1/2$ and for $Z\le1$ we have $V>0.145$. By (5)–(6)
$$
       K\ge\max\left\{-\sqrt{1+\tau^2 w^2},\
                   0.999-\tfrac12 c_1^2 w^6-0.04w^4\right\}
$$
with $\tau=2.8,1.2,0.30$ on $Z<2$, $2\le Z<3$, $Z\ge3$ respectively. Here $(s/2)\coth(s/2)<1.04$. For positive values of the lower bound use $A\le1.55 w^2/2$, counting gains only through $w=1.7$ for $Z<3$ or $w=1.3$ thereafter. For negative values use the lower bound on $A$, counting costs even beyond $v=4$.

In (3) we have $\eta/\sqrt{R_0}\le0.62$. Multiply the integral by $R_0^{3/2}$ and change to $w=\sqrt{R_0}v$. Through $w=4$ use the lower bound
$$
                0.999 w^2 \operatorname{sinc}(0.62w)e^{-1.15w^2/2}.
$$
Indeed $v\le8/3$ there. The integrand stays nonnegative through $w=5$, and the cost after that is bounded by $w^2e^{-0.938w^2/2}$.

The [integral calculation](integral.py) uses steps $1/200$ through ten and the tail bound $18e^{-30}$ by integration of $(w^3/10)e^{-0.30 w^2}$. For (4) use right endpoints for the kernel lower bound, and for $w^2$ in the exponent on gains, left endpoints in the exponent on costs. For (3) use left endpoints for $w^2$ and right endpoints for the decreasing factors in the gain, bounding sinc below through degree ten. Use right endpoints for $w^2$ and left endpoints in the exponent for the cost. The [bounds](integral.txt) exceed $1/5$ in the first two tilted ranges and $1/3$ in the last. For (3) the lower bound before multiplication exceeds $0.79/T_0^3$.

## 4. The outer angles for $sL\le6$

We use the two bounds below for $4\le v\le\pi N$. Put $T(v)=m\min(\max(20,v),1/\alpha)$, and $c=5$ if $Z<3$, $c=3$ otherwise.
$$
 \begin{aligned}
 &c e^{-A}\min(T_0,\sqrt{m+2}/Z)(2+16/Z)(v/4)^3\le1 &&(Z\ge2),\\
 &T_0^3 |M(2-iv)|T(v)(v^2+4.001)^{3/2}\le1 .
 \end{aligned}                                                               \tag{7}
$$

Here are details of the [verification](outer.py). Write $f_t(u)=\tfrac12\log(1+u^2\lambda(t)\operatorname{sinc}^2(tu/2))$, $A_0$ for its sum at $t=sj,u=v/Z$ over the prefixes. The [two lower bounds on $A_0/m$](../hook-coefficients/Outside.md#3-bounds-on-a-box) apply with the following changes. On a box $a\le\alpha\le b$, $p\le Z\le q$, $l\le v\le h'$ take
$$
                  m_0=\max(52,260a),\qquad f_*=1-4/m_0,\quad K_*=1/a-1 .
$$
The two prefix lengths divided by $m$ sum to at least $f_*$ and are each at most $K_*$, including if one is empty. Discard boxes with $2K_*< f_*$. Use the initial sine bound and the sine square bound there with these data. We have
$$
 A\ge A_0-\sum_{j=L+1}^N\log\coth(Zj/(2N))
               -\tfrac12\log(1+(v/Z)^2).
$$
When $Z=2$ improve the right hand side by adding
$$
                 0.209m\max(0,1/2-1/(al)-1/(2m_0))
$$
with zero used for $a=0$. Indeed $\log\coth(t/2)-f_t(v/Z)$ for $t=Zj/N$ equals
$-\frac12\log(1-\cos^2(j\theta/2)/\cosh^2(t/2))$. Thus at $Z=2$ the gain is at least $0.209\cos^2(j\theta/2)$ per term. The sum of these cosines squared is at least $m/2-1/(2\sin(\theta/2))\ge m/2-N/v-1/2$ by the finite geometric sum.

For [the envelope test](../hook-coefficients/Outside.md#4-checking-the-envelopes) use the factors displayed in (7) with $Z$ replaced by $p$ for the first, and with $a$ in place of $\alpha$ in $T(v)$ for the second. For the second take additional cost $2b_0$ at $a$ since $M(2)\le e^{2P}$. When the upper angle is $h'$ the two growth exponents in that test can be taken to be $1/2,5/2$. When the angle scales like $m$ we use $11/2,15/2$, allowing one power for the square root coming from the numerator one, three for the angle factor and in the second test one further power for the change in the minimum. The grid is as there with $\alpha$ ending at $0.673$, the scale grid ending at 19 and clipping at $6/(1-b)$. The [output](outer.txt) covers 6,881 boxes.

In the unbounded corner $v\ge10^4$, $\alpha\le10^{-4}$, the sufficient inequality is
$$
           A_0\ge0.45m+\log(100m T_0^3)+5\log v .
$$
Indeed $Z<6.1$, the high numerator costs less than $0.28m$, $2P\le m/6$ and $T(v)\le mv$. For $\alpha v\le10$ the first $0.4m-1$ or more indices with $j\le0.4m$ supply $(0.4m-1)\log(v/16)$ by the same initial sine estimate. Otherwise use $(0.4m-2)\log(1/(3.1\alpha))$ by the two sine square sums, and $v\le3.1416m/\alpha$. Both suffice at $m=52$ with the differences increasing in $m$ and respectively $v$ or $1/\alpha$.

### Applying (7)

For the tilted integral at $Z\ge2$ we have $\sqrt{R_Z}\le\min(T_0,\sqrt{m+2}/Z)$ by the number of factors and (5). Integrating the first bound with $|K|\le1+v/Z$ costs at most $1/c$. For (4) at $Z<2$ the exponential on the new path is at most one in modulus and $M(Z)\ge1$. The factor $1/U(Z)\le1/Z\le2T_0$ and $dw=\sqrt{R_Z}\,dv$ cost together at most $2T_0^2$. On the new vertical part use $|U(2-iv)|\le\sqrt{v^2+4.001}$, $T(v)\ge m$ and the second of (7). The cost is at most $2/(4mT_0)$. On the segment at $v=4$, by (5)–(6),
$$
             |M(\xi)|\le e^{2P-7.5R_{\Re\xi}}\le1/(32\cdot402 T_0^3).
$$
Its length is at most two, $|U|\le\sqrt{20.001}$, so it costs less than $0.01$.

For the central comparisons use (2). The kernels multiplying $M$ have modulus at most
$$
                       2.1 N\sqrt{v^2+4.001}
$$
for $0\le Z\le2$, $v\ge4$. Indeed $\delta\ge1/2$ and $|U(b\xi)|/b\le\sqrt{v^2+4\sinh^2(1)}$ for $b\le N$ by the elementary bounds for sine and hyperbolic sine. For $1\le t=b/N\le2$ we have $|U(b\xi)|/b\le2\cosh(t)/t\le4$ by convexity of $\cosh(t)-2t$ and its values at one and two. For $v\ge v_*$ we have $T(v)=N$. Hence the cost of the vertical portion at real part two, multiplied by $T_0^3$, is at most $2.1\int_4^\infty v^{-2}\,dv=0.525$. When $v_*=4$, the segment at four in the same units costs less than $0.23$ by the second exponential bound in (5), since $2\cdot2.1\sqrt{20.001}<20$.

When $\alpha<1/20$ we justify both the longer arc and the segment at $v_*=1/\alpha$ directly. After cancellation as in Section 2, there are at least $m-5$ large numerator entries. Each normalized factor $\sinh(j\xi/(2N))/(j\xi/(2N))$ in the denominator has modulus at least $0.95$ on $4\le v\le v_*$ since $vj/(2N)\le(1+1/m)/2$ on the imaginary axis, and on the segment one may use the bound from the sine term together with $\sinh(t)\ge t$ for $t\ge0$. Each large numerator factor is bounded by $2/(0.95v)$ on the axis and $2\cosh(1)/(0.95v_*)$ on the segment. The numerator one has modulus at most $\cosh(1)$. Thus $|M|\le2(2.3/v)^{m-5}$ on the axis and $|M|\le2(3.5/v_*)^{m-5}$ on the segment. The additional cost after multiplication by $T_0^3$ is bounded by
$$
 T_0^3\left(\int_4^\infty 2v^2(2.3/v)^{m-5}\,dv+
                10m v_*^2(3.5/v_*)^{m-5}\right)<0.01
$$
using $v_*\ge20$, $N=mv_*$ and $m\ge52$. This completes the central and small-tilt comparisons.

## 5. The tilted integral with $sL\ge6$

We apply [the large tilt estimates](../hook-coefficients/Edge.md) with $s\le0.08$, $u=\theta/s$, $w=\sqrt V u$, $R=\min(m,1/s)$. Let $U_0$ be the sum of $\lambda(sj)$ on the prefixes. The [auxiliary and integral checks](edge.py) use the same directed bounds.

We have
$$
                  U_0\ge29,\qquad U_0\ge0.84R,\qquad
                  0.85 U_0\le V\le1.175 U_0.
$$
Use the first 48 terms of a single prefix at $s=0.08$ for the first assertion. At least $\min(m-4,\lfloor 1/s\rfloor)$ terms have $sj\le1$ where $\lambda>0.92$. This proves the second bound together with the first. The large numerators have total $\lambda$ at most $0.09(U_0+4)$ by log concavity. Include the numerator one and at most five extra denominator terms to obtain the bounds on $V$.

On $u\le1$ the phase has modulus at most $0.18 w^3$. Indeed the sums of $\kappa(t)=t\coth(t/2)\lambda(t)$ on each of the two lists are at most $3.2U_0+10$ by the prefix ratio bound and $\kappa\le2$. Divide by $6V^{3/2}$. The quartic error constants on the numerator sum to at most $0.30+0.35R$, so $A\le w^2/2+0.035w^4$. For a lower bound use [the prefix bound](../hook-coefficients/Edge.md#2-the-integral-through-u1) for $A_0$. The high numerator terms cost at most $0.052 U_0u^2$ and also at most $0.0051R$. In particular for $u^2\ge1/2$ the latter is at most $0.013 U_0u^2$. The numerator one costs at most $u^2/2$. With $h_*=\min(1,w^2/16)$ this gives
$$
 A\ge\frac{w^2}{1.175}\left(\max\left\{
        \frac{\max(1-0.75h_*,0.57)}{2+h_*}-0.052,\ 0.177\right\}
                                               -\frac1{58}\right).
$$
The lower bound there on $K$ with $\psi=0.18 w^3$ applies since $\sqrt V\ge4$. The integration through nine in steps of $1/100$ with the same rounding and $A\ge0.12w^2$ in the tail gives a lower bound greater than $1/8$.

On $u\ge1$ the bound on the absolute cost is
$$
              \sqrt V e^{0.0051R}\int_1^{\pi/s}(1+u^2)e^{-A_0}\,du .
$$
For $s\ge1/200$ use [the prefix products there](../hook-coefficients/Edge.md#3-beyond-u1) on intervals $[p,q]$ starting at $1/200$, increasing $p$ by a factor of $1.05$ rounded down to units of $10^{-15}$. Use 48 terms with all splits allowed, including zero in one prefix, angle steps $p/14$ rounded down, and $V\le6.6/p+5$. The cost is below $1/8$ on each interval.

If $s\le1/200$, the preliminary bound $A_0\ge0.08R$ in that proof applies. Truncating both prefixes at $\lfloor1/(2s)\rfloor$ retains at least $0.49R$ terms. Thus $\sqrt V e^{0.0051R-A_0/5}\le\sqrt{6.6R+5}e^{-0.0109R}\le14$. On the remaining four fifths use the following bounds.

* Through $\theta=0.075$ retain 32 terms with $sj\le0.16$, $j\theta/2\le1.2$, giving $(1+0.58u^2)^{-12}$ for $e^{-4A_0/5}$ by the sinc lower bound through degree six. Increase the multiplier to $(1+u^2)^{3/2}$, use a mesh of $1/100$ through two, then bound the multiplier by $3u^3$ and drop the one in the denominator.
* From there through $\theta=0.3$ keep ten terms with $j\le10$, giving $(0.43u^2)^{-4}$ at $u\ge15$ and use $3u^3$.
* At $\theta\ge0.3$ keep 39 terms with $j\le39$. The exponent from the sine square sums is at least $0.8(20-0.5/\sin(0.15))>13$ when both prefixes are used. With only one, $0.8(19.75-0.25/\sin(0.15))>13$ suffices. Each logarithmic factor is at least $\log(1/(20s))$. Integrate $2u^2(20s)^{13}$ up to $\pi/s$.

The [total](edge.txt) is below $1/8$. This finishes (1). $\square$
