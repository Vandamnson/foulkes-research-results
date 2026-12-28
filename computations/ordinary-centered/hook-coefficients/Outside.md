# The remaining angles, $4\le N\theta\le\pi N$

Use the notation of [Section 4](Proof.md#4-the-remaining-integral) and [the scale bound](Center.md#1-the-scale). This note proves that the absolute integral on the indicated angles is at most $0.30$ for either choice of the contour in Section 4. We give the pointwise inequalities needed first, then their verification by [outside.py](outside.py) with [output](outside.txt).

## 1. Two pointwise inequalities

Put $v=N\theta$, $0<\alpha=m/N\le2/3$ and $Z=sN$. For $2\le Z\le6/(1-\alpha)$ we prove
$$
 e^{-A}\frac{10}{3}\min\left(\sqrt{m/12},\frac{\sqrt{m+1}}{Z}\right)
                         (2+16/Z)(v/4)^3\le1 .                                \tag{1}
$$
At $Z=2$ we also prove
$$
 e^{2m B(\alpha)-A}\frac32(m/12)^{3/2}
                \frac{(v^2+4.001)^2}{0.999+0.024\,\alpha v^2/m}\le1 .           \tag{2}
$$

For (1) use $dw=\sqrt{R_Z}\,dv$ with $\sqrt{R_Z}$ bounded by the minimum in (1), since the original denominator list has $m+1$ entries with $\lambda\le1$. The absolute kernel is at most $1+v/Z$ and
$$
                  \int_4^\infty (1+v/Z)(4/v)^3\,dv=2+16/Z .
$$
This proves the desired integral estimate for $Z\ge2$ when using the tilted contour.

## 2. Small tilts by the maximum modulus principle

We need a bound throughout the strip $|\Re \xi|\le2$, including the unit circle. Put
$$
       u(\xi)=2N\sinh(\xi/(2N)),\qquad
       G(\xi)=M(\xi)\frac{u(\xi)^4}{1-u(\xi)^2/(16N)} .
$$
For $\xi=Z+iv$ in the strip, write $h=2N\sin(v/(2N))$. Then
$$
 |u|^2=h^2+(2N\sinh(Z/(2N)))^2\le h^2+4.001,\qquad
                   \Re(u^2)\le4.001-h^2 .
$$
In particular $G$ is holomorphic there. We claim that on the rectangle $|\Re\xi|\le2$, $4\le\Im\xi\le 2\pi N-4$,
$$
                              |G(\xi)|(m/12)^{3/2}\le2/3.                    \tag{3}
$$
It suffices to work on the edges, and by evenness, conjugation and periodicity of the modulus, to use $Z\ge0$ and $v\le\pi N$. The logarithm of $M(Z)$ vanishes at zero with its first derivative, and its second derivative is $R_Z\le mB(\alpha)$. Thus $1\le M(Z)\le e^{2m B(\alpha)}$ here. On the vertical edge use (2), since $h\ge2v/\pi$ and
$$
 \left|1-\frac{u^2}{16N}\right|
       \ge0.999+0.024\,v^2/N .
$$
On the edge $v=4$ the rational multiplier in $G$ has modulus below $402$ and $A\ge0.95\cdot8 R_Z$. Now apply [the horizontal bound (2)](Center.md#1-the-scale). This proves (3).

In either integral the absolute kernel is at most $R_0 h^2$. For the unit circle use $|\sin(\delta\theta)|\le 2\delta\sin(\theta/2)$ since $2\delta$ is a positive integer. For the tilted integral use
$$
     |K|\le\sqrt{1+\frac{\sin^2(\theta/2)}{\sinh^2(s/2)}}
            \le\sqrt{1+h^2/Z^2}\le R_0 h^2
$$
since $Z\sqrt{R_0}>1$, $R_0\ge1.5$ and $h\ge8/\pi$. In either case the absolute characteristic function is at most $|M(\xi)|$ and $dw\le\sqrt{R_0}\,dv$. By (3) the integral is at most
$$
 \frac23\int_4^{\pi N}
                 \left(\frac1{h^2}+\frac1{16N}\right)\,dv
       \le \frac23\left(\frac14+\frac{\pi}{16}\right)<0.30.
$$
Indeed $|u|\ge h$, and the integral of $1/h^2$ is $\cot(2/N)/(2N)$. It remains to prove the pointwise bounds.

## 3. Bounds on a box

Return to the original lists in [Section 3](Proof.md#3-reduction-to-an-integral). Put $c(z)=\log\coth(z/2)$, and sum $f_{sj}(v/Z)$ over the two prefixes of lengths $x,B$ to obtain $A_0$. Then
$$
 A\ge A_0-\sum_{i=L+1}^N c(Zi/N)-\log\sqrt{1+(v/Z)^2}.                         \tag{4}
$$
Indeed the last term bounds $f_{sd}$ and we have discarded two nonnegative denominator terms.

Use a box
$$
  a\le\alpha\le b,\qquad p\le Z\le q,\qquad l\le v\le h.
$$
In this section $h$ denotes the upper endpoint, which may be infinite. Write
$$
 m_0=\max(30,401a),\quad f=1-1/m_0,\quad K=1/a-1.
$$
At $a=0$ use $K=\infty$. Each prefix has length at most $Km$ and together their lengths total at least $fm$. An upper bound for the sum of $c$ in (4), **divided by $m$**, is
$$
                     C_*=\int_0^1 c\big(p(1-bt)\big)\,dt .
$$
This follows by taking a left sum for the increasing integrand at $t=0,1/m,\ldots,(m-1)/m$.

For a nonnegative decreasing function $F_*$ write $I(F_*,f,K)$ for the sum of its integrals from zero to $\min(f,K)$ and from zero to $\max(0,f-K)$. Use this only for $0\le f\le2K$. This minimizes the sum for two lengths at most $K$ of total at least $f$, by moving length to the longer interval. We give two lower bounds $P_*$ for $A_0/m$.

**Initial part of the sine.** For finite $h$ use $I(F_*,f,K)$ with
$$
 F_*(t)=\tfrac12\log\left(1+(l/q)^2\lambda(qr)
                  \operatorname{sinc}^2(hr/2)\right),\qquad r=b(t+1/m_0),
$$
setting the function to zero at $hr\ge 2\pi$. Indeed, on $(j-1)/m<t\le j/m$ we have $j/N\le r$, and sinc decreases on $[0,\pi]$. Integrating over the two normalized prefix lengths proves the bound.

**Summing sine squares.** Take $a>0$, $D=1/(al)$. Use zero if $f-2D\le0$. Otherwise use $I(F_*,f-2D,K-D)$ with
$$
                  F_*(t)=\tfrac12 c\big(qb(D+t+1/m_0)\big).
$$
By concavity $f_{sj}\ge c(sj)\sin^2(j\theta/2)$. The first $n$ sine squares have sum at least
$$
   \frac n2+\frac14-\frac1{4\sin(\theta/2)}
             \ \ge\ \frac{n-1/\theta}{2}\ \ge\ \frac{n-mD}{2}.
$$
Use $1/\sin t\le1+1/t$ on $(0,\pi/2]$, which follows from $\sin t\ge t-t^3/6$. Since $c(sj)$ decreases, partial summation bounds the weighted sum below by the integral of $c(s\lceil u\rceil)/2$ from $mD$ to $n$, using zero when $n<mD$. After dividing by $m$ and changing variables $u=m(D+t)$, the two remaining normalized lengths are at most $K-D$ and total at least $f-2D$. This proves the second bound.

## 4. Checking the envelopes

For (1) let $D_*(m,v)$ denote the factor following $e^{-A}$, with $Z$ replaced by $p$. For (2) take the factor following $e^{2mB(\alpha)-A}$ with $\alpha$ replaced by $a$. In both cases this only increases the bound. Put $C=0$ for (1) and $C=2B(a)$ for (2). It suffices to check
$$
 m_0(P_*-C_*-C)\ge
   \max\left(k,\log\left(\sqrt{1+(U/p)^2}\ D_*(m_0,U)\right)\right),           \tag{5}
$$
where $U=\min(h,3.1416m_0/a)$, with the second entry infinite at $a=0$. For (1) use $k=1/2$ if $U=h$, and $9/2$ otherwise. For (2) the corresponding choices are $5/2$ and $13/2$.

To see this, at $m\ge m_0$ we have $v\le\min(h,3.1416m/a)$. Both factors inside the logarithm increase with the angle. If $U=h$ one can simply replace $v$ by $h$. The growth factor relative to $m=m_0$ is at most $(m/m_0)^k$, allowing one power for the denominator of the rational function in (2). Otherwise replace $v$ by $U(m/m_0)$, using at most one extra power for the square root and three or four for the angle in $D_*$. In (2) its denominator now increases along the ray. This proves the claimed growth in each case. Since $\log(m/m_0)\le m/m_0-1$, (5) suffices by (4).

**Finite verification.** The [program](outside.py) uses the right sums of 32, 96 or 192 equal subintervals on each integral. Thus the numerator integral is rounded up, and each of the lower bounds is rounded down. The initial grid on $\alpha$ has endpoints $0,0.0001,0.01,0.02$, the multiples of $1/40$ through $26/40$, then $2/3$. At $Z=2$ check (2). For (1) use endpoints $2,3,4,6,9,12,18$, clipping the upper bound at $6/(1-b)$. Start the angle at four and double the endpoint up to $3.1416m_0/a$, rounded up. Above that include a last unbounded box with only the sine square bound. At $a=0$ stop at $10^4$ and use the argument below. Bisect boxes as necessary. The test passes on [17,685 boxes](outside.txt).

All real endpoints use a unit of $10^{-15}$, rounding in the direction enlarging the domain or weakening an inequality. For example the cap $K$ is rounded up, the length $f$ down and $D$ up. See [the elementary routines](directed.py) for exponentials and square roots. The lower sinc uses the alternating expansion through degree 14, cut at zero and discarded at argument $3.14159$. For logarithms reduce by powers of two to $[1,2]$, then use twice the series for $\operatorname{arctanh}$ with argument at most $1/3$. Keep ten terms, with zero or twice the 21st power as bounds for the remainder of the undoubled series. The bounds $0.693147180559945<\log 2<0.693147180559946$ follow from 18 terms at $1/3$.

**The unbounded corner.** It remains to check $\alpha\le10^{-4}$, $v\ge10^4$. Then $2\le Z<6.1$, $c(Z(1-\alpha))<0.28$. A sufficient condition for both (1) and (2) is
$$
    A_0\ \ge\ 0.45m+\log\big(100(m/12)^{3/2}\big)+5\log v.                    \tag{6}
$$
This follows from (4), $2B(\alpha)\le1/6$, $\sqrt{1+(v/Z)^2}\le v$ and the displayed factors in (1) and (2).

If $\alpha v\le10$, keep prefix indices $j\le0.4m$. There are at least $0.4m-1$ of them. They satisfy $sj<0.001$, $j\theta/2\le2$, so each $f_{sj}\ge\log(v/16)$ using $\operatorname{sinc}(2)>0.45$. This suffices in (6) at $m=30$, $v=10^4$, and the difference increases with either variable.

If $\alpha v\ge10$, the sine square sum over both prefixes is at least $0.4m-1/2$. Every $c(sj)\ge\log(1/(3.1\alpha))$. Thus compare
$$
 (0.4m-1/2)\log(1/(3.1\alpha))
      \quad\text{with}\quad
 0.45m+\log\big(100(m/12)^{3/2}\big)+5\log(3.1416m/\alpha).
$$
The left side is larger at $m=30$, $\alpha=10^{-4}$ and the difference increases with $m$ and with $1/\alpha$. Since $v\le\pi m/\alpha$, this finishes (6) and the proof.
