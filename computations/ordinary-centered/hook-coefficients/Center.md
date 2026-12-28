# The central angle through $N\theta=4$

We use [Sections 3 and 4](Proof.md#3-reduction-to-an-integral) with $0\le Z\le6/(1-\alpha)$. This note gives a lower bound greater than $0.35$ for either central integral and the horizontal boundary estimate used in [the outer angle proof](Outside.md). Numerical comparisons involving compact boxes use [center.py](center.py), with [output](center.txt) and [elementary bounds](directed.py). The rounding unit is $10^{-15}$.

## 1. The scale

Cancel $W$ in the two exponent lists. If $L=t$ cancel $H$ and $d$ as well, using $1,\ldots,y$ for $d$. Pair the remaining numerator and denominator lists in increasing order. If instead $L=y>t$ pair $N$ with $H=m$ and $d$ with one copy of 1. Pair the rest in increasing order. Thus in either case there are $m-2$ regular pairs $(a_i,b_i)$ with
$$
             a_i\ge L+i,\qquad b_i\le\min(L,i+1),
$$
and at most two extra pairs with numerator at least the denominator and denominator at most $m$. Write $c=a/N$ or $b/N$ for the normalized exponents.

Put $T(Z,c)=(1-\lambda(Zc))/Z^2$, with $T(0,c)=c^2/12$. Then $R_Z$ is the sum of $T(Z,a/N)-T(Z,b/N)$ over all pairs. It decreases with $Z$, since $\partial_Z T=(\kappa(Zc)-2)/Z^3$ is decreasing in $c$. At zero
$$
 R_0\le m B(\alpha),\qquad
 B(\alpha)=\frac1{12}\min\big(1,1-\alpha+\alpha^2/3+0.003\big).
$$
Indeed discard the subtraction except to cover $d$ by $W$ on the original lists. The mean of the squares of $(L+1)/N,\ldots,1$ is at most the integral average $1-\alpha+\alpha^2/3$ plus $1/N$, as is seen by summing squares.

For $Z\le1$ we will also use $R_Z\ge0.84 R_0$. At $z=Zc\le1$ the derivative of $T$ in $c$ is
$$
                  c\lambda(z)\frac{z\coth(z/2)-2}{z^2}.
$$
Here $\lambda(z)\ge0.92$ and $z\coth(z/2)-2\ge z^2/6-z^4/360$ by expansion of the partial fractions of $\coth$, or by multiplying by $\sinh(z/2)$ and comparing the power series. This proves the bound by integration over each pair.

Write $H_*=\sum_b T(Z,b/N)$ for the sum on the reduced list, and
$$
                     C(Z)=\frac2{(39+Z^2)(23+Z^2)}+0.00014 .
$$
We use the following inequalities:
$$
 \begin{aligned}
  \sqrt{R_Z}&>0.45, & R_Z&\ge1.5 &&(Z\le2),\\
  V=Z^2R_Z&\ge1 &&&&(1\le Z\le3),\\
  H_*&\le0.32R_Z &&&&(Z\le3),\\
  H_*&\le1.1R_Z &&&&(Z\le10),\\
  9.6m&\le0.24 R_Z Z^4 &&&&(Z\ge10),\\
  m\min(ZC(Z),1/(3Z^3))&\le0.16 R_Z^{3/2},\\
  m\min(C(Z),1/(3Z^4))&\le0.03 R_Z^2 .
 \end{aligned}                                                               \tag{1}
$$
The first bound holds on the full range. At zero use infinity for the inverse powers. We will also use
$$
  402(m/12)^{3/2}\exp\big(2m B(\alpha)-7.59 R_Z\big)<2/3
                          \qquad(0\le Z\le2).                                 \tag{2}
$$

**Verification of (1) and (2).** Subdivide $\alpha$ in intervals $[a,b]$ of length $1/100$ up to $2/3$, and $Z$ in steps of $1/8$ through $6/(1-b)$, rounding the last step up. Set $M_*=\max(30,401a)\le m$. With $t\in(0,1]$ choose $i=\lceil(m-2)t\rceil$. The normalized regular numerator is at least $1-b(1-t)-2t/401$ and the denominator at most $\min(1-a,bt+2(1-t)/401)$. On 40 equal subintervals take the left end in the first expression and the right end in the second. For a lower bound $r_*$ on $R_Z/m$, average the positive parts of the corresponding differences of $T$ at the **upper** $Z$, then multiply by $1-2/M_*$. This uses monotonicity in $c$ and monotonicity of differences in $Z$. For an upper bound on $H_*/m$ use the denominator average at the lower $Z$ and add $2T(Z,b)/M_*$ there.

Substitute these bounds, taking the lower argument for $C$ and the upper argument for positive powers in an upper bound. After division by $m$ the hardest inequalities occur at $M_*$. In (2) use $B(a)$ and $J=7.59 r_*-2B(a)$, with $J M_*>2$. The check imposes the stronger $(2008/3)(M_*/12)^{3/2}e^{-JM_*}<1$. Monotonicity now follows by differentiation. This accounts for all 5,400 boxes.

## 2. Real part

For $v\le4$ and $z=Zc$, $p=vc$ let
$$
 h(z,p)=\tfrac12\log\frac{1+(p/z)^2}{1+(p/z)^2\lambda(z)\operatorname{sinc}^2(p/2)} .
$$
Use limits at zero. Then $A$ is the numerator sum of $h$ minus the denominator sum. At $Z=0$ all factors are positive since $v<2\pi$, and $M(iv)=e^{-A}$.

For $0\le z\le10$, $0\le p\le4$, divide $h$ by $(1-\lambda(z))p^2/(2z^2)$. The ratio lies in $[0.87,1.223]$, has lower bound $0.99$ for $z\le2$, and lies in $[0.94,1.09]$ for $p\le8/3$. Here are details for the finite verification. Set
$$
 r(z)=\frac{2\cosh z-2-z^2}{z^4},\quad
 t(p)=\frac{2\cos p-2+p^2}{p^4},\quad
 D_0=\frac{r(z)}{1+z^2r(z)},\quad
 Y=1-\frac{p^2}{z^2+p^2}\left(1-\frac{t(p)}{r(z)}\right).
$$
Then $D_0=T(z,1)$ and the ratio equals
$$
                        Y\sum_{k\ge0}\frac{(p^2 D_0Y)^k}{k+1}.
$$
Use steps of $1/20$ in both variables. The function $r$ increases and $t$ decreases by their series, using alternating decreasing terms for the derivative of $t$. Use terms through power 48 with twice the magnitude of the next term as error. Bound the fraction $p^2/(z^2+p^2)$ and the ratio $t/r$ separately by their endpoints. Use monotonicity of $D_0$ in $z$. Keep the first 32 terms of the last series and bound the rest by a geometric tail. This gives the stated bounds.

On the denominator list $p\le8/3$. Since $w=\sqrt{R_Z}v$, (1) and the bounds just proved give
$$
          0.60\,w^2/2\le A\le 1.55\,w^2/2,\qquad
          A\ge0.95\,w^2/2\ \text{ if }Z\le2.                                 \tag{3}
$$
Indeed for $Z\le10$ the lower coefficient is at least $0.87-0.22(1.1)$, the upper at most $1.223+0.283(1.1)$, and for $Z\le2$ the lower is at least $0.99-0.10(0.32)$. For $Z\ge10$ apply [the estimate for each $f_z$](Edge.md#2-the-integral-through-u1) to the reduced lists. The error on either side of $w^2/2$ is at most $0.30m(v/Z)^4$, which is at most $0.24w^2/2$ by (1).

## 3. Phase

Take $Z>0$. Put $u=v/Z$ and $j_z(p)=u-\arctan u-g_z(u)$ with $u=p/z$. We claim for $p=vc$, $z=Zc$ that
$$
                 0\le j_z(p)\le v^3\min(ZC(Z),1/(3Z^3)).                       \tag{4}
$$
To check the lower bound differentiate at fixed $z$,
$$
 \partial_p j_z(p)=\frac{p^2}{z(z^2+p^2)}
 -\frac{\coth(z/2)}2
    \frac{p^2\operatorname{sinc}^2(p/2)}
         {4\sinh^2(z/2)+p^2\operatorname{sinc}^2(p/2)} .
$$
It suffices that
$$
 \operatorname{sinc}^{-2}(p/2)\ge
 \kappa(z)/2+\frac{p^2\lambda(z)}{z^2}\big((z/2)\coth(z/2)-1\big).
$$
The right side is at most $1+p^2/12$ by $\kappa(z)\le2$ and $(z/2)\coth(z/2)\le1+z^2/12$. The left side is at least this much by the partial fractions of $\csc^2$ on $(-\pi,\pi)$, pairing opposite poles. Now $j_z(0)=0$.

One upper bound follows from $u-\arctan u\le u^3/3$. For the other use Euler's product
$$
 \frac{\sinh(\xi/2)}{\xi/2}
        =\prod_{k\ge1}\left(1+\frac{\xi^2}{(2\pi k)^2}\right).
$$
At $\xi=z-ip$ take the negative of the argument, subtracting its linear part in $p$. Indeed $\sum_{k\ge1}e^{-kz}\sin(kp)/k$ is the negative argument of $1-e^{-z+ip}$. With $D_k=(2\pi k)^2+z^2$ the resulting identity is
$$
 j_z(p)=\sum_{k\ge1}\left(\arctan\frac{2zp}{D_k-p^2}-\frac{2zp}{D_k}\right)
      \le 2zp^3\sum_{k\ge1}\frac{1}{D_k(D_k-p^2)} .
$$
Here $p\le4<2\pi$, so the branches are continuous and every denominator is positive. After removing $Zv^3$ the terms increase with $c\le1$, since $c^2/(A+B c^2)$ does so for $A>0$ and positive denominator. At $c=1$ the first term is bounded by $2/((39+Z^2)(23+Z^2))$. The rest are bounded by
$$
             \frac{1/720-2/(2\pi)^4}{1-16/(4\pi)^2}<0.00014
$$
by $\zeta(4)=\pi^4/90$. This proves (4).

The phase is, up to sign, a difference of two sums of the $j_z$ since the constant $u-\arctan u$ cancels. There are at most $m$ terms on each side. By (1)
$$
              |\Phi|\le0.16 w^3,\qquad |\Phi|/\sqrt V\le0.03 w^3.              \tag{5}
$$

## 4. Integrals

In the tilted integral $\delta>\sigma_0$ implies $Z\sqrt{R_0}>1$. Thus $V>0.84$ if $Z\le1$, and $V\ge1$ for $1\le Z\le3$. At $Z\ge3$ the verification in (1) gives $V\ge12$. Since $\theta\le4/401$, using (5) and $(s/2)\coth(s/2)<1.04$ gives
$$
 K\ge\max\left(-\sqrt{1+1.2^2 w^2},\
             0.999-(0.16w^3)^2/2-0.04w^4\right).
$$
The upper limit $4\sqrt{R_Z}$ exceeds $1.8$. Integrate with (3) on a mesh of $1/100$ through ten, keeping positive contributions only through $1.7$. Use the kernel bound at the right end. Use the upper bound for $A$ at the right end for positive contributions, the lower bound at the left end for negative ones. A negative interval may be included beyond the actual limit.

In [the unit circle integral (3)](Proof.md#4-the-remaining-integral), the upper limit $4\sqrt{R_0}$ exceeds four. Keep the lower bound $0.999 w^2(1-w^2/6)$ for the kernel through two, since $\delta\le\sigma_0$, then discard the interval up to three. Bound the negative part by $w^2$ beyond three. Use (3) with its improved lower bound for $A$, and the same mesh, rounding each factor separately. Beyond ten in either calculation the negative contribution is bounded by
$$
                   \int_{10}^\infty (w^3/10)e^{-0.3w^2}\,dw <18e^{-30}.
$$
The resulting lower bounds in the two calculations exceed $0.35$.
