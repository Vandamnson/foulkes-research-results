# Joint local limit with a possibly nonnormal site count

Use [Tilt](Tilt.md) with $W=0$. At the chosen radii let $K_m$ be independent geometric variables on $\mathbb N$ of ratio $t_m$, for $m\ne0$. Write $K=\sum K_m$ and take spatial and site fluctuations
\[
        X_i=\sum_m (K_m-\mathbb E K_m)\frac{m_i}{r_i\sqrt{L_i}},
               \qquad Z=(K-k)/\sigma .
\]
Here $k=\mathbb E K$ and $\sigma^2=\operatorname{var}K$. This section proves the following two facts.

* After passage to a subsequence the vector $(X,Z)$ converges in distribution to a vector with a smooth density $g(x,y)$, with $g(0,0)>0$.
* On the fundamental angular domain the centered characteristic functions have uniform decay sufficient for inversion, including derivatives in spatial tilt variables and in the scaled site phase. In spatial continuations always hold $\sigma,z$ and the scales fixed, but recenter all sums at their current means.

## 1. The limiting law

Let $b_m=(m_i/(r_i\sqrt{L_i}))_i$ and use $s_m^2=t_m/(1-t_m)^2$. The sum of the third absolute moments of the spatial vector summands tends to zero. In fact a geometric variable of ratio $t$ has centered third absolute moment at most $C t/(1-t)^3$, by the geometric series and the triangle inequality. On main-only modes, $|b_m|\le C u(m)/\sqrt N$, cancelling the possible singularity. Exponential summation bounds the total by $O(N^{-1/2})$. On modes using a small active letter the denominator is bounded away from zero. For each small index the sum weighted by its exponent cubed is $O(L_i)$ before division by $L_i^{3/2}$, using its radius $O(L_i/N)$. Fixed dimension suffices to sum these bounds.

Order modes by $s_m/\sigma$ and pass to limits $\ell_j$ at every rank. Then $\sum_j\ell_j^2\le1$. A fixed rank with $\ell_j>0$ has $s_m\to\infty$ and contributes $\ell_j(E_j-1)$ to the limiting site coordinate with $E_j$ an independent exponential of mean one. This follows from the geometric tail and $s_m(1-t_m)\to1$. It contributes zero to the spatial limit by the preceding moment bound. Zero limiting ranks contribute nothing individually.

Take a further limit of the full covariance matrix $\Sigma$, which stays bounded. Removing the first $J$ modes leaves a positive semidefinite limiting covariance with the site-site entry reduced by $\sum_{j\le J}\ell_j^2$. The sum of the site third absolute moments on the remainder is at most $C(\sigma^{-1}+s_{J+1}/\sigma)$ since each is bounded by $C(s_m^2+s_m^3)/\sigma^3$. Thus the limit is a centered Gaussian with the covariance remaining after all reductions, plus the independent shift
\[
                         (0,\sum_j\ell_j(E_j-1)).
\]
To justify the limit, for fixed frequencies compare the characteristic function of each tail summand to that of a Gaussian with the same covariance by the third-order Taylor bound. Telescope the products using moduli at most one. The resulting limsup error tends to zero as $J\to\infty$. The exponential sum converges in mean square. This proof includes singular residual Gaussian covariances.

The spatial Gaussian is nondegenerate by the scaled Hessian bound. Conditional on the spatial value being zero, the Gaussian part of the site coordinate has variance $\tau^2\ge0$ given by its Schur complement. If $\sigma/\sqrt N$ stays bounded, the full scaled covariance is uniformly positive definite by the affine box estimate in Section 2. If $\sigma/\sqrt N\to\infty$, the limiting full covariance between space and site is zero. Indeed the unscaled sum $\sum_m s_m^2 m_i/r_i$ is $O(N)$ for a main direction by the mean-type dyadic bound of Tilt, and $O(L_i)$ for a small direction. Divide by $\sigma\sqrt{L_i}$. Therefore if all $\ell_j$ vanish, $\tau^2>0$ in either case. The same arguments apply on convergent further subsequences of $\sigma/\sqrt N$.

If $\tau^2>0$, conditional Gaussian convolution gives a strictly positive density at zero. Otherwise some $\ell_j>0$. Isolate that summand. The remaining site sum has mean zero and places positive probability in $(-\infty,\ell_j-\varepsilon)$ intersected with a bounded interval for some $\varepsilon>0$. The density of the isolated centered exponential is bounded below on the corresponding arguments needed in a neighborhood of zero. Thus their convolution is bounded below there. The spatial density is positive near zero and the Gaussian conditional mean depends linearly on space. The smooth version from Fourier inversion below consequently satisfies $g(0,0)>0$.

## 2. Decay for all scaled angles

Let $h$ denote the scaled spatial phases, $y$ the site phase multiplied by $\sigma$, and $\phi=y/\sigma$. Thus each $h_i/(r_i\sqrt{L_i})$ and $\phi$ ranges over $[-\pi,\pi]$. For a nearby real spatial tilt $w$ use the corresponding geometric law, keeping $z$ fixed. Write $\Phi_w(h,y)$ for the centered characteristic function. Its negative log modulus is
\[
  \mathcal L=\tfrac12\sum_m\log(1+4s_m^2\sin^2((\phi+b_m\cdot h)/2)).
\]
In this formula $s_m$ uses the current tilt.

First there is a uniform lower bound
\[
     \mathcal L\ge c\left(
        N\min(1,\phi^2+\sum_{i\ {\rm main}} h_i^2/N)
                     +\sum_{i\ {\rm small}} h_i^2\right).           \tag{1}
\]
Use the main box $0\le m_i\le\lceil R_i\rceil$ without the origin and the shifts by single small units of this box. The main box has order $N$ terms of radius bounded below. For small scaled phases the quadratic bound follows by affine spanning on intervals of the continuous axes and at consecutive integers on every discrete axis. For bounded scaled phases away from zero, a vanishing limiting phase loss would force the constant phase and every principal phase to vanish modulo $2\pi$, by the same supports. For a large scaled spatial phase use the geometric sum on that axis. The omitted origin affects normalized estimates by $O(1/N)$ away from zero. For small angles its removal is included in the positive limiting quadratic bound. Compare shifted and original boxes by the phase triangle inequality as in [the joint inversion](../finite-colors/Inversion.md). This proves (1), and the corresponding Hessian bound follows by differentiating at the origin.

In the region $\|h_{\rm main}\|\le\sqrt N$ we have, for every fixed $M$,
\[
               |\Phi_w(h,y)|\le C_M e^{-c'\|h\|^2}(1+|y|)^{-M}.    \tag{2}
\]
To see this put $\mathcal L_0=\frac12\sum_m\log(1+4s_m^2\sin^2(\phi/2))$. The triangle inequality for the unit phases, $1+2u\le(1+u)^2$ and $\log(1+u)\le u$ give
\[
              \mathcal L_0\le 2\mathcal L+
                           C\sum_m s_m^2(b_m\cdot h)^2
                         \le 2\mathcal L+C'\|h\|^2 .
\]
Combine with (1) to obtain $\mathcal L\ge c'(\mathcal L_0+\|h\|^2)$.

For every fixed integer $J$ we can split the modes into $J$ disjoint groups each carrying at least $c_J\sigma^2$ variance for large $a$. Here is a justification of uniformity. By Tilt the total at the current real center is comparable with $\sigma^2$. If the largest term has at most $1/(2J)$ of that total, fill groups greedily to at least $1/(2J)$ each. Otherwise a single mode has $s_m\gtrsim_J\sigma\to\infty$. The $J$ distinct modes $m,2m,\ldots,Jm$ then have $1-z V^{jm}\le j(1-zV^m)$, so each carries a fixed fraction depending only on $J$. This is where it helps that the individual cap was removed first. Multiplying the factors inside each group gives
\[
                \mathcal L_0\ge (J/2)\log(1+c_J y^2)
\]
by the principal angle bound. Taking $J$ sufficiently large gives (2). Outside the region of (2) the bound $e^{-cN}$ from (1) pays every power of $a$. This proves integrable domination for joint inversion. Pointwise convergence at the actual centers gives a limiting characteristic function with Gaussian decay in space and all polynomial orders of decay in the site frequency. In particular the density used in Section 1 exists and is smooth.

## 3. Derivatives needed for Schur extraction

For any fixed nonnegative orders, the same estimate (2), with adjusted constants, holds after taking derivatives in $y$ and in the **real** center $w$. We provide details since the site variance can be much larger than $N$ and a complex continuation in a count parameter would require additional control.

For the centered log function use the convergent expression
\[
  \log\Phi_w(h,y)=\sum_{m\ne0}\sum_{j\ge1}
        \frac{t_m^j}{j}
          (e^{ij(\phi+b_m\cdot h)}-1-ij(\phi+b_m\cdot h)).
\]
Each spatial center derivative inserts $j m_i/r_i$. Each phase derivative inserts a factor bounded by $j/\sigma$ for $y$ or $j|b_{m,i}|$ for $h_i$. Every second phase derivative has bounded absolute sum, uniformly also after a fixed number of center derivatives. For the site-site entry this uses
\[
    \sum_m\sum_{j\ge1}j\, t_m^j
                  (1+j\sum_i m_i/r_i)^k \le C_k\,\sigma^2 .
\]
Indeed for a main-only mode with $u(m)\le1$, each sum with $k'$ extra powers costs at most a constant times $s_m^2(u(m)/(1-t_m))^{k'}$, and $u(m)/(1-t_m)$ stays bounded. Large lengths have exponential tails, and modes with a small letter have denominator bounded away from zero. For the spatial-spatial estimate insert $b_{m,i}^2$ in place of $1/\sigma^2$. This gives $O(1)$ by the same spatial moment bounds as in Section 1 with power two in place of three. Mixed entries follow by Cauchy–Schwarz. Additional $y$ derivatives also give bounded sums since $\max_m(1-t_m)^{-1}\le C\sigma$ by Tilt and the geometric variance formula, and summing each added power of $j$ costs at most a constant times $(1-t_m)^{-1}$.

Centering makes the log and its first phase derivatives vanish at the origin for every $w$. Integrating the second derivative estimates gives polynomial growth in $\|h\|+|y|$ for the log derivatives of all the indicated orders. Differentiating the exponential and using (2) proves the assertion. This argument keeps the scale $\sigma$ fixed at its actual value as the center varies.

