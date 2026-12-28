# Shifts of rational products in a polynomial sum

Work with binary characters, putting $[i]=(z^i-z^{-i})/(z-z^{-1})$ and $[i]!=\prod_{j=1}^i[j]$. We give the analytic estimate for the [hook comparison](Proof.md). This argument builds on the [tilted coefficient proof](../hook-coefficients/Proof.md#3-reduction-to-an-integral) and its three estimates. All decimal constants below are rational.

## 1. Statement

Let $N\ge501$, $m=N-L\ge40$, $1\le x,y\le L$. Take $h=2$ or $3$, with $x+y+h=m+2$, and $1\le e_i\le N$. Consider the rational function
$$
                   B=\frac{[N]!}{[L]![x]![y]!\prod_{i=1}^h[e_i]} .           \tag{1}
$$
For fixed $N,L$ take a finite positive linear combination
$$
                  F=\sum_\nu c_\nu B_\nu [a_\nu][b_\nu],
           \qquad a_\nu,b_\nu\ge1,\quad a_\nu+b_\nu-2\le2N .
$$
Assume $F$ is a Laurent polynomial, with all summands of the same weight parity. Individual summands may have poles at roots of unity.

**Proposition.** If $\max(a_\nu,b_\nu)\ge2$ in each summand, then $F$ allows shifts through $2N$. In other words, $(z^j+z^{-j})F$ has nonnegative irreducible multiplicities at every $0\le j\le2N$. The same conclusion holds without the extra hypothesis on the brackets if $F$ is already known to have nonnegative irreducible multiplicities.

We give details of the modification to the earlier argument. For an individual $B$ put $q=z^{-2}$, remove the leading power $z^d$ and write
$$
 B=z^d f(q),\quad f=\frac{\prod_{a\in{\cal A}}(1-q^a)}
                              {\prod_{b\in{\cal B}}(1-q^b)},\quad
 \begin{aligned}
 {\cal A}&=(L+1,\ldots,N,1,1),\\
 {\cal B}&=(1,\ldots,x,1,\ldots,y,e_1,\ldots,e_h).
 \end{aligned}
$$
The lists have equal length and $d=\sum a-\sum b$. Put
$$
 \alpha=m/N\le0.668,\quad
 b_0=\min(1,1-\alpha+\alpha^2/3+0.003)/12,\quad P=m b_0 .
$$
In fact $3L\ge N-1$. Let $\delta=(u+1)/2$ at output weight $u$. The proof has two parts.

1. If $\delta\le N(1+\sqrt P/2)$, we use Fourier inversion on the **whole polynomial**. This proves the unshifted assertion there and handles shifted outputs $0\le u<j\le2N$.
2. At larger $\delta$ only unshifted positivity is needed since at $u\ge j$ the shifted multiplicity is the sum of the two unshifted multiplicities at $u\pm j$. We prove for the individual rational functions that
$$
   [q^k]\, (1-q) f(q)>0\quad
   \left(k\ge L-1,\quad d/2-k+1/2>N\sqrt P/2\right).                       \tag{2}
$$
Here and below the brackets denoting coefficient extraction have a superscripted monomial inside.

To use (2), write $b\ge2$ for the longer bracket and expand the other into monomials. Each coefficient difference after multiplication by $[b]$ has the form $f_k-f_{k-b}$ with negative indices zero, where $f_i=[q^i]f$. All relevant indices through $k$ satisfy the second inequality in (2) because the total shift in weight is at most $2N$. Through $L$ the coefficients of $f$ count partitions into the denominator parts after canceling two ones. Parts 2 and 3 are available since $x+y\ge39$. Thus $f_k\ge f_{k-b}$ for $k\le L$ by adjoining parts of total size $b$. If $k>L$, use (2) back to $L-2$ and compare to any earlier index at distance at least two from $L$. This proves the reduction.

## 2. Normalization and two contours

Write
$$
 M(\xi)=e^{d\xi/(2N)}f(e^{-\xi/N})/f(1),\qquad Z=sN,\qquad v=N\theta,
 \qquad R_Z=(\log M)''(Z),\qquad V=Z^2R_Z .
$$
Values at zero use continuous extension. The log derivative vanishes at zero. For $s>0$ define $\mu_s=-\partial_s\log f(e^{-s})$, so that
$$
 \mu_s=d/2-N(\log M)'(Z)
    \le \frac{3.30}{s^2}+\frac3s .
$$
This follows by integrating $j/(e^{sj}-1)$ on the two prefixes and bounding the last $h$ terms separately. In (2) choose $\mu_s=k-1/2$. Such an $s\in(0,0.152)$ exists by continuity since $L\ge167$. On this circle the function has no poles. At the chosen $s$, $R_Z>0$ by the bounds below.

We use [equation (2) of the earlier proof](../hook-coefficients/Proof.md#3-reduction-to-an-integral) for (2) here. In $w=\sqrt{R_Z}v$ the sign is that of the integral of $e^{-A}K$, with
$$
 e^{-A}=|M(Z-iv)|/M(Z),\qquad
 K=\cos(\theta/2)\cos\Phi+\coth(s/2)\sin(\theta/2)\sin\Phi .
$$
The phase $\Phi$ is that of $f(e^{-s+i\theta})/f(e^{-s})$ after subtracting $\mu_s\theta$. Reversing the direction of parametrization only changes the corresponding signs in the phase convention. We use absolute bounds for the sine term. The complex integrand before taking real parts is
$$
 \frac{M(\xi)}{M(Z)}\,e^{-\delta'(\xi-Z)/N}
           \frac{\sinh(\xi/(2N))}{\sinh(Z/(2N))},\qquad
        \xi=Z-iv,\qquad \delta'=d/2-k+1/2 .                                 \tag{3}
$$
In particular $|K|\le\sqrt{1+(v/Z)^2}$.

For the near-center calculation with $F$, let $\mathcal M(\xi)=F(e^{\xi/(2N)})/F(1)$. On the supported parity, by [the unit circle calculation](../hook-coefficients/Proof.md#4-the-remaining-integral), the sign at $u$ after a symmetric shift by $j$ is that of
$$
 \int_0^{\pi N}
       v^2\operatorname{sinc}(v/(2N))\operatorname{sinc}(\delta v/N)
                   \cos(jv/(2N))\,\mathcal M(iv)\,dv .                         \tag{4}
$$
Here $\operatorname{sinc}t=\sin(t)/t$. Take $j=0$ for the unshifted case. Negative powers and the half-integral exponents in $q$ cause no ambiguity since the calculation is at the prescribed parity.

## 3. Through $v=4$ when $sL\le6$

We use the functions of the [central angle proof](../hook-coefficients/Center.md),
$$
 \lambda(z)=z^2/(4\sinh^2(z/2)),\quad
 T(Z,c)=(1-\lambda(Zc))/Z^2,\qquad T(0,c)=c^2/12 .
$$
Then $R_Z$ is the sum of $T(Z,a/N)$ minus the sum $H$ of $T(Z,b/N)$. Write $H_1$ for just the $h$ extra denominator terms. We have $R_Z\le P$. Cancel two ones and use the squares of $a/N$ from $L+1$ through $N$, with average at most $1-\alpha+\alpha^2/3+1/N$. In particular $M(Z)\le e^{PZ^2/2}$ in this range.

Here are the inequalities used, with [verification](scale.py). In the last two inequalities put
$C(Z)=2/((39+Z^2)(23+Z^2))+0.00014$.
$$
 \begin{aligned}
 &\sqrt{R_Z}>0.49,\qquad R_0\ge2.65,\qquad R_0\ge0.68P,\\
 &R_Z\ge0.58P\quad(Z\le1),\quad V\ge1\quad(1\le Z\le3),\quad V\ge12\quad(Z\ge3),\\
 &H\le0.34 R_Z\quad(Z\le3),\qquad
        0.1H+0.133H_1\le0.052R_Z\quad(Z\le2),\\
 &0.22H+0.133H_1\le0.27R_Z,\qquad
       0.283H+0.07H_1\le0.327R_Z\quad(Z\le10),\\
 &96(m+2)\le4R_Z Z^4\quad(Z\ge10),\\
 &402(m/12)^{3/2}e^{2P-7.5R_Z}\le1/32\quad(Z\le2),\\
 &(m+2)\min(Z C(Z),1/(3Z^3))\le0.16 R_Z^{3/2},\\
 &(m+2)\min(C(Z),1/(3Z^4))\le0.03 R_Z^2 .
 \end{aligned}                                                               \tag{5}
$$
The code takes intervals $[a,b]$ of length $0.01$ through $0.668$, shortening the last interval. Use $m_0=\max(40,500a)$ and steps of $1/8$ through $6/(1-b)$ for $Z$. For a lower bound on $R_Z/m$ discard the two numerator ones. Take the average over $j=1,\ldots,64$ of $T$ at the upper $Z$ and $c=1-bj/64$, then subtract an upper bound on $H/m$. For the latter take the average at the lower $Z$ and $c=\min(1-a,bj/64+1/500)$ plus $3T(Z,1)/m_0$ at the lower $Z$. These bounds follow from monotonicity of $T$ in each variable. For the prefix list in increasing order the $i$th index is at most $\min(L,i)$, giving the rounding allowance $1/500$. For the large numerator list use decreasing order, bounding its average below by the integral of $T(Z,1-\alpha t)$ on $[0,1]$. The exponential test decreases with $m\ge m_0$ after inserting these bounds since the magnitude of the negative exponent at $m_0$ exceeds two. The output covers [5,400 boxes](scale.txt).

### Principal interval bounds

As in [Sections 2 and 3 of the central angle proof](../hook-coefficients/Center.md#2-real-part), apply the single-factor bounds before summing the two lists. We get
$$
 0.60\le\frac{2A}{w^2}\le1.55,\qquad
  \frac{2A}{w^2}\ge0.938\quad(Z\le2),\qquad
  \frac{2A}{w^2}\le1.15\quad(Z=0,\ v\le8/3).                                  \tag{6}
$$
Indeed up to $Z=10$ the ratio for a single $T$ term is in $[0.87,1.223]$ and in $[0.94,1.09]$ at argument $vc\le8/3$. Each prefix entry has $c\le2/3$ since $x,y\le\min(L,m)$. Thus the errors beyond the first interval are bounded by $(0.22H+0.133H_1)/R_Z$ and $(0.283H+0.07H_1)/R_Z$ respectively. For $Z\le2$ the single-factor lower bound is $0.99$, giving the sharper lower bound by (5). For the short interval at zero use $1.09+0.15\cdot0.34<1.15$. At $Z\ge10$ the [quartic error per term](../hook-coefficients/Edge.md#2-the-integral-through-u1) bounds the error from $w^2/2$ by $0.30(m+2)(v/Z)^4\le0.20 w^2$.

The [single-factor phase estimate](../hook-coefficients/Center.md#3-phase) applies to all entries since each index is at most $N$. There are $m+2$ on each list. Thus (5) gives $|\Phi|\le0.16 w^3$, $|\Phi|/\sqrt V\le0.03w^3$. In (2), $\delta'/N\le ZP$ by integration, so $Z\sqrt P>1/2$. For $Z\le1$ this gives $V>0.145$ by (5). Hence
$$
 K\ge\max\{-\sqrt{1+\eta^2w^2},\,0.999-(0.16w^3)^2/2-0.04w^4\}
$$
with $\eta=2.8$ for $Z<2$ and $1.2$ otherwise, using $(s/2)\coth(s/2)<1.04$.

For (4), estimate each normalized summand on this interval, using its own $w=\sqrt{R_0}v$. The two normalized brackets are an average of cosines with frequency at most one in $v$. The shift cosine has the same bound on frequency. Since $1/\sqrt{R_0}<0.62$ and $\delta/(N\sqrt{R_0})\le1.25$, through $w=2.5$ the integral for that summand, multiplied by $R_0^{3/2}$, is bounded below by the integral of
$$
           0.999\, w^2\cos^2(0.62w)\operatorname{sinc}(1.25 w)
                                     e^{-1.15w^2/2}.
$$
Through $w=3.5$ the negative part costs at most $w^2 e^{-0.938w^2/2}$ times $\max(0,0.62w-1.57,1.25w/3.14-1)$, and thereafter use the same bound with factor one. This follows by comparison with the first zeros. The base function is positive on this interval of $v$ by the sine product.

The [integration check](integral.py) takes intervals of length $1/200$. In the tilted case use the bound for $K$ at right endpoints and (6) at right endpoints for gains and left endpoints for costs, including gains only through $w=1.7$. For (4) use the left endpoint for $w^2$ and the right endpoint for the other factors in the positive integral, bounding cosine and sinc below through degree ten. For negative contributions use the left endpoint in the exponential and the right for the remaining factors. The error beyond ten in all integrals is less than $18e^{-30}$ by integrating $(w^3/10)e^{-0.30w^2}$. The [lower bounds](integral.txt) exceed $1/5$ in the tilted case and $0.12$ in (4) in the indicated normalization. In particular the gain in (4) is greater than $0.12/(m/12)^{3/2}$ after taking the full convex combination.

## 4. Angles $v\ge4$ for $sL\le6$

Write $H(v)=2N\sin(v/(2N))$, $U(\xi)=2N\sinh(\xi/(2N))$. For a normalized base function $M$ we use
$$
 \begin{aligned}
  &5e^{-A}\min\left(\sqrt{m/12},\frac{\sqrt{m+2}}Z\right)
                   (2+16/Z)(v/4)^3\le1 &&(Z\ge2),\\
  &(m/12)^{3/2}|M(\xi)|\frac{|U(\xi)|^4}{|1-U(\xi)^2/(16N)|}\le1/32
                 &&(Z=2\ \text{or}\ v=4,\quad 0\le Z\le2).
 \end{aligned}                                                               \tag{7}
$$
Here $\xi=Z-iv$ and $v\le\pi N$. For $v=4$ the second bound follows from (5)–(6) since the rational multiplier is below $402$.

For the other two bounds use the [outer interval calculation](../hook-coefficients/Outside.md#3-bounds-on-a-box). We record the changes in [the new computation](outer.py). The two prefixes have total length at least $m-1$, upper index at most $L$ and length at least one each. Its $A_0$ is the sum of the logarithmic factors on these prefixes. Thus the analogue of (4) there is
$$
 A\ge A_0-\sum_{i=L+1}^N\log\coth(Zi/(2N))-\log(1+(v/Z)^2),
$$
using both numerator ones. On $a\le\alpha\le b$, $p\le Z\le q$ and $l\le v\le h'$ take $m_0=\max(40,500a)$. The same initial-prefix and sine-square integral bounds apply with $1-1/m_0$ in the lower bound for the two lengths divided by $m$ and cap $1/a-1$. Boxes with $2/a+1/m_0<3$ can be discarded by the length bounds.

In the [envelope test](../hook-coefficients/Outside.md#4-checking-the-envelopes) replace the leading square root inside the logarithm by $1+(U_*/p)^2$, with $U_*=\min(h',3.1416m_0/a)$ as there. For the first inequality in (7) use the displayed factors with $Z$ replaced by $p$. For the second use the factor
$$
     32(m/12)^{3/2}
          \frac{(v^2+4.001)^2}{0.999+0.024\,a v^2/m}
$$
and cost $2b_0$ bounded above at $a$, since $M(2)\le e^{2P}$. For fixed $h'=U_*$ the logarithmic growth constants are $1/2$ and $5/2$, otherwise $11/2$ and $15/2$ respectively by counting powers of $m/m_0$. The grid extends to $\alpha=0.668$, $Z\le19$ with clipping at $6/(1-b)$. The [verification](outer.txt) uses the two integral bounds and directed rounding from the cited calculation on 14,918 boxes.

For completeness, on the remaining unbounded corner $\alpha\le10^{-4}$ and $v\ge10^4$ we have $Z<6.1$. The sufficient bound is
$$
               A_0\ge0.45m+\log\big(2000(m/12)^{3/2}\big)+6\log v .
$$
Indeed the cost from the high numerator terms is less than $0.28m$, the scale cost is at most $m/6$, and the two extra numerator factors cost at most $2\log v$. If $\alpha v\le10$, the initial $0.4m-1$ or more indices with $j\le0.4m$ supply at least $(0.4m-1)\log(v/16)$ by the same sinc bound. If $\alpha v\ge10$, use $(0.4m-1/2)\log(1/(3.1\alpha))$ and $v\le3.1416m/\alpha$ by the same sine-square bound. Both suffice at $m=40$, with the differences increasing in $m$ and respectively $v$ or $1/\alpha$.

### Consequences on the contours

At $Z\ge2$ integrate the first bound in (7) with kernel at most $1+v/Z$ and $dw=\sqrt{R_Z}\,dv$, using $V\le m+2$. The cost is at most $1/5$.

For (4) apply the maximum modulus principle on $|\Re \xi|\le2$, $4\le-\Im\xi\le2\pi N-4$ to
$$
                   \mathcal M(\xi)\,U(\xi)^4/(1-U(\xi)^2/(16N)).
$$
The full function is holomorphic there by polynomiality of $F$ and $\Re(U^2)\le4.001-H(v)^2$. On the edges the normalized bracket product has modulus at most $e^2<8$ by the support bound. Use parity, reflection and (7). The modulus throughout the rectangle is thus bounded by $1/(4(m/12)^{3/2})$. On the imaginary axis the kernel in (4) has modulus at most $H(v)^2$ by $|\sin(\delta\theta)|\le2\delta\sin(\theta/2)$. The outer cost times $(m/12)^{3/2}$ is at most
$$
           \frac14\int_4^{\pi N}\left(\frac1{H(v)^2}+\frac1{16N}\right)\,dv
               \le\frac14(1/4+\pi/16)<0.12 ,
$$
as needed.

For (3) at $0<Z<2$ the individual base function could have poles on the imaginary axis. Deform only the outside part to $\Re\xi=2$, with a connecting segment at $v=4$. Use both halves of the contour, so the segments at $\pm\pi N$ cancel by periodicity of the coefficient integrand. On the new path $M(Z)\ge1$ by (5), and the exponential in (3) has modulus at most one. The last factor has modulus at most $|U|/Z\le2\sqrt{m/12}\,|U|$. With $dw=\sqrt{R_Z}\,dv$ the cost on the vertical portion is therefore at most
$$
 \frac{2}{32\sqrt{m/12}}
        \int_4^{\pi N}\left(\frac1{H(v)^3}+\frac1{16NH(v)}\right)\,dv
         <0.02 ,
$$
by $|U|\ge H(v)\ge8/\pi$ and the preceding integral. On the segment of length at most two use (7) at $v=4$, $|U|\ge8/\pi$ and the same factor estimate. This costs less than $0.01$. Here the half-contour normalization takes the real part. This completes the small-tilt estimate.

## 5. Large tilts

For $sL\ge6$ take $u=\theta/s$, $w=\sqrt V u$, $R=\min(m,1/s)$. Write $U_0$ for the sum of $\lambda(sj)$ on the two prefixes and $A_0$ for the sum there of
$$
 f_{sj}(u)=\tfrac12\log\big(1+u^2\lambda(sj)\operatorname{sinc}^2(sju/2)\big).
$$
We use the estimates of [the large tilt proof](../hook-coefficients/Edge.md) with the following constants. The [arithmetic checks](edge.py) use the [same directed bounds](../hook-coefficients/directed.py).

We have
$$
            U_0\ge21,\qquad U_0\ge0.85R,\qquad 0.81U_0\le V\le1.05U_0.
$$
If $m\ge120$, use 119 terms at $s=0.152$ in a single prefix. If $m<120$ then $L\ge382$, giving $s<0.10$ by the mean bound, and we use 39 terms there. For $R\ge20$ use at least $R-1$ terms with $sj\le1$ and $\lambda(1)>0.92$. The sum on the high numerator indices is at most $0.09(U_0+1)$ by log concavity. Subtract also two copies of $\lambda(s)$ and include at most three extra denominator terms to obtain the bounds on $V$.

For $u\le1$ the phase bound is $|\Phi|\le0.18w^3$. Indeed the two sums of $\kappa(z)=z\coth(z/2)\lambda(z)$ are at most $3.2U_0+6$ by the prefix ratio bound and $\kappa\le2$. Divide by $6V^{3/2}$. Similarly the sum of quartic error constants on the numerator list is at most $0.60+0.35R$, giving $A\le w^2/2+0.035w^4$. The lower estimate for $A_0$ in [Section 2 there](../hook-coefficients/Edge.md#2-the-integral-through-u1) is unchanged. The high numerator terms have total $f$ at most $0.05 U_0 u^2$ and also at most $0.0051R$. The two ones now cost $u^2$. Consequently, at $h_*=\min(1,w^2/16)$,
$$
    A\ge\frac{w^2}{1.05}
       \left(\max\left\{\frac{\max(1-0.75h_*,0.57)}{2+h_*}-0.05,0.178\right\}
               -\frac1{21}\right).
$$
The cited lower bound on $K$ with $\psi=0.18 w^3$ applies since $\sqrt V\ge4$ and $s\le0.152$. Integrate on the same mesh through nine, using $A\ge0.12w^2$ and $|K|\le w$ above nine. The lower bound exceeds $1/8$.

On $u\ge1$ the cost is at most
$$
              \sqrt V e^{0.0051 R}\int_1^{\pi/s}
                     (1+u^2)^{3/2} e^{-A_0}\,du .                             \tag{8}
$$
For $s\ge1/200$, take intervals $[p,q]$ starting at $1/200$, increasing the left end by a factor $1.05$ below $0.08$ and $1.01$ thereafter, rounded down to units of $10^{-15}$. Set
$$
 M_*=\lfloor3.30/p^2+3/p\rfloor+2,\quad
 h_*=\max(39,499-M_*),\quad
 t_*=\max\left(1,h_*-M_*,\left\lceil\frac{496p^2-3.30-6p}{p^2+2p}\right\rceil\right).
$$
Then $L\le M_*$, the sum of the prefix lengths is at least $h_*$, and the shorter prefix length $i$ is at least $t_*$. For the last bound use
$$
        (499-i)/2\le L\le1.65/p^2+(3+i)/p+1.5 ,
$$
bounding the shorter sum in the mean term by $i/p$. Increase $h_*$ to $2t_*$ if needed. Truncate to prefixes of total length $h_*$ with both at least $t_*$. On angles from $p$ to $\pi$ in steps $p/14$ rounded down, take the minimum of the two prefix products for $e^{2A_0}$ as in [Section 3 of the large tilt estimate](../hook-coefficients/Edge.md#3-beyond-u1), with the shorter length from $t_*$ through $\lfloor h_*/2\rfloor$. Use $V\le6.6/p+3$, $R\le1/p$ and the right endpoint divided by $p$ as upper bound on $u$ in the kernel. The cost on each of the [121 intervals](edge.txt) is below $1/8$.

For $s\le1/200$ the preliminary bound $A_0\ge0.08R$ in the same proof applies. Thus
$\sqrt V e^{0.0051 R-A_0/5}\le\sqrt{6.6R+3}\,e^{-0.0109R}\le14$. In the remaining four fifths use the following bounds.

* At $\theta\le0.075$ take 32 terms with $j\le31$. Then $sj\le0.16$, $j\theta/2\le1.1625$, giving $e^{-4A_0/5}\le(1+0.58u^2)^{-12}$ by the sinc lower bound through degree six. Use a mesh of $1/100$ from one through two, then $(1+u^2)^{3/2}\le3u^3$ and drop the one in the denominator.
* Through $\theta=0.3$ use ten terms with $j\le10$ as in the cited proof, giving $(0.43u^2)^{-4}$ with $u\ge15$.
* At $\theta\ge0.3$ take 39 terms with $j\le38$. The exponent from the two sine-square sums is at least $0.8(20-0.5/\sin(0.15))>13$. Each factor $\log\coth(sj/2)$ is at least $\log(1/(19s))$. Thus integrate $3u^3(19s)^{13}$ up to $\pi/s$.

The total is below $1/8$ by the [same check](edge.txt), proving (2) and the proposition. $\square$
