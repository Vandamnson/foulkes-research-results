# Homogeneous degrees with many letters

This note and [the coefficient calculation](Coefficient.md) concern the range
\[
      a\to\infty,\quad b\ge a,\quad b=a^{1+o(1)},\qquad
      \lambda\vdash ab,\quad d+1=\ell(\lambda)=a^{o(1)} .
\]
Assume $d\ge1$. The letters $W_0,\ldots,W_d$ include the first one. Let
\[
 \begin{aligned}
 A_f(W)&=h_f(W),\qquad
 P_f(Z,W)=\prod_{|\alpha|=f}(1-ZW^\alpha)^{-1},\\
 C&=\tbinom{d+1}{2},\qquad l_i=\lambda_{i+1}+d-i,\qquad
         n_*=\sum_i l_i/a=b+C/a.
 \end{aligned}
\]
Thus the exponents are shifted for the polynomial Vandermonde. Derivatives are logarithmic.

## 1. The real point

At $Z=1$ minimize $\log P_a(1,e^w)-l\cdot w$ over all $w_i<0$. The boundary at zero is excluded by the pure modes, the other boundaries by the linear penalty. The Hessian is positive definite by the pure modes. At the unique minimum $w_0>\cdots>w_d$ by symmetry, strict convexity and the distinct slopes. Set
\[
           x_0=1,\qquad x_i=\exp(w_i-w_0),\qquad z=\exp(a w_0).
\]
At $(z,x)$ the spatial derivatives of $\log P_a$ are $l_i$, and the count derivative is $n_*$ by homogeneity. We use the following condition
\[
                              (1-z)^{-1}=a^{o(1)}.                  \tag{1}
\]
In particular $z$ is allowed to tend to zero arbitrarily fast. Put
\[
 y_i=\min\{a,x_i/(1-x_i)\}\ (i>0),\qquad y_0=a,\qquad
 M=zA_a(x),\qquad \sigma_i=\sqrt{M y_i(1+y_i)} .
\]
Since $M\le n_*\le M/(1-z)$ we have $M=a^{1+o(1)}$ under (1). For every $i>0$,
\[
       c(d+1)^{-2} M y_i\le l_i\le n_* y_i .                        \tag{2}
\]
The upper bound does not need (1). In the degree-$a$ sum with weights $(x^\alpha)^j$, $\alpha_i$ conditional on all letters but $i,0$ is geometric of ratio $x_i^j$ on $[0,\alpha_i+\alpha_0]$. Thus the expected exponent is at most $y_i$. Sum against the positive count weights $z^j A_a(x^j)$ for $j\ge1$. For the lower bound take $j=1$. The expected $\alpha_0$ is at least $a/(d+1)$ by permutation pairing. Therefore $\alpha_i+\alpha_0\ge a/(2(d+1))$ with probability at least $1/(2(d+1))$. The conditional mean there is at least $c y_i/(d+1)$. This proves (2). In particular all $x_i$ are bounded below by $a^{-2}$ eventually. Also
\[
             A_{f-1}(x)\le A_f(x)\le(1+d/f) A_{f-1}(x).            \tag{3}
\]
The first inequality uses the zero-index letter. For the second write $f A_f=\sum_{|\beta|=f-1} x^\beta\sum_i(\beta_i+1)x_i$.

## 2. Estimates for an angle on a conditional segment

Write $\|\theta\|_{2\pi}$ for distance to $2\pi\mathbb Z$. For $0<p\le1$, let $J$ have probabilities proportional to $p^j$ on $0\le j\le L$, $L\ge1$, and put $s=\min(L,p/(1-p))$. The elementary bounds we use are
\[
 \begin{gathered}
 c s\le {\mathbb E}J\le s,\qquad c s(1+s)\le\operatorname{Var}J
                   \le {\mathbb E}J^2\le C_1s(1+s),\\
     1-|{\mathbb E} e^{i\theta J}|\ge
            c\min(1,s(1+s)\|\theta\|_{2\pi}^2).
 \end{gathered}
\]
At $s<1$ use the masses at zero and one for the lower bounds. For $s\ge1$ the first $\lfloor s\rfloor+1$ masses are at least $c/(1+s)$, since $p\ge s/(1+s)$ and the normalization is at most $1+s$. Hence the law contains a fixed positive fraction of the uniform law on this segment. This gives the mean and variance estimates. For the angle, with $N=\lfloor s\rfloor+1$, the uniform transform has modulus at most $\pi/(N\|\theta\|_{2\pi})$. At distances below $2\pi/N$ use two independent uniform points and sum $1-\cos((i-j)\theta)$ for differences between $N/8$ and $N/2$. These terms give $\gtrsim N^2\|\theta\|_{2\pi}^2$, checking bounded $N$ directly. Upper moment bounds follow by geometric domination or the finite length.

## 3. The Hessian and real phases

Use the log count and spatial directions $(\phi,\psi)$ with $\psi_0=0$ for now. Write $H$ for the Hessian of $\log P_a$. Then
\[
         (\phi,\psi)^T H(\phi,\psi)
          =a^{o(1)}\left(M\phi^2+\sum_{i>0}\sigma_i^2\psi_i^2\right)            \tag{4}
\]
with a two-sided subpower factor. For the upper bound, each mode with argument $u=zx^\alpha$ has variance $u/(1-u)^2\le u/(1-z)^2$. Use Cauchy–Schwarz, the conditional second moments and (1). For the lower bound keep the first term of the log expansion. Conditioning on all but $0,i$ as in (2) bounds the average of $(\phi+\alpha\cdot\psi)^2$ below by $c(d+1)^{-3}y_i(1+y_i)\psi_i^2$ for each $i$. Sum with loss $d$ and recover $\phi^2$ using the spatial upper bound and $|v+w|^2\le2(v^2+w^2)$.

There is a corresponding estimate on the torus. With principal phases and $U=\sum_{i>0}\sigma_i^2\psi_i^2$,
\[
 \mathcal D=\log P_a(z,x)-\log|P_a(ze^{i\phi},xe^{i\psi})|
        \ \ge\ a^{-o(1)}\min(M,M\phi^2+U).                          \tag{5}
\]
Indeed the first term of the log expansion alone gives $a^{-o(1)}\min(M,U)$ by conditioning and the angle estimate of Section 2, taking the largest scaled spatial angle. The first term at pure count angle is $M(1-\cos\phi)$, bounded above by $2\mathcal D+a^{o(1)}U$ by the triangle inequality for $1-e^{i\theta}$. This proves (5). The same argument holds for the product with some small letters set to zero provided its new $M$ is comparable to $M$.

## 4. Complex neighborhood

Fix $\tau=1/500$, $U_0=a^\tau$. Call the letters with $l_i\ge U_0$ eligible to move, also allowing index zero. In the application a subset of them moves. Scale count displacements by $\sqrt M$ and spatial displacements by $\sigma_i$, by multiplication. On complex log displacements of scaled modulus at most $a^{\tau/8}$ the third derivatives of $\log P_a$ in these scaled variables are at most
\[
                              a^{-\tau/2+o(1)} .                   \tag{6}
\]
All products in the proof have analytic logarithms given by their series on this neighborhood.

Here are details for the moving zero-index letter and nonuniformly small radii. By (2), $(1+y_i)/\sigma_i\le a^{-\tau/2+o(1)}$ for the moving letters, including zero. Under the probability proportional to $x^\alpha$ at degree $f=a$ or $a\le f\le a+a^{\tau/8}$, the conditional geometric bound gives
\[
             \Pr(\alpha_i>L(1+y_i))\le C_2 e^{-cL}\qquad(L\ge1)
\]
for each letter, using $\alpha_i\le f$ when $y_i=a$. Thus exponential moments of $c\sum_i\alpha_i/((d+1)(1+y_i))$ are bounded for a small absolute $c$, by convexity. In particular the relative change in $A_f$ on this chart has modulus at most $a^{-3\tau/8+o(1)}$. The same estimate applies without some of the nonleading letters. No individual monomial approaches a pole. For $x_i$ whose price $-\log x_i$ is at least $1/a$, the possible increase in log modulus is at most half this price for large $a$, by the displacement bound. For the other letters it is at most $a^{-3/2+\tau/8+o(1)}$ per box. Thus $|ZW^\alpha|\le z\exp(a^{-1/2+\tau/8+o(1)})$ and (1) persists with a bounded change of factor.

In the logarithmic series with frequency $j(1,\alpha)$ and weight $(ZW^\alpha)^j/j$, terms with $j>(1-z)^{-1}\log^2 a$ or $\alpha_i>(1+y_i)\log^2 a$ for some $i$ contribute less than any inverse power of $a$ to fixed moments up to order three. The first assertion uses the retained distance from the pole times the sum of first powers, which is $O(M)$. For the second use the preceding probability tail and Cauchy–Schwarz with the exponential moment bound to absorb the perturbation of the first powers. On the remaining terms weights have relative change $o(1)$, and one scaled frequency costs at most $a^{-\tau/2+o(1)}$. Apply the second moment bound (4) to the other two factors. For the zero-index derivative use $\alpha_0\le a$ directly. This proves (6).

One more estimate used below is the sparse expansion at the center. If $x_i\le1/2$ for $i>0$, then
\[
             l_i=z A_{a-1}(x)x_i+O(M x_i^2).                      \tag{7}
\]
For the first power use $\sum_\alpha \alpha_i x^\alpha=\sum_{k\ge1}x_i^k A_{a-k}(x)$, with negative degrees zero. For $j\ge2$ use the same identity at $x^j$, summing the powers of $x_i$ and using (3).

