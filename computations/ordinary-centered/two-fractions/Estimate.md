# Coefficients of the boundary products

Use [Boundary, Section 4](Boundary.md) and its normalized polynomials $X,Y$. Here $X$ is an unmarked target, $Y$ an assigned product with sign removed, and
\[
                     \delta_0 a\le H=o(a^2).
\]
All constants in this note may depend on the fixed limiting data. We give the estimates in detail because the number of Schur factors can grow and a polynomial loss in $a$ could overwhelm the comparison.

## 1. Tilt and variance

By [Support](Support.md), the principal specialization of $X$ is of the form
\[
                 X(t)=\prod_{i=1}^{a+q}(1-t^{N_i})/(1-t^{h_i}),
\]
where $\zeta_1 a\le N_i\le C a$, $1\le h_i\le C a$ and the hooks include every size up to $c_1a$ for some $c_1>0$ by the ground column. The number of occurrences of any fixed size is $O(a^{5/6})$. The ground column has height $R\sim Aa$ with $0<A<1$ and degree $f\sim a$ for its underlying form. It contributes a rectangular partition polynomial of degree $R(f+1-R)\asymp a^2$.

Choose $s>0$ giving tilted mean $H$, that is,
\[
             H=-\frac{d}{ds}\log X(e^{-s})
                =\sum_i\left(\frac{h_i}{e^{s h_i}-1}
                                      -\frac{N_i}{e^{s N_i}-1}\right).
                                                                    \tag{1}
\]
There is a unique solution since the mean strictly decreases by the variance and the rectangular factor alone has mean of order $a^2$ at zero. If $as$ stayed bounded that factor would still have mean of order $a^2$. Indeed in its product formula pair $h=i$ with $N=f+1-R+i$ for $1\le i\le R$, and scale by $a$. The limiting difference divided by $a$ is strictly positive throughout the compact range, using $(1-A)/2$ at zero tilt after scaling. All other factors have nonnegative mean as polynomials with nonnegative coefficients. Thus $as\to\infty$.

On the other hand by hook repetition and (1),
\[
       \delta_0 a\le H\le C a^{5/6}\sum_{j\ge1}j/(e^{sj}-1)
                                  \le C' a^{5/6}/s^2 .
\]
For the last estimate integrate the decreasing integrable function $x/(e^x-1)$. Consequently $s\to0$ and $1/s\gg a^{1/12}$.

Let $V$ be the second derivative of $\log X(e^{-s})$. Denote the variance sum for the reciprocal factors alone by $V_H$ and put $B=\lfloor1/s\rfloor$. Then
\[
            c B/s^2\le V_H=\sum_i\frac{h_i^2 e^{-s h_i}}
                                {(1-e^{-s h_i})^2}\le C a/s^2,
                 \qquad V=(1+o(1))V_H .                            \tag{2}
\]
Use the first $B$ ground sizes for the lower bound. The numerator variance cost is at most $C a^3 e^{-\zeta_1 as}=o(B/s^2)$.

For $Y$ set aside the bounded prefactor polynomial and denote the remaining normalized product by $Y_0$. The same support bounds hold with possibly smaller positive constants. Its reciprocal variance is comparable with $V_H$. Indeed the merged labels are unchanged. All other labels have bounded width on the binary side, so each size occurs there only boundedly often. Their total reciprocal variance on either side is $O(s^{-3})$, by summing $j^2 e^{-sj}/(1-e^{-sj})^2$ for $j\ge1$. Each side's ground column alone supplies a lower bound of this order. This proves comparability even if the number of changed deficit boxes diverges. The numerator cost remains negligible. Write $V_Y\asymp V$ for the variance of $Y_0$.

## 2. Angular estimates

Let $P$ denote $X$ or $Y_0$, with variance $V_P$. Set $t=e^{-s+i\theta}$. The real-normalized modulus satisfies
\[
           |P(t)|/P(e^{-s})\le
             \exp\big(-c_2 B\min(\theta^2/s^2,1)\big),
                                 \qquad |\theta|\le\pi .             \tag{3}
\]
To verify this, the contribution of a length $n$ in the numerator to the logarithm of the modulus ratio is $\frac12\log(1+\sin^2(n\theta/2)/\sinh^2(ns/2))$. The sum of numerator contributions is at most $C a e^{-\zeta_2 as}\min(a^2\theta^2,1)$ with a fixed $\zeta_2>0$. The first $B$ sizes in the denominator contribute a negative term with magnitude at least $c\min(B^3\theta^2,B)$ by summing the squared sines. For $|\theta|\le10/B$ sum through $B/10$, and for larger angles use the cosine progression. The former positive contribution is little-oh of this bound at nonzero angles since $(a/B)(1+as)^2e^{-\zeta_2 as}\to0$.

For the central interval we also have
\[
 \left|\frac{d^3}{d\theta^3}\log P(e^{-s+i\theta})\right|
                                    \le C V_P(\log a)/s.           \tag{4}
\]
A reciprocal or numerator of size $h$ costs at most
\[
  \left(\frac{h^2 e^{-sh}}{(1-e^{-sh})^2}\right)
                 h\,\frac{1+e^{-sh}}{1-e^{-sh}},
\]
by differentiating the convergent logarithm series. For $sh\le12\log a$ the second factor is $O((\log a)/s)$. The rest in total is $O(a^4 a^{-12})$. Use (2) and its analogue for $Y_0$.

Thus on $|\theta|\le\delta s/\log a$ with sufficiently small $\delta$, the real-normalized modulus is bounded by $\exp(-V_P\theta^2/4)$. At $\theta=u/\sqrt V$ for bounded $u$, we have
\[
               e^{-iH\theta}X(e^{-s+i\theta})/X(e^{-s})
                                      \longrightarrow e^{-u^2/2}
\]
by (1) and (4), since $s\sqrt V\gg\sqrt B\gg\log a$ with the ratio to $\log a$ tending to infinity. On the remaining interval (3) gives decay $\exp(-c B/(\log a)^2)$, faster than any inverse power of $a$.

## 3. The binary difference

Fourier inversion with $1-e^{-s+i\theta}$ now gives
\[
                [t^H]\,(1-t)X(t)
                      \sim \frac{e^{sH}X(e^{-s})s}{\sqrt{2\pi V}} .
\]
Indeed the multiplier divided by $s$ is bounded on the central interval and tends to one at each fixed scaled angle. For $Y$ use the same real parameter and take absolute values, retaining only the Gaussian bound with $V_Y\asymp V$. The prefactor modulus is bounded by its real value. We obtain
\[
      \left|[t^{H-h}]\,(1-t)Y(t)\right|
                          \le C e^{s(H-h)}Y(e^{-s})s/\sqrt V.
\]
Division proves (5) of [Boundary](Boundary.md). No normal approximation at the mean of the shifted product is needed.
