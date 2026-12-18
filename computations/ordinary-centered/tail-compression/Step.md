# A central estimate with a cap and a moving mean

Use the one-row deletion notation in [Terminal](Terminal.md). Here and in the next two notes let $H=\log b$, $n,d\le b$, $r=n-1$, $\sigma=\sqrt x$, $F\ge B_r(\rho)$ and $w=x/F^2$. We put
\[
              g=d+\tfrac12-\xi,\quad u=g/\sigma,\quad
              l(u)=\min(1,u),\qquad M=H^{19/4}.
\]
The half unit places the continuous boundary midway between the last allowed and first forbidden lattice levels. Fix any constants $c_1,c_2>0$ and assume
\[
                           w\ge c_1 M,\qquad u\ge c_2 H^{-1/2}.      \tag{1}
\]
All little-oh estimates in this note are uniform at fixed $c_1,c_2$ as $b$ grows.

## 1. Normal integral

Use the functions in [Tilt](../logarithmic-traces/Tilt.md) and [Small-gap](../logarithmic-traces/Small-gap.md), here without any tangent extension unless specified. With $\varphi$ the standard normal density, put
\[
  f(u)=\min_t\log\int_{-\infty}^u e^{t y}\varphi(y)\,dy,\qquad
                               \beta(u)=f'(u).
\]
For every $u>0$ the minimum is attained at $\beta(u)>0$ and the corresponding probability measure has mean zero. Integration by parts and differentiation at the minimum give
\[
 u\beta(u)<1,\qquad f''(u)=-u\beta(u)/(1-u\beta(u)),\qquad
 e^{f(u)}\asymp l(u),\qquad |f''(u)|\le C/l(u)^2 .                 \tag{2}
\]
The last two estimates follow as in Small-gap, Section 1. More explicitly, for $0<u\le1$, integration on $[-u,0]$ gives the lower bound and the trial parameter $1/u$ gives the upper. The probability density on $[-u,0]$ is at least $c/u$, so its variance $1-u\beta(u)$ is at least $c u^2$. Also $\beta(u)\ge c/u$ in this range by $\beta(u)=e^{u\beta(u)}\varphi(u)e^{-f(u)}$. For $u\ge1$ use integration on $[-1,0]$ and $\beta(u)\le C\varphi(u)$.

## 2. Local estimates including the lattice boundary

In ordinary dimension branching of $\rho$ to a child $\nu$ remove one degree $X=|\rho|-|\nu|$ and write
\[
  Y=(X-\xi)/\sigma,\qquad V=r(x'/x-1),\qquad
           B(Y)=\mathbf1_{X\le d}\exp(\beta(u)Y-f(u)).
\]
Use $l=l(u)$. Then for some absolute $c>0$,
\[
 \begin{split}
 \mathbb E B(Y)&=1+O(w^{-1/2}+1/(x l^2)),\\
 |\mathbb E[B(Y)Y/l]|&\le C(w^{-1/2}+1/(x l^2)),\\
 \mathbb E[B(Y)e^{c|Y|/l}]&\le C,\qquad 0\le B(Y)\le C/l .         \tag{3}
 \end{split}
\]
These estimates also hold with $X$ sampled from any single interlacing child of $\rho$ at rank $r-1$, using the **same** $\xi,\sigma,d,u$ in the test.

For detail, at every lattice point $y=(m-\xi)/\sigma$, $m\in\mathbb Z$, the mass of $X=m$ is
\[
                 \sigma^{-1}\{\varphi(y)+O(w^{-1/2}e^{-c_3|y|})\}. \tag{4}
\]
Use the centered transform in [Contour](../logarithmic-traces/Contour.md) and the proof of [Correction, Section 1](../conditional-moments/Correction.md). Shift the extraction line to real part $\pm1/\sigma$ with sign agreeing with $y$. The factor from the desired degree has modulus $e^{-|y|}$. On the central segment the difference from $e^{s^2/2}$ in the scaled variable $s=\pm1+i t$ has integral $O(w^{-1/2})$, since the log difference there is bounded by $C(|s|^2/r+|s|^3/\sqrt w)$ and both exponentials have a Gaussian envelope. The outer segment costs $O(\sigma e^{-c_4 w})$ by Contour (5), absorbed since $\log\sigma=O(H)$. The shift works for nonintegral $\xi$ as the two centering factors cancel before integration. At every interlacing child the mean changes by at most $C F$, variance by $C F^2$ and width is bounded by $3F$, by [Window, Section 2](../logarithmic-traces/Window.md). Rewriting its Gaussian in the old variables gives (4) by the mean value theorem with a smaller $c_3$.

The error term in (4) sums against $B(Y)$, also times any fixed polynomial in $Y/l$ and $e^{c|Y|/l}$ for small $c$, to $O(w^{-1/2})$. For $u\le1$ use $\beta(u)\ge c_5/u$, $\beta(u)u\le1$ and scale by $l=u$. For $u\ge1$ use the decay in (4). The mesh $1/(\sigma l)$ in the scaled variable tends to zero uniformly. For the first two main terms in (3) use midpoint quadrature up to $u$ on the lattice cells. The integral of the absolute second derivative of $e^{\beta y-f}\varphi(y)$ or $(y/l)e^{\beta y-f}\varphi(y)$ on $(-\infty,u]$ is at most $C/l^2$ by the same scaling. The total error is bounded by this integral times the squared mesh $1/x$ in $y$, by integrating the Taylor remainder in each cell. This proves (3), since the exact normalized integrals are one and zero. The exponential moment bound follows by the same scaled sum estimate on the Gaussian.

The variance martingale estimate [Transfer, (3)](../logarithmic-traces/Transfer.md) gives
\[
         \mathbb E[|V|^i e^{c\sqrt w |V|}]\le C_i w^{-i/2}          \tag{5}
\]
for fixed $i\ge0$ and small enough $c$. It uses only ordinary branching, with no integrality assumption on the mean.

## 3. Moving the scale

The balanced restriction of $(L,\rho)$ requires
$X\le d$ and $L'=L-d+X\ge\rho_1$ by [Separated, (1)](../logarithmic-traces/Separated.md). Under (1) of this note the second condition is automatic. Indeed $L=d+r(g-1/2)$, $|X-\xi|\le rF$ and $g/F=u\sqrt w\to\infty$. The next tail statistics satisfy
\[
             g'=g+\sigma Y/(r-1),\qquad
             u'=\frac{u+Y/(r-1)}{\sqrt{1+V/r}} .
\]
Both $|g'/g-1|\le C/(u\sqrt w)$ and $|V|/r\le C/w$ hold deterministically. Define the unnormalized transition by giving ordinary tail branching the multiplier
\[
                 Q=\mathbf1_{X\le d}\exp((r-1)f(u')-r f(u)).
\]
On allowed steps,
\[
                    |\log(Q/B(Y))|\le C(|V|+Y^2/(r l^2)).         \tag{6}
\]
Indeed $u\beta(u)\le1$ bounds the effect of the scale change by the change in its logarithm times $r-1$. The shift of $u$ at fixed scale has Taylor error bounded using (2), since the two arguments have comparable size.

Put
\[
             e_H=\frac1{\sqrt{w l}}+\frac1{x l^2}+\frac1r
                       =o(H^{-2}) .                               \tag{7}
\]
Here $l\ge c H^{-1/2}$, $x\ge w$ and $w\le Cr$. We have
\[
 \begin{split}
   |\mathbb E Q-1|+|\mathbb E[Q Y/l]|+\mathbb E[Q|V|]&\le C e_H,\\
          \mathbb E[Q e^{c(|Y|/l+|V|)}]&\le C,\qquad
                     \mathbb E|Q-B(Y)|\le C e_H.                   \tag{8}
 \end{split}
\]
To check the errors, $Y^2/(r l^2)\le C |Y|/(l^2\sqrt w)=o(|Y|/l)$ on the full box. In (6) expand $e^{C |V|}\le1+C|V|e^{C|V|}$, adjusting constants. Terms involving $|V|$ cost at most $C/\sqrt{wl}$ by Cauchy–Schwarz, (5) and
$\mathbb E[B(Y)^2 e^{c|Y|/l}]\le C/l$ from (3). This also absorbs fixed polynomial factors in $Y/l$ by decreasing $c$. The remaining quadratic shift costs $O(1/r)$ by (3). This proves (8).

## 4. An additional test of the width

Allow $B_r(\rho)\le(1+\eta)F$ with $0<\eta\le1/5$, keeping $w=x/F^2$. All estimates above persist by a constant change of width. For $e^t-1=(1-\eta/4)/F$ let $M_\nu(t)$ test a weight coordinate on $\nu$ by $e^{t(X_2-\xi)}$ using the original mean. Then
\[
                     \mathbb E[Q M_\nu(t)]
                         \le(1+C e_H) M_\rho(t).                   \tag{9}
\]
Indeed the first estimate of [Two, (2)](../conditional-moments/Two.md) gives $M_\nu(t)/M_\rho(t)\le C$ on every child. Its proof uses only the coupling and $|t|\le1/F$. Therefore the replacement of $Q$ by $B(Y)$ costs $O(e_H)$ in the ratio. Now branch off the tested coordinate first by exchangeability. On every child the expected multiplier $B(Y)$ on the other coordinate is at most $1+C e_H$ by the sibling assertion in (3). This proves (9). For the negative test use the analogous uniform child bound by the dual and the same positive multiplier on the capped coordinate, exchanging coordinates exactly as for the positive test. The estimate remains valid if the coordinate in all test moments is centered at any single common constant instead of $\xi$.

